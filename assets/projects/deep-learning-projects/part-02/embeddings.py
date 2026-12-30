#!/usr/bin/env python3
"""CPU-only, bounded SGNS vs PPMI on a fixed chapter split; no network access."""
import argparse
import csv
import hashlib
import json
import os
import re
import time
from collections import Counter
from pathlib import Path

os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('MPLBACKEND', 'Agg')
import numpy as np
import torch
from torch import nn
import torch.nn.functional as F

ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ROOT / 'config.json').read_text())

def sha(data):
    return hashlib.sha256(data).hexdigest()

def chapters_from_bytes(raw):
    text = raw.decode('utf-8-sig').replace('\r\n', '\n')
    start = text.index('*** START OF THE PROJECT GUTENBERG EBOOK')
    end = text.index('*** END OF THE PROJECT GUTENBERG EBOOK', start)
    body = text[start:end]
    found = list(re.finditer(r'(?m)^CHAPTER (I|II|III|IV|V|VI|VII|VIII|IX|X|XI|XII)\.\s*$', body))
    if len(found) != 12:
        raise ValueError(f'expected 12 body chapter headings, found {len(found)}')
    return [body[m.end():found[i+1].start() if i+1 < len(found) else len(body)] for i, m in enumerate(found)]

def tokenize(text):
    # Deliberately simple ASCII English tokenizer: curly apostrophes normalized;
    # hyphens, digits, punctuation, formatting markers and accents are separators.
    return re.findall(r"[a-z]+(?:'[a-z]+)?", text.lower().replace('’', "'"))

def build_vocab(chapters, cap, minimum):
    counts = Counter(w for chapter in chapters for w in chapter)
    ordered = sorted((w for w, c in counts.items() if c >= minimum), key=lambda w: (-counts[w], w))[:cap]
    return ordered, np.array([counts[w] for w in ordered], dtype=np.int64)

def make_pairs(chapters, vocab, window):
    # Unknown tokens remain positions (-1), never joined across a gap.
    pairs = []
    for chapter in chapters:
        ids = [vocab.get(w, -1) for w in chapter]
        for i, center in enumerate(ids):
            if center < 0: continue
            for j in range(max(0,i-window), min(len(ids),i+window+1)):
                if j != i and ids[j] >= 0: pairs.append((center, ids[j]))
    return np.asarray(pairs, dtype=np.int64).reshape(-1, 2)

def subsample(pairs, cap, rng):
    if len(pairs) <= cap: return pairs
    return pairs[np.sort(rng.choice(len(pairs), cap, replace=False))]

def ppmi(pairs, size):
    counts = np.zeros((size, size), dtype=np.float64)
    np.add.at(counts, (pairs[:,0], pairs[:,1]), 1)
    row = counts.sum(axis=1); col = counts.sum(axis=0); total = counts.sum()
    r, c = np.nonzero(counts)
    result = np.zeros_like(counts, dtype=np.float32)
    result[r,c] = np.maximum(0, np.log(counts[r,c] * total / (row[r] * col[c])))
    return result

def normalized(x):
    norm = np.linalg.norm(x, axis=1, keepdims=True)
    return x / np.maximum(norm, 1e-12)

def neighbors(matrix, words, probes, k=5):
    n = normalized(matrix); lookup = {w:i for i,w in enumerate(words)}
    out = {}
    for w in probes:
        if w not in lookup:
            out[w] = {'status':'out-of-vocabulary', 'neighbors':[]}; continue
        i=lookup[w]; sims=n @ n[i]; sims[i]=-np.inf
        # Stable deterministic lexical tie break.
        ids=sorted((j for j in range(len(words)) if j != i), key=lambda j:(-float(sims[j]), words[j]))[:k]
        out[w]={'status':'ok', 'neighbors':[{'word':words[j], 'cosine':float(sims[j])} for j in ids]}
    return out

def ranking(matrix, pairs, negatives):
    # A common, explicitly non-native context-vs-noise cosine ranking probe.
    x=normalized(matrix); centers=x[pairs[:,0]]
    positive=(centers*x[pairs[:,1]]).sum(axis=1)
    negative=(centers[:,None,:]*x[negatives]).sum(axis=2)
    wins=(positive[:,None]>negative).sum(); ties=(positive[:,None]==negative).sum()
    return {'pairs':len(pairs), 'comparisons':int(negative.size), 'wins':int(wins), 'ties':int(ties), 'win_rate_with_half_ties':float((wins+0.5*ties)/negative.size)}

class SGNS(nn.Module):
    def __init__(self, size, dim):
        super().__init__(); self.input=nn.Embedding(size,dim); self.output=nn.Embedding(size,dim)
        nn.init.uniform_(self.input.weight, -0.5/dim, 0.5/dim); nn.init.zeros_(self.output.weight)
    def forward(self, center, context, negatives):
        inp=self.input(center)
        pos=(inp*self.output(context)).sum(dim=1)
        neg=torch.bmm(self.output(negatives), inp.unsqueeze(2)).squeeze(2)
        return (-F.logsigmoid(pos)-F.logsigmoid(-neg).sum(dim=1)).mean()

def prepare(out):
    cfg=CONFIG; raw=(ROOT/'data/pg11.txt').read_bytes()
    if sha(raw)!=cfg['source_sha256']: raise ValueError('source checksum mismatch')
    chapters=chapters_from_bytes(raw); toks=[tokenize(c) for c in chapters]
    get=lambda key:[toks[i-1] for i in cfg[key]]
    train, val, test=get('train_chapters'), get('validation_chapters'), get('test_chapters')
    words, freqs=build_vocab(train,cfg['vocabulary_max'],cfg['min_count']); ids={w:i for i,w in enumerate(words)}
    rng=np.random.default_rng(cfg['seed'])
    arrays={}; stats={}
    for name, part, cap in [('train',train,cfg['max_train_pairs']),('validation',val,cfg['max_eval_pairs']),('test',test,cfg['max_eval_pairs'])]:
        pairs=make_pairs(part,ids,cfg['window']); selected=subsample(pairs,cap,rng)
        arrays[name]=selected
        n=sum(len(t) for t in part); known=sum(sum(w in ids for w in t) for t in part)
        stats[name]={'tokens':n,'known_tokens':known,'known_fraction':known/n,'candidate_pairs':len(pairs),'selected_pairs':len(selected),'token_sha256':sha(('\n'.join(' '.join(t) for t in part)).encode())}
    noise=freqs.astype(np.float64)**0.75; noise/=noise.sum()
    for name in ['validation','test']:
        arrays[name+'_negatives']=rng.choice(len(words),size=(len(arrays[name]),cfg['negative_samples']),p=noise).astype(np.int64)
    arrays['freqs']=freqs; arrays['noise']=noise
    np.savez_compressed(out/'prepared.npz',**arrays)
    (out/'vocab.json').write_text(json.dumps(words,ensure_ascii=False,indent=2)+'\n')
    (out/'split_stats.json').write_text(json.dumps(stats,indent=2)+'\n')
    baseline=ppmi(arrays['train'],len(words)); np.save(out/'ppmi.npy',baseline)
    # Exact first opening passage and trace of a center and its lexical window.
    paragraph=re.search(r'Alice was beginning.*?(?:\n\s*\n)', chapters[0], re.S).group().strip()
    pt=tokenize(paragraph); full=toks[0]
    center=next(i for i in range(len(full)-len(pt)+1) if full[i:i+len(pt)] == pt)
    contexts=full[max(0,center-cfg['window']):center]+full[center+1:center+1+cfg['window']]
    trace={'verbatim_opening_paragraph':paragraph,'opening_tokens':pt,'first_center':full[center], 'window_tokens':contexts, 'pair_status':[{'center':full[center], 'context':w, 'included':full[center] in ids and w in ids} for w in contexts]}
    (out/'input_trace.json').write_text(json.dumps(trace,indent=2,ensure_ascii=False)+'\n')
    return words, arrays, stats

def fit(out, pilot=False):
    torch.set_num_threads(1); torch.use_deterministic_algorithms(True); torch.manual_seed(CONFIG['seed'])
    words, arrays, stats=prepare(out)
    model=SGNS(len(words),CONFIG['embedding_dim']); optimizer=torch.optim.Adam(model.parameters(),lr=CONFIG['learning_rate'])
    tr=torch.from_numpy(arrays['train']); va=torch.from_numpy(arrays['validation']); vn=torch.from_numpy(arrays['validation_negatives'])
    noise=torch.from_numpy(arrays['noise']); gen=torch.Generator().manual_seed(CONFIG['seed']+1)
    best=float('inf'); best_epoch=0; start=time.perf_counter(); rows=[]
    for epoch in range(1,(1 if pilot else CONFIG['epochs'])+1):
        epstart=time.perf_counter(); model.train(); permutation=torch.randperm(len(tr),generator=gen); total=0.0
        for chunk in permutation.split(CONFIG['batch_size']):
            pairs=tr[chunk]; neg=torch.multinomial(noise,len(chunk)*CONFIG['negative_samples'],replacement=True,generator=gen).reshape(len(chunk),-1)
            optimizer.zero_grad(); loss=model(pairs[:,0],pairs[:,1],neg); loss.backward(); optimizer.step()
            total+=loss.item()*len(chunk)
        model.eval(); val_loss=0.0
        with torch.no_grad():
            for i in range(0,len(va),CONFIG['batch_size']):
                b=va[i:i+CONFIG['batch_size']]; neg=vn[i:i+CONFIG['batch_size']]
                val_loss+=model(b[:,0],b[:,1],neg).item()*len(b)
        val_loss/=len(va)
        row={'epoch':epoch,'train_loss':total/len(tr),'validation_loss':val_loss,'epoch_seconds':time.perf_counter()-epstart}; rows.append(row)
        ck={'epoch':epoch,'model':model.state_dict(),'optimizer':optimizer.state_dict(),'generator_state':gen.get_state(),'config':CONFIG}
        torch.save(ck,out/'checkpoints'/f'epoch-{epoch:02d}.pt')
        if val_loss<best:
            best=val_loss; best_epoch=epoch; torch.save(ck,out/'checkpoints'/'selected.pt')
        with (out/'training.csv').open('w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=row.keys()); writer.writeheader(); writer.writerows(rows)
        print(json.dumps(row),flush=True)
    (out/'selection.json').write_text(json.dumps({'selected_epoch':best_epoch,'validation_loss':best,'rule':'minimum fixed-negative validation SGNS loss; earliest epoch on ties','elapsed_seconds':time.perf_counter()-start,'torch':torch.__version__,'numpy':np.__version__},indent=2)+'\n')
    print('FIT COMPLETE; selected epoch',best_epoch,'stats',json.dumps(stats),flush=True)

def evaluate(out):
    marker=out/'evaluation_started.json'
    # Operational guard against accidental re-evaluation in this directory, not a security boundary.
    with marker.open('x') as f: json.dump({'rule':'fixed selection before test; do not overwrite','checkpoint_sha256':sha((out/'checkpoints/selected.pt').read_bytes())},f,indent=2)
    a=np.load(out/'prepared.npz'); words=json.loads((out/'vocab.json').read_text()); select=json.loads((out/'selection.json').read_text())
    checkpoint=torch.load(out/'checkpoints/selected.pt',map_location='cpu',weights_only=True)
    if checkpoint['epoch']!=select['selected_epoch']: raise ValueError('selection/checkpoint mismatch')
    sgns=checkpoint['model']['input.weight'].numpy(); baseline=np.load(out/'ppmi.npy')
    np.save(out/'sgns_input.npy',sgns)
    result={'selected_epoch':select['selected_epoch'],'probes':CONFIG['probes'],'neighbors':{},'test_ranking':{}}
    for name, mat in [('ppmi',baseline),('sgns',sgns)]:
        result['neighbors'][name]=neighbors(mat,words,CONFIG['probes'])
        result['test_ranking'][name]=ranking(mat,a['test'],a['test_negatives'])
    (out/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)
    figures(out,result)

def figures(out,result):
    import matplotlib.pyplot as plt
    outdir=out/'figures'; outdir.mkdir(exist_ok=True)
    trace=json.loads((out/'input_trace.json').read_text()); stats=json.loads((out/'split_stats.json').read_text())
    plt.rcParams.update({'font.size':10,'figure.facecolor':'white'})
    fig,ax=plt.subplots(figsize=(13,7)); ax.axis('off')
    excerpt=trace['verbatim_opening_paragraph'].replace('\n',' ')
    import textwrap
    lines='\n'.join(textwrap.wrap(excerpt,90))
    body=f"ACTUAL INPUT • Chapter I title and opening\n\nDown the Rabbit-Hole\n\n{lines}\n\nTokenizer (lowercase; hyphens separate; apostrophes retained):\ndown the rabbit hole | {' '.join(trace['opening_tokens'][:12])} …\n\nFirst paragraph center: {trace['first_center']}  |  window ±2: {', '.join(trace['window_tokens'])}\nWindow crosses the title / paragraph boundary.\nEmitted pairs: " + ', '.join(f"({p['center']}, {p['context']})" for p in trace['pair_status'] if p['included'])
    ax.text(.02,.95,body,ha='left',va='top',family='monospace',fontsize=11,transform=ax.transAxes)
    ax.text(.02,.08,'Lewis Carroll, Alice’s Adventures in Wonderland, Project Gutenberg eBook #11.\nFull source and license: data/pg11.txt; check local law outside the USA.',transform=ax.transAxes,fontsize=9)
    fig.savefig(outdir/'01-input.png',dpi=150,bbox_inches='tight'); plt.close(fig)
    rows=list(csv.DictReader((out/'training.csv').open())); xs=[int(r['epoch']) for r in rows]
    fig,ax=plt.subplots(figsize=(9,5));ax.plot(xs,[float(r['train_loss']) for r in rows],marker='o',label='Training: online sampled negatives');ax.plot(xs,[float(r['validation_loss']) for r in rows],marker='s',label='Validation: fixed negatives')
    ax.axvline(result['selected_epoch'],color='black',linestyle='--',label=f"Selected epoch {result['selected_epoch']}");ax.set(xlabel='Epoch',ylabel='SGNS loss per positive pair',title='Actual CPU training and held-out chapter X');ax.legend();ax.grid(alpha=.25);fig.tight_layout();fig.savefig(outdir/'02-training.png',dpi=150);plt.close(fig)
    fig,ax=plt.subplots(figsize=(14,6)); ax.axis('off'); cells=[]
    for probe in CONFIG['probes']:
        cells.append([probe]+[', '.join(n['word'] for n in result['neighbors'][method][probe]['neighbors']) or '(out of vocabulary)' for method in ['ppmi','sgns']])
    tab=ax.table(cellText=cells,colLabels=['Query','PPMI top 5','SGNS input vectors top 5'],cellLoc='left',colWidths=[.12,.42,.42],loc='center');tab.auto_set_font_size(False);tab.set_fontsize(10);tab.scale(1,2.1)
    ax.set_title('Predeclared probes: cosine nearest neighbors in the training vocabulary',fontsize=14,pad=12);fig.text(.1,.04,'A single book, one seed. Similarity is not ground-truth meaning; do not treat these as universal synonyms.',fontsize=10)
    fig.savefig(outdir/'03-neighbors.png',dpi=150,bbox_inches='tight');plt.close(fig)
    fig,ax=plt.subplots(figsize=(9,5)); methods=['ppmi','sgns']; vals=[result['test_ranking'][m]['win_rate_with_half_ties'] for m in methods]; bars=ax.bar(['PPMI rows','SGNS input'],vals,color=['#506f8d','#be6938']); ax.axhline(.5,linestyle='--',color='gray',label='0.5 reference (not a learned baseline)');ax.set(ylim=(0,1),ylabel='Context–noise cosine win rate (ties = ½)',title='Chapters XI–XII: same held-out pairs and sampled noise')
    for b,v in zip(bars,vals): ax.text(b.get_x()+b.get_width()/2,v+.02,f'{v:.3f}',ha='center')
    r=result['test_ranking']['ppmi']; ax.text(.5,-.22,f"{r['pairs']:,} selected pairs × {CONFIG['negative_samples']} noise draws = {r['comparisons']:,} comparisons; observations are dependent.\nThis proxy is not either model’s training objective and is not synonym accuracy.",transform=ax.transAxes,ha='center',fontsize=9);ax.legend(loc='upper right');fig.subplots_adjust(bottom=.27);fig.savefig(outdir/'04-holdout.png',dpi=150);plt.close(fig)

def main():
    parser=argparse.ArgumentParser();parser.add_argument('stage',choices=['fit','evaluate']);parser.add_argument('--out',default='run');parser.add_argument('--pilot',action='store_true',help='fit only one timing epoch; never use for evaluation');args=parser.parse_args()
    if args.pilot and args.stage != 'fit': parser.error('--pilot only applies to fit')
    out=Path(args.out).resolve()
    if args.stage=='fit':
        out.mkdir(parents=True,exist_ok=False);(out/'checkpoints').mkdir();fit(out,pilot=args.pilot)
        if args.pilot: (out/'PILOT_ONLY').write_text('Timing pilot; not an evaluation checkpoint.\n')
    else:
        if (out/'PILOT_ONLY').exists(): raise ValueError('pilot is not an evaluation run')
        if not (out/'selection.json').is_file(): raise ValueError('fit must finish before evaluation')
        evaluate(out)
if __name__=='__main__': main()
