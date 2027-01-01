#!/usr/bin/env python3
"""Exact FINITE regressions of proof ingredients, not a proof of either theorem."""
from fractions import Fraction
from itertools import product
from math import comb, lcm


def digits(n, b):
    a = []
    while n:
        n, r = divmod(n, b)
        a.append(r)
    return a


def T(n, b):
    a = digits(n, b) + [0]
    return sum(x != y for x, y in zip(a, a[1:]))


def lowT(n, b, k):
    a = (digits(n % b**k, b) + [0]*k)[:k]
    return sum(x != y for x, y in zip(a, a[1:]))


def digit_checks():
    signed = modular = negations = 0
    for b in (2, 3, 4, 5):
        for k in range(1, 6):
            q = b**k
            for x in range(q):
                assert abs(lowT(-x, b, k)-lowT(x, b, k)) <= 4
                negations += 1
                for j in range(k+1):
                    y = b**j
                    assert abs(T(x+y, b)-T(x, b)) <= 4
                    signed += 1
                    if x >= y:
                        assert abs(T(x-y, b)-T(x, b)) <= 4
                        signed += 1
                    for a in (-1, 1):
                        assert abs(lowT(x+a*y, b, k)-lowT(x, b, k)) <= 4
                        modular += 1
    return signed, modular, negations


def val(s, b):
    z = 0
    for a in s:
        z = b*z+a
    return z


def loop_checks():
    count = 0
    for b in range(2, 7):
        D = lcm(*(b**l-1 for l in range(1, 5)))
        patterns = [(), (0,), (1,), (b-1,), (1, 0), (0, b-1),
                    (1, b-1, 0), (b-1, 0, 1, 0)]
        for a, v, z in product(patterns, repeat=3):
            if not v:
                continue
            den = b**len(v)-1
            assert D % den == 0
            t = D*b**len(z)*val(v, b)//den
            A = D*b**len(z)*val(a, b)+t
            B = D*val(z, b)-t
            for j in range(9):
                s = a+v*j+z
                c = val(s, b)
                assert D*c == A*b**(len(v)*j)+B
                # Test reduction modulo the actual low suffix width.
                k = len(s)
                hi = 17*b**k+c
                assert D*hi % b**k == (A*b**(len(v)*j)+B) % b**k
                count += 1
    return count


def ternary_u(n, m):
    return digits(n, 3).count(1) % m


def pal_intervals(w):
    # Enumerate palindromes of both parities by outward extension.
    n = len(w)
    for i in range(n):
        for a, b in ((i, i+1), (i, i)):
            while a >= 0 and b <= n:
                if a < b:
                    yield a, b
                a -= 1
                b += 1
                if a < 0 or b > n or w[a] != w[b-1]:
                    break


def word_checks():
    periods = pal_count = spacings = diff_count = 0
    maxima = []
    n = 3**6
    for m in (3, 4, 5, 7):
        w = tuple(ternary_u(i, m) for i in range(n))
        v = tuple((w[i+1]-w[i]) % m for i in range(n-1))
        for j in range((len(v)-2)//3):
            assert v[3*j] == 1 and v[3*j+1] == m-1 and v[3*j+2] == v[j]
            diff_count += 1
        for k in range(7):
            assert w[:3**k] == w[:3**k][::-1]
        for p in range(1, n//5+1):
            for i in range(n-5*p+1):
                assert w[i:i+5*p] != w[i:i+p]*5
                periods += 1
        centers = {}
        ends = [[] for _ in range(n+1)]
        for x, y in pal_intervals(w):
            assert w[x:y] == w[x:y][::-1]
            centers[x+y] = max(centers.get(x+y, 0), y-x)
            ends[y].append(x)
            pal_count += 1
        for k in range(7):
            L = 3**k
            cs = sorted(c for c, ell in centers.items() if ell >= L)
            for a, b in zip(cs, cs[1:]):
                assert 5*(b-a) > L
                spacings += 1
        P = [0]*(n+1)
        for y in range(1, n+1):
            P[y] = 1+min(P[x] for x in ends[y])
            assert abs(P[y]-P[y-1]) <= 1
        maxima.append((m, max(P)))
    return diff_count, periods, pal_count, spacings, maxima


def ceil_log2(n):
    assert n >= 1
    return (n-1).bit_length()


def weights_code(l, alphabet):
    blocks = list(product(range(alphabet), repeat=l))
    # A symmetric rational block distribution (not a stochastic simulation).
    wt = {v: 1+(sum(v)+sum(x != y for x, y in zip(v, v[1:])))**2
          for v in blocks}
    W = sum(wt.values())
    lengths = {}
    for v in blocks:
        a = 0
        while wt[v]*(1 << a) < W:
            a += 1
        lengths[v] = a
        assert a == 0 or wt[v]*(1 << (a-1)) < W
        assert wt[v] == wt[v[::-1]]
    assert sum(Fraction(1, 1 << n) for n in lengths.values()) <= 1
    code = {}
    c = old = 0
    for v in sorted(blocks, key=lambda v: (lengths[v], v)):
        n = lengths[v]
        c <<= n-old
        assert c < (1 << n)
        code[v] = format(c, f"0{n}b") if n else ""
        c += 1
        old = n
    decode = {s: v for v, s in code.items()}
    assert len(decode) == len(code)
    assert all(not t.startswith(s) for s in decode for t in decode if t != s)
    return lengths, code, decode


def bits(x, n):
    assert 0 <= x < 1 << n
    return format(x, f"0{n}b") if n else ""


def half_parts(H, l, r):
    if H < l:
        assert r == 0
        return H, 0, 0
    return r, (H-r)//l, (H-r) % l


def encode_half(w, l, alphabet, lengths, code):
    H = (len(w)+1)//2
    z = w[:H]
    offsets = range(l) if H >= l else (0,)
    costs = {r: sum(lengths[z[j:j+l]]
                    for j in range(r, H-l+1, l)) for r in offsets}
    r = min(costs, key=lambda r: (costs[r], r))
    a, n, d = half_parts(H, l, r)
    u = ceil_log2(alphabet)
    result = bits(r, ceil_log2(l))
    result += "".join(bits(i, u) for i in z[:a]+z[H-d:H])
    result += "".join(code[z[a+j*l:a+(j+1)*l]] for j in range(n))
    full = sum(lengths[w[i:i+l]] for i in range(len(w)-l+1))
    assert 2*l*costs[r] <= full
    assert 2*l*(len(result)-ceil_log2(l)-2*l*u) <= full
    return result, full


def take(s, pos, n):
    assert pos+n <= len(s)
    return (int(s[pos:pos+n], 2) if n else 0), pos+n


def decode_half(s, pos, m, l, alphabet, decode):
    u = ceil_log2(alphabet)
    H = (m+1)//2
    r, pos = take(s, pos, ceil_log2(l))
    assert 0 <= r < l
    a, n, d = half_parts(H, l, r)
    fringe = []
    for _ in range(a+d):
        v, pos = take(s, pos, u)
        assert v < alphabet
        fringe.append(v)
    mid = []
    for _ in range(n):
        k = pos
        while s[pos:k] not in decode:
            k += 1
            assert k <= len(s)
        mid.extend(decode[s[pos:k]])
        pos = k
    half = tuple(fringe[:a]+mid+fringe[a:])
    assert len(half) == H
    return half+half[:m//2][::-1], pos


def compositions(n, j):
    if j == 1:
        yield (n,)
    else:
        for a in range(1, n-j+2):
            for tail in compositions(n-a, j-1):
                yield (a,)+tail


def best_lengths(w):
    P = [()]+[None]*len(w)
    for y in range(1, len(w)+1):
        choices = [P[x]+(y-x,) for x in range(y)
                   if w[x:y] == w[x:y][::-1]]
        P[y] = min(choices, key=lambda v: (len(v), v))
    return P[-1]


def half_code_checks():
    half_count = word_count = 0
    for alphabet, maxn in ((2, 10), (3, 8)):
        for l in range(2, 6):
            lengths, code, decode = weights_code(l, alphabet)
            for m in range(1, 13):
                H = (m+1)//2
                if alphabet**H > 3000:
                    continue
                for half in product(range(alphabet), repeat=H):
                    w = half+half[:m//2][::-1]
                    s, _ = encode_half(w, l, alphabet, lengths, code)
                    w2, pos = decode_half(s, 0, m, l, alphabet, decode)
                    assert w2 == w and pos == len(s)
                    half_count += 1
            for n in range(1, maxn+1):
                for w in product(range(alphabet), repeat=n):
                    sizes = best_lengths(w)
                    J = len(sizes)
                    all_comps = list(compositions(n, J))
                    assert len(all_comps) == comb(n-1, J-1)
                    rank = all_comps.index(sizes)
                    overhead = ceil_log2(n+1)+ceil_log2(len(all_comps))
                    s = bits(J, ceil_log2(n+1))+bits(rank, ceil_log2(len(all_comps)))
                    x = 0
                    full = 0
                    for m in sizes:
                        enc, cost = encode_half(w[x:x+m], l, alphabet, lengths, code)
                        s += enc
                        full += cost
                        x += m
                    sliding = sum(lengths[w[i:i+l]] for i in range(n-l+1))
                    assert full <= sliding
                    B = ceil_log2(l)+2*l*ceil_log2(alphabet)
                    assert 2*l*(len(s)-overhead-J*B) <= sliding
                    J2, pos = take(s, 0, ceil_log2(n+1))
                    assert J == J2
                    comps = list(compositions(n, J2))
                    rank2, pos = take(s, pos, ceil_log2(len(comps)))
                    w2 = ()
                    for m in comps[rank2]:
                        block, pos = decode_half(s, pos, m, l, alphabet, decode)
                        w2 += block
                    assert w2 == w and pos == len(s)
                    word_count += 1
    return half_count, word_count


def main():
    a, b, c = digit_checks()
    print(f"integer signed-power tests={a}; modular carry tests={b}; negations={c}")
    print("slender-loop value/residue identities:", loop_checks())
    d, p, q, s, maxima = word_checks()
    print(f"ternary sample difference tests={d}; fifth-power tests={p}")
    print(f"palindrome tests={q}; adjacent long-center spacings={s}")
    print("illustrative 729-prefix maxima:", maxima)
    e, f = half_code_checks()
    print(f"half-code phase and roundtrip tests={e}; full word roundtrips={f}")
    print("PASS: finite proof-ingredient regressions only")


if __name__ == "__main__":
    main()
