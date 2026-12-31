#!/usr/bin/env python3
"""Exact deterministic mechanism checks for the asymptotic proof."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from random import Random

def vertices(n):
    return list(product(range(5), repeat=n))

def distance(x,y):
    assert len(x)==len(y)
    return sum(min((a-b)%5,(b-a)%5) for a,b in zip(x,y))

def parent(x,y):
    assert x!=y
    z=list(x)
    for i,(a,b) in enumerate(zip(x,y)):
        if a!=b:
            delta=(b-a)%5
            z[i]=(a+(1 if delta<=2 else -1))%5
            break
    z=tuple(z)
    assert distance(x,z)==1 and distance(z,y)==distance(x,y)-1
    return z

def bfs_sweep(c,y):
    """Move only along a deterministic shortest-path tree, in legal batches."""
    b=dict(c)
    R=2*len(y)
    weights={x:2**(R-distance(x,y)) for x in b}
    initial=sum(b[x]*weights[x] for x in b)
    for x in sorted(b,key=lambda x:distance(x,y),reverse=True):
        if x==y:
            continue
        z=parent(x,y)
        m=b[x]//2
        assert 2*m<=b[x] and weights[z]==2*weights[x]
        # m repetitions along the same edge are legal and preserve weight.
        b[x]-=2*m
        b[z]+=m
    assert all(b[x] in (0,1) for x in b if x!=y)
    assert sum(b[x]*weights[x] for x in b)==initial
    # Exact version of (7), no floating-point arithmetic.
    assert b[y]*2**R>=initial-sum(weights[x] for x in b if x!=y)
    return b

# Distance enumerator and transitive weight sums.
distchecks=0
for k in range(6):
    V=vertices(k)
    ys=[(0,)*k,(2,)*k,(4,)*k]
    coeff=Counter({0:1})
    for _ in range(k):
        q=Counter()
        for d,c in coeff.items():
            for i,m in [(0,1),(1,2),(2,2)]:
                q[d+i]+=c*m
        coeff=q
    for y in ys:
        actual=Counter(distance(x,y) for x in V)
        assert actual==coeff
        assert sum(F(c,2**d) for d,c in actual.items())==F(5,2)**k
        assert sum(c*2**d for d,c in actual.items())==13**k
        distchecks+=1
print('Distance polynomial and weights:',distchecks,'exact checks')

# For every chosen configuration on a product, start a separate legal sweep
# at each y, then sum the delivered piles (the proof does not require these
# executions to be compatible). Test extreme, structured and random boards.
rng=Random(20270101)
boards=targets=0
for k,reps in [(0,4),(1,25),(2,15),(3,8)]:
    V=vertices(k);N=len(V)
    fixed=[{x:0 for x in V},{x:1 for x in V},
           {x:2 for x in V},{x:(3 if sum(x)%2 else 0) for x in V}]
    for y0 in [V[0],V[-1]]:
        fixed.append({x:(2**(2*k)+7 if x==y0 else 0) for x in V})
    randoms=[{x:rng.randrange(0,10) for x in V} for _ in range(reps)]
    for c in fixed+randoms:
        sums=sum(bfs_sweep(c,y)[y] for y in V)
        S=F(5,2)**k
        assert sums>=S*sum(c.values())-(S-1)*N
        boards+=1
        targets+=N
print('BFS legal sweeps and averaged delivery:',boards,'boards,',targets,'targets')

# Verify the product execution mechanism with paired real fibers. For a fixed
# intermediate y, first sweep each K fiber, then G layer, then K along the
# fixed G root. This explicitly performs legal moves on the actual product.
def apply_subset(board,subset,target):
    """Run a sweep on a complete coordinate fiber and write back its values."""
    c={x:board[z] for x,z in subset.items()}
    b=bfs_sweep(c,target)
    for x,z in subset.items(): board[z]=b[x]
    return b[target]

executions=wins=0
for j,k,reps in [(0,2,3),(1,1,10),(1,2,5),(2,1,5),(2,0,3)]:
    G=vertices(j);K=vertices(k);rG=(0,)*j;rK=(0,)*k
    for _ in range(reps):
        orig={v+y:rng.randrange(0,19) for v in G for y in K}
        for y in K:
            b=dict(orig)
            total=0
            for v in G:
                total+=apply_subset(b,{z:v+z for z in K},y)
            assert total==sum(b[v+y] for v in G)
            h=apply_subset(b,{v:v+y for v in G},rG)
            d=distance(y,rK)
            t=rng.randrange(1,5)
            if h>=t*2**d:
                # Moving only the h pebbles along a shortest path costs
                # exactly a factor 2 per step; pre-existing pebbles help.
                z=y
                send=t*2**d
                while z!=rK:
                    q=parent(z,rK)
                    assert b[rG+z]>=send and send%2==0
                    b[rG+z]-=send
                    send//=2
                    b[rG+q]+=send
                    z=q
                assert b[rG+rK]>=t
                wins+=1
            executions+=1
print('Intermediate-target product executions:',executions,'; successful demands:',wins)

# Recurrence (5)--(6) and exact algebra of the averaged bound (13).
rec=0
for t in [1,2,3,9,25,129,1025]:
    M=t-1
    assert M==4**0*t+4*5**0-5*4**0
    for j in range(1,100):
        M=4*M+4*5**(j-1)
        assert M==4**j*t+4*5**j-5*4**j
        rec+=1
algebra=0
for j in range(50):
    for k in range(50):
        n=j+k
        for t in [1,2,37]:
            N=5**n;S=F(5,2)**k
            upper=4**j*t*13**k+4*N-5*4**j*5**k
            lhs=(upper+(S-1)*N)/S
            rhs=N+F(4**j*t*13**k+3*N-5*4**j*5**k,1)/S
            assert lhs==rhs
            algebra+=1
print('Multi-pebbling recurrence:',rec,'; split-bound identities:',algebra)

base=F(211,50)
assert base**5>F(6656,5)>1250
for n in range(501):
    k=n//5
    N=5**n
    err=1+3*N*F(2,5)**k+4**n*F(13,10)**k
    assert err<=10*base**n
    # Check the exact stronger expression in (2) is no larger than (14).
    exact=1+F(3*N+4**(n-k)*13**k-5*4**(n-k)*5**k,1)/F(5,2)**k
    assert exact<=err
print('Exponential constants: exact fifth-power inequalities and 501 integer exponents PASS')
print('All regression checks PASS.')
