#!/usr/bin/env python3
"""Exact finite checks of the subgroup-criterion applications."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from math import factorial


@lru_cache(None)
def partitions(n, maxpart=None):
    if n == 0:
        return ((),)
    m = n if maxpart is None else min(n, maxpart)
    return tuple((a,) + t for a in range(m, 0, -1)
                 for t in partitions(n-a, a))


@lru_cache(None)
def two_row_chars(cycle_type):
    r = sum(cycle_type)//2
    c = [1] + [0]*r
    for d in cycle_type:
        for i in range(r, d-1, -1):
            c[i] += c[i-d]
    return tuple(c[i] - (c[i-1] if i else 0) for i in range(r+1))


@lru_cache(None)
def class_rows(n):
    F = factorial(n)
    rows = []
    for p in partitions(n):
        z = 1
        for d, m in Counter(p).items():
            z *= d**m * factorial(m)
        assert F % z == 0
        rows.append((p, F//z, two_row_chars(p)))
    assert sum(w for _, w, _ in rows) == F
    return tuple(rows)


def stable_kronecker_checks():
    checks = 0
    for n in range(3, 25):
        F = factorial(n)
        rows = class_rows(n)
        for b in range(1, n//2+1):
            a = n-b
            for r in range(min(b, a-b)+1):
                value = sum(w*c[b]**2*c[r] for _, w, c in rows)
                assert value == F*(r//2+1), (a,b,r,value)
                checks += 1
    assert checks == 549
    print("Stable two-row Kronecker character-sum checks:", checks)


def restriction_checks():
    checks = normchecks = 0
    for a in range(1, 17):
        for b in range(1, min(a, 16-a)+1):
            D = factorial(a)*factorial(b)
            rows = []
            norm = count = 0
            for p, wp, cp in class_rows(a):
                for q, wq, cq in class_rows(b):
                    c = two_row_chars(tuple(sorted(p+q,reverse=True)))[b]
                    rows.append((wp*wq*c,cp,cq))
                    norm += wp*wq*c*c
            for i in range(a//2+1):
                for j in range(b//2+1):
                    v = sum(w*cp[i]*cq[j] for w, cp, cq in rows)
                    t = b-i-j
                    expected = int(0 <= t <= min(a-2*i,b-2*j))
                    assert v == D*expected, (a,b,i,j,v)
                    if i == j == 0:
                        assert expected == 1
                    count += expected
                    checks += 1
            # All irreducible restriction factors have now been accounted
            # for, since the total norm equals the sum of these squares.
            assert norm == D*count
            normchecks += 1
    assert (checks,normchecks) == (704,64)
    print("Young-subgroup factor multiplicities:", checks)
    print("Complete restriction norms:", normchecks)


def add_mod_rank(basis, v, p):
    v = [x % p for x in v]
    for i in sorted(basis):
        if v[i]:
            c = v[i]
            v = [(x-c*y) % p for x,y in zip(v,basis[i])]
    for i,x in enumerate(v):
        if x:
            inv = pow(x,-1,p)
            basis[i] = [(inv*y) % p for y in v]
            return


def regular_labels(r):
    labels = list(permutations(range(r)))
    index = {x:i for i,x in enumerate(labels)}
    left = [tuple(index[tuple(h[j] for j in k)] for k in labels)
            for h in labels]
    assert labels[0] == tuple(range(r))
    assert all(sorted(row) == list(range(len(labels))) for row in left)
    assert {row[0] for row in left} == set(range(len(labels)))
    return labels,left


def wreath_checks():
    for r in (4,5):
        labels,left = regular_labels(r)
        m = len(labels)
        weights = set()
        for i in range(m):
            for j in range(m):
                if i == j:
                    continue
                v = bytearray(m)
                v[i],v[j] = 1,2
                weights.add(bytes(v))
        assert len(weights) == m*(m-1)
        assert bytes(m) not in weights
        base = {}
        for row in left:
            add_mod_rank(base,[1+(m*m-1)*(i==row[0]) for i in range(m)],1009)
        assert len(base) == m
        # Inner product of the regular character with the standard
        # character (fixed-point count minus 1).
        mult = sum((m if h==labels[0] else 0) *
                   (sum(i==h[i] for i in range(r))-1)
                   for h in labels)
        assert mult == m*(r-1)
        print("Wreath r=%d: d=%d, distinct offdiagonal weights=%d, "
              "diagonal rank=%d, regular standard multiplicity=%d"
              % (r,m,len(weights),len(base),mult//m))


def actual_small_orbit():
    labels,left = regular_labels(3)
    m = len(labels)
    p = 13
    omega = 3
    assert (omega*omega+omega+1) % p == 0 and omega != 1
    basis = {}
    count = 0
    for row in left:
        x = [1+(m-1)*(i==row[0]) for i in range(m)]
        for exponents in product(range(3), repeat=m):
            u = [x[i]*pow(omega,exponents[i],p) % p for i in range(m)]
            v = [x[i]*pow(omega,-exponents[i],p) % p for i in range(m)]
            add_mod_rank(basis,[u[i]*v[j] for i in range(m) for j in range(m)],p)
            count += 1
    assert count == m*3**m
    assert len(basis) == m*m
    print("Actual wreath r=3 orbit vectors:",count)
    print("Actual rank modulo 13:",len(basis))


if __name__ == "__main__":
    stable_kronecker_checks()
    restriction_checks()
    wreath_checks()
    actual_small_orbit()
    print("ALL EXACT CHECKS PASSED")
