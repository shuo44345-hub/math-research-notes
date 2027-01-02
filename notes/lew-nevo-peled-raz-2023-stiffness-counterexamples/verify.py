"""Exact arithmetic checks for the stiffness counterexample family.

No numerical eigensolver or third-party package is used. The proof gives
the all-n estimates; the finite matrix checks independently replay them.
"""
from fractions import Fraction as F
from itertools import combinations


def add(*polys):
    out = [0] * max(map(len, polys))
    for p in polys:
        for i, a in enumerate(p):
            out[i] += a
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out)


def mul(*polys):
    out = (1,)
    for p in polys:
        nxt = [0] * (len(out) + len(p) - 1)
        for i, a in enumerate(out):
            for j, b in enumerate(p):
                nxt[i+j] += a*b
        out = tuple(nxt)
    return out


def polynomial_check():
    # Coefficients in increasing degree; common denominator
    # D = 2*k*(k+1)^2*(3*k+2).
    k, kp, km, v = (0, 1), (1, 1), (-1, 1), (2, 3)
    D = mul((2,), k, kp, kp, v)
    ad = mul((3, 7, 6), v)
    ao = mul((-3, -5), v)
    bd = mul((4,), k, (5, 9, 6))
    bo = mul((-4,), k, (1, 3))
    c = mul((-4,), k, v)
    lhs = add(mul(k, ad), ao, mul((2,), bd), mul(km, bo),
              mul((2,), kp, c), mul((-3,), D))
    rhs = mul((-3,), kp, km, (-2, 1))
    assert lhs == rhs
    return lhs


def inverse(H):
    n = len(H)
    A = [list(map(F, row)) + [F(i == j) for j in range(n)]
         for i, row in enumerate(H)]
    for i in range(n):
        j = next(j for j in range(i, n) if A[j][i])
        A[i], A[j] = A[j], A[i]
        p = A[i][i]
        A[i] = [x/p for x in A[i]]
        for j in range(n):
            if j != i:
                p = A[j][i]
                A[j] = [x-p*y for x, y in zip(A[j], A[i])]
    assert all(A[i][j] == (i == j)
               for i in range(n) for j in range(n))
    return [row[n:] for row in A]


def group_inverse(n):
    k = n-2
    ad = F(6*k*k+7*k+3, 2*k*(k+1)**2)
    ao = -F(5*k+3, 2*k*(k+1)**2)
    bd = F(2*(6*k*k+9*k+5), (k+1)**2*(3*k+2))
    bo = -F(2*(3*k+1), (k+1)**2*(3*k+2))
    c = -F(2, (k+1)**2)
    return [[(ad if i == j else ao) if i < 2 and j < 2
             else (bd if i == j else bo) if i >= 2 and j >= 2
             else c for j in range(n)] for i in range(n)]


def delta(n):
    k = n-2
    return F((k-2)*(k-1), 6*k*(k+1)*(3*k+2))


def constants(n):
    q = n*(n-1)//2
    C = F(n*q, 4) + F(q*q, 2*(n-2))
    t = delta(n)/(2*C)
    assert 0 < t < F(1, 10)
    deficit = delta(n)*t-C*t*t
    assert deficit == delta(n)*t/2 > 0
    return C, t, deficit


def matrix_check(n):
    s = [1, 1] + [2]*(n-2)
    E = list(combinations(range(n), 2))
    q = len(E)
    d = [s[i]+s[j] for i, j in E]
    h = [[sum(F(1, z) for e, z in zip(E, d) if i in e and j in e)
          for j in range(n)] for i in range(n)]
    K = inverse(h)
    assert K == group_inverse(n)
    assert all(sum(h[i][r]*K[r][j] for r in range(n)) == (i == j)
               for i in range(n) for j in range(n))
    # Direct summation of the residual derivative trace, using the full
    # edge-pair formula, not the cancellation simplification.
    target = (0, 2)
    def mark(e):
        return int(e == target)
    corr = F(0)
    nterms = 0
    for e, a in zip(E, d):
        for f, b in zip(E, d):
            if e == f:
                c = F(mark(e))
            elif len(set(e) & set(f)) == 1:
                opposite = tuple(sorted(set(e) ^ set(f)))
                c = F(mark(e)+mark(f)-mark(opposite), 2)
            else:
                c = F(0)
            if c:
                Nij = sum(K[i][j] for i in e for j in f)
                corr += c*Nij/(a*b)
                nterms += 1
    deriv = corr-F(1, 3)
    assert deriv == -delta(n)
    # A second route via group inverse entries and third-vertex cancellation.
    ad, ao, bd, bo, c = K[0][0], K[0][1], K[2][2], K[2][3], K[0][2]
    k = n-2
    assert corr == (k*ad+ao+2*bd+(k-1)*bo+2*(k+1)*c)/9
    assert q >= n and nterms > 0
    C, t, deficit = constants(n)
    if n == 5:
        assert deriv == -F(1, 396)
        small = F(1, 100000)
        assert delta(n)*small-C*small*small > 0
    return deriv, corr, q


def main():
    coeffs = polynomial_check()
    print("symbolic common-denominator identity:", coeffs)
    for n in range(5, 21):
        deriv, corr, q = matrix_check(n)
        print(f"n={n}: edges={q}, trace correction={corr}, derivative={deriv}")
    for n in range(5, 10001):
        constants(n)
    C, t, deficit = constants(5)
    small = F(1, 100000)
    print("n=5: C =", C, "; prescribed t =", t)
    print("n=5: prescribed certified deficit =", deficit)
    print("n=5: t=1/100000 certified deficit =", delta(5)*small-C*small*small)
    print("positive rational parameters and deficits: n=5..10000")
    print("PASS: exact polynomial, independent matrix and strict-gap checks")


if __name__ == "__main__":
    main()
