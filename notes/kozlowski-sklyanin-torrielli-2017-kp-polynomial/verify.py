#!/usr/bin/env python3
"""Exact finite checks for KST Conjecture 4; no symbolic/numerical black box."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations
from math import comb, factorial


def clean(c):
    return {k: v for k, v in c.items() if v}


def free_word_check(m):
    # T_m is the unnormalized polynomial pair sum.  Represent exponent words
    # by m-tuples, including zero entries.  Check twice T_m against the
    # bracket expansion in (9), with its coefficient extraction multiplied
    # by (m-1)! to use only integers.
    original = Counter()
    for i in range(m):
        for j in range(i+1, m):
            d = j-i
            for k in range(m):
                word = [0]*m
                word[i], word[j] = k, m-1-k
                original[tuple(word)] += (
                    2*(-1)**d*comb(m-1, d-1)*comb(m-1, k)*(-1)**(m-1-k))
    brackets = Counter()
    for p in range(m-1):
        q = m-2-p
        for k in range(m):
            l = m-1-k
            base = (-1)**(m-1+p+l)*comb(m-1,k)
            for i in range(p+1):
                u = (0,)*i + (k,) + (0,)*(p-i)
                for j in range(q+1):
                    v = (0,)*j + (l,) + (0,)*(q-j)
                    coeff = base*(-1)**(p-i+q-j)*comb(p,i)*comb(q,j)
                    brackets[u+v] += coeff
                    brackets[v+u] -= coeff
    assert clean(original) == clean(brackets), m
    return len(clean(original))


def coefficient_system(a,b):
    m = a+b
    z = -F(factorial(a)*factorial(b), factorial(m-1))
    if b == 1:
        assert z == -1
        return
    w = -F(factorial(b-1)*factorial(a+1), factorial(m-1))
    u, v, x = comb(m-1,a), comb(m-1,a+1), comb(m-1,a-1)
    assert u*u > v*x
    assert u*z-v*w == -1 and -x*z+u*w == -1


def den(m):
    return 1 if m==1 else factorial(m)*(m-1)


def pair_numerator(values):
    m = len(values)
    if m == 1:
        return 1
    return 2*sum((-1)**(j-i)*comb(m-1,j-i-1)*(values[i]-values[j])**(m-1)
                 for i in range(m) for j in range(i+1,m))


def progression_check(m,t1,t2):
    t = t1+t2
    c = t1*t2
    gamma = F(c-t*t,12)
    beta2 = F(-c*t,4)
    assert t1**3+12*gamma*t1-4*beta2 == 0
    v = tuple(13-i*t1 for i in range(1,m+1))
    # Direct evaluation of the source pair sum, independent of the gauge.
    assert F(pair_numerator(v),den(m)) == (-t1)**(m-1)
    K = sum(z*z for z in v)-F(sum(v)**2,m)
    assert K == F(t1*t1*m*(m*m-1),12)
    bulk = (K+(m**3-m)*gamma)*(-t1)**(m-1)
    for a in range(1,m):
        b=m-a
        vab=b*sum(v[:a])-a*sum(v[a:])
        vba=a*sum(v[:b])-b*sum(v[b:])
        assert vab==vba==F(a*b*m*t1,2)
        assert (vab+vba)*(-t1)**(m-2)+a*b*m*(-t1)**(m-1)==0
        bulk += 2*beta2*a*b*(-t1)**(m-2)
    assert bulk == 0


def weighted_check(values,gamma,beta2):
    # Compute the literal antisymmetrizer (8.6)-(8.7).  R_r has integer
    # numerator N_r / den(r). Aggregate integer sums first, divide exactly
    # afterward.  The two block assignments are included separately even
    # when their lengths coincide.
    m=len(values)
    weights=[[0]*m for _ in range(m)]
    for i in range(m):
        for j in range(m):
            d=values[j]-values[i]
            weights[i][j]=(d**3+12*gamma*d-4*beta2)*(-1 if i>j else 1)
    # Table of the contribution of two specified indices at each separation.
    terms={}
    for r in range(2,m+1):
        for d in range(1,r):
            scale=2*(-1)**d*comb(r-1,d-1)
            terms[r,d]=tuple(tuple(scale*(values[i]-values[j])**(r-1)
                                    for j in range(m)) for i in range(m))
    def numerator(w):
        r=len(w)
        if r==1:
            return 1
        return sum(terms[r,j-i][w[i]][w[j]]
                   for i in range(r) for j in range(i+1,r))
    small=lru_cache(maxsize=None)(numerator)
    def block(w):
        return small(w) if len(w)<=5 else numerator(w)
    mass_sum=0
    prod=[0]*m
    vprod=[0]*m
    total=sum(values)
    visits=nonzero_weights=0
    for order in permutations(range(m)):
        visits+=1
        w=1
        for i in range(m):
            for j in range(i+1,m):
                w*=weights[order[i]][order[j]]
        if not w:
            continue
        nonzero_weights+=1
        mass_sum+=w*numerator(order)
        prefix=0
        for a in range(1,m):
            prefix+=values[order[a-1]]
            g=w*block(order[:a])*block(order[a:])
            prod[a]+=g
            vprod[a]+=g*(m*prefix-a*total)
    r=F(mass_sum,den(m))
    K=sum(z*z for z in values)-F(total**2,m)
    bulk=(K+(m**3-m)*gamma)*r
    for a in range(1,m):
        b=m-a
        d=den(a)*den(b)
        bulk+=2*beta2*a*b*F(prod[a],d)
        assert F(vprod[a]+vprod[b],d)+a*b*m*r==0, (m,gamma,beta2,a)
    assert bulk==0, (m,gamma,beta2)
    assert visits==factorial(m) and nonzero_weights>0
    return visits, nonzero_weights, bool(r)


def main():
    words=sum(free_word_check(m) for m in range(2,17))
    for a in range(1,51):
        for b in range(1,51):
            coefficient_system(a,b)
    print(f"Free-word identity: masses 2..16, {words} nonzero word coefficients; exact PASS.")
    print("Bracket scalar system: 2500 ordered pairs; exact PASS.")

    roots=((-2,-4),(-2,-2),(3,-5),(1,2))
    for m in range(2,51):
        for t1,t2 in roots:
            progression_check(m,t1,t2)
    print("Progression pair sums, bulk and jumps: 196 parameter/mass cases; exact PASS.")

    base=(0,-3,1,6,-8,10,4,-13,17)
    cases=[(m,2,1) for m in range(2,10)]
    cases += [(m,-1,4) for m in range(2,8)]  # repeated root cubic
    cases += [(m,0,3) for m in range(2,8)]
    visits=nonzero_weights=nonzero_images=0
    jumps=0
    for m,g,b in cases:
        n,w,nz=weighted_check(base[:m],g,b)
        visits+=n
        nonzero_weights+=w
        nonzero_images+=nz
        jumps+=m-1
        print(f"  M={m}, gamma={g}, beta^2={b}: {n} permutations, "
              f"{m-1} ordered jumps and bulk PASS.")
    print(f"Literal weighted antisymmetrization: {len(cases)} bulk, {jumps} jumps; "
          f"{visits} permutations ({nonzero_weights} nonzero weights), "
          f"{nonzero_images} nonzero R images; exact PASS.")


if __name__=="__main__":
    main()
