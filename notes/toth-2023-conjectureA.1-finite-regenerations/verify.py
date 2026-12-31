#!/usr/bin/env python3
"""Deterministic regression checks; the general proofs are in README.md."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random

def neighbors(v, degree):
    return ([v[:-1]] if v else []) + [
        v+(j,) for j in range(degree(v)-bool(v))
    ]

def dist(u,v):
    k=0
    while k<min(len(u),len(v)) and u[k]==v[k]:
        k+=1
    return len(u)+len(v)-2*k

def paths(degree, start, n):
    def rec(vs, pr):
        if len(vs)==n+1:
            yield vs,pr
            return
        for w in neighbors(vs[-1],degree):
            yield from rec(vs+(w,), pr/degree(vs[-1]))
    yield from rec((start,),F(1))

def stats(vs):
    a=Counter(tuple(sorted((v,w))) for v,w in zip(vs,vs[1:]))
    r=sum(x==1 for x in a.values())
    word=tuple(dist(vs[0],w)-dist(vs[0],v) for v,w in zip(vs,vs[1:]))
    b=word.count(-1)
    assert r>=len(word)-3*b
    return r,word,a

def law(degree,start,n):
    h=defaultdict(F)
    f=defaultdict(F)
    words=defaultdict(F)
    total=0
    for vs,pr in paths(degree,start,n):
        r,w,_=stats(vs)
        total+=1
        h[r]+=pr
        words[w]+=pr
        if r==0:
            f[w]+=pr
    assert sum(h.values())==1
    return h,f,words,total

def spherical(seq):
    return lambda v: seq[min(len(v),len(seq)-1)]

def uneven(v):
    if not v:
        return 5
    # Below the root the degree increases along each edge, not necessarily
    # equally at a given level; bounded for the finite regression.
    return min(5,3+sum(j%2 for j in v))

def legal_words(n):
    def rec(w,height):
        if len(w)==n:
            yield w
            return
        yield from rec(w+(1,),height+1)
        if height:
            yield from rec(w+(-1,),height-1)
    yield from rec((),0)

def token_tree(word):
    stack=[0]
    parents=[None]
    depths=[0]
    for s in word:
        if s==1:
            parents.append(stack[-1])
            depths.append(len(stack))
            stack.append(len(parents)-1)
        else:
            stack.pop()
    return parents,depths,stack

def aux_law(word,degree):
    parents,depths,stack=token_tree(word)
    final=set(stack[1:])
    hist=defaultdict(F); failure=F(0); wfail=F(0); total=0
    bound_weight=F(1)
    for t in range(1,len(parents)):
        if depths[t]==1:
            w=F(1) if t in final else F(1,3)
        else:
            w=F(2,3) if t in final else F(2,9)
        bound_weight*=w
    def rec(images,pr,weight):
        nonlocal failure,wfail,total
        t=len(images)
        if t==len(parents):
            r=sum(sum(images[i]==images[f] for i in range(1,t)
                      if depths[i]==depths[f])==1 for f in stack[1:])
            hist[r]+=pr
            total+=1
            if r==0:
                assert weight<=bound_weight
                failure+=pr
                wfail+=pr*weight
            return
        v=images[parents[t]]
        p=F(1,degree(v))
        q=1-p if v else F(1)
        children=[y for y in neighbors(v,degree) if len(y)==len(v)+1]
        for y in children:
            g=q if t in final else q/degree(y)
            rec(images+[y],pr/len(children),weight*g)
    rec([()],F(1),F(1))
    assert sum(hist.values())==1
    return hist, failure, wfail, total

def tails_ge(a,b,n):
    return all(sum(a.get(j,0) for j in range(r,n+1))>=
               sum(b.get(j,0) for j in range(r,n+1)) for r in range(n+1))

cubic=lambda v:3
walks=words_checked=aux_mappings=0
for n in range(8):
    h0,f0,w0,c0=law(cubic,(),n)
    walks+=c0
    aux0={}
    for w in legal_words(n):
        h,f,wf,c=aux_law(w,cubic)
        assert wf==f0[w]
        aux0[w]=(h,f)
        aux_mappings+=c
    for degree in [spherical([4]),spherical([5,3,4,5]),
                   spherical([3,4,5]),uneven]:
        h,f,weights,c=law(degree,(),n)
        walks+=c
        assert h[0]<=h0[0]
        for w in legal_words(n):
            ah,af,wf,c=aux_law(w,degree)
            aux_mappings+=c
            words_checked+=1
            assert wf==f[w]
            assert af<=aux0[w][1]
            assert f[w]<=f0[w]
            assert tails_ge(ah,aux0[w][0],n)
print('Rooted degree comparison:',walks,'walks,',words_checked,
      'word comparisons,',aux_mappings,'auxiliary mappings')

# The exact graph-map partition, checked on finite walks of a source tree.
def degree6(v):
    return 6
def target_map(source_degree,d,depth):
    result={():()}
    frontier=[()]
    for _ in range(depth):
        new=[]
        for v in frontier:
            z=result[v]
            possible=neighbors(z,lambda _:d)
            quota={w:source_degree(v)//d for w in possible}
            if v:
                quota[result[v[:-1]]]-=1
            slots=[w for w in possible for _ in range(quota[w])]
            children=[w for w in neighbors(v,source_degree) if len(w)>len(v)]
            assert len(slots)==len(children)
            for w,target in zip(children,slots):
                result[w]=target
                new.append(w)
        frontier=new
    return result
image=target_map(degree6,3,5)
proj=defaultdict(F); count=0
for vs,pr in paths(degree6,(),5):
    rv,_,_=stats(vs)
    target=tuple(image[v] for v in vs)
    rt,w,_=stats(target)
    assert rv>=rt
    proj[(target,rt)]+=pr
    count+=1
assert proj=={(vs,stats(vs)[0]):pr for vs,pr in paths(cubic,(),5)}
print('Equitable graph-map projection:',count,'source walks')

# Actual walks on a tree with only the central degree different.
tested=0
for n in range(8):
    for start in [(),(0,),(0,0)]:
        h0,_,_,c0=law(cubic,start,n)
        tested+=c0
        for D in (4,5,6,7):
            h,_,_,c=law(lambda v,D=D: D if not v else 3,start,n)
            tested+=c
            assert h[0]<=h0[0]
            if not start or D>=6:
                assert tails_ge(h,h0,n)
print('Single-exception actual walks:',tested)

# Exact probabilities and the CDF crossing in the strong high-degree proof.
assert 243<4*61 and 9*57>8*61
bin_checks=0
for m in range(1,61):
    cm=comb(3*m+1,m)
    assert cm*4**m<=27**m
    assert 4*3*(3*m+4)*(3*m+2)<27*(2*m+3)*(2*m+2)
    J=[F(comb(m,j)*8**(m-j),9**m) for j in range(m+1)]
    for n in [3*m,3*m+1,3*m+2]:
        N=n-1
        U=[F(comb(N,j)*60**(N-j),61**N) for j in range(N+1)]
        ratio=[U[j]/J[j] for j in range(m+1)]
        assert ratio[0]>1>ratio[-1]
        assert all(ratio[j]**2<=ratio[j-1]*ratio[j+1] for j in range(1,m))
        assert sum(U[m:])<F(1,9)**m
        for a in range(1,m+1):
            assert sum(U[a:])<=sum(J[a:])
            bin_checks+=1
        if n%3:
            assert sum(U[m+1:])<F(1,3)*F(1,9)**m
print('Binomial upper-tail comparisons:',bin_checks)

# Check the witness bound on every observed short failure trajectory.
witness_checks=0
for n in range(6):
    for deg in [spherical([6]),spherical([6,7]),spherical([7,6])]:
        _,f,_,c=law(deg,(),n)
        for w in legal_words(n):
            level=0
            b=Counter()
            for step in w:
                if step<0:
                    b[level]+=1
                level+=step
            L=level
            B=sum(b.values())
            z=1
            for i in range(1,L+1):
                z*=b[i]
            assert f[w]<=F(z,6**(B+L))<=F(1,2)**L*F(1,5)**B
            witness_checks+=1
assert F(5,1)*(F(5,6)**5)<3 and F(6,1)*(F(5,6)**6)<3
assert F(8,9)>F(47,50)**2
assert 47**400>9*401**2*45**400
assert 47*401**2>45*402**2
print('Witness trajectory checks:',witness_checks,'; exact eventual constants PASS')

# Conditional branch templates. Each excursion's category is 0 (A), 1 (B),
# or 2 (other), using the exact counts of indistinguishable labels.
rng=Random(20270101)
def templates_law(P,S,E,j):
    U={i for i,p in enumerate(P) if p==1}
    V={i for i,p in enumerate(S) if p==1}
    U0={i for i,p in enumerate(P) if p==1 and S[i]==0}
    V0={i for i,p in enumerate(S) if p==1 and P[i]==0}
    H=defaultdict(F); J=defaultdict(F)
    for cats in product(range(3),repeat=len(E)):
        q=F(1); A=set(); B=set()
        for i,x in enumerate(cats):
            q*=F(1,j) if x<2 else F(j-2,j)
            if x==0:A.update(E[i])
            if x==1:B.update(E[i])
        H[len((U0|V0)-A)]+=q
        J[len(U-A)+len(V-B)]+=q
    assert sum(H.values())==sum(J.values())==1
    assert J[0]<=H[0]
    W={r:H[r]/j+F(j-1,j)*J[r] for r in range(len(P)*2+1)}
    return H,J,W
profiles=0
mix_checks=0
for _ in range(160):
    P=[rng.randrange(3) for _ in range(4)]
    S=[rng.randrange(3) for _ in range(4)]
    E=[{i for i in range(4) if rng.randrange(2)} for _ in range(rng.randrange(5))]
    laws={d:templates_law(P,S,E,d) for d in range(3,9)}
    for d in range(3,9):
        for D in range(d+1,9):
            h,j,w=laws[d]; H,J,W=laws[D]
            assert H[0]<=h[0] and J[0]<=j[0] and W[0]<=w[0]
            if D>=2*d:
                assert tails_ge(W,w,8)
            profiles+=1
# Check exact categorical marginals and erasure inclusion in the mixed branch
# coupling from Section 6.2, independently of the candidate counts.
for d in range(3,12):
    for D in range(2*d,3*d+1):
        joint={(0,2):F(d-1,d),(1,0):F(1,D),(1,1):F(1,D),
               (1,2):F(1,d)-F(2,D)}
        assert all(x>=0 for x in joint.values()) and sum(joint.values())==1
        assert sum(x for (lo,hi),x in joint.items() if lo==1)==F(1,d)
        assert all(sum(x for (lo,hi),x in joint.items() if hi==t)==F(1,D)
                   for t in (0,1))
        assert all(lo==1 or hi==2 for (lo,hi),x in joint.items() if x)
        mix_checks+=1
print('Conditional branch-template comparisons:',profiles,
      '; mixed categorical marginals:',mix_checks)
print('All regression checks PASS.')
