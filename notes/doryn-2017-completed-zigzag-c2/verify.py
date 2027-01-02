#!/usr/bin/env python3
"""Exact finite-state certificate for the completed zigzag, q=2,3.

Standard library only. No input files or external data. The transition system
is built from partitions, not from a guessed scalar recurrence.
"""
from collections import Counter
from hashlib import sha256
from itertools import product


def canon(p):
    labels = {}
    return tuple(labels.setdefault(x, len(labels)) for x in p)


def parts(k):
    return sorted({canon(v) for v in product(range(k), repeat=k)})


P = {k: parts(k) for k in (4, 5)}
I = {k: {p: j for j, p in enumerate(P[k])} for k in (4, 5)}
assert len(P[4]) == 15 and len(P[5]) == 52


def merge(p, a, b):
    if p[a] == p[b]:
        return None
    return canon(tuple(p[a] if t == p[b] else t for t in p))


def edge(v, k, a, b, x, q):
    # Omit edge (weight x), or include it if this does not create a cycle.
    out = [x*t % q for t in v]
    for j, t in enumerate(v):
        if t:
            m = merge(P[k][j], a, b)
            if m is not None:
                ix = I[k][m]
                out[ix] = (out[ix] + t) % q
    return out


def norm(v, q):
    f = next((x for x in v if x), 0)
    if not f:
        return tuple(v)
    return tuple(x*pow(f, -1, q) % q for x in v)


def start(q):
    ini = Counter()
    for aa in product(range(q), repeat=5):
        v = [0]*15
        v[I[4][(0, 1, 2, 3)]] = 1
        for (a,b), x in zip([(0,1),(0,2),(1,2),(1,3),(2,3)], aa):
            v = edge(v, 4, a, b, x, q)
        ini[norm(v, q)] += 1
    assert sum(ini.values()) == q**5
    return ini


def transfers(q):
    # Precompute each linear map in sparse columns, without normalization.
    tables = []
    for a,b in product(range(q), repeat=2):
        cols = []
        for p in P[4]:
            v = [0]*52
            v[I[5][canon((*p, 4))]] = 1
            v = edge(v, 5, 3, 4, a, q)
            v = edge(v, 5, 2, 4, b, q)
            out = [0]*15
            for j,t in enumerate(v):
                z = P[5][j]
                # No connected component may disappear from the boundary.
                if t and z.count(z[2]) > 1:
                    ix = I[4][canon(z[:2] + z[3:])]
                    out[ix] = (out[ix] + t) % q
            cols.append([(i,x) for i,x in enumerate(out) if x])
        tables.append(cols)
    return tables


def close_forms(q):
    tabs = []
    for aa in product(range(q), repeat=3):
        w = []
        for i in range(15):
            v = [0]*15
            v[i] = 1
            for (a,b), x in zip([(0,3),(0,2),(1,3)], aa):
                v = edge(v, 4, a, b, x, q)
            w.append(v[I[4][(0,0,0,0)]])
        tabs.append(w)
    return tabs


def next_state(v, tab, q):
    z = [0]*15
    for c, l in zip(v, tab):
        if c:
            for i,x in l:
                z[i] += c*x
    return norm([x % q for x in z], q)


def state_certificate(q, expect):
    ini, ts, cl = start(q), transfers(q), close_forms(q)
    vs = sorted(ini)
    ix = {v:i for i,v in enumerate(vs)}
    tr = []
    # Python list iteration visits the newly appended states as well.
    for v in vs:
        dest = Counter()
        for t in ts:
            u = next_state(v, t, q)
            if u not in ix:
                ix[u] = len(vs)
                vs.append(u)
            dest[ix[u]] += 1
        tr.append(sorted(dest.items()))
    D = len(vs)
    assert len(ix) == len(tr) == D
    assert all(0 <= i < D for l in tr for i,k in l)
    assert all(sum(k for i,k in l) == q*q for l in tr)
    assert (len(ini),D,sum(map(len,tr))) == expect
    w = [sum(sum(a*b for a,b in zip(v,t)) % q == 0 for t in cl) for v in vs]
    mod = q**3

    def advance(c):
        d = [0]*D
        for m,l in zip(c,tr):
            if m:
                for i,k in l:
                    d[i] += m*k
        return [x % mod for x in d]

    # v_4 is the distribution on the open square of a 4-vertex path;
    # only n>=5 is closed as the intended simple circulant.
    counts = [ini[v] for v in vs]
    outputs = []
    for n in range(4,D+q+5):
        if n >= 5:
            z = sum(a*b for a,b in zip(counts,w)) % mod
            assert z == (-q*q*n*(n-2)) % mod, (q,n,z)
            outputs.append(z)
        counts = advance(counts)
    assert len(outputs) == D+q
    assert all(outputs[j+q] == outputs[j] for j in range(D))
    # The D consecutive zero differences, via Cayley-Hamilton, prove
    # all subsequent differences zero. This is not extrapolation.
    print(f'q={q}: initial states={len(ini)}, closed states={D}, '
          f'labelled transitions={D*q*q}, distinct transitions={sum(map(len,tr))}')
    print(f'q={q}: n=5..{D+q+4}, outputs={len(outputs)}, '
          f'zero period-{q} differences={D}, '
          f'residues_sha256={sha256(bytes(outputs)).hexdigest()}')
    print(f'q={q}: first residues={outputs[:6]}')


def gf2_invertible(x,y,n):
    # Direct cycle-basis Gram matrix, packed binary rows, no partitions.
    rows = [0]*(n+1)
    for i in range(n):
        j = (i+1) % n
        a = (x >> i) & 1
        b = (x >> j) & 1
        d = ((y >> i) & 1) ^ a ^ b
        r = a ^ b
        if d:
            rows[i] ^= 1 << i
        if b:
            rows[i] ^= 1 << j
            rows[j] ^= 1 << i
        if r:
            rows[i] ^= 1 << n
            rows[n] ^= 1 << i
    if x.bit_count() % 2:
        rows[n] ^= 1 << n
    for j in range(n+1):
        k = next((k for k in range(j,n+1) if (rows[k] >> j) & 1), None)
        if k is None:
            return False
        rows[j], rows[k] = rows[k], rows[j]
        for k in range(j+1,n+1):
            if (rows[k] >> j) & 1:
                rows[k] ^= rows[j]
    return True


def lucas(n):
    a,b = 2,2
    for _ in range(n):
        a,b = b,2*b+4*a
    return a


def binary_closed_count(n):
    numerator = lucas(n) - 2**(n+1) - (-1)**n + 1
    assert numerator % 2 == 0
    cut = numerator//2
    cyc = (2**n + 1)//3 if n % 2 else 0
    return cut+cyc


def binary_audit():
    total = 0
    for n in (5,6,7):
        nz = sum(gf2_invertible(x,y,n) for x in range(2**n) for y in range(2**n))
        assert nz == binary_closed_count(n)
        zeros = 2**(2*n)-nz
        assert zeros % 8 == 4*(n%2)
        total += 2**(2*n)
        print(f'q=2 direct Gram n={n}: nonzeros={nz}, zeros={zeros}')
    for n in range(5,101):
        assert binary_closed_count(n) % 8 == 4*(n%2)
    print(f'q=2 direct Gram assignments={total}; closed-count checks=96')


if __name__ == '__main__':
    state_certificate(2, (14,31,109))
    state_certificate(3, (109,1745,14977))
    binary_audit()
    print('PASS: exact arithmetic and recurrence certificates for q=2,3.')
