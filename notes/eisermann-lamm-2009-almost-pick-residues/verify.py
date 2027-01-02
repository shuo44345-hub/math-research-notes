#!/usr/bin/env python3
"""Exact illustrative arithmetic for the almost-Pick residue theorems."""
from fractions import Fraction as F
from math import gcd
from collections import Counter


def forced_hist(p,b):
    delta=[0]*(p+1)
    for r in range(p):
        t=b*r%p
        eps=(r+t)%2
        if b%2:
            delta[t]=-eps if t>=p-b else 0
        else:
            delta[t]=-1 if t>=p-b else -eps
    return [1+delta[p-u]-delta[p-u-1] for u in range(p)]


def actual_hist(p,a,b):
    h=[0]*p
    for k in range(p):
        h[(a*k+b*k//p)%p]+=1
    return h


def direct(p,a,b):
    q=a*p+b
    s=0
    for r in range(1,p):
        s+=sum(q*k//(p*p) for k in range((r-1)*p,r*p))
        D=2*s+p*r+q*r//p-q*r*r
        if D not in (0,1):
            return False
    return True


def old(p,q):
    for eps in (1,-1):
        if (q-eps)%p==0:
            n=(q-eps)//p
            if n>0 and gcd(n,p)==1:return True
        if q%(p+eps)==0:
            n=q//(p+eps)
            if n>0 and ((2*p-eps)%n==0 or (n%2 and (p+eps)%n==0)):
                return True
        if q%(2*p+eps)==0:
            n=q//(2*p+eps)
            if n>0 and (p-eps)%n==0 and ((p-eps)//n)%2:
                return True
    return False


# Exact Laurent polynomial operations: keys (w exponent,z exponent).
def add(*ps):
    c=Counter()
    for p in ps:
        c.update(p)
    return {k:v for k,v in c.items() if v}


def scale(c,p):
    return {k:c*v for k,v in p.items() if c*v}


def mono(w=0,z=0,c=1):
    return {(w,z):c}


def mul(*ps):
    c=mono()
    for p in ps:
        d=Counter()
        for (i,j),v in c.items():
            for (u,t),f in p.items():
                d[i+u,j+t]+=v*f
        c={k:v for k,v in d.items() if v}
    return c


one=mono()
R={
1: ([(3,6),(3,4),(3,1),(2,6),(2,1),(1,6)],
    [(2,0),(1,5),(1,0),(0,5),(0,2),(0,0)]),
3: ([(3,6),(3,5),(3,4),(2,5),(2,4),(1,4)],
    [(2,2),(1,2),(1,1),(0,2),(0,1),(0,0)]),
5: ([(2,4),(1,5),(1,4),(0,6),(0,5),(0,4)],
    [(3,2),(3,1),(3,0),(2,2),(2,1),(1,2)]),
7: ([(2,6),(1,6),(1,1),(0,6),(0,4),(0,1)],
    [(3,5),(3,2),(3,0),(2,5),(2,0),(1,0)])
}


def b4_certificate():
    P1={ (0,-1):-1,(0,-2):1,(0,-3):-1,
         (0,-5):1,(0,-6):-1,(0,-7):1}
    P3={ (0,-1):-1,(0,-2):-1,(0,-3):-1,
         (0,-5):1,(0,-6):1,(0,-7):1}
    expected={1:[],3:[F(-2)],5:[F(2)],7:[]}
    candidates=0
    for e,P in [(1,P1),(3,P3),(5,scale(-1,P3)),(7,scale(-1,P1))]:
        endpoint=[]
        for j in range(4):
            d=(e*j+3)//4
            d+=int((d-j)%2==0)
            dp=(e*(j+1)+3)//4
            dp+=int((dp-j)%2==0)
            endpoint.extend([mono(z=e*j-4*d),mono(z=e*(j+1)-4*dp,c=-1)])
        assert add(*endpoint)==P
        T=add(mul(add(one,mono(z=-1,c=-1)),add(mono(z=4),scale(-1,one)),P),
              mul(add(mono(z=4,c=2),mono(z=3,c=-1),scale(-1,one)),
                  add(one,mono(z=-8,c=-1))))
        U=add(mono(w=4),mono(z=3,c=-1),mono(z=4),mono(w=4,z=4,c=-1),
              mul(add(mono(z=1),scale(-1,one)),
                  add(*(mono(w=(-e*j)%4,z=j-1) for j in range(1,4)))))
        pos,neg=R[e]
        re=add(*(mono(w=i,z=j) for i,j in pos),
               *(mono(w=i,z=j,c=-1) for i,j in neg))
        lhs=mul(mono(z=12),
                add(scale(2,mul(add(one,mono(z=-8,c=-1)),U)),
                    scale(-1,mul(add(one,mono(w=4,c=-1)),T))))
        rhs=mul(mono(z=4,c=-2 if e in (1,3) else 2),
                add(mono(w=1),scale(-1,one)),
                add(mono(z=2),mono(z=1,c=-2),one),
                add(mono(z=1),one),add(mono(z=2),one),re)
        assert lhs==rhs
        i,j=pos[0]
        cand=sorted({F(t-j,i-v) for v,t in neg if v!=i})
        candidates+=len(cand)
        good=[]
        for x in cand:
            if sorted(i*x+j for i,j in pos)==sorted(i*x+j for i,j in neg):
                good.append(x)
                # There is a mandatory unit-coefficient matching equation
                # at each passing value, even for composite p.
                mandatory=(3,4) if e==3 else (2,4)
                i0,j0=mandatory
                match=[(v,t) for v,t in neg if i0*x+j0==v*x+t]
                assert len(match)==1 and abs(i0-match[0][0])==1
        assert good==expected[e]
    return candidates


def main():
    small=moment=sparse=0
    for p in range(3,32,2):
        for b in range(1,p):
            if gcd(p,b)!=1:continue
            target=forced_hist(p,b)
            successes=[]
            for a in range(b%2,p,2):
                q=a*p+b
                if q<=1:continue
                h=actual_hist(p,a,b)
                ok=h==target
                assert ok==direct(p,a,b)
                small+=1
                if gcd(p,b*b-1)==1:
                    c=pow(6*b,-1,p)*(b*b-1)%p
                    base=sum((b*k//p)**2 for k in range(p))
                    assert (sum(u*u*v for u,v in enumerate(h))-base-c*a)%p==0
                    cand=(sum(u*u*v for u,v in enumerate(target))-base)*pow(c,-1,p)%p
                    if ok:assert a==cand
                    moment+=1
                if ok:
                    successes.append(a)
                    assert old(p,q)
                    if b%2 and b>=3:
                        r={j:(-p*j)%b for j in range(1,b)}
                        l=sorted((a*r[j]+b*j)%p for j in r)
                        rr=sorted(b*(r[j]+a*(j%2))%p for j in r)
                        assert l==rr
                        sparse+=1
            if gcd(p,b*b-1)==1:assert len(successes)<=1

    finite=[];n4=0
    for p in range(5,84,2):
        for a in range(0,p,2):
            n4+=1
            if direct(p,a,4):
                finite.append((p,a))
                assert old(p,a*p+4)
    assert n4==900
    assert finite==[(5,0),(5,2),(7,2)]+[(p,8) for p in range(13,78,8)]

    rat=passing=0
    for b in range(5,102,2):
        for s in range(1,b):
            if gcd(s,b)!=1:continue
            r={j:(-s*j)%b for j in range(1,b)}
            A=F(12*sum((j-b*(j%2))*r[j] for j in r),b*b-1)
            assert abs(A)<=2*b-3
            l=sorted(A*r[j]+b*j for j in r)
            rr=sorted(b*(r[j]+A*(j%2)) for j in r)
            if l==rr:
                passing+=1
                assert A in (0,b,-b)
                if A==b:assert s==b-1 or 2*s%b==1
            rat+=1

    large=large_pass=0
    for b in (5,7,9,11):
        # Near the precise large-lift threshold, including composite p.
        pp=[]
        for residue in (b-1,(b+1)//2,1):
            p=8*b**4+1
            while p%2==0 or p%b!=residue:p+=1
            pp.append(p)
        factor=3 if b%3 else 5
        p=factor*(8*b**4+1)
        while gcd(p,b)!=1:p+=2*factor
        pp.append(p)
        for p in sorted(set(pp)):
            if gcd(p,b)!=1:continue
            target=forced_hist(p,b)
            for a in sorted({1,3,b,b+2,p-2}):
                if p//gcd(a,p)<=8*b**4:continue
                ok=actual_hist(p,a,b)==target
                rhs=(a==b and (p%b==b-1 or 2*p%b==1))
                assert ok==rhs
                large+=1
                large_pass+=ok
    candidates=b4_certificate()
    print("EL almost-Pick exact supplementary checks")
    print(f"Direct-vs-histogram admissible cases (p<=31): {small}")
    print(f"Second-moment congruences / candidate comparisons: {moment}")
    print(f"Odd-residue sparse multiset necessity on passing small cases: {sparse}")
    print(f"Residue-four integer cases: {n4}; passes: {len(finite)}")
    print("Residue-four Laurent factorizations: 4; exact candidate values:",candidates)
    print(f"Odd-residue rational multiset samples: {rat}; equal: {passing}")
    print(f"Large-lift samples: {large}; solutions: {large_pass}")
    print("PASS (all-degree/parameter-range proofs in proof.md)")


if __name__=="__main__":
    main()
