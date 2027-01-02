#!/usr/bin/env python3
"""Exact finite modular checks; uses literal exponent matrices, not pair updates."""
from collections import deque
from itertools import combinations
from math import gcd, isqrt


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def initial(n, indices):
    return tuple(tuple(i % n for _ in indices) for i in indices)


def coefficient(n, D, C):
    D %= n
    C %= n
    if D == 0:
        return 0 if C == 0 else None
    # A direct least-m search, independent of solving either congruence.
    for m in range(n // gcd(n, D)):
        if ((m + 1) * D) % n == 0 or (m * D + C) % n == 0:
            return m
    raise AssertionError("nonzero diagonal must have a finite coefficient")


def reflect(n, E, i):
    r = len(E)
    ms = [0 if j == i else coefficient(n, E[i][i], E[i][j] + E[j][i])
          for j in range(r)]
    if any(m is None for m in ms):
        return None
    # Compute S^T E S by left and right multiplication, using S's columns.
    L = [tuple((-E[i][k] if j == i else E[j][k] + ms[j] * E[i][k]) % n
               for k in range(r)) for j in range(r)]
    F = tuple(tuple((-L[j][i] if k == i else L[j][k] + ms[k] * L[j][i]) % n
                    for k in range(r)) for j in range(r))
    return F


def obstruction(n, E, t, k):
    return E[t][t] == 0 and (E[t][k] + E[k][t]) % n != 0


def basic_distinct(p, q):
    n = p * q
    c = p * pow(p - 1, -1, q) % q
    a = c + q * ((1 - c) * pow(q, -1, p) % p)
    i = (a + p) % n
    t = p * p
    assert a % p == 1 and (p - 1) * a % q == p
    assert 1 <= i < n and len({p, i, t}) == 3
    return n, (p, i, t), (p, i), t, i, (q, a * p % q)


def basic_square(p):
    n = p * p
    i, k = p + 1, n - 1
    assert len({p, i, k}) == 3
    return n, (p, i, k), (p, i, k), p, k, (p, p - 1)


def basic_eight():
    return 8, (2, 3, 7, 4), (2, 3, 7), 4, 7, (8, 6)


def run_certificate(cert, N=None, full=False):
    n, indices, word, t, k, coupling = cert
    if N is None:
        N = n
    assert N % n == 0
    d = N // n
    labels = tuple(range(1, N)) if full else tuple(d * j for j in indices)
    loc = {j: i for i, j in enumerate(labels)}
    E = initial(N, labels)
    for pivot in word:
        pos = loc[d * pivot]
        assert E[pos][pos] != 0
        F = reflect(N, E, pos)
        assert F is not None
        E = F
    x, y = loc[d*t], loc[d*k]
    assert obstruction(N, E, x, y)
    assert reflect(N, E, x) is None
    C = (E[x][y] + E[y][x]) % N
    modulus, residue = coupling
    assert C % d == 0 and (C // d) % modulus == residue


def diagram(E, n):
    r = len(E)
    return (tuple(E[i][i] for i in range(r))
            + tuple((E[i][j] + E[j][i]) % n
                    for i in range(r) for j in range(i + 1, r)))


def check_four():
    table = {
        (1, 2, 3, 3, 0, 1): "ACA",
        (2, 1, 2, 3, 0, 3): "CBD",
        (2, 2, 2, 1, 0, 3): "BAE",
        (2, 2, 2, 3, 0, 1): "EFB",
        (2, 3, 2, 1, 0, 1): "DEC",
        (3, 2, 1, 1, 0, 3): "FDF",
    }
    letters = dict(zip(table, "ABCDEF"))
    n = 4
    E0 = initial(n, (1, 2, 3))
    queue = deque([E0])
    seen = {E0}
    transitions = 0
    diagrams = set()
    while queue:
        E = queue.popleft()
        t = diagram(E, n)
        diagrams.add(t)
        assert t in table and all(t[:3])
        for i in range(3):
            F = reflect(n, E, i)
            assert F is not None
            assert letters[diagram(F, n)] == table[t][i]
            transitions += 1
            if F not in seen:
                seen.add(F)
                queue.append(F)
    assert diagrams == set(table)
    return len(seen), transitions, len(diagrams)


def factors(n):
    out = []
    d = 2
    while d*d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def choose_base(n):
    ps = sorted(set(factors(n)))
    if len(ps) >= 2:
        return basic_distinct(ps[0], ps[1])
    if ps[0] == 2:
        return basic_eight()
    return basic_square(ps[0])


def main():
    primes = [p for p in range(2, 152) if is_prime(p)]
    distinct = squares = 0
    for p, q in combinations(primes, 2):
        cert = basic_distinct(p, q)
        run_certificate(cert)
        distinct += 1
    for p in primes[1:]:
        run_certificate(basic_square(p))
        squares += 1
    run_certificate(basic_eight())

    lifted = full_count = 0
    for n in range(6, 2001):
        if is_prime(n):
            continue
        cert = choose_base(n)
        run_certificate(cert, n)
        lifted += 1
        if n <= 100:
            run_certificate(cert, n, full=True)
            full_count += 1

    prime_steps = 0
    for p in [p for p in primes if p <= 31]:
        E = initial(p, tuple(range(1, p)))
        diag = tuple(E[i][i] for i in range(p - 1))
        for i in list(range(p - 1)) + list(range(p - 2, -1, -1)):
            F = reflect(p, E, i)
            assert F is not None and tuple(F[j][j] for j in range(p - 1)) == diag
            E = F
            prime_steps += 1

    states, transitions, diagrams = check_four()
    print("exact exponent-matrix checks")
    print(f"prime bound 151: {distinct} distinct-prime products, {squares} odd squares; modulus 8")
    print(f"composite moduli 6..2000: {lifted} divisor-lift checks")
    print(f"full ambient checks through 100: {full_count}")
    print(f"sample prime reflection steps through 31: {prime_steps}")
    print(f"modulus 4: {states} exponent matrices, {diagrams} diagrams, {transitions} transitions")
    print("all exact finite checks passed")


if __name__ == "__main__":
    main()
