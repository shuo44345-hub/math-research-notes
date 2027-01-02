"""Exact finite illustrations; the paper proves the results for all n."""
from fractions import Fraction as F
from functools import lru_cache
from math import factorial, gcd


def path_fusion():
    matrices = entries = 0
    for n in range(5, 73):
        N = n-1
        prev = [[0]*N for _ in range(N)]
        mat = [[int(i == j) for j in range(N)] for i in range(N)]
        for k in range(1, n):
            for i, row in enumerate(mat, 1):
                for j, v in enumerate(row, 1):
                    # Explicit path fusion support, also obtainable by
                    # reflection/cancellation in the paper's proof.
                    expected = int(abs(i-j)+1 <= k <=
                                   min(i+j-1, 2*n-i-j-1)
                                   and (i+j+k) % 2 == 1)
                    assert v == expected and v >= 0
                    entries += 1
            matrices += 1
            nxt = [[(mat[i-1][j] if i else 0)
                    + (mat[i+1][j] if i+1 < N else 0)-prev[i][j]
                    for j in range(N)] for i in range(N)]
            prev, mat = mat, nxt
        assert not any(v for row in mat for v in row)  # U_(n-1)
    print(f"Path Chebyshev: {matrices} matrices, {entries} exact entry checks.")


def modular_averaging():
    cases = active = inactive = direct = 0
    for n in range(5, 129):
        K = (n-1)//2
        for kappa in range(2, K+1):
            cases += 1
            if n % 2 and kappa % 2 == 0:
                # The central coefficient L=n has cos(L*t_k)=(-1)^k,
                # equality to 1 at the negative weight kappa.
                assert n % 2 == 1 and (n*kappa) % (2*n) == 0
                direct += 1
                continue
            d = gcd(kappa, 2*n)
            M, c = 2*n//d, kappa//d
            assert gcd(c, M) == 1 and 4*c < M
            Ls = [L for L in range(1, 2*n, 2) if (L*c-1) % M == 0]
            size = d if M % 2 == 0 else d//2
            step = M if M % 2 == 0 else 2*M
            assert len(Ls) == size and size*step == 2*n
            L0 = Ls[0]
            assert all((L*kappa-d) % (2*n) == 0 for L in Ls)
            assert Ls == [L0+j*step for j in range(size)]
            filt = size
            for k in range(K+1):
                # Geometric progression in exp(pi*i*L*k/n).
                assert (size*step*k) % (2*n) == 0
                if k % filt:
                    assert (step*k) % (2*n) != 0
                    inactive += 1
                    continue
                assert all(((L-L0)*k) % (2*n) == 0 for L in Ls)
                h = k//filt
                mod = M if M % 2 == 0 else 2*M
                u = (L0*h) % mod
                least = min(u, mod-u)
                assert (c*u-h) % M == 0
                assert 2*h < M or h == 0
                assert c*least >= h
                if k == kappa:
                    assert c*least == h  # equality in the envelope
                    assert least == (1 if M % 2 == 0 else 2)
                active += 1
            if c == 1:
                assert filt > 1 and 1 % filt != 0 and kappa != 1
    print(f"Modular envelopes: {cases} cases ({direct} direct central), "
          f"{active} active and {inactive} cancelled exact index checks.")


def atan_bounds(q, terms=30):
    s = sum((F((-1)**k, (2*k+1)*q**(2*k+1))
             for k in range(terms)), F(0))
    t = s + F((-1)**terms, (2*terms+1)*q**(2*terms+1))
    return min(s, t), max(s, t)


# Machin's identity pi=16 arctan(1/5)-4 arctan(1/239) and alternating series.
a, b = atan_bounds(5)
c, d = atan_bounds(239)
pi_lo = F(314159265358979323846, 10**20)
pi_hi = F(314159265358979323847, 10**20)
assert pi_lo < 16*a-4*d < 16*b-4*c < pi_hi


@lru_cache(maxsize=None)
def cos_bounds(t):
    """Bounds for cos(pi*t), 0<=t<=1, using rational Taylor enclosures."""
    assert 0 <= t <= 1
    if t == 0:
        return F(1), F(1)
    if t == 1:
        return F(-1), F(-1)
    lo, hi = t*pi_lo, t*pi_hi
    assert hi < 4
    lower = upper = F(0)
    terms = 20
    for j in range(terms):
        a = lo**(2*j)/factorial(2*j)
        b = hi**(2*j)/factorial(2*j)
        if j % 2:
            lower -= b
            upper -= a
        else:
            lower += a
            upper += b
    # The alternating Taylor terms decrease from this index onward.
    error = hi**(2*terms)/factorial(2*terms)
    assert hi*hi < (2*terms+1)*(2*terms+2)
    return lower-error, upper+error


def rational_cos_inside(left, right, fraction):
    """Choose an exact rational cosine with angle strictly inside the cell."""
    assert 0 <= left < right <= 1 and 0 < fraction < 1
    t = left + fraction*(right-left)
    a, b = cos_bounds(t)
    scale = 10**12
    r = F(((a+b)*scale/2).__floor__(), scale)
    # Cosine is strictly decreasing on [0,pi]; these disjoint enclosures
    # certify both angular inequalities without evaluating an arccos.
    assert cos_bounds(right)[1] < r < cos_bounds(left)[0]
    return r


def multiply(p, q):
    z = [F(0)]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            z[i+j] += a*b
    return z


def sample(n, r, terminal=False):
    m = (n+1)//2-2
    q = [F(1)]
    for j in range(1, m+1):
        cell = j-1 if j <= r else j+1
        assert cell % 2 == (j-1) % 2
        left, right = F(2*cell,n), min(F(2*(cell+1),n), F(1))
        if terminal and j == m:
            assert n % 2 and r == 0 and left < 1 < F(2*(cell+1),n)
            cos = F(-1)  # exact permitted terminal pi, not a grid boundary
        else:
            # Alternate unequal relative positions so not only regular spacing.
            cos = rational_cos_inside(left, right, F(1+(j+r)%2, 3))
        q = multiply(q, [F(1), -2*cos, F(1)])
    p = q if n % 2 else multiply(q, [F(1),F(1)])
    assert len(p) == n-2 and p == p[::-1] and p[0] == F(1)
    qminus = sum((-1)**j * v for j,v in enumerate(q))
    assert qminus >= 0
    if n % 2:
        assert sum((-1)**j*v for j,v in enumerate(p)) == qminus
    else:
        assert sum((-1)**j*v for j,v in enumerate(p)) == 0
        assert sum(j*(-1)**(j-1)*v for j,v in enumerate(p) if j) == qminus
    assert all(v > 0 for v in p) == (r == 0)
    return len(p)


def rational_samples():
    inside = outside = terminal = coefficients = 0
    for n in range(5, 31):
        m = (n+1)//2-2
        for r in range(m+1):
            coefficients += sample(n,r)
            if r:
                outside += 1
            else:
                inside += 1
        if n % 2:
            coefficients += sample(n,0,terminal=True)
            terminal += 1
    print(f"Rational cell samples: {inside} inside, {outside} outside, "
          f"{terminal} odd terminal; {coefficients} exact coefficients.")


if __name__ == "__main__":
    path_fusion()
    modular_averaging()
    rational_samples()
    print("PASS: exact finite fusion, modular residues and certified rational angle-cell samples.")
