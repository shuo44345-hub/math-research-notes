#!/usr/bin/env python3
"""Finite regression checks for the bounded-layer covering note."""
from itertools import product, combinations
from math import prod, lcm, isqrt


def partitions(n):
    """Partitions of range(n), generated with canonical block order."""
    if n == 0:
        yield ()
        return
    for part in partitions(n - 1):
        yield part + ((n - 1,),)
        for j in range(len(part)):
            yield part[:j] + (part[j] + (n - 1,),) + part[j + 1:]


def agrees(word, blocks):
    return all(all(word[i] == word[block[0]] for i in block)
               for block in blocks)


def label_tests():
    rows = 0
    assignments = 0
    for r in range(1, 7):
        for blocks in partitions(r):
            deficit = r - len(blocks)
            for q in range(1, 5):  # 1 includes identity-only alphabets
                count = 0
                for word in product(range(q), repeat=r):
                    count += agrees(word, blocks)
                    assignments += 1
                assert count == q ** len(blocks)
                assert count * q ** deficit == q ** r
                rows += 1
    # Two independent types and an independent abelian factor of size 12,
    # restricted to a subgroup of size 3: the index is 4.
    p1 = ((0, 2), (1,))
    p2 = ((0, 1, 3), (2,))
    mixed = 0
    total = 0
    for a, x, y in product(range(12),
                           product(range(3), repeat=3),
                           product(range(2), repeat=4)):
        total += 1
        mixed += (a % 4 == 0 and agrees(x, p1) and agrees(y, p2))
    assert mixed == 3 * 3 ** len(p1) * 2 ** len(p2)
    factor = 4 * 3 ** (3 - len(p1)) * 2 ** (4 - len(p2))
    assert mixed * factor == total
    # An explicit label cover: five positions, four labels, one equal pair.
    pairs = list(combinations(range(5), 2))
    covered = 0
    for w in product(range(4), repeat=5):
        covered += any(w[i] == w[j] for i, j in pairs)
    assert covered == 4 ** 5 and 4 <= len(pairs)
    print(f"partition counts: {rows} instances, {assignments} assignments")
    print(f"mixed label count: {mixed}/{total}; inverse probability {factor}")
    print(f"five-position four-label cover: {covered}, {len(pairs)} families")


def primes(k):
    return [p for p in range(2, k + 1)
            if all(p % q for q in range(2, isqrt(p) + 1))]


def arithmetic_tests():
    for k in range(1, 101):
        powers = []
        for p in primes(k):
            q = 1
            while q * p <= k:
                q *= p
            powers.append(q)
        assert prod(powers) == lcm(*range(1, k + 1))
        assert 2 ** (k.bit_length() - 1) <= k < 2 ** k.bit_length()
    rec = 0
    for n in range(1, 21):
        ordinary = primepower = 1
        for d in range(1, 8):
            ordinary = n * ordinary * ordinary
            assert ordinary == n ** (2 ** d - 1)
            # Avoid evaluating enormous least-common-multiple arguments.
            # The recurrence is a finite check only where the argument is small.
            if n * primepower <= 300:
                k = n * primepower
                nxt = primepower * lcm(*range(1, k + 1))
                assert nxt >= primepower
                primepower = nxt
            rec += 1
    print("LCM primewise maxima: k=1..100")
    print(f"ordinary abelian recurrence: {rec} pairs (n,d)")


class Fq:
    """Field of order p^2, with j^2 = d, d nonsquare."""
    def __init__(self, p, d):
        assert d % p not in {a * a % p for a in range(p)}
        self.p = p
        self.d = d
        self.zero = (0, 0)
        self.one = (1, 0)
        self.elements = tuple(product(range(p), repeat=2))

    def add(self, x, y):
        return ((x[0] + y[0]) % self.p, (x[1] + y[1]) % self.p)

    def neg(self, x):
        return (-x[0] % self.p, -x[1] % self.p)

    def mul(self, x, y):
        a, b = x
        c, d = y
        return ((a*c + self.d*b*d) % self.p, (a*d + b*c) % self.p)

    def power(self, x, k):
        y = self.one
        for _ in range(k):
            y = self.mul(y, x)
        return y

    def inv(self, x):
        assert x != self.zero
        y = self.power(x, self.p*self.p - 2)
        assert self.mul(x, y) == self.one
        return y


def quartic_example():
    f = Fq(3, 2)
    unit = [x for x in f.elements if x != f.zero]
    minus = f.neg(f.one)
    A = set(product(f.elements, unit))
    H = set(product(f.elements, (f.one, minus)))
    U = set(product(((x, 0) for x in range(3)), (f.one, minus)))
    eid = (f.zero, f.one)

    def mul(x, y):
        v, a = x
        w, b = y
        return (f.add(v, f.mul(a, w)), f.mul(a, b))

    def inv(x):
        v, a = x
        z = f.inv(a)
        return (f.neg(f.mul(z, v)), z)

    def conj(x, a):
        return mul(mul(inv(a), x), a)

    for G in (A, H, U):
        assert eid in G and all(inv(x) in G for x in G)
        assert all(mul(x, y) in G for x in G for y in G)
    assert all(conj(x, a) in H for x in H for a in A)
    families = [{conj(x, a) for x in U} for a in A]
    assert set.union(*families) == H
    assert set.intersection(*families) == {eid}
    hfamilies = [{conj(x, a) for x in U} for a in H]
    assert set.intersection(*hfamilies) == {((x, 0), f.one)
                                           for x in range(3)}
    comm = {mul(mul(mul(inv(x), inv(y)), x), y) for x in H for y in H}
    assert comm == { (x, f.one) for x in f.elements }
    assert (len(A), len(H), len(U)) == (72,18,6)
    print("quartic base example: |A|=72, |H|=18, |U|=6; cover and core verified")


def primepower_example():
    f, g = Fq(3, 2), Fq(5, 2)
    a, b = (1, 1), (2, 1)
    es = [f.power(a, k) for k in range(8)]
    fs = [g.power(b, k) for k in range(24)]
    assert (len(set(es)), len(set(fs))) == (8, 24)
    assert f.power(a, 8) == f.one and g.power(b, 24) == g.one
    U = set(product(((i, 0) for i in range(3)),
                    ((j, 0) for j in range(5))))
    H = set(product(f.elements, g.elements))
    images = [{(f.mul(x, f.power(a, k)), g.mul(y, g.power(b, k)))
               for x, y in U} for k in range(24)]
    cover = set.union(*images)
    pp = {(x, y) for x, y in H if x == f.zero or y == g.zero}
    assert pp <= cover and cover < H
    assert (f.one, b) not in cover
    assert len(H) == 225 and len(U) == 15
    assert f.power(a, 4)[1] == 0 and g.power(b, 6)[1] == 0
    assert all(f.power(a, k)[1] != 0 for k in range(1, 4))
    assert all(g.power(b, k)[1] != 0 for k in range(1, 6))
    print(f"prime-power base: {len(pp)} p-elements (including identity); "
          f"ordinary union {len(cover)}/{len(H)}; index {len(H)//len(U)}")


if __name__ == "__main__":
    label_tests()
    arithmetic_tests()
    quartic_example()
    primepower_example()
    print("PASS: finite regression only; general bounds are mathematical.")
