#!/usr/bin/env python3
"""Exact finite illustrations of the stated structural exclusions."""
from itertools import combinations, permutations
from math import gcd
from random import Random


def cycle_lengths(f):
    seen = set()
    out = []
    for x in range(len(f)):
        if x not in seen:
            y, length = x, 0
            while y not in seen:
                seen.add(y)
                length += 1
                y = f[y]
            out.append(length)
    return sorted(out)


def extreme(f):
    n = len(f)
    return all(cycle_lengths([(v+t) % n for v in f]) == [1, n-1]
               for t in range(n))


def partial_ok(f, holes):
    m = len(f)
    holes = set(holes)
    for t in range(m):
        arcs = {x: (f[x]+t) % m for x in range(m) if x not in holes}
        if sum(x == y for x, y in arcs.items()) > 1:
            return False
        for x in arcs:
            if arcs[x] == x:
                continue
            seen, y = {x}, arcs[x]
            while y in arcs and y not in seen:
                if arcs[y] == y:
                    break
                seen.add(y)
                y = arcs[y]
            if y == x:
                return False
    return True


for m in (5, 7):
    tested = passes = 0
    for f in permutations(range(m)):
        if (m-len(cycle_lengths(f))) % 2 == 0:
            continue
        is_extreme = extreme(f)
        for holes in combinations(range(m), 2):
            tested += 1
            if partial_ok(f, holes):
                assert is_extreme
                passes += 1
    print(f"two-hole size {m}: {tested} partial maps, {passes} satisfy hypothesis")


def strong(f):
    n = len(f)
    return all(len({(v+e*x) % n for x, v in enumerate(f)}) == n
               for e in (-1, 0, 1))


def preserves(f, d):
    return all(f[x] % d == f[x % d] % d for x in range(len(f)))


for q in (13, 17, 19, 23, 31):
    n = 5*q
    crt = {(x % 5, x % q): x for x in range(n)}
    f = []
    for x in range(n):
        a, b = x % 5, x % q
        f.append(crt[((2 if b == 0 else 3)*a % 5,
                      (2 if a == 0 else 3)*b % q)])
    assert strong(f) and not preserves(f, 5) and not preserves(f, q)
    bad = {x for x in range(n) if f[x] != 3*x % n}
    assert len(bad) == q+3 and 4*len(bad) < n and gcd(2, n) == 1
    A = {q, 2*q, 3*q, 4*q}
    z = next(z for z in range(n) if not {(x+z) % n for x in A} & bad)
    t = -2*z % n
    shifted = [(v+t) % n for v in f]
    assert all(shifted[(x+z) % n] == (3*x+z) % n for x in A)
    assert max(len(cycle_lengths([(v+t0) % n for v in f]))
               for t0 in range(n)) >= 3
    print(f"CRT n={n}: strong, neither congruence, errors={len(bad)}, intact cycle=4")


rng = Random(20270102)


def odd_permutation(p):
    m = (p-1)//2
    targets = list(range(1, m+1))
    rng.shuffle(targets)
    offset = rng.randrange(p)
    out = [offset]*p
    for x, y in enumerate(targets, 1):
        if rng.randrange(2):
            y = -y
        out[x] = (offset+y) % p
        out[-x] = (offset-y) % p
    assert len(set(out)) == p
    return out


def from_tables(p, Y, H):
    f = [None]*(p*p)
    for x in range(p):
        for u in range(p):
            i, j = x+p*Y[x][u], u+p*H[u][x]
            assert f[i] is None
            f[i] = j
    assert len(set(f)) == p*p and None not in f
    assert all(len({f[x+p*y] % p for y in range(p)}) == p
               for x in range(p))
    assert not preserves(f, p)
    return f


for p in (5, 7, 11, 13, 17):
    for r in range(p):
        assert sum((x+r) % p < x for x in range(p)) == r
        assert sum(x+(r-x) % p >= p for x in range(p)) == p-1-r
    for _ in range(20):
        Y = [odd_permutation(p) for x in range(p)]
        H = [odd_permutation(p) for u in range(p)]
        f = from_tables(p, Y, H)
        assert not strong(f)
        for r in range(p):
            A = sum(H[(x+r) % p][x] for x in range(p))
            B = sum(Y[x][(x+r) % p] for x in range(p))
            Bneg = sum(Y[x][(x-r) % p] for x in range(p))
            plus = sum(H[(r-x) % p][x]+Y[x][(r-x) % p]
                       for x in range(p))
            assert (plus+A+Bneg-2*sum(row[0] for row in Y+H)) % p == 0
            minus = sum(H[(x+r) % p][x]-Y[x][(x+r) % p]
                        for x in range(p))
            assert (minus-(A-B)) % p == 0
    # Low-degree but not centrally odd: swap 0 and 1 in the high output.
    g = [(x+pow(x-1, p-1, p)-pow(x, p-1, p)) % p for x in range(p)]
    assert g == [1, 0]+list(range(2, p))
    assert (g[1]+g[-1]-2*g[0]) % p != 0
    f = [y+p*g[x] for y in range(p) for x in range(p)]
    assert len(set(f)) == p*p and not preserves(f, p)
    assert len({(v-i) % (p*p) for i, v in enumerate(f)}) < p*p
    # Centrally odd but not low-degree: reduced polynomial has degree p.
    H = [[(2-pow(u, p-1, p))*x % p for x in range(p)] for u in range(p)]
    Y = [list(range(p)) for x in range(p)]
    assert not strong(from_tables(p, Y, H))
    print(f"prime {p}: carries, 20 odd-fibre tables, both distinct examples")
print("PASS: all finite illustrations; universal claims follow from the proofs.")
