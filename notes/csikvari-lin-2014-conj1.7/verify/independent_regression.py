#!/usr/bin/env python3
"""Small independent regression of the height identity, 3S grouping, and
the central-edge half-tree inequalities. No exhaustive large-instance claim."""
from itertools import product
from collections import Counter
from fractions import Fraction as F
from random import Random

def adj_from_par(par):
    adj=[[] for _ in par]
    for v,p in enumerate(par):
        if v: adj[v].append(p); adj[p].append(v)
    return adj

def heights(par):
    for signs in product((-1,1),repeat=len(par)-1):
        h=[0]*len(par)
        for v,s in enumerate(signs,1): h[v]=h[par[v]]+s
        yield tuple(h)

def normalize(h):
    mn=min(h)
    return tuple(v-mn for v in h)

def lift(h):
    return normalize([v+2 if v==0 else v for v in h])

def hom(par,adj):
    a=[None]*len(par)
    for v in reversed(range(len(par))):
        if a[v] is None: a[v]=[1]*len(adj)
        if v:
            p=par[v]
            if a[p] is None: a[p]=[1]*len(adj)
            for i,ns in enumerate(adj): a[p][i]*=sum(a[v][j] for j in ns)
    return sum(a[0])

def hosts(n):
    P=adj_from_par([-1]+list(range(n-1)))
    D=[[] for _ in range(n)]
    for u,v in [(0,2),(1,2)]+[(i,i+1) for i in range(2,n-1)]:
        D[u].append(v);D[v].append(u)
    return P,D

def check_low(par,n):
    allh=[normalize(h) for h in heights(par)]
    L=[h for h in allh if max(h)<=n-2]
    S=sum(2**h.count(0)-2 for h in L)
    bad=sum(max(h)==n-1 for h in allh)
    P,D=hosts(n)
    assert hom(par,D)-hom(par,P)==S-bad
    adj=adj_from_par(par)
    if len(par)<3:return len(allh)
    c2=Counter(); c1r=Counter(); c1u=Counter(); reps=0
    for h in L:
        if h.count(0)>=2: reps+=1;continue
        g=lift(h)
        C=[i for i,x in enumerate(g) if x==1 and all(g[j]==0 for j in adj[i])]
        assert C
        if len(C)>=2:
            u=normalize([v-2 if i in C else v for i,v in enumerate(g)])
            assert u in L and u.count(0)==len(C) and lift(u)==g
            c2[u]+=1
        elif g.count(0)>=2:
            assert g in L;c1r[g]+=1
        else:
            gg=lift(g);assert gg in L and gg.count(0)>=2
            c1u[gg]+=1
    assert 2*reps<=S
    assert all(c<=2**g.count(0)-2 for g,c in c2.items())
    assert all(c<=1 for c in c1r.values())
    assert all(c<=g.count(0) for g,c in c1u.items())
    assert len(L)<=3*S
    return len(allh)

def rooted(par,k):
    depth=[0]*len(par)
    for v in range(1,len(par)):depth[v]=1+depth[par[v]]
    assert max(depth)<=k
    deepest=[v for v in range(len(par)) if depth[v]==k]
    parents=set(par[v] for v in deepest)
    M=W=q=0; states=[]
    for h in heights(par):
        X=sum(h[v]==-k for v in deepest)
        Z=sum(h[v]==1-k for v in parents)
        M+=2**X
        if X==0:W+=2**Z;q+=1
        states.append((h,X,Z))
    count=len(states)
    M,W,q=F(M,count),F(W,count),F(q,count)
    assert M+W+q>=3 and q<=W<=1 and M>=1
    if k>=2: assert M*W>=1+F(1,2)*(1-W)
    a=M+q-2;p=1-q;w=W-q
    if k>=2:assert a*(q+W)>=(1-W)**2
    return (M,W,q,a,p,w,states)

def central(A,B,k):
    n=2*k+2
    ma,wa,qa,aa,pa,xa,sa=rooted(A,k)
    mb,wb,qb,ab,pb,xb,sb=rooted(B,k)
    S=bad=0; c1=c2=0
    for ha,Xa,Za in sa:
        for hb,Xb,Zb in sb:
            plus=normalize(ha+tuple(1+v for v in hb))
            minus=normalize(ha+tuple(-1+v for v in hb))
            for h in (plus,minus):
                if max(h)==n-1:bad+=1
                elif max(h)<=n-2:S+=2**h.count(0)-2
            if Xa>0 and max(hb)<k:
                assert max(plus)<=n-2;c1+=2**plus.count(0)-2
            if Xa==0 and Xb>0:
                assert max(plus)<=n-2 and plus.count(0)>=Za+Xb
                c2+=2**plus.count(0)-2
    E=len(sa)*len(sb)
    assert F(c1,E)==aa*qb
    assert F(c2,E)>=ab*wa+2*xa*pb
    bound=aa*(qb+wb)+ab*(qa+wa)+2*xa*pb+2*xb*pa
    assert F(S,E)>=bound>=2*pa*pb==F(bad,E)
    join=A+[0]+[p+len(A) for p in B[1:]]
    P,D=hosts(n)
    assert hom(join,D)-hom(join,P)==S-bad
    return 2*E

rng=Random(927)
low_assignments=0; nt=0
for m in range(1,12):
    for _ in range(7):
        par=[-1]+[rng.randrange(i) for i in range(1,m)]
        for n in (6,8,10,14):
            low_assignments+=check_low(par,n);nt+=1
print("PASS height identities and exact 3S charge groups",nt,"tree/host pairs;",low_assignments,"orientation instances")

def make_half(k,m):
    par=[-1]+list(range(k)); d=list(range(k+1))
    while len(par)<m:
        p=rng.choice([v for v in range(len(par)) if d[v]<k])
        par.append(p);d.append(d[p]+1)
    return par

nc=0; cnt=0
for k in range(2,5):
    for m in range(k+1,k+5):
        A=make_half(k,m);B=make_half(k,k+3)
        cnt+=central(A,B,k);nc+=1
# Explicit many siblings at depth k on both sides, not in the weaker distinct-parent class.
cnt+=central([-1,0,1,1,1],[-1,0,1,1,1],2);nc+=1
print("PASS central-edge exact case contributions",nc,"pairs of halves;",cnt,"orientation instances")
