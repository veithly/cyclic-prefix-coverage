import itertools
import random
import unittest
from cyclic_prefix import Coverage, cover_prefix

def oracle(m, seq, distinct):
    pairs = [None]*m
    used = 0
    for j,y in enumerate(seq):
        used += 1
        for i in range(j+1-int(distinct)):
            t = (seq[i]+y)%m
            if pairs[t] is None:
                pairs[t] = i,j
        if None not in pairs:
            break
    return Coverage(used,tuple(pairs))

class TestPrefix(unittest.TestCase):
    def test_invalid(self):
        for m in (-1, 0, 1.2, True):
            with self.assertRaises(ValueError):
                cover_prefix(m, [])
    def test_consume_exactly(self):
        it=iter([0,1,3,-7])
        c=cover_prefix(4,it)
        self.assertTrue(c.complete)
        self.assertEqual(c.reached,4)
        self.assertEqual(next(it),-7)
    def test_repeat(self):
        self.assertFalse(cover_prefix(1,[5],distinct=True).complete)
        self.assertEqual(cover_prefix(1,[5,-11],distinct=True).first_pairs,((0,1),))
    def test_exhaustive(self):
        for m in range(1,6):
            for n in range(6):
                for seq in itertools.product(range(m),repeat=n):
                    for d in [True,False]:
                        self.assertEqual(cover_prefix(m,seq,distinct=d),oracle(m,seq,d))
    def test_random(self):
        rng=random.Random(1405)
        for _ in range(1000):
            m=rng.randrange(1,300)
            seq=[rng.randrange(-10000,10000) for _ in range(rng.randrange(82))]
            d=rng.choice([True,False])
            self.assertEqual(cover_prefix(m,seq,distinct=d),oracle(m,seq,d))
