#!/usr/bin/env python3
"""Finite regression tests for the proof; not a proof of the uniform theorems."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod
from random import Random


def incidence(n, arcs):
    incoming = [[] for _ in range(n)]
    outgoing = [[] for _ in range(n)]
    for j, (u, v) in enumerate(arcs):
        outgoing[u].append(j)
        incoming[v].append(j)
    return incoming, outgoing


def local_choices(ins, outs):
    if len(ins) <= len(outs):
        return [tuple(zip(ins, tgt)) for tgt in permutations(outs, len(ins))]
    return [tuple(zip(src, outs)) for src in permutations(ins, len(outs))]


def simple_cycles(n, arcs):
    adjacency = [[] for _ in range(n)]
    for u, v in arcs:
        adjacency[u].append(v)
    out = []
    for root in range(n):
        def visit(path):
            for v in adjacency[path[-1]]:
                if v == root:
                    if len(path) >= 2:
                        out.append(tuple(path))
                elif v > root and v not in path:
                    visit(path + [v])
        visit([root])
    assert len(out) == len(set(out))
    return out


def events_from_cycles(cycles, arcs):
    ai = {e: i for i, e in enumerate(arcs)}
    events = []
    for c in cycles:
        ts = tuple((ai[c[i-1], v], ai[v, c[(i+1) % len(c)]])
                   for i, v in enumerate(c))
        for i in range(len(c)):
            events.append((c, c[i], ts[:i] + ts[i+1:]))
    return events


def trail_check(arcs, transitions, excess):
    pred = {v: u for u, v in transitions.items()}
    assert len(pred) == len(transitions)
    unseen = set(range(len(arcs)))
    starts = [j for j in unseen if j not in pred]
    assert len(starts) == excess
    valid = True
    for first in starts:
        path = [arcs[first][0]]
        j = first
        while True:
            assert j in unseen
            unseen.remove(j)
            assert arcs[j][0] == path[-1]
            path.append(arcs[j][1])
            if j not in transitions:
                break
            j = transitions[j]
        if len(path) != len(set(path)):
            valid = False
    if unseen:
        valid = False
        # Remaining components are closed.
        assert all(j in pred and j in transitions for j in unseen)
        assert all(transitions[j] in unseen for j in unseen)
    return valid


def check_walk_bounds(n, cycles, ins, outs):
    m = [max(len(i), len(o)) for i, o in zip(ins, outs)]
    b = [len(o)-len(i) for i, o in zip(ins, outs)]
    d = max(m, default=0)
    grouped = defaultdict(list)
    for c in cycles:
        for u in c:
            grouped[u, len(c)].append(c)
    tests = 0
    if d >= 2:
        for (u, length), cc in grouped.items():
            def p(c, reverse=False):
                seq = ins if reverse else outs
                return prod(Fraction(1, len(seq[v])) for v in c)
            # Each class is a set of disjoint rooted walk sequences.
            mn = [c for c in cc if sum(b[v] < 0 for v in c)
                  >= sum(b[v] > 0 for v in c)]
            mp = [c for c in cc if c not in mn]
            assert sum((p(c) for c in mn), Fraction()) <= 1
            assert sum((p(c, True) for c in mp), Fraction()) <= 1
            z = min(sum(b[v] != 0 for v in c) for c in cc)
            ratio = Fraction(d-1, d) ** ((z+1)//2)
            exact = sum((prod(Fraction(1, m[v]) for v in c) for c in cc),
                        Fraction())
            assert exact <= 2 * ratio
            ep = sum((sum(m[v] for v in c)
                      * prod(Fraction(1, m[v]) for v in c) for c in cc),
                     Fraction())
            assert ep <= d*length*exact
            tests += 1
    return tests


def check_graph(n, arcs, rng):
    ins, outs = incidence(n, arcs)
    choices = [local_choices(i, o) for i, o in zip(ins, outs)]
    m = [max(len(i), len(o)) for i, o in zip(ins, outs)]
    local = 0
    for v in range(n):
        counts = Counter(t for opt in choices[v] for t in opt)
        for i in ins[v]:
            for o in outs[v]:
                assert counts[i, o] * m[v] == len(choices[v])
                local += 1
    cycles = simple_cycles(n, arcs)
    ev = events_from_cycles(cycles, arcs)
    walkchecks = check_walk_bounds(n, cycles, ins, outs)
    pos = sum(max(len(o)-len(i), 0) for i, o in zip(ins, outs))
    assert 2*pos == sum(abs(len(o)-len(i)) for i, o in zip(ins, outs))
    number = prod(map(len, choices))
    exact_freq = number <= 3000
    sample = product(*choices) if exact_freq else (
        tuple(rng.choice(c) for c in choices) for _ in range(40))
    count = good = 0
    hits = [0 for _ in ev]
    for pick in sample:
        transitions = {a: b for at_v in pick for a, b in at_v}
        valid = trail_check(arcs, transitions, pos)
        bad = False
        for i, (_, _, req) in enumerate(ev):
            if all(transitions.get(a) == b for a, b in req):
                bad = True
                hits[i] += 1
        assert valid == (not bad)
        count += 1
        good += valid
    probchecks = 0
    if exact_freq:
        for (c, z, _), count_hit in zip(ev, hits):
            denom = prod(m[v] for v in c if v != z)
            assert count_hit * denom == count
            probchecks += 1
    return count, good, local, len(cycles), walkchecks, probchecks


def digraphs():
    for n in (3,4):
        pairs = list(combinations(range(n), 2))
        for vals in product((0,1,2), repeat=len(pairs)):
            yield n, tuple((x,y) if a == 1 else (y,x)
                           for (x,y), a in zip(pairs, vals) if a)
    # Also allow both opposite arcs in the convention of Theorem 2.
    n = 3
    ordered = list(permutations(range(n), 2))
    for mask in range(1 << len(ordered)):
        yield n, tuple(e for j, e in enumerate(ordered) if mask >> j & 1)
    rng = Random(719341)
    for n in (5,6):
        for _ in range(120):
            arcs = []
            for x,y in combinations(range(n),2):
                val = rng.randrange(4)
                if val & 1:
                    arcs.append((x,y))
                if val & 2:
                    arcs.append((y,x))
            yield n, tuple(arcs)


def tail_tests():
    # For each tested graph, build the table of ALL simple undirected
    # h-edge paths from root. Distinct routes with the same endpoint
    # violate uniqueness, even if neither route is a cycle itself.
    instances = count = 0
    rng = Random(41)
    for cycle_len in (5,7,9,11,21,41,43,47):
        n = 2*cycle_len
        edges = [(i,(i+1)%cycle_len) for i in range(cycle_len)]
        edges += [(i,cycle_len+i) for i in range(cycle_len)]
        adj = [[] for _ in range(n)]
        for x,y in edges:
            adj[x].append(y)
            adj[y].append(x)
        # These are a cycle with its leaves, so the girth is cycle_len.
        for h in range(1,(cycle_len-1)//2+1):
            for u in range(n):
                ends = Counter()
                def dfs(path):
                    if len(path) == h+1:
                        ends[path[-1]] += 1
                        return
                    for v in adj[path[-1]]:
                        if v not in path:
                            dfs(path+[v])
                dfs([u])
                assert all(k == 1 for k in ends.values())
                count += sum(ends.values())
            instances += 1
        # Orient the cycle coherently and its pendant edges randomly
        # to give all its vertices nonzero imbalance. Check the exact
        # prefix probabilities and suffix factors used in the proof.
        arcs = tuple(edges[:cycle_len] + [
            (x,y) if rng.randrange(2) else (y,x)
            for x,y in edges[cycle_len:]])
        ins, outs = incidence(n, arcs)
        m = [max(len(i),len(o)) for i,o in zip(ins,outs)]
        b = [len(o)-len(i) for i,o in zip(ins,outs)]
        d = max(m)
        for u in range(cycle_len):
            cc = [(u+i)%cycle_len for i in range(cycle_len)]
            rev = sum(b[v] > 0 for v in cc) > sum(b[v] < 0 for v in cc)
            if rev:
                cc = [(u-i)%cycle_len for i in range(cycle_len)]
            seq = ins if rev else outs
            for h in range(1, (cycle_len-1)//2+1):
                pref, tail = cc[:-h], cc[-h:]
                majority = sum((b[v] > 0 if rev else b[v] < 0)
                               for v in pref)
                assert majority >= (cycle_len+1)//2-h
                pref_w = prod(Fraction(1,m[v]) for v in pref)
                prob = prod(Fraction(1,len(seq[v])) for v in pref)
                assert pref_w <= prob * Fraction(d-1,d)**majority
                tail_w = prod(Fraction(1,m[v]) for v in tail)
                assert tail_w <= Fraction(1,min(m[v] for v in cc))**h
    return instances, count


def uniform_matrix(q,h,s):
    a = (q+s)//2
    # Row = A-to-B outdegree; column = B's indegree.
    low, high = (q-h)//2, (q+h)//2
    rows = [high]*a + [low]*(q-a)
    cols = [low]*(q-a) + [high]*a
    assert sum(rows)==sum(cols)
    out = []
    for r in rows:
        inds = sorted(range(q), key=lambda j:(-cols[j], j))[:r]
        if any(cols[j] <= 0 for j in inds):
            return None
        row = [0]*q
        for j in inds:
            row[j] = 1
            cols[j] -= 1
        out.append(row)
    if any(cols):
        return None
    return out


def orientation(M):
    n = len(M)
    return frozenset((i,n+j) if M[i][j] else (n+j,i)
                     for i in range(n) for j in range(n))


def augment(M,h,s):
    q=len(M)
    a=(q+s)//2
    R=(h+s)//2
    N=q+h
    A = [row[:] + [int(i>=a)]*h for i,row in enumerate(M)]
    for i in range(h):
        A.append([int(j<q-a) for j in range(q)] +
                 [int((j-i)%h<R) for j in range(h)])
    assert len(A)==N and all(len(row)==N for row in A)
    assert all(sum(row)==N//2 for row in A)
    assert all(sum(A[i][j] for i in range(N))==N//2
               for j in range(N))
    return A


def find_hamilton_decomp(n, arcs):
    if not arcs:
        return []
    first=min(arcs)
    start=first[0]
    adjacency=[tuple(sorted(v for u,v in arcs if u==i)) for i in range(n)]
    def visit(path):
        if len(path)==n:
            if (path[-1], start) not in arcs:
                return None
            edges=frozenset(zip(path,path[1:]+[start]))
            rest=find_hamilton_decomp(n, arcs-edges)
            return None if rest is None else [path]+rest
        for v in adjacency[path[-1]]:
            if v not in path:
                answer=visit(path+[v])
                if answer is not None:
                    return answer
        return None
    return visit(list(first))


def verify_bipartite():
    tr = extension = hc = paths = 0
    for q in (1,3,5,7,9,11,13):
        for h in range(1,q+1,2):
            for s in range(-h,h+1,2):
                tr += 1
                M=uniform_matrix(q,h,s)
                if M is None:
                    continue
                old=orientation(M)
                a=(q+s)//2
                ins,outs=incidence(2*q,old)
                bs=[len(o)-len(i) for i,o in zip(ins,outs)]
                assert all(abs(b)==h for b in bs)
                assert sum(b>0 for b in bs[:q])==a
                A=augment(M,h,s)
                N=q+h
                new=orientation(A)
                # Map old vertices to the augmented labels.
                labels={i:i for i in range(q)}
                labels.update({q+j:N+j for j in range(q)})
                core=set(labels.values())
                old_labeled={(labels[u],labels[v]) for u,v in old}
                assert {(u,v) for u,v in new if u in core and v in core} == old_labeled
                new_in=sum(u not in core and v in core for u,v in new)
                assert new_in==q*h
                for v in core:
                    direction=set(u==v for u,w in new if
                                  (u==v and w not in core) or
                                  (w==v and u not in core))
                    assert len(direction)==1
                extension += 1
                # Small finite examples only. Not all small regular
                # bipartite tournaments are assumed Hamilton-decomposable.
                if N>6:
                    continue
                decom=find_hamilton_decomp(2*N,new)
                if decom is None:
                    continue
                used=Counter()
                for cycle in decom:
                    assert len(cycle)==2*N and len(set(cycle))==2*N
                    used.update(zip(cycle,cycle[1:]+cycle[:1]))
                assert used==Counter(new)
                used_old=Counter()
                pieces=[]
                for cycle in decom:
                    pivot=next(i for i,v in enumerate(cycle) if v not in core)
                    cyc=cycle[pivot:]+cycle[:pivot]+[cycle[pivot]]
                    run=[]
                    for v in cyc:
                        if v in core:
                            run.append(v)
                        elif run:
                            assert len(run)>=2 and len(run)==len(set(run))
                            pieces.append(run)
                            used_old.update(zip(run,run[1:]))
                            run=[]
                assert used_old==Counter(old_labeled)
                assert len(pieces)==q*h
                hc += 1
                paths += len(pieces)
    return tr, extension, hc, paths


def constants():
    n=0
    for d in range(2,151):
        for den in range(1,21):
            for num in range(1,den+1):
                theta=Fraction(num,den)
                assert Fraction(80,9)*theta**5/d**4 <= Fraction(5,9)
                # log(2d) <= d for d>=2 gives a strict smaller
                # directed threshold, even after taking the ceiling.
                assert 24*d*d+1 < 200*d*d
                n+=1
    top=Fraction(8192,9)*5**4*Fraction(1,2)**20
    assert top == Fraction(5120000,9*1048576) < 1
    for d in range(5,401,2):
        assert Fraction(8192,9)*d**4*Fraction(5,2*d)**20 <= top
        n+=1
    return n,top


def main():
    totals=[0]*6
    rng=Random(20270101)
    g=0
    for n, arcs in digraphs():
        ans=check_graph(n, arcs, rng)
        totals=[a+b for a,b in zip(totals, ans)]
        g+=1
    print("Digraphs:",g,"; transition assignments:",totals[0],"; all-simple:",totals[1])
    print("Exact local-pair frequencies:",totals[2],"; simple cycles:",totals[3])
    print("Rooted walk-group checks:",totals[4],"; exact event probabilities:",totals[5])
    print("Unique short-tail parameter checks / path counts:",*tail_tests())
    print("Bipartite parameter cases / extensions / Hamilton replays / paths:",*verify_bipartite())
    n,top=constants()
    print("Rational constant checks:",n,"; uniform underlying LLL bound:",top)
    print("PASS (finite regressions; uniform theorems proved in the note)")


if __name__ == "__main__":
    main()
