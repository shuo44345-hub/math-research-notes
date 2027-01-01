"""Exact finite regressions for two threshold-flow positivity proofs."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from math import comb, factorial

ONE = {(0, 0): 1}
Q = {(1, 0): 1}
T = {(0, 1): 1}
NEG_M = {(0, 0): -1, (1, 0): 1, (0, 1): 1, (1, 1): -1}


def add(*polys):
    out = defaultdict(int)
    for p in polys:
        for e, c in p.items():
            out[e] += c
    return {e: c for e, c in out.items() if c}


def scale(p, c):
    return {e: c*v for e, v in p.items() if c*v}


def mul(p, r):
    out = defaultdict(int)
    for (i, j), c in p.items():
        for (u, v), d in r.items():
            out[i+u, j+v] += c*d
    return {e: c for e, c in out.items() if c}


def power(p, n):
    out = ONE
    for _ in range(n):
        out = mul(out, p)
    return out


def swap(p):
    return {(j, i): c for (i, j), c in p.items()}


def positive(p):
    return all(c > 0 for c in p.values())


@lru_cache(None)
def W(s):
    assert s >= 1
    return {(s-1-i, i): 1 for i in range(s)}


def mon(i, j):
    return {(i, j): 1}


@lru_cache(None)
def compositions(a, k):
    """All ordered weak compositions of a into k slots."""
    if k == 0:
        return ((),) if a == 0 else ()
    if k == 1:
        return ((a,),)
    return tuple((i,) + tail for i in range(a+1)
                 for tail in compositions(a-i, k-1))


@lru_cache(None)
def row_weight(nonnegative_row):
    pos = [x for x in nonnegative_row if x]
    assert pos
    out = power(NEG_M, len(pos)-1)
    for x in pos:
        out = mul(out, W(x))
    return out


def all_flows(adj, net):
    """Exact weighted flows, grouping only by incoming demands via memoizing.

    adj[i] lists lower-labeled possible destinations at vertex i.
    net is the positive outgoing-minus-incoming netflow at each nonsink.
    The sink (index 0) absorbs the total by conservation.
    """
    assert len(adj) == len(net)+1 and adj[0] == ()
    for i in range(1, len(adj)):
        assert tuple(sorted(set(adj[i]))) == adj[i]
        assert all(0 <= j < i for j in adj[i])
    assert all(a > 0 for a in net)

    @lru_cache(None)
    def recurse(demands):
        if not demands:
            return ONE
        i = len(demands)
        out = {}
        for row in compositions(demands[-1], len(adj[i])):
            left = list(demands[:-1])
            for to, x in zip(adj[i], row):
                if to:
                    left[to-1] += x
            out = add(out, mul(row_weight(row), recurse(tuple(left))))
        return out
    return recurse(tuple(net))


def complete(k):
    return tuple(tuple(range(i)) for i in range(k+1))


def split(k, m):
    return (tuple(tuple(range(i)) for i in range(k))
            + (tuple(range(k)),)*m)


def nested(k, counts):
    return (tuple(tuple(range(i)) for i in range(k))
            + tuple(tuple(range(j)) for j, c in enumerate(counts, 1) for _ in range(c)))


def core_formula(a, b):
    ans = mul(W(a), add(W(b), W(a+b)))
    for s in range(1, a):
        ans = add(ans, mul(NEG_M, mul(mul(W(s), W(a-s)), W(b+s))))
    return ans


def multinomial(v):
    d = factorial(sum(v))
    den = 1
    for i in v:
        den *= factorial(i)
    assert d % den == 0
    return d // den


def hook_grouped(k, m):
    """Delete m-1 vertices, retaining one for the complete residual graph."""
    out = {}
    for counts in compositions(m-1, k):
        # net order low-to-high: nonsink clique vertices then retained leaf.
        net = tuple(1+x for x in counts[1:]) + (1,)
        out = add(out, scale(all_flows(complete(k), net), multinomial(counts)))
    return out


def numerator_sum(m2, m3):
    p = {}
    for j in range(m3+1):
        h = {(2*(j-l), l): 1 for l in range(j+1)}
        p = add(p, scale(mul(power(add(ONE, Q), m3-j), h), comb(m3, j)))
    return mul(mul(Q, power(add(ONE, Q), m2+1)), p)


def all_subsets(m):
    for k in range(m+1):
        yield from combinations(range(1, m+1), k)


def numerator_words(m2, m3):
    out = {}
    for L in all_subsets(m3):
        ell = min(L)-1 if L else m3
        p = mul(mon(2*len(L)+1, 0), power(add(ONE, Q), m2+1+m3-len(L)-ell))
        out = add(out, mul(p, power(add(ONE, Q, T), ell)))
    return out


def divide_difference(p):
    """For the specified word expansion, this has nonnegative coefficients."""
    v = add(p, scale(swap(p), -1))
    out = {}
    for (i, j), c in v.items():
        if i > j:
            assert c > 0
            out = add(out, scale({(i-1-s, j+s): 1 for s in range(i-j)}, c))
    assert mul(add(Q, scale(T, -1)), out) == v
    return out


def core_sum(m2, m3):
    out = {}
    for u in range(m2+1):
        for c in compositions(m3, 3):
            # c destinations are sink, core vertex 1, core vertex 2.
            out = add(out, scale(core_formula(1+c[2], 1+c[1]+u),
                                 comb(m2, u)*multinomial(c)))
    return out


def main():
    for a in range(1, 7):
        for b in range(1, 7):
            assert all_flows(complete(2), (b, a)) == core_formula(a, b)
    print("core netflow formula: 36 exact ordered (a,b) cases")
    count = 0
    for k in range(1, 5):
        for m in range(1, 5):
            p = all_flows(split(k, m), (1,)*(k+m-1))
            assert p == hook_grouped(k, m) and positive(p) and p == swap(p)
            assert sum(p.values()) == (k+m)**(k-1)*k**(m-1)
            count += 1
    print("complete split: direct vs retained-leaf hook grouping, positivity, tree-count", count)
    count = 0
    for m2 in range(5):
        for m3 in range(5):
            a = numerator_sum(m2, m3)
            assert a == numerator_words(m2, m3)
            positive_formula = divide_difference(a)
            assert positive(positive_formula)
            assert positive_formula == core_sum(m2, m3)
            for m1 in (0, 1):
                p = all_flows(nested(3, (m1, m2, m3)), (1,)*(2+m1+m2+m3))
                assert p == positive_formula and p == swap(p)
                count += 1
    print("nested three-core: direct flow vs core sum vs positive word divided difference", count)
    count = 0
    for m2 in range(8):
        out = {}
        for j in range(m2+1):
            out = add(out, scale(W(j+1), comb(m2, j)))
        p = all_flows(nested(2, (2, m2)), (1,)*(3+m2))
        assert p == out and positive(p)
        count += 1
    print("two-core formula with pendants:", count)
    print("finite exact regressions PASS; unbounded proofs are in the note")


if __name__ == "__main__":
    main()
