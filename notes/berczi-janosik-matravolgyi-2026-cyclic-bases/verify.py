#!/usr/bin/env python3
"""Exact finite regression for prescribed cyclic base orderings.

The set-partition checks use integer counts. The rank-three checks use exact
determinants modulo primes. The general matroid proofs are in README.md.
"""
from functools import lru_cache
from itertools import combinations, permutations, product
from random import Random


def cyclic_pairs(blocks):
    return zip(blocks, blocks[1:] + blocks[:1])


def make_hierarchy(elements, rng):
    levels = [[frozenset(elements)]]
    while any(len(s) > 1 for s in levels[-1]):
        nxt = []
        for s in levels[-1]:
            perm = sorted(s)
            if len(perm) == 1:
                nxt.append(s)  # unary padding
                continue
            rng.shuffle(perm)
            parts = rng.randint(2, min(4, len(perm)))
            cuts = sorted(rng.sample(range(1, len(perm)), parts - 1))
            cuts = [0] + cuts + [len(perm)]
            nxt.extend(frozenset(perm[a:b]) for a, b in zip(cuts, cuts[1:]))
        levels.append(nxt)
    return levels


def bottom_up_pair(a, b, levels):
    left, right = set(a), set(b)
    match = {}
    for level in reversed(levels):
        for node in level:
            for x, y in zip(sorted(left & node), sorted(right & node)):
                match[x] = y
                left.remove(x)
                right.remove(y)
    assert not left and not right
    assert set(match) == set(a) and set(match.values()) == set(b)
    return match


def age_order(blocks, levels):
    E = set().union(*map(set, blocks))
    k, r = len(blocks), len(blocks[0])
    assert len(E) == k*r and all(len(b) == r for b in blocks)
    assert levels[0] == [frozenset(E)]
    assert all(len(s) == 1 for s in levels[-1])
    cats = []
    for d, level in enumerate(levels):
        assert set().union(*level) == E and sum(map(len, level)) == len(E)
        if d:
            for node in level:
                assert sum(node <= p for p in levels[d-1]) == 1
        cats.append({e: i for i, node in enumerate(level) for e in node})
    F = {}
    for a, b in cyclic_pairs(blocks):
        f = bottom_up_pair(a, b, levels)
        F.update(f)
        for level in levels:
            for node in level:
                q1 = len(set(a) & node)
                q2 = len(set(b) & node)
                internal = sum(x in node and f[x] in node for x in a)
                assert internal == min(q1, q2)
    inv = {y: x for x, y in F.items()}
    assert len(F) == len(inv) == len(E)
    assert set(inv) == E

    # A finite cycle has length at most |E|. The integer |E|+1
    # represents infinity; finite ages are at most |E|-1.
    inf = len(E)+1
    ages = {}
    for e in E:
        key = []
        for c in cats:
            x = e
            age = 0
            while True:
                y = inv[x]
                if c[y] != c[e]:
                    break
                if y == e:
                    age = inf
                    break
                age += 1
                x = y
                assert age < len(E)
            key.append((age, c[e]))
        ages[e] = tuple(key)
    for e in E:
        for d, c in enumerate(cats):
            age = ages[e][d][0]
            expected = (inf if age == inf else age+1) if c[F[e]] == c[e] else 0
            assert ages[F[e]][d][0] == expected
    # Category at the final level distinguishes all elements.
    assert len(set(ages.values())) == len(E)
    ordered = [tuple(sorted(b, key=ages.__getitem__)) for b in blocks]
    rev = [tuple(reversed(b)) for b in ordered]
    nodes = [s for lv in levels for s in lv]
    maxcap = [max(len(set(b)&s) for b in blocks) for s in nodes]
    dualcap = [len(s)-min(len(set(b)&s) for b in blocks) for s in nodes]
    assert maxcap[0] == r and dualcap[0] == (k-1)*r
    comparisons = 0
    for ai, (a, b) in enumerate(cyclic_pairs(ordered)):
        a_set, b_set = set(a), set(b)
        pos = {v: j for j, v in enumerate(b)}
        for h, node in enumerate(nodes):
            q1, q2 = len(a_set & node), len(b_set & node)
            U = {x for x in a if x in node and F[x] in node}
            images = {F[x] for x in U}
            for j, e in enumerate(a):
                if e in U:
                    for x in a[:j]:
                        if x not in U:
                            assert pos[F[x]] < pos[F[e]]
                            comparisons += 1
            for j in range(r+1):
                p, pnext = len(set(a[:j]) & node), len(set(b[:j]) & node)
                assert len(set(b[:j]) & images) <= len(set(a[:j]) & U)
                assert pnext-p <= q2-min(q1, q2)
                w = set(a[j:] + b[:j])
                assert len(w) == r
                assert len(w & node) <= max(q1, q2) <= maxcap[h]
                ra, rb = rev[ai], rev[(ai+1)%k]
                wrev = set(ra[j:]+rb[:j])
                assert len(wrev) == r
                assert len(wrev & node) >= min(q1, q2)
                assert len((E-wrev) & node) <= dualcap[h]
    return comparisons, sum(1 for key in ages.values() if any(x[0] == inf for x in key[1:]))


def explicit_parallel_family(r):
    k = r+1
    # Element (class j, omitted-class block label i), with i != j.
    ids = {(j, i): idx for idx, (j, i) in
           enumerate((j, i) for j in range(k) for i in range(k) if j != i)}
    blocks = [tuple(ids[j, i] for j in range(k) if j != i) for i in range(k)]
    E = frozenset(ids.values())
    classes = [frozenset(ids[j, i] for i in range(k) if j != i) for j in range(k)]
    levels = [[E], classes, [frozenset([e]) for e in sorted(E)]]
    assert len(E) == r*k
    return blocks, levels


@lru_cache(None)
def points(p):
    return tuple(v for v in product(range(p), repeat=3)
                 if any(v) and next(x for x in v if x) == 1)


@lru_cache(None)
def indep_cached(p, pts):
    (a,b,c), (d,e,f), (g,h,i) = pts
    return (a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)) % p != 0


def indep(p, pts):
    assert len(pts) == 3
    return indep_cached(p, tuple(sorted(pts)))


@lru_cache(None)
def bases(p):
    return tuple(t for t in combinations(points(p),3) if indep(p,t))


def swap_legal(p, A, ai, b):
    return indep(p, tuple(A[j] for j in range(3) if j != ai) + (b,))


def first_legal(p, A, B, a, b):
    return swap_legal(p, A, a, B[b])


def last_relation(p, A, B, a, b):
    assert first_legal(p,A,B,a,b)
    rows = tuple(x for x in range(3) if x != a)
    cols = tuple(y for y in range(3) if y != b)
    rel = tuple(tuple(swap_legal(p,B,y,A[x]) for y in cols) for x in rows)
    assert all(any(row) for row in rel)
    assert all(any(rel[i][j] for i in (0,1)) for j in (0,1))
    # Cross-check the geometric rigidity test directly by determinants.
    if sum(map(sum,rel)) == 2:
        assert all(sum(row) == 1 for row in rel)
    return rows,cols,rel


def symmetric_nonrigid(p,A,B):
    witness = None
    for a,b in product(range(3),repeat=2):
        if first_legal(p,A,B,a,b) and first_legal(p,B,A,b,a):
            _,_,rel = last_relation(p,A,B,a,b)
            if sum(map(sum,rel)) >= 3:
                witness = (a,b)
                break
    return witness


def rank_three_order(p, bs):
    k = len(bs)
    if all(set(b) == set(bs[0]) for b in bs):
        return [tuple(sorted(b)) for b in bs], "same-classes"
    rot = next(i for i in range(k) if set(bs[i]) != set(bs[(i+1)%k]))
    bs = bs[rot:] + bs[:rot]
    a,b = symmetric_nonrigid(p,bs[0],bs[1])
    fs = [a,b]
    # The symmetric exchange has a direct return edge.
    assert first_legal(p,bs[1],bs[0],b,a)
    # Insert each successive block on that return route. The direct
    # return edge persists for the last block reached.
    for i in range(2,k):
        candidates = [c for c in range(3)
                      if first_legal(p,bs[i-1],bs[i],fs[-1],c)
                      and first_legal(p,bs[i],bs[0],c,fs[0])]
        assert candidates
        fs.append(min(candidates))
    assert all(first_legal(p,bs[i],bs[(i+1)%k],fs[i],fs[(i+1)%k])
               for i in range(k))
    # Each remaining set has two actual local element indices.
    states = [tuple(x for x in range(3) if x != f) for f in fs]
    rels = []
    maps = []
    for i in range(k):
        rows,cols,rel = last_relation(p,bs[i],bs[(i+1)%k],fs[i],fs[(i+1)%k])
        assert rows == states[i] and cols == states[(i+1)%k]
        bij = next(perm for perm in permutations(range(2))
                   if all(rel[x][perm[x]] for x in range(2)))
        rels.append(rel)
        maps.append(bij)
    assert sum(map(sum,rels[0])) >= 3
    def return_state(start, extra=None):
        cur = start
        for i in range(k):
            cur = extra if i == 0 and extra is not None else maps[i][cur]
        return cur
    if return_state(0) == 0:
        start,extra,status = 0,None,"matching"
    else:
        assert return_state(1) == 0
        start,extra = next((x,y) for x,y in product(range(2),repeat=2)
                           if rels[0][x][y] and y != maps[0][x])
        assert return_state(start,extra) == start
        status = "extra-edge"
    cur = start
    seq = []
    for i in range(k):
        seq.append(states[i][cur])
        nxt = extra if i == 0 and extra is not None else maps[i][cur]
        assert rels[i][cur][nxt]
        cur = nxt
    assert cur == start
    ordered = []
    for i in range(k):
        fi,li = fs[i],seq[i]
        assert fi != li
        mid, = set(range(3)) - {fi,li}
        ordered.append(tuple(bs[i][j] for j in (fi,mid,li)))
    if rot:
        ordered = ordered[-rot:] + ordered[:-rot]
    return ordered,status


def check_rank_three(p,bs):
    for b in bs:
        assert indep(p,b)
    out, status = rank_three_order(p,bs)
    assert [set(b) for b in out] == [set(b) for b in bs]
    for a,b in cyclic_pairs(out):
        for j in range(4):
            assert indep(p,a[j:]+b[:j])
    return status


def main():
    rng = Random(20270101)
    lam_count, comp_count, inf_count = 0,0,0
    for r in range(2,13):
        for k in range(2,9):
            elements = list(range(r*k))
            rng.shuffle(elements)
            blocks = [tuple(elements[i*r:(i+1)*r]) for i in range(k)]
            levels = make_hierarchy(elements,rng)
            n,inn = age_order(blocks,levels)
            comp_count += n
            inf_count += inn
            lam_count += 1
    for r in range(3,13):
        blocks,levels = explicit_parallel_family(r)
        n,inn = age_order(blocks,levels)
        comp_count += n
        inf_count += inn
        lam_count += 1
    # A hierarchy with equal counts in every class and block creates
    # permanent category cycles, exercising the infinite-age comparison.
    r,k = 8,7
    blocks = [tuple(range(i*r,(i+1)*r)) for i in range(k)]
    cols = [frozenset(i*r+j for i in range(k)) for j in range(r)]
    E = frozenset(range(r*k))
    levels = [[E],cols,[frozenset([v]) for v in sorted(E)]]
    n,inn=age_order(blocks,levels)
    assert inn == r*k
    lam_count += 1
    comp_count += n
    inf_count += inn
    print(f"laminar and dual-laminar: {lam_count} hierarchies, "
          f"{comp_count} persistent/nonpersistent comparisons, "
          f"{inf_count} elements with non-root infinite age")
    census = [0,0,0]
    for p in (2,3):
        bs = bases(p)
        local = [0,0,0]
        for A,B in product(bs,repeat=2):
            t = len(set(A)&set(B))
            if t == 3:
                continue
            assert symmetric_nonrigid(p,A,B) is not None
            local[t] += 1
        for t in range(3):
            census[t] += local[t]
        print(f"rank-three pair lemma over F_{p}: {len(bs)} bases; "
              f"ordered differing pairs with 0,1,2 common classes = {local}")
    status = {"same-classes":0,"matching":0,"extra-edge":0}
    for p in (2,3,5):
        bs = bases(p)
        for k in range(2,10):
            for j in range(120):
                if j == 0:
                    seq = [rng.choice(bs)]*k
                else:
                    seq = [rng.choice(bs) for _ in range(k)]
                # Give each block an independent representation order;
                # equal projective points in different blocks are distinct
                # matroid elements parallel to one another.
                randomized = []
                for b in seq:
                    b = list(b)
                    rng.shuffle(b)
                    randomized.append(tuple(b))
                status[check_rank_three(p,randomized)] += 1
    assert all(status.values())
    print(f"rank-three cyclic-list regressions: {sum(status.values())}; "
          f"same classes {status['same-classes']}, matching {status['matching']}, "
          f"extra-edge {status['extra-edge']}")
    print("PASS: exact finite regressions; universal statements depend on the proofs in README.md.")


if __name__ == "__main__":
    main()
