"""Finite regressions for the proof; standard library only. No asymptotic extrapolation."""
from collections import defaultdict
from itertools import combinations, product
from math import comb
from random import Random


def tables(n):
    edges = list(combinations(range(n), 2))
    pos = {pair: i for i, pair in enumerate(edges)}
    triples = [
        (i, j, k, pos[i, j], pos[i, k], pos[j, k])
        for i, j, k in combinations(range(n), 3)
    ]
    return edges, triples


def lines(n, edges, triples, lengths):
    masks = [(1 << i) | (1 << j) for i, j in edges]
    for i, j, k, ij, ik, jk in triples:
        a, b, c = sorted((lengths[ij], lengths[ik], lengths[jk]))
        if a + b < c:
            return None
        if a + b == c:
            masks[ij] |= 1 << k
            masks[ik] |= 1 << j
            masks[jk] |= 1 << i
    return masks


def matrix(n, edges, lengths):
    d = [[0] * n for _ in range(n)]
    for (i, j), t in zip(edges, lengths):
        d[i][j] = d[j][i] = t
    return d


def rainbow(n, edges, lengths, orig):
    """Check every matching, cross-color exclusion and representative trace."""
    grouped = defaultdict(list)
    masks = dict(zip(edges, orig))
    dist = dict(zip(edges, lengths))
    for edge, col, mask in zip(edges, lengths, orig):
        grouped[col, mask].append(edge)
    for (col, _), gen in grouped.items():
        if len(gen) <= 1:
            continue
        end = [x for p in gen for x in p]
        assert len(set(end)) == len(end)
        for p, q in combinations(gen, 2):
            assert all(dist[tuple(sorted((x, y)))] != col for x in p for y in q)
        chosen = [p[0] for p in gen]
        A = sum(1 << x for x in chosen)
        for x, y in combinations(chosen, 2):
            assert masks[tuple(sorted((x, y)))] & A == (1 << x) | (1 << y)


def blocks(n, edges, lengths, orig):
    """Use a flood fill, then inspect line traces from the raw triangle equalities."""
    d = matrix(n, edges, lengths)
    unvisited = set(range(n))
    masks = []
    while unvisited:
        v = min(unvisited)
        todo = [v]
        comp = {v}
        unvisited.remove(v)
        while todo:
            z = todo.pop()
            add = {w for w in unvisited if d[z][w] == 1}
            comp.update(add)
            unvisited.difference_update(add)
            todo.extend(sorted(add))
        masks.append(sum(1 << a for a in comp))
    idx = {v: j for j, C in enumerate(masks) for v in range(n) if C & (1 << v)}
    cross = defaultdict(set)
    used = set()
    for ((x, y), value, line) in zip(edges, lengths, orig):
        i, j = idx[x], idx[y]
        if i == j:
            assert value in (1, 2)
            continue
        cross[tuple(sorted((i, j)))].add(value)
        assert line & masks[i] == 1 << x and line & masks[j] == 1 << y
        assert all((line & C) in (0, C) for k, C in enumerate(masks) if k not in (i, j))
        if min(masks[i].bit_count(), masks[j].bit_count()) >= 2:
            assert line not in used
            used.add(line)
    assert all(v in ({2}, {4}) for v in cross.values())
    sizes = [C.bit_count() for C in masks if C.bit_count() >= 2]
    assert len(used) == sum(a * b for a, b in combinations(sizes, 2))
    u = sum(sizes)
    if n >= 8 and n - u < n / 2 and max(sizes, default=0) < n / 4:
        assert 16 * len(used) > n * n


def exhaustive(n, palette, mode, relabel=None):
    ed, tr = tables(n)
    ok = 0
    for lengths in product(palette, repeat=len(ed)):
        ll = lines(n, ed, tr, lengths)
        if ll is None:
            continue
        ok += 1
        if mode == "rainbow":
            rainbow(n, ed, lengths, ll)
        elif mode == "blocks":
            blocks(n, ed, lengths, ll)
        elif mode == "inert":
            assert len(set(ll)) == len(ed)
        if relabel:
            alt = lines(n, ed, tr, tuple(relabel[x] for x in lengths))
            assert alt == ll
    return ok


def generated_blocks():
    # Choose unequal fibers, including singletons, and arbitrary binary quotients.
    rng = Random(428341)
    count = 0
    examples = [[2, 3, 4, 5], [1] * 12, [2] * 8, [15, 1, 1],
                [2, 1, 3, 1, 4, 1], [1] * 14 + [2, 3]]
    for _ in range(96):
        examples.append([rng.randrange(1, 8) for _ in range(rng.randrange(2, 10))])
    for sizes in examples:
        ids = [i for i, size in enumerate(sizes) for _ in range(size)]
        n = len(ids)
        ed, tr = tables(n)
        outer = {pair: rng.choice([2, 4]) for pair in combinations(range(len(sizes)), 2)}
        dist = []
        for x, y in ed:
            i, j = ids[x], ids[y]
            if i == j:
                # Keep the fiber unit-connected without forcing it to be a clique.
                dist.append(1 if y == x + 1 else rng.choice((1, 2)))
            else:
                dist.append(outer[i, j])
        ll = lines(n, ed, tr, dist)
        assert ll is not None
        blocks(n, ed, dist, ll)
        count += 1
    return count


def main():
    cases = [
        ("rainbow235", (2, 3, 5), "rainbow", None),
        ("doubling124", (1, 2, 4), "blocks", None),
        ("rainbow257_to123", (2, 5, 7), "rainbow", {2: 1, 5: 2, 7: 3}),
        ("single_double245", (2, 4, 5), "single", {2: 2, 4: 4, 5: 3}),
        ("single_double2510", (2, 5, 10), "single", {2: 3, 5: 2, 10: 4}),
        ("single_double234", (2, 3, 4), "single", {2: 2, 3: 3, 4: 4}),
        ("no_equality237", (2, 3, 7), "inert", None),
    ]
    for title, palette, mode, repl in cases:
        counts = [exhaustive(n, palette, mode, repl) for n in (3, 4, 5)]
        print(f"{title}: n=3,4,5 valid labeled metrics: {','.join(map(str, counts))}")
    print(f"unequal/singleton block constructions checked: {generated_blocks()}")
    print("PASS (finite checks of proof steps only)")


if __name__ == "__main__":
    main()
