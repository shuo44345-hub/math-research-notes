"""Exact finite regression tests for the proof, not its mathematical substitute."""
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial
from random import Random

ZERO = (0, 0, 0, 0)
ONE = {ZERO: 1}


def plus(f, g, sign=1):
    out = dict(f)
    for e, c in g.items():
        out[e] = out.get(e, 0) + sign * c
        if not out[e]:
            del out[e]
    return out


def times(f, g, cap=None):
    out = defaultdict(int)
    for e, a in f.items():
        for k, b in g.items():
            v = tuple(i + j for i, j in zip(e, k))
            if cap is None or all(i <= j for i, j in zip(v, cap)):
                out[v] += a*b
    return {e: c for e, c in out.items() if c}


@lru_cache(None)
def perms(n):
    return tuple((p, (-1)**sum(p[i] > p[j] for i in range(n)
                               for j in range(i+1, n)))
                 for p in permutations(range(n)))


def determinant(M, cap=None):
    n = len(M)
    out = {}
    for p, sgn in perms(n):
        if any(not M[i][j] for i, j in enumerate(p)):
            continue
        term = ONE
        for i, j in enumerate(p):
            term = times(term, M[i][j], cap)
        out = plus(out, term, sgn)
    return out


def tri_tests():
    total = 0
    for kappa in (Q(1), Q(3, 2)):
        diag = {ZERO: 1, (1,1,0,0): kappa, (0,0,1,1): kappa}
        above = {(1,0,1,0): kappa}
        below = {(0,1,0,1): kappa}
        bands = {-1: below, 0: diag, 1: above}
        # Independent positive expansion from the final sum in (6).
        D = []
        for m in range(6):
            out = defaultdict(int)
            for j in range(m+1):
                for ell in range(m-j+1):
                    h = m-j-ell
                    out[ell,ell,h,h] += comb(j+ell,ell)*comb(j+h,h)*kappa**(ell+h)
            D.append(dict(out))
        for n in range(1,6):
            for rr in combinations(range(-2,4),n):
                for cc in combinations(range(-2,4),n):
                    direct = determinant([[bands.get(j-i,{}) for j in cc] for i in rr])
                    predicted = ONE
                    i = 0
                    while i < n:
                        if rr[i] != cc[i]:
                            predicted = times(predicted,bands.get(cc[i]-rr[i],{}))
                            i += 1
                        else:
                            start = i
                            i += 1
                            while i<n and rr[i]==cc[i] and rr[i]==rr[i-1]+1:
                                i += 1
                            predicted = times(predicted,D[i-start])
                    assert direct == predicted and all(c >= 0 for c in direct.values())
                    total += 1
    return total


def kernel_tests():
    total = 0
    for A, B in product(range(-2,3),repeat=2):
        h = A-B
        # Build the symbol using the exact CT expansion of (14)/(15),
        # independently from the two aligned coefficient conditions in (12).
        expanded = {}
        for m in range(7):
            Xdeg, Ydeg = m+max(-h,0), m+max(h,0)
            for i in range(Xdeg+1):
                l = Xdeg-i
                for j in range(Ydeg+1):
                    k = Ydeg-j
                    if max(i,j,k,l) > 3:
                        continue
                    r = A+i-j
                    expanded[(r,i,j,k,l)] = Q(comb(Xdeg,i)*comb(Ydeg,j),
                                               factorial(m)*factorial(m+abs(h)))
        for r in range(-5,6):
            for i,j,k,l in product(range(4),repeat=4):
                expected = (Q(1,factorial(i)*factorial(j)*factorial(k)*factorial(l))
                            if i-j==r-A and k-l==r-B else 0)
                assert expanded.get((r,i,j,k,l),0) == expected
                total += 1
    # Check the exact coefficient relation in (8)--(10), no numerical roots.
    laguerre = 0
    for N in range(1,30):
        for h in range(8):
            for m in range(N+1):
                q1 = Q(comb(N,m), N**m*factorial(m+h))
                q2 = Q(factorial(N)*comb(N+h,N-m),factorial(N+h)*factorial(m)*N**m)
                assert q1 == q2
                laguerre += 1
    return total,laguerre


@lru_cache(None)
def compositions(n,s):
    if n==1:
        return ((s,),)
    return tuple((a,)+r for a in range(s+1) for r in compositions(n-1,s-a))


@lru_cache(None)
def direct(r, types):
    """Count assignments of named singleton / omitted variables by multinomials."""
    s,t,u = types
    if sum(r) != s+(len(r)-1)*t+len(r)*u or min(r)<0:
        return 0
    A = t+u
    count = 0
    for q in compositions(len(r),t):
        p = tuple(ri-A+qi for ri,qi in zip(r,q))
        if min(p)<0 or sum(p)!=s:
            continue
        den = 1
        for pi,qi in zip(p,q):
            den *= factorial(pi)*factorial(qi)
        val, rem = divmod(factorial(s)*factorial(t),den)
        assert rem==0
        count += val
    return count


def coefficient(rows, cols, tx, ty):
    out = 0
    for p,sgn in perms(len(rows)):
        r = tuple(cols[j]-rows[i] for i,j in enumerate(p))
        if min(r)>=0:
            out += sgn*direct(tuple(sorted(r)),tx)*direct(tuple(sorted(r)),ty)
    return out


def egf_coefficient(rows, cols, tx, ty):
    s,t,u = tx
    sp,tp,up = ty
    cap = (s,t,sp,tp)
    A,B = t+u,tp+up
    @lru_cache(None)
    def K(r):
        out = {}
        for i,j,k,l in product(*(range(p+1) for p in cap)):
            if i-j==r-A and k-l==r-B:
                out[i,j,k,l] = Q(1,factorial(i)*factorial(j)*factorial(k)*factorial(l))
        return out
    res = determinant([[K(j-i) for j in cols] for i in rows],cap)
    return res.get(cap,0)*factorial(s)*factorial(t)*factorial(sp)*factorial(tp)


def choices(n,D):
    return [(D-(n-1)*t-n*u,t,u) for u in range(D//n+1)
            for t in range((D-n*u)//(n-1)+1)]


def coefficient_tests():
    rng = Random(20270101)
    total = {n:0 for n in range(3,7)}
    positive = 0
    egf = 0
    # Sample genuine skew minors from independent ordered row and column lists.
    for n in range(3,7):
        cases = []
        for _ in range(140):
            rows = tuple(sorted(rng.sample(range(-2,n+4),n)))
            cols = tuple(sorted(rng.sample(range(-1,n+6),n)))
            if any(j<i for i,j in zip(rows,cols)):
                continue
            cases.append((rows,cols))
        # Rectangles of unbounded theoretical width, including block shapes.
        for width in range(1,6):
            cases.append((tuple(range(n)),tuple(range(width,width+n))))
        for rows,cols in cases:
            D = sum(cols)-sum(rows)
            types = choices(n,D)
            if n==3 and D<=14:
                pairs = product(types,repeat=2)
            else:
                pairs = [(rng.choice(types),rng.choice(types)) for _ in range(15)]
            for tx,ty in pairs:
                value = coefficient(rows,cols,tx,ty)
                assert value >= 0
                positive += value>0
                total[n] += 1
                if D<=8 and egf<220:
                    assert value == egf_coefficient(rows,cols,tx,ty)
                    egf += 1
    # Explicit absent-variable extreme test, all three rows and two columns of cells.
    assert coefficient((0,1,2),(2,3,4),(0,3,0),(3,0,1)) >= 0
    return total,positive,egf


a = tri_tests()
b,c = kernel_tests()
d,e,f = coefficient_tests()
print(f"tridiagonal arbitrary minors, exact symbolic factorization: {a}")
print(f"bilateral exponential/CT symbol coefficient checks: {b}")
print(f"finite Laguerre coefficient identities: {c}")
print("monomial coefficient tests by minor order: " + ", ".join(f"{k}={v}" for k,v in d.items()))
print(f"strictly positive sampled coefficients: {e}; independent EGF determinant replays: {f}")
print("PASS (finite regression only; proof covers all stated parameters)")
