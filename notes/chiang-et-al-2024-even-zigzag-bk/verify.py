"""Finite exact regressions for the even-fence BK proof; not its proof."""
from collections import deque
from functools import lru_cache
from itertools import combinations
from math import comb, factorial


def prerequisites(n):
    # Vertex indices in code are 0-based: even entries are minimal.
    return tuple(
        0 if i % 2 == 0 else (1 << (i - 1)) | ((1 << (i + 1)) if i + 1 < n else 0)
        for i in range(n)
    )


def minima(n, req, used):
    return [i for i in range(n) if not used & (1 << i) and req[i] & used == req[i]]


def extensions(n):
    req = prerequisites(n)
    full = (1 << n) - 1

    def visit(used, prefix):
        if used == full:
            yield prefix
            return
        for i in minima(n, req, used):
            yield from visit(used | (1 << i), prefix + (i + 1,))

    return tuple(visit(0, ()))


def generators(words):
    n = len(words[0])
    index = {w: k for k, w in enumerate(words)}
    out = []
    for i in range(n - 1):
        perm = []
        for w in words:
            # Distinct fence vertices are comparable iff physically adjacent.
            if abs(w[i] - w[i + 1]) == 1:
                v = w
            else:
                v = w[:i] + (w[i + 1], w[i]) + w[i + 2:]
            perm.append(index[v])
        assert all(perm[perm[a]] == a for a in range(len(words)))
        out.append(tuple(perm))
    return tuple(out)


def group_order(gens):
    identity = tuple(range(len(gens[0])))
    seen = {identity}
    todo = deque([identity])
    while todo:
        p = todo.popleft()
        for g in gens:
            q = tuple(g[a] for a in p)
            if q not in seen:
                seen.add(q)
                todo.append(q)
    return len(seen)


def edge_orbit_certificate(words, gens):
    edges = {(a, b) for g in gens for a, b in enumerate(g) if a < b}
    parent = {e: e for e in edges}

    def find(e):
        while parent[e] != e:
            parent[e] = parent[parent[e]]
            e = parent[e]
        return e

    def join(e, a, b):
        f = (min(a, b), max(a, b))
        if f in edges:
            parent[find(f)] = find(e)

    # Use only words of length 1 or 2 in the generators, and only record
    # images which are again adjacent extension pairs.
    for e in sorted(edges):
        a, b = e
        for g in gens:
            c, d = g[a], g[b]
            join(e, c, d)
            for h in gens:
                join(e, h[c], h[d])
    assert len({find(e) for e in edges}) == 1

    # Confirm every incomparable physical pair actually occurs as an edge.
    pairs = set()
    for a, b in edges:
        u, v = words[a], words[b]
        diff = [i for i in range(len(u)) if u[i] != v[i]]
        assert len(diff) == 2 and diff[1] == diff[0] + 1
        i, j = diff
        assert u[i] == v[j] and u[j] == v[i]
        pairs.add(tuple(sorted((u[i], u[j]))))
    n = len(words[0])
    assert pairs == {(i, j) for i in range(1, n + 1) for j in range(i + 2, n + 1)}
    return len(edges), len(pairs)


def connected_suffix_certificate(words):
    n = len(words[0])
    counts = {}
    for w in words:
        counts[w[-2:]] = counts.get(w[-2:], 0) + 1
    connected = []
    for pair in counts:
        rest = sorted(set(range(1, n + 1)) - set(pair))
        if all(b == a + 1 for a, b in zip(rest, rest[1:])):
            connected.append(pair)
    assert connected == [(1, 2)]
    assert counts[(1, 2)] == len(extensions(n - 2))
    return len(counts), counts[(1, 2)]


def count_and_transpositions(n):
    req = prerequisites(n)
    full = (1 << n) - 1

    @lru_cache(None)
    def count(used):
        if used == full:
            return 1
        return sum(count(used | (1 << i)) for i in minima(n, req, used))

    if n < 3:
        return count(0), None, ()
    contributions = []
    for p in minima(n, req, 0):
        for q, r in combinations(minima(n, req, 1 << p), 2):
            used = (1 << p) | (1 << q) | (1 << r)
            contributions.append((p + 1, q + 1, r + 1, count(used)))
    return count(0), sum(c[-1] for c in contributions), tuple(contributions)


def main():
    words4 = extensions(4)
    assert words4 == (
        (1, 3, 2, 4), (1, 3, 4, 2), (3, 1, 2, 4), (3, 1, 4, 2), (3, 4, 1, 2)
    )
    g4 = generators(words4)
    assert g4[1] == (0, 1, 2, 4, 3)
    assert group_order(g4) == factorial(5)
    print("n=4: 5 extensions; t2 is the specified edge transposition; group order 120.")

    for n in (4, 6, 8):
        words = extensions(n)
        gens = generators(words)
        edges, pairs = edge_orbit_certificate(words, gens)
        suffixes, exceptional = connected_suffix_certificate(words)
        # Direct transposition-count comparison with the ideal recursion.
        total, t2_count, _ = count_and_transpositions(n)
        assert total == len(words)
        assert t2_count == sum(i < j for i, j in enumerate(gens[1]))
        print(f"n={n}: {len(words)} extensions; {edges} adjacent edges in one certified"
              f" orbit; {pairs} physical pairs; {suffixes} suffixes, unique"
              f" connected-prefix fiber of size {exceptional}.")

    counts = []
    checked = 0
    for n in range(21):
        count, t2_count, contributions = count_and_transpositions(n)
        counts.append(count)
        if n >= 3:
            assert count >= 2 * counts[n - 1]
        if n >= 3 and n % 2 == 1:
            assert count % 2 == 0
        if n % 2 == 0:
            assert count % 2 == 1
            if n >= 2:
                assert count == sum(
                    comb(n - 1, j - 1) * counts[j - 1] * counts[n - j]
                    for j in range(2, n + 1, 2)
                )
        if n >= 4 and n % 2 == 0:
            assert t2_count % 2 == 1
            odd_triples = [(p, q, r) for p, q, r, c in contributions if c % 2]
            assert odd_triples == [(n - 1, n - 3, n)]
            assert [c for p, q, r, c in contributions if c % 2] == [
                (n - 3) * counts[n - 4]
            ]
            checked += len(contributions)

    print("Exact fence counts E_0,...,E_20: " + ", ".join(map(str, counts)))
    print(f"Exact t2 parity classification: {checked} triples across even n=4,...,20;"
          " sole odd triple at each size as predicted.")
    print("PASS (finite exact regressions only).")


if __name__ == "__main__":
    main()
