"""Deterministic propositional planning, bounded by additive cost/risk.
Risk is an abstract additive research budget, not a physical risk probability.
"""
from dataclasses import dataclass
from heapq import heappop, heappush
from itertools import count

@dataclass(frozen=True)
class Capability:
    name: str
    requires: frozenset[str]
    adds: frozenset[str]
    removes: frozenset[str] = frozenset()
    permissions: frozenset[str] = frozenset()
    cost: int = 1
    risk: int = 0

    def __post_init__(self):
        if not self.name or type(self.cost) is not int or self.cost <= 0:
            raise ValueError('name and positive integer cost required')
        if type(self.risk) is not int or self.risk < 0 or self.adds & self.removes:
            raise ValueError('nonnegative integer risk and disjoint effects required')

@dataclass(frozen=True)
class Plan:
    actions: tuple[str, ...]
    final_state: frozenset[str]
    cost: int
    risk: int

def plan(initial, goal, capabilities, permissions, budget: int, risk_budget: int):
    """Return lowest-cost feasible symbolic plan, or None; never executes actions."""
    if any(type(v) is not int or v < 0 for v in (budget, risk_budget)):
        raise ValueError('budgets must be nonnegative integers')
    initial, goal, permissions = map(frozenset, (initial, goal, permissions))
    caps = tuple(capabilities)
    if len({c.name for c in caps}) != len(caps):
        raise ValueError('capability names must be unique')
    serial = count()
    heap = [(0, 0, next(serial), initial, ())]
    best = {(initial, 0): 0}
    while heap:
        cost, risk, _, state, path = heappop(heap)
        if best.get((state, risk)) != cost:
            continue
        if goal <= state:
            return Plan(path, state, cost, risk)
        for cap in caps:
            if not cap.permissions <= permissions or not cap.requires <= state:
                continue
            nc, nr = cost + cap.cost, risk + cap.risk
            if nc > budget or nr > risk_budget:
                continue
            ns = (state - cap.removes) | cap.adds
            if nc >= best.get((ns, nr), float('inf')):
                continue
            best[(ns, nr)] = nc
            heappush(heap, (nc, nr, next(serial), ns, path + (cap.name,)))
    return None
