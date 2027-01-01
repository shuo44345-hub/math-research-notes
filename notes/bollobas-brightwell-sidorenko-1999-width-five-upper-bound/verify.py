#!/usr/bin/env python3
"""Exact finite regression checks for the chain-projection upper bound.

These checks are supplementary: the continuous slice inequalities and the
induction are proved in README.md. No floating-point computation is used.
"""
from fractions import Fraction as F
from itertools import permutations, combinations
from math import factorial
from random import Random


def projection_bound(r, m):
    """r <= D_m = 2m/(m+sqrt(2)); singleton bound 1."""
    assert r >= 0 and m >= 1
    if m == 1:
        return r <= 1
    a = 2*m - m*r
    return a >= 0 and a*a >= 2*r*r


def product_bound(eprod, n, w):
    """Check eprod/n! <= D_w^n by expanding (w+sqrt(2))^n."""
    assert w >= 2 and n >= 0
    a, b = 1, 0
    for _ in range(n):
        a, b = w*a+2*b, a+w*b
    c = (2*w)**n * factorial(n) - eprod*a
    d = eprod*b
    return c >= 0 and c*c >= 2*d*d


# Plane slices, both in normalized coordinates and scaled by a rational cap.
# At zero area the ratio is not defined; (5) must still give area zero.
areas = boundary = 0
for grid in (8, 13, 24, 39):
    for i in range(grid+1):
        for j in range(grid+1):
            for cap in (F(1), F(2, 3), F(5, 7)):
                A, B = cap*F(i, grid), cap*F(j, grid)
                T = A*B-max(F(0), A+B-cap)**2/2
                assert T >= 0
                if A*B == 0:
                    assert T == 0
                    boundary += 1
                    continue
                R = T*(1/A+1/B)/cap
                assert 4-R >= 0 and (4-R)**2 >= 8
                if A+B > cap:
                    s = (A+B)/cap
                    assert R <= 4-s-2/s
                areas += 1
assert F(7, 5)**2 < 2
# D5 < 25/16 is equivalent to sqrt(2) > 7/5.
assert (F(2*5, F(5)+F(7, 5))) == F(25, 16)

# Combinatorial induced subposets of the two-dimensional realizer.
def bits(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length()-1
        mask ^= b


def pair_orders(perm):
    n = len(perm)
    p = [0]*n
    q = [0]*n
    for j in range(n):
        for i in range(j):
            (p if perm[i] < perm[j] else q)[j] |= 1 << i
    return p, q


def dual(pred):
    ans = [0]*len(pred)
    for j, m in enumerate(pred):
        for i in bits(m):
            ans[i] |= 1 << j
    return ans


def minima(pred, mask):
    return [i for i in bits(mask) if pred[i] & mask == 0]


def all_extensions(pred):
    n = len(pred)
    count = [0]*(1<<n)
    count[0] = 1
    for mask in range(1, 1<<n):
        count[mask] = sum(count[mask ^ (1<<i)]
                          for i in minima(pred, mask))
        assert count[mask] > 0
    return count


def is_chain(pred, inds):
    return all(((pred[v] >> u)&1) or ((pred[u] >> v)&1)
               for u, v in combinations(inds, 2))


def actual_width(pred):
    n = len(pred)
    return max(mask.bit_count() for mask in range(1<<n)
               if all(pred[i] & mask == 0 for i in bits(mask)))


stats = dict(realizers=0, induced=0, chain_checks=0, recurrence_checks=0,
             hereditary_checks=0, width_checks=0, larger=0)
for n in range(1, 7):
    stats[f'n{n}'] = 0

def test(perm, all_chains=False):
    n = len(perm)
    p, q = pair_orders(perm)
    pp, qq = dual(p), dual(q)
    pe, qe = all_extensions(p), all_extensions(q)
    assert all_extensions(pp) == pe and all_extensions(qq) == qe
    cap = 1
    for mask in range(1, 1<<n):
        s = mask.bit_count()
        eprod = pe[mask]*qe[mask]
        sides = [(minima(p,mask),pe,qe,q),
                 (minima(pp,mask),pe,qe,q),
                 (minima(q,mask),qe,pe,p),
                 (minima(qq,mask),qe,pe,p)]
        cap = max(cap,min(len(a) for a,_,_,_ in sides))
        for mins, left, right, other in sides:
            assert is_chain(other,mins)
            total = F(0)
            coefficient_sum = F(0)
            for i in mins:
                sub = mask ^ (1<<i)
                ratio = F(right[mask], s*right[sub])
                coefficient_sum += ratio
                total += F(left[sub]*right[sub],factorial(s-1))*ratio
            assert total == F(eprod,factorial(s))
            assert projection_bound(coefficient_sum,len(mins))
            stats['recurrence_checks'] += 1
        if all_chains:
            # Check the projection lemma on every nonempty Q-chain in the
            # full or induced poset, not only on minima in the other order.
            sub = mask
            while sub:
                inds = list(bits(sub))
                if is_chain(q,inds):
                    R = sum((F(qe[mask],s*qe[mask^(1<<v)])
                             for v in inds),F(0))
                    assert projection_bound(R,len(inds))
                    stats['chain_checks'] += 1
                sub = (sub-1)&mask
        stats['induced'] += 1
    full = (1<<n)-1
    ep = pe[full]*qe[full]
    assert product_bound(ep,n,max(2,cap))
    stats['hereditary_checks'] += 1
    for w in sorted({actual_width(p),actual_width(q)}):
        assert product_bound(ep,n,max(2,w))
        stats['width_checks'] += 1
    stats['realizers'] += 1
    return cap, actual_width(p), actual_width(q)


for n in range(1,7):
    for p in permutations(range(n)):
        test(p, all_chains=n<=5)
        stats[f'n{n}'] += 1
rng = Random(20270101)
for n in (7,8,9,10):
    for _ in range(8):
        p = list(range(n))
        rng.shuffle(p)
        test(tuple(p))
        stats['larger'] += 1

# Width and height of both conjugate posets are at least six, while the
# hereditary minimum-extrema parameter is one.
p = tuple(range(6)) + tuple(range(11,5,-1))
cap,pw,qw = test(p)
assert cap == 1 and pw == 6 and qw == 7
stats['larger'] += 1

print(f"Exact plane slice checks: positive {areas}, zero-area {boundary}")
print("Exact comparison: D5 < 25/16 < pi/2 (classical pi > 25/8)")
print(f"Permutation realizers: {stats['realizers']} ({stats['larger']} larger structured or seeded)")
print(f"Induced subposets: {stats['induced']}")
print(f"Projection-chain checks: {stats['chain_checks']}")
print(f"Extremal set recurrence and coefficient checks: {stats['recurrence_checks']}")
print(f"Global hereditary / width checks: {stats['hereditary_checks']} / {stats['width_checks']}")
print("All exact finite regression checks passed.")
