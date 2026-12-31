#!/usr/bin/env python3
"""Standard-library exact regression checks; the mathematical proof is in README."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations
from math import comb as C, factorial as fac, prod
from random import Random

stats=Counter()


def falling(x,d):
    return prod(x-j for j in range(d))


def R(M,d,x):
    return sum((-1)**(d-j)*C(d,j)*falling(x+j,d)*falling(x+j-M,d)
               for j in range(d+1))


def check_poly():
    samples=[(M,d) for M in range(1,31) for d in range(M)]
    samples += [(M,d) for M in (35,40,50,75) for d in (0,1,2,3,M//2,M-2,M-1)]
    for M,d in samples:
        vals=[R(M,d,x) for x in range(M)]
        assert R(M,d,-1)==(-1)**d*fac(d)*fac(M+d)//fac(M)
        assert sum(y*y for y in vals)*(2*d+1)*fac(M-d-1)==fac(d)**2*fac(M+d)
        for t in range(d):
            assert sum(y*(x**t) for x,y in enumerate(vals))==0
            stats['orthogonality checks']+=1
        a=F((2*d+1)*fac(M+d)*fac(M-d-1),fac(M)**2)
        denominator=R(M,d,-1)
        p=[F(y,denominator) for y in vals]
        assert sum(z*z for z in p)==1/a
        assert all(z*z<=1/a for z in p)
        assert F(R(M,d,-1),denominator)==1
        if d%2:
            for j in (M+1,M+2,M+3,M+10,2*M+1):
                assert F(R(M,d,j-1),denominator)<0
                stats['negative tail checks']+=1
        stats['orthogonal polynomial pairs']+=1


def unit_log_interval(y):
    assert F(1)<=y<=F(2)
    z=(y-1)/(y+1)
    lo=2*sum((z**(2*j+1)/F(2*j+1) for j in range(12)),F(0))
    hi=lo+2*z**25/(25*(1-z*z))
    return lo,hi


def scale(a,b):
    lo,hi=b
    return (a*lo,a*hi) if a>=0 else (a*hi,a*lo)


def add(*intervals):
    return sum(x[0] for x in intervals),sum(x[1] for x in intervals)


def log_interval(x):
    assert x>0
    p=0
    while x<1:
        x*=2
        p-=1
    while x>=2:
        x/=2
        p+=1
    return add(unit_log_interval(x), scale(p,unit_log_interval(F(2))))


def check_logs():
    eps=F(9,50)
    t=F(171,1000)
    a=2-eps-3*t
    b=eps-t
    La,Lb,Lt,Lv=map(log_interval,(a,b,t,1-t))
    l,u=add(scale(a/2,La),scale(b/2,Lb),scale(t,Lt),scale(t-1,Lv))
    lp,up=add(Lt,Lv,scale(F(-3,2),La),scale(F(-1,2),Lb))
    assert l>F(72,10000)
    assert -F(1,1000)<lp<=up<F(1,1000)
    assert F(72,10000)-eps/F(1000)>F(7,1000)
    assert (F(5,2)**9)>3000
    assert 13**13>8**16
    print("PASS: exact rational tangent certificate F(.171)> .0072 and |F'|< .001")


def check_arithmetic():
    for n in range(8,251):
        k=(7*n+7)//8
        r=n-k
        if r==0:
            continue
        for h in range(1,r+1):
            N=n-h
            d=N-r
            assert (2*d+1)*fac(N+d)*fac(N-d-1)>4*C(n,r)**2*fac(N)**2
            stats['7/8 exact finite inequalities']+=1
    for n in (3000,3001,3059,4096,4999,5000,10000):
        k=(41*n+49)//50
        r=n-k
        for h in sorted({1,2,max(1,r//4),max(1,r//2),max(1,171*n//1000),r-1,r}):
            if not 1<=h<=r:continue
            M=n-2*h
            J=k-h
            d=min(J,M-1)
            if d%2==0:d-=1
            assert d>0 and d%2==1 and J-2<=d<=J and d<M
            assert 2*d+1>=M-d>=1
            assert (2*d+1)*fac(M+d)*fac(M-d-1)>4*(1+C(n-h,h))**2*fac(M)**2
            stats['41/50 large integer samples']+=1


def graph(n,edges):
    g=[0]*n
    for a,b in edges:
        assert a!=b
        g[a]|=1<<b
        g[b]|=1<<a
    return tuple(g)


def bits(x):
    return [i for i in range(x.bit_length()) if (x>>i)&1]


def subsets(mask,k):
    if 0<=k<=mask.bit_count():
        for xs in combinations(bits(mask),k):
            yield sum(1<<i for i in xs)


def induced(g,S):
    vs=bits(S)
    return tuple(sum(1<<j for j,w in enumerate(vs) if g[v]>>w&1) for v in vs)


@lru_cache(maxsize=None)
def canon(g):
    n=len(g)
    # Degree-preserving permutations suffice after ordering the degree groups.
    classes={}
    for i,z in enumerate(g):
        classes.setdefault(z.bit_count(),[]).append(i)
    groups=[classes[d] for d in sorted(classes)]
    best=None
    def rec(prefix,i):
        nonlocal best
        if i==len(groups):
            code=0
            for a,b in combinations(prefix,2):
                code=2*code+int(bool(g[a]>>b&1))
            best=code if best is None else min(best,code)
            return
        for p in permutations(groups[i]):
            rec(prefix+p,i+1)
    rec((),0)
    return n,best


def typ(g,S):
    return canon(induced(g,S))


def neigh(g,S):
    N=0
    for i in bits(S):N|=g[i]
    return N&~S


def conn(g,S):
    if not S:return False
    x=S&-S
    while True:
        y=(x|neigh(g,x))&S
        if y==x:return x==S
        x=y


def components(g):
    left=(1<<len(g))-1
    out=[]
    while left:
        z=left&-left
        while True:
            x=(z|neigh(g,z))&left
            if x==z:break
            z=x
        out.append(z)
        left^=z
    return out


def deck(g,k):
    return Counter(typ(g,S) for S in subsets((1<<len(g))-1,k))


def copy_info(g,H):
    h=H[0]
    return Counter(neigh(g,S).bit_count()
                   for S in subsets((1<<len(g))-1,h) if typ(g,S)==H)


def check_moments(g,rng):
    n=len(g)
    allmask=(1<<n)-1
    h=rng.randrange(1,min(4,n)+1)
    selected=rng.choice(list(subsets(allmask,h)))
    H=typ(g,selected)
    info=copy_info(g,H)
    for j in range(0,min(n-h,3)+1):
        z=0
        for U in subsets(allmask,h+j):
            card=induced(g,U)
            mask=(1<<len(card))-1
            z+=sum(1 for S in subsets(mask,h)
                   if typ(card,S)==H and (neigh(card,S)&mask).bit_count()==j)
        expected=sum(m*C(i,j) for i,m in info.items() if i>=j)
        assert z==expected
        stats['neighborhood moment checks']+=1
    D=max(x.bit_count() for x in g)
    Q=D*n-sum(x.bit_count() for x in g)
    for C0 in components(g):
        h=C0.bit_count()
        H=typ(g,C0)
        info=copy_info(g,H)
        assert sum(info.values())<=1+(C(n-h,h) if n-h>=h else 0)
        assert max(info)<=max(0,n-2*h)
        bnd=D*h-sum(x.bit_count() for x in induced(g,C0))
        assert bnd<=Q and bnd<=(D-2)*h+2
        assert max(info)<=bnd
        stats['component support and deficit checks']+=1


def core2(g):
    S=(1<<len(g))-1
    while True:
        drop=sum(1<<i for i in bits(S) if (g[i]&S).bit_count()<2)
        if not drop:return S
        S^=drop


def contract(g,U):
    outside=bits(((1<<len(g))-1)^U)
    for x in outside:
        assert (g[x]&U).bit_count()<=1
    edges=[(i+1,j+1) for i,j in combinations(range(len(outside)),2)
           if g[outside[i]]>>outside[j]&1]
    edges += [(0,i+1) for i,x in enumerate(outside) if g[x]&U]
    return graph(len(outside)+1,edges)


def check_contraction(g):
    n=len(g)
    mask=(1<<n)-1
    U=core2(g)
    h=U.bit_count()
    assert U and conn(g,mask) and conn(g,U)
    ct=typ(g,U)
    matches=[S for S in subsets(mask,h) if typ(g,S)==ct]
    assert matches==[U]
    G=contract(g,U)
    N=len(G)
    assert N==n-h+1
    assert conn(G,(1<<N)-1)
    assert sum(x.bit_count() for x in G)==2*(N-1)
    for k in range(max(h+1,h+(n-h+1)//2),n+1):
        s=k-h+1
        assert s>=N//2+1
        # Root-included cards, relying only on the unique induced type C in U-card.
        inc=Counter()
        for V in subsets(mask,k):
            if V&U!=U:continue
            card=induced(g,V)
            local=(1<<len(card))-1
            candidates=[W for W in subsets(local,h) if typ(card,W)==ct]
            assert len(candidates)==1
            inc[canon(contract(card,candidates[0]))]+=1
        # Root-excluded cards via subtraction. Iterate the j-specific smaller decks.
        exc=deck(g,s)
        for j in range(1,min(h,s)+1):
            hit=Counter()
            for V in subsets(mask,h+s-j):
                if V&U!=U:continue
                card=induced(g,V)
                local=(1<<len(card))-1
                candidates=[W for W in subsets(local,h) if typ(card,W)==ct]
                assert len(candidates)==1
                W=candidates[0]
                outside=local^W
                for X in subsets(W,j):
                    hit[typ(card,outside|X)]+=1
            for key,v in hit.items():
                exc[key]-=v
                assert exc[key]>=0
            stats['core subtraction levels']+=1
        exc=+exc
        assert exc==Counter(typ(G,S) for S in subsets(((1<<N)-1)^1,s))
        assert inc+exc==deck(G,s)
        stats['contracted deck checks']+=1
    stats['core graph checks']+=1


def main():
    check_poly()
    check_logs()
    check_arithmetic()
    rng=Random(210313359)
    for n in range(3,9):
        for q in range(18):
            p=(q%6+1)/8
            g=graph(n,[(i,j) for i,j in combinations(range(n),2) if rng.random()<p])
            check_moments(g,rng)
    # Disconnected graphs with specified small components and random complement.
    for n in range(4,10):
        for h in range(1,n//2+1):
            edges=[(i,i+1) for i in range(h-1)]
            edges += [(i,j) for i,j in combinations(range(h,n),2) if rng.randrange(3)]
            check_moments(graph(n,edges),rng)
    # Different connected 2-cores, with branches added by adding one leaf at a time.
    bases=[
        (3,[(0,1),(1,2),(2,0)]),
        (4,[(0,1),(1,2),(2,3),(3,0)]),
        (4,list(combinations(range(4),2))),
        (5,[(0,1),(1,2),(2,0),(0,3),(3,4),(4,0)]),
        (6,[(0,1),(1,2),(2,0),(2,3),(3,4),(4,5),(5,3)]),
    ]
    for h,edges0 in bases:
        for n in range(h,min(h+4,8)+1):
            for trial in range(2):
                edges=list(edges0)
                edges += [(x,rng.randrange(x)) for x in range(h,n)]
                check_contraction(graph(n,edges))
    print("PASS: discrete polynomials, exact endpoint norm and odd-degree tail")
    print("PASS: finite arithmetic, neighborhood counts, 2-core contraction and card subtraction")
    for key in sorted(stats):
        print(key+":",stats[key])


if __name__=="__main__":
    main()
