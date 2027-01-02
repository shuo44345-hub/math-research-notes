#!/usr/bin/env python3
"""Exact finite checks for the fixed-weight alpha-sequence formula.

Only Python's standard library is used. None of these checks is needed
for the upper bound, which is proved for all n,k in the note.
"""
from functools import lru_cache
from itertools import combinations
from math import comb


def faces(n, k):
    return [sum(1 << i for i in a) for a in combinations(range(n), k)]


def bits(a):
    while a:
        b = a & -a
        yield b
        a ^= b


def valid_alpha(seq, n, k):
    # Distinct first two; the consecutive-union condition ensures all
    # remaining entries are distinct too.
    assert len(set(seq)) == len(seq)
    assert all(0 <= a < 1 << n and a.bit_count() == k for a in seq)
    for i in range(1, len(seq)):
        u = seq[i - 1] | seq[i]
        assert all(c & ~u for c in seq[i + 1:])


@lru_cache(None)
def lower(n, k):
    """The original Felsner--Trotter induction (known, not new)."""
    if k == n:
        return ((1 << n) - 1,)
    if k == 1:
        return tuple(1 << i for i in range(n))
    A = lower(n - 1, k)
    B = lower(n - 1, k - 1)
    all_bits = (1 << (n - 1)) - 1
    u, v = B[0] | B[1], A[-1]
    assert u.bit_count() == v.bit_count() == k
    # Permute B so that its first union equals the last A.
    perm = dict(zip(list(bits(u)) + list(bits(all_bits ^ u)),
                    list(bits(v)) + list(bits(all_bits ^ v))))
    tail = tuple(sum(perm[b] for b in bits(c)) | (1 << (n - 1))
                 for c in B[1:])
    return A + tail


def boundary(c, index):
    # Includes the empty face for k=1.
    return sum(1 << index[c ^ b] for b in bits(c))


def rank(vectors):
    basis = {}
    for v in vectors:
        while v:
            p = v.bit_length() - 1
            if p not in basis:
                basis[p] = v
                break
            v ^= basis[p]
    return len(basis)


def rank_checks(n, k, seq):
    E = faces(n, k)
    idx = {a: i for i, a in enumerate(faces(n, k - 1))}
    V = {c: boundary(c, idx) for c in E}
    assert rank(V.values()) == comb(n - 1, k - 1)
    seed = set(E).difference(seq) | {seq[0]}
    assert rank(V[c] for c in seed) == len(seed) == comb(n - 1, k - 1)
    # Verify the exact simplex relations in the chosen order of filling.
    present = seed.copy()
    for a, c in zip(seq, seq[1:]):
        x = next(bits(a & ~c))
        U = c | x
        assert c not in present
        w = 0
        for y in bits(U):
            d = U ^ y
            assert d == c or d in present
            w ^= V[d]
        assert w == 0
        present.add(c)
    assert present == set(E)


def exact_dp(n, k):
    """Exhaustive longest admissible sequence, with first set fixed by symmetry.

    State is current set i and bitmask R of possible future sets.
    On appending j in R, remove every k-set contained in E[i]|E[j].
    The state inherits all earlier exclusions, so this is exact.
    """
    E = faces(n, k)
    m = len(E)
    forbid = [[sum(1 << h for h, c in enumerate(E) if not c & ~(a | b))
               for b in E] for a in E]

    @lru_cache(None)
    def extend(i, R):
        best = 0
        for b in bits(R):
            j = b.bit_length() - 1
            best = max(best, 1 + extend(j, R & ~forbid[i][j]))
        return best

    # Every possible first set is equivalent under ground-set permutations.
    return 1 + extend(0, ((1 << m) - 1) ^ 1), extend.cache_info().currsize


def main():
    dp_cases = 0
    for n in range(1, 7):
        row = []
        for k in range(1, n + 1):
            value, states = exact_dp(n, k)
            assert value == comb(n - 1, k) + 1
            row.append("%d:%d/%d" % (k, value, states))
            dp_cases += 1
        print("DP n=%d (k:optimum/states)" % n, *row)
    print("Exhaustive DP cases:", dp_cases)
    cases, steps = 0, 0
    for n in range(1, 11):
        for k in range(1, n + 1):
            seq = lower(n, k)
            valid_alpha(seq, n, k)
            assert len(seq) == comb(n - 1, k) + 1
            assert all((a | b).bit_count() == k + 1 for a, b in zip(seq, seq[1:]))
            rank_checks(n, k, seq)
            cases += 1
            steps += len(seq) - 1
    print("Original lower construction and independent boundary rank cases:", cases)
    print("Exact simplex-closure steps verified:", steps)
    print("All checks passed.")


if __name__ == "__main__":
    main()
