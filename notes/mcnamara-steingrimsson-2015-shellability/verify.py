#!/usr/bin/env python3
"""Exact finite regressions; not a proof of the unbounded theorems."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product


def standardize(a):
    order = {x: i + 1 for i, x in enumerate(sorted(a))}
    return tuple(order[x] for x in a)


@lru_cache(None)
def below(p):
    """All nonempty patterns, by recursive direct deletions."""
    if len(p) == 1:
        return frozenset((p,))
    out = {p}
    for q in coatoms(p):
        out.update(below(q))
    return frozenset(out)


@lru_cache(None)
def coatoms(p):
    if len(p) == 1:
        return frozenset()
    return frozenset(standardize(p[:i] + p[i + 1:]) for i in range(len(p)))


def direct(a, b):
    return a + tuple(x + len(a) for x in b)


def skew(a, b):
    return tuple(x + len(b) for x in a) + b


@lru_cache(None)
def perm(w):
    p = (1,)
    for c in reversed(w):
        if c == 0:    # A
            p = direct((1,), p)
        elif c == 1:  # B
            p = direct(p, (1,))
        elif c == 2:  # C
            p = skew((1,), p)
        else:         # D
            p = skew(p, (1,))
    return p


def subperm(w, inds):
    return perm(tuple(w[i] for i in inds))


def all_subsets(n):
    return [I for r in range(n + 1) for I in combinations(range(n), r)]


def verify_x():
    total_words = total_targets = 0
    for n in range(7):
        nw = nt = nr = 0
        subsets = all_subsets(n)
        full = tuple(range(n))
        for w in product(range(4), repeat=n):
            nw += 1
            p = perm(w)
            reps = defaultdict(list)
            for I in subsets:
                reps[subperm(w, I)].append(I)
            # Direct subsequences of permutation positions, without any forced anchor.
            actual = {standardize(tuple(p[i] for i in I))
                      for r in range(1, n + 2)
                      for I in combinations(range(n + 1), r)}
            assert set(reps) == actual, (w, p)
            nt += len(actual)
            # For every current retained set, group all single-token
            # deletions by the actual resulting permutation.
            latest = {}
            for I in subsets:
                current = {}
                for i in I:
                    J = tuple(j for j in I if j != i)
                    current[subperm(w, J)] = i  # I sorted: retains latest i
                latest[I] = current
                # Independently check the sign-run/type ambiguity rule.
                groups = defaultdict(list)
                for i in I:
                    J = tuple(j for j in I if j != i)
                    groups[subperm(w, J)].append(i)
                runs = []
                for i in I:
                    s = w[i] // 2
                    if not runs or w[runs[-1][0]] // 2 != s:
                        runs.append([])
                    runs[-1].append(i)
                expected = []
                for r, run in enumerate(runs):
                    if r == len(runs) - 1:
                        expected.append(tuple(run))
                    else:
                        for typ in (2 * (w[run[0]] // 2), 2 * (w[run[0]] // 2) + 1):
                            g = tuple(i for i in run if w[i] == typ)
                            if g:
                                expected.append(g)
                assert sorted(map(tuple, groups.values())) == sorted(expected)
            # Increasing negative-index labels force exactly one deletion order
            # for each potential final retained set.
            for q, retained in reps.items():
                rising = 0
                for I in retained:
                    T = full
                    ok = True
                    for j in sorted(set(T) - set(I), reverse=True):
                        nxt = tuple(k for k in T if k != j)
                        if latest[T][subperm(w, nxt)] != j:
                            ok = False
                            break
                        T = nxt
                    rising += ok
                assert rising == 1, (w, p, q, retained, rising)
                nr += rising
        print(f"X word length {n}: words={nw} targets={nt} unique rising={nr}")
        total_words += nw
        total_targets += nt
    assert total_words == 5461
    print(f"X total: {total_words} words, {total_targets} target instances")


@lru_cache(None)
def separables(n):
    if n == 1:
        return frozenset(((1,),))
    out = set()
    for k in range(1, n):
        for a in separables(k):
            for b in separables(n - k):
                out.add(direct(a, b))
                out.add(skew(a, b))
    return frozenset(out)


def internal_connected(bottom, top):
    """Comparability connectivity using actual cover edges on open interval."""
    if len(top) - len(bottom) < 3:
        return True
    interior = {q for q in below(top) if q != top and q != bottom
                and bottom in below(q)}
    assert len(interior) >= 2
    adj = {q: set() for q in interior}
    for q in interior:
        for r in coatoms(q) & interior:
            adj[q].add(r)
            adj[r].add(q)
    seen = {next(iter(interior))}
    stack = list(seen)
    while stack:
        q = stack.pop()
        for r in adj[q] - seen:
            seen.add(r)
            stack.append(r)
    return seen == interior


# A leaf is None, an internal node is (sign, tuple of ordered children).
@lru_cache(None)
def tree(p):
    if len(p) == 1:
        return None
    n = len(p)
    plus = [k for k in range(1, n) if max(p[:k]) == k]
    minus = [k for k in range(1, n) if min(p[:k]) == n - k + 1]
    assert bool(plus) != bool(minus)
    sign = '+' if plus else '-'
    cuts = [0] + (plus or minus) + [n]
    ts = tuple(tree(standardize(p[a:b])) for a, b in zip(cuts, cuts[1:]))
    assert len(ts) >= 2
    assert all(t is None or t[0] != sign for t in ts)
    return sign, ts


def nonterminal(t):
    return t is not None and any(c is not None for c in t[1])


def j_count(t):
    if t is None:
        return 0
    return int(nonterminal(t)) + sum(j_count(c) for c in t[1])


@lru_cache(None)
def structure(t):
    """Return skeleton and gaps in preorder, all local gaps before children."""
    assert nonterminal(t)
    sign, children = t
    gaps = [[]]
    sk_children = []
    child_gaps = []
    for c in children:
        if nonterminal(c):
            sk, g = structure(c)
            sk_children.append(sk)
            child_gaps.extend(g)
            gaps.append([])
        elif c is None:
            gaps[-1].append(1)
        else:
            assert all(x is None for x in c[1])
            gaps[-1].append(len(c[1]))
    return (sign, tuple(sk_children)), tuple(map(tuple, gaps)) + tuple(child_gaps)


def word_leq(a, b):
    k = 0
    for x in b:
        if k < len(a) and a[k] <= x:
            k += 1
    return k == len(a)


@lru_cache(None)
def words_below(b):
    return frozenset(tuple(x for x in c if x)
                     for c in product(*(range(x + 1) for x in b)))


def verify_separable():
    bad = {}
    mu = {}
    counts = [0, 0, 0, 0, 0, 0]  # top, good, bad, J-domains, J-intervals, pairs
    for n in range(1, 8):
        layer = separables(n)
        for top in sorted(layer):
            counts[0] += 1
            proper = below(top) - {top}
            # If any proper upper endpoint hosts a disconnected interval
            # above bottom, that obstruction persists for this top.
            forbidden = set()
            for u in proper:
                forbidden.update(bad[u])
            for low in sorted(proper):
                if not internal_connected(low, top):
                    forbidden.update(below(low))
            bad[top] = forbidden
            # Möbius calculation on the actual pattern order.
            mu[top] = {top: 1}
            for low in proper:
                mu[top][low] = -sum(mu[u][low] for u in proper if low in below(u))
            for low in below(top):
                if low in forbidden:
                    counts[2] += 1
                else:
                    counts[1] += 1
                    assert (-1)**(n - len(low)) * mu[top][low] >= 0, (low, top)

            T = tree(top)
            j = j_count(T)
            # Compute independently every equal-J pattern representation.
            if j:
                sk, B = structure(T)
                matches = {}
            for low in below(top):
                L = tree(low)
                k = j_count(L)
                counts[3] += 1
                assert k <= j, (low, top)
                if k == j and j:
                    lsk, A = structure(L)
                    assert lsk == sk
                    assert sum(map(sum, A)) == len(low)
                    assert all(word_leq(a, b) for a, b in zip(A, B))
                    matches[low] = A
            if not j:
                continue
            # Test exact element bijection and every pairwise comparison
            # in every observed equal-J interval, not only its ranks.
            assert len(set(matches.values())) == len(matches)
            for low, A in matches.items():
                counts[4] += 1
                interval = {p: g for p, g in matches.items() if low in below(p)}
                factors = [tuple(x for x in words_below(b) if word_leq(a, x))
                           for a, b in zip(A, B)]
                expected = set(product(*factors))
                assert set(interval.values()) == expected, (low, top)
                for p, g in interval.items():
                    for q, h in interval.items():
                        counts[5] += 1
                        assert (p in below(q)) == all(word_leq(x, y)
                                                       for x, y in zip(g, h))
        print(f"separable length {n}: {len(layer)} upper permutations")
    print(f"separable totals: tops={counts[0]} good={counts[1]} bad={counts[2]}")
    print(f"J tests: containment={counts[3]} intervals={counts[4]} order comparisons={counts[5]}")
    assert counts[0] == sum(len(separables(n)) for n in range(1, 8))


if __name__ == "__main__":
    verify_x()
    verify_separable()
    print("PASS: exact finite regressions; unbounded assertions have separate proofs.")
