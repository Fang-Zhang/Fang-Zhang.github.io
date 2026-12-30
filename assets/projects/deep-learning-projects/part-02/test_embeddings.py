import json
import unittest
import numpy as np
import torch
import embeddings as e

class PipelineTests(unittest.TestCase):
    def test_real_source_and_chapter_boundaries(self):
        raw=(e.ROOT/'data/pg11.txt').read_bytes()
        self.assertEqual(e.sha(raw),e.CONFIG['source_sha256'])
        chapters=e.chapters_from_bytes(raw)
        self.assertEqual(len(chapters),12)
        self.assertIn('Alice was beginning',chapters[0])
        self.assertIn('Who Stole the Tarts?',chapters[10])
        self.assertNotIn('FULL PROJECT GUTENBERG',chapters[-1])

    def test_tokenizer(self):
        self.assertEqual(e.tokenize("Alice’s rabbit-hole, 42 DON'T!"),["alice's",'rabbit','hole',"don't"])

    def test_vocab_only_training_and_lexical_ties(self):
        words,freq=e.build_vocab([['b','a','a','b','c']],2,1)
        self.assertEqual(words,['a','b']); self.assertEqual(freq.tolist(),[2,2])
        self.assertNotIn('heldout',words)

    def test_unknowns_keep_distance_and_chapters_are_separate(self):
        ids={'a':0,'b':1,'c':2}
        p=e.make_pairs([['a','missing','b'],['c']],ids,1)
        self.assertEqual(p.shape,(0,2))
        p=e.make_pairs([['a','missing','b'],['c']],ids,2)
        self.assertEqual(p.tolist(),[[0,1],[1,0]])

    def test_ppmi_hand_calculation(self):
        pairs=np.array([[0,0],[0,0],[0,1],[1,1]])
        m=e.ppmi(pairs,2)
        self.assertAlmostEqual(m[0,0],np.log(4/3),places=6)
        self.assertEqual(m[0,1],0)
        self.assertAlmostEqual(m[1,1],np.log(2),places=6)
        self.assertEqual(m[1,0],0)

    def test_loss_matches_manual_logistic(self):
        model=e.SGNS(2,1)
        with torch.no_grad():
            model.input.weight[:]=torch.tensor([[2.],[3.]])
            model.output.weight[:]=torch.tensor([[0.5],[-0.5]])
        got=model(torch.tensor([0]),torch.tensor([0]),torch.tensor([[1,0]])).item()
        expected=-torch.nn.functional.logsigmoid(torch.tensor(1.))-torch.nn.functional.logsigmoid(torch.tensor(1.))-torch.nn.functional.logsigmoid(torch.tensor(-1.))
        self.assertAlmostEqual(got,expected.item(),places=6)

    def test_ranking_ties_and_identical_noise(self):
        x=np.eye(2,dtype=np.float32)
        r=e.ranking(x,np.array([[0,0]]),np.array([[0,1]]))
        self.assertEqual((r['wins'],r['ties'],r['comparisons']),(1,1,2))
        self.assertEqual(r['win_rate_with_half_ties'],0.75)

    def test_neighbors_out_of_vocabulary_and_no_self(self):
        r=e.neighbors(np.eye(3),['a','b','c'],['a','missing'],k=2)
        self.assertEqual([x['word'] for x in r['a']['neighbors']],['b','c'])
        self.assertEqual(r['missing']['status'],'out-of-vocabulary')

    def test_pair_subsample_deterministic(self):
        pairs=np.arange(100).reshape(50,2)
        a=e.subsample(pairs,7,np.random.default_rng(42)); b=e.subsample(pairs,7,np.random.default_rng(42))
        np.testing.assert_array_equal(a,b);self.assertEqual(len(a),7)

    def test_splits_disjoint(self):
        c=e.CONFIG; a=set(c['train_chapters']);b=set(c['validation_chapters']);d=set(c['test_chapters'])
        self.assertEqual(len(a|b|d),12);self.assertFalse((a&b)|(b&d)|(a&d))

if __name__=='__main__': unittest.main()
