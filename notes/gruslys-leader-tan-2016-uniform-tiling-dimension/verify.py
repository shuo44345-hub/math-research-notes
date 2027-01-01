#!/usr/bin/env python3
"""Finite exact regressions for the construction; not a brute-force proof."""
from itertools import product, permutations
from math import comb, factorial

def cube(B, r):
    return set(product(B, repeat=r))

def corner(P, Q, r, i):
    assert 0 <= i <= r
    return set(product(*(Q if j+1 == i else P for j in range(r))))

def tail_extend(E, values):
    return [frozenset(x + (v,) for x in T) for T in E for v in values]

def check_tiling(domain, tiles, family):
    covered = set()
    for tile in tiles:
        assert tile and not (covered & tile)
        assert tile <= domain
        r = len(next(iter(tile)))
        assert all(len(x) == r for x in tile)
        active = [j for j in range(r) if len({x[j] for x in tile}) > 1]
        if not active:
            assert len(tile) == 1
            assert any(frozenset({next(iter(tile))[j]}) in family
                       for j in range(r))
        else:
            assert len(active) == 1
            j = active[0]
            assert frozenset(x[j] for x in tile) in family
        covered.update(tile)
    assert covered == domain

def tile_corner_complement(B, P, Q, r, i):
    """Partition by first failing coordinate; Lemma in Sec. 3.1."""
    prescribed = [Q if j+1 == i else P for j in range(r)]
    out = []
    for j in range(r):
        for left in product(*prescribed[:j]):
            for right in product(B, repeat=r-j-1):
                out.append(frozenset(left + (x,) + right
                                     for x in B if x not in prescribed[j]))
    return out

def dagger(U, P, Q, r):
    return {a+(p,) for a in U for p in P} | corner(P,Q,r+1,r+1)

def hole_extension(B, P, Q, X, tiles, r, i):
    """Explicit four-part complement partition in (6)."""
    A = frozenset(B)-frozenset(Q)
    I = frozenset(B)-frozenset(P)-frozenset(Q)
    Ci = corner(P,Q,r,i)
    assert Ci <= X
    out = [frozenset(a+(x,) for x in A) for a in Ci]
    out += tail_extend(tiles,P)
    out += tail_extend(tile_corner_complement(B,P,Q,r,i),I)
    out += tail_extend(tile_corner_complement(B,P,Q,r,0),Q)
    return dagger(X-Ci,P,Q,r),out

def erase_and_extend(B, P, Q, r, removed):
    """For U=B^r less m old corners, produce tiling of complement of U^dagger(m)."""
    assert len(set(removed)) == len(removed)
    X,tiles = cube(B,r),[]
    base = X.difference(*(corner(P,Q,r,i) for i in removed))
    for j,i in enumerate(removed):
        X,tiles = hole_extension(B,P,Q,X,tiles,r+j,i)
    m = len(removed)
    expected = {x+p for x in base for p in cube(P,m)}
    for j in range(r+1,r+m+1):
        expected |= corner(P,Q,r+m,j)
    assert X == expected
    return X,tiles

def orbit(A, gamma):
    return frozenset(gamma[x] for x in A)

def sets_for(H, Gamma, A, Aprime):
    family = {orbit(A,g) for g in Gamma}
    assert Aprime in family and Aprime != A
    B = sorted(A | Aprime)
    P = sorted(A - Aprime)
    Q = sorted(Aprime - A)
    return family,B,P,Q

def verify_action_case(H, Gamma, A, Aprime, r, m):
    """Realize the tilings (10), (11) on a finite instance."""
    family,B,P,Q = sets_for(H,Gamma,A,Aprime)
    M = len(Gamma)
    K = M*len(A)//len(H)
    assert K*len(H) == M*len(A)
    assert all(sum(h in orbit(A,g) for g in Gamma) == K for h in H)
    assert m >= 1 and (m-1)%K == 0
    lam = (m-1)//K
    initial = [orbit(A,g) for g in Gamma for _ in range(lam)]
    n_initial = len(initial)
    assert r >= n_initial
    L = initial + [A]*(r-n_initial)
    tiles = []
    for j,Aj in enumerate(L,1):
        extended = tail_extend(tiles,P)
        for a in product(B,repeat=j-1):
            for h in H:
                if h not in Aj:
                    extended.append(frozenset((h,)+a+(z,) for z in Aprime))
            for z in Aprime:
                extended.append(frozenset((h,)+a+(z,) for h in Aj))
        tiles = extended
    domain = {(h,)+a for h in H for a in cube(B,r)}
    Y0 = {(h,)+a for h in H for a in corner(P,Q,r,0)}
    check_tiling(domain-Y0,tiles,family)
    Ys = [{(h,)+a for h in Ai for a in corner(P,Q,r,i)}
          for i,Ai in enumerate(L,1)]
    for Y in Ys:
        parts = [tile for tile in tiles if tile & Y]
        assert all(tile <= Y for tile in parts)
        assert set().union(*parts) == Y
    removed = set(Y0)
    for Y in Ys[:n_initial]:
        assert not removed & Y
        removed.update(Y)
    S = domain - removed
    S_tiles = [tile for tile in tiles if tile <= S]
    check_tiling(S,S_tiles,family)

    d = r+m
    forbidden = set().union(*(corner(P,Q,d,j) for j in range(r+1,d+1)))
    desired = {(h,)+a for h in H for a in cube(B,d) if a not in forbidden}
    result = []
    for h in H:
        chosen = [0] + [i for i,Ai in enumerate(initial,1) if h in Ai]
        assert len(chosen) == m
        X_h,parts = erase_and_extend(B,P,Q,r,chosen)
        S_h = {a[1:] for a in S if a[0] == h}
        expected = {a1+a2 for a1 in S_h for a2 in cube(P,m)} | forbidden
        assert X_h == expected
        check_tiling(cube(B,d)-X_h,parts,family)
        result.extend(frozenset((h,)+a for a in part) for part in parts)
    for pvec in cube(P,m):
        result.extend(frozenset(a+pvec for a in tile) for tile in S_tiles)
    check_tiling(desired,result,family)
    return K,d,len(desired),len(result)

def action_tests():
    H3 = tuple(range(3))
    C3 = [tuple((i+j)%3 for i in H3) for j in H3]
    S3 = list(permutations(H3))
    H4 = tuple(range(4))
    C4 = [tuple((i+j)%4 for i in H4) for j in H4]
    cases = [
        ("C3 adjacent overlap", H3,C3,frozenset({0,1}),frozenset({1,2}),3,3),
        ("S3 stabilizers", H3,S3,frozenset({0}),frozenset({1}),6,3),
        ("C4 disjoint", H4,C4,frozenset({0,1}),frozenset({2,3}),4,3),
        ("C4 m=1", H4,C4,frozenset({0,1,2}),frozenset({1,2,3}),1,1),
        ("C3 m=1", H3,C3,frozenset({0,1}),frozenset({0,2}),1,1),
    ]
    for name,*args in cases:
        K,d,cells,tiles = verify_action_case(*args)
        print(f"Action {name}: K={K}, d={d}, cells={cells}, tiles={tiles}; exact partition")
    # K=1 base case, here a regular action on a singleton subset.
    A = frozenset({0})
    translated = [orbit(A,g) for g in C3]
    assert len(translated) == len(H3)
    assert all(sum(h in E for E in translated)==1 for h in H3)
    print("K=1 orbit base case: exact disjoint partition")

def corner_tests():
    family,B,P,Q = sets_for(tuple(range(4)),
        [tuple((i+j)%4 for i in range(4)) for j in range(4)],
        frozenset({0,1}),frozenset({1,2}))
    count = 0
    for r in range(1,5):
        for i in range(r+1):
            parts = tile_corner_complement(B,P,Q,r,i)
            check_tiling(cube(B,r)-corner(P,Q,r,i),parts,family)
            count += 1
    # Exhaust all corner subsets of size 1,2,3 in a small product.
    from itertools import combinations
    holes = 0
    for m in range(1,4):
        for seq in combinations(range(4),m):
            X,parts = erase_and_extend(B,P,Q,3,seq)
            check_tiling(cube(B,3+m)-X,parts,family)
            holes += 1
    print(f"Corner regressions: {count} single-corner complements; {holes} hole extensions")

def type_tests():
    # Finite cyclic test of the incidence identity only.  Not used to prove
    # a dimension bound or to assume a cyclic group quotient for T.
    from itertools import combinations
    for n,T in [(11,[0,1,4]),(19,[0,2,3,9]),(23,[0,1,5,11,13])]:
        s = len(T); c = s*s
        translates = [frozenset((x+y)%n for y in T) for x in range(n)]
        color = []
        for i,X in enumerate(translates):
            used = {color[j] for j in range(i) if X & translates[j]}
            selected = next(j for j in range(c) if j not in used)
            color.append(selected)
        theta = [frozenset(color[j] for j in range(n) if z in translates[j])
                 for z in range(n)]
        assert all(len(J)==s for J in theta)
        for i in range(c):
            fibre = {z for z in range(n) if i in theta[z]}
            parts = [X for X,k in zip(translates,color) if k==i]
            covered = set()
            for X in parts:
                assert not covered & X
                covered.update(X)
            assert covered == fibre
        all_types = comb(c,s)
        assert len(set(theta)) < all_types
        print(f"Incidence N={n}, s={s}: {len(set(theta))}/{all_types} types occur; all {c} star preimages exact")

def recursion_tests():
    checks = 0
    for U in ([0,1],[0,2,9],[0,7,12,27],[0,41,42,103]):
        L = max(U)
        for K in (2,3,5):
            g = {x:0 for x in range(-L,0)}
            for n in range(0,200):
                g[n]=(1-sum(g[n-a] for a in U if a))%K
            for n in range(-1,-201,-1):
                g[n-L]=(1-sum(g[n-a] for a in U if a != L))%K
            for n in range(-200,200):
                assert sum(g[n-a] for a in U)%K == 1
                checks += 1
    print(f"Modular cover recurrence: {checks} exact finite-window equations")

def bound_tests():
    # Check the algebraic recurrence in (12), without materializing its vast powers.
    for s in range(1,7):
        c=s*s; N=comb(c,s); M=factorial(c)
        D=(M+1)*M*s*s
        assert D >= 1 and N >= 1
        assert (M+1)*(M-1)*s*s <= D
        for Bsum in (1,2,17):
            assert 2+D*Bsum <= (D+2)*Bsum
        print(f"Bound parameters s={s}: c={c}, N={N}, M={M}, D={D}")
    print("Uniform bound recurrence checks: exact integers")

if __name__ == "__main__":
    corner_tests()
    action_tests()
    type_tests()
    recursion_tests()
    bound_tests()
    print("PASS: finite action, hole tiling, incidence and modular-cover regressions.")
