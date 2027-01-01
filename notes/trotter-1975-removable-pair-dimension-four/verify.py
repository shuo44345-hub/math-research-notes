#!/usr/bin/env python3
"""Finite consistency checks for the dimension-four removable-pair note.

No external dependencies. This is not a search of all posets and does not
prove or reclassify the Kelly catalogue.
"""
from collections import Counter
from itertools import combinations, product


def closure(vertices, edges):
    """Strict transitive closure; reject a cycle."""
    vertices = tuple(vertices)
    relation = set(edges)
    for z in vertices:
        for x in vertices:
            if (x, z) in relation:
                for y in vertices:
                    if (z, y) in relation:
                        relation.add((x, y))
    assert all((x, x) not in relation for x in vertices)
    return frozenset(relation)


def extrema(vertices, relation):
    lower = {y for x, y in relation}
    upper = {x for x, y in relation}
    return set(vertices) - lower, set(vertices) - upper


def internal(vertices, relation):
    a, b = extrema(vertices, relation)
    return set(vertices) - a - b


def dual(relation):
    return frozenset((y, x) for x, y in relation)


def incomparable(x, y, relation):
    return x != y and (x, y) not in relation and (y, x) not in relation


def delete(vertices, relation, *drop):
    keep = set(vertices) - set(drop)
    return tuple(v for v in vertices if v in keep), frozenset(
        (x, y) for x, y in relation if x in keep and y in keep
    )


def family(name, s):
    """Cover relations from Kelly's Fig. 1, using zero-based list indices."""
    ma = s + (2 if name in "EFHI" else 3)
    mb = s + (2 if name == "F" else 3)
    a = [f"a{i+1}" for i in range(ma)]
    b = [f"b{i+1}" for i in range(mb)]
    extra = {
        "A": "", "E": "cd", "F": "cde", "G": "c",
        "H": "cd", "I": ("c", "d1", "d2"), "J": "cd",
    }[name]
    vertices = a + b + list(extra)
    edges = set()
    if name == "A":
        for i in range(ma):
            edges.update({(a[i], b[i]), (a[(i+1) % ma], b[i])})
    elif name in "EFI":
        for i in range(ma):
            edges.add((a[i], b[i]))
            if i + 1 < mb:
                edges.add((a[i], b[i+1]))
        if name == "E":
            edges.update((v, "d") for v in b[1:-1])
            edges.add(("c", "d"))
        elif name == "F":
            edges.update(("c", v) for v in a[:-1])
            edges.update((v, "e") for v in b[1:])
            edges.update({("c", "d"), ("d", "e")})
        else:
            edges.update({("c", "d1"), ("c", "d2"),
                          (b[0], "d1"), (b[-1], "d2")})
            for v in b[1:-1]:
                edges.update({(v, "d1"), (v, "d2")})
    else:
        edges.update(zip(a, a[1:]))
        edges.update(zip(b, b[1:]))
        # G,J: a_i < b_(i+1), b_i < a_(i+2).
        # H: the offsets are interchanged.
        off_ab, off_ba = (2, 1) if name == "H" else (1, 2)
        for i in range(len(a)):
            if i + off_ab < len(b):
                edges.add((a[i], b[i + off_ab]))
        for i in range(len(b)):
            if i + off_ba < len(a):
                edges.add((b[i], a[i + off_ba]))
        if name == "G":
            edges.update({(a[0], "c"), ("c", b[-1])})
        elif name == "H":
            edges.update({(b[0], "c"), ("d", b[-1])})
        else:
            edges.update({(a[0], "d"), ("c", "d"), ("c", b[-1])})
    return tuple(vertices), closure(vertices, edges)


def profile(vertices, relation):
    a, _ = extrema(vertices, relation)
    return Counter(
        sum((u, w) in relation for u in a) >= 2
        for w in internal(vertices, relation)
    )


def check_families():
    excluded = 0
    retained = 0
    for s in range(13):
        witnesses = {
            "A": ("a1", "b2"),
            "E": ("c", "b1"),
            "F": (f"a{s+2}", "b1"),
            "H": ("d", f"a{s+2}"),
            "J": ("c", f"a{s+3}"),
        }
        for name, (x, y) in witnesses.items():
            v, r = family(name, s)
            for relation, a, b in ((r, x, y), (dual(r), y, x)):
                mi, ma = extrema(v, relation)
                assert a in mi and b in ma
                assert incomparable(a, b, relation)
                excluded += 1
        for name in "GI":
            v, r = family(name, s)
            mi, ma = extrema(v, r)
            assert all((a, b) in r for a in mi for b in ma)
            if name == "G":
                m = s + 3
                assert len(v) == 2 * m + 1
                assert mi == {"a1", "b1"}
                assert ma == {f"a{m}", f"b{m}"}
                chains = [[f"{p}{i+1}" for i in range(m)] for p in "ab"]
                chains.append(["c"])
                assert {x for chain in chains for x in chain} == set(v)
                assert all((x, y) in r for chain in chains
                           for x, y in combinations(chain, 2))
            else:
                assert len(v) == 2 * s + 8
                assert mi == {f"a{i+1}" for i in range(s+2)} | {"c"}
                assert ma == {"d1", "d2"}
                assert internal(v, r) == {f"b{i+1}" for i in range(s+3)}
                assert {a for a in mi if (a, "b1") in r} == {"a1"}
                assert {a for a in mi if (a, "b2") in r} == {"a1", "a2"}
                assert set(profile(v, r)) == {False, True}
            retained += 1
    return excluded, retained


def insertions(vertices, relation):
    """All admissible nonextremal insertions of a point z in a small card."""
    for states in product((-1, 0, 1), repeat=len(vertices)):
        lower = {v for v, s in zip(vertices, states) if s == -1}
        upper = {v for v, s in zip(vertices, states) if s == 1}
        if not lower or not upper:
            continue
        if any(y in lower and x not in lower for x, y in relation):
            continue
        if any(x in upper and y not in upper for x, y in relation):
            continue
        if any((x, y) not in relation for x in lower for y in upper):
            continue
        new = tuple(vertices) + ("z",)
        rr = relation | {(x, "z") for x in lower} | {("z", y) for y in upper}
        assert closure(new, rr) == rr
        yield new, rr


def check_cards():
    counts = {}
    for name, s in (("G", 1), ("I", 0), ("I", 1)):
        v, r = family(name, s)
        count = 0
        for vv, rr in insertions(v, r):
            mi, ma = extrema(vv, rr)
            assert (mi, ma) == extrema(v, r)
            w = internal(vv, rr)
            assert "z" in w
            original = profile(vv, rr)
            signatures = set()
            for x in sorted(w):
                card, rel = delete(vv, rr, x)
                assert extrema(card, rel) == (mi, ma)
                assert internal(card, rel) == w - {x}
                indicator = sum((a, x) in rr for a in mi) >= 2
                actual = profile(card, rel)
                expect = original.copy()
                expect[indicator] -= 1
                assert actual == +expect
                signatures.add(tuple(actual[k] for k in (False, True)))
            # The profiles are not identical across interior cards:
            # G1 and I_s each contain internal points with both indicators.
            assert len(signatures) == 2
            count += 1
        counts[f"{name}{s}"] = count
    return counts


def standard(d):
    a = [f"a{i+1}" for i in range(d)]
    b = [f"b{i+1}" for i in range(d)]
    edges = frozenset((a[i], b[j]) for i in range(d)
                      for j in range(d) if i != j)
    return tuple(a+b), edges


def check_standard():
    v, r = standard(4)
    assert incomparable("a1", "b1", r)
    vv, rr = delete(v, r, "a1", "b1")
    # Relabel the remaining pairs to identify the actual induced card as S3.
    rename = {f"{p}{i}": f"{p}{i-1}" for p in "ab" for i in range(2, 5)}
    assert tuple(rename[x] for x in vv) == standard(3)[0]
    assert frozenset((rename[x], rename[y]) for x, y in rr) == standard(3)[1]
    # The following standard d linear extensions realize S_d.
    for d in (3, 4):
        v, r = standard(d)
        order_sets = []
        for i in range(1, d+1):
            order = [f"a{j}" for j in range(1, d+1) if i != j]
            order += [f"b{i}", f"a{i}"]
            order += [f"b{j}" for j in range(1, d+1) if i != j]
            rel = set(combinations(order, 2))
            assert r <= rel
            assert sum((f"b{j}", f"a{j}") in rel for j in range(1, d+1)) == 1
            order_sets.append(rel)
        assert set.intersection(*order_sets) == r
    return 2


if __name__ == "__main__":
    bad, good = check_families()
    ins = check_cards()
    standards = check_standard()
    print("Excluded-family extremal witnesses (including duals):", bad)
    print("Retained-family structural regressions:", good)
    print("Admissible nonextremal insertion cases:", ins)
    print("Standard-example realizer/deletion checks:", standards)
    print("PASS. Finite consistency checks; the classification and theorem are mathematical inputs/results.")
