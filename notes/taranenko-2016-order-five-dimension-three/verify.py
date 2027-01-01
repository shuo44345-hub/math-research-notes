#!/usr/bin/env python3
"""Exact finite certificate for positivity at order five, dimension three.

This verifies the finite exclusion justified mathematically in README.md.
No floating-point arithmetic, LP solver, external data, or randomization.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations

N = 5
PERMS = tuple(permutations(range(N)))
INDEX = {p: i for i, p in enumerate(PERMS)}
M = len(PERMS)
PAIR_ALL = (1 << 25) - 1
PAIR = tuple(sum(1 << (5*j + k) for j, k in enumerate(p))
             for p in PERMS)
assert M == 120 and INDEX[tuple(range(N))] == 0

# The composition multiplication table: a after b.
INV = tuple(INDEX[tuple(p.index(j) for j in range(N))] for p in PERMS)
MUL = tuple(tuple(INDEX[tuple(a[b[j]] for j in range(N))]
                  for b in PERMS) for a in PERMS)
CONJ = tuple(tuple(MUL[h][MUL[r][INV[h]]] for r in range(M))
             for h in range(M))
OVERLAP = tuple(tuple((a & b).bit_count() for b in PAIR) for a in PAIR)


def cycle_type(p):
    seen, sizes = set(), []
    for i in range(N):
        if i in seen:
            continue
        j, size = i, 0
        while j not in seen:
            seen.add(j)
            size += 1
            j = p[j]
        sizes.append(size)
    return tuple(sorted(sizes))


def cost(T):
    return sum(OVERLAP[a][b] for a, b in combinations(T, 2))


def representatives():
    ans = {}
    for i, p in enumerate(PERMS):
        ans.setdefault(cycle_type(p), i)
    out = tuple(ans.values())
    assert out == (0, 1, 3, 7, 9, 27, 33)
    return out


@lru_cache(None)
def forbidden(T):
    """Completion pairs of diagonals using one cell from each of four planes."""
    assert len(T) == 4
    a, b, c, d = (PERMS[i] for i in T)
    mask = 0
    for i in range(N):
        ai = a[i]
        for j in range(N):
            bj = b[j]
            if j == i or bj == ai:
                continue
            for k in range(N):
                ck = c[k]
                if k in (i, j) or ck in (ai, bj):
                    continue
                for l in range(N):
                    dl = d[l]
                    if l in (i, j, k) or dl in (ai, bj, ck):
                        continue
                    # The sum of the five indices is 0+1+2+3+4=10.
                    u = 10-i-j-k-l
                    v = 10-ai-bj-ck-dl
                    mask |= 1 << (5*u+v)
    return mask


def orbit(T):
    """All generated tuples are related to T by actual coordinate relabels."""
    out = set()
    for tup in (T, tuple(INV[p] for p in T)):
        for r in set(tup):
            normalized = tuple(MUL[INV[r]][p] for p in tup)
            for h in range(M):
                out.add(tuple(sorted(CONJ[h][p] for p in normalized)))
    return out


def seeds():
    """Enumerate all normalized seeds and keep one per marked orbit."""
    raw = Counter()
    seen, canon = set(), []
    for p1 in representatives():
        for p2, p3 in combinations_with_replacement(range(M), 2):
            T4 = (0, p1, p2, p3)
            c4 = cost(T4)
            if c4 > 9:
                continue
            F = forbidden(tuple(sorted(T4)))
            for p4 in range(p3, M):
                if PAIR[p4] & F:
                    continue
                if c4 + sum(OVERLAP[p4][r] for r in T4) > 9:
                    continue
                raw[p1] += 1
                T = tuple(sorted(T4+(p4,)))
                if T in seen:
                    continue
                O = orbit(T)
                seen.update(O)
                canon.append(min(O))

    canon.sort()
    assert len(canon) == len(set(canon))
    expected = (3984, 940, 1194, 1728, 1708, 2828, 3267)
    assert tuple(raw[i] for i in representatives()) == expected
    assert sum(raw.values()) == 15649 and len(canon) == 101
    print("cycle representatives:", *representatives())
    print("raw bad seeds (C<=9):", *expected, "total", sum(raw.values()))
    print("canonical seeds:", len(canon))
    return canon


def cell(t):
    return 25*t[0]+5*t[1]+t[2]


def plane_data():
    """Fifteen coordinate planes and the 120 permutation masks in each."""
    data = []
    for axis in range(3):
        for v in range(N):
            pp = []
            for p in PERMS:
                mask = 0
                for i, j in enumerate(p):
                    t = [i, j]
                    t.insert(axis, v)
                    mask |= 1 << cell(t)
                assert mask.bit_count() == N
                pp.append(mask)
            united = 0
            for q in pp:
                united |= q
            assert len(set(pp)) == M and united.bit_count() == 25
            data.append((united, tuple(pp)))
    assert len(data) == 15
    return tuple(data)


PLANES = plane_data()
DIAGS = tuple(sum(1 << (25*i+5*p[i]+q[i]) for i in range(N))
              for p in PERMS for q in PERMS)
assert len(DIAGS) == len(set(DIAGS)) == 14400
assert all(x.bit_count() == N for x in DIAGS)


def upper(T):
    """Necessary per-plane allowed cells from optimality and forbidden completions."""
    result = []
    for i in range(N):
        R = T[:i] + T[i+1:]
        F = forbidden(tuple(sorted(R)))
        c = sum(OVERLAP[T[i]][r] for r in R)
        mask = 0
        for j, p in enumerate(PAIR):
            if p & F == 0 and sum(OVERLAP[j][r] for r in R) >= c:
                mask |= p
        assert mask & PAIR[T[i]] == PAIR[T[i]]
        result.append(mask)
    return result


def propagate(V, L):
    """Necessary Birkhoff support rule on every two-dimensional plane."""
    assert V & L == L
    while True:
        old = V
        for G, pp in PLANES:
            W = 0
            for p in pp:
                if p & V == p:
                    W |= p
            # There must be a permutation and all mandatory cells must survive.
            if not W or (L & G) & W != L & G:
                return None
            V &= ~G | W
        if V == old:
            return V


def remaining(canon):
    skipped, ruled, good = 0, 0, []
    for T in canon:
        # Validate the retained representative itself.
        assert cost(T) <= 9 and PAIR[T[4]] & forbidden(T[:4]) == 0
        masks = upper(T)
        union = 0
        for u in masks:
            union |= u
        if union != PAIR_ALL:
            skipped += 1
            continue
        L = sum(PAIR[j] << (25*i) for i, j in enumerate(T))
        V = sum(u << (25*i) for i, u in enumerate(masks))
        assert L.bit_count() == 25 and L & V == L
        V = propagate(V, L)
        if V is None:
            ruled += 1
        else:
            good.append((T, V, L))
    assert skipped == 57 and ruled == 43 and len(good) == 1
    T, V, L = good[0]
    assert T == (0, 0, 33, 64, 90) and cost(T) == 5
    assert V.bit_count() == 100 and L.bit_count() == 25
    print("initial missing first-coordinate line:", skipped)
    print("initial plane-propagation failures:", ruled)
    print("remaining seed:", *T, "cost", cost(T))
    print("remaining upper cells:", V.bit_count(), "mandatory cells:", L.bit_count())
    return T, V, L


def exclude(V, L):
    """Return True ONLY if all potential counterexample supports are excluded.

    A propagated mask with no contained full diagonal is *unresolved* and
    returns False; that is a failure of the attempted proof, not a rejection.
    """
    ordered = sorted(DIAGS, key=lambda d: (d & ~L).bit_count())
    seen = set()
    counters = Counter()

    def dfs(U):
        counters["calls"] += 1
        U = propagate(U, L)
        if U is None:
            counters["propagate"] += 1
            return True
        if U in seen:
            counters["memo"] += 1
            return True
        seen.add(U)
        for d in ordered:
            if d & U != d:
                continue
            todo = d & ~L
            if not todo:
                counters["mandatory"] += 1
                return True
            # Any diagonal-free support omits one of these nonmandatory cells.
            while todo:
                bit = todo & -todo
                todo ^= bit
                if not dfs(U ^ bit):
                    return False
            return True
        counters["unresolved"] += 1
        return False

    success = dfs(V)
    assert success
    assert counters["calls"] == 20129
    assert counters["propagate"] == 8528 and counters["memo"] == 1537
    assert len(seen) == 10064
    assert counters["mandatory"] == counters["unresolved"] == 0
    assert counters["calls"] == counters["propagate"]+counters["memo"]+len(seen)
    print("coordinate plane permutations per plane:", M, "planes:", len(PLANES))
    print("full diagonals:", len(DIAGS))
    print("recursive calls:", counters["calls"])
    print("propagation failures:", counters["propagate"])
    print("memo repeats:", counters["memo"])
    print("distinct propagated masks:", len(seen))
    print("mandatory diagonal contradictions:", counters["mandatory"])
    print("unresolved diagonal-free masks:", counters["unresolved"])


def main():
    canon = seeds()
    T, V, L = remaining(canon)
    exclude(V, L)
    print("PASS: all normalized counterexample supports excluded (exact integer certificate)")


if __name__ == "__main__":
    main()
