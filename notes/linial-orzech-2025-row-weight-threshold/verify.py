#!/usr/bin/env python3
"""Exact illustrations for the construction and rational estimates."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from random import Random


def cyclic_blocks(m):
    return [(15 << (4*i)) | (1 << (4*((i+1) % m)+j))
            for i in range(m) for j in range(4)]


def gf2_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length()-1
            if i in pivots:
                row ^= pivots[i]
            else:
                pivots[i] = row
                break
    return len(pivots)


for m in (2, 3, 4):
    n = 4*m
    rows = cyclic_blocks(m)
    assert len(set(rows)) == n
    assert all(row.bit_count() == 5 for row in rows)
    assert all(sum((row >> j) & 1 for row in rows) == 5 for j in range(n))
    assert gf2_rank(rows) == n
    best, count = n+1, 0
    for mask in range(1, 1 << n):
        k = mask.bit_count()
        if k > best or any((mask & row).bit_count() == 1 for row in rows):
            continue
        if k < best:
            best, count = k, 0
        count += 1
        assert k >= 2*m
    assert (best, count) == (2*m, 6**m)
    print(f"Cyclic blocks: m={m}, n={n}, u={best}, minimizers={count}, rank={n}")


def F(d):
    return sum((-1)**(j+1)*Q(comb(d,j),7*j+1) for j in range(1,d+1))


def J(d,e):
    return sum(336*(-1)**(i+j+1)*comb(d-1,i)*comb(e-1,j) *
               Q(1,(6+7*j)*(7+7*j+6*i)*(8+7*j+6*i))
               for i in range(d) for j in range(1,e))


I = F(8)
s = (F(9)-F(7))/2
delta = lambda d: I+s*(d-8)-F(d)
assert I == Q(18286568,58640175)
assert delta(5)/5 == Q(6168169,3411792000)
assert delta(13)/13 == Q(152530869659,142570635292800)
assert J(12,6) == Q(4641406779081161916907790454400128348772307,
                     273680722415500968056365610410006332239827590)
assert min(16*delta(5)/5,16*delta(13)/13,J(12,6)) > Q(2,125)
assert Q(1,10)+Q(6,5)*I-Q(3,10)*Q(2,125) == Q(458773771,977336250) < Q(47,100)
print("F(8) =", I)
print("Delta(5)/5 =", delta(5)/5)
print("Delta(13)/13 =", delta(13)/13)
print("J(12,6) =", J(12,6))
print("Uniform linear bound =", Q(458773771,977336250))

# The pointwise estimate follows mathematically for all d,e;
# these finite exact comparisons are additional arithmetic checks.
checks = 0
for d in range(1,17):
    assert delta(d) >= 0
    for e in range(1,17):
        assert J(d,e)+16*delta(d)/d+16*delta(e)/e >= Q(2,125)
        checks += 1
print("Exact pointwise checks:", checks)

# Unbounded linear examples: cyclic translates of 2^0,...,2^7 mod n.
# This verifies examples only, not the upper theorem by trial.
rng = Random(20270102)
for n in (257, 512, 1009):
    D = [1 << j for j in range(8)]
    diffs = {(a-b) % n for a in D for b in D if a != b}
    assert len(diffs) == 56 and 0 not in diffs
    rows = [{(i+a) % n for a in D} for i in range(n)]
    assert all(len(a & b) <= 1 for a,b in combinations(rows,2))
    assert all(sum(v in row for row in rows) == 8 for v in range(n))
    # A sample first-minimum plus greedy residual cover; exact check
    # of 2-cover feasibility for the sampled order, not the theorem.
    order = list(range(n))
    rng.shuffle(order)
    rank = {v:i for i,v in enumerate(order)}
    S = {min(row,key=rank.get) for row in rows}
    deficient = [row-S for row in rows if len(row & S)==1]
    while deficient:
        v = max(range(n),key=lambda j:sum(j in e for e in deficient))
        assert v not in S
        S.add(v)
        deficient = [e for e in deficient if v not in e]
    assert all(len(row & S) >= 2 for row in rows)
    print(f"Linear circulant: n={n}, pairwise intersections<=1, sample 2-cover={len(S)}")
print("All checks passed; the unbounded statements are proved in the note.")
