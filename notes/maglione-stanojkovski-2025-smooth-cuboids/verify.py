#!/usr/bin/env python3
"""Direct orbit enumeration for the pointed short-Weierstrass models."""
from math import gcd, isqrt


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))


def order(u,p):
    z,d=u,1
    while z!=1:
        z=z*u%p
        d+=1
    return d


def conjecture(p):
    return p*p+p-gcd(p-2,3)+gcd(p-1,4)


def enumerate_orbits(p):
    # b is uniquely determined by the coordinate triple (a,x,y).
    # Use a byte per possible triple, not a quadratic/cubic-size tuple set.
    seen=bytearray(p**3)
    power={u:(pow(u,2,p),pow(u,3,p),pow(u,4,p),pow(u,6,p))
           for u in range(1,p)}
    fixed=[0]*p
    singular=singular_y0=orbits=valid=0
    for a in range(p):
        ac=4*a*a*a%p
        for x in range(p):
            ax=(x*x*x+a*x)%p
            start=(a*p+x)*p
            for y in range(p):
                if seen[start+y]:
                    continue
                b=(y*y-ax)%p
                if (ac+27*b*b)%p==0:
                    singular+=1
                    singular_y0+=(y==0)
                    continue
                orbit=set()
                stabilizer=[]
                for u,(u2,u3,u4,u6) in power.items():
                    aa,xx,yy=a*u4%p,x*u2%p,y*u3%p
                    bb=b*u6%p
                    assert (yy*yy-xx*xx*xx-aa*xx-bb)%p==0
                    assert (4*aa*aa*aa+27*bb*bb)%p!=0
                    q=(aa*p+xx)*p+yy
                    orbit.add(q)
                    if (aa,bb,xx,yy)==(a,b,x,y):
                        stabilizer.append(u)
                assert len(orbit)*len(stabilizer)==p-1
                assert start+y in orbit
                for q in orbit:
                    assert not seen[q]
                    seen[q]=1
                # The scalar group is abelian; a scalar fixing a
                # representative fixes the entire orbit, and vice versa.
                for u in stabilizer:
                    fixed[u]+=len(orbit)
                valid+=len(orbit)
                orbits+=1
    assert sum(seen)==valid
    assert valid+singular==p**3
    assert singular==p*p and singular_y0==2*p-1
    assert valid==p*p*(p-1)
    for u in range(1,p):
        d=order(u,p)
        expected=valid if d==1 else (p-1)**2 if d==2 else p-1 if d in (3,4) else 0
        assert fixed[u]==expected, (p,u,d,fixed[u],expected)
    assert sum(fixed)==orbits*(p-1)
    assert orbits==conjecture(p)
    return valid,orbits,p-1


def main():
    cases=[p for p in range(5,128) if prime(p)]
    old={5:31,7:57,11:131,13:185,17:307,19:381,23:551,29:871,31:993,
         37:1409,41:1723,43:1893,47:2255,53:2863,59:3539,61:3785,
         67:4557,71:5111,73:5405,79:6321,83:6971,89:8011,97:9509}
    tuples=orbits=scalars=0
    for p in cases:
        size,n,nscalar=enumerate_orbits(p)
        if p in old:
            assert n==old[p]
        tuples+=size
        orbits+=n
        scalars+=nscalar
        print(f"  p={p:3d}: {size:8d} valid tuples, {n:5d} orbits; fixed counts PASS.")
    assert set(p%12 for p in cases if p>97)=={1,5,7,11}
    print(f"PASS: {len(cases)} primes 5..127 "
          f"({sum(p>97 for p in cases)} beyond 97); {tuples} tuples, "
          f"{orbits} orbits, {scalars} scalar fixed counts; all 23 original prime entries.")


if __name__=="__main__":
    main()
