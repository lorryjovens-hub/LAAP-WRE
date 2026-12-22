import unittest
from wre.stochastic import Action, Outcome, solve
F = frozenset
class StochasticTests(unittest.TestCase):
    def setUp(self):
        self.write = Action('write', F(), (Outcome(.8,F({'file'})), Outcome(.2)))
        self.verify = Action('verify', F({'file'}), (Outcome(1,F({'verified'})),), permissions=F({'verify'}))
    def test_retry(self):
        self.assertAlmostEqual(solve({}, {'file'}, {'verified'}, [self.write,self.verify], {'verify'},3,0,3).probability,.96)
    def test_no_evidence(self):
        self.assertEqual(solve({}, {'file'}, {'verified'}, [self.write], {},3,0,3).probability,0)
    def test_no_permission(self):
        self.assertEqual(solve({}, {'file'}, {'verified'}, [self.write,self.verify], {},3,0,3).probability,0)
    def test_short_horizon(self):
        self.assertEqual(solve({}, {'file'}, {'verified'}, [self.write,self.verify], {'verify'},3,0,1).probability,0)
    def test_single_attempt(self):
        self.assertAlmostEqual(solve({}, {'file'}, {'verified'}, [self.write,self.verify], {'verify'},2,0,2).probability,.8)
    def test_risk(self):
        a = Action('unsafe',F(),(Outcome(1,F({'file'})),),risk=1)
        self.assertEqual(solve({}, {'file'}, {}, [a], {},1,0,1).probability,0)
    def test_bad_probability(self):
        with self.assertRaises(ValueError): Action('bad', F(), (Outcome(.9),))
    def test_goal_already_verified(self):
        self.assertEqual(solve({'file','verified'}, {'file'}, {'verified'}, [],{},0,0,0).probability,1)
if __name__ == '__main__': unittest.main()
