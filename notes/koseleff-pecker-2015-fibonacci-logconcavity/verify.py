#!/usr/bin/env python3
"""Exact checks for the Fibonacci-basis partial log-concavity theorem."""

from itertools import product
from fractions import Fraction as Q
from math import prod

def get(a,k):
    return a[k] if 0 <= k < len(a) else 0

def conv(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

def lc(a):
    if not all(x>=0 for x in a):
        return False
    if not all(a[i]*a[i]>=a[i-1]*a[i+1] for i in range(1,len(a)-1)):
        return False
    support=[i for i,x in enumerate(a) if x]
    return not support or support==list(range(support[0],support[-1]+1))

def half(P):
    return [P[i]-get(P,i-1) for i in range((len(P)-1)//2+1)]

def symmetric(a):
    r=len(a)-1
    P=[0]*(2*r+1)
    for i,x in enumerate(a):
        for j in range(i,2*r-i+1):
            P[j]+=x
    return P

def integer_continuant(b,qform):
    p=[0]
    a=[1]
    for c in b:
        if qform:
            z=[c*x for x in conv(a,[1,1])]
            for i,x in enumerate(p):
                z[i+1]-=x
        else:
            z=[0]+[c*x for x in a]
            for i,x in enumerate(p):
                z[i]+=x
        p,a=a,z
    return a

def fibs(m):
    f=[[0],[1]]
    for k in range(m):
        f.append([get(f[-2],i)+get(f[-1],i-1) for i in range(k+2)])
    return f

def verify_word(b):
    m=len(b)
    H=integer_continuant(b,True)
    E=integer_continuant(b,False)
    leading=prod(b)
    assert H[0]==H[-1]==E[-1]==leading and H==H[::-1]
    s=1 if leading>0 else -1
    beta=[s*x for x in half(H)]
    assert beta[0]==abs(leading) and lc(beta)

    # Independently recover the signed Fibonacci basis from the ordinary
    # monomial continuant by triangular subtraction; no floating point.
    f=fibs(m)
    remaining=list(E)
    direct=[]
    for i in range(m//2+1):
        degree=m-2*i
        top=remaining[degree]
        direct.append(s*(-1)**i*top)
        basis=f[degree+1]
        assert basis[-1]==1
        for j,c in enumerate(basis):
            remaining[j]-=top*c
    assert not any(remaining) and direct==beta
    return len(beta)

def enumerate_words():
    sectors=[]
    for name,alphabet,maxlen,good in [
        ("mixed signs, magnitudes 2 or 3",(-3,-2,2,3),8,lambda b:True),
        ("mixed signs including unit entries",(-4,-2,-1,1,2,4),6,
         lambda b:all(abs(x*y)>=4 for x,y in zip(b,b[1:]))),
        ("same sign, adjacent absolute product >= 2",(1,2,3,4),7,
         lambda b:all(x*y>=2 for x,y in zip(b,b[1:]))) ]:
        cases,coeffs=0,0
        for n in range(1,maxlen+1):
            for b in product(alphabet,repeat=n):
                if good(b):
                    coeffs+=verify_word(b)
                    cases+=1
        sectors.append((name,cases,coeffs))
    cases=coeffs=0
    for n in range(1,10):
        for sizes in product((1,2,3),repeat=n):
            for first in (1,-1):
                b=tuple(first*(-1)**i*x for i,x in enumerate(sizes))
                coeffs+=verify_word(b)
                cases+=1
    sectors.append(("alternating signs, magnitudes 1,2,3",cases,coeffs))
    # Overlapping examples deliberately counted within each sector.
    for name,k,c in sectors:
        print(f"{name}: {k} words; {c} Fibonacci coefficients")
    return sum(k for _,k,_ in sectors),sum(c for _,_,c in sectors)

def check_factors():
    # Exact rational samples of allowed kernels and every short sequence
    # (prefix 1) in a small integer alphabet satisfying the LC hypotheses.
    countq=countr=countl=0
    for size in range(1,6):
        for tail in product(range(6),repeat=size-1):
            a=(1,)+tail
            if not lc(a):
                continue
            r=size-1
            P=symmetric(a)
            assert half(P)==list(a) and P==P[::-1]
            for mu in (Q(1),Q(3,2),Q(2),Q(5,2),Q(4)):
                h=half(conv(P,[1,mu,1]))
                ordinary=conv(a,[1,mu,1])
                assert h[:r+1]==ordinary[:r+1]
                assert h[-1]==(mu-1)*a[-1]+get(a,r-1)
                assert lc(h) and h[0]==1
                countq+=1
            for A in (Q(2),Q(5,2),Q(3),Q(7,2),Q(4),Q(5),Q(6)):
                for B in sorted({A,(3*A-1)/2,2*A-1}):
                    h=half(conv(P,[1,A,B,A,1]))
                    ordinary=conv(a,[1,A,B,A,1])
                    x,y,z,u,v=(get(a,r-i) for i in range(5))
                    assert h[:r+1]==ordinary[:r+1]
                    assert h[-3:]==[x+A*y+B*z+A*u+v,
                                    (A-1)*x+B*y+A*z+u,
                                    (B-A)*x+(A-1)*y+z]
                    assert lc(h) and h[0]==1
                    countr+=1
            h=half(conv(P,[1,1]))
            assert h==conv(a,[1,1])[:r+1] and lc(h)
            countl+=1
    print(f"exact factor closure samples: quadratic {countq}; quartic {countr}; final linear {countl}")

# Polynomial arithmetic to verify the literal expansion (15) as an identity
# over Z[A,B,x,y,z,u,v], independently of the numerical closure samples.
N=7
class Poly:
    def __init__(self,data):
        if isinstance(data,int):
            data={(0,)*N:data} if data else {}
        self.d={k:v for k,v in data.items() if v}
    def __add__(self,other):
        if not isinstance(other,Poly):
            other=Poly(other)
        d=dict(self.d)
        for k,v in other.d.items():
            d[k]=d.get(k,0)+v
        return Poly(d)
    __radd__=__add__
    def __neg__(self):
        return Poly({k:-v for k,v in self.d.items()})
    def __sub__(self,other):
        return self+(-other)
    def __rsub__(self,other):
        return -self+other
    def __mul__(self,other):
        if not isinstance(other,Poly):
            other=Poly(other)
        d={}
        for i,a in self.d.items():
            for j,b in other.d.items():
                k=tuple(x+y for x,y in zip(i,j))
                d[k]=d.get(k,0)+a*b
        return Poly(d)
    __rmul__=__mul__

def expansion():
    A,B,x,y,z,u,v=[Poly({tuple(int(j==i) for j in range(N)):1})
                   for i in range(N)]
    f0=x+A*y+B*z+A*u+v
    f1=(A-1)*x+B*y+A*z+u
    f2=(B-A)*x+(A-1)*y+z
    direct=(f1*f1-f0*f2)
    grouped=((A*A-A-B+1)*x*x+(A*A+A*B-A-2*B+1)*x*y
       +(-A*A+A+B*B)*y*y+(2*A*A+A*B-2*A-B*B-1)*x*z
       +(A*B-A+B)*y*z+(A*A-A*B+2*A-2)*x*u
       +(A*A-B)*z*z+(A-B)*x*v+(-A*A+A+2*B)*y*u
       +A*z*u+(1-A)*y*v+u*u-z*v)
    assert direct.d==grouped.d
    print(f"quartic boundary expansion exact symbolic equality: {len(direct.d)} monomials")

if __name__=="__main__":
    expansion()
    check_factors()
    words,coeffs=enumerate_words()
    print(f"total sector checks (overlaps included): {words} words; {coeffs} coefficients")
    print("All exact checks passed.")
