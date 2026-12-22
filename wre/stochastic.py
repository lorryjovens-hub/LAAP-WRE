"""Finite-horizon fully observed stochastic planning, not a physical controller."""
from dataclasses import dataclass
from functools import lru_cache
from math import isclose, isfinite

@dataclass(frozen=True)
class Outcome:
    probability: float
    adds: frozenset[str] = frozenset()
    removes: frozenset[str] = frozenset()

    def __post_init__(self):
        if not isfinite(self.probability) or not 0 < self.probability <= 1 or self.adds & self.removes:
            raise ValueError('invalid outcome')

@dataclass(frozen=True)
class Action:
    name: str
    requires: frozenset[str]
    outcomes: tuple[Outcome, ...]
    permissions: frozenset[str] = frozenset()
    cost: int = 1
    risk: int = 0

    def __post_init__(self):
        if not self.name or not self.outcomes or not isclose(sum(o.probability for o in self.outcomes), 1, rel_tol=0, abs_tol=1e-12):
            raise ValueError('outcome probabilities must sum to one')
        if type(self.cost) is not int or self.cost <= 0 or type(self.risk) is not int or self.risk < 0:
            raise ValueError('invalid cost/risk')

@dataclass(frozen=True)
class Policy:
    probability: float
    action: str | None = None
    branches: tuple[tuple[float, 'Policy'], ...] = ()

def solve(initial, goal, evidence, actions, permissions, budget, risk_budget, horizon):
    """Exact finite-horizon DP; evidence predicates must come from trusted modeled verification.

    All branches obey additive budgets. Assumes fully observable state and known
    outcome distributions; does not estimate real-world reliability or execute tools.
    """
    if any(type(v) is not int or v < 0 for v in (budget, risk_budget, horizon)):
        raise ValueError('nonnegative integer budgets and horizon required')
    initial, goal, evidence, permissions = map(frozenset, (initial, goal, evidence, permissions))
    actions = tuple(sorted(actions, key=lambda a: a.name))
    if len({a.name for a in actions}) != len(actions):
        raise ValueError('duplicate action names')
    target = goal | evidence

    @lru_cache(None)
    def dp(state, b, r, h):
        if target <= state:
            return Policy(1.0)
        best = Policy(0.0)
        if h == 0:
            return best
        for a in actions:
            if not a.requires <= state or not a.permissions <= permissions or a.cost > b or a.risk > r:
                continue
            branches = tuple((o.probability, dp((state - o.removes) | o.adds, b-a.cost, r-a.risk, h-1)) for o in a.outcomes)
            value = min(1.0, sum(p * child.probability for p, child in branches))
            if value > best.probability + 1e-12:
                best = Policy(value, a.name, branches)
        return best
    return dp(initial, budget, risk_budget, horizon)
