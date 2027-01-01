#!/usr/bin/env python3
"""Exact-arithmetic regression checks; not a replacement for the proof."""
from fractions import Fraction as F
from itertools import combinations, product


def valid_triangle(a2, b2, d2):
    return min(a2, b2, d2) > 0 and 4*a2*b2 > (a2+b2-d2)**2


def dot(x, y):
    return sum((a*b for a, b in zip(x, y)), F(0))


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def mul(t, x):
    return tuple(t*a for a in x)


def deficit(x):
    return 1-dot(x, x)


def triangle_checks():
    deformations = identities = bin_checks = 0
    parameters = sorted({F(i,j) for j in range(2,28) for i in range(1,j)})
    for u in parameters:
        # Rational samples on the positive quadrant of the unit circle.
        p, q = (1-u*u)/(1+u*u), 2*u/(1+u*u)
        s = p+q
        assert 0 < p < 1 and 0 < q < 1 and p*p+q*q == 1 and s > 1
        a2, b2, D2 = 2*(1-p), 2*(1-q), F(2)
        assert valid_triangle(a2,b2,D2)
        eta = F(1,2)
        while True:
            a02,b02 = D2*(1-(1+eta)*p), D2*(1-(1+eta)*q)
            if valid_triangle(a02,b02,D2):
                break
            eta /= 2
        assert max(a02,b02) < D2
        assert (1-a02/D2)**2+(1-b02/D2)**2 > 1
        for initial_t in (F(1,3), F(1,10), F(1,100)):
            t = initial_t
            while True:
                at2,bt2,Dt2 = a2-t*a02,b2-t*b02,(1-t)*D2
                if t < 1/(1+eta) and valid_triangle(at2,bt2,Dt2):
                    break
                t /= 2
            scale = (1-(1+eta)*t)/(1-t)
            assert 0 < scale < 1
            assert 1-at2/Dt2 == scale*p and 1-bt2/Dt2 == scale*q
            assert (1-at2/Dt2)**2+(1-bt2/Dt2)**2 < 1
            assert max(at2,bt2) < Dt2
            assert (at2+t*a02,bt2+t*b02,Dt2+t*D2) == (a2,b2,D2)
            deformations += 1

        # Circumcenter relative to an enclosing-ball center. All samples
        # have strictly positive deficits; no use of a floating point angle.
        for extra in (F(0), F(1,100), F(-1,100)):
            o = (F(-1,10), F(-1,10), extra)
            A = add(o,(F(1),F(0),F(0)))
            B = add(o,(F(0),F(1),F(0)))
            C = add(o,(p,q,F(0)))
            assert dot(add(A,mul(-1,B)),add(A,mul(-1,B))) == D2
            assert dot(add(A,mul(-1,C)),add(A,mul(-1,C))) == a2
            assert dot(add(B,mul(-1,C)),add(B,mul(-1,C))) == b2
            da,db,dc = map(deficit,(A,B,C))
            assert min(da,db,dc) > 0
            assert dc == p*da+q*db+(s-1)*dot(o,o)
            assert dc > s*min(da,db)
            identities += 1

        # For r bins and d+1 <= s^r, endpoints and midpoints all have
        # exactly one bin, with inclusive last endpoint.
        for r in range(2,11):
            for d in (2,3,5,9,20,40):
                if d+1 > s**r:
                    continue
                h = F(1,d+1)
                ends = [h*s**j for j in range(r+1)]
                assert ends[0] == h and ends[-1] >= 1
                samples = {h,F(1)}
                for lo,hi in zip(ends,ends[1:]):
                    assert hi == s*lo
                    samples |= {lo,hi,(lo+hi)/2}
                for x in samples:
                    if not h <= x <= 1:
                        continue
                    belongs = [j for j in range(r) if
                               ends[j] <= x < ends[j+1] or
                               (j == r-1 and ends[j] <= x <= ends[j+1])]
                    assert len(belongs) == 1
                    j, = belongs
                    assert ends[j] <= x <= ends[j]*s
                    bin_checks += 1

        # Deliberately test the equality h*s^r=1, independent of
        # whether d+1=s^r can happen for the rational sample.
        for r in range(2,6):
            h = 1/s**r
            ends = [h*s**j for j in range(r+1)]
            assert ends[-1] == 1 and ends[-2]*s == 1
            assert sum(ends[j] <= 1 < ends[j+1] or
                       (j == r-1 and ends[j] <= 1 <= ends[j+1])
                       for j in range(r)) == 1
            bin_checks += 1
    return len(parameters),deformations,identities,bin_checks


def gram(m, array):
    pairs = list(combinations(range(m),2))
    distances = {ij:v for ij,v in zip(pairs,array)}
    def d(i,j):
        return F(0) if i == j else distances[tuple(sorted((i,j)))]
    return [[(d(i,m-1)+d(j,m-1)-d(i,j))/2
             for j in range(m-1)] for i in range(m-1)]


def positive_definite(M):
    a = [row[:] for row in M]
    # Symmetric Schur complements; all pivots positive iff SPD.
    for k in range(len(a)):
        pivot = a[k][k]
        if pivot <= 0:
            return False
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                a[i][j] -= a[i][k]*a[k][j]/pivot
    return True


def closure_checks():
    aux_count = recoveries = zero_weights = 0
    for m in range(2,9):
        # Squared distances of an origin plus scaled orthogonal vectors.
        w = []
        lengths2 = [F(i+1,m) for i in range(m-1)] + [F(0)]
        for i,j in combinations(range(m),2):
            w.append(lengths2[i]+lengths2[j])
        maximum = max(w)
        w = [x/maximum for x in w]
        N = len(w)
        assert max(w) == 1 and positive_definite(gram(m,w))
        b = F(1,4)
        while True:
            auxiliary = []
            for j in range(N):
                for sign in (+1,-1):
                    array = w[:]
                    array[j] += sign*b
                    auxiliary.append(array)
            if all(positive_definite(gram(m,a)) for a in auxiliary):
                break
            b /= 2
        aux_count += len(auxiliary)

        # Use rational perturbations of w_n, normalized again to max 1;
        # choose rational t with norm(w_n-w)/t small enough for the
        # fixed l1 correction ball. These check the algebra, not
        # the almost-Ramsey status of the numerical sample arrays.
        for j,sign,k in product(range(N),(+1,-1), (4,16,64)):
            t = F(1,k)
            v = w[:]
            v[j] += sign*b*t*t/(4*N)
            largest = max(v)
            w_n = [x/largest for x in v]
            assert max(w_n) == 1 and positive_definite(gram(m,w_n))
            z = [(x-(1-t)*y)/t for x,y in zip(w,w_n)]
            z_minus_w = [x-y for x,y in zip(z,w)]
            l1 = sum(map(abs,z_minus_w),F(0))
            assert l1 <= b
            weights = []
            for vj in z_minus_w:
                weights += [max(vj,0)/b,max(-vj,0)/b]
            remainder = 1-sum(weights)
            weights[0] += remainder/2
            weights[1] += remainder/2
            assert min(weights) >= 0 and sum(weights) == 1
            zero_weights += weights.count(0)
            recombine = [sum((lam*a[i] for lam,a in zip(weights,auxiliary)),F(0))
                         for i in range(N)]
            assert recombine == z and positive_definite(gram(m,z))
            assert [(1-t)*x+t*y for x,y in zip(w_n,z)] == w
            recoveries += 1
    return aux_count,recoveries,zero_weights


if __name__ == "__main__":
    samples,deformations,identities,bins = triangle_checks()
    auxiliaries,recoveries,zeros = closure_checks()
    print("Rational critical angle parameter samples:",samples)
    print("Exact compensating triangle deformations:",deformations)
    print("Translated strict deficit identities:",identities)
    print("Multiplicative bin membership/endpoints:",bins)
    print("Positive-definite simplex auxiliary arrays:",auxiliaries)
    print("Exact convex correction/recovery samples:",recoveries)
    print("Zero convex weights encountered:",zeros)
    print("All exact arithmetic regression checks passed.")
