#!/usr/bin/env python3
"""Finite exact regressions for the q=1 Rains note; standard library only."""
from functools import lru_cache
from fractions import Fraction
from itertools import combinations
from math import comb, factorial


# Sparse integer polynomials in U,V,X,Y, with no external CAS.
ZERO = {}
ONE = {(0, 0, 0, 0): 1}
U, V, X, Y = [
    {tuple(int(i == j) for j in range(4)): 1} for i in range(4)
]


def add(a, b):
    c = a.copy()
    for e, v in b.items():
        c[e] = c.get(e, 0) + v
        if c[e] == 0:
            del c[e]
    return c


def scale(a, h):
    return {e: h * v for e, v in a.items() if h * v}


def mul(a, b):
    c = {}
    for e, v in a.items():
        for f, w in b.items():
            g = tuple(i + j for i, j in zip(e, f))
            c[g] = c.get(g, 0) + v * w
    return {g: v for g, v in c.items() if v}


def power(a, n):
    b = ONE
    for _ in range(n):
        b = mul(b, a)
    return b


def ev(p, values):
    total = 0
    for exponent, coefficient in p.items():
        for b, e in zip(values, exponent):
            coefficient *= b ** e
        total += coefficient
    return total


def diagonal(i):
    return add(add(X, Y), scale(add(U, V), i))


def lower(i):
    return scale(add(scale(mul(U, V), i - 1),
                     add(mul(U, X), mul(V, Y))), i)


@lru_cache(None)
def cont(m, r):
    if r == 0:
        return ONE
    if r == 1:
        return diagonal(m)
    j = m + r - 1
    return add(mul(diagonal(j), cont(m, r - 1)),
               scale(mul(lower(j), cont(m, r - 2)), -1))


def positive_cont(m, r):
    """Compute the positive recurrence independently of the continuant."""
    d = [ONE]
    for k in range(r):
        j = m + k
        entry = ZERO
        for a in range(k + 1):
            p = add(mul(X, power(V, a)), mul(Y, power(U, a)))
            entry = add(entry, scale(mul(p, d[k - a]),
                                      factorial(j) // factorial(j - a)))
        if m:
            h = ZERO
            for a in range(k + 2):
                h = add(h, mul(power(U, a), power(V, k + 1 - a)))
            entry = add(entry, scale(h, factorial(j) // factorial(m - 1)))
        d.append(entry)
    return d[-1]


def pmatrix(n):
    return [[diagonal(i) if i == j else lower(i) if j == i-1
             else ONE if j == i+1 else ZERO
             for j in range(n)] for i in range(n)]


def output(p):
    n = len(p)
    rows = [[ONE] + [ZERO] * (n - 1)]
    for _ in range(1, n):
        last = rows[-1]
        nex = []
        for j in range(n):
            value = ZERO
            for i in range(n):
                value = add(value, mul(last[i], p[i][j]))
            nex.append(value)
        rows.append(nex)
    return rows


def polynomial_minor_checker(matrix):
    @lru_cache(None)
    def det(rows, cols):
        if not rows:
            return ONE
        p = ZERO
        for pos, j in enumerate(cols):
            if matrix[rows[0]][j]:
                v = mul(matrix[rows[0]][j],
                        det(rows[1:], cols[:pos] + cols[pos + 1:]))
                p = add(p, scale(v, (-1) ** pos))
        return p
    return det


def minor_list(n):
    for k in range(1, n + 1):
        for r in combinations(range(n), k):
            for c in combinations(range(n), k):
                yield r, c


def determinant(a):
    """Exact scalar Laplace expansion (Fraction or int)."""
    if not a:
        return 1
    return sum((-1) ** j * v * determinant(
        [r[:j] + r[j + 1:] for r in a[1:]])
        for j, v in enumerate(a[0]) if v)


def normalized_parameters(xi, a, b, g, d):
    Xv = xi * a + g
    Yv = b + xi * d
    return (a + g) * Yv, (b + d) * Xv, Xv, Yv


def quoted_coefficients(i, xi, a, b, g, d):
    """Corollary 3.8, unscaled b_i^Z and lambda_i^Z at q=1."""
    D = a * b - g * d
    bnum = (xi*a + b + g + xi*d
            + i*((1+xi)*(a*b+g*d) + 2*(b*g+xi*a*d)))
    cnum = i*(xi*a+g)*(b+xi*d)*(
        (i-1)*(a+g)*(b+d) + a+b+g+d)
    return Fraction(bnum, D), Fraction(cnum, D*D)


def mix_unscaled(n, xi, a, b, g, d):
    """Use the unscaled recurrence to expand x^r in its monic basis."""
    bc = [quoted_coefficients(i, xi, a, b, g, d) for i in range(n)]
    out = [[Fraction(1)] + [Fraction(0)] * (n - 1)]
    for _ in range(1, n):
        p = out[-1]
        out.append([
            (p[j-1] if j else 0) + bc[j][0]*p[j]
            + (bc[j+1][1]*p[j+1] if j+1<n else 0)
            for j in range(n)
        ])
    return out


def pick(a, rows, cols):
    return [[a[i][j] for j in cols] for i in rows]


def safe_comb(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def partitions_from_indices(rows):
    """Increasing indices r'_i -> decreasing padded partition."""
    return tuple(reversed([r-i for i, r in enumerate(rows)]))


def old_xi1_product(r, c, a, b, g, d):
    """Cho et al. Prop. 5.8 normalized determinant at xi=q=1."""
    la = partitions_from_indices(r)
    mu = partitions_from_indices(c)
    if any(u > v for v, u in zip(la, mu)):
        return 0
    p = determinant([[safe_comb(i, j) for j in c] for i in r])
    A = a+b+g+d
    B = (a+g)*(b+d)
    n = len(r)
    for i, (v, u) in enumerate(zip(la, mu), 1):
        for j in range(u+1, v+1):
            p *= A+(j-i+n-1)*B
    return p


def run():
    n = 6
    n_cont = 0
    for m in range(8):
        for r in range(8):
            a = cont(m, r)
            assert a == positive_cont(m, r)
            assert all(v >= 0 for v in a.values())
            n_cont += 1

    T = pmatrix(n)
    O = output(T)
    dt = polynomial_minor_checker(T)
    do = polynomial_minor_checker(O)
    test_minors = list(minor_list(n))
    admitted = 0
    for r, c in test_minors:
        assert all(v >= 0 for v in dt(r, c).values())
        p = do(r, c)
        assert all(v >= 0 for v in p.values())
        if all(i >= j for i, j in zip(r, c)):
            admitted += 1
            binom = determinant([[safe_comb(i, j) for j in c] for i in r])
            assert binom > 0
            assert ev(p, (0, 0, 2, 3)) == binom*5**(sum(r)-sum(c))
            # Singular denominator evaluation: exact nonzero numerator.
            assert ev(p, normalized_parameters(1, 1, 1, 1, 1)) > 0
        else:
            assert p == ZERO

    # Rational-function identity checks, with both signs of D and xi=0.
    # Use direct evaluation of Eq. (5), rather than Eq. (8), for the
    # unscaled polynomials and mixed coefficients.
    data = [(2, 3, 5, 1, 2), (3, 1, 2, 3, 4),
            (0, 2, 7, 1, 3), (1, 2, 5, 1, 4),
            (1, 1, 3, 2, 4), (4, 3, 7, 0, 2)]
    n_scalar = n_old = 0
    for xi, a, b, g, d in data:
        D = a*b-g*d
        assert D != 0
        u, v, x, y = normalized_parameters(xi, a, b, g, d)
        for i in range(n):
            b0, c0 = quoted_coefficients(i, xi, a, b, g, d)
            assert ev(diagonal(i), (u, v, x, y)) == D*b0
            assert ev(lower(i), (u, v, x, y)) == D*D*c0
        S = mix_unscaled(n, xi, a, b, g, d)
        W = [[ev(p, (u, v, x, y)) for p in row] for row in O]
        for i in range(n):
            for j in range(i+1):
                assert W[i][j] == D**(i-j)*S[i][j]
        for r, c in test_minors:
            z = determinant(pick(W, r, c))
            h = sum(r)-sum(c)
            assert z == Fraction(D)**h * determinant(pick(S, r, c))
            n_scalar += 1
            if xi == 1:
                assert z == old_xi1_product(r, c, a, b, g, d)
                n_old += 1

    print("Exact finite regressions; these do not establish the theorem.")
    print(f"Continuant/positive recurrence equality: {n_cont} polynomials")
    print(f"Production/output coefficientwise minors: {len(test_minors)} each")
    print(f"Admissible nonzero minors (incl. singular D evaluation): {admitted}")
    print(f"Exact normalized/unscaled determinant identities: {n_scalar}")
    print(f"Prior xi=q=1 product identities: {n_old}")
    print("PASS")


if __name__ == "__main__":
    run()
