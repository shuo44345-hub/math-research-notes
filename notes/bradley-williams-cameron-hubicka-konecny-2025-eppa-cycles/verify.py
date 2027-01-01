"""Exact local and arithmetic regression for the eventual cycle formula.

This checks ingredients of the proof, not EPPA witnesses.  The proof in
README.md establishes the required structural statements in arbitrary H.
"""
from itertools import combinations
from math import comb


assert comb(20, 3) == 1140 > 1081 == comb(47, 2)
assert comb(20, 2) > 4*23+3
for n in range(46, 1001):
    m = n // 2
    assert comb(m-3, 3) > comb(n, 2)
    assert comb(m-3, 2) > 4*m+3
    assert n*(n-6) > comb(n, 2)
    assert n*(n-3) > 12*n
    assert n*(n-3)//2 > n
    assert (n-7)*(n-13) > 4*n
print("Threshold: base m=23, 955 integer arithmetic checks for n=46..1000")


def adj(i, j, n):
    return (i-j) % n in (1, n-1)


def edges(s, n):
    return [(u, v) for u, v in combinations(s, 2) if adj(u, v, n)]


def independent_triple(s, n):
    return any(not edges(t, n) for t in combinations(s, 3))


def around(i, n):
    return {(i-1) % n, (i+1) % n}


def make_run(i, n):
    return frozenset((i+j) % n for j in range(4))


def distance(i, j, n):
    d = (i-j) % n
    return min(d, n-d)


def neigh_pair(w, n):
    return around(w, n)


orders = (46, 47, 48)
total_four = total_triple = total_pairs = total_targets = total_sources = 0
max_exceptional = 0
for n in orders:
    V = tuple(range(n))
    cycle_edges = {frozenset((i, (i+1) % n)) for i in V}
    assert len(cycle_edges) == n
    matching_sets = set()
    bad_share = bad_link = 0
    for e, f in combinations(cycle_edges, 2):
        s = e | f
        if len(s) == 3:
            bad_share += 1
        elif len(edges(s, n)) > 2:
            bad_link += 1
        else:
            assert len(edges(s, n)) == 2
            matching_sets.add(frozenset(s))
    assert bad_share == bad_link == n
    assert len(matching_sets) == comb(n, 2)-2*n

    runs = {make_run(i, n) for i in V}
    assert len(runs) == n
    admissible_sets = matching_sets | runs
    # Classify all four-element subsets with no independent triple.
    for s in combinations(V, 4):
        total_four += 1
        es = edges(s, n)
        deg = sorted(sum(v in e for e in es) for v in s)
        if not independent_triple(s, n):
            assert (len(es), deg) in [(2, [1,1,1,1]), (3, [1,1,2,2])]
            assert frozenset(s) in admissible_sets
        else:
            assert frozenset(s) not in admissible_sets

    triples = set()
    for s in combinations(V, 3):
        total_triple += 1
        if len(edges(s, n)) == 1:
            triples.add(frozenset(s))
    assert len(triples) == n*(n-4)
    in_runs = set()
    for s in runs:
        good = {frozenset(t) for t in combinations(s, 3) if len(edges(t,n))==1}
        assert len(good)==2
        in_runs.update(good)
    assert len(in_runs) <= 2*n
    assert len(triples - in_runs) >= n*(n-6)

    # The special 2K2-branch targets: T_i, with the i+4 vertex forbidden.
    types = set()
    source = {0,1,4,5}
    assert sorted(sum(v in e for e in edges(source,n)) for v in source)==[1]*4
    for i in V:
        T = frozenset((i+j)%n for j in (0,1,3))
        excluded = (i+4)%n
        target = T | {excluded}
        assert sorted(sum(v in e for e in edges(target,n)) for v in target)==[1]*4
        assert T not in types and make_run(i,n) not in types
        types.update((T, make_run(i,n)))
        ext = [z for z in V if z not in T and z != excluded
                  and not independent_triple(T|{z},n)]
        assert ext == [(i+2)%n]
        assert T not in matching_sets and make_run(i,n) not in matching_sets
        total_targets += 1
    assert len(types) == 2*n

    # The three pair-transport source domains, with a nonneighbour anchor.
    for w,z,inter,cross in ((0,2,1,0),(0,5,0,0),(0,3,0,1)):
        P,Q = neigh_pair(w,n),neigh_pair(z,n)
        assert not adj(w,z,n) and len(P&Q)==inter
        assert len(edges(P|Q,n))==cross
        assert any(i not in P|Q and all(not adj(i,j,n) for j in P|Q)
                   and not adj(i,w,n) and not adj(i,z,n) for i in V)
        total_sources += 1

    pairs = [frozenset((u,v)) for u,v in combinations(V,2) if not adj(u,v,n)]
    far = [P for P in pairs if distance(*P,n)>=4]
    assert len(pairs) == n*(n-3)//2 and len(far) == n*(n-7)//2
    # It suffices for this regression to use one rotated representative
    # for each possible distance of a far pair; the analytic bound is
    # uniform and does not depend on checking such representatives.
    for d in range(4,n//2+1):
        P=frozenset((0,d))
        u,v = tuple(P)
        assert len(around(u,n) | around(v,n)) == 4
        shared_ex = disjoint_ex = 0
        for Q in pairs:
            if Q==P:
                continue
            k=len(P&Q)
            e=len(edges(P|Q,n))
            if k==1:
                if e:
                    shared_ex+=1
            else:
                if e>=2:
                    assert Q <= around(u,n) | around(v,n)
                    disjoint_ex+=1
            total_pairs += 1
        assert shared_ex<=4 and disjoint_ex<=6
        max_exceptional=max(max_exceptional,shared_ex+disjoint_ex)

print("Cycle regression orders:", orders)
print("Four-subset classifications:", total_four)
print("Triple classifications:", total_triple)
print("Special rotated targets:", total_targets)
print("Simultaneous pair-transport source patterns:", total_sources)
print("Far-pair exceptional-count comparisons:", total_pairs)
print("Maximum observed local exceptional pairs:", max_exceptional, "(proof uses <=10)")
print("All exact auxiliary checks passed; no EPPA witness enumeration.")
