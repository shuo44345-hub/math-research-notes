#!/usr/bin/env python3
"""Exact finite regression checks; not a proof or exhaustive tree census."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import random

rng = random.Random(1404096)

def norm(h):
    z = min(h)
    return tuple(x-z for x in h)

def graph(parent):
    g = [[] for _ in parent]
    for v in range(1, len(parent)):
        u = parent[v]
        g[u].append(v)
        g[v].append(u)
    return g

def heights(parent):
    for s in product((-1,1), repeat=len(parent)-1):
        h = [0]
        for v,u in enumerate(parent[1:],1):
            h.append(h[u]+s[v-1])
        yield tuple(h)

def lift(h, U, delta=2):
    h = list(h)
    for v in U:
        h[v] += delta
    return norm(h)

def mins(h):
    return [v for v,x in enumerate(h) if x==0]

def diameter(parent):
    G=graph(parent)
    ans=0
    for root in range(len(G)):
        stack=[(root,-1,0)]
        while stack:
            u,p,d=stack.pop()
            ans=max(ans,d)
            stack.extend((v,u,d+1) for v in G[u] if v!=p)
    return ans

def hom(parent, H):
    g=graph(parent)
    h = [[1]*len(H) for _ in g]
    for v in range(len(g)-1,0,-1):
        u=parent[v]
        h[u]=[a*sum(h[v][j] for j in H[i]) for i,a in enumerate(h[u])]
    return sum(h[0])

def hosts(n):
    P=graph([-1]+list(range(n-1)))
    D=graph([-1]+list(range(n-2))+[1])
    return P,D

def new_half(k,m):
    p=[-1]+list(range(k))
    dep=list(range(k+1))
    while len(p)<m:
        u=rng.choice([i for i,d in enumerate(dep) if d<k])
        p.append(u)
        dep.append(dep[u]+1)
    return p

def glue(A,B):
    return A+[0]+[len(A)+x for x in B[1:]]

def check_triple(parent,k):
    dep=[0]
    for v,u in enumerate(parent[1:],1):
        dep.append(dep[u]+1)
    g=graph(parent)
    deep=[i for i,d in enumerate(dep) if d==k]
    pp=set(parent[i] for i in deep)
    a=b=c=0
    H=list(heights(parent))
    for h in H:
        X=sum(h[i]==-k for i in deep)
        Z=sum(h[i]==1-k for i in pp)
        a+=(X==0); b+=2**X; c+=(X==0)*2**Z
    q,M,W=(Q(t,len(H)) for t in (a,b,c))
    V=[None]*len(parent)
    for v in reversed(range(len(parent))):
        if dep[v]==k: continue
        if dep[v]==k-1:
            f=sum(parent[z]==v for z in deep)
            V[v]=(Q(1,2)**f,Q(3,2)**f,Q(2)**(1-f)) if f else (Q(1),)*3
        else:
            vq=vM=vW=Q(1)
            for u in g[v]:
                if parent[u]!=v: continue
                q0,M0,W0=V[u]
                vq*=(1+q0)/2; vM*=(1+M0)/2; vW*=(1+W0)/2
            V[v]=(vq,vM,vW)
    assert V[0]==(q,M,W)
    assert 0<q<=W<=1 and M+W+q>=3 and M*W>=(3-W)/2
    assert (M+q-2)*(q+W)>=(1-W)**2
    return len(H)

def check_lifts(parent,H,L):
    G=graph(parent)
    low={h for h in H if max(h)<=L}
    S=sum(2**h.count(0)-2 for h in low)
    charge=[Counter(),Counter(),Counter()]
    repeated=0
    for h in low:
        b=h.count(0)
        if b>1:
            repeated+=1; continue
        v=h.index(0); g=lift(h,[v])
        assert g in low
        C=[i for i,x in enumerate(g) if x==1 and all(g[j]==0 for j in G[i])]
        assert v in C and lift(g,[v],-2)==h
        if len(C)>=2:
            out=lift(g,C,-2)
            assert out in low and set(mins(out))==set(C)
            assert lift(out,mins(out))==g
            charge[0][out]+=1
        elif g.count(0)>1:
            charge[1][g]+=1
        else:
            u=g.index(0)
            assert G[v]==[u]
            out=lift(g,[u])
            assert out in low and out.count(0)>=2 and v in mins(out)
            assert lift(lift(out,[u],-2),[v],-2)==h
            charge[2][out]+=1
    assert 2*repeated<=S
    for out,c in charge[0].items(): assert c<=2**out.count(0)-2
    for out,c in charge[1].items(): assert c==1 and out.count(0)>=2
    for out,c in charge[2].items(): assert c<=out.count(0)
    assert len(low)<=3*S
    return len(low),sum(charge[0].values()),sum(charge[1].values()),sum(charge[2].values())

nc=ht=tr=0
for k in (2,3,4,5):
    for _ in range(20):
        # Both halves have depth k, but independently varied branching and size.
        # No distinct-parent restriction.
        m1=k+1+rng.randrange(4)
        m2=k+1+rng.randrange(4)
        A=new_half(k,m1); B=new_half(k,m2); n=2*k+2
        tr+=check_triple(A,k)+check_triple(B,k)
        T=glue(A,B)
        assert diameter(T)==n-1
        P,D=hosts(n)
        S=loss=0
        for h in heights(T):
            span=max(h)-min(h)
            if span==n-1: loss+=1
            if span<=n-2: S+=2**h.count(min(h))-2
            ht+=1
        assert hom(T,D)-hom(T,P)==S-loss>=0
        nc+=1
print("Boundary-diameter sources:",nc,"complete orientations:",ht,"half orientations:",tr,"PASS")

nt=assignments=windows=0; totals=[0,0,0,0]
for m in range(3,12):
    examples=[[-1]+[0]*(m-1),[-1]+list(range(m-1))]
    examples += [[-1]+[rng.randrange(v) for v in range(1,m)] for _ in range(16)]
    for parent in examples:
        H={norm(h) for h in heights(parent)}
        assert len(H)==2**(m-1)
        assignments+=len(H);nt+=1
        for L in range(2,7):
            result=check_lifts(parent,H,L)
            totals=[x+y for x,y in zip(totals,result)]
            windows+=1
print("Lift-regression sources:",nt,"complete orientations:",assignments,"cutoffs:",windows,"PASS")
print("Low configurations / one-lift multi-candidate / single-candidate / double-lift:",*totals)
