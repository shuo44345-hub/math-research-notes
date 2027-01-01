#!/usr/bin/env python3
"""Exact finite regressions for the support and square-volume criteria."""
from collections import Counter
from itertools import combinations_with_replacement
from math import gcd


def parts(total, start=1):
    if total == 0:
        yield ()
        return
    for a in range(start, total + 1):
        for rest in parts(total - a, a):
            yield (a,) + rest


def below(a, b):
    return all(x <= y for x, y in zip(a, b))


def cyclic_box(a, modulus):
    assert gcd(modulus, *a) == 1
    assert sum(a) % modulus == 0
    return [tuple(k * x % modulus for x in a) for k in range(modulus)]


def histogram(points, modulus):
    counts = Counter(sum(v) // modulus for v in points)
    assert all(sum(v) % modulus == 0 for v in points)
    return [counts[i] for i in range(max(counts) + 1)]


def is_idp(points, modulus):
    # Every nonzero point dominates a box atom; subtraction is a
    # no-carry group difference with height reduced by one.
    atoms = [v for v in points if sum(v) == modulus]
    return all(not any(v) or any(below(a, v) for a in atoms) for v in points)


def unimodal(h):
    return not any(h[j] > h[j-1] for j in range(1, len(h))
                   if any(h[i] < h[i-1] for i in range(1, j)))


def interior_generation(points, modulus, max_height):
    filled = [tuple(x or modulus for x in v) for v in points]
    small = [v for v in filled if sum(v) <= max_height * modulus]
    return all(any(below(a, v) for a in small) for v in filled)


def convolution(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def cyclic_trials():
    # The numerator partition sum is the box age-one condition.
    # Every IDP cyclic group has a unit-index atom (a generator),
    # though different lists may describe isomorphic groups.
    total = Counter()
    for p in (2, 3, 5, 7):
        modulus = p * p
        for a in parts(modulus):
            if a[-1] == modulus or all(x % p == 0 for x in a):
                continue
            total["lists"] += 1
            points = cyclic_box(a, modulus)
            if not is_idp(points, modulus):
                continue
            total["idp"] += 1
            h = histogram(points, modulus)
            u = sum(x % p != 0 for x in a)
            m = len(a) - u
            if m:
                assert u <= p and m <= p - 1
            if m <= 2:
                assert interior_generation(points, modulus, 3)
                assert unimodal(h)
                total["deficit"] += 1
            if m and u == p - 1:
                assert m <= 1 or p <= 3
                assert unimodal(h)
                total["near"] += 1
            if m and u == p:
                aa = [x for x in a if x % p]
                assert len(set(aa)) == 1
                k = pow(aa[0], -1, modulus)
                scaled = [x * k % modulus for x in a]
                assert all(x == 1 for x in scaled if x % p)
                b = [x // p for x in scaled if x % p == 0]
                assert sum(b) == p - 1
                quotient = cyclic_box((1, *b), p)
                assert is_idp(quotient, p)
                assert h == convolution([1] * p, histogram(quotient, p))
                assert unimodal(h)
                total["max"] += 1
    return tuple(total[k] for k in ("lists", "idp", "deficit", "near", "max"))


def other_volume_trials():
    total = Counter()
    for modulus in (6, 8, 10, 12):
        for a in parts(modulus):
            if a[-1] == modulus or gcd(modulus, *a) != 1:
                continue
            total["lists"] += 1
            points = cyclic_box(a, modulus)
            if not is_idp(points, modulus):
                continue
            total["idp"] += 1
            if max(sum(x == 0 for x in v) for v in points[1:]) <= 2:
                assert interior_generation(points, modulus, 3)
                assert unimodal(histogram(points, modulus))
                total["deficit"] += 1
    return tuple(total[k] for k in ("lists", "idp", "deficit"))


def rank_two_box(forms, p):
    assert sum(a for a, b in forms) % p == 0
    assert sum(b for a, b in forms) % p == 0
    pts = [tuple((a*x + b*y) % p for a, b in forms)
           for x in range(p) for y in range(p)]
    assert len(set(pts)) == p * p
    return pts


def rank_two_trials():
    total = Counter()
    for p, top in ((2, 8), (3, 8), (5, 5)):
        forms = [(a, b) for a in range(p) for b in range(p) if a or b]
        for n in range(3, top + 1):
            for f in combinations_with_replacement(forms, n):
                if sum(a for a, b in f) % p or sum(b for a, b in f) % p:
                    continue
                if not any((a*d-b*c) % p for a, b in f for c, d in f):
                    continue
                total["lists"] += 1
                pts = rank_two_box(f, p)
                if not is_idp(pts, p):
                    continue
                total["idp"] += 1
                h = histogram(pts, p)
                masks = {tuple(x == 0 for x in v) for v in pts[1:] if 0 in v}
                if max(sum(x == 0 for x in v) for v in pts[1:]) <= 2:
                    assert interior_generation(pts, p, 3)
                    assert unimodal(h)
                    total["deficit"] += 1
                if len(masks) <= 3:
                    assert interior_generation(pts, p, 2)
                    assert unimodal(h)
                    total["three"] += 1
                else:
                    total["many"] += 1
    return tuple(total[k] for k in ("lists", "idp", "deficit", "three", "many"))


def explicit_examples():
    total = 0
    for p in (5, 7, 11, 13, 17, 19, 23, 29):
        b = (p - 1) // 2
        a = (1,) * p + (p,) * (b - 1) + (p * (b + 1),)
        g = cyclic_box(a, p * p)
        assert is_idp(g, p*p)
        for k, v in enumerate(g):
            s, r = divmod(k, p)
            j, rem = divmod(r, 2)
            summands = [g[p]] * s + [g[2]] * j + [g[1]] * rem
            assert all(sum(w) == p*p for w in summands)
            assert tuple(sum(w[i] for w in summands) for i in range(len(a))) == v
        h = histogram(g, p*p)
        assert h == convolution([1] * p, [1] + [2] * b)
        assert h[-1] == 2 and h[0] == 1 and unimodal(h)
        forms = ((1, 0),) * b + ((0, 1), ((-b) % p, p-1))
        g = rank_two_box(forms, p)
        assert is_idp(g, p)
        assert interior_generation(g, p, 2)
        for x in range(p):
            for y in range(p):
                target = g[x*p + y]
                if x == 0:
                    summands = [target] if y else []
                else:
                    j, rem = divmod(x, 2)
                    xx = [2] * j + [1] * rem
                    cap = [p - b*z for z in xx]
                    r = sum(cap)
                    assert 1 <= r < p
                    left = min(y, r)
                    summands = []
                    for z, c in zip(xx, cap):
                        v = min(c, left)
                        summands.append(g[z*p + v])
                        left -= v
                    assert left == 0
                    if y > r:
                        summands.append(g[y-r])
                assert all(sum(w) == p for w in summands)
                assert tuple(sum(w[i] for w in summands) for i in range(len(forms))) == target
        h = histogram(g, p)
        assert len(h) == b+2 and h[-1] >= b >= 2 and h[0] == 1
        assert unimodal(h)
        total += 2*p*p
    return total


if __name__ == "__main__":
    print("Cyclic p^2 lists / IDP / deficit<=2 / u=p-1,m>0 / u=p,m>0:", *cyclic_trials())
    print("Other cyclic composite lists / IDP / deficit<=2:", *other_volume_trials())
    print("Rank-two lists / IDP / deficit<=2 / <=3 used kernels / >3:", *rank_two_trials())
    print("Explicit two-family box decompositions:", explicit_examples())
    print("All exact finite regressions passed; the unbounded arguments are analytic.")
