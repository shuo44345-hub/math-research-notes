#!/usr/bin/env python3
"""Exact arithmetic incidence regression; not a proof by finite samples."""
from collections import Counter, defaultdict
from itertools import combinations

def make(j):
    k = 6*j+2
    n = 3*k+1
    V = defaultdict(set)
    # Each line of one color follows k consecutive sectors, starting at
    # 2a, with alternating reflected wedge copies. Opposite ends go to
    # the projective ideal point of direction 2a mod k.
    for a in range(k):
        for h in range(1,k):
            ray = (2*a+h)%(2*k)
            i = min(h,k-h)
            for color in (0,1):
                if color==1 and i%3==0 and i//3<=j:
                    bounce = ('R',i//3)
                else:
                    bounce = (('R','B')[color],i)
                V['mirror',ray,bounce].update((ray%k,k*(1+color)+a))
    # Berman/LPS pattern: in the interior of each wedge, blue beam
    # segment 3i-1 crosses red beam segment i, i=1,...,j.
    for t in range(2*k):
        def line_index(s):
            h = s-1
            if (t-h)%2:
                h = k-s
            assert (t-h)%2==0
            return ((t-h)%(2*k))//2
        for i in range(1,j+1):
            V['interior',t,i].update((k+line_index(i),2*k+line_index(3*i-1)))
    for d in range(k):
        V['infinity',d].update((d,3*k))
    for a in range(k):
        V['infinity',(2*a)%k].update((k+a,2*k+a))
    return n,k,V

def check_vertices(n,V):
    counts = [0]*n
    pair = Counter()
    hist = Counter()
    for S in V.values():
        assert len(S)>=2 and min(S)>=0 and max(S)<n
        hist[len(S)]+=1
        for x in S:
            counts[x]+=1
        pair.update(combinations(sorted(S),2))
    assert len(pair)==n*(n-1)//2
    assert all(i==1 for i in pair.values())
    return counts,dict(sorted(hist.items()))

def main():
    for j in range(1,13):
        n,k,V=make(j)
        # Check full old arrangement before surgery.
        W=dict(V)
        W['central',]=set(range(k))
        old,old_hist=check_vertices(n,W)
        assert max(old)<=8*j+2
        ext=[0]*k
        for S in V.values():
            for a in S:
                if a<k:
                    ext[a]+=1
        assert max(ext)<=5*j+5
        assert max(map(len,V.values()))<=10
        # New disk from the distinct-label cyclic deltoid identity:
        for a,h in combinations(range(k),2):
            t=(-a-h)%k
            S=tuple(sorted({a,h,t}))
            V['new_disk',S].update(S)
        new,hist=check_vertices(n,V)
        assert old[k:]==new[k:]
        assert max(new)<=8*j+7
        assert max(hist)<=10
        if j>=8:
            assert 17*max(new)<=8*n
        print(f"j={j:2d} n={n:3d} pairs={n*(n-1)//2:6d} old_max={max(old):3d} axis_out={max(ext):3d} new_axis={max(new[:k]):3d} beam_inf={max(new[k:]):3d} mult={max(hist)} hist={hist}")
    print("PASS: pair uniqueness, all bounds, unchanged exterior nonmirror counts.")
if __name__=='__main__':
    main()
