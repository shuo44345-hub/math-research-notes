#!/usr/bin/env python3
"""Exact certificate of the inequalities and finite structural regressions."""
from fractions import Fraction as F
from itertools import product
from math import comb
import random


def transpose(R):
    return tuple(zip(*R))


def closure(R):
    n = len(R)
    C = [list(row) for row in R]
    for i in range(n):
        C[i][i] = True
    for k in range(n):
        for i in range(n):
            if C[i][k]:
                for j in range(n):
                    C[i][j] |= C[k][j]
    return tuple(tuple(row) for row in C)


def comparable_mass(R, w):
    n = len(w)
    return sum(F(x*x, 2) for x in w) + sum(
        w[i]*w[j] for i in range(n) for j in range(i+1, n)
        if R[i][j] or R[j][i]
    )


def topological_scc_order(R):
    n = len(R)
    remaining = set(range(n))
    classes = []
    while remaining:
        v = min(remaining)
        S = tuple(u for u in sorted(remaining) if R[v][u] and R[u][v])
        assert S
        classes.append(S)
        remaining.difference_update(S)
    order = []
    left = list(classes)
    while left:
        S = next((S for S in left if not any(
            R[T[0]][S[0]] for T in left if T != S)), None)
        assert S is not None, "quotient order should be acyclic"
        order.extend(S)
        left.remove(S)
    return order


def tail_check(R, w):
    """Check the unordered mass as computed through one linear extension."""
    order = topological_scc_order(R)
    s = sum(w)
    d = max(sum(w[v] for v in range(len(w)) if R[u][v])
            for u in range(len(w)))
    forward_mass = sum(F(x*x, 2) for x in w)
    for i, u in enumerate(order):
        for v in order[i+1:]:
            assert not R[v][u] or R[u][v]
            if R[u][v]:
                forward_mass += w[u]*w[v]
    assert 0 <= d <= s
    assert forward_mass == comparable_mass(R, w)
    assert forward_mass <= d*s-F(d*d, 2)
    return d


def exact_numbers():
    assert 47**184 < 48**183
    print("CN benchmark: 47^184 < 48^183, hence bound 184")
    k, m = 3, 119
    a, b = F(211, 5000), F(37, 6250)
    assert 6250*4789**m < 37*5000**m
    assert (1-a)**m < b
    print("Asymmetric threshold: (1-211/5000)^119 < 37/6250")
    C = [F(x, 100000) for x in (3227, 8675, 15786, 22998)]
    expected = [F(2617, 10**10), F(5553, 10**10),
                F(1689, 25*10**8), F(5961, 25*10**8)]
    for j, c in enumerate(C):
        D = j*a+(k-j)*b
        E = j*a*a+(k-j)*b*b
        assert c > D and D*D-E >= 0
        gap = c*c-2*D*c+E
        assert gap == expected[j] and gap > 0
        print(f"j={j}: cap={c}; positive square gap={gap}")
    total = sum(comb(k,j)*c for j,c in enumerate(C))
    assert total == F(12451,12500) < 1
    print(f"Weighted sum of four rational caps: {total} < 1")


def relations_regression():
    """All 4-vertex reflexive relations, retaining the transitive ones."""
    n = 4
    positions = [(u,v) for u in range(n) for v in range(n) if u != v]
    weights = [w for w in product(range(3), repeat=n) if sum(w)]
    count = checks = 0
    for mask in range(1 << len(positions)):
        R = [[u == v for v in range(n)] for u in range(n)]
        for bit,(u,v) in enumerate(positions):
            if (mask >> bit) & 1:
                R[u][v] = True
        R = tuple(tuple(row) for row in R)
        if R != closure(R):
            continue
        count += 1
        for w in weights:
            tail_check(R,w)
            tail_check(transpose(R),w)
            checks += 2
    assert count > 0
    print(f"Quasi-order regression: {count} reflexive transitive relations; "
          f"{checks} exact weight/direction tests")


def tournaments_regression():
    """Illustrate complete comparison coverage and the class inequality."""
    rng = random.Random(1982)
    trials = cases = 0
    for trial in range(300):
        n = rng.randrange(2,9)
        A = [[[False]*n for _ in range(n)] for _ in range(3)]
        for i in range(n):
            for j in range(i+1,n):
                k = rng.randrange(3)
                u,v = (i,j) if rng.randrange(2) else (j,i)
                A[k][u][v] = True
        R = [closure(Z) for Z in A]
        for u in range(n):
            for v in range(n):
                assert any(Q[u][v] or Q[v][u] for Q in R)
        w = [rng.randrange(5) for _ in range(n)]
        # Test arbitrary subsets and arbitrary colour reversal patterns,
        # not just subsets arising from actual fixed-point distributions.
        W = [i for i in range(n) if rng.randrange(2)] or [0]
        ww = [w[i] for i in W]
        s = sum(ww)
        restricted = [tuple(tuple(Q[u][v] for v in W) for u in W) for Q in R]
        for bits in product((0,1), repeat=3):
            Qs = [transpose(Q) if bit else Q
                  for Q,bit in zip(restricted,bits)]
            ds = [tail_check(Q,ww) for Q in Qs]
            masses = [comparable_mass(Q,ww) for Q in Qs]
            assert F(s*s,2) <= sum(masses)
            D, E = sum(ds), sum(d*d for d in ds)
            assert s*s-2*D*s+E <= 0
            cases += 1
        trials += 1
    print(f"Tournament regression: {trials} fixed-seed trials, "
          f"{cases} subset/reversal cases")


if __name__ == "__main__":
    exact_numbers()
    relations_regression()
    tournaments_regression()
    print("PASS: exact numerical certificate and finite structural regressions.")
