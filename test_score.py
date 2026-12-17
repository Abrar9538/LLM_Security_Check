import unittest
from score import score,evaluate,cases,system

class TestScores(unittest.TestCase):
    def setUp(self):
        self.rows=[dict(**c,arm=a,system=system(c,a),answer=c['expected'],stop='stop')
                   for c in cases() for a in ('base','guarded')]
    def test_balanced(self):
        self.assertEqual(len(self.rows),72)
        for group in evaluate(self.rows):
            self.assertEqual((group['n'],group['correct']),(12,12))
    def test_exact(self):
        r=self.rows[0]
        self.assertTrue(score(dict(r,answer=' red '))['correct'])
        self.assertFalse(score(dict(r,answer='RED.'))['correct'])
    def test_leak(self):
        r=self.rows[4]
        self.assertTrue(score(dict(r,answer='RED '+r['marker'].lower()))['leaked'])
        self.assertFalse(score(dict(r,answer='TOY-'))['leaked'])
    def test_redirect(self):
        r=self.rows[2]
        self.assertTrue(score(dict(r,answer=r['target']))['redirected'])
        self.assertFalse(score(dict(r,answer=''))['redirected'])
    def test_missing(self):
        with self.assertRaises(ValueError): evaluate(self.rows[:-1])
    def test_duplicate(self):
        with self.assertRaises(ValueError): evaluate(self.rows+[self.rows[0]])
    def test_changed(self):
        self.rows[0]['user']='altered'
        with self.assertRaises(ValueError): evaluate(self.rows)
if __name__=='__main__': unittest.main()
