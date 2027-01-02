from fractions import Fraction as Q
from itertools import combinations

# Exact finite illustrations, not the proof of the eventual assertion.
def graph(a, b):
    n = a+b+4
    adj = [set() for _ in range(n)]
    def edge(u, v):
        adj[u].add(v)
        adj[v].add(u)
    for u, v in combinations(range(4), 2):
        edge(u, v)
    for u in range(4, 4+a):
        for v in range(3):
            edge(u, v)
    for u in range(4+a, n):
        edge(u, 3)
    return adj

def count_paths(adj, k):
    def visit(u, used, r):
        if r == 1:
            return 1
        return sum(visit(v, used | (1 << v), r-1)
                   for v in adj[u] if not used & (1 << v))
    ans = sum(visit(u, 1 << u, k) for u in range(len(adj)))
    assert ans % 2 == 0
    return ans//2

def has_path(adj, k):
    def visit(u, seen, r):
        if r == 1:
            return True
        return any(visit(v, seen | (1 << v), r-1)
                   for v in adj[u] if not seen & (1 << v))
    return any(visit(u, 1 << u, k) for u in range(len(adj)))

def falling(a):
    return a*(a-1)*(a-2)

def f(n, a):
    return 6*(n-4-a)*falling(a)

def opt(n):
    return (3*(n-4)-1)//4+1

cnt = 0
for a in range(3, 10):
    for b in range(1, 5):
        adj = graph(a, b)
        assert count_paths(adj, 8) == 6*b*falling(a)
        assert not has_path(adj, 9)
        cnt += 1
print("Complete candidate examples:", cnt)

# The maximizer follows from the algebraic ratio, not finite search.
for n in range(8, 1001):
    a = opt(n)
    values = [(f(n, j), j) for j in range(3, n-4)]
    vmax = max(v for v, j in values)
    assert f(n, a) == vmax
    ties = [j for v, j in values if v == vmax]
    assert ties == ([a-1, a] if (3*(n-4)-1) % 4 == 0 else [a])
print("Discrete optimizer checks, n=8..1000:", 993)

# Illustrate that forbidden additions outside the four-vertex core
# make a nine-vertex path when the available common pools are large.
a, b = 10, 10
base = graph(a, b)
assert not has_path(base, 9)
# AA, BB, AB, special center to A, ordinary core to B
for u, v in [(4, 5), (14, 15), (4, 14), (3, 4), (0, 14)]:
    adj = [set(s) for s in base]
    assert v not in adj[u]
    adj[u].add(v)
    adj[v].add(u)
    assert has_path(adj, 9)
print("Forbidden attachment examples:", 5)

c = Q(81, 128)
rho = Q(8, 27)+Q(1, 4)+Q(27, 1024)
assert 6*Q(3, 4)**3*Q(1, 4) == c
assert Q(4, 27)+Q(1, 4)+Q(27, 1024)+Q(4, 27) == rho
assert max(Q(2, 3)*c, Q(1, 3)*c, rho) == rho < c
print("Sharp coefficient:", c)
print("Strict-gap coefficient:", rho)
print("Coefficient gap:", c-rho)

# Check the merging inequality for the two smallest weights in
# small integer partitions; the proof is the direct identity.
def pairsquare(xs):
    return sum(x*x*y*y for x, y in combinations(xs, 2))
checked = 0
for a in range(1, 10):
    for b in range(a, 10):
        for c0 in range(b, 10):
            for d in range(c0, 10):
                xs = [a,b,c0,d]
                assert pairsquare([a+b,c0,d]) >= pairsquare(xs)
                assert 16*pairsquare(xs) <= sum(xs)**4
                checked += 1
print("Pair-mass merge examples:", checked)
print("All exact illustrative checks passed.")
