#!/usr/bin/env python3
"""Auxiliary finite regressions for the bounded-cocircuit-rank MLS note.

No dependencies beyond Python 3.10+. These tests check the flat lemma,
preservation of the parameter under full-rank restriction and parallel copying,
fundamental-support exchange instances, and the exact growth arithmetic.
They do not prove or enumerate the independently established MLS theorem.
"""
from itertools import combinations
from random import Random


def rank(xs):
    pivots = {}
    for x in xs:
        while x:
            j = x.bit_length() - 1
            if j not in pivots:
                pivots[j] = x
                break
            x ^= pivots[j]
    return len(pivots)


def span(xs):
    out = {0}
    for x in xs:
        out |= {y ^ x for y in out}
    return frozenset(out)


def flats(E):
    """Represent a flat by the set of indices that lie in its span."""
    todo = [frozenset(i for i, x in enumerate(E) if x == 0)]
    seen = set(todo)
    while todo:
        F = todo.pop()
        for i in range(len(E)):
            if i not in F:
                V = span([E[j] for j in F] + [E[i]])
                G = frozenset(j for j, x in enumerate(E) if x in V)
                if G not in seen:
                    seen.add(G)
                    todo.append(G)
    return {F: rank(E[i] for i in F) for F in seen}


def beta(E, fs=None):
    fs = flats(E) if fs is None else fs
    r = rank(E)
    if not r:
        return 0
    return max(rank(x for i, x in enumerate(E) if i not in H)
               for H, s in fs.items() if s == r-1)


def extend_basis(E, G, F):
    basis = []
    for i in sorted(G):
        if rank(E[j] for j in basis + [i]) > len(basis):
            basis.append(i)
    offset = len(basis)
    for i in sorted(F-G):
        if rank(E[j] for j in basis + [i]) > len(basis):
            basis.append(i)
    return basis[:offset], basis[offset:]


def test_flats(E):
    fs = flats(E)
    b = beta(E, fs)
    pairs = 0
    for F, rf in fs.items():
        for G, rg in fs.items():
            if G <= F:
                assert rank(E[i] for i in F-G) <= b * (rf-rg)
                pairs += 1
    return pairs, fs, b


def test_support(E, fs, rng):
    """For selected independent quotient elements, independently check Hall."""
    candidates = [(F,G) for F in fs for G in fs if G < F]
    tests = 0
    for _ in range(min(20, len(candidates))):
        F,G = rng.choice(candidates)
        B,U = extend_basis(E, G, F)
        assert len(B) == fs[G] and len(B)+len(U) == fs[F]
        order = list(F-G)
        rng.shuffle(order)
        X = []
        for i in order:
            if rank(E[j] for j in B+X+[i]) == len(B)+len(X)+1:
                X.append(i)
        support = {x: {u for u in U if
                   rank(E[j] for j in B+[v for v in U if v!=u]+[x])
                   == fs[F]} for x in X}
        for k in range(1,len(X)+1):
            for xset in combinations(X,k):
                assert len(set().union(*(support[x] for x in xset))) >= k
                tests += 1
    return tests


def main():
    rng = Random(2012229)
    families = []
    # All nonempty restrictions of the rank-three binary projective geometry.
    for mask in range(1, 128):
        families.append(tuple(i+1 for i in range(7) if mask & (1<<i)))
    # Deterministic randomized restrictions of the rank-four binary geometry.
    for _ in range(80):
        E = tuple(i for i in range(1,16) if rng.randrange(2))
        if E:
            families.append(E)
    pair_checks = hall_checks = copy_checks = restriction_checks = 0
    for E in families:
        pairs,fs,b = test_flats(E)
        pair_checks += pairs
        hall_checks += test_support(E,fs,rng)
        C = E + (E[0], E[-1])
        p,cs,cb = test_flats(C)
        assert cb == b
        copy_checks += 1
        pair_checks += p
        full = frozenset(range(len(E)))
        _,U = extend_basis(E,frozenset(),full)
        chosen = set(U) | {i for i in range(len(E)) if rng.randrange(2)}
        restricted = tuple(E[i] for i in sorted(chosen))
        assert rank(restricted) == rank(E) and beta(restricted) <= b
        restriction_checks += 1
    print('Binary vector-matroid instances:',len(families))
    print('Nested-flat rank inequalities (including copies):',pair_checks)
    print('Fundamental-support Hall subset checks:',hall_checks)
    print('Parallel-copy parameter checks:',copy_checks)
    print('Spanning-restriction parameter checks:',restriction_checks)
    arithmetic = 0
    for b in range(1,9):
        for big in range(1,151):
            for gap in range(1,big//(2*(b+2))+1):
                small = big-gap
                # Only j>=3 and k>j are needed. Testing all possible d_k
                # and all k-j at their permitted integer range.
                for dk in range(1,gap+1):
                    for diff in range(1,gap+1):
                        j = rng.randint(3,max(3,small))
                        k = j+diff
                        bracket = big-dk-(b+1)*gap+(b+1)*k-b*j
                        assert 2*bracket >= big
                        dj = 2*j+(gap*bracket+small-1)//small
                        assert small*(dj-2*j)>=gap*bracket
                        assert 2*dj>=gap and 3*gap<=2*(gap+dj)
                        arithmetic += 1
    print('Exact near-size arithmetic checks:',arithmetic)
    for n in range(1,100001):
        m=0
        while 3**m < n*2**m:
            m += 1
        p=m+2
        assert 3**(p-1)>n*2**(p-1)
    print('Strict geometric contradiction arithmetic: n=1,...,100000')
    print('PASS')


if __name__ == '__main__':
    main()
