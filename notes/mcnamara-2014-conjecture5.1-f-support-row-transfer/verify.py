#!/usr/bin/env python3
"""Exact illustrative checks for the local transfer theorem; stdlib only."""
from itertools import combinations, product
from functools import lru_cache


def prefixes(w):
    q = 0
    out = [0]
    for x in w:
        q += 1 if x else -1
        out.append(q)
    return out


def ud(w):
    return tuple(i for i in range(len(w)-1) if w[i] == 0 and w[i+1] == 1)


def step(w, t, s):
    """0=upper, 1=lower; labels are 0-based positions."""
    c = sum(w)
    assert c > len(ud(w)) + s and c-t > s
    assert max(prefixes(w)) <= c-t
    low = [i for i, x in enumerate(w) if x]
    protected = tuple(low[:s])
    eligible = [i for i in low[s:]
                if (i == 0 or w[i-1] == 1)
                and (i == len(w)-1 or w[i+1] == 0)]
    assert eligible
    i = eligible[0]
    z = w[:i] + (0,) + w[i+1:]
    assert ud(z) == ud(w)
    assert tuple(j for j, x in enumerate(z) if x)[:s] == protected
    assert sum(z) == c-1
    assert max(prefixes(z)) <= c-1-t
    return z


def binary_tests():
    cases = moves = beyond = swaps = 0
    for a in range(1, 6):
        for b in range(a+1, 10):
            n = a+b
            for upper in combinations(range(n), a):
                u = set(upper)
                w = tuple(int(i not in u) for i in range(n))
                top = max(prefixes(w))
                for s in range(b-a):
                    for t in range(min(a, b)+1):
                        if top > b-t:
                            continue
                        cases += 1
                        z = w
                        for m in range(1, b-a-s+1):
                            z = step(z, t, s)
                            moves += 1
                            if 2*m > b-a:
                                beyond += 1
                            if m == b-a:
                                swaps += 1
                            assert sum(z) == b-m
    return cases, moves, beyond, swaps


def intervals(lengths, overlaps):
    """Canonical coordinates; place zero-overlap rows diagonally."""
    r = len(lengths)
    assert len(overlaps) == r-1 and all(x > 0 for x in lengths)
    lo = [0]*r
    hi = [0]*r
    hi[-1] = lengths[-1]-1
    for i in range(r-2, -1, -1):
        t = overlaps[i]
        assert 0 <= t <= min(lengths[i], lengths[i+1])
        lo[i] = hi[i+1]-t+1
        hi[i] = lo[i]+lengths[i]-1
    assert all(lo[i] >= lo[i+1] and hi[i] >= hi[i+1] for i in range(r-1))
    return tuple(zip(lo, hi))


def signature(rows):
    return tuple(tuple(sorted(
        [max(0, min(y for x, y in rows[i:i+k])
             - max(x for x, y in rows[i:i+k])+1)
         for i in range(len(rows)-k+1)], reverse=True))
        for k in range(1, len(rows)+1))


def dom(x, y):
    assert len(x) == len(y)
    for a, b in zip(x, y):
        total = 0
        for i in range(max(len(a), len(b))):
            total += (a[i] if i < len(a) else 0)-(b[i] if i < len(b) else 0)
            if total > 0:
                return False
    return True


@lru_cache(maxsize=1024)
def support(rows):
    """Independent exact linear-extension DP on the actual cells.
    A bit at index d records the descent mask d.
    At label k+1, appending a descent sets bit k-1 of that mask.
    """
    cells = tuple((i, j) for i, (lo, hi) in enumerate(rows)
                  for j in range(lo, hi+1))
    n = len(cells)
    index = {p: i for i, p in enumerate(cells)}
    pre = []
    for i, j in cells:
        p = 0
        for x, y in ((i-1, j), (i, j-1)):
            if (x, y) in index:
                p |= 1 << index[x, y]
        pre.append(p)
    states = {(0, -1): 1}
    for k in range(n):
        nxt = {}
        for (mask, last), bits in states.items():
            for v, (row, col) in enumerate(cells):
                if (mask >> v) & 1 or pre[v] & ~mask:
                    continue
                key = mask | (1 << v), row
                shift = (1 << (k-1)) if k and row > last else 0
                nxt[key] = nxt.get(key, 0) | (bits << shift)
        states = nxt
    ans = 0
    for bits in states.values():
        ans |= bits
    return ans


def transfer(rows, i, m):
    ans = list(rows)
    a, b = ans[i]
    c, d = ans[i+1]
    ans[i] = (a-m, b)
    ans[i+1] = (c, d-m)
    assert all(x <= y for x, y in ans)
    assert all(ans[j][0] >= ans[j+1][0] and ans[j][1] >= ans[j+1][1]
               for j in range(len(ans)-1))
    return tuple(ans)


def shape_tests():
    total = strict = exterior = triples = 0
    for r, cap in [(2, 5), (3, 4), (4, 3)]:
        for lengths in product(range(1, cap+1), repeat=r):
            choices = [range(min(a, b)+1) for a, b in zip(lengths, lengths[1:])]
            for overlaps in product(*choices):
                rows = intervals(lengths, overlaps)
                sig = signature(rows)
                for i in range(r-1):
                    a, b = lengths[i:i+2]
                    s = overlaps[i+1] if i+2 < r else 0
                    for m in range(1, b-a-s+1):
                        z = transfer(rows, i, m)
                        new = signature(z)
                        assert new[1] == sig[1]
                        assert dom(new, sig)
                        oldsup, newsup = support(rows), support(z)
                        assert oldsup & ~newsup == 0
                        if m < b-a:
                            assert newsup != oldsup
                            strict += 1
                        if s >= 2 or (i and overlaps[i-1] >= 2):
                            exterior += 1
                        if r >= 3 and any(sig[2]):
                            triples += 1
                        total += 1
    return total, strict, exterior, triples


def family_tests():
    # Direct supports for h=1,2,3; geometry for h=1,...,100.
    out = []
    for h in range(1, 101):
        b = intervals((h, h, 3*h, h), (h, h, h))
        a = transfer(b, 1, h)
        assert signature(b) == ((3*h, h, h, h), (h, h, h), (h, 0), (0,))
        assert signature(a) == ((2*h, 2*h, h, h), (h, h, h), (0, 0), (0,))
        if h <= 3:
            oldsup, newsup = support(b), support(a)
            assert oldsup & ~newsup == 0 and oldsup != newsup
            out.append((h, oldsup.bit_count(), newsup.bit_count()))
    return out


if __name__ == "__main__":
    print("Binary words: valid parameter/word cases, unit moves, beyond balance, full swaps:",
          *binary_tests())
    print("Independent cell-poset support DP: comparisons, strict by lengths, large exterior, old triples:",
          *shape_tests())
    print("Four-row family: exact overlap signatures h=1..100; direct support sizes (h, B_h, A_h):",
          family_tests())
    print("All exact checks passed. Finite checks illustrate, not replace, the proof.")
