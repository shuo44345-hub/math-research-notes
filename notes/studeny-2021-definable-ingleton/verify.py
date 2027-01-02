"""Exact finite illustrations; the uniform theorems are proved in proof.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

X, Y, Z, U = 1, 2, 4, 8
N = X | Y | Z | U


def add(*terms):
    out = {}
    for term in terms:
        for k, v in term.items():
            out[k] = out.get(k, Q(0)) + v
    return {k: v for k, v in out.items() if v}


def scale(c, v):
    return {k: Q(c) * x for k, x in v.items() if c * x}


def hterm(mask):
    return {mask: Q(1)} if mask else {}


def info(h, a, b, c=0):
    return add(h(a | c), h(b | c), scale(-1, h(c)),
               scale(-1, h(a | b | c)))


def forms(h):
    f = add(info(h, Z, U, X), info(h, Z, U, Y),
            info(h, X, Y), scale(-1, info(h, Z, U)))
    d2 = add(info(h, X, Y, Z), info(h, Y, U, Z))
    d5 = add(info(h, X, Z, U), info(h, Y, Z, U))
    return f, d2, d5


def log_integer(n):
    assert n >= 1
    result = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, Q(0)) + 1
            n //= p
        p += 1
    if n > 1:
        result[n] = result.get(n, Q(0)) + 1
    return result


def fiber_counts(rows, mask):
    indices = [i for i in range(4) if mask & (1 << i)]
    return Counter(tuple(row[i] for i in indices) for row in rows)


def entropy(rows, mask):
    n = len(rows)
    result = log_integer(n)
    for c in fiber_counts(rows, mask).values():
        result = add(result, scale(-Q(c, n), log_integer(c)))
    return result


def entropies(rows):
    return {mask: entropy(rows, mask) for mask in range(16)}


def check_identities():
    h = hterm
    f, _, _ = forms(h)
    rhs = add(info(h, X, Y, Z), info(h, Z, U, X | Y),
              scale(-1, info(h, Z, X | Y, U)), info(h, Z, X, U),
              info(h, Z, Y, U))
    assert f == rhs
    # The chain-rule expansions behind the two inequalities in (10).
    assert add(info(h, Y, U), info(h, Y, X, U)) == add(
        info(h, Y, X), info(h, Y, U, X))
    assert add(info(h, Y, U, X), info(h, Z, U, X | Y)) == add(
        info(h, Z, U, X), info(h, Y, U, X | Z))
    assert add(info(h, Z, U, Y), scale(-1, info(h, Z, U))) == add(
        info(h, Y, U, Z), scale(-1, info(h, Y, U)))
    return 4


def rank2(vectors, p):
    if not vectors:
        return 0
    for a, b in vectors:
        for c, d in vectors:
            if (a*d-b*c) % p:
                return 2
    return int(any(a or b for a, b in vectors))


def check_fields():
    primes = [p for p in range(2, 32)
              if all(p % d for d in range(2, p))]
    bit_rows = [(a, b, a*b, a+b-a*b)
                for a, b in product(range(2), repeat=2)]
    h_bit = entropies(bit_rows)
    delta = {2: Q(-2), 3: Q(3, 2)}
    half_delta = {2: Q(-1), 3: Q(3, 4)}
    deficit = {2: Q(-5, 2), 3: Q(3, 2)}
    assert 16 < 27 < 32
    count_bits = count_mixture = count_hidden = 0
    for p in primes:
        rows = [tuple((w, x % p) for x in bit)
                for w in range(p) for bit in bit_rows]
        assert len(set(rows)) == len(rows) == 4*p
        h = entropies(rows)
        for mask in range(1, 16):
            assert h[mask] == add(h_bit[mask], log_integer(p))
            count_bits += 1
        assert forms(h.__getitem__) == (deficit, delta, delta)
        for a, b, c in ((X, Y, Z), (Y, U, Z), (X, Z, U), (Y, Z, U)):
            assert info(h.__getitem__, a, b, c) == half_delta

        coefficient_lists = (
            ((1, 0), (0, 1), (1, 1), (1, 1)),
            ((1, 0), (1, 0), (0, 1), (0, 1)))
        branches = []
        for t, coeffs in enumerate(coefficient_lists):
            branch = [tuple((t, (u*a+v*b) % p) for u, v in coeffs)
                      for a, b in product(range(p), repeat=2)]
            assert len(set(branch)) == len(branch) == p*p
            branches.append(branch)
        sample = branches[0] + branches[1]
        assert len(set(sample)) == len(sample) == 2*p*p
        for mask in range(1, 16):
            r = []
            for t in (0, 1):
                r.append(rank2([coefficient_lists[t][i]
                                for i in range(4) if mask & (1 << i)], p))
                c = fiber_counts(branches[t], mask)
                assert len(c) == p**r[-1]
                assert set(c.values()) == {p**(2-r[-1])}
            assert entropy(sample, mask) == add(
                log_integer(2), scale(Q(sum(r), 2), log_integer(p)))
            count_mixture += 1

        # Here rows repeat: the uniform law is on p hidden labels,
        # and only their zero-indicator is observed, in each block.
        hidden = [(int(a == 0),)*4 for a in range(p)]
        for mask in range(1, 16):
            c = fiber_counts(hidden, mask)
            assert len(c) == 2
            assert sorted(c.values()) == [1, p-1]
            assert entropy(hidden, mask) == add(
                log_integer(p), scale(-Q(p-1, p), log_integer(p-1)))
            count_hidden += 1
    return len(primes), count_bits, count_mixture, count_hidden


def main():
    identities = check_identities()
    fields, bits, mixtures, hidden = check_fields()
    print(f"PASS: {identities} formal chain-rule identities")
    print(f"PASS: {fields} prime fields; {bits} common-coordinate entropy checks")
    print("PASS: both premise sums = (3/2) log2(3) - 2; deficit = (3/2) log2(3) - 5/2")
    print(f"PASS: {mixtures} tagged-mixture projection/rank checks")
    print(f"PASS: {hidden} hidden-coordinate fiber/entropy checks")
    print("Finite exact illustrations only; see proof.md for the uniform theorems.")


if __name__ == "__main__":
    main()
