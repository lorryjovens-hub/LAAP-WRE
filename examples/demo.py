from wre.stochastic import Action, Outcome, solve
F=frozenset
actions=[Action('write',F(),(Outcome(.8,F({'file'})),Outcome(.2))),Action('verify',F({'file'}),(Outcome(1,F({'verified'})),),permissions=F({'verify'}))]
for budget in (2,3):
    policy=solve({}, {'file'}, {'verified'}, actions, {'verify'}, budget,0,budget)
    print(f'budget={budget}: verified reachability={policy.probability:.2f}')
