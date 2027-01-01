"""Exact arithmetic certificates and finite algebraic regression tests.

The proof text, not finite examples, supplies the analytic limiting arguments.
"""
from fractions import Fraction as Q
from itertools import product
from math import factorial


def exp_bounds(t, n=80):
    t = Q(t)
    assert 0 <= t < n + 2
    s = sum((t**k / factorial(k) for k in range(n + 1)), Q(0))
    err = t**(n + 1) / factorial(n + 1) / (1 - t / (n + 2))
    return s, s + err


def exp_negative(t):
    lo, hi = exp_bounds(t)
    return 1 / hi, 1 / lo


def sech_upper(t):
    lo, hi = exp_bounds(t)
    return 2 / (lo + 1 / hi)


def atan_bounds(x, n=30):
    assert 0 < x < 1
    s = sum(((-1)**k * x**(2*k+1) / (2*k+1) for k in range(n)), Q(0))
    next_sum = s + (-1)**n * x**(2*n+1) / (2*n+1)
    return min(s, next_sum), max(s, next_sum)


def check_constants():
    # Machin's identity with alternating-series interval bounds.
    pi_lo = 16 * atan_bounds(Q(1, 5))[0] - 4 * atan_bounds(Q(1, 239))[1]
    assert pi_lo > Q(157, 50)
    assert exp_negative(4)[1] < Q(19, 1000)
    assert exp_negative(4)[1] * (1 + exp_negative(4)[1]) < Q(19, 1000)
    assert 2 / (exp_bounds(4)[0] + 1) < Q(36, 1000)
    assert 2 / (exp_bounds(8)[0] + 1) < Q(1, 1000)
    assert exp_negative(2)[1]**2 < Q(14, 100)**2 * (1 - exp_negative(4)[1])
    assert 2 * (2 + Q(36, 1000)) * Q(19, 1000) / Q(999, 1000) < Q(78, 1000)
    assert exp_bounds(Q(78, 1000))[1] - 1 < Q(286, 1000)**2
    assert (Q(14, 100) + Q(286, 1000))**2 < 2 * pi_lo * Q(171, 1000)**2
    assert 1 - exp_negative(4)[1] > Q(99, 100)**2
    assert Q(56, 100) * (sech_upper(2) / Q(99, 100) + sech_upper(4)) < Q(175, 1000)
    assert Q(56, 100) * (sech_upper(4) / Q(99, 100) + sech_upper(6)) < Q(25, 1000)
    assert Q(1, 1) / (Q(48, 100) * exp_bounds(1)[0]) < 1
    assert exp_bounds(4)[0] > 49
    assert (exp_bounds(2)[0] - 1) / (exp_bounds(2)[0] + 1) > 1 / Q(132, 100)
    assert (exp_bounds(1)[1] - 1) / (exp_bounds(1)[1] + 1) < Q(47, 100)
    assert 1 + (Q(132, 100) + Q(47, 100))**2 < Q(21, 10)**2
    assert Q(25, 21)**4 > 2
    assert 2 * 66 * 2 * Q(42, 10) < 1110
    assert 22 * exp_negative(Q(10, 3))[1] < 1
    assert 484 / (6*pi_lo) + Q(1110, 22) < 77
    assert Q(231, 2) * exp_negative(6)[1] < Q(287, 1000)
    assert exp_bounds(1)[0] > 2 and exp_bounds(Q(42, 100))[0] > Q(3, 2)
    assert 2 * Q(42, 100) / pi_lo < Q(27, 100)
    assert (Q(1, 2)-Q(171, 1000)-Q(175, 1000)) + 3*(Q(1, 2)-Q(171, 1000)-Q(25, 1000)) == Q(1066, 1000)
    assert -Q(27, 100) + 4 * (Q(1066,1000) - 10/pi_lo - Q(287,1000)) > -Q(99,10)
    print("Exact exponential, arctangent, and rational comparisons: C_B > -9.9 certificate PASS")


def solve(matrix, rhs):
    rows = [[Q(v) for v in row] + [Q(b)] for row,b in zip(matrix,rhs)]
    n = len(rows)
    for col in range(n):
        pivot = next(r for r in range(col,n) if rows[r][col])
        rows[col],rows[pivot] = rows[pivot],rows[col]
        val = rows[col][col]
        rows[col] = [x/val for x in rows[col]]
        for r in range(n):
            if r != col:
                val = rows[r][col]
                rows[r] = [a-val*b for a,b in zip(rows[r],rows[col])]
    return [row[-1] for row in rows]


def check_moments():
    # u and v stand for the squared shallow and deep magnitudes. The linear
    # matching identity works for any 0<v<u<1, not only v=u**M.
    count=0
    for L in range(1,13):
        a = list(range(1,L+2))
        w = Q(1,2*(L+1))
        matrix = [[x**(2*j) for x in a] for j in range(L+1)]
        for u in (Q(1,10**8), Q(1,10**10), Q(1,10**12)):
            for v in (u**2,u**3,u**4):
                delta = solve(matrix, [(u**j-v**j)/4 for j in range(L+1)])
                assert sum(delta)==0
                assert all(w+d>0 for d in delta)
                for j in range(L+1):
                    expected = u**j/2 + sum(w*x**(2*j) for x in a)
                    actual = (u**j+v**j)/4 + sum((w+d)*x**(2*j) for w,d,x in [(w,d,x) for d,x in zip(delta,a)])
                    assert actual==expected
                count+=1
    print(f"Exact moment-matching regression pairs: {count} PASS")


# Arithmetic in Q(sqrt(2)), represented by ordered pairs of rational numbers.
def sub(a,b):
    return a[0]-b[0], a[1]-b[1]


def mul_scalar(a,b):
    return a[0]*b,a[1]*b


def sign(a):
    x,y=a
    if x==0: return (y>0)-(y<0)
    if y==0: return (x>0)-(x<0)
    if x>0 and y>0: return 1
    if x<0 and y<0: return -1
    compare = x*x - 2*y*y
    assert compare!=0
    return ((compare>0)-(compare<0)) * ((x>0)-(x<0))


def cross(o,a,b):
    return sub(mul_scalar(sub(b[1],o[1]),a[0]-o[0]),
               mul_scalar(sub(a[1],o[1]),b[0]-o[0]))


def lower_hull(exponents):
    h=[]
    for i,e in enumerate(exponents):
        p=(i,e)
        while len(h)>=2 and sign(cross(h[-2], h[-1], p))<=0:
            h.pop()
        h.append(p)
    return [p[0] for p in h]


def check_hulls():
    deep=(2,1)
    medium=(1,0)
    high=(0,0)
    p_count=0
    edge_count=0
    for m in range(1,12):
        assert lower_hull([medium]*m+[high]) == [0,m]
        for pattern in product((medium,deep), repeat=m):
            hull=lower_hull(list(pattern)+[high])
            middle=next((i for i,e in enumerate(pattern) if e==medium),None)
            two=(pattern[0]==deep and middle is not None and 0<middle<m
                 and sign(sub(mul_scalar(deep,m-middle),(m,0)))>0)
            assert hull==([0,middle,m] if two else [0,m])
            assert sum(j-i for i,j in zip(hull,hull[1:]))==m
            # Endpoints with fair signs: each edge contributes one positive
            # binomial root precisely when signs differ.
            n_edges=len(hull)-1
            total=0
            for signs in product((-1,1),repeat=len(hull)):
                total+=sum(a!=b for a,b in zip(signs,signs[1:]))
            assert Q(total,2**len(hull))==Q(n_edges,2)
            p_count+=1
            edge_count+=n_edges
    assert lower_hull([deep,medium,high])==[0,1,2]
    assert 2*Q(1,4)*Q(1,4)*Q(1,2)==Q(1,16)>Q(1,32)
    print(f"Exact Q(sqrt(2)) lower-hull regressions: {p_count} patterns, {edge_count} edges PASS")
    print("Explicit strict separation event: limiting difference >= 1/16 PASS")


if __name__=="__main__":
    check_constants()
    check_moments()
    check_hulls()
