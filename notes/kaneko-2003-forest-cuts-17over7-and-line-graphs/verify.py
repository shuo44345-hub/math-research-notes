#!/usr/bin/env python3
"""Exact auxiliary checks, not an exhaustive proof of the theorems."""
from collections import Counter, deque
from fractions import Fraction
from itertools import combinations, product
import random


def graph(n, E):
    A = {i: set() for i in range(n)}
    for u, v in E:
        assert u != v and v not in A[u]
        A[u].add(v)
        A[v].add(u)
    return A


def edges(A):
    return [(u, v) for u in sorted(A) for v in sorted(A[u]) if u < v]


def reach(A, start, banned_edge=None):
    found = {start}
    todo = [start]
    while todo:
        u = todo.pop()
        for v in A[u]:
            if banned_edge is not None and {u, v} == banned_edge:
                continue
            if v not in found:
                found.add(v)
                todo.append(v)
    return found


def forest(E):
    parent = {}
    def root(x):
        if x not in parent:
            parent[x] = x
        while x != parent[x]:
            x = parent[x]
        return x
    for u, v in E:
        a, b = root(u), root(v)
        if a == b:
            return False
        parent[a] = b
    return True


def check_cut(A, B):
    V = set(A)
    assert B and B < V
    E = edges(A)
    assert any(u in B and v in B for u, v in E)
    assert any(u not in B and v not in B for u, v in E)
    cross = [(u, v) for u, v in E if (u in B) != (v in B)]
    dc = Counter(x for e in cross for x in e)
    assert max(dc.values(), default=0) <= 2
    assert forest(cross)
    # The induced line graph on the edge cut must also be acyclic.
    assert forest((i, j) for i, j in combinations(range(len(cross)), 2)
                  if set(cross[i]) & set(cross[j]))


def defect(A):
    m = len(edges(A))
    lm = sum(len(N) * (len(N)-1)//2 for N in A.values())
    z = 3*m-lm
    assert 2*z == sum(len(N)*(4-len(N)) for N in A.values())
    return z


def shortest_cycle(A):
    best = None
    for u, v in edges(A):
        prev = {u: None}
        queue = deque([u])
        while queue and v not in prev:
            x = queue.popleft()
            for y in sorted(A[x]):
                if {x, y} == {u, v} or y in prev:
                    continue
                prev[y] = x
                queue.append(y)
        if v in prev:
            path = []
            x = v
            while x is not None:
                path.append(x)
                x = prev[x]
            if best is None or len(path) < len(best):
                best = path
    return best


def construct(A):
    V = set(A)
    assert A and reach(A, min(A)) == V
    assert max(map(len, A.values())) <= 4 and defect(A) > 6
    # A bridge with an edge on each side.
    for u, v in edges(A):
        B = reach(A, u, {u, v})
        if v not in B and 2 <= len(B) <= len(A)-2:
            return B, 'bridge'
    leaves = {v for v in A if len(A[v]) == 1}
    if leaves:
        core = V-leaves
        B0 = {v: A[v] & core for v in core}
        assert B0 and min(map(len, B0.values())) >= 2
        for v in sorted(core):
            if A[v] & leaves and len(B0[v]) == 2:
                return {v} | (A[v] & leaves), 'leaf-core2'
        for v in core:
            if A[v] & leaves:
                assert len(B0[v]) == 3 and len(A[v] & leaves) == 1
        assert defect(B0) == defect(A)
        B, tag = construct(B0)
        return B | {v for v in leaves if A[v] & B}, 'leaf-core3/'+tag
    assert min(map(len, A.values())) >= 2
    C = shortest_cycle(A)
    assert C is not None
    g = len(C)
    if g == len(A):
        assert g >= 4
        return set(C[:2]), 'cycle'
    if g >= 5:
        return set(C), 'long-cycle'
    B = set(C)
    order = list(C)
    inc = {v: 2 for v in C}
    while True:
        candidates = [v for v in V-B if len(A[v] & B) >= 2]
        if not candidates:
            break
        v = min(candidates)
        inc[v] = len(A[v] & B)
        order.append(v)
        B.add(v)
    if B != V:
        return B, 'proper-closure'
    D = 2*len(A)-len(edges(A))
    assert D >= 3
    unusual = [v for v in A if inc[v] != 2]
    assert (not unusual and D == g) or (
        g == 4 and D == 3 and len(unusual) == 1 and inc[unusual[0]] == 3)
    pos = {v: j for j, v in enumerate(order)}
    later = {v: {u for u in A[v] if pos[u] > pos[v] and pos[u] >= g}
             for v in A}
    nonsinks = [v for v in order if later[v]]
    assert nonsinks
    v = nonsinks[-1]
    if not unusual:
        B = {v} | later[v]
        assert all(not later[u] for u in later[v])
        high = [x for x in V-B if len(A[x] & B) >= 3]
        if high:
            assert len(high) == 1 and len(B) == 3
            B.add(high[0])
            return B, 'normal-enlarged'
        return B, 'normal'
    w = unusual[0]
    if v != w:
        return {v} | later[v], 'exception-normal-last'
    v = [x for x in nonsinks if x != w][-1]
    B = {v} | later[v]
    if w in B:
        assert len(later[w]) == 1
        B |= later[w]
        return B, 'exception-attached'
    return B, 'exception-unattached'


def qualifies(A):
    return (A and max(map(len, A.values())) <= 4 and defect(A) > 6
            and reach(A, min(A)) == set(A))


def check_majority():
    good = 0
    # Four internal vertices u,a,b,c, then six separately named contacts
    # and x. Identified contacts just restrict the admissible labelings.
    Q = tuple(range(4))
    E = list(combinations(Q, 2)) + [(0, 10)]
    E += [(i, 4+2*(i-1)+j) for i in (1, 2, 3) for j in (0, 1)]
    for labs in product(range(3), repeat=7):  # 0=cut, 1/2=shores
        if any({labs[2*i], labs[2*i+1]} == {1, 2} for i in range(3)):
            continue
        ls = [next((t for t in labs[2*i:2*i+2] if t), 0) for i in range(3)]
        side = 1 if ls.count(1) >= ls.count(2) else 2
        added = [side if not labs[6] or labs[6] == side else 0]
        added += [side if t == side or not t else 0 for t in ls]
        all_labs = added+list(labs)
        assert all({all_labs[u], all_labs[v]} != {1, 2} for u, v in E)
        assert sum(t == 0 for t in added) <= 2
        assert sum(u < 4 <= v and all_labs[u] == all_labs[v] == 0
                   for u, v in E) <= 1
        assert forest((u, v) for u, v in E if all_labs[u] == all_labs[v] == 0)
        good += 1
    return good


def check_split():
    count = 0
    for n in range(1, 6):
        possible = list(combinations(range(n), 2))
        for mask in range(1 << len(possible)):
            E = [e for i, e in enumerate(possible) if mask >> i & 1]
            if not forest(E):
                continue
            N = sorted(v for u, v in E if u == 0)
            rest = [(u, v) for u, v in E if u != 0]
            for labs in product((1, 2, 3), repeat=len(N)):
                if labs.count(3) > 1:
                    continue
                enlarged = rest + [(0, v) for v, s in zip(N, labs) if s & 1]
                enlarged += [(n, v) for v, s in zip(N, labs) if s & 2]
                assert forest(enlarged)
                count += 1
    return count


def check_arithmetic():
    alpha, beta = Fraction(17, 7), Fraction(26, 7)
    assert 4*alpha-beta == 6 and 2*alpha <= 5 and 4*alpha <= 10
    assert 3 > alpha
    assert Fraction(6, 7)*Fraction(5, 2)+Fraction(1, 7)*2 == alpha
    assert Fraction(6, 7)*Fraction(-1, 4)+Fraction(1, 7)*Fraction(3, 2) == 0
    assert alpha-Fraction(29, 12) == Fraction(1, 84)
    count = 0
    for n in range(4, 1001):
        assert (alpha*n-beta > Fraction(29*n, 12)) == (n > 312)
        count += 1
    for d in range(6, 101):
        for k in range(d+1):
            t = min(d-k, k*(k-1)//2)
            # d=6 and t>=3 is excluded by the saturated 3-neighbor case.
            if d == 6 and t >= 3:
                assert k == 3
                t = 2
            assert t <= 2*(d-5)
            count += 1
    return count


def bootstrap_roots(rng):
    # Construct roots from a seeded triangle or square, sometimes with one
    # three-contact addition. Reject triangular additions in square cases.
    for g, special in ((3, False), (4, False), (4, True)):
        for _ in range(600):
            A = graph(g, [(i, (i+1)%g) for i in range(g)])
            target = rng.randint(g+1, g+24)
            step_special = rng.randint(g, target-1) if special else -1
            for j in range(g, target):
                k = 3 if j == step_special else 2
                choices = [v for v in A if len(A[v]) < 4]
                options = [N for N in combinations(choices, k)
                           if g == 3 or all(b not in A[a] for a,b in combinations(N,2))]
                if not options:
                    break
                N = rng.choice(options)
                A[j] = set(N)
                for v in N:
                    A[v].add(j)
            yield A


def random_roots(rng):
    for _ in range(600):
        n = rng.randint(5, 36)
        A = {0: set()}
        for j in range(1, n):
            a = rng.choice([v for v in A if len(A[v]) < 4])
            A[j] = {a}
            A[a].add(j)
        options = list(combinations(range(n), 2))
        rng.shuffle(options)
        for a,b in options[:rng.randint(0,len(options))]:
            if b not in A[a] and len(A[a]) < 4 and len(A[b]) < 4:
                A[a].add(b)
                A[b].add(a)
        yield A


def dense_examples():
    for r in range(7, 61):
        pairs = {tuple(sorted((i, (i+d)%r))) for i in range(r) for d in (1, 2)}
        P = set(pairs)
        for j, (a,b) in enumerate(sorted(pairs)[:4], r):
            P.remove((a,b))
            P.add((a,j))
            P.add((b,j))
        A = graph(r+4, P)
        assert defect(A) == 8
        assert len(A[0]) == 4
        B = {v: A[v]-{0} for v in A if v}
        assert reach(B, min(B)) == set(B)
        assert all(len(A[v]) >= 2 for v in A[0])
        yield A


def main():
    print('Exact threshold/degree arithmetic:', check_arithmetic())
    print('Contact-majority assignments:', check_majority())
    print('Forest vertex splitting checks:', check_split())
    tags = Counter()
    small = 0
    for n in range(1, 7):
        P = list(combinations(range(n), 2))
        for mask in range(1 << len(P)):
            A = graph(n, [p for j,p in enumerate(P) if mask >> j & 1])
            if qualifies(A):
                B, tag = construct(A)
                check_cut(A, B)
                small += 1
                tags[tag] += 1
    rng = random.Random(172626)
    generated = 0
    # Two 5-cycles sharing vertex zero exercise the long-cycle branch.
    long_root = graph(9, [(0,1),(1,2),(2,3),(3,4),(4,0),
                          (0,5),(5,6),(6,7),(7,8),(8,0)])
    for A in [long_root]+list(bootstrap_roots(rng))+list(random_roots(rng)):
        if qualifies(A):
            B, tag = construct(A)
            check_cut(A, B)
            tags[tag] += 1
            generated += 1
    examples = 0
    for A in dense_examples():
        B, tag = construct(A)
        check_cut(A, B)
        tags[tag] += 1
        examples += 1
    print('Small connected labeled roots:', small)
    print('Generated connected roots:', generated)
    print('Near-sharp nonplanar family roots:', examples)
    print('Constructive branches:', ', '.join(f'{k}={tags[k]}' for k in sorted(tags)))
    print('PASS: arithmetic and auxiliary constructions (not a general proof by enumeration).')


if __name__ == '__main__':
    main()
