#!/usr/bin/env python3
"""Exact finite certificate for Fomin's k_max(6) conjecture.

The proof gives a mathematical cutoff t=k-1 < 100 for positive
integer roots. The finite scan then includes *every* positive divisor
of the monic constant coefficient 120 * 6**t for 11 <= t <= 99.
No search bound on n and no restriction k<=n are used.
"""
from hashlib import sha256
from math import prod


def coefficients(t):
    T, U, V = 2**t, 3**t, 5**t
    return (
        1, -5*T-10, 30*T+20*U+35,
        -60*T*T-55*T-60*U-50,
        60*T*T+30*T+40*U+120*V+24, -120*T*U,
    )


def horner(cs, n):
    z = 0
    for c in cs:
        z = z*n+c
    return z


def falling(n, d):
    return prod(n-i for i in range(d))


def original_scaled(t, n):
    """120 times the Moser polynomial, by falling factorials."""
    T, U, V = 2**t, 3**t, 5**t
    return (falling(n, 5)-5*T*falling(n, 4)+20*U*falling(n, 3)
            -60*T*T*falling(n, 2)+120*V*n-120*T*U)


def paired(t, n):
    """The equivalent three pairs, with fractions cleared."""
    T, U, V = 2**t, 3**t, 5**t
    return (falling(n, 4)*(n-4-5*T)
            +20*U*falling(n, 2)*(n-2)-60*T*T*falling(n, 2)
            +120*V*n-120*T*U)


def vp(n, p):
    assert n != 0
    n = abs(n)
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def check_tail():
    t = 100
    B = 60*(t+1)
    assert 40*3**t*16**t+960*5**t*4**t < 4**t*16**t
    assert 3**(t-1) > 6*(t+1)*2**t
    assert B**5+20*3**t*B**3+120*5**t*B < 120*6**t
    assert 5*(t+2)**5 < 6*(t+1)**5
    assert B == 6060
    return 4


def check_valuation_and_expansion():
    # These finite regression tests are supplementary: the text proves
    # the coefficient valuations and expansion for arbitrary t >= 11.
    tests = 0
    for t in range(11, 201):
        cs = coefficients(t)
        assert cs[0] == 1
        assert cs[-1] == -120*6**t
        assert vp(cs[-1], 2) == t+3
        assert vp(cs[-1], 3) == t+1
        assert vp(cs[-2], 2) == 3
        assert vp(cs[-3], 2) >= 1
        if t % 2:
            assert vp(cs[-2], 3) == 1
        else:
            u = t+1
            e = vp(u, 3)
            v = u//3**e
            assert (1+5**u) % 3**(e+1) == 0
            assert (2**u+4**u) % 3**(e+1) == 0
            assert ((1+5**u)//3**(e+1)) % 3 == (2*v) % 3
            assert ((2**u+4**u)//3**(e+1)) % 3 == (-v) % 3
            assert vp(cs[-2], 3) == e+2
            assert vp(cs[-3], 3) >= 1
        for n in (-3, -1, 0, 1, 2, 3, 4, 5, 6, 12, 16, 27):
            assert horner(cs, n) == original_scaled(t, n) == paired(t, n)
            if n <= 0:
                assert horner(cs, n) < 0
            tests += 1
    # The known lower threshold: k=11, so t=10.
    assert original_scaled(10, 12) == horner(coefficients(10), 12) == 0
    return tests


def exact_certificate():
    total = 0
    global_minimum = None
    summaries = []
    for t in range(11, 100):
        cs = coefficients(t)
        count = 0
        local_minimum = None
        # Calculate each positive divisor exactly once.
        powers2 = [2**a for a in range(t+4)]
        powers3 = [3**b for b in range(t+2)]
        for a, x in enumerate(powers2):
            for b, y in enumerate(powers3):
                for c, z in enumerate((1, 5)):
                    n = x*y*z
                    assert (120*6**t) % n == 0
                    value = horner(cs, n)
                    assert value == original_scaled(t, n)
                    assert value != 0, (t, n, a, b, c)
                    count += 1
                    candidate = (abs(value), n)
                    if local_minimum is None or candidate < local_minimum:
                        local_minimum = candidate
                    candidate_global = (abs(value), t, n)
                    if global_minimum is None or candidate_global < global_minimum:
                        global_minimum = candidate_global
        assert count == 2*(t+4)*(t+2)
        total += count
        summaries.append(f"{t} {count} {local_minimum[0]} {local_minimum[1]}\n")
    assert total == sum(2*(t+4)*(t+2) for t in range(11,100)) == 716094
    assert len(summaries) == 89
    assert global_minimum == (763002240, 12, 16)
    digest = sha256("".join(summaries).encode("ascii")).hexdigest()
    return total, global_minimum, digest


def main():
    tail_checks = check_tail()
    expansion_checks = check_valuation_and_expansion()
    total, gmin, digest = exact_certificate()
    print(f"Exact elementary tail inequalities at t=100: {tail_checks} PASS")
    print(f"Coefficient/valuation/paired-expression regressions: {expansion_checks} evaluations")
    print("Known threshold root: F_{6,11}(12) = 0")
    print("Exhaustive t range after proved effective cutoff: 11..99 (89 indices)")
    print(f"Positive divisor evaluations (Horner and falling factorial): {total}")
    print("Integer roots found: 0")
    print(f"Minimum |120 F|: {gmin[0]} at t={gmin[1]}, n={gmin[2]}")
    print(f"SHA256 of 89 summary rows (t, count, minabs, argmin): {digest}")
    print("PASS: exact finite certificate; unbounded t >= 100 is proved symbolically.")


if __name__ == "__main__":
    main()
