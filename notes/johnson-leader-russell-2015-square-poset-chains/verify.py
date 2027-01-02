#!/usr/bin/env python3
"""Exact finite illustrations for the square-poset chain theorem."""
from itertools import combinations


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def target(n, k):
    return (2 ** (4*n-k-4))*fib(2*k-6*n+7)


def preferred_count(widths):
    a = [1]
    for w in widths[1:]:
        def prev(i):
            return a[i-1] if 1 <= i <= len(a) else 0
        a = [prev(1) + prev(2)] + [
            prev(j-1) + prev(j+1) for j in range(2, w+1)
        ]
    return a[0]


def runs(widths):
    out = []
    length = 0
    for w in widths:
        if w == 2:
            length += 1
        elif length:
            out.append(length)
            length = 0
    assert length == 0
    return out


def extremal_profile(n, k, widths):
    if any(w not in (1, 2) for w in widths):
        return False
    e = k-2*n+1
    d = 2*n-2-e
    return sorted(runs(widths)) == [1]*(d-1) + [e-d+1]


def rank_profiles(n):
    caps = [min(i+1, 2*n-1-i) for i in range(2*n-1)]
    low, high = 3*n-1, 4*n-4
    suffix = [0]*(len(caps)+1)
    for j in range(len(caps)-1, -1, -1):
        suffix[j] = suffix[j+1]+caps[j]

    def visit(j, used, sofar):
        if j == len(caps):
            yield tuple(sofar)
            return
        remaining = len(caps)-j-1
        for w in range(1, caps[j]+1):
            s = used+w
            if s+remaining <= high and s+suffix[j+1] >= low:
                yield from visit(j+1, s, sofar+[w])

    yield from visit(0, 0, [])


def grid_count(n, selected):
    p = {}
    for i in range(n):
        for j in range(n):
            if (i, j) not in selected:
                continue
            p[i, j] = (1 if (i, j) == (0, 0)
                       else p.get((i-1, j), 0)+p.get((i, j-1), 0))
    return p.get((n-1, n-1), 0)


def preferred_set(n, widths):
    result = set()
    for s, w in enumerate(widths):
        layer = [(i, s-i) for i in range(n) if 0 <= s-i < n]
        layer.sort(key=lambda p: (abs(p[1]-p[0]), p[0]-p[1]))
        result.update(layer[:w])
    return result


def width_profile(n, selected):
    out = [0]*(2*n-1)
    for i, j in selected:
        out[i+j] += 1
    return tuple(out)


for a in range(1, 65):
    for b in range(1, 65):
        assert 2*fib(a+b+1)-fib(a+2)*fib(b+2) == fib(a-1)*fib(b-1)
print("Fibonacci merge: 4096 exact integer identities.")

for n in (3, 4):
    points = [(i, j) for i in range(n) for j in range(n)]
    cases = 0
    maxima = []
    for k in range(3*n-1, 4*n-3):
        best = 0
        for tup in combinations(points, k):
            selected = set(tup)
            count = grid_count(n, selected)
            widths = width_profile(n, selected)
            assert count <= preferred_count(widths) if all(widths) else count == 0
            assert count <= target(n, k)
            if count == target(n, k):
                assert extremal_profile(n, k, widths)
            best = max(best, count)
            cases += 1
        assert best == target(n, k)
        maxima.append(best)
    print(f"Arbitrary n={n}: {cases} configurations, maxima {maxima}.")

for n in range(3, 8):
    cases = wide = 0
    maxima = {k: 0 for k in range(3*n-1, 4*n-3)}
    for w in rank_profiles(n):
        k = sum(w)
        count = preferred_count(w)
        assert count <= target(n, k)
        assert (count == target(n, k)) == extremal_profile(n, k, w)
        if n <= 5:
            assert count == grid_count(n, preferred_set(n, w))
        if max(w) >= 3:
            u = list(w)
            u[u.index(max(u))] -= 1
            i = next(i for i in range(1, len(u)-1) if w[i] == 1)
            u[i] += 1
            assert 24*preferred_count(u) >= 25*count
            wide += 1
        maxima[k] = max(maxima[k], count)
        cases += 1
    assert all(v == target(n, k) for k, v in maxima.items())
    print(f"Centered n={n}: {cases} profiles, {wide} exchanges, maxima {list(maxima.values())}.")
print("All finite illustrations passed; the manuscript proves the infinite range.")
