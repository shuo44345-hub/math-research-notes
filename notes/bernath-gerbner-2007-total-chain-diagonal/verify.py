from math import comb
from fractions import Fraction


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def construction(n, r, i, printed=False):
    m = r if printed else r - 1
    return {a for a in range(1 << n)
            if i - m + 1 <= a.bit_count() <= i
            or (a & 1 and a.bit_count() <= i - m)}


def count_construction(n, r, i, printed=False):
    m = r if printed else r - 1
    return (sum(choose(n, j) for j in range(i-m+1, i+1))
            + sum(choose(n-1, j-1) for j in range(i-m+1)))


def heights(f, n):
    h = [0]*(1 << n)
    for a in sorted(f, key=int.bit_count, reverse=True):
        h[a] = 1 + max((h[b] for b in f if a != b and a & b == a), default=0)
    return h


def diagonal(f, n, r):
    h = heights(f, n)
    b = [a for a in f if h[a] >= r]
    return all(a & c for a in b for c in b)


def exact_exhaustive(n):
    rmax = n+2
    best = [0]*(rmax+1)
    for mask in range(1 << (1 << n)):
        f = {a for a in range(1 << n) if mask >> a & 1}
        h = heights(f, n)
        for r in range(1, rmax+1):
            if len(f) <= best[r]:
                continue
            b = [a for a in f if h[a] >= r]
            if all(a & c for a in b for c in b):
                best[r] = len(f)
    return best[1:]


def top(w, t, k):
    return sum(sorted(w[t:], reverse=True)[:k])


def harris(n, r):
    w = [choose(n, j) for j in range(n+1)]
    return max(Fraction(0), *(top(w, t, r-1)-Fraction(sum(w[t:]), 2)
                              for t in range(n+1))) + (1 << (n-1))


def ladder(n, r):
    w = [choose(n-1, j) for j in range(n)]
    return max(1 << (n-1), *(sum(w[:i])+top(w, i, r-1)+top(w, i, r-2)
                              for i in range(n)))


for n in range(1, 5):
    exact = exact_exhaustive(n)
    predicted = [max(count_construction(n, r, i) for i in range(1, n+1))
                 for r in range(1, n+3)]
    assert exact == predicted, (n, exact, predicted)
    for r in range(1, n+3):
        for i in range(1, n+1):
            f = construction(n, r, i)
            assert len(f) == count_construction(n, r, i)
            assert diagonal(f, n, r)
    print("n", n, "all families", 1 << (1 << n), "maxima r=1..n+2", exact)

# The published candidate need not be totally (3,3)-chain intersecting.
f = construction(3, 3, 3, printed=True)
assert all(a in f for a in (1, 3, 7, 2, 6))
assert not diagonal(f, 3, 3)
print("Printed construction: n=r=i=3, two 3-chains with disjoint bottoms")

cases = 0
for n in range(2, 101):
    for r in range(2, n+1):
        corrected = max(count_construction(n, r, i) for i in range(1, n+1))
        printed = max(count_construction(n, r, i, printed=True) for i in range(1, n+1))
        assert corrected == ladder(n, r)
        assert corrected <= harris(n, r) < printed
        cases += 1
print("Exact binomial and ladder comparisons:", cases, "pairs 2<=r<=n<=100")
for n in (8, 16, 32, 64, 100):
    r = 3
    corrected = max(count_construction(n, r, i) for i in range(1, n+1))
    printed = max(count_construction(n, r, i, printed=True) for i in range(1, n+1))
    half = 1 << (n-1)
    print("r=3 n=", n, "excesses exact/Harris/printed",
          corrected-half, harris(n, r)-half, printed-half)
print("PASS; examples and arithmetic only, not a computational proof.")
