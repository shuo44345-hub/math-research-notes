"""Exact finite checks for the residue-inversion note, not the infinite proof."""
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial


def euler(m):
    a = [1]
    for size in range(2, m + 1):
        a = [(j + 1) * (a[j] if j < len(a) else 0)
             + (size - j) * (a[j-1] if j else 0)
             for j in range(size)]
    return a


def get(a, j):
    return a[j] if 0 <= j < len(a) else 0


def one_chord(n):
    e = euler(n-1)
    return [(j+1)*get(e,j) + (n-j+1)*get(e,j-2) for j in range(n+1)]


def edges(n,k):
    return [(u,v) for u in range(n) for v in range(u+1,n) if (v-u)%k == 1]


def unimodal(a):
    return a == a[::-1] and all(a[i] <= a[i+1] for i in range((len(a)-1)//2))


def subset_poly(n,k):
    pairs = edges(n,k)
    outs = [0]*n
    for u,v in pairs:
        outs[u] |= 1<<v
    # Base exceeds the number of permutations of any subset; every coefficient
    # is therefore a separate exact digit, including during additions.
    bits = factorial(n).bit_length()
    mask = (1<<bits)-1
    dp = [0]*(1<<n)
    dp[0] = 1
    for s in range(1, 1<<n):
        rem = s
        result = 0
        while rem:
            b = rem & -rem
            rem -= b
            u = b.bit_length()-1
            result += dp[s^b] << (bits*(s & outs[u]).bit_count())
        dp[s] = result
    packed = dp[-1]
    coef = [(packed>>(bits*i)) & mask for i in range(len(pairs)+1)]
    assert packed>>(bits*len(coef)) == 0
    assert sum(coef) == factorial(n)
    return coef


def brute(n,k):
    pairs = edges(n,k)
    a = [0]*(len(pairs)+1)
    for p in permutations(range(n)):
        a[sum(p[u] > p[v] for u,v in pairs)] += 1
    return a


central = []
for h in range(3,7):
    e = euler(2*h-2)
    b,c,d = (get(e,j) for j in (h-2,h-3,h-4))
    a = one_chord(2*h)
    diff = (h+2)**2*(c-d) - 2*(b-c)
    assert a[h]-a[h-1] == diff
    central.append(diff)
assert central == [5,1526,175602,24360204]
print('Even one-chord center differences:', *central)

formula_count = 0
for n in range(5,81):
    a = one_chord(n)
    assert sum(a) == factorial(n) and unimodal(a)
    formula_count += 1
print('Finite one-chord formula illustrations:', formula_count)

cases = direct = exact_one = 0
for n in range(4,13):
    for k in range(3,n):
        a = subset_poly(n,k)
        assert unimodal(a)
        cases += 1
        if n <= 7:
            assert a == brute(n,k)
            direct += 1
        if n == k+2:
            assert a == one_chord(n)
            exact_one += 1
        if k == n-1:
            assert a == euler(n)
print('Finite subset-DP pairs / brute crosschecks / formula crosschecks:', cases,direct,exact_one)

geometry = 0
for k in range(3,31):
    for s in range(2,k+2):
        n = k+s
        r = s-1
        L = k-s+3
        path = {(u,u+1) for u in range(r-1,k+1)}
        exterior = set(range(r)) | set(range(k+1,n))
        ext_edges = set(edges(n,k))-path
        assert len(path) == L
        assert len(edges(n,k)) == k+2*s-2
        assert len(ext_edges) == 3*s-5
        assert all(u in exterior and v in exterior for u,v in ext_edges)
        endpoint = (r-1,k+1)
        for v in exterior:
            degree = sum(v in edge for edge in ext_edges)
            assert degree + (v in endpoint) <= 3
        geometry += 1
print('Exterior graph geometry illustrations:', geometry)

# On a finite cyclic grid the modular map on the intermediate labels is a
# bijection for each fixed first endpoint. The ceiling identity remains exact.
grid = 5
mod_cases = 0
for L in range(2,6):
    for a in range(grid):
        for b in range(grid):
            seen = set()
            for mid in product(range(grid),repeat=L-1):
                labels = (a,)+mid+(b,)
                v = tuple((y-x)%grid for x,y in zip(labels,labels[1:]))
                D = sum(x>y for x,y in zip(labels,labels[1:]))
                assert sum(v) == b-a+grid*D
                assert D == -(-(a-b+sum(v[:-1]))//grid)
                seen.add(v[:-1])
                mod_cases += 1
            assert len(seen) == grid**(L-1)
print('Finite-grid modular path checks:', mod_cases)

# Rational sufficient bounds used in the continuous proof. The estimates of
# transcendental functions themselves are proved in the note, not sampled.
assert F(313,128)**2 < 6
assert F(4,5)*F(313,128)-F(118,64)-F(1,16) == F(1,20)
assert 3*F(16,9)*36*F(49,20)/8 < 59
assert F(17,16)**2/3 < 1 and F(64,13*3**13) < F(1,16)
assert F(2,3)*(F(5,2)+F(1,16)) < 2
assert F(4,3)*(3+F(1,16)) < 6
assert F(8,3)*(F(15,2)+F(1,16)) < 24
assert 576 == (3*8)**2
assert F(32768,2304) == F(128,9) > 14
assert F(32768,9216) == F(32,9) > 3
assert 2*F(2,5)**14 < F(1,1000)
assert 2*F(2,5)**3 < F(1,2)
assert -F(1,10)*(1-F(1,1000))+F(24,1000) < 0
assert F(128,9)-F(81,256) > 13 and F(5,2)**13 > 23040
assert F(9,4)*36 < 32768
assert F(4*(7+2)**2,7+1) > 40
print('Exact rational sufficient-constant comparisons: PASS')
print('All finite checks passed; infinite assertions are proved in the note.')
