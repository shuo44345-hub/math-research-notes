"""Exact illustrative checks for the semi-primitive transitive-rank bounds.

The theorem is proved in the note, using structural results from the cited
paper. These computations check the elementary rank examples and arithmetic;
they do not enumerate matrix spaces or substitute for the proof.
"""
from itertools import combinations, product


def choose2(n):
    assert n >= 0
    return n * (n - 1) // 2


def rank(rows, p):
    """Row rank over the prime field F_p."""
    if not rows:
        return 0
    a = [[x % p for x in row] for row in rows]
    m, n = len(a), len(a[0])
    h = 0
    for j in range(n):
        i = next((i for i in range(h, m) if a[i][j]), None)
        if i is None:
            continue
        a[h], a[i] = a[i], a[h]
        inv = pow(a[h][j], -1, p)
        a[h] = [inv * x % p for x in a[h]]
        for i in range(h + 1, m):
            t = a[i][j]
            if t:
                a[i] = [(x - t * y) % p for x, y in zip(a[i], a[h])]
        h += 1
        if h == m:
            break
    return h


def unit(n, i):
    return tuple(int(j == i) for j in range(n))


def wedge_matrix(z):
    """Matrix of x -> z wedge x in the standard exterior-square bases."""
    n = len(z)
    return [[z[i] * (j == k) - z[k] * (j == i) for j in range(n)]
            for i, k in combinations(range(n), 2)]


def matvec(M, x, p):
    return [sum(a * b for a, b in zip(row, x)) % p for row in M]


def transpose(M):
    return list(zip(*M))


def block_diag(A, B):
    return [row + [0] * len(B[0]) for row in A] + [
        [0] * len(A[0]) + row for row in B
    ]


def direct_sum_example(a, b, p):
    """Two fully regular exterior-product blocks of ranks a,b."""
    d, e = a + 1, b + 1
    n, m = d + e, choose2(d) + choose2(e)
    r = a + b
    assert p > r
    Z = []
    # Explicit rank-r operators: the kernels include every coordinate
    # vector in the corresponding block, and together span the domain.
    for i, j in product(range(d), range(e)):
        u, v = unit(d, i), unit(e, j)
        M = block_diag(wedge_matrix(u), wedge_matrix(v))
        assert len(M) == m and len(M[0]) == n
        assert rank(M, p) == r
        x, y = u + (0,) * e, (0,) * d + v
        assert matvec(M, x, p) == [0] * m
        assert matvec(M, y, p) == [0] * m
        Z.extend((x, y))
    assert rank(Z, p) == n  # spanning kernel witnesses

    # The span of all images is the target; all blocks' columns are
    # included below. Check also that their common kernel is trivial.
    basis = [
        block_diag(wedge_matrix(unit(d, i)), wedge_matrix((0,) * e))
        for i in range(d)
    ] + [
        block_diag(wedge_matrix((0,) * d), wedge_matrix(unit(e, j)))
        for j in range(e)
    ]
    assert rank([col for M in basis for col in transpose(M)], p) == m
    assert rank([row for M in basis for row in M], p) == n
    # For every fixed x with both blocks nonzero the evaluation image
    # has dimension r by the same exterior-product rank identity.
    # Check exact examples for coordinate vectors and more general x.
    samples = [
        unit(d, i) + unit(e, j) for i, j in product(range(d), range(e))
    ]
    samples += [
        (1,) * d + (1,) * e,
        tuple((i * i + 1) % p for i in range(n)),
        (0,) * n,
        unit(n, 0),
    ]
    for x in samples:
        k = rank([matvec(M, x, p) for M in basis], p)
        expected = (a if any(x[:d]) else 0) + (b if any(x[d:]) else 0)
        assert k == expected
    return n, m, r, len(samples)


for s in range(6, 1001):
    low = 1 + choose2(s - 1)
    high = s + 3 + choose2(s - 3)
    assert high - low == 7 - s
    assert max(low, high) == (12 if s == 6 else low)
    assert s - 2 <= 3 + choose2(s - 3)
    assert 1 + choose2(s - 3) <= 3 + choose2(s - 3)

for r in range(8, 1003):
    old = 6 + choose2(r - 2)
    ordinary = 4 + choose2(r - 2)
    assert r + 1 + choose2(r - 3) == ordinary
    assert r <= ordinary
    s = r - 2
    wide = max(1 + choose2(s - 1), s + 3 + choose2(s - 3))
    bound = max(ordinary, r + wide)
    assert bound == (20 if r == 8 else ordinary)
    assert old - bound == (1 if r == 8 else 2)
    if r in (8, 9):
        assert bound == (r + 1) ** 2 // 4

print("Wide-space bound arithmetic: 995 ranks")
print("Main bound arithmetic: 995 ranks")
for a, b, p in [(3, 3, 11), (3, 4, 11), (4, 4, 11), (4, 5, 11),
                (5, 5, 13)]:
    n, m, r, samples = direct_sum_example(a, b, p)
    print("F_%d exterior blocks: rank %d, width %d, target %d, "
          "%d exact evaluations; reduced/kernel-span PASS"
          % (p, r, n, m, samples))
print("Conjectured inequalities verified by the proof at ranks 8 and 9.")
print("All exact illustrative checks passed.")
