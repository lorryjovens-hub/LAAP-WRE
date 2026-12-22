import unittest
from wre import Capability, plan
F = frozenset
class ReachabilityTests(unittest.TestCase):
    def test_multi_step(self):
        caps = [Capability('a', F({'start'}), F({'mid'})), Capability('b', F({'mid'}), F({'done'}))]
        self.assertEqual(plan({'start'}, {'done'}, caps, {}, 2, 0).actions, ('a','b'))
    def test_permission(self):
        caps = [Capability('restricted', F(), F({'done'}), permissions=F({'admin'})), Capability('allowed', F(), F({'done'}), cost=2)]
        self.assertEqual(plan({}, {'done'}, caps, {}, 2, 0).actions, ('allowed',))
    def test_budget(self):
        self.assertIsNone(plan({}, {'done'}, [Capability('a', F(), F({'done'}), cost=2)], {}, 1, 0))
    def test_risk(self):
        self.assertIsNone(plan({}, {'done'}, [Capability('a', F(), F({'done'}), risk=1)], {}, 1, 0))
    def test_alternative_risk_path(self):
        caps = [Capability('cheap', F(), F({'mid'}), risk=1), Capability('safe', F(), F({'mid'}), cost=2), Capability('finish', F({'mid'}), F({'done'}), risk=1)]
        self.assertEqual(plan({}, {'done'}, caps, {}, 3, 1).actions, ('safe','finish'))
    def test_delete_effect(self):
        caps = [Capability('use', F({'token'}), F({'done'}), removes=F({'token'}))]
        self.assertNotIn('token', plan({'token'}, {'done'}, caps, {}, 1, 0).final_state)
    def test_initial_goal(self):
        self.assertEqual(plan({'done'}, {'done'}, [], {}, 0, 0).actions, ())
    def test_invalid(self):
        with self.assertRaises(ValueError): Capability('bad', F(), F(), cost=0)
if __name__ == '__main__': unittest.main()
