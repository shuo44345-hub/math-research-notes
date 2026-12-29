#!/usr/bin/env python3
"""All relative endpoint orders at n<=4; exact finite checks, not a proof of asymptotics."""
from fractions import Fraction
from itertools import permutations
from math import comb, factorial

def check(n):
    total=fail=sum_u=no_high=central_events=0
    expected_nohigh=Fraction(0)
    s=2*n+1
    for p in permutations(range(2*n)):
        r=[0]*(2*n)
        for rank,label in enumerate(p,1):
            r[label]=rank
        x=r[:n]; e=r[n:] # e=1-y after an increasing numerical rank realisation
        y=[s-i for i in e]
        high=[x[i]>e[i] for i in range(n)]
        uni=[all(x[i]>e[j] or x[j]>e[i] for j in range(n) if j!=i)
             for i in range(n)]
        U=sum(uni)
        folded=[(min(x[i],e[i]),s-max(x[i],e[i])) for i in range(n)]
        def minima(I):
            return [i for i in I if not any(folded[j][0]<folded[i][0]
                           and folded[j][1]<folded[i][1] for j in I if i!=j)]
        lower_records=minima(range(n))
        for i in range(n):
            if high[i]:
                assert uni[i]==(not any(not high[j] and folded[j][0]<folded[i][0]
                     and folded[j][1]<folded[i][1] for j in range(n) if i!=j))
        flag=not any(uni[i] and high[i] for i in range(n))
        assert flag==all(not high[i] for i in lower_records)
        no_high+=flag
        expected_nohigh+=Fraction(1,2**len(lower_records))
        Q=[i for i,(a,b) in enumerate(folded) if 2*a<s and 2*b<s]
        if len(Q)>=2 and all(not high[i] for i in minima(Q)):
            Qs=sorted(Q,key=lambda i:folded[i][0])
            u=min(folded[i][0] for i in Q)
            v=min(folded[i][1] for i in Q)
            if not high[Qs[1]] and all(
                (folded[i][0]*2>s and folded[i][1]>v) or
                (folded[i][1]*2>s and folded[i][0]>u)
                for i in range(n) if i not in Q):
                central_events+=1
                assert U==0
        total+=1;sum_u+=U;fail+=(U==0)
    H=sum(Fraction(1,i) for i in range(1,n+1))
    a=Fraction(comb(2*n,n),4**n)
    assert total==factorial(2*n)
    assert Fraction(sum_u,total)==H
    assert Fraction(fail,total)<=a
    assert expected_nohigh==no_high
    print(f"n={n} orders={total} E(U)={Fraction(sum_u,total)} no_universal={Fraction(fail,total)} no_high_universal={Fraction(no_high,total)} upper={a} central_arm_event_orders={central_events}")
for n in range(1,5):check(n)
print("PASS: all exact structural and probability identities checked on these endpoint orders.")
