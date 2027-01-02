"""Finite illustrations for ordinary multiset-window paths; no Euler theorem implementation."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import comb
from random import Random


def windows(word, t):
    return [tuple(sorted(word[i:i+t])) for i in range(len(word)-t+1)]


def distinct(word):
    return len(set(word)) == len(word)


def center_word(M):
    a = next(x for x, c in sorted(Counter(M).items()) if c >= 2)
    r = list(M)
    r.remove(a)
    r.remove(a)
    return (a, *r, a)


def padded(M, t, aux):
    assert len(aux) == 2*t-2 and distinct(aux) and not set(aux).intersection(M)
    w = tuple(aux[:t-1]) + center_word(M) + tuple(aux[t-1:])
    j = t-1
    left = max(i for i in range(j+1) if distinct(w[i:i+t-1]))
    right = min(i for i in range(j+1, len(w)-t+2) if distinct(w[i:i+t-1]))
    return w[left:right+t-1], j-left


def check_path(M, t, p, j):
    es = windows(p, t)
    assert 1 <= len(es) <= 2*t-1 and es[j] == M
    assert distinct(p[:t-1]) and distinct(p[-(t-1):])
    assert len(set(es)) == len(es) and all(not distinct(e) for e in es)
    assert all(len(set(e)) > len(set(M)) for i, e in enumerate(es) if i != j)
    return es


def partitions(total, top=None):
    if total == 0:
        yield ()
        return
    for first in range(min(total, top if top is not None else total), 0, -1):
        for tail in partitions(total-first, first):
            yield (first, *tail)


def check_gadgets():
    tests = 0
    for t in range(2, 13):
        for sizes in partitions(t):
            if max(sizes) == 1:
                continue
            M = tuple(i for i, size in enumerate(sizes) for _ in range(size))
            aux = list(range(len(sizes), len(sizes)+2*t-2))
            p, j = padded(M, t, aux)
            check_path(M, t, p, j)
            q, k = padded(M, t, aux[::-1])
            check_path(M, t, q, k)
            mapping = dict(zip(aux, aux[::-1]))
            assert tuple(mapping.get(x, x) for x in p) == q and j == k
            tests += 1
    print(f"Local repeated-partition gadgets through t=12: {tests}")


def build(n, t, seed):
    rng = Random(seed)
    allrep = sorted((M for M in combinations_with_replacement(range(n), t)
                     if not distinct(M)), key=lambda M: (len(set(M)), M))
    used, paths = set(), []
    load = Counter()
    attempts = 0
    for M in allrep:
        if M in used:
            continue
        pool = sorted(set(range(n))-set(M))
        for _ in range(10000):
            attempts += 1
            p, j = padded(M, t, rng.sample(pool, 2*t-2))
            es = windows(p, t)
            if not used.intersection(es):
                break
        else:
            raise AssertionError(("finite example exhausted", n, t, M))
        assert check_path(M, t, p, j) == es
        for i, e in enumerate(es):
            if i != j:
                sup = sorted(set(e))
                load.update((len(sup), k) for k in combinations(sup, len(sup)-1))
        used.update(es)
        paths.append(p)
    assert used == set(allrep)
    ends = Counter(tuple(sorted(x)) for p in paths for x in (p[:t-1], p[-(t-1):]))
    assert max(ends.values()) <= 2*(t-1)
    print(f"Repeated cover n={n} t={t}: paths={len(paths)}, repeats={len(used)}, "
          f"max side load={max(load.values(),default=0)}, "
          f"max endpoint count={max(ends.values())}, trials={attempts}")
    return paths


def connect(paths, n, t, seed, full=False):
    rng = Random(seed)
    used = set()
    word = list(paths[0])
    for i, p in enumerate(paths):
        E, F = p[-(t-1):], paths[(i+1) % len(paths)][:t-1]
        pool = sorted(set(range(n))-set(E)-set(F))
        for _ in range(10000):
            b = E + tuple(rng.sample(pool, t)) + F
            es = windows(b, t)
            if not used.intersection(es):
                break
        else:
            raise AssertionError(("finite connector exhausted", n, t, i))
        assert len(es) == len(set(es)) == 2*t-1 and all(distinct(e) for e in es)
        used.update(es)
        assert tuple(word[-(t-1):]) == E
        word.extend(b[t-1:])
        if i+1 < len(paths):
            assert tuple(word[-(t-1):]) == F
            word.extend(paths[i+1][t-1:])
    assert word[:t-1] == word[-(t-1):]
    cyclic = word[:-(t-1)]
    rows = windows(cyclic + cyclic[:t-1], t)
    assert len(rows) == len(cyclic) == len(set(rows))
    assert set(rows) == used | {e for p in paths for e in windows(p,t)}
    count = Counter(x for e in rows for x in e)
    assert count == Counter({x:t*v for x,v in Counter(cyclic).items()})
    d = Counter(S for e in used for S in combinations(e,t-1))
    print(f"Closed {'full' if full else 'partial'} backbone n={n} t={t}: "
          f"paths={len(paths)}, simple={len(used)}, windows={len(rows)}, "
          f"max simple codegree={max(d.values())}")
    if full:
        assert comb(n+t-1,t) % n == 0
        total = comb(n+t-1,t-1)
        remaining = set(combinations(range(n),t))-used
        deg = Counter(x for e in remaining for x in e)
        assert all(deg[x] == total-count[x] and deg[x] % t == 0 for x in range(n))
        print(f"Simple remainder: edges={len(remaining)}, {n} divisible vertex degrees")


def main():
    check_gadgets()
    for n in range(1,129):
        assert (comb(n+3,4) % n == 0) == (n % 2 == 1 or n % 8 == 6)
        assert (comb(n+4,5) % n == 0) == (n % 5 != 0)
    print("Admissibility checks for t=4,5: 256")
    p4 = build(30,4,20270106)
    connect(p4[:40],30,4,20270107)
    p3 = build(50,3,20270105)
    connect(p3,50,3,20270106,full=True)
    print("PASS: exact finite illustrations, not a complete-cycle algorithm")


if __name__ == "__main__":
    main()
