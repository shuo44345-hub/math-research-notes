#!/usr/bin/env python3
"""Exact offline certificate. Tested on CPython 3.12; no optional packages."""
from hashlib import sha256
from math import gcd, isqrt
from random import Random
import json

# n, extra-charge set S (in increasing order), fixed seed
CASES = (
    (6, (0, 1), 9),                         # old size, corroborative
    (9, (0, 2, 6, 7), 246),
    (10, tuple(range(9)), 0),
    (11, (0, 1, 2), 0),
    (14, tuple(range(5)), 2),
    (15, (0, 1, 2, 3, 5, 6, 8, 9, 11, 13, 14), 135),
    (16, (0, 1), 0),
    (17, tuple(range(9)), 0),
    (19, (0, 1, 4, 12, 14), 3),
    (20, tuple(range(13)), 0),
    (22, (0, 1, 3, 5, 7, 10, 17, 18, 19), 1),
    (23, tuple(range(19)), 0),
    (24, (1, 3, 16, 17, 20), 0),
    (25, (0, 1, 2, 5, 6, 7, 11, 13, 15, 18, 21, 22, 23, 24), 0),
    (26, tuple(range(25)), 0),
    (29, (0, 1, 2), 0),
    (31, tuple(range(27)), 0),
)
S9 = (0, 2, 6, 7)
DETS = (
    (1555267630789716253875750983555760900946485, 653875044388118761245964630040303928489102564109360831076667162525214204),
    (7568887996136426575703456389875401320339839, 984279840704083102780134356344962272145183819118946971462701985485287264),
    (5867813769714576771869165032898371811581135, 359368057373838496881194747309081411022622237465369937010392451291056420),
    (74185510478899490108127049333089878514253905, 821849234147728199694414681926411864155830448178828249586955825941989578),
    (6415632588537754103027572478834552916039765, 73320510967733869243829420962716459731943142134552349517159450493917932),
    (5463767869668877009244434845577883352525971, 2883017425506216887278924808206261003997926152188809574312244862848256537),
    (15587200563476099041494210189394091747489389, 127285730473564825312451822895965317563392163897649760157223673283912644),
    (12220624411239061938674379079927033649617925, 80015186858128300642715235000209022441971973332900951322289200557572067),
    (116134188840203745823123515766573373709048283, 84828602228484520090220413395220857961556269746492567735567537741516494),
)
CLONES = (
    (6, 2), (9, 2), (9, 3), (9, 4), (14, 2), (15, 2),
    (15, 3), (15, 4), (16, 2), (19, 2), (19, 3), (20, 2), (22, 2),
)
EXTRAS = {36, 38, 40, 44, 45, 57, 60}


def threshold(n):
    # sqrt(5*n**4) is irrational for positive integral n.
    assert n > 0
    h = isqrt(5 * n**4)
    assert h*h < 5*n**4 < (h+1)**2
    d = (3*n*n - h + 1)//2
    f = lambda x: n**4 - 3*n*n*x + x*x
    assert 0 < d <= n*n and f(d) <= 0 < f(d-1)
    return d


def witness(n, S, seed, p):
    """Integer quotient maps Q and systematic integer relators R by charge."""
    d = threshold(n)
    assert len(set(S)) == len(S) == d % n
    assert all(0 <= s < n for s in S)
    rng = Random(seed)
    Q, R, W = [], [], []
    for s in range(n):
        r = d//n + (s in S)
        order = list(range(n))
        rng.shuffle(order)
        piv, free = order[:r], order[r:]
        w = len(free)
        q = [[0]*w for _ in range(n)]
        for j, a in enumerate(free):
            q[a][j] = 1
        rel = []
        for a in piv:
            if p == 2:
                mask = rng.getrandbits(w)
                q[a] = [(mask >> j) & 1 for j in range(w)]
            else:
                vals = [rng.randrange(p) for _ in free]
                q[a] = [v if v <= p//2 else v-p for v in vals]
            rel.append([(a, 1)] + [(b, -v) for b, v in zip(free, q[a]) if v])
        # The pivot coefficients form an identity matrix in this charge.
        assert len(rel) == r and len(piv)+len(free) == n
        assert set(piv).isdisjoint(free)
        assert all(all(b not in piv for b, _ in row[1:]) for row in rel)
        W.append(w); Q.append(q); R.append(rel)
    assert sum(len(rel) for rel in R) == d
    assert sum(W) == n*n-d
    return R, Q, W


def offsets(W, c):
    n = len(W)
    offset = [0]
    for s in range(n):
        offset.append(offset[-1] + W[s]*W[(c-s) % n])
    return offset


def binary_rank(rows, width):
    """Exact block row elimination over F2, packed vectors, 8-column chunks."""
    total = 0
    for shift in range(8*((width-1)//8), -1, -8):
        mask = (1 << min(8, width-shift))-1
        span = {0: 0}  # chunk pattern -> full XOR of selected pivot rows
        remaining = []
        for row in rows:
            key = (row >> shift) & mask
            if key in span:
                z = row ^ span[key]
                if z:
                    remaining.append(z)
            else:
                # Independent projected row: add the other coset of the span.
                span.update({key ^ k: row ^ v for k, v in list(span.items())})
                total += 1
        # The first chunk contains the topmost column. All later rows have
        # zero in it and all previously processed chunks.
        assert len(span) <= mask+1
        rows = remaining
        if not rows:
            break
    assert not rows
    return total


def binary_matrix(n, c, R, Q, W):
    """Rows in the two-end-pair quotient in characteristic 2."""
    off = offsets(W, c)
    qmask = [[sum((x & 1) << i for i, x in enumerate(v)) for v in q] for q in Q]
    E = []
    for s in range(n):
        t = (c-s) % n
        w = W[t]
        table = []
        for x in qmask[s]:
            # Expand one bit per w-bit segment; multiplication by a w-bit
            # word has disjoint segments, hence is the packed Kronecker product.
            a = 0
            while x:
                b = x & -x
                x ^= b
                a |= 1 << ((b.bit_length()-1)*w)
            table.append([(a*y) << off[s] for y in qmask[t]])
        E.append(table)
    rows = []
    for t in range(n):
        for a in range(n):
            for rel in R[t]:
                z = 0
                for b, coeff in rel:
                    if coeff & 1:
                        z ^= E[(a+b) % n][a][(t-b) % n]
                rows.append(z)
    assert len(rows) == n*sum(len(rel) for rel in R)
    return rows, off[-1]


def integer_rows(n, c, R, Q, W):
    """Same matrix, ordinary signed integer entries, deterministic row order."""
    off = offsets(W, c)
    for t in range(n):
        for a in range(n):
            for rel in R[t]:
                row = [0]*off[-1]
                for b, coeff in rel:
                    s = (a+b) % n
                    u = (c-s) % n
                    P, T = Q[s][a], Q[u][(t-b) % n]
                    for i, x in enumerate(P):
                        if x:
                            for j, y in enumerate(T):
                                if y:
                                    row[off[s]+i*len(T)+j] += coeff*x*y
                yield row


def select_independent(p, rows, width):
    """Keep original rows whose residues are successive independent rows."""
    piv = {}
    original = []
    for row in rows:
        v = [x % p for x in row]
        while True:
            i = next((i for i in range(width-1, -1, -1) if v[i]), -1)
            if i < 0:
                break
            a = v[i]
            if i not in piv:
                inv = pow(a, -1, p)
                piv[i] = [(x*inv) % p for x in v[:i+1]]
                original.append(row)
                break
            v[:i+1] = [(x-a*y) % p for x, y in zip(v[:i+1], piv[i])]
        if len(piv) == width:
            break
    return original


def bareiss(A):
    """Fraction-free elimination with exact integer divisions."""
    M = [list(r) for r in A]
    n = len(M)
    assert n > 0 and all(len(r) == n for r in M)
    prev, sign = 1, 1
    for k in range(n-1):
        i = next((i for i in range(k, n) if M[i][k]), None)
        if i is None:
            return 0
        if i != k:
            M[k], M[i] = M[i], M[k]
            sign = -sign
        pivot, rk = M[k][k], M[k]
        for i in range(k+1, n):
            ri, f = M[i], M[i][k]
            for j in range(k+1, n):
                v, rem = divmod(ri[j]*pivot-f*rk[j], prev)
                assert rem == 0
                ri[j] = v
            ri[k] = 0
        prev = pivot
    return sign*M[-1][-1]


def verify_binary():
    for n, S, seed in CASES:
        R, Q, W = witness(n, S, seed, 2)
        ranks = []
        for c in range(n):
            rows, width = binary_matrix(n, c, R, Q, W)
            rank = binary_rank(rows, width)
            assert rank == width, (n, c, rank, width)
            ranks.append(rank)
        assert sum(ranks) == (n*n-threshold(n))**2
        digest = sha256(json.dumps(R, separators=(",", ":")).encode("ascii")).hexdigest()
        print(f"F2 n={n} d={threshold(n)} seed={seed} S={','.join(map(str,S))} "
              f"ranks={','.join(map(str,ranks))} sum={sum(ranks)} Rsha256={digest}", flush=True)


def verify_nine():
    W2 = witness(9, S9, 246, 2)
    W3 = witness(9, S9, 7, 3)
    gcds = []
    for c in range(9):
        vals = []
        for p, (R, Q, W) in ((2, W2), (3, W3)):
            width = offsets(W, c)[-1]
            chosen = select_independent(p, integer_rows(9, c, R, Q, W), width)
            assert len(chosen) == width
            vals.append(abs(bareiss(chosen)))
        assert tuple(vals) == DETS[c]
        g = gcd(*vals)
        gcds.append(g)
        print(f"n9 c={c} det2={vals[0]} det3={vals[1]} gcd={g}", flush=True)
    assert gcds == [1, 1, 65, 1, 1, 1, 1, 1, 1]
    assert 65 == 5*13
    for p in (5, 13):
        R, Q, W = witness(9, S9, 0, p)
        width = offsets(W, 2)[-1]
        chosen = select_independent(p, integer_rows(9, 2, R, Q, W), width)
        assert len(chosen) == width == 278
        print(f"n9 c=2 p={p} seed=0 rank={width}", flush=True)


def verify_clones():
    # n<=5, n7 and Fibonacci n8,13,21: old results; n6 is also
    # old in characteristic zero but checked above for characteristic two.
    old = {1, 2, 3, 4, 5, 7, 8, 13, 21}
    base = {n for n, _, _ in CASES}
    expanded = set(old) | base
    for n, k in CLONES:
        assert n in base and threshold(k*n) == k*k*threshold(n)
        expanded.add(k*n)
        print(f"clone n={n} k={k} -> n={k*n} d={threshold(k*n)}")
    assert expanded == set(range(1, 33)) | EXTRAS
    assert {9, 18, 27, 36} <= expanded
    print("PASS: characteristics 0 and 2: all 1..32 plus " + ",".join(map(str,sorted(EXTRAS))))
    print("PASS: n=9,18,27,36: all infinite fields, finite fields of order >243, and all characteristic 2 or 3 fields")
    print("No other dimensions or finite fields are claimed by these certificates.")


if __name__ == "__main__":
    verify_binary()
    verify_nine()
    verify_clones()
