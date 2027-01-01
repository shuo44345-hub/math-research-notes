#!/usr/bin/env python3
"""Exact integer polynomial identities and finite rational Pieri regression."""
from fractions import Fraction
from itertools import combinations
from math import prod


# Polynomials in three indeterminates, sparse integer coefficient dictionaries.
class Poly:
    def __init__(self, data):
        if isinstance(data, int):
            data = {(0, 0, 0): data}
        self.d = {m: c for m, c in data.items() if c}

    def __add__(self, other):
        if not isinstance(other, Poly):
            other = Poly(other)
        d = self.d.copy()
        for m, c in other.d.items():
            d[m] = d.get(m, 0) + c
        return Poly(d)

    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -c for m, c in self.d.items()})

    def __sub__(self, other):
        return self + (-other if isinstance(other, Poly) else -Poly(other))

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        if not isinstance(other, Poly):
            other = Poly(other)
        d = {}
        for m, a in self.d.items():
            for n, b in other.d.items():
                e = tuple(x + y for x, y in zip(m, n))
                d[e] = d.get(e, 0) + a*b
        return Poly(d)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        p = Poly(1)
        for _ in range(n):
            p *= self
        return p

    def __eq__(self, other):
        return self.d == (other if isinstance(other, Poly) else Poly(other)).d


A = Poly({(1, 0, 0): 1})
X = Poly({(0, 1, 0): 1})
Y = Poly({(0, 0, 1): 1})


def q(a, d):
    return d*d-a*a


def formula(a, u, v):
    qu, qv, qw = (q(a, d) for d in (u, v, u+v))
    return (6*qu*qv*qw + (a+2)*(2*(a-1)*(qu*qv+qu*qw+qv*qw)
            + (a-1)**2*(qu+qv+qw-3*a*a)))


def symbolic():
    # In this identity X and Y denote u and v, before the later shift.
    a, u, v = A, X, Y
    w = u+v
    qu, qv, qw = (q(a, d) for d in (u, v, w))
    du, dv, dw = (r+a-1 for r in (qu, qv, qw))
    k = a*(a-1)
    # (12) multiplied by uvw, with each rational term cleared exactly.
    num = ((u*du+k)*(w*dw+k)*v*qv
           + (u*du-k)*(v*dv+k)*w*qw
           + (w*dw-k)*(v*dv-k)*u*qu)
    assert (a+2)*num-3*a*qu*qv*qw*u*v*w == formula(a,u,v)*u*v*w
    # Full table, powers of alpha in increasing order.
    table = {
        (4, 2): (6,),
        (4, 1): (12,12),
        (4, 0): (2,14,2),
        (3, 3): (12,),
        (3, 2): (60,60),
        (3, 1): (76,172,76),
        (3, 0): (12,96,96,12),
        (2, 2): (168,366,168),
        (2, 1): (156,588,588,156),
        (2, 0): (22,216,424,216,22),
        (1, 1): (112,666,1144,666,112),
        (1, 0): (12,174,570,570,174,12),
        (0, 0): (0,24,192,378,192,24),
    }
    d = {}
    for (p,r), coeff in table.items():
        for i,c in enumerate(coeff):
            if c:
                d[i,p,r] = c
                d[i,r,p] = c
    p = formula(A,A+1+X,A+1+Y)
    assert p == Poly(d)
    assert len(p.d)==74 and min(p.d.values())==2
    assert len({m[1:] for m in p.d})==22
    print("Universal cleared Pieri identity and 13-orbit table: PASS "
          "(22 gap monomials, 74 total terms, min positive coefficient 2)")


def cells(part):
    return {(i,j) for i,r in enumerate(part,1) for j in range(1,r+1)}


def hooks(part,s,a):
    i,j=s
    arm=part[i-1]-j
    leg=sum(r>=j for r in part)-i
    return a*arm+leg+1, a*(arm+1)+leg


def prefactor(mu,lam,a):
    m,l=cells(mu),cells(lam)
    corner=sorted(l-m)
    assert len(corner)==3
    assert corner[0][0]<corner[1][0]<corner[2][0]
    assert corner[0][1]>corner[1][1]>corner[2][1]
    row={i for i,j in corner}
    col={j for i,j in corner}
    cross={(i,j) for (i,_),(_,j) in combinations(corner,2)}
    assert cross<=m
    swap=lambda s:s[1] in col and s[0] not in row
    G=prod(hooks(mu,s,a)[int(swap(s))] for s in sorted(m-cross))
    G*=prod(hooks(lam,s,a)[1-int(swap(s))] for s in sorted(l-cross))
    d=[a*(b[1]-c[1])+c[0]-b[0] for b,c in zip(corner,corner[1:])]
    return G,*d


def claimed(mu,lam,a):
    H,u,v=prefactor(mu,lam,a)
    return H*formula(a,u,v)


def known():
    a=A
    assert claimed((2,1),(3,2,1),a) == 6*a**4*(a+2)*(2*a+1)*(2*a*a+11*a+2)
    assert claimed((3,1),(4,2,1),a) == 8*a**5*(9+97*a+294*a*a+321*a**3+131*a**4+12*a**5)
    print("Two known scalar products (Mickler normalization; Stanley/Hanlon): PASS")


def add(part,boxes):
    p=list(part)+[0]
    for i,j in boxes:
        assert p[i-1]+1==j
        p[i-1]+=1
    if p[-1]==0:
        p.pop()
    assert all(p[i]>=p[i+1] for i in range(len(p)-1))
    return tuple(p)


def addable(part):
    return tuple((i+1,r+1) for i,r in enumerate((*part,0))
                 if i==0 or part[i-1]>r)


def partitions(n,cap=None):
    if n==0:
        yield ()
    else:
        cap=n if cap is None else min(n,cap)
        for r in range(cap,0,-1):
            for p in partitions(n-r,r):
                yield (r,*p)


def pieri(mu,lam,a):
    addset=cells(lam)-cells(mu)
    assert len({i for i,j in addset})==len(addset)
    row={i for i,j in addset};col={j for i,j in addset}
    ans=Fraction(1)
    for s in cells(mu):
        if s[1] in col and s[0] not in row:
            lo,up=hooks(mu,s,a)
            lp,up2=hooks(lam,s,a)
            ans *= Fraction(lp,up2)/Fraction(lo,up)
    return ans


def direct(mu,lam,a):
    corners=sorted(cells(lam)-cells(mu))
    terms=Fraction(0)
    for two in combinations(corners,2):
        mid=add(mu,two)
        terms+=pieri(mu,mid,a)*pieri(mid,lam,a)
    normpart=prod(hooks(mu,s,a)[0] for s in cells(mu))
    normpart*=prod(hooks(lam,s,a)[1] for s in cells(lam))
    return normpart*((a+2)*terms-3*a*pieri(mu,lam,a))


def finite_regression():
    cases=0
    diagrams=0
    alphas=[Fraction(1,2),Fraction(1),Fraction(3,2),Fraction(2),Fraction(5)]
    for n in range(11):
        for mu in partitions(n):
            for corners in combinations(addable(mu),3):
                lam=add(mu,corners)
                diagrams+=1
                for a in alphas:
                    assert direct(mu,lam,a)==claimed(mu,lam,a)>0
                    cases+=1
    assert cases==diagrams*len(alphas)
    print(f"Finite exact Pieri regression: {diagrams} diagrams, {cases} parameter checks PASS")


if __name__=="__main__":
    symbolic()
    known()
    finite_regression()
