#!/usr/bin/env python3
"""Exact finite regressions for the lower-measure concentration proof.

These checks do not compute the limit measure or prove its limiting properties.
"""
from fractions import Fraction as F
from itertools import product
from random import Random
from collections import Counter


def sums(xs):
    s = {0}
    for x in xs:
        s |= {a + x for a in s}
    return s


def relation(q, v, tail):
    """Return whether a nonzero new difference collides with a seed difference."""
    for coefs in product((-1, 0, 1), repeat=len(tail)):
        if not any(coefs):
            continue
        d = sum(c*x for c, x in zip(coefs, tail))
        if d % v == 0 and abs(d // v) <= q-1:
            return True
    return False


def seed_regressions():
    count = clean = 0
    for q in range(1, 7):
        for v in range(1, 4):
            old = [v]*(q-1)
            seed = sums(old)
            assert seed == set(range(0, q*v, v))
            assert F(len(seed), 2**len(old)) == F(q, 2**(q-1))
            # Exhaustively test all small new multisets (ordered labels).
            for r in range(4):
                for tail in product(range(1, 9), repeat=r):
                    cardinality = len(sums(old + list(tail)))
                    no_new_collision = not relation(q, v, tail)
                    assert (cardinality == q*2**r) == no_new_collision
                    count += 1
                    if no_new_collision:
                        assert F(cardinality, 2**(q-1+r)) == F(q, 2**(q-1))
                        clean += 1
    return count, clean


def pair_count_checks(previous, new):
    s = sums(previous)
    epsilons = tuple(product((0, 1), repeat=len(new)))
    shifts = [sum(e*x for e, x in zip(eps, new)) for eps in epsilons]
    candidates = Counter(a + shift for a in s for shift in shifts)
    delta = len(s)*2**len(new)-len(candidates)
    pairs = sum(c*(c-1)//2 for c in candidates.values())
    assert delta >= 0 and delta <= pairs
    t_before = F(len(s), 2**len(previous))
    t_after = F(len(candidates), 2**(len(previous)+len(new)))
    assert t_before - t_after == F(delta, 2**(len(previous)+len(new)))
    assert len(candidates) == len(sums(previous + new))
    return delta


def overlap_regressions():
    rng = Random(87)
    count = 0
    for _ in range(700):
        old = [rng.randrange(1, 21) for _ in range(rng.randrange(0, 8))]
        new = [rng.randrange(1, 21) for _ in range(rng.randrange(0, 6))]
        pair_count_checks(old, new)
        count += 1

    # Independent finite laws with nonuniform probabilities.  We explicitly
    # sum their normalized losses and verify the anti-concentration bound.
    expectations = 0
    for _ in range(140):
        old = [rng.randrange(1, 14) for _ in range(rng.randrange(0, 6))]
        r = rng.randrange(0, 4)
        laws = []
        for _ in range(r):
            values = rng.sample(range(1, 16), rng.randrange(1, 5))
            weights = [rng.randrange(1, 5) for _ in values]
            laws.append(tuple(zip(values, (F(w, sum(weights)) for w in weights))))
        pmax = max((p for law in laws for x, p in law), default=F(0))
        expected = F(0)
        mass = F(0)
        for sample in product(*laws):
            pr = F(1)
            new = []
            for x, p in sample:
                new.append(x)
                pr *= p
            mass += pr
            delta = pair_count_checks(old, new)
            expected += pr*F(delta, 2**(len(old)+r))
        assert mass == 1
        M = len(sums(old))
        assert expected <= pmax * F(4**r*M*M, 2**(len(old)+r))
        assert expected <= pmax * 2**(len(old)+r)
        expectations += 1
    return count, expectations


def parameter_checks():
    lam, lam1, eta = F(5, 8), F(17, 27), F(1, 1000)
    assert 0 < lam < lam1 < 1
    assert 3**17 < 2**27
    height_rate = 1-lam-eta
    assert height_rate == F(187, 500)
    floor_rate = F(19,20)*height_rate
    assert floor_rate == F(3553,10000) > F(1,3)
    # log((1+z)/(1-z)) > 2z for 0<z<1.
    # Hence log(8/5)>6/13 and log 2>2/3.
    assert F(3,13) == (F(8,5)-1)/(F(8,5)+1)
    assert F(1,3) == (F(2)-1)/(F(2)+1)
    I_upper = 1-lam-(lam-eta)*F(6,13)
    assert I_upper == F(87,1000)
    a_upper = 3*I_upper / F(2,3)
    assert a_upper == F(783,2000) < F(2,5)
    # The strict linear height margin dominates the two rounding losses.
    for n in range(1, 5001):
        for extra in (0, 1, 17, 100):
            # Any integer height at least ceil(height_rate*n) satisfies the bound.
            H = (height_rate*n).__ceil__()+extra
            a = (19*H)//20
            assert F(a) >= floor_rate*n - 1
    print("Exact constants: tilted-rate relation, height margin 3553/10000, exponent <783/2000<2/5; 20000 integer floor checks")


def main():
    total, clean = seed_regressions()
    print(f"Seeded collision equivalence: {total} finite labeled tests; {clean} without new collisions")
    geometric, expected = overlap_regressions()
    print(f"Translate-overlap counting: {geometric} deterministic samples, {expected} exact finite-law expectations")
    parameter_checks()
    print("PASS: exact finite regressions only; all limiting assertions are by mathematical proof.")


if __name__ == "__main__":
    main()
