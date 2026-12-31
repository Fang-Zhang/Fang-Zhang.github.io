"""Small, from-scratch NumPy DQN and deterministic grid simulator (offline)."""
from __future__ import annotations
import argparse, csv, json, math, os, random
from pathlib import Path
import numpy as np
import integrity

SIZE=5
HORIZON=20
ACTIONS=((0,-1),(1,0),(0,1),(-1,0))  # up, right, down, left
SEEDS=(11,22,33)
EVAL_SEEDS=tuple(range(50000,50100))
GAMMA=0.95

def finite(obj):
    if isinstance(obj, dict): return all(finite(v) for v in obj.values())
    if isinstance(obj, list): return all(finite(v) for v in obj)
    return not isinstance(obj, float) or math.isfinite(obj)

class Grid:
    def __init__(self, seed):
        r=random.Random(seed)
        self.x,self.y=r.randrange(SIZE),r.randrange(SIZE)
        while True:
            self.tx,self.ty=r.randrange(SIZE),r.randrange(SIZE)
            if (self.x,self.y)!=(self.tx,self.ty): break
        self.n=0; self.done=False
    def state(self): return [self.x,self.y,self.tx,self.ty]
    def obs(self):
        return np.array([self.x/4,self.y/4,self.tx/4,self.ty/4,(self.tx-self.x)/4,(self.ty-self.y)/4], dtype=np.float32)
    def step(self,action):
        if self.done or not 0 <= action < 4: raise ValueError('invalid step')
        dx,dy=ACTIONS[action]; self.x=max(0,min(4,self.x+dx)); self.y=max(0,min(4,self.y+dy)); self.n+=1
        terminal=(self.x,self.y)==(self.tx,self.ty)
        truncated=self.n>=HORIZON and not terminal
        self.done=terminal or truncated
        return self.obs(), (1.0 if terminal else -0.02), terminal, truncated

class Net:
    def __init__(self,rng):
        self.p={}
        for i,(a,b) in enumerate(((6,32),(32,32),(32,4)),1):
            self.p[f'w{i}']=(rng.standard_normal((a,b))*np.sqrt(2/a)).astype(np.float32)
            self.p[f'b{i}']=np.zeros(b,dtype=np.float32)
        self.m={k:np.zeros_like(v) for k,v in self.p.items()}; self.v={k:np.zeros_like(v) for k,v in self.p.items()}; self.t=0
    def copy_from(self,other):
        for k in self.p: self.p[k][...] = other.p[k]
    def forward(self,x,cache=False):
        p=self.p; z1=x@p['w1']+p['b1']; h1=np.maximum(z1,0); z2=h1@p['w2']+p['b2']; h2=np.maximum(z2,0); q=h2@p['w3']+p['b3']
        return (q,(x,z1,h1,z2,h2)) if cache else q
    def update(self,states,actions,targets,lr=0.001):
        q,(x,z1,h1,z2,h2)=self.forward(states,True); n=len(x); err=q[np.arange(n),actions]-targets
        # Mean Huber loss; only the chosen action has a derivative.
        loss=np.mean(np.where(np.abs(err)<=1,0.5*err**2,np.abs(err)-0.5))
        dq=np.zeros_like(q); dq[np.arange(n),actions]=np.clip(err,-1,1)/n
        p=self.p; g={}; g['w3']=h2.T@dq; g['b3']=dq.sum(axis=0)
        dh2=(dq@p['w3'].T)*(z2>0); g['w2']=h1.T@dh2; g['b2']=dh2.sum(axis=0)
        dh1=(dh2@p['w2'].T)*(z1>0); g['w1']=x.T@dh1; g['b1']=dh1.sum(axis=0)
        self.t+=1
        for k in p:
            self.m[k]=0.9*self.m[k]+0.1*g[k]; self.v[k]=0.999*self.v[k]+0.001*g[k]**2
            mh=self.m[k]/(1-0.9**self.t); vh=self.v[k]/(1-0.999**self.t)
            p[k]-=lr*mh/(np.sqrt(vh)+1e-8)
        return float(loss)
    def save(self,path): np.savez_compressed(path,**self.p)
    def load(self,path):
        with np.load(path,allow_pickle=False) as d:
            if set(d.files)!=set(self.p): raise ValueError('bad checkpoint keys')
            for k,v in self.p.items():
                if d[k].shape!=v.shape or not np.isfinite(d[k]).all(): raise ValueError('bad checkpoint')
                v[...] = d[k]

def targets(rewards,terminal,next_q):
    # Time limits are external cutoffs, not absorbing MDP states.
    return rewards+GAMMA*(1-np.asarray(terminal,dtype=np.float32))*next_q.max(axis=1)

class Replay:
    def __init__(self,capacity=5000): self.data=[]; self.pos=0; self.capacity=capacity
    def add(self,s,a,r,ns,terminal,truncated):
        item=(s.copy(),int(a),float(r),ns.copy(),bool(terminal),bool(truncated))
        if len(self.data)<self.capacity: self.data.append(item)
        else: self.data[self.pos]=item
        self.pos=(self.pos+1)%self.capacity
    def sample(self,rng,n):
        rows=[self.data[i] for i in rng.choice(len(self.data),n,replace=False)]
        return (np.stack([r[0] for r in rows]),np.array([r[1] for r in rows]),np.array([r[2] for r in rows],dtype=np.float32),np.stack([r[3] for r in rows]),np.array([r[4] for r in rows]),np.array([r[5] for r in rows]))

def train(seed,episodes,out,verbose=True):
    rng=np.random.default_rng(seed); online=Net(rng); target=Net(np.random.default_rng(0)); target.copy_from(online); memory=Replay(); step=0; updates=0; history=[]
    for ep in range(episodes):
        env=Grid(1000000+seed*100000+ep); obs=env.obs(); total=0.; losses=[]; eps=max(0.05,1-0.95*ep/(episodes*0.8))
        for _ in range(HORIZON):
            a=int(rng.integers(4)) if rng.random()<eps else int(np.argmax(online.forward(obs[None,:])[0]))
            nxt,r,term,trunc=env.step(a); memory.add(obs,a,r,nxt,term,trunc); total+=r; step+=1
            if len(memory.data)>=256 and step%4==0:
                s,act,rew,ns,t,tc=memory.sample(rng,32)
                y=targets(rew,t,target.forward(ns)); losses.append(online.update(s,act,y)); updates+=1
            if step%200==0: target.copy_from(online)
            obs=nxt
            if term or trunc: break
        history.append(dict(episode=ep,episode_seed=1000000+seed*100000+ep,steps=env.n,return_=round(total,8),success=term,epsilon=round(eps,8),mean_update_loss=float(np.mean(losses)) if losses else None,global_steps=step,updates=updates))
        if verbose and (ep+1)%400==0: print(f'seed={seed} episodes={ep+1} steps={step} recent_success={np.mean([h["success"] for h in history[-100:]]):.2f}',flush=True)
    out.mkdir(parents=True,exist_ok=True); online.save(out/f'model-{seed}.npz')
    (out/f'train-{seed}.json').write_text(json.dumps(history,allow_nan=False,indent=2)+'\n')
    return online,history

def episode(policy,seed,net=None):
    env=Grid(seed); rng=np.random.default_rng(900000+seed); initial=env.state(); transitions=[]; total=0.
    for t in range(HORIZON):
        before=env.state(); obs=env.obs()
        a=int(rng.integers(4)) if policy=='random' else int(np.argmax(net.forward(obs[None,:])[0]))
        _,r,term,trunc=env.step(a); total+=r
        transitions.append(dict(step=t,state=before,action=a,reward=r,next_state=env.state(),terminated=term,truncated=trunc))
        if term or trunc: break
    return dict(policy=policy,episode_seed=seed,initial=initial,steps=len(transitions),return_=round(total,8),success=term,terminated=term,truncated=trunc,transitions=transitions)

def evaluate(out):
    rows=[]
    for policy in ['random']+[f'dqn-{s}' for s in SEEDS]:
        net=None
        if policy!='random':
            net=Net(np.random.default_rng(0)); net.load(out/('model-'+policy.split('-')[1]+'.npz'))
        rows.extend(episode(policy,s,net) for s in EVAL_SEEDS)
    (out/'evaluation.json').write_text(json.dumps(rows,allow_nan=False,indent=2)+'\n')
    write_summary(rows,out)
    return rows

def write_summary(rows,out):
    summary=[]
    for policy in ['random']+[f'dqn-{s}' for s in SEEDS]:
        group=[r for r in rows if r['policy']==policy]
        summary.append(dict(policy=policy,episodes=len(group),successes=sum(r['success'] for r in group),success_rate=float(np.mean([r['success'] for r in group])),mean_return=float(np.mean([r['return_'] for r in group])),mean_steps=float(np.mean([r['steps'] for r in group])),truncations=sum(r['truncated'] for r in group)))
    (out/'summary.json').write_text(json.dumps(summary,allow_nan=False,indent=2)+'\n')
    with (out/'summary.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=summary[0].keys()); w.writeheader(); w.writerows(summary)

def validate(out, archived):
    integrity.check_config_and_histories(out, SEEDS, EVAL_SEEDS, HORIZON, GAMMA, archived)
    rows=integrity.load(out/'evaluation.json'); policies=['random']+[f'dqn-{s}' for s in SEEDS]
    if type(rows) is not list or len(rows)!=len(policies)*len(EVAL_SEEDS): raise ValueError('invalid evaluation count')
    i=0
    for p in policies:
        net=None
        if p!='random': net=Net(np.random.default_rng(0)); net.load(out/('model-'+p.split('-')[1]+'.npz'))
        for seed in EVAL_SEEDS:
            integrity.strict_equal(rows[i], episode(p,seed,net))
            i+=1
    expected=[]
    for p in policies:
        g=[r for r in rows if r['policy']==p]; expected.append(dict(policy=p,episodes=len(g),successes=sum(r['success'] for r in g),success_rate=float(np.mean([r['success'] for r in g])),mean_return=float(np.mean([r['return_'] for r in g])),mean_steps=float(np.mean([r['steps'] for r in g])),truncations=sum(r['truncated'] for r in g)))
    actual=integrity.load(out/'summary.json')
    integrity.strict_equal(actual, expected)
    integrity.check_csv(out, expected)
    print(f'Validated {len(rows)} ordered evaluation episodes against checkpoints and simulator; per-policy JSON and CSV matched ({"archived" if archived else "fresh"} mode).')
    return rows

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('command',choices=['train','evaluate','validate']); ap.add_argument('--out',default='run'); ap.add_argument('--episodes',type=int,default=1600)
    mode=ap.add_mutually_exclusive_group(); mode.add_argument('--archived',action='store_true'); mode.add_argument('--fresh',action='store_true')
    args=ap.parse_args(); out=Path(args.out)
    if args.command=='validate' and not (args.archived or args.fresh): ap.error('validate requires --archived or --fresh')
    if args.command!='validate' and (args.archived or args.fresh): ap.error('mode flags apply to validate only')
    if args.command=='train':
        out.mkdir(parents=True,exist_ok=True)
        (out/'config.json').write_text(json.dumps(dict(train_seeds=SEEDS,episodes=args.episodes,evaluation_seeds=list(EVAL_SEEDS),horizon=HORIZON,gamma=GAMMA,selection='final checkpoint; no validation or test checkpoint selection',numpy=np.__version__),indent=2)+'\n')
        for seed in SEEDS: train(seed,args.episodes,out)
    elif args.command=='evaluate': evaluate(out)
    else: validate(out, archived=args.archived)
if __name__=='__main__': main()
