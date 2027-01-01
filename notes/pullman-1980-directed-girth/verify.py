"""Finite exact regression tests for the Pullman directed-girth note.

These tests check the stated identities on small examples and the rational
arithmetic of the degree-five bound. They do not prove the general theorem.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod


def graph_data(n, arcs):
    incoming = [[] for _ in range(n)]
    outgoing = [[] for _ in range(n)]
    for j, (u, v) in enumerate(arcs):
        outgoing[u].append(j)
        incoming[v].append(j)
    out = [len(s) for s in outgoing]
    inc = [len(s) for s in incoming]
    return incoming, outgoing, out, inc


def cycles(n, arcs):
    """Every directed simple cycle once, rooted at its least vertex."""
    neighbors = [[] for _ in range(n)]
    for u, v in arcs:
        neighbors[u].append(v)
    ans = []

    def extend(s, path):
        for v in neighbors[path[-1]]:
            if v == s:
                if len(path) >= 2:
                    ans.append(tuple(path))
            elif v > s and v not in path:
                extend(s, path + [v])

    for s in range(n):
        extend(s, [s])
    assert len(ans) == len(set(ans))
    return ans


def local_options(ins, outs):
    if len(ins) <= len(outs):
        return [tuple(zip(ins, image)) for image in permutations(outs, len(ins))]
    return [tuple(zip(image, outs)) for image in permutations(ins, len(outs))]


def cycle_events(arcs, cs, m):
    arc_id = {a: j for j, a in enumerate(arcs)}
    events = []
    for c in cs:
        ell = len(c)
        pairs = tuple(
            (arc_id[c[i-1], c[i]], arc_id[c[i], c[(i+1) % ell]])
            for i in range(ell)
        )
        for i, x in enumerate(c):
            required = tuple(pair for j, pair in enumerate(pairs) if j != i)
            p = prod((F(1, m[v]) for v in c if v != x), start=F(1))
            events.append((required, p))
    return events


def check_components(n, arcs, succ, out, inc):
    """Read arc-components independently and test their vertex simplicity."""
    pred = {f: e for e, f in succ.items()}
    assert len(pred) == len(succ)
    for e, f in succ.items():
        assert arcs[e][1] == arcs[f][0]

    starts = [0] * n
    ends = [0] * n
    unused = set(range(len(arcs)))
    good = True
    for e, (u, v) in enumerate(arcs):
        if e in pred:
            continue
        starts[u] += 1
        path = [e]
        while path[-1] in succ:
            nxt = succ[path[-1]]
            assert nxt not in path
            path.append(nxt)
        assert set(path) <= unused
        unused.difference_update(path)
        verts = [arcs[path[0]][0]] + [arcs[j][1] for j in path]
        ends[verts[-1]] += 1
        if len(verts) != len(set(verts)):
            good = False

    # Arc-components left over have a predecessor and successor at each arc.
    while unused:
        good = False
        e = min(unused)
        cur = e
        path = []
        while cur not in path:
            assert cur in unused and cur in succ and cur in pred
            path.append(cur)
            cur = succ[cur]
        assert cur == e
        unused.difference_update(path)

    assert starts == [max(a-b, 0) for a, b in zip(out, inc)]
    assert ends == [max(b-a, 0) for a, b in zip(out, inc)]
    assert sum(starts) == sum(ends) == sum(abs(a-b) for a, b in zip(out, inc))//2
    return good


def check_weights(cs, n, out, inc, m):
    if not cs:
        return 0
    # All graphs tested here have no excess-zero vertices.
    rho2 = max(F(min(a, b), max(a, b)) for a, b in zip(out, inc) if a and b)
    M = max(max(a, b) for a, b in zip(out, inc) if a and b)
    assert 0 < rho2 < 1
    t = F(11, 10)
    sums = defaultdict(lambda: [F(0)] * 4)
    for c in cs:
        ell = len(c)
        w = prod((F(1, m[v]) for v in c), start=F(1))
        fw = prod((F(1, out[v]) for v in c), start=F(1))
        rw = prod((F(1, inc[v]) for v in c), start=F(1))
        assert w*w <= rho2**ell * fw * rw
        event_weight = sum(m[x] for x in c) * w * t**ell
        for v in c:
            z = sums[v, ell]
            z[0] += w
            z[1] += fw
            z[2] += rw
            z[3] += event_weight
    for (v, ell), (weight, fw, rw, event_weight) in sums.items():
        assert 0 <= v < n
        assert fw <= 1 and rw <= 1
        assert weight*weight <= rho2**ell * fw * rw <= rho2**ell
        # Per-length distinguished-event bound in (10), squared to avoid
        # square roots, before summing the length series and imposing q < 1.
        assert event_weight**2 <= (M*ell)**2 * t**(2*ell) * rho2**ell
    return len(sums)


def regression_graph(n, arcs):
    ins, outs, out, inc = graph_data(n, arcs)
    if any(a == b for a, b in zip(out, inc)):
        return None
    m = [max(a, b) for a, b in zip(out, inc)]
    cs = cycles(n, arcs)
    events = cycle_events(arcs, cs, m)

    # Check the probability of a fixed pair in each local uniform injection.
    options = [local_options(a, b) for a, b in zip(ins, outs)]
    local_pairs = 0
    for v in range(n):
        for e in ins[v]:
            for f in outs[v]:
                count = sum((e, f) in opt for opt in options[v])
                assert F(count, len(options[v])) == F(1, m[v])
                local_pairs += 1

    event_counts = [0] * len(events)
    assignments = 0
    good_assignments = 0
    for selected in product(*options):
        succ = dict(pair for opt in selected for pair in opt)
        assert len(succ) == sum(min(a, b) for a, b in zip(out, inc))
        assignments += 1
        bad = False
        for j, (required, _) in enumerate(events):
            if all(succ.get(e) == f for e, f in required):
                event_counts[j] += 1
                bad = True
        good = check_components(n, arcs, succ, out, inc)
        assert good == (not bad)
        good_assignments += good
    assert assignments == prod(map(len, options))
    for j, (_, p) in enumerate(events):
        assert F(event_counts[j], assignments) == p

    anchored = check_weights(cs, n, out, inc, m)
    return (len(cs), len(events), local_pairs, assignments,
            good_assignments, anchored)


def run_graph_regressions():
    # All loopless digraphs on three labelled vertices, allowing opposite arcs.
    n = 3
    candidates = [(u, v) for u in range(n) for v in range(n) if u != v]
    cases = [(n, tuple(a for a, b in zip(candidates, bits) if b))
             for bits in product((0, 1), repeat=len(candidates))]
    # All oriented graphs on four labelled vertices, absent/forward/reverse.
    n = 4
    pairs = list(combinations(range(n), 2))
    for choices in product((0, 1, 2), repeat=len(pairs)):
        arcs = tuple((a, b) if c == 1 else (b, a)
                     for (a, b), c in zip(pairs, choices) if c)
        cases.append((n, arcs))

    # Two small five-vertex examples with a directed cycle and branching.
    cases.append((5, ((0, 1), (1, 2), (2, 0), (0, 3), (1, 3), (2, 4))))
    cases.append((5, ((0, 1), (1, 2), (2, 0), (3, 0), (1, 3), (4, 2),
                      (3, 4), (0, 4), (4, 1))))
    totals = [0] * 6
    eligible = 0
    for n, arcs in cases:
        values = regression_graph(n, arcs)
        if values is None:
            continue
        eligible += 1
        totals = [a+b for a, b in zip(totals, values)]
    assert totals[0] > 0 and totals[1] > 0 and totals[3] > totals[4] > 0
    print("Small digraphs/orientations:", len(cases), "; no-zero-excess:", eligible)
    print("Directed cycles:", totals[0], "; distinguished events:", totals[1])
    print("Local fixed-pair checks:", totals[2],
          "; complete matching assignments:", totals[3],
          "; simple-path assignments:", totals[4])
    print("Rooted length cycle-weight checks:", totals[5])


def tail(g, q):
    return q**g * (F(g)/(1-q) + q/(1-q)**2)


def arithmetic_regressions():
    checks = 0
    for g in (2, 5, 13, 70):
        for q in (F(1, 3), F(3, 4), F(83, 100), F(99, 100)):
            # Split the exact infinite tail into a finite prefix and a shifted
            # tail; this is a rational regression of the geometric formula.
            for stop in (g+1, g+5, g+20):
                assert tail(g, q) == sum((ell*q**ell for ell in range(g, stop)),
                                         start=F(0)) + tail(stop, q)
                checks += 1
    print("Exact geometric-tail identity checks:", checks)

    # Degree-five specialization: positive square comparisons and the exact
    # rational bound (19). The logarithm lower bound is proved in the note.
    t = F(101, 100)
    upper_q = F(83, 100)
    assert t*t * F(2, 3) < upper_q**2
    assert 83**10 < 16*100**9
    S = 4*tail(70, upper_q)
    coarse = 4*F(4, 25)**7*(F(7000, 17) + F(8300, 289))
    assert coarse == F(333709312, 70556640625)
    assert 202*333709312 == 67409281024 < 70556640625
    assert S < coarse < F(1, 202) == (t-1)/(2*t) < F(1, 2)
    print("Degree-five exact bound: g >= 70; coarse tail =", coarse, "< 1/202")
    print("PASS: finite exact regressions only; the general proofs are in README.md.")


if __name__ == "__main__":
    run_graph_regressions()
    arithmetic_regressions()
