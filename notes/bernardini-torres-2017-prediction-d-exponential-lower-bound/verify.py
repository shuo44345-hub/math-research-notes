#!/usr/bin/env python3
"""Finite exact regressions; the unbounded result is proved in the note."""
from itertools import combinations
from math import comb


def subsets(items):
    items = tuple(items)
    for n in range(len(items) + 1):
        yield from (frozenset(x) for x in combinations(items, n))


def numerical_gap_sets(g):
    # For g>0, the Frobenius number is <=2g-1: for each nongap s
    # in [0,F], F-s is a distinct gap. Thus F+1-g <= g.
    # At genus zero only the empty gap set occurs.
    if g == 0:
        yield frozenset()
        return
    for a in combinations(range(1, 2*g), g):
        G = frozenset(a)
        if all(i in G or x-i in G for x in G
               for i in range(1, x//2+1)):
            yield G


def multiplicity(G):
    return next(i for i in range(1, len(G)+2) if i not in G)


def is_ideal_complement(G, J):
    # I=N0\J is an S-ideal iff i+s cannot equal a gap of I
    # for any i in I, s in S=N0\G. Only sums up to max J matter.
    return J <= G and all(i in J or x-i in G for x in J
                          for i in range(x+1))


def first_nongaps(J, n):
    out = []
    for i in range(n+len(J)):
        if i not in J:
            out.append(i)
            if len(out) == n:
                return frozenset(out)
    raise AssertionError("not enough nongaps")


def closed_set(G, B):
    assert B and 0 in B
    M = max(B)
    return all(b+s in B for b in B for s in range(M-b+1)
               if s not in G)


def direct_closed_sets(G, g):
    # If max B>2g, taking b=0 forces at least g+2 semigroup
    # members into B, contradicting its size. So the search is exhaustive.
    for c in combinations(range(1, 2*g+1), g):
        B = frozenset((0,)+c)
        if closed_set(G, B):
            yield B


def choose(n, k):
    return comb(n,k) if 0 <= k <= n else 0


def subclass_formula(g):
    return sum(2**k * choose(k,g-k) for k in range(g+1))


def main():
    expected = (1,2,7,23,68,200,615,1764,5060)
    expected_n = (1,1,2,4,7,12,23,39,67)
    pair_checks = closed_checks = 0
    computed = []
    for g in range(len(expected)):
        f = a = n = 0
        for G in numerical_gap_sets(g):
            n += 1
            m = multiplicity(G)
            F = max(G,default=-1)
            truncated = set()
            ideals = 0
            for J in subsets(sorted(G)):
                if not is_ideal_complement(G,J):
                    continue
                ideals += 1
                B = first_nongaps(J,g+1)
                assert closed_set(G,B)
                assert B not in truncated
                # Extending B by the full tail recovers I.
                assert J == frozenset(range(max(B)+1))-B
                truncated.add(B)
                pair_checks += 1
                if F < 2*m and all(j < m for j in J):
                    a += 1
            # The old per-semigroup lower bound is also checked.
            assert ideals >= 2**(m-1)+g-m+1
            f += ideals
            if g <= 6:
                direct = set(direct_closed_sets(G,g))
                assert direct == truncated
                closed_checks += len(direct)
        assert n == expected_n[g]
        assert f == expected[g] and a == subclass_formula(g) <= f
        computed.append(f)
    print("all semigroups and normalized ideals, genus 0..8: f =",computed)
    print("ideal-to-closed-set bijection finite pairs:",pair_checks,
          "; direct exhaustive closed-set checks through genus 6:",closed_checks)

    # An independent explicit enumeration of the subclass by its H,K choices.
    triples_count = [0]*9
    seen = set()
    for m in range(1,10):
        for H in subsets(range(m+1,2*m)):
            G = frozenset(range(1,m)) | H
            g = len(G)
            if g >= len(triples_count):
                continue
            assert multiplicity(G) == m
            assert all(i in G or x-i in G for x in G
                       for i in range(1,x//2+1))
            for J in subsets(range(1,m)):
                # J is [1,m-1]\K from the proof.
                assert is_ideal_complement(G,J)
                assert (G,J) not in seen
                seen.add((G,J))
                triples_count[g] += 1
    assert triples_count == [subclass_formula(g) for g in range(9)]
    print("explicit H,K subclass counts, genus 0..8:",triples_count)

    # (1+sqrt(3))^(g+1)=x+y*sqrt(3). Its conjugate reverses y;
    # dividing their difference by 2 sqrt(3) gives exactly y.
    seq = [1,2]
    for g in range(2,151):
        seq.append(2*(seq[-1]+seq[-2]))
    x,y = 1,0
    for g in range(151):
        x,y = x+3*y,x+y
        assert y == seq[g] == subclass_formula(g)
    assert 5*9 < 7**2 and 5**2 < 3*9
    print("binomial sum, GF recurrence, quadratic-root formula: genus 0..150")
    print("PASS: exact finite regressions; asymptotic proof is analytic.")


if __name__ == "__main__":
    main()
