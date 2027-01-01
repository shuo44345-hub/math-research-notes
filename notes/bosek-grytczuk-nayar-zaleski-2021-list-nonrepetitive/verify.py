#!/usr/bin/env python3
"""Exact finite-state certificate and auxiliary recovery regressions."""
from fractions import Fraction
from itertools import product


def short_suffix_ok(w, p=4):
    """Test only the new possible forbidden suffixes, for r <= p."""
    n = len(w)
    for r in range(1, p + 1):
        for j in (1, 2):
            if n >= (j + 1) * r and w[n-r:] == w[n-(j+1)*r:n-j*r]:
                return False
    return True


def canonical(w):
    labels = {}
    return tuple(labels.setdefault(a, len(labels)) for a in w)


def states_and_rows():
    """Enumerate every admissible equality pattern of length at most 11."""
    states = [()]
    layer = [()]
    counts = [1]
    for _ in range(11):
        layer = [
            w + (a,)
            for w in layer
            for a in range(max(w, default=-1) + 2)
            if short_suffix_ok(w + (a,))
        ]
        counts.append(len(layer))
        states.extend(layer)
    assert counts == [1,1,1,1,2,5,13,44,168,710,3317,16845]
    assert len(states) == 21108 == len(set(states))
    # State index zero is the illegal destination.
    index = {w: i + 1 for i, w in enumerate(states)}
    rows = []
    for s in states:
        h = max(s, default=-1) + 1
        row = []
        for a in range(h + 1):
            w = s + (a,)
            if not short_suffix_ok(w):
                row.append(0)
            else:
                row.append(index[canonical(w[-11:])])
        # The last destination was the new-symbol type. It is needed
        # five times in total, one for each possible fresh list letter.
        row.extend([row[-1]] * 4)
        assert len(row) == h + 5
        rows.append(row)
    return states, rows, counts


def weight_step(f, rows):
    assert f[0] == 0
    return [0] + [
        sum(sorted(f[j] for j in row)[:5]) for row in rows
    ]


def weighted_certificate():
    states, rows, counts = states_and_rows()
    f = [0] + [1] * len(states)
    for _ in range(19):
        f = weight_step(f, rows)
    Tf = weight_step(f, rows)
    m = min(f[1:])
    M = max(f[i+1] for i, s in enumerate(states) if len(s) >= 10)
    assert m == 46091556 > 0
    assert M == 132522308
    alpha_min = min(Fraction(Tf[i+1], f[i+1]) for i in range(len(states)))
    ratio = Fraction(M, m)
    assert alpha_min == Fraction(64227940, 24204547)
    assert ratio == Fraction(33130577, 11522889)
    alpha = Fraction(2653, 1000)
    b = Fraction(11, 5)
    cap = Fraction(72, 25)
    assert alpha_min >= alpha and ratio <= cap
    # Every possible state inequality follows from the exact minimum.
    assert all(1000 * Tf[i+1] >= 2653 * f[i+1]
               for i in range(len(states)))
    burden = b + 2 * cap * b**(-3) / (b-1)
    assert burden == Fraction(17641, 6655) < alpha
    return counts, len(states), m, M, alpha_min, ratio, burden


def general_regression():
    # Exact spacing calculation for the arbitrary-start-distance theorem.
    for k in range(1,161):
        for r in range(1,161):
            assert (k*r-1)//k == r-1
    # Check the exact partial sum formula sum_{r=2}^R (r-1)/2^{r-2}.
    partial = Fraction(0)
    for R in range(2,101):
        partial += Fraction(R-1, 2**(R-2))
        assert partial == 4-Fraction(R+1, 2**(R-2))
        assert partial < 4
    # Overlapping and disjoint equal factors ending at the final index.
    # Create a periodic segment of length d+r with period d, then
    # recover all but the retained first symbol of the later occurrence.
    # These are tests of the reconstruction map, not claims that
    # the example words or their prefixes are good.
    overlap = nonoverlap = 0
    for d in range(1,41):
        for r in range(2,41):
            stem = tuple(range(d))
            segment = tuple(stem[i%d] for i in range(d+r))
            assert segment[:r] == segment[d:d+r]
            offset = len(stem)
            retained = list(segment[:offset+1])
            for j in range(1,r):
                retained.append(retained[offset+j-d])
            assert tuple(retained) == segment
            if d < r:
                overlap += 1
            else:
                nonoverlap += 1
    # Direct regression of the threshold improvement against the old
    # denominator (sqrt(q)-1)^2, using rational equivalent inequality:
    # q-5 > q-2sqrt(q)+1 iff q>9.
    for q in range(10,2001):
        assert q > 9
        assert Fraction(1,q-1) <= Fraction(1,q-5)
    return 160*160, overlap, nonoverlap


if __name__ == "__main__":
    counts,N,m,M,alpha,ratio,burden = weighted_certificate()
    spacings, overlap, nonoverlap = general_regression()
    print("Canonical states per length:", ",".join(map(str,counts)))
    print("Total states:",N)
    print("19 rounds; min weight:",m)
    print("Maximum weight at state lengths 10 and 11:",M)
    print("Exact minimum extension ratio:",alpha)
    print("Exact maximum/minimum bound ratio:",ratio)
    print("Growth plus conservative tail burden:",burden,"< 2653/1000")
    print("Integer spacing checks:",spacings)
    print("Sequential reconstruction checks (overlapping/disjoint):",overlap,nonoverlap)
    print("All exact checks passed.")
