#!/usr/bin/env python3
"""Finite exact illustrations for the normalized reverse-gauge proof.

No iteration of an unknown nonexpansive map is simulated, and no finite
sample is used to prove the theorem about arbitrary cones or maps.
"""
from fractions import Fraction as Q
from itertools import product


def M(x, p):
    """Order gauge for the nonnegative coordinate cone."""
    assert all(a >= 0 for a in x)
    assert all(b > 0 for b in p)
    return max(a / b for a, b in zip(x, p, strict=True))


def norm_e(x):
    return max(map(abs, x))


def sub(x, z):
    return tuple(a-b for a, b in zip(x, z, strict=True))


def psi(x, p, e):
    return M(x, p) / M(e, p)


def metric_exp(x, p):
    """exp(d_T(x,p)), evaluated exactly for positive vectors."""
    return max(M(x, p), M(p, x))


def main():
    e = (Q(1),)*3
    centers = list(product((Q(1, 4), Q(1), Q(4)), repeat=3))
    points = list(product((Q(0), Q(1, 2), Q(2)), repeat=3))
    support_checks = lip_checks = 0
    for p in centers:
        d = M(e, p)
        weights = tuple(1/(a*d) for a in p)
        assert max(weights) == 1
        assert psi(e, p, e) == 1
        support = weights.index(Q(1))
        for x in points:
            val = psi(x, p, e)
            assert val == max(a*b for a, b in zip(weights, x, strict=True))
            assert x[support] <= val <= M(x, e)
            support_checks += 1
            for z in points:
                assert abs(val-psi(z, p, e)) <= norm_e(sub(x,z))
                lip_checks += 1

    print("Orthant normalized gauge and state domination:", support_checks)
    print("Orthant Lipschitz inequalities, boundary points included:", lip_checks)

    # An illustrative pair (y,p) for each k:
    # y=(2^-k^2,1,1) tends to (0,1,1);
    # p=(2^(-k^2+k),2^k,1) is norm unbounded, while d(p,y)/d(e,y)=1/k.
    # All comparisons below are of exp(distances), as exact rationals.
    count = 0
    for k in range(2, 33):
        y = (Q(1, 2**(k*k)), Q(1), Q(1))
        p = (Q(1, 2**(k*k-k)), Q(2**k), Q(1))
        anchor_R = metric_exp(y, e)
        pair_R = metric_exp(y, p)
        p_R = metric_exp(e, p)
        assert anchor_R == 2**(k*k)
        assert pair_R == 2**k
        assert p_R == 2**(k*k-k)
        assert pair_R**k == anchor_R
        assert M(y, e) == 1
        assert M(p, e) == 2**k
        assert M(e, p) == p_R
        B = M(p, e)/p_R
        assert B == Q(1, 2**(k*k-2*k))
        # (19) and (20), before taking limits.
        assert B <= M(y, e)*pair_R**2/anchor_R
        assert psi(y, p, e) <= pair_R/p_R
        assert psi(y, p, e) <= pair_R**2/anchor_R
        # ψ_p is explicitly close to x↦x_1 at the boundary limit.
        q = (Q(0), Q(1), Q(1))
        assert psi(q, p, e) == Q(1, p_R)
        assert psi(q, p, e) <= psi(y, p, e)+norm_e(sub(q,y))
        count += 1

    print("Exact moving-center/anchor illustrations:", count)
    print("Finite illustrations PASS; the general theorem is analytic.")


if __name__ == "__main__":
    main()
