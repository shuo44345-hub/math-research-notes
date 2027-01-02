"""Exact finite illustrations of the four-cycle theorem; standard library only."""


def remainder(f, g):
    while f and f.bit_length() >= g.bit_length():
        f ^= g << (f.bit_length() - g.bit_length())
    return f


def prime_poly(m):
    # A reducible degree-m polynomial has a monic factor of degree <= m/2.
    for p in range((1 << m) | 1, 1 << (m + 1), 2):
        if all(remainder(p, d)
               for r in range(1, m // 2 + 1)
               for d in range(1 << r, 1 << (r + 1))):
            return p
    raise AssertionError("No irreducible polynomial found")


def field(m):
    q = 1 << m
    p = prime_poly(m)

    def mul(a, b):
        c = 0
        while b:
            if b & 1:
                c ^= a
            a <<= 1
            if a & q:
                a ^= p
            b >>= 1
        return c

    tab = [[mul(a, b) for b in range(q)] for a in range(q)]
    sq = [tab[x][x] for x in range(q)]

    def trace(x):
        s = 0
        for _ in range(m):
            s ^= x
            x = sq[x]
        assert s in (0, 1)
        return s

    return q, tab, sq, trace


def literal_cycles4(q, tab, sq, leading):
    # Compute literal maps, and count points f^4(x)=x with f^2(x)!=x.
    # No use of linearized kernels, trace sums, or the theorem in this loop.
    total = 0
    for b in range(q):
        base = [tab[leading][sq[x]] ^ tab[b][x] for x in range(q)]
        for c in range(q):
            f = [v ^ c for v in base]
            n = 0
            for x in range(q):
                y = f[f[x]]
                if y != x and f[f[y]] == x:
                    n += 1
            assert n % 4 == 0
            total += n // 4
    return total


def kernel_sums(q, tab, sq):
    sums = [0, 0, 0]
    for a in range(q):
        c = [sq[x] ^ tab[a][x] for x in range(q)]
        sums[0] += sum(c[x] == 0 for x in range(q))
        sums[1] += sum(c[c[x]] == 0 for x in range(q))
        sums[2] += sum(c[c[c[x]]] == 0 for x in range(q))
    return sums


def main():
    monic_maps = 0
    nonmonic_maps = 0
    kernels = 0
    fields = 0
    exact_subsequence = 0
    for m in range(1, 10):
        q, tab, sq, trace = field(m)
        fields += 1
        S = sum(1 - 2 * trace(tab[sq[z]][z] ^ z) for z in range(q))
        assert S * S <= 4 * q
        if m % 4 == 2:
            assert S == 0
            exact_subsequence += 1

        K1, K2, K3 = kernel_sums(q, tab, sq)
        kernels += q
        assert K1 == 2 * q - 1
        assert K2 - K1 == q - 2
        assert K3 - K2 == q + S - 4
        assert K3 - K1 == 2 * q + S - 6

        if m <= 6:
            total = literal_cycles4(q, tab, sq, 1)
            monic_maps += q * q
            assert 4 * total == q * (2 * q + S - 6)
            if m <= 4:
                for l in range(2, q):
                    assert literal_cycles4(q, tab, sq, l) == total
                    nonmonic_maps += q * q
            print(f"q={q}: S={S}, monic 4-cycle total={total}")
        else:
            print(f"q={q}: S={S}, kernel checks pass")

    print(f"PASS: {fields} fields, {monic_maps} monic maps, "
          f"{nonmonic_maps} nonmonic maps, {kernels} kernel triples, "
          f"{exact_subsequence} zero-sum subsequence fields.")


if __name__ == "__main__":
    main()
