#!/usr/bin/env python3
"""Exact finite illustrations of the fixed-period construction."""
from math import gcd
from fractions import Fraction


def construction(r, s, k):
    u, v = sorted((r, s))
    h = u + v
    assert k > 0 and k % h == 0
    a = k + 1
    P = v * (k // h - 1)
    E = v * (h + 1)
    T = P // E
    word = [-u] * P + [v] * (a - P)
    n = (u * a + E) * T
    return u, v, h, a, P, E, T, word, n


periods = cosets = small_g = large_g = prefixes = modular_aps = 0
for r in range(1, 9):
    for s in range(1, 9):
        for ell in range(1, 21):
            k = (r + s) * ell
            u, v, h, a, P, E, T, word, n = construction(r, s, k)
            assert 0 <= P < a and sum(word) == E > v
            assert T == (ell - 1) // (h + 1)
            assert 0 <= E * T <= P < a
            assert (T > 0) == (k >= h * (h + 2))
            periods += 1
            for g in range(1, a + 1):
                if a % g:
                    continue
                for c in range(g):
                    # Independently sum the distinct residues in this class.
                    orbit = word[c::g]
                    assert len(orbit) * g == a
                    z = orbit.count(-u)
                    W = g * sum(orbit)
                    assert g * z <= P + g - 1
                    assert W == v * a - h * g * z
                    assert W % g == 0 and W % h == v
                    assert W not in (-u, 0, v)
                    cosets += 1
                    if g <= v:
                        assert W >= E - h * (g - 1) >= v + h
                        small_g += 1
                    else:
                        assert abs(W) >= g > v >= u
                        large_g += 1
            if T:
                finite = word * (u * T) + word[: E * T]
                assert len(finite) == n > 0
                assert sum(finite) == 0
                if r > s:
                    finite = [-x for x in finite]
                assert set(finite) == {-r, s} and sum(finite) == 0
                # Explicit linear-error bounds on the leading term.
                center = Fraction(u * k * k, h * (h + 1))
                delta = u + v * (h + 1)
                assert n >= center - (u * k + delta) * (h + 2) / Fraction(h + 1)
                assert n <= center + Fraction(delta * k, h * (h + 1))
                prefixes += 1
            else:
                assert n == 0  # not claimed as a finite witness
            if r <= 3 and s <= 4 and k <= 30:
                # Modular step 0 represents positive steps divisible by a.
                # Every possible progression in the infinite word appears.
                for start in range(a):
                    for step in range(a):
                        values = [word[(start + j * step) % a] for j in range(a)]
                        assert sum(values[:-1]) != 0
                        assert sum(values) not in (-u, v)
                        assert sum(values) % gcd(step, a) == 0
                        modular_aps += 1

# Direct finite witness whose period fails the old good-shift test.
u, v, h, a, P, E, T, word, n = construction(1, 3, 32)
assert (a, P, E, T, n) == (33, 21, 15, 1, 48)
assert gcd(a, v) > 1
finite = word * (u * T) + word[: E * T]
assert sum(finite) == 0
direct_aps = 0
for step in range(1, (n - 1) // 31 + 1):
    for start in range(n - 31 * step):
        assert sum(finite[start + j * step] for j in range(32)) != 0
        direct_aps += 1

print("Ordered pairs 1..8, 20 admissible lengths each; periods:", periods)
print("Residue classes: total, small gcd, large gcd:", cosets, small_g, large_g)
print("Positive balanced prefixes (including noncoprime pairs):", prefixes)
print("Direct modular k-AP checks: r<=3,s<=4,k<=30:", modular_aps)
print("Non-good-shift example (1,3,32), n=48; direct finite APs:", direct_aps)
print("All exact checks passed. Finite checks illustrate, not replace, the proof.")
