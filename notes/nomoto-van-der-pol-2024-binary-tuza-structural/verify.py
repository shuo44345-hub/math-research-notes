#!/usr/bin/env python3
"""Exact finite checks for the constructive parts of the note."""
from itertools import combinations
from math import comb


def span(xs):
    s = {0}
    for x in xs:
        s |= {x ^ y for y in s}
    return s


def check_pack(target, triples):
    seen = set()
    for a, b, c in triples:
        t = {a, b, c}
        assert len(t) == 3 and a ^ b ^ c == 0
        assert t <= target and not t & seen
        seen |= t
    return target - seen


def hyperbolic(x, s):
    return sum((x >> (2*i) & 1)*(x >> (2*i+1) & 1)
               for i in range(s)) % 2


def aniso(x):
    assert 0 <= x < 4
    return int(x != 0)


def L(x, n):
    # Quotient fields by t^2+t+1, t^3+t+1; multiply by t.
    sizes = ([3] if n % 2 else []) + [2]*(n//2 - (n % 2))
    y = 0
    shift = 0
    for k in sizes:
        v = (x >> shift) & ((1 << k)-1)
        w = v << 1
        if w >> k:
            w ^= (1 << k) | 3
        y |= w << shift
        shift += k
    assert shift == n
    return y


def full_outer(n):
    Q = 1 << n
    A = set(range(Q, 2*Q))
    B = set(range(2*Q, 3*Q))
    C = set(range(3*Q, 4*Q))
    triples = [(Q+u, 2*Q+L(u, n), 3*Q+(u ^ L(u, n)))
               for u in range(Q)]
    assert not check_pack(A | B | C, triples)
    return A, B, C, triples


for r in range(4, 10):
    A, B, C, T = full_outer(r-2)
    print("BB partition", r, len(T))

for r in range(5, 9):
    n = r-2
    Q = 1 << n
    A, B, C, T = full_outer(n)
    D = {1}
    C1 = {3*Q+z+((z >> 1 & 1)*(z >> 2 & 1))
          for z in range(0, Q, 2)}
    E = A | B | C1 | D
    assert len(C1) == Q//2
    assert not any(c ^ 1 in C1 for c in C1)
    assert len(span(E)) == 4*Q
    assert len(span([c ^ next(iter(C1)) for c in C1])) == Q
    missing = C - C1
    assert len(span([c ^ next(iter(missing)) for c in missing])) == Q
    assert len(T) == Q
    pack = [t for t in T if set(t) <= E]
    assert len(pack) == len(C1)
    check_pack(E, pack)
    assert all(not (a ^ b in A | B) for a, b in combinations(A | B, 2))
    assert len(E) == 5*Q//2+1 > max(3*r, comb(r+1, 2))
    assert len(E) % 2
    print("two-full witness", r, len(E), len(pack), len(C1)+1)

# Directly enumerate all rank-3 subspaces and codimension-2
# subspaces for the smallest witness, independently of the lemma.
r = 5
Q = 1 << (r-2)
A, B, C, _ = full_outer(r-2)
C1 = {3*Q+z+((z >> 1 & 1)*(z >> 2 & 1))
      for z in range(0, Q, 2)}
E = A | B | C1 | {1}
spaces = {frozenset(span(t)-{0}) for t in
          combinations(range(1, 1 << r), 3) if len(span(t)) == 8}
assert all(S & E and not S <= E for S in spaces)
print("rank-5 subspaces: no F7 and no disjoint codim-2", len(spaces))

# Hyperbolic square equals anisotropic square.
basis = [3, 13, 7, 11]
assert len(span(basis)) == 16
for mask in range(16):
    x = 0
    for i, b in enumerate(basis):
        if mask >> i & 1:
            x ^= b
    assert hyperbolic(x, 2) == (aniso(mask & 3) ^ aniso(mask >> 2))
print("H^2 = A^2 basis map: all 16 vectors")

# The exceptional 4-dimensional H+A geometry.
q = lambda x: hyperbolic(x & 3, 1) ^ aniso(x >> 2)
E = {x for x in range(16) if q(x)}
assert len(E) == 10
check_pack(E, [(3, 5, 6), (4, 8, 12)])
cover = {3, 4, 8, 12}
assert not any(a ^ b in E-cover for a, b in combinations(E-cover, 2))
assert all(q(x) for x in [3, 5, 9, 13])
assert all(q(a ^ b) for a, b in combinations([3, 5, 9, 13], 2))
print("H+A: size 10, packing 2, cover 4, four pairwise co-triangular points")

# Six-dimensional hyperbolic-cube seed.
packs = [
    [(5,33,36),(15,21,26),(6,32,38),(1,60,61),(4,51,55),
     (2,40,42),(8,16,24),(18,41,59),(17,47,62),(9,22,31)],
    [(12,23,27),(28,45,49),(7,50,53),(19,35,48),
     (11,39,44),(14,54,56),(3,29,30),(13,52,57)]
]
q_seed = lambda x: hyperbolic(x, 3)
q = q_seed
lefts = [{10,20,25,34,37}, {43,46,58,63}]
for i in (0, 1):
    E = {x for x in range(1, 64) if q(x) == i}
    rem = check_pack(E, packs[i])
    assert rem == lefts[i] and 7*len(rem) == len(E)
    print("H^3 seed", i, len(E), len(packs[i]), sorted(rem))

for s in range(3, 7):
    targets = [{x for x in range(1, 4**s) if q(x) == i}
               for i in (0, 1)]
    remainders = [check_pack(targets[i], packs[i]) for i in (0, 1)]
    assert all(7*len(remainders[i]) <= len(targets[i]) for i in (0, 1))
    m, ell = len(targets[1]), len(remainders[1])
    d = (m-4*ell)//9
    assert d >= m//21
    assert 2*m <= 7*len(packs[1])
    assert 3*(m-d) <= 4*(m-ell)-12*d
    print("anisotropic extensions", s, len(targets[0]), m,
          len(remainders[0]), ell, d)
    if s == 6:
        break
    shift = 2*s
    extended = [[tuple(t) for t in p] for p in packs]
    for i in (0, 1):
        for t in packs[i]:
            for j in range(3):
                extended[1-i].append(tuple(x | ((1+(j+k)%3) << shift)
                                         for k, x in enumerate(t)))
    extended[1].append(tuple(j << shift for j in (1, 2, 3)))
    old = q
    q = lambda x, old=old, shift=shift: (
        old(x & ((1 << shift)-1)) ^ aniso(x >> shift))
    packs = extended

# The exact recurrence and deletion margins at larger ranks;
# no claim that a finite check proves the unbounded statements.
m0, m1, ell0, ell1 = 35, 28, 5, 4
for s in range(3, 51):
    assert m0+m1 == 4**s-1
    assert 7*ell0 <= m0 and 7*ell1 <= m1
    assert m1-4*ell1 >= 3*m1//7
    d = m1//21
    assert 9*d <= m1-4*ell1
    m0, m1 = m0+3*m1, m1+3*m0+3
    ell0, ell1 = ell0+3*ell1, ell1+3*ell0
print("integer recurrence: s=3..50")
print("PASS")
