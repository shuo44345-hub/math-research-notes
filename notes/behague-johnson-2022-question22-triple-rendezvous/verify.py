#!/usr/bin/env python3
"""Finite regression checks for the arbitrary-automaton triple upper bound."""
from collections import Counter, defaultdict, deque
from itertools import combinations, product
from random import Random

def exact_triple(n, letters):
    """Reverse BFS in the actual power automaton, not in a pair abstraction."""
    start = [(i,) for i in range(n)]
    reverse = defaultdict(list)
    for k in (2, 3):
        for S in combinations(range(n), k):
            for ai, a in enumerate(letters):
                image = tuple(sorted(set(a[x] for x in S)))
                if image != S:
                    reverse[image].append((S, ai))
    # successor[S] records a shortest forward path to a singleton.
    successor = {S: None for S in start}
    queue = deque(start)
    while queue:
        current = queue.popleft()
        if len(current) == 3:
            path = [current]
            word = []
            while successor[path[-1]] is not None:
                nxt, ai = successor[path[-1]]
                word.append(ai)
                path.append(nxt)
            for S, ai, nxt in zip(path, word, path[1:]):
                assert tuple(sorted({letters[ai][x] for x in S})) == nxt
            assert len(path[-1]) == 1
            return len(word), tuple(path)
        for pred, ai in reverse[current]:
            if pred not in successor:
                successor[pred] = (current, ai)
                queue.append(pred)
    return None, ()

def closure(n, letters):
    seeds = {v for a in letters for v, c in Counter(a).items() if c >= 2}
    P = set(seeds)
    queue = deque(sorted(seeds))
    distances = {v: 0 for v in seeds}
    while queue:
        v = queue.popleft()
        for a in letters:
            u = a[v]
            if u not in P:
                P.add(u)
                distances[u] = distances[v] + 1
                queue.append(u)
    assert all(a[v] in P for a in letters for v in P)
    assert all(t < len(P) for t in distances.values())
    return P

def check_short_words(n, letters, P, m, path, stats):
    """Exactly enumerate all fiber-count vectors reachable in at most p steps."""
    p = len(P)
    assert m > p > 0
    unit = (1,) * n
    all_vec = {unit}
    frontier = {unit}
    for _ in range(p):
        nxt = set()
        for v in frontier:
            for a in letters:
                w = [0] * n
                for x, c in enumerate(v):
                    w[a[x]] += c
                z = tuple(w)
                if z not in all_vec:
                    nxt.add(z)
        all_vec.update(nxt)
        frontier = nxt
        if not frontier:
            break

    G = set()
    double_targets = set()
    d = -1
    D = set()
    for v in all_vec:
        assert sum(v) == n and max(v) <= 2
        double = {x for x, c in enumerate(v) if c == 2}
        missing = v.count(0)
        assert len(double) == missing and double <= P
        if missing > d:
            d, D = missing, double
        double_targets.update(double)
        for x in double:
            for y, c in enumerate(v):
                if x != y and c:
                    G.add(tuple(sorted((x, y))))
    assert 1 <= d <= n // 2 and double_targets == P
    assert all(x in P or y in P for x, y in G)
    assert all(A in G for A in combinations(sorted(D), 2))
    U = {A for A in combinations(range(n), 2) if set(A) & P}
    bad = U - G
    nongood_deg = Counter(v for A in bad for v in A if v in P)
    assert all(nongood_deg[v] <= d for v in P)
    assert len(D) == d and D <= P
    first = {A for A in bad if set(A) & (P-D)}
    second = bad - first
    assert len(first) <= d*(p-d)
    assert all(len(set(A)&D)==1 and len(set(A)-P)==1 for A in second)
    assert len(second) <= d*(n-p)
    assert len(bad) <= d*(n-d)

    late = path[p+1:m]
    assert len(late) == m-p-1
    assert len(set(late)) == len(late)
    assert all(A in bad for A in late)
    assert m <= p+1+d*(n-d)
    stats["short_checked"] += 1
    stats["fiber_vectors"] += len(all_vec)
    stats["late_pairs"] += len(late)

def check(n, letters, stats, full=True, expected=None):
    assert n >= 3 and all(len(a) == n and all(0 <= v < n for v in a) for a in letters)
    m, path = exact_triple(n, letters)
    P = closure(n, letters)
    stats["automata"] += 1
    if expected is not None:
        assert m == expected, (n, m, expected)
    if m is None:
        stats["excluded"] += 1
        return m
    stats["finite"] += 1
    assert P and 1 <= m <= n*n//4+n+1
    assert len(path) == m+1
    assert len(path[0]) == 3 and len(path[-1]) == 1
    if m > 1:
        assert all(len(S)==2 and set(S)&P for S in path[1:-1])
        assert len(set(path[1:-1])) == m-1
    if m > len(P):
        stats["long"] += 1
        if full:
            check_short_words(n, letters, P, m, path, stats)
    return m

def bj_example(n):
    """Published Behague–Johnson clock construction, zero-based states."""
    a = n//4
    x = n-a
    assert a >= 2 and x > a
    # A = 0,...,a-1; X = a,...,n-1.
    f = [a+j if j < a-1 else 0 for j in range(a)]
    f += [a+(j+1)%x for j in range(x)]
    g = [(j+1)%a for j in range(a)]
    g += [a+(j+1)%a if j<a else a+j for j in range(x)]
    return tuple(f), tuple(g)

def main():
    exact = Counter()
    for n in (3,4):
        maps = list(product(range(n), repeat=n))
        for a in maps:
            check(n,(a,),exact)
        for a,b in combinations(maps,2):
            check(n,(a,b),exact)
    for a in product(range(5),repeat=5):
        check(5,(a,),exact)

    rng = Random(1722022)
    seeded = Counter()
    for n in range(5,11):
        for i in range(300):
            alphabet = tuple(tuple(rng.randrange(n) for _ in range(n))
                             for _ in range(1+i%4))
            check(n,alphabet,seeded)
        # Mix permutations, rank-one defects, and constrained clocks.
        for i in range(200):
            a = list(range(n))
            b = list(range(n))
            rng.shuffle(a)
            rng.shuffle(b)
            u,v = rng.sample(range(n),2)
            b[u] = b[v]
            check(n,(tuple(a),tuple(b)),seeded)
        for i in range(200):
            a = max(2,n//3)
            x = n-a
            fa = list(range(a,n))
            rng.shuffle(fa)
            fa = fa[:a-1]+[rng.randrange(a)]
            fx = list(range(a,n))
            ga = list(range(a))
            gx = list(range(a,n))
            rng.shuffle(fx)
            rng.shuffle(ga)
            rng.shuffle(gx)
            check(n,(tuple(fa+fx),tuple(ga+gx)),seeded)
    clocks = Counter()
    for n in range(8,21):
        m = check(n,bj_example(n),clocks,expected=(n-2*(n//4))*(n//4)+2)
        assert 8*m > n*n
    for n in (24,28,32,40,48,56,64):
        m = check(n,bj_example(n),clocks,full=False,
                  expected=(n-2*(n//4))*(n//4)+2)
        assert 8*m > n*n

    print("Exhaustive labelled automata (one/two letters n=3,4; one letter n=5):", exact["automata"])
    print("Seeded automata n=5..10:", seeded["automata"])
    print("Published clock regressions n=8..20,24,28,32,40,48,56,64:", clocks["automata"])
    totals = exact+seeded+clocks
    print("Admissible (synchronizable triple exists):", totals["finite"],
          "; excluded (no such triple):", totals["excluded"])
    print("Nontrivial branches m>p:", totals["long"],
          "; full short-word audits:", totals["short_checked"])
    print("Reachable fiber vectors checked:", totals["fiber_vectors"],
          "; late pair witnesses:", totals["late_pairs"])
    print("PASS (finite regression; theorem proved independently of computation)")

if __name__ == "__main__":
    main()
