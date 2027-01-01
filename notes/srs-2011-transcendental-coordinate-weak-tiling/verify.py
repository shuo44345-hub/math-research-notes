#!/usr/bin/env python3
"""Exact finite SRS orbit regressions for r=(+/-e/(10d),..., +/-e/(10d)).
Not a proof of relative density, torus density, or a tiling.
Uses only the Python standard library. Polynomials are tuples in ascending
powers of t; floor decisions are certified with rational intervals.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import factorial

ZERO = (0,)


def norm(a):
    a = list(a)
    while len(a) > 1 and not a[-1]:
        a.pop()
    return tuple(a)


def add(a, b):
    return norm((a[i] if i < len(a) else 0) +
                (b[i] if i < len(b) else 0)
                for i in range(max(len(a), len(b))))


def neg(a):
    return tuple(-x for x in a)


def sub(a, b):
    return add(a, neg(b))


def mul_t(a, sign):
    return norm((0,) + tuple(sign*x for x in a))


def poly_sum(polys):
    s = ZERO
    for p in polys:
        s = add(s, p)
    return s


def vadd(a, b):
    return tuple(add(i, j) for i, j in zip(a, b))


def vconst(a):
    return tuple((x,) for x in a)


def r_dot(a, sign):
    return mul_t(poly_sum(a), sign)


def M(a, sign):
    return a[1:] + (neg(r_dot(a, sign)),)


N = 40
E_LO = sum((Fraction(1, factorial(k)) for k in range(N+1)),
           Fraction(0))
E_HI = E_LO + Fraction(1, N*factorial(N))
assert 2 < E_LO < E_HI < 3
# For n>=1, sum_{k>n} 1/k! < 1/(n*n!):
# use 1/(n+j)! <= 1/(n! (n+1)^j) with strict inequality for j>1.


@lru_cache(None)
def certified_floor(p, d):
    lo_t, hi_t = E_LO/(10*d), E_HI/(10*d)
    lo = hi = Fraction(0)
    for k, c in enumerate(p):
        a, b = c*lo_t**k, c*hi_t**k
        lo += min(a, b)
        hi += max(a, b)
    f, g = lo.numerator//lo.denominator, hi.numerator//hi.denominator
    assert f == g, (p, d, "uncertified floor")
    return f


@lru_cache(None)
def orbit(x, sign):
    d = len(x)
    states = [x]
    digits = []
    for k in range(4*d):
        phase = r_dot(vconst(states[-1]), sign)
        q = certified_floor(phase, d)
        digit = sub(phase, (q,))
        assert certified_floor(digit, d) == 0
        digits.append(digit)
        states.append(states[-1][1:] + (-q,))
    return tuple(states), tuple(digits)


def check_expansion_and_phase(x, sign):
    d = len(x)
    states, digits = orbit(x, sign)
    linear = vconst(x)
    error = (ZERO,)*d
    # error holds the sum in (7); its one-step recursion follows directly.
    for k, digit in enumerate(digits):
        assert vadd(linear, error) == vconst(states[k])
        # Check (8)--(9) with exact, unmodded polynomials.
        xi = sub(digit, r_dot(error, sign))
        phase_difference = sub(r_dot(linear, sign), xi)
        assert phase_difference == (certified_floor(
            r_dot(vconst(states[k]), sign), d),)
        linear = M(linear, sign)
        error = vadd(M(error, sign), (ZERO,)*(d-1) + (digit,))
    assert vadd(linear, error) == vconst(states[-1])
    return len(digits)


def check_pairs(d, sign):
    box = list(product(range(-1, 2), repeat=d))
    no_carry = with_carry = boundary = 0
    for x in box:
        state_x, dx = orbit(x, sign)
        for a in box:
            state_a, da = orbit(a, sign)
            xa = tuple(i+j for i, j in zip(x, a))
            state_xa, _ = orbit(xa, sign)
            first_carry = None
            for k in range(6):
                c = certified_floor(add(dx[k], da[k]), d)
                assert c in (0, 1)
                if c and first_carry is None:
                    first_carry = k
                if first_carry is None:
                    assert state_xa[k+1] == tuple(
                        i+j for i, j in zip(state_x[k+1], state_a[k+1]))
                elif first_carry == k:
                    # Exactly one extra floor at the first carry.
                    expected = tuple(i+j for i, j in
                                     zip(state_x[k+1], state_a[k+1]))
                    expected = expected[:-1] + (expected[-1]-1,)
                    assert state_xa[k+1] == expected
            if first_carry is None:
                no_carry += 1
                if any(x) and any(a) and ZERO in dx[:6]:
                    boundary += 1
            else:
                with_carry += 1
    assert no_carry and with_carry and boundary
    assert no_carry + with_carry == len(box)**2
    return no_carry, with_carry, boundary


def main():
    total_orbit_steps = total_pairs = 0
    for d in (2, 3, 4):
        for sign in (1, -1):
            orbit_steps = 0
            zero_terminal = 0
            for x in product(range(-2, 3), repeat=d):
                orbit_steps += check_expansion_and_phase(x, sign)
                states, _ = orbit(x, sign)
                if states[-1] == (0,)*d:
                    zero_terminal += 1
            if sign == 1:
                assert zero_terminal == 5**d
            else:
                states, _ = orbit((1,)*d, sign)
                assert all(z == (1,)*d for z in states)
            no_carry, with_carry, boundary = check_pairs(d, sign)
            total_orbit_steps += orbit_steps
            total_pairs += no_carry + with_carry
            print(f"d={d} sign={sign:+d}: orbit-step identities={orbit_steps}; "
                  f"zero terminals={zero_terminal}/{5**d}; "
                  f"pairs no-carry={no_carry}, with-carry={with_carry}, "
                  f"nonzero boundary no-carry={boundary}")
    print("total orbit-step identities:", total_orbit_steps)
    print("total six-step pair tests:", total_pairs)
    print("PASS: exact finite orbit/phase/carry regressions; not a tiling proof.")


if __name__ == "__main__":
    main()
