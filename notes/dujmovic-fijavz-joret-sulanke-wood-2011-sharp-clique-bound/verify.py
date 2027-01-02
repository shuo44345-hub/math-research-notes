#!/usr/bin/env python3
"""Exact supplementary checks for the surface-clique note (stdlib only)."""
from math import comb, isqrt


def check_graphs():
    graphs = matching_cases = stars = 0
    for r in range(7):
        edges = [(u, v) for u in range(r) for v in range(u + 1, r)]
        pair_masks = [(1 << u) | (1 << v) for u, v in edges]
        # For each vertex subset, store the mask of all edges it contains.
        contained = [sum(1 << k for k, pair in enumerate(pair_masks)
                         if subset & pair == pair)
                     for subset in range(1 << r)]
        for graph in range(1 << len(edges)):
            e = graph.bit_count()
            indep = sum(not (graph & mask) for mask in contained)
            assert indep * (1 << (e + 1)) <= (1 << r) * ((1 << e) + 1)
            graphs += 1
            if not e:
                continue
            deg = [0] * r
            used = nu = 0
            for k, (u, v) in enumerate(edges):
                if graph >> k & 1:
                    deg[u] += 1
                    deg[v] += 1
                    pair = pair_masks[k]
                    if not (pair & used):
                        used |= pair
                        nu += 1
            delta = max(deg)
            assert all(not (graph >> k & 1) or used & pair
                       for k, pair in enumerate(pair_masks))
            assert e <= nu * (2 * delta - 1)
            assert indep * 4**nu <= (1 << r) * 3**nu
            matching_cases += 1
        if r:
            for e in range(r):
                # A star with e leaves and r-e-1 isolated vertices.
                graph = sum(1 << edges.index((0, v)) for v in range(1, e + 1))
                indep = sum(not (graph & mask) for mask in contained)
                assert indep * (1 << (e + 1)) == (1 << r) * ((1 << e) + 1)
                stars += 1
    return graphs, matching_cases, stars


def check_embedding_arithmetic():
    examples = 0
    for k in range(1, 101):
        for residue in (2, 5):
            t = 12 * k + residue
            assert 1 <= t - 6 and (t - 3) * (t - 4) % 12 == 2
            g = ((t - 3) * (t - 4) - 2) // 12
            chi = 2 - 2 * g
            assert 3 * (t - chi) == comb(t, 2) - 1
            w = t - 1
            assert comb(w, 2) <= 3 * (w - chi)
            assert comb(t, 2) > 3 * (t - chi)
            # Exact floor of the complete-graph embedding formula.
            assert (2*w - 7)**2 <= 49 - 24*chi < (2*w - 5)**2
            assert comb(w+1, 2) - 3*(w+1) + 3*chi == 1
            cliques = 2**t - 2**(t-2)
            assert 2 * cliques == 3 * 2**w
            examples += 1
    return examples


def check_bound_arithmetic():
    params = budgets = cases = 0
    for w in (1024, 1025, 1088, 1089, 2047, 2048, 2500, 4095,
              4096, 8192, 10_000, 65_536, 1_000_000):
        L = isqrt(w)
        den = w - L - 6
        assert 2 * den >= w
        # log2(4/3)>1/3, checked once by 4^3>2*3^3.
        assert 4**3 > 2*3**3
        assert w - 2 > 3*(6*L+2)
        assert 64*(w-2)**2 >= w*(6*L+2)**2
        # Every integer chi with the Heawood-number relation corresponds
        # to an integer D in this range congruent to the base deficit mod 3.
        base = comb(w+1, 2) - 3*(w+1)
        # Check budget endpoints and middle, plus all budgets for small w.
        ds = range(1, w-2) if w <= 10_000 else (1, 2, 3, w//2, w-5, w-4, w-3)
        for D in ds:
            if (D-base) % 3:
                continue
            chi = (D-base)//3
            assert (2*w-7)**2 <= 49-24*chi < (2*w-5)**2
            assert comb(w, 2) - 3*w + 3*chi <= 0
            assert -6*chi < w*w-5*w-6
            assert 22-13*chi < 3*w*w
            assert (-6*chi)//den <= w+2*(L+1)
            budgets += 1
            # Larger remainders: endpoints, and all j for modest L.
            js = range(2, 2*(L+1)+1) if L <= 100 else (2, 3, L+1, 2*(L+1))
            for j in js:
                r = w+j
                deficit = comb(r, 2)-3*r+3*chi
                assert 2*(deficit-D) == (j-1)*(2*w+j-6)
                assert deficit >= (j-1)*(w-2)
                assert r-1-(w-L) <= 3*L+1
                cases += 1
        params += 1
    return params, budgets, cases


if __name__ == "__main__":
    graphs, matches, stars = check_graphs()
    examples = check_embedding_arithmetic()
    params, budgets, cases = check_bound_arithmetic()
    print("All exact checks passed.")
    print(f"Labelled graphs through 6 vertices: {graphs}")
    print(f"Nonempty graphs checked for matching bound: {matches}")
    print(f"Star equality checks (with isolates): {stars}")
    print(f"Near-complete orientable embedding arithmetic: {examples}")
    print(f"Selected Heawood-number values: {params}")
    print(f"Euler-deficit budget checks: {budgets}")
    print(f"Larger-remainder arithmetic checks: {cases}")
    print("Finite tests supplement, not replace, the all-parameter proofs.")
