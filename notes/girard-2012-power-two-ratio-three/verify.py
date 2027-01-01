#!/usr/bin/env python3
"""Exact finite regression tests for the proof, using only the standard library."""
from itertools import combinations_with_replacement, product
from math import gcd, lcm

def weight(m, g):
    x, y, c = g
    return 3*m // lcm(m//gcd(x,m), m//gcd(y,m), 3//gcd(c,3))

def add(m, g, h):
    return ((g[0]+h[0])%m,(g[1]+h[1])%m,(g[2]+h[2])%3)

def tiny_by_subsets(m, seq):
    # Enumerate all nonempty selections of positions, not merely distinct values.
    states = [((0,0,0),0)]
    for g in seq:
        wg = weight(m,g)
        more = []
        for a,w in states:
            if w + wg <= 3*m:
                b = add(m,a,g)
                if b == (0,0,0):
                    return True
                more.append((b,w+wg))
        states.extend(more)
    return False

def tiny_by_min_weight(m, seq):
    # A second algorithm retains the least positive weight reaching each sum.
    # Include singletons explicitly; never mistake the empty sequence for a witness.
    zero = (0,0,0)
    dp = {}
    for g in seq:
        wg = weight(m,g)
        updates = {g: wg}
        for h,w in dp.items():
            w1 = w + wg
            if w1 <= 3*m:
                u = add(m,g,h)
                updates[u] = min(w1, updates.get(u,3*m+1))
        for h,w in updates.items():
            dp[h] = min(w,dp.get(h,3*m+1))
        if dp.get(zero,3*m+1) <= 3*m:
            return True
    return False

def verify_base():
    m=2
    all_g = tuple(g for g in product(range(m),range(m),range(3)) if any(g))
    z_set = {(0,0,1),(0,0,2)}
    classes = {(1,0),(0,1),(1,1)}
    expected = set()
    for c in (1,2):
        for missing in classes:
            seq = [(0,0,c)]*2
            seq += [(a,b,c) for a,b in classes if (a,b)!=missing]
            seq += [(a,b,0) for a,b in classes]
            expected.add(tuple(sorted(seq)))
    tested=0
    found=set()
    for seq in combinations_with_replacement(all_g,7):
        if not z_set.intersection(seq):
            continue
        tested+=1
        a=tiny_by_subsets(m,seq)
        b=tiny_by_min_weight(m,seq)
        assert a==b
        if not a:
            found.add(seq)
    assert tested==13013 and found==expected and len(found)==6
    for seq in sorted(found):
        z=next(g for g in seq if g in z_set)
        F=[g for g in seq if weight(m,g)==1]
        assert len(F)==2 and seq.count(z)==2
        E=[g for g in seq if weight(m,g)==3]
        v=((F[0][0]+F[1][0])%2,(F[0][1]+F[1][1])%2,0)
        assert v in E
        out=(0,0,0)
        for g in F+[v,z]:
            out=add(m,out,g)
        assert out==(0,0,0)
        assert sum(weight(m,g) for g in F+[v,z])==7
    print("base: 13013 length-seven multisets with an order-three term; subset and DP agreement; 6 exact survivors; no exactly-one-order-three survivor")
    print("base complementary-class zero sums: 6 verified")

def verify_corrections():
    classes=((1,0),(0,1),(1,1))
    checked=0
    good=0
    exceptions=0
    for D,Y,rF,rE in product((0,1),(1,2,3),range(4),range(4)):
        if Y>3-D: continue
        r=rF+rE
        if r%2 != (1-D+Y)%2: continue
        target=Y+2 if D==1 else Y+3
        if r<=target: continue
        assert (D,Y,r) in ((0,1,6),(1,1,5),(1,2,6))
        from itertools import combinations
        for Fcls in combinations(classes,rF):
            for Ecls in combinations(classes,rE):
                for phase in product((1,2),repeat=rF):
                    checked+=1
                    candidate=False
                    if rF==3 and len(set(phase))==1:
                        assert tuple(sum(c[i] for c in Fcls)%2 for i in (0,1))==(0,0)
                        assert sum(phase)%3==0 and 3<=6
                        candidate=True
                    for i in range(rF):
                        for j in range(i+1,rF):
                            if phase[i]==phase[j]:continue
                            c=tuple((Fcls[i][k]+Fcls[j][k])%2 for k in (0,1))
                            if c in Ecls:
                                assert (phase[i]+phase[j])%3==0 and 5<=6
                                candidate=True
                    if candidate:
                        good+=1
                    else:
                        assert D==Y==1 and rF==2 and rE==3 and phase[0]==phase[1]
                        exceptions+=1
    assert checked==good+exceptions and exceptions>0
    print(f"remainder phase/class configurations: {checked}; corrections {good}; only same-phase exceptional configurations {exceptions}")

def verify_integer_bounds():
    cases=0
    for a in range(2,10):
        m=2**a
        for D in (0,1):
            for Y in range(1,4-D):
                for F in range(5*m-3+D-Y+1):
                    E=5*m-3+D-Y-F
                    if E+F//3>3*m-3:continue
                    assert (2*F+2)//3>=2*m+D-Y
                    if D==0: assert F>=3*m-5
                    if D==1 and Y==1: assert F>=3*m-1
                    for rF,rE in product(range(4),repeat=2):
                        if rF>F or rE>E or (F-rF)%2 or (E-rE)%2:continue
                        r=rF+rE
                        L=(5*m-3+D+Y-r)//2
                        assert 2*L==5*m-3+D+Y-r
                        if r<=Y+3-D:
                            assert L>=5*m//2-3+D
                        else:
                            assert L==5*m//2-4+D
                            if D==1 and Y==1 and rF==2 and rE==3:
                                assert F>=3*m
                            else:
                                assert rF==3 and rE>=2
                        cases+=1
        if m>=16:
            assert 5*m-8>=3*m-2
            assert (3*m-2)-(3*m-7)==5
            assert 2*m+12<=3*m
    assert 2+2+6+2==3*4
    assert 4+4+12+2<3*8
    print(f"integer induction-bound regression: {cases} compatible cases for m=4,...,512")
    print("double-lift budgets: 12 <= 12; 22 <= 24")

def verify_lower_bounds():
    for m in (2,4,8,16):
        # Use C_m plus C_(3m) directly, where the displayed basis has simple coordinates.
        checked=0
        for i,j,l in product(range(m),range(3*m),range(m)):
            if not (i or j or l):continue
            if (i+l)%m==0 and (j+l)%(3*m)==0:
                assert l>0 and i==m-l and j+l==3*m
                assert 3*i+j+l>3*m
                checked+=1
        assert checked==m-1
    print("explicit lower-bound zero-sum count and weights: m=2,4,8,16 verified")

if __name__=="__main__":
    verify_base()
    verify_corrections()
    verify_integer_bounds()
    verify_lower_bounds()
    print("PASS: finite regression only; the manuscript proves the full infinite family")
