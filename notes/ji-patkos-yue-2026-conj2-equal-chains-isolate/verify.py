#!/usr/bin/env python3
"""Finite regression of the explicit all-parameter construction.

Run with Python 3.10+ (standard library only). The checks do not replace
the proof or claim that the starting family is already saturated.
"""
from itertools import combinations
from math import comb


def bitset(items):
    return sum(1 << i for i in items)


def subsets(items):
    for x in range(1 << len(items)):
        yield bitset(items[i] for i in range(len(items)) if x & (1 << i))


def bits(mask):
    return [i for i in range(mask.bit_length()) if mask & (1 << i)]


def prefix(start, elems):
    """The chain beginning with start and successively adding elems."""
    out = [start]
    for i in elems:
        start |= 1 << i
        out.append(start)
    return out


def subset(a, b):
    return a & b == a


def incomparable(a, b):
    return not subset(a, b) and not subset(b, a)


def witness(G, tags, L, W, R, ws):
    X, Z, rp = G & L, G & W, G & R
    assert rp and rp != R
    chains = []
    isolated = G
    if X not in tags:
        for A in tags:
            chains.append(prefix(A | (R if subset(A, X) else 0), ws))
        return chains, isolated
    for A in tags:
        if A != X:
            chains.append(prefix(A, ws))
    if Z == 0:
        v = ws[0]
        chains.append([G] + prefix(X | R, [w for w in ws if w != v]))
        isolated = X | (1 << v)
    elif Z == W:
        w = ws[0]
        chains.append(prefix(X | (1 << w), [v for v in ws if v != w]) + [G])
        isolated = X | R
    else:
        w = bits(Z)[0]
        v = bits(W & ~Z)[0]
        low = prefix(X | (1 << w), [z for z in bits(Z) if z != w])
        high = prefix(X | R | Z, [z for z in bits(W & ~Z) if z != v])
        chains.append(low + [G] + high)
        isolated = X | R | (1 << v)
    return chains, isolated


def main():
    instances = mixed = strict = between = isolated_checks = rank_checks = 0
    family_pairs = 0
    for m in range(1, 9):
        q = 0
        while comb(q, q//2) < m:
            q += 1
        tags = [bitset(t) for t in combinations(range(q), q//2)][:m]
        L = (1 << q)-1
        assert len(tags) == m
        for A, B in combinations(tags, 2):
            assert incomparable(A, B)
        for k in range(2, 9):
            # Every increasing k-rank sequence in B_k meets 0 or k.
            for ranks in combinations(range(k+1), k):
                assert 0 in ranks or k in ranks
                rank_checks += 1
            ws = list(range(q, q+k-1))
            W = bitset(ws)
            for r in (2, 3):
                rs = list(range(q+k-1, q+k-1+r))
                R = bitset(rs)
                F = {A|Z|E for A in tags for Z in subsets(ws) for E in (0,R)}
                H = {S|Z|E for S in subsets(list(range(q)))
                     for Z in subsets(ws) for E in (0,R)}
                assert len(F)==m*2**k and len(H)==2**(q+k) and F<=H
                for A in tags:
                    for B in tags:
                        if A != B:
                            # The tag witnesses work for every pair of fiber elements.
                            assert A & ~B and B & ~A
                            family_pairs += 1
                for X in subsets(list(range(q))):
                    for Z in subsets(ws):
                        for rp in subsets(rs):
                            if rp in (0,R):
                                continue
                            G = X|Z|rp
                            chains,z = witness(G,tags,L,W,R,ws)
                            assert G not in F and G not in H
                            assert len(chains)==m and all(len(c)==k for c in chains)
                            used=[a for c in chains for a in c]+[z]
                            assert G in used and len(used)==len(set(used))
                            assert set(used)<=F|{G}
                            for c in chains:
                                for a,b in zip(c,c[1:]):
                                    assert a!=b and subset(a,b)
                                    strict += 1
                                for a in c:
                                    assert incomparable(a,z)
                                    isolated_checks += 1
                            for c,d in combinations(chains,2):
                                for a in c:
                                    for b in d:
                                        assert incomparable(a,b)
                                        between += 1
                            mixed += 1
                instances += 1
    print('Parameter instances (m=1..8, k=2..8, |R|=2,3):',instances)
    print('Explicit mixed-set witnesses:',mixed)
    print('Strict consecutive-chain checks:',strict)
    print('Cross-chain incomparability checks:',between)
    print('Isolated-point incomparability checks:',isolated_checks)
    print('Distinct-tag checks:',family_pairs)
    print('Boolean rank-sequence checks:',rank_checks)
    print('PASS')


if __name__ == '__main__':
    main()
