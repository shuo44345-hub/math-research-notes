#!/usr/bin/env python3
"""Finite exact regressions for rank-four cyclic ordering criteria."""
from itertools import combinations, permutations, product


def cycle_relation_checks():
    # A relation's forbidden entries form a partial matching on {0,1}^2.
    cells = [(a, b) for a in (0, 1) for b in (0, 1)]
    forbidden = [frozenset()] + [frozenset([p]) for p in cells]
    forbidden += [frozenset([(0, 0), (1, 1)]),
                  frozenset([(0, 1), (1, 0)])]
    count = rigid_bad = 0
    for m in (3, 5):
        assignments = list(product((0, 1), repeat=m))
        for relations in product(forbidden, repeat=m):
            # The i-th constraint connects orientation bits i-1, i+1.
            ok = any(all((bits[(i-1) % m], bits[(i+1) % m]) not in rel
                         for i, rel in enumerate(relations))
                     for bits in assignments)
            if any(len(rel) < 2 for rel in relations):
                assert ok
            else:
                # With a rigid relation, forbid equal => flip; forbid
                # unequal => preserve. The step-two graph is one cycle.
                odd = sum((0, 0) in rel for rel in relations) % 2
                assert ok == (odd == 0)
                rigid_bad += not ok
            count += 1
    return count, rigid_bad


def neighbor_checks():
    count = 0
    for m in (3, 5, 7, 9, 11, 13):
        for mask in range(1, 1 << m):
            I = {i for i in range(m) if mask >> i & 1}
            N = {(i + e) % m for i in I for e in (-1, 1)}
            if I & N:
                continue
            assert len(N) >= len(I) + 1
            count += 1
    return count


def matchable(window):
    return any(all(task in choices for task, choices in zip(order, window))
               for order in permutations((1, 2, 3, 4)))


def word_checks():
    count = 0
    S = lambda i: frozenset([i])
    W = lambda i, j: frozenset([i, j])
    for k in range(1, 33):
        m = 2*k + 1
        left = [S(1), S(2)]*k + [W(1, 2)]
        right = [S(3), S(4)]*k + [W(3, 4)]
        matching = [v for pair in zip(left, right) for v in pair]
        star = [S(2), S(3), S(4)] + [S(i) for i in (1,2,3,4)]*(k-1)
        star += [W(1, 2), W(1, 3), W(1, 4)]
        for word in (matching, star):
            assert len(word) == 4*k + 2
            # Count copy loads: a singleton gives two copies, a two-type
            # element gives one copy to each of its two tasks.
            for i in (1, 2, 3, 4):
                assert sum((2 if len(x) == 1 else 1)
                           for x in word if i in x) == m
            for j in range(len(word)):
                window = [word[(j+t) % len(word)] for t in range(4)]
                assert matchable(window)
                count += 1
    return count


def transversal_rank(subset, tasks):
    # DP for the maximum cardinality matching into four distinct tasks.
    states = {0}
    for e in set(subset):
        states |= {s | (1 << i) for s in states for i in tasks[e]
                   if not (s >> i & 1)}
    return max(s.bit_count() for s in states)


def rank_fano(xs):
    # Elements 1..7 are distinct nonzero binary 3-vectors.
    pivots = {}
    for x in xs:
        while x:
            j = x.bit_length() - 1
            if j in pivots:
                x ^= pivots[j]
            else:
                pivots[j] = x
                break
    return len(pivots)


def extension_rank(X):
    # Seed labels 0..6 are Fano points 1..7, label 7 duplicates point 1,
    # label 8 is a coloop. All labels >=9 are free extensions in rank4.
    X = set(X)
    fano = {i+1 for i in X if i < 7}
    if 7 in X:
        fano.add(1)
    return min(4, rank_fano(fano) + (8 in X)
               + sum(i >= 9 for i in X))


def flats_of_rank(n, rank, r):
    # Every rank-r flat is the closure of some independent r-subset.
    ans = set()
    for X in combinations(range(n), r):
        if rank(X) == r:
            F = frozenset(e for e in range(n) if rank(X + (e,)) == r)
            assert rank(F) == r
            ans.add(F)
    return ans


def example_checks():
    counts = []
    for n in (10, 14, 18):
        tasks = [{0}, {0, 1}, {0, 1}, {0, 2}, {0, 2}] + [{0,1,2,3}]*(n-5)
        rank = lambda X: transversal_rank(X, tasks)
        assert rank(range(n)) == 4
        flats = [flats_of_rank(n, rank, r) for r in (1, 2, 3)]
        sizes = [max(map(len, v)) for v in flats]
        assert sizes == [1, 3, 5]
        assert all(4*s <= n*r for r, s in enumerate(sizes, 1))
        L1, L2 = frozenset((0,1,2)), frozenset((0,3,4))
        assert L1 in flats[1] and L2 in flats[1]
        assert rank(L1 | {3, 4}) == 3
        assert rank(L1 | {5, 6}) == 4
        counts.append(sum(map(len, flats)))
    counts2 = []
    # Fano line cyclic-flat inequality: lines through binary point 1.
    lines = [frozenset(L) for L in combinations(range(1, 8), 3)
             if 1 in L and rank_fano(L) == 2]
    assert len(lines) == 3
    assert rank_fano(set.intersection(*map(set,lines))) == 1
    assert sum(rank_fano(L) for L in lines) - sum(rank_fano(A | B)
        for A, B in combinations(lines,2)) + rank_fano(set.union(*map(set,lines))) == 0
    for n in (22, 26, 30):
        rank = extension_rank
        assert rank(range(n)) == 4
        flats = [flats_of_rank(n, rank, r) for r in (1, 2, 3)]
        sizes = [max(map(len, v)) for v in flats]
        assert sizes == [2, 4, 8]
        assert all(4*s <= n*r for r, s in enumerate(sizes, 1))
        G = set(range(9, n))
        assert len(G) > n/2
        H = [F for F in flats[2] if len(F) >= 4]
        for a, b in combinations(G, 2):
            assert sum({a,b} <= F for F in H) <= 1
        counts2.append(sum(map(len, flats)))
    return counts, counts2


def old_obstruction():
    # Published Berczi--Janosik--Matravolgyi Example 15.
    bad = {frozenset(x) for x in (
        (1,2,3,10), (1,2,4,9), (1,3,4,5), (2,3,4,6),
        (3,5,6,7), (4,5,6,8), (5,7,8,9), (6,7,8,10),
        (1,7,9,10), (2,8,9,10))}
    assert all(len(X & Y) <= 2 for X,Y in combinations(bad,2))
    pairs = [tuple((i, i+1)) for i in (1,3,5,7,9)]
    assert all(frozenset(pairs[i]+pairs[(i+1)%5]) not in bad
               for i in range(5))
    feasible = 0
    for bits in product((0,1),repeat=5):
        order = [x for i,b in enumerate(bits)
                 for x in (pairs[i] if b == 0 else pairs[i][::-1])]
        feasible += all(frozenset(order[(j+t)%10] for t in range(4)) not in bad
                        for j in range(10))
    assert feasible == 0
    return 32, feasible


if __name__ == "__main__":
    a,b = cycle_relation_checks()
    print("partial-matching cycles:", a, "rigid inconsistent:", b)
    print("odd-cycle independent-set expansion checks:", neighbor_checks())
    print("two-copy transversal word windows:", word_checks())
    a,b = example_checks()
    print("transversal example proper nonzero flats (n=10,14,18):", a)
    print("Fano-extension example proper nonzero flats (n=22,26,30):", b)
    a,b = old_obstruction()
    print("old BJM Example 15 orientations checked:", a, "feasible:", b)
    print("PASS: exact finite regressions only; the general claims use the proofs.")
