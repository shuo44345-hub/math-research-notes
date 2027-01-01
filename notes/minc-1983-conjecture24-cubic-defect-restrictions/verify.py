#!/usr/bin/env python3
"""Exact finite regressions for the local switch and cycle first moments."""
from fractions import Fraction
from functools import lru_cache
from itertools import product, permutations, combinations
from math import prod, comb, factorial


@lru_cache(maxsize=None)
def permanent(a):
    n = len(a)
    if not n:
        return 1
    return sum(w * permanent(minor(a, 0, j))
               for j, w in enumerate(a[0]) if w)


def minor(a, i, j):
    return tuple(tuple(w for k, w in enumerate(row) if k != j)
                 for h, row in enumerate(a) if h != i)


def integer_matrices(n):
    rows = tuple(r for r in product(range(4), repeat=n) if sum(r) == 3)

    def extend(prefix, remaining):
        if not any(remaining):
            if len(prefix) == n:
                yield tuple(prefix)
            return
        if len(prefix) == n:
            return
        for r in rows:
            if all(a <= b for a, b in zip(r, remaining)):
                yield from extend(prefix + [r],
                                  tuple(b-a for a, b in zip(r, remaining)))
    yield from extend([], (3,)*n)


def check_switch(a):
    """Return counts of identity, 4-cycle and 6-cycle switch checks."""
    n = len(a)
    checks = four = six = 0
    for u, v in product(range(n), repeat=2):
        if a[u][v] != 2:
            continue
        i0, = [i for i in range(n) if i != u and a[i][v]]
        j0, = [j for j in range(n) if j != v and a[u][j]]
        rows = [i for i in range(n) if i not in (u, i0)]
        cols = [j for j in range(n) if j not in (v, j0)]
        h = minor(a, u, v)
        k = tuple(tuple(a[i][j] for j in cols) for i in rows)
        p, q, c = permanent(h), permanent(k), a[i0][j0]
        assert q > 0
        r = [a[i][j0] for i in rows]
        s = [a[i0][j] for j in cols]
        d = [[permanent(minor(k, i, j)) for j in range(n-2)]
             for i in range(n-2)]
        assert p == c*q + sum(r[i]*s[j]*d[i][j]
                              for i,j in product(range(n-2), repeat=2))
        assert permanent(a) == 2*p + q
        for xi, yj in product(range(n-2), repeat=2):
            x, y = rows[xi], cols[yj]
            if not a[x][y]:
                continue
            z = [list(row) for row in a]
            assert not z[u][y] and not z[x][v]
            z[u][v] -= 1
            z[x][y] -= 1
            z[u][y] += 1
            z[x][v] += 1
            z = tuple(map(tuple, z))
            assert all(sum(row)==3 for row in z)
            assert all(sum(row[j] for row in z)==3 for j in range(n))
            delta = permanent(a) - permanent(z)
            rhs = c*q + sum((r[i]-(i==xi))*(s[j]-(j==yj))*d[i][j]
                            for i,j in product(range(n-2), repeat=2))
            assert delta == rhs
            # Check the strict drop in excess multiplicity (also for an
            # unrelated triple at xy in the general identity).
            excess = lambda m: sum(max(0, w-1) for row in m for w in row)
            assert excess(z) < excess(a)
            if c == 1 and r[xi] == 1:
                assert delta == q > 0
                four += 1
            if r[xi] and s[yj]:
                assert delta >= 0
                six += 1
            checks += 1
    return checks, four, six


def falling(n, k):
    return prod(range(n-k+1, n+1))


def patterns(L):
    return [sum(bits) for bits in product((0, 1), repeat=L)
            if all(not(bits[i] and bits[(i+1)%L]) for i in range(L))]


def predicted_mean(n, ell, marked):
    L = 2*ell
    if not marked:
        return Fraction(falling(n, ell)**2 * 6**L, falling(3*n, L)*L)
    return sum(Fraction(falling(n, ell)*falling(n-r, ell-r)*2**L,
                        falling(2*n, L-r)*L) for r in patterns(L))


def cycle_count(a, ell):
    n = len(a)
    if ell == 1:
        return sum(comb(w, 2) for row in a for w in row)
    count = 0
    for rs in permutations(range(n),ell):
        for cs in permutations(range(n),ell):
            count += prod(a[rs[i]][cs[i]]*a[rs[(i+1)%ell]][cs[i]]
                          for i in range(ell))
    assert count % (2*ell) == 0
    return count // (2*ell)


def direct_means(n, marked):
    stubs = 2 if marked else 3
    totals = [0]*n
    pm_total = 0
    for perm in permutations(range(stubs*n)):
        a = [[int(marked and i==j) for j in range(n)] for i in range(n)]
        for i,j in enumerate(perm):
            a[i//stubs][j//stubs] += 1
        for ell in range(1,n+1):
            totals[ell-1] += cycle_count(a, ell)
        if not marked:
            pm_total += permanent(tuple(map(tuple,a)))
    den = factorial(stubs*n)
    if not marked:
        assert Fraction(pm_total,den) == Fraction(3**(2*n), comb(3*n,n))
    return [Fraction(t,den) for t in totals]


def main():
    for n in (3,4):
        total = [0,0,0]
        count = 0
        for a in integer_matrices(n):
            count += 1
            total = [x+y for x,y in zip(total,check_switch(a))]
        assert total[0] and total[1] and total[2]
        print(f"n={n}: matrices={count}, exact switches={total[0]}, "
              f"strict four-cycle tests={total[1]}, nonincrease six-cycle tests={total[2]}")
    for L in range(2,17,2):
        assert sum(2**r for r in patterns(L)) == 2**L+1
    print("cyclic red-pattern identity: lengths 2,4,...,16 PASS")
    for n,marked in ((2,False),(2,True),(3,True)):
        got = direct_means(n,marked)
        want = [predicted_mean(n,ell,marked) for ell in range(1,n+1)]
        assert got == want
        print(f"stub enumeration n={n}, marked={marked}, means={','.join(map(str,got))}")
    print("PASS exact finite regressions; no asymptotic or conjecture-level computation claimed.")


if __name__ == "__main__":
    main()
