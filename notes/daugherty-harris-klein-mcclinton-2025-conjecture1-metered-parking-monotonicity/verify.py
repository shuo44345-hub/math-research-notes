"""Exact finite illustrations for the three monotonicity regimes.
Run with Python 3 (standard library only). The note proves the infinite cases.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations, product
from math import comb, prod


def literal(word, n, t):
    parked = []
    for a in word:
        p = next((x for x in range(a, n + 1) if x not in parked), None)
        if p is None:
            return False
        parked.append(p)
        if len(parked) > t:
            parked.pop(0)
    return True


def distributions(n, t, horizon):
    d = {(): 1}
    yield d
    for _ in range(horizon):
        e = defaultdict(int)
        for q, ways in d.items():
            prev = 0
            for p in range(1, n + 1):
                if p not in q:
                    nxt = (q + (p,))[-t:] if t else ()
                    e[nxt] += ways * (p - prev)
                    prev = p
        d = dict(e)
        yield d


def counts(n, t, horizon):
    return [sum(d.values()) for d in distributions(n, t, horizon)]


def terminal_run(n, q):
    r = 0
    while n - r in q:
        r += 1
    return r


def step(v):
    return tuple(sum(v) - v[j] + (v[j+1] if j+1 < len(v) else 0)
                 for j in range(len(v)))


def separated(n, horizon):
    a = [1, n, n*n-1]
    for m in range(3, horizon+1):
        a.append((n-1)*a[-1]+(n-1)**2*a[-3])
    return a[:horizon+1]


def ratio_bound(n):
    ell = n-Q(2,n)+Q(1,n*n)
    return n-1+Q((n-1)**2)/ell**2


def wide_cutoff(t):
    return 4*t**3+2*t*comb(2*t,2)*(t+2)**2+(t+1)*(2*t+1)*(t+2)


def cycle_product(pi, h):
    q, r = divmod(h, len(pi))
    return prod(pi)**q*prod(pi[:r])


@lru_cache(None)
def short_tail(pi, h):
    if h == 0:
        return 1
    a, b, *tail = pi
    aa = (b, *tail, a)
    bb = (a, *tail, b)
    wa = a-b if a>b else a
    wb = b-a if b>a else b
    return wa*short_tail(aa,h-1)+wb*short_tail(bb,h-1)


# Literal preference words versus weighted parking-outcome transfers.
literal_cases = literal_words = 0
for n in range(1,5):
    for t in range(0,n+2):
        c = counts(n,t,6)
        for m in range(7):
            words = list(product(range(1,n+1), repeat=m))
            assert c[m] == sum(literal(w,n,t) for w in words)
            literal_cases += 1
            literal_words += len(words)
print("Literal versus weighted transfer:", literal_cases, "cases,", literal_words, "words")

# Exact states and tail induction in the near-capacity comparison.
state_cases = 0
for n in range(3,7):
    for pi in permutations(range(1,n+1)):
        for h in range(2*n+1):
            f, g = short_tail(pi,h), cycle_product(pi,h)
            assert f >= g
            if h and pi[0] < pi[1]:
                assert f > g
            state_cases += 1
print("Near-capacity tail states/horizons:", state_cases)

# Meter one versus all larger meters for illustrative finite rectangles.
comparison_cases = 0
for n in range(2,8):
    f = counts(n,1,14)
    for t in range(2,n+2):
        a = counts(n,t,14)
        for m in range(15):
            assert f[m] >= a[m]
            if m >= 3:
                assert f[m] > a[m]
            comparison_cases += 1
print("Meter-one comparisons:", comparison_cases)

# Arithmetic used in the all-m meter-one proof.
for n in range(5,1001):
    v2 = step(step((1,)*n))
    v3 = step(v2)
    c = Q(n)-Q(1,n-1)
    assert min(Q(y,x) for x,y in zip(v2,v3)) == c
    assert c > ratio_bound(n)
v = [(1,)*4]
for _ in range(6):
    v.append(step(v[-1]))
assert v[5] == (780,771,746,615)
assert v[6] == (2903,2887,2781,2297)
assert min(Q(y,x) for x,y in zip(v[5],v[6])) == Q(2903,780) > ratio_bound(4)
f = [1]+[sum(x) for x in v[:6]]
assert f == [1,4,15,56,209,780,2912]
assert separated(4,6) == [1,4,15,54,198,729,2673]
assert Q(5)-Q(1,4)-ratio_bound(5) == Q(23,3364)
assert Q(6)-Q(1,5)-ratio_bound(6) == Q(244,8405)
print("Meter-one exact vector/ratio checks: n=4,...,1000")

# The exact terminal-run identity and the two conditional hazard bounds.
hazard_cases = 0
for n in range(4,9):
    for t in range(1,min(4,n-2)):
        s = t+1
        d1 = list(distributions(n,t,8))
        d2 = list(distributions(n,s,8))
        up = (Q(t,n)+Q(t*comb(2*t,2)*(t+2)**2,n*n))*Q(n,n-t)**(2*t)
        low = Q(s,n)*Q(n-s-1,n)**(2*s-1)
        for j in range(s,8):
            f1, f2 = sum(d1[j].values()), sum(d2[j].values())
            l1 = Q(sum(c*terminal_run(n,q) for q,c in d1[j].items()),f1)
            l2 = Q(sum(c*terminal_run(n,q) for q,c in d2[j].items()),f2)
            assert Q(sum(d1[j+1].values()),f1) == n-l1
            assert Q(sum(d2[j+1].values()),f2) == n-l2
            assert l1 <= up and l2 >= low
            hazard_cases += 1
print("Exact conditional terminal-run/hazard checks:", hazard_cases)

# Sufficient cutoff arithmetic for an unbounded parameter theorem.
for t in range(1,1001):
    s = t+1
    b = wide_cutoff(t)
    assert 4*t*t <= b < 65*t**5
    n = b+1
    upper = Q(t,n)+Q(4*t**3+2*t*comb(2*t,2)*(t+2)**2,n*n)
    lower = Q(s,n)-Q(s*(2*s-1)*(s+1),n*n)
    assert lower > upper
print("Wide-street rational cutoff checks: t=1,...,1000")
print("All exact finite illustrations passed; unbounded statements are proved in the note.")
