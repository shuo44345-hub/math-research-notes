"""Exact finite regression checks for the infinite TP3 proof."""
from itertools import combinations, permutations
from math import comb, factorial

# A sparse polynomial in b,z0,z1,z2; all coefficients are exact integers.
ZERO_MONOMIAL = (0,) * 4


def constant(c):
    return {ZERO_MONOMIAL: c} if c else {}


def variable(i):
    return {tuple(int(i == j) for j in range(4)): 1}


def add(*terms):
    out = {}
    for term in terms:
        for mon, c in term.items():
            out[mon] = out.get(mon, 0) + c
    return {m: c for m, c in out.items() if c}


def scale(p, c):
    return {m: a*c for m, a in p.items() if a*c}


def mul(p, q):
    out = {}
    for m, c in p.items():
        for t, d in q.items():
            u = tuple(i+j for i, j in zip(m, t))
            out[u] = out.get(u, 0) + c*d
    return {m: c for m, c in out.items() if c}


def product(*p):
    out = constant(1)
    for q in p:
        out = mul(out, q)
    return out


def sign(pi):
    return (-1) ** sum(pi[i] > pi[j] for i in range(len(pi))
                       for j in range(i+1, len(pi)))


PERMS3 = [(p, sign(p)) for p in permutations(range(3))]


def poly_det3(M):
    return add(*(scale(product(*(M[i][p[i]] for i in range(3))), sg)
                 for p, sg in PERMS3))


b, z0, z1, z2 = [variable(i) for i in range(4)]
z = (z0, z1, z2)
one = constant(1)
r, s, t = [add(one, zi) for zi in z]
u = (b, one)
v = (mul(b, add(b, constant(2))), add(scale(b, 2), one), constant(2))


# Build coefficients of g_W(x), where W is a set of indices, and shift by x^d.
def row(W, d):
    coeff = [one]
    for i in sorted(W):
        rho = add(one, z[i])
        extended = [{} for _ in range(len(coeff)+1)]
        for j, p in enumerate(coeff):
            extended[j] = add(extended[j], p)
            extended[j+1] = add(extended[j+1], mul(p, rho))
        coeff = extended
    return [{} for _ in range(d)] + coeff


def local(U, L):
    Isets = [set(I) for i in range(2) for I in combinations(sorted(U), i)]
    Jsets = [set(J) for j in range(3) for J in combinations(sorted(U), j)]
    result = {}
    for I in Isets:
        for J in Jsets:
            if I | J != U:
                continue
            rows = [row(U, 0), row(U-I, 1), row(U-J, 2)]
            matrix = [[p[k] if k < len(p) else {} for k in L] for p in rows]
            weight = product(u[len(I)], v[len(J)],
                             *(z[i] for i in sorted(I)),
                             *(z[j] for j in sorted(J)))
            result = add(result, mul(weight, poly_det3(matrix)))
    return result


# Formulas (15)--(18), independently encoded from the displayed table.
pair = mul(z0, z1)
triple = product(z0, z1, z2)
sum2 = add(r, s)
sum3 = add(r, s, t)
rs = mul(r, s)
sum_pair3 = add(rs, mul(r, t), mul(s, t))
expected = [
    [product(b, b, add(b, constant(2))), {}, {}, {}],
    [mul(z0, add(scale(mul(b, b), 3), scale(mul(b, r), 2), b, r,
                 constant(-1))),
     product(z0, b, r, add(b, constant(2))), {}, {}],
    [scale(mul(pair, add(scale(b, 3), sum2, constant(-1))), 2),
     product(pair, add(scale(b, 2), one), sum2),
     scale(product(pair, rs, add(b, one)), 2),
     product(pair, rs, sum2)],
    [scale(triple, 6), scale(mul(triple, sum3), 2),
     scale(mul(triple, sum_pair3), 2), scale(product(triple, r, s, t), 6)]
]
n_table = 0
for size in range(4):
    for j, cols in enumerate(combinations(range(4), 3)):
        got = local(set(range(size)), cols)
        assert got == expected[size][j], (size, cols, got, expected[size][j])
        assert all(c > 0 for c in got.values())  # zero polynomial is allowed
        n_table += 1
assert n_table == 16
print(f"Exact multivariate local table identities: {n_table}; nonnegative coefficients: PASS")


# Independent associated-count recurrence; the shift n+k is applied afterward.
N = 12


def associated(cycle):
    H = [[0]*(N+1) for _ in range(2*N+1)]
    H[0][0] = 1
    for m in range(1, 2*N+1):
        for k in range(1, min(m//2, N)+1):
            H[m][k] = (m-1)*H[m-2][k-1] + ((m-1) if cycle else k)*H[m-1][k]
    return H


def shifted(cycle):
    A = [[0]*(N+1) for _ in range(N+1)]
    A[0][0] = 1
    for n in range(1, N+1):
        for k in range(1, n+1):
            A[n][k] = (n+k-1)*A[n-1][k-1] + ((n+k-1) if cycle else k)*A[n-1][k]
    return A


def det(M):
    d = len(M)
    if d == 1:
        return M[0][0]
    if d == 2:
        return M[0][0]*M[1][1]-M[0][1]*M[1][0]
    a, b, c = M[0]
    d, e, f = M[1]
    g, h, i = M[2]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


for cycle, label in [(True, "Cycle"), (False, "Subset")]:
    H, A = associated(cycle), shifted(cycle)
    entries = 0
    for n in range(N+1):
        for k in range(N+1):
            assert A[n][k] == H[n+k][k], (label, n, k)
            entries += 1
    counts = [0, 0, 0]
    positive = [0, 0, 0]
    for d in range(1, 4):
        indices = list(combinations(range(N+1), d))
        for I in indices:
            for J in indices:
                value = det([[A[i][j] for j in J] for i in I])
                # Index zero belongs to an isolated [1] direct summand.
                allowed = ((0 in I) == (0 in J) and
                           all(j <= i for i, j in zip(I, J)))
                assert (value > 0 if allowed else value == 0), (label, I, J, value)
                counts[d-1] += 1
                positive[d-1] += allowed
    assert counts == [comb(N+1, d)**2 for d in (1, 2, 3)]
    print(f"{label}: recurrence entries {entries}; minors {counts}; positive {positive}; PASS")
print("Verification complete (bounded regressions, not the infinite proof).")
