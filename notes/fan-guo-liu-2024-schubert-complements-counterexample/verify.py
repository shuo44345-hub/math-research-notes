#!/usr/bin/env python3
"""Exact certificates for the Schubert-complement note. Standard library only."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, chain


def code(w):
    return tuple(sum(a > b for b in w[i + 1:]) for i, a in enumerate(w))


def swap(w, i):
    """Swap positions i and i+1, zero-based."""
    v = list(w)
    v[i], v[i + 1] = v[i + 1], v[i]
    return tuple(v)


def difference(f, i):
    """Apply (f - s_i f)/(x_i - x_{i+1}) over Z, zero-based i."""
    result = Counter()
    for alpha, coeff in f.items():
        a, b = alpha[i:i + 2]
        sign = 1 if a > b else -1
        for t in range(abs(a - b)):
            beta = list(alpha)
            beta[i] = max(a, b) - 1 - t
            beta[i + 1] = min(a, b) + t
            result[tuple(beta)] += sign * coeff
    return {a: c for a, c in result.items() if c}


@lru_cache(None)
def schubert(w):
    """Recursive definition starting only at the longest permutation."""
    n = len(w)
    for i in range(n - 1):
        if w[i] < w[i + 1]:
            return difference(schubert(swap(w, i)), i)
    return {tuple(range(n - 1, -1, -1)): 1}


def pad(w, n):
    assert n >= len(w)
    return w + tuple(range(len(w) + 1, n + 1))


def complement(f, mu):
    result = {}
    for alpha, c in f.items():
        beta = tuple(a - b for a, b in zip(mu, alpha))
        assert all(x >= 0 for x in beta)
        result[beta] = c
    return result


def product_form(n, target=False):
    """Explicit h2 times e2 or h1, times the stated monomial."""
    result = {}
    for j in range(3):
        for B in combinations(range(2, 5), 1 if target else 2):
            a = [0] * n
            base = 3 if target else 2
            a[0], a[1] = base + j, base + 2 - j
            for i in B:
                a[i] += 1
            result[tuple(a)] = 1
    return result


def descending_chain(w, steps):
    f = schubert(w)
    assert len(f) == 1 and f == {code(w): 1}
    for i in steps:
        i -= 1
        assert w[i] > w[i + 1]
        w = swap(w, i)
        f = difference(f, i)
        assert f == schubert(w)
    return w, f


def decode(c):
    available = list(range(1, len(c) + 1))
    return tuple(available.pop(i) for i in c)


def growing_family(a):
    n = a + 2
    u = decode((a, 2, 2, 2) + (0,) * (n - 4))
    z = decode((a + 1, 3, 3) + (0,) * (n - 3))
    w, F = descending_chain(u, (4, 3, 1))
    v, G = descending_chain(z, (3, 4, 1))
    assert w[:6] == (3, a + 1, 1, 4, 5, 2)
    assert v[:6] == (4, a + 2, 1, 2, 5, 3)
    M = (a + 2, a + 2, 1, 1, 1) + (0,) * (n - 5)
    assert complement(F, M) == G
    assert len(F) == len(G) == 3 * (a - 2)
    assert all(c == 1 for c in F.values()) and all(c == 1 for c in G.values())
    print(f"growing parameter {a}, rank {n}: degrees "
          f"{sum(next(iter(F)))}, {sum(next(iter(G)))}, terms {len(F)}")
    W, V = pad(w, n + 2), pad(v, n + 2)
    M += (0, 0)
    assert all(x <= n + 1 - i for i, x in enumerate(M))
    assert complement(schubert(W), M) == schubert(V)


def subsets(I):
    return chain.from_iterable(combinations(I, k) for k in range(len(I) + 1))


def rank(bases, S):
    return max(len(set(B).intersection(S)) for B in bases)


def L(r):
    return (r((1, 2)) - r((1, 3)) + r((2, 4)) - r((1, 2, 4))
            - r((3, 4)) + r((1, 3, 4)) - r((2,)) + r((3,)))


def four_row_certificate():
    I = (1, 2, 3, 4)
    print("four-row rank separator: C : L, L-dual")
    for C in subsets(I):
        bases = [B for B in combinations(I, len(C))
                 if all(b <= c for b, c in zip(B, C))]
        dual = [tuple(i for i in I if i not in B) for B in bases]
        a = L(lambda S: rank(bases, S))
        b = L(lambda S: rank(dual, S))
        assert (a, b) == ((1, -1) if C == (2, 4) else (0, 0))
        label = "".join(map(str, C)) or "empty"
        print(f"{label}: {a}, {b}")
    for i in I:
        assert L(lambda S: int(i in S)) == 0
    print("all four coordinate modular functions annihilated")


def main():
    w = (3, 6, 1, 4, 5, 2, 7)
    v = (4, 7, 1, 2, 5, 3, 6)
    mu = (7, 7, 1, 1, 1, 0, 0)
    assert code((6, 3, 4, 5, 1, 2, 7)) == (5, 2, 2, 2, 0, 0, 0)
    assert code((7, 4, 5, 1, 2, 3, 6)) == (6, 3, 3, 0, 0, 0, 0)
    a, F = descending_chain((6, 3, 4, 5, 1, 2, 7), (4, 3, 1))
    b, G = descending_chain((7, 4, 5, 1, 2, 3, 6), (3, 4, 1))
    assert (a, b) == (w, v)
    assert F == product_form(7) and G == product_form(7, True)
    assert complement(F, mu) == G
    print("dominant chains: 6345127 --4,3,1--> 3614527")
    print("                 7451236 --3,4,1--> 4712536")
    print("first six entries of w: 361452 (forbidden)")
    print("nine exact monomials: exponent pairs (omit trailing zeros)")
    for alpha, c in sorted(F.items()):
        beta = tuple(a - b for a, b in zip(mu, alpha))
        assert c == G[beta] == 1
        print(f"{alpha[:5]} -> {beta[:5]}")
    for n in (7, 9, 12):
        W, V = pad(w, n), pad(v, n)
        M = mu + (0,) * (n - len(mu))
        assert all(a >= b for a, b in zip(M, M[1:]))
        F, G = schubert(W), schubert(V)
        assert F == product_form(n) and G == product_form(n, True)
        assert complement(F, M) == G
        cap = all(a <= n - i - 1 for i, a in enumerate(M))
        assert cap == (n >= 9)
        print(f"rank {n}: direct recursion, terms {len(F)}, {len(G)}, "
              f"staircase bound on shift {cap}")
    for a in (5, 6, 7, 10):
        growing_family(a)
    four_row_certificate()
    print("PASS: exact counterexample, padded and growing examples, rank tables")


if __name__ == "__main__":
    main()
