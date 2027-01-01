#!/usr/bin/env python3
"""Exact finite regression checks for the Firey chord and transfer proofs."""
from fractions import Fraction as F
from itertools import product


def signed_power(x, q):
    return x * abs(x) ** (q - 2)


def scalar_checks():
    count = 0
    for q in (4, 6, 8, 10):
        grid = [F(i, 3) for i in range(-12, 13)]
        for x, y in product(grid, repeat=2):
            lhs = (signed_power(x, q) - signed_power(y, q)) * (x - y)
            rhs = F(1, 2 ** (q - 2)) * abs(x - y) ** q
            assert lhs >= rhs
            count += 1
    return count


def transfer_checks():
    # Here u=t**q, a=alpha**q, b=beta**q, and sigma0 is g_D(a_vector)**q.
    # All radical expressions in (11)--(12) and (15) are raised to q.
    grid = [F(i, 12) for i in range(13)]
    count = equal_budget = 0
    for a in grid:
        for b in grid:
            if a + b > 1:
                continue
            for u in grid[:-1]:
                alpha_prime_power = 1 - u * b
                beta_prime_power = u * b
                tau_power = u * a / alpha_prime_power
                assert alpha_prime_power > 0
                assert alpha_prime_power + beta_prime_power == 1
                assert 0 <= tau_power <= u
                assert alpha_prime_power * (1 - tau_power) == 1 - u * (a + b)
                assert alpha_prime_power * (1 - tau_power) >= 1 - u
                if a + b == 1:
                    assert alpha_prime_power * (1 - tau_power) == 1 - u
                    equal_budget += 1
                for gauge_power in (F(0), F(1, 4), F(1, 2), F(1)):
                    sigma_power = tau_power * gauge_power
                    assert 0 <= sigma_power <= tau_power
                    assert alpha_prime_power * (1 - sigma_power) >= 1 - u
                    count += 1
    return count, equal_budget


def dual_ray_checks():
    # Actual A = image B_q^4 with columns (1,0,h),(1,0,-h),(0,1,0),(0,1,0).
    # For r>s signed integers, choose h=(r^(q-1)-s^(q-1))/2>0,
    # dual horizontal coordinate k=(r^(q-1)+s^(q-1))/2 and w^(q-1).
    # U=(r^(q-1),s^(q-1),w^(q-1),w^(q-1)).
    # M_p=||U||_p^p; J_p(U)=(r,s,w,w)/M_p^(1/q).
    # D=2^(1/p) B_q^2, so g_D(x)^q and <dual,x>/||U||_p are rational.
    count = strict = zero = 0
    for q in (4, 6, 8):
        for r, s, w in product(range(-3, 4), range(-3, 4), range(-2, 3)):
            if r <= s:
                continue
            rp, sp, wp = r ** (q - 1), s ** (q - 1), w ** (q - 1)
            h, k = F(rp - sp, 2), F(rp + sp, 2)
            assert h > 0
            # Reflected other dual input swaps the first two coordinates,
            # negating each, and negates horizontal-only coordinates.
            assert k + h == rp and k - h == sp
            mp = abs(r) ** q + abs(s) ** q + 2 * abs(w) ** q
            assert mp > 0
            tp = F(abs(r + s) ** q + abs(2 * w) ** q, 2 ** (q - 1) * mp)
            support_fraction = F(k * (r + s) + wp * (2 * w), mp)
            halfheight_fraction = F(h * (r - s), mp)
            assert 0 <= tp < 1
            assert support_fraction + halfheight_fraction == 1
            assert halfheight_fraction > 0
            assert support_fraction >= tp
            strict += support_fraction > tp
            zero += tp == 0
            count += 1
    return count, strict, zero


def support_checks():
    count = 0
    for q in (4, 6, 8, 10):
        # p=q/(q-1); 2^p < 4 equivalently 2^q < 4^(q-1).
        # The reflected four-generator A has equal h_D on both axes but
        # different h_A((axis,1))^p values, excluding a gauge-radial profile.
        assert 2 ** q < 4 ** (q - 1)
        count += 1
    return count


if __name__ == "__main__":
    print("scalar signed-grid checks:", scalar_checks())
    n, e = transfer_checks()
    print("rational q-budget transfer checks:", n, "of which equality-budget triples:", e)
    n, s, z = dual_ray_checks()
    print("actual reflected zonotope dual-ray checks:", n, "strict:", s, "central:", z)
    print("nonradial support exponent checks:", support_checks())
    print("PASS: finite exact regressions only; analytic proof required for the theorem.")
