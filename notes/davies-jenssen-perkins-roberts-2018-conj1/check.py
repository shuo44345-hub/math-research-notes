#!/usr/bin/env python3
"""Exact small-graph regression only; the analytic proof is independent."""
from itertools import combinations
from collections import Counter
from fractions import Fraction as F
from math import comb

def add(*terms):
    result=Counter()
    for scale,p in terms:
        for i,c in p.items(): result[i]+=scale*c
    return {i:c for i,c in result.items() if c}

def mul(p,q):
    result=Counter()
    for i,c in p.items():
        for j,d in q.items(): result[i+j]+=c*d
    return {i:c for i,c in result.items() if c}

def powp(p,k):
    r={0:1}
    for _ in range(k): r=mul(r,p)
    return r

def rank(n,edges):
    parent=list(range(n))
    def get(i):
        while parent[i]!=i:
            i=parent[i]
        return i
    r=0
    for i,j in edges:
        a,b=get(i),get(j)
        if a!=b:
            parent[a]=b; r+=1
    return r

def stats(n,edges):
    es=set(edges)
    has=lambda i,j: tuple(sorted((i,j))) in es
    T=sum(all(has(i,j) for i,j in combinations(s,2)) for s in combinations(range(n),3))
    C=D=K=0
    for a,b,c,d in combinations(range(n),4):
        for cyc in [(a,b,c,d),(a,b,d,c),(a,c,b,d)]:
            C+=all(has(cyc[i],cyc[(i+1)%4]) for i in range(4))
        k=sum(has(i,j) for i,j in combinations((a,b,c,d),2))
        D+=comb(k,5)
        K+=k==6
    return T,C,D,K

def logs12(p,h):
    p1,p2,p3=p[1],p[2],p[3]
    if h==1:return add((12,p1))
    if h==2:return add((12,p2),(-6,mul(p1,p1)))
    if h==3:return add((12,p3),(-12,mul(p1,p2)),(4,powp(p1,3)))
    return add((12,p[4]),(-12,mul(p1,p3)),(-6,powp(p2,2)),(12,mul(powp(p1,2),p2)),(-3,powp(p1,4)))

def check_coefficients(n):
    all_edges=list(combinations(range(n),2)); gcount=acount=0
    for g in range(1<<len(all_edges)):
        edges=[e for i,e in enumerate(all_edges) if (g>>i)&1]; m=len(edges)
        T,C,D,K=stats(n,edges); assert D>=6*K
        pw=[Counter() for _ in range(4)]
        px=[Counter() for _ in range(5)]
        for mask in range(1<<m):
            sub=[e for i,e in enumerate(edges) if (mask>>i)&1]
            k=len(sub); r=rank(n,sub); sign=(-1)**k
            if r<=3: pw[r][k]+=sign
            if k<=4: px[k][r]+=sign
            acount+=1
        expected_w=[{1:-12*m},{2:-6*m,3:-12*T},{3:-4*m+12*T,4:12*(C-3*T),5:-12*D,6:12*K}]
        expected_x=[{1:-12*m},{2:-6*m},{2:-12*T,3:-4*m+12*T},{3:12*(C-3*T),4:-3*m-12*(C-3*T)}]
        for h,ex in enumerate(expected_w,1): assert logs12(pw,h)=={i:c for i,c in ex.items() if c}
        for h,ex in enumerate(expected_x,1): assert logs12(px,h)=={i:c for i,c in ex.items() if c}
        gcount+=1
    return gcount,acount

def adjacency(n,edges):
    adj=[set() for _ in range(n)]
    for a,b in edges:adj[a].add(b);adj[b].add(a)
    return adj

def clique_component(adj,v):
    S={v}|adj[v]; return all(adj[u]==S-{u} for u in S)

def biclique_component(adj,v):
    A=adj[v]
    if not A:return False
    S=adj[next(iter(A))]
    return not(A&S) and all(adj[u]==S for u in A) and all(adj[u]==A for u in S)

def check_defects(n):
    ae=list(combinations(range(n),2));count=views=tsat=csat=0
    for g in range(1<<len(ae)):
        edges=[e for i,e in enumerate(ae) if (g>>i)&1]
        adj=adjacency(n,edges); ds={len(a) for a in adj}
        if len(ds)!=1 or next(iter(ds))<2:continue
        d=next(iter(ds));count+=1
        for v in range(n):
            t=sum(j in adj[i] for i,j in combinations(adj[v],2))
            c=sum(len(adj[i]&adj[j])-1 for i,j in combinations(adj[v],2))
            assert t<=comb(d,2)
            assert c<=comb(d,2)*(d-1)
            assert (t==comb(d,2))==clique_component(adj,v)
            assert (c==comb(d,2)*(d-1))==biclique_component(adj,v)
            views+=1;tsat+=t==comb(d,2);csat+=c==comb(d,2)*(d-1)
    return count,views,tsat,csat

def complete(n):return list(combinations(range(n),2))
def bipartite(d):return [(i,j) for i in range(d) for j in range(d,2*d)]
def cycle(n):return [tuple(sorted((i,(i+1)%n))) for i in range(n)]
def profile(n,edges):
    prev=[[] for _ in range(n)]
    for i,j in edges:prev[j].append(i)
    colors=[0]*n; out=Counter()
    def rec(i,k,m):
        if i==n:
            out[k,m]+=1;return
        for a in range(k+1):
            colors[i]=a
            rec(i+1,max(k,a+1),m+sum(colors[j]==a for j in prev[i]))
    colors[0]=0;rec(1,1,0)
    return out

def energy(n,m,pr,q,x):
    fall=[1]
    for k in range(1,n+1):fall.append(fall[-1]*(q-k+1) if k<=q else 0)
    a,b=x.numerator,x.denominator
    total=weighted=0
    for (k,j),N in pr.items():
        v=N*fall[k]*(b-a)**j*b**(m-j)
        total+=v;weighted+=j*v
    return F(weighted,n*total)

def Q(d):return 16*(12*d)**4

def check_energy():
    examples=[
        (2,5,cycle(5)),
        (3,6,[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]),
        (4,6,sorted(set(complete(6))-{(0,1),(2,3),(4,5)})),
        (5,8,sorted(set(complete(8))-set(cycle(8)))),
        (5,10,sorted((set(bipartite(5))-{(0,5),(1,6)})|{(0,1),(5,6)}))
    ]
    cases=0
    for d,n,e in examples:
        adj=adjacency(n,e)
        assert all(len(a)==d for a in adj)
        rb=F(sum(not biclique_component(adj,v) for v in range(n)),n)
        rl=F(sum(not clique_component(adj,v) for v in range(n)),n)
        eb=bipartite(d);el=complete(d+1)
        profiles=[profile(n,e),profile(2*d,eb),profile(d+1,el)]
        def compare(q,x,large):
            ug,ub,ul=[energy(N,len(E),p,q,x) for N,E,p in zip((n,2*d,d+1),(e,eb,el),profiles)]
            w=F(1,q); rb0=rb*F(1,2)*(1-x)*x**3*w**3
            rl0=rl*F(1,2)*(1-x)*x**2*w**2
            if not large:
                rb0*=1-w;rl0*=1-w
            assert ug-ub>=rb0 and ul-ug>=rl0
            assert (ug==ub)==(rb==0) and (ul==ug)==(rl==0)
        for x in (F(1,100),F(1,2),F(99,100)):
            compare(Q(d),x,True);cases+=1
        r=F(1,8*d*d*2**d)
        for q in (2,3,4,7):
            w=F(1,q);x=(1-w)*w**3*r**5/48
            compare(q,x,False);cases+=1
    return len(examples),cases

def threshold_arithmetic():
    for d in range(2,201):
        R=12*d;w=F(1,Q(d));r=F(1,8*d*d*2**d)
        assert R*w<=F(1,2) and 8*R**3*w<=F(1,2) and 8*R**4*w<=F(1,2)
        for q in (2,3,4,7,100,Q(d)-1):
            w=F(1,q);x=(1-w)*w**3*r**5/48
            assert x<=r/2
            assert 20*x/r**4<=((1-w)*w*w)/2
            assert 24*x/r**5<=((1-w)*w**3)/2
            assert r**5/(96*Q(d)**3)<=x
    return 199

if __name__=="__main__":
    print("Exact Potts energy regression (not a proof)")
    for n in range(2,6):
        print("coefficient identities n=%d graphs=%d edge-subsets=%d PASS"%((n,)+check_coefficients(n)))
    for n in range(3,7):
        print("defects n=%d regular=%d views=%d triangle-saturation=%d C4-saturation=%d PASS"%((n,)+check_defects(n)))
    print("threshold arithmetic degrees=%d PASS"%threshold_arithmetic())
    print("energy comparisons graph examples=%d exact rational cases=%d PASS"%check_energy())
