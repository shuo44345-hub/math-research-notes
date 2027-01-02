#!/usr/bin/env python3
"""Exact finite checks for the cross-minor and image-group arguments."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product, permutations
from math import prod

def bits(n):
    return list(product((-1, 1), repeat=n))

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def mv(A, x, m):
    return tuple(dot(row, x) % m for row in A)

def det(A):
    n = len(A)
    return sum((-1)**sum(p[i] > p[j] for i in range(n) for j in range(i+1, n))
               * prod(A[i][p[i]] for i in range(n))
               for p in permutations(range(n)))

def selected(A, rows, cols):
    return tuple(tuple(A[i][j] for j in cols) for i in rows)

def test_fibers(A, m, rows, cols):
    # Laplace and the Boolean-fiber bound on each row subset.
    b = len(A[0])
    Z = bits(b)
    total = 0
    assert det(selected(A, rows, cols)) % m
    for j in range(1, len(rows)+1):
        for I in combinations(rows, j):
            assert any(det(selected(A, I, J)) % m
                       for J in combinations(cols, j))
            counts = Counter(tuple(dot(A[i], z) % m for i in I) for z in Z)
            assert max(counts.values()) <= 2**(b-j)
            total += 1
    return total

minor_cases = subsets = composite_nonunits = match_cases = singular_matches = 0
from math import gcd
for m in (3, 5, 9, 15):
    for a, b, c, d in product(range(m), repeat=4):
        A = ((a, b), (c, d))
        D = (a*d-b*c) % m
        if D:
            minor_cases += 1
            composite_nonunits += gcd(D, m) > 1
            # For the full 2 x 2 pivot the subset assertion is exactly these
            # three fiber cardinalities. No floating-point norm is involved.
            subsets += test_fibers(A, m, (0, 1), (0, 1))
        if not ((a and d) or (b and c)):
            continue
        match_cases += 1
        singular_matches += D == 0
        if not (a and b and c and d):
            # Row/column permutations can take the nonzero matching to the
            # diagonal and the possible missing edge to the lower corner.
            assert any((M := selected(A, I, J))[0][0] and M[1][1]
                       and not M[1][0]
                       for I in permutations(range(2))
                       for J in permutations(range(2)))
        else:
            for x, z in product(bits(2), repeat=2):
                diff = tuple(xi-zi for xi, zi in zip(x, z))
                image = tuple(sum(diff[i]*A[i][j] for i in range(2)) % m
                              for j in range(2))
                changed = sum(t != 0 for t in diff)
                if changed == 1:
                    assert all(image)
                elif changed == 2:
                    sign_equal = all((A[0][j]-A[1][j]) % m == 0 for j in range(2))
                    sign_opp = all((A[0][j]+A[1][j]) % m == 0 for j in range(2))
                    if not (sign_equal or sign_opp):
                        assert any(image)
                    elif (diff[0] == diff[1] and sign_equal) or (
                            diff[0] == -diff[1] and sign_opp):
                        assert all(image)
print("2x2 nonzero minors, row-subset tests, nonunit determinants:",
      minor_cases, subsets, composite_nonunits)
print("2x2 support-match cases, zero determinants:", match_cases, singular_matches)

examples = (
    (9, ((3, 0, 4, 2), (0, 1, 0, 3), (0, 0, 1, 5)), (0, 1, 2), (0, 1, 2)),
    (15, ((2, 3, 0), (0, 5, 1), (0, 0, 1)), (0, 1, 2), (0, 1, 2)),
    (5, ((1, 1, 2), (1, 2, 4), (2, 1, 3), (3, 2, 1)), (0, 1), (0, 1)),
)
print("Rectangular/higher selected-minor subset tests:",
      sum(test_fibers(A, m, rows, cols) for m, A, rows, cols in examples))

def cyclic_mult(a, b, m):
    out = [0]*m
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[(i+j) % m] += x*y
    return out

def exponents(t, m):
    a = [0]*m
    for k, v in t:
        a[k % m] += v
    return a

# Formula (3) before dividing by 2^a: 2 cos is the signed-angle pair.
gram_tests = 0
for m, A, _, _ in examples:
    a, b = len(A), len(A[0])
    for y, z in product(bits(b), repeat=2):
        w = mv(A, tuple(zi-yi for yi, zi in zip(y, z)), m)
        direct = exponents(((dot(x, w), 1) for x in bits(a)), m)
        factored = [1]+[0]*(m-1)
        for v in w:
            factored = cyclic_mult(factored, exponents(((v, 1), (-v, 1)), m), m)
        assert direct == factored
        gram_tests += 1
print("Exact cyclic group-ring Gram product identities:", gram_tests)

# Example of the upper-block composition: diagonal blocks of sizes 1 and 2.
B = ((3, 1, 2), (0, 1, 1), (0, 1, 1))
block_tests = 0
for x, y in product(bits(3), repeat=2):
    first = x[0]*(B[0][0]*y[0]+B[0][1]*y[1]+B[0][2]*y[2])
    second = sum(x[i]*B[i][j]*y[j] for i in (1, 2) for j in (1, 2))
    assert first+second == sum(x[i]*B[i][j]*y[j] for i in range(3) for j in range(3))
    assert 2**(1+2) == 2**3
    block_tests += 1
print("Exact block composition label and normalization identities:", block_tests)

# Polynomial operations over Z for primitive root identities.
def trim(a):
    a = list(a)
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a

def divmod_monic(a, b):
    a, b = trim(a), trim(b)
    assert b[-1] == 1
    q = [0]*max(1, len(a)-len(b)+1)
    while len(a) >= len(b) and a != [0]:
        i, c = len(a)-len(b), a[-1]
        q[i] = c
        for j, v in enumerate(b):
            a[i+j] -= c*v
        a = trim(a)
    return trim(q), a

@lru_cache(None)
def cyclo(n):
    a = [-1]+[0]*(n-1)+[1]
    for d in range(1, n):
        if n % d == 0:
            a, rem = divmod_monic(a, cyclo(d))
            assert rem == [0]
    return tuple(a)

def remainder(a, n):
    return divmod_monic(a, cyclo(n))[1]

# Identity (11), multiplied by m^(2n), without real/complex approximations.
fcoef_cases = orders = 0
for m, A in (
        (3, ((1, 1, 1), (1, 1, 1), (1, 1, 1))),
        (5, ((0, 1), (1, 0))),
        (5, ((1, 2), (2, 4))),
        (9, ((3, 0), (0, 1))),
        (9, ((3, 3), (3, 3))),
        (15, ((3, 0), (0, 5))),
        (15, ((0, 0), (0, 0)))):
    n = len(A)
    U = list(product(range(m), repeat=n))
    H = {mv(A, x, m) for x in U}
    prev = 1
    ds = []
    for i in range(1, n+1):
        prefixes = {h[:i] for h in H}
        assert len(prefixes) % prev == 0
        d = len(prefixes)//prev
        assert m % d == 0
        fibers = Counter(h[:i-1] for h in prefixes)
        assert set(fibers.values()) == {d}
        ds.append(d)
        prev = len(prefixes)
        orders += 1
    assert prod(ds) == len(H)
    vals = [dot(x, mv(A, x, m)) % m for x in U]
    for xi in U:
        P = exponents(((v-dot(xi, u), 1) for u, v in zip(U, vals)), m)
        conjugate = [P[(-j) % m] for j in range(m)]
        square = cyclic_mult(P, conjugate, m)
        target = m**(2*n)//len(H) if xi in H else 0
        square[0] -= target
        assert remainder(square, m) == [0]
        fcoef_cases += 1
print("Exact squared Fourier coefficient identities, projection orders:",
      fcoef_cases, orders)

# Identities for coset sine means with a primitive (4m)-th root.
sine_tests = 0
for m in (3, 5, 7, 9, 15, 21, 25):
    N = 4*m
    for d in range(1, m+1):
        if m % d:
            continue
        q = m//d
        assert q % 2 == 1
        for a in range(m):
            rs = sorted((2*(a+j*q)) % m for j in range(d))
            t = rs[0]
            assert 0 <= t < q
            assert rs == [t+j*q for j in range(d)]
            assert abs(2*t-q) >= 1
            left = exponents(((2*r, 1) for r in rs), N)
            right = exponents(((-2*r, 1) for r in rs), N)
            four_sine = cyclic_mult([x-y for x, y in zip(left, right)],
                                     exponents(((q, 1), (-q, -1)), N), N)
            two_cos = exponents(((2*t-q, 2), (q-2*t, 2)), N)
            assert remainder([x+y for x, y in zip(four_sine, two_cos)], N) == [0]
            sine_tests += 1
print("Cyclotomic sine sums and exact midpoint checks:", sine_tests)

# The determinant tI-M in (7), as identity in the indeterminate rho.
# ascending coefficients: 2 rho * (rho^2+2rho-1) -4 rho^4
def mul(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c
P = mul([0, 2], [-1, 2, 1])
P += [0]*(5-len(P))
P[4] -= 4
assert P == mul(mul(mul([0, 2], [1, -1]), [-1, 2]), [1, 1])
print("Exact comparison determinant polynomial:", P)

ghost_tests = 0
for n in (1, 3, 5):
    m = 9
    fields = tuple((i*i+1) % m for i in range(n))
    for A in (tuple(tuple((i+j+1) % m if i != j else 0
                          for j in range(n)) for i in range(n)),
              tuple(tuple(1 if abs(i-j) == 1 else 0
                          for j in range(n)) for i in range(n))):
        P = [0]*m
        F = [0]*m
        for x in bits(n):
            q = dot(x, mv(A, x, m))
            l = dot(fields, x)
            weight = prod(x)
            P[(q+l) % m] += weight
            for s in (-1, 1):
                F[(q+s*l) % m] += s*weight
        assert F == [2*v for v in P]
        ghost_tests += 1
print("Odd-homogenization exact signed-histogram examples:", ghost_tests)

def rank(A, p):
    M = [list(row) for row in A]
    i = 0
    for j in range(len(M[0])):
        pivot = next((k for k in range(i, len(M)) if M[k][j] % p), None)
        if pivot is None:
            continue
        M[i], M[pivot] = M[pivot], M[i]
        v = pow(M[i][j] % p, -1, p)
        M[i] = [z*v % p for z in M[i]]
        for k in range(i+1, len(M)):
            v = M[k][j]
            M[k] = [(z-v*w) % p for z, w in zip(M[k], M[i])]
        i += 1
        if i == len(M):
            break
    return i

rank_cases = 0
for p in (3, 5):
    for n in (2, 3, 4, 5):
        for diag in product(range(p), repeat=n):
            A = tuple(tuple(diag[i] if i == j else (1+int(abs(i-j)==1)) % p
                            for j in range(n)) for i in range(n))
            assert rank(A, p) >= n-2
            rank_cases += 1
print("Prime-field diagonal completion rank examples:", rank_cases)
assert all(abs(4*((m+1)//4)-m) == 1 for m in range(3, 100, 2))
print("Sharp pair coefficient grid checks: 49")
print("All finite checks passed; unbounded claims use the proofs.")
