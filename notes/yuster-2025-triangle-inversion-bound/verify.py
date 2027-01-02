#!/usr/bin/env python3
"""Exact finite source-tournament certificate for the weighted q=9 bound."""
from itertools import combinations, permutations, product
from collections import Counter
from fractions import Fraction


def decode(mask, n):
    """Orientation bit 1 on lex pair (a,b) means b -> a."""
    row = [0] * n
    for j, (a, b) in enumerate(combinations(range(n), 2)):
        if mask >> j & 1:
            row[b] |= 1 << a
        else:
            row[a] |= 1 << b
    return row


def canonical(row):
    """Isomorphism-invariant color refinement and exact residual search."""
    n = len(row)
    pairs = tuple(combinations(range(n), 2))
    colors = [x.bit_count() for x in row]
    while True:
        palette = sorted(set(colors))
        classes = [
            sum(1 << i for i in range(n) if colors[i] == k)
            for k in palette
        ]
        sig = [
            (colors[i], tuple((row[i] & s).bit_count() for s in classes))
            for i in range(n)
        ]
        d = {s: i for i, s in enumerate(sorted(set(sig)))}
        colors = [d[s] for s in sig]
        if len(d) == len(palette):
            break
    groups = [
        tuple(i for i, c in enumerate(colors) if c == k)
        for k in sorted(set(colors))
    ]
    best = None
    for ps in product(*(permutations(g) for g in groups)):
        p = sum(ps, ())
        m = sum(
            ((row[p[b]] >> p[a]) & 1) << j
            for j, (a, b) in enumerate(pairs)
        )
        if best is None or m < best:
            best = m
    return best


def tournament_classes():
    C = {0}
    counts = [1]
    for n in range(2, 9):
        R = set()
        for m in C:
            row = decode(m, n - 1)
            for s in range(1 << (n - 1)):
                # s encodes arcs from the new vertex to old vertices.
                ext = [
                    r | ((1 - (s >> i & 1)) << (n - 1))
                    for i, r in enumerate(row)
                ] + [s]
                R.add(canonical(ext))
        C = R
        counts.append(len(C))
    assert counts == [1, 1, 2, 4, 12, 56, 456, 6880]
    print("Tournament isomorphism classes n=1..8:", counts)
    return C


def add(a, b):
    return (a % 3 + b % 3) % 3 + 3 * ((a // 3 + b // 3) % 3)


def mul(a, b):
    # a = a0 + a1*i, b = b0 + b1*i, i^2 = -1 in GF(3).
    return ((a % 3) * (b % 3) - (a // 3) * (b // 3)) % 3 + 3 * (
        ((a // 3) * (b % 3) + (a % 3) * (b // 3)) % 3
    )


E = tuple(combinations(range(9), 2))
EI = {e: j for j, e in enumerate(E)}
P = [
    tuple(add(mul(a, i), b) for i in range(9))
    for a in range(1, 9) for b in range(9)
]
# Fixed recodings from the constructive search, recorded explicitly
# rather than relying on the shuffle behavior of any Python version.
RECODINGS = """
751342086
203861457
203865741
768204351
165024873
248307561
230864715
567034281
307284651
380721456
627158340
803245761
015782463
867230451
376215840
432851706
236847510
328764015
142860537
356820714
215364870
320814675
167308452
816243570
852307146
783612405
032167854
132405786
087436125
182345760
645318072
561423708
278105436
732481056
806275413
528403671
630275841
583216704
712348605
023714856
386457120
638412705
738021465
536287140
521387064
278460315
607348125
234065781
508327461
403587216
742368015
456082371
450826731
018437562
230416587
763214085
127038546
746520831
014735682
312567408
201586743
376421580
501832647
463057182
578104326
251486370
357216480
512408763
370246815
625307814
618405273
327165804
753102468
724650381
421803567
348726051
534781602
826475103
248751630
837260145
306125784
250763841
705426138
486157302
027341568
648025731
874132560
634520817
240853167
614803725
265183470
817065324
781405263
281657340
863017254
356102784
308517246
401372586
678430512
610735842
""".split()


def families():
    assert len(RECODINGS) == 100
    fam = []
    for text in RECODINGS:
        s = tuple(map(int, text))
        assert sorted(s) == list(range(9))
        maps = [tuple(s[p[a]] for a in range(9)) for p in P]
        assert len(set(maps)) == 72
        assert all(sorted(p) == list(range(9)) for p in maps)
        for i, j in E:
            # Each of the 72 distinct ordered rank pairs exactly once.
            assert len({(p[i], p[j]) for p in maps}) == 72
        fam.append([
            sum(1 << j for j, (a, b) in enumerate(E) if p[a] > p[b])
            for p in maps
        ])
    print("Orthogonal families:", len(fam), "of 72 ranks each")
    return fam


T = [
    sum(1 << EI[e] for e in combinations(t, 2))
    for t in combinations(range(9), 3)
]
CON = [sum(1 << j for j, u in enumerate(T) if t & u) for t in T]


def score(g):
    """Greedy integral triangle packing of the undirected edge mask g."""
    M = sum(1 << i for i, t in enumerate(T) if t & g == t)
    count = 0
    used = 0
    while M:
        m = M
        i_best = None
        val = len(T) + 1
        while m:
            b = m & -m
            i = b.bit_length() - 1
            m ^= b
            c = (M & CON[i]).bit_count()
            if c < val:
                val = c
                i_best = i
        t = T[i_best]
        # Explicitly verify each selected triangle and pairwise disjointness.
        assert t & g == t and t & used == 0
        used |= t
        M &= ~CON[i_best]
        count += 1
    return count


def add_source(mask):
    return sum(
        ((mask >> j) & 1) << EI[(a + 1, b + 1)]
        for j, (a, b) in enumerate(combinations(range(8), 2))
    )


def main():
    C = tournament_classes()
    fam = families()
    H = Counter()
    exceptional = []
    minimum = 1000
    for m in sorted(C):
        g = add_source(m)
        best = 0
        for r, ff in enumerate(fam):
            v = sum(score(g ^ s) for s in ff)
            best = max(best, v)
            if v >= 278:
                H[r] += 1
                break
        else:
            exceptional.append((m, best))
        minimum = min(minimum, best)
    assert exceptional == [(74832341, 276)]
    assert sum(H.values()) == 6879 and minimum == 276
    print("Source tournament classes checked:", len(C))
    print("First family attaining 278, histogram:", sorted(H.items()))
    print("Exceptional mask and best total:", exceptional)
    print("Certified minimum of achieved totals:", minimum)
    z0 = Fraction(67, 18)
    z1 = Fraction(minimum, 72)
    source_density = Fraction(9, 256)
    old = Fraction(1, 8) - z0 / 144
    new = Fraction(1, 8) - (z0 + source_density * (z1 - z0)) / 144
    assert z1 == Fraction(23, 6)
    assert old == Fraction(257, 2592)
    assert old - new == Fraction(1, 36864)
    assert new == Fraction(32887, 331776)
    print("Source family average:", z1)
    print("Coefficient old:", old, "new:", new, "gain:", old - new)
    print("All exact checks passed.")


if __name__ == "__main__":
    main()
