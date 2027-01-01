#!/usr/bin/env python3
"""Finite regression for the marked inversion code, not an all-size proof."""
from collections import Counter
from itertools import combinations, permutations, product


def avoids_pair(p):
    # Independent direct quadruple inequalities, no use of the code.
    return not any(a < c < b < d or a < d < b < c
                   for a, b, c, d in combinations(p, 4))


def avoids_D(p):
    # Independent direct triples (213 or 231).
    return not any(b < a < c or c < a < b
                   for a, b, c in combinations(p, 3))


def inv(p):
    return sum(a > b for a, b in combinations(p, 2))


def state(p):
    assert p
    n = len(p)
    tau = max(j for j in range(n + 1)
              if avoids_D(tuple(x for x in p if x > n - j)))
    return n - tau


def prepend(p, a):
    return (a + 1,) + tuple(x + (x >= a + 1) for x in p)


def encode(p):
    # Compute the ordinary inversion table, independent of the state.
    assert p
    table = tuple(sum(x > y for y in p[i+1:]) for i, x in enumerate(p))
    assert table[-1] == 0
    return table[-2::-1] if len(table) > 1 else ()


def decode(code):
    # Recover the permutation by prepend operations from the singleton.
    p = (1,)
    for t, a in enumerate(code, 1):
        assert len(p) == t and 0 <= a <= t
        p = prepend(p, a)
    return p


def admissible(code):
    previous = 0
    for t, a in enumerate(code, 1):
        if not (0 <= a <= t):
            return False
        if a != t:
            if a < previous:
                return False
            previous = a
    return True


def inject_code(w):
    assert admissible(w)
    n = len(w) + 1
    weights = iter([0] + [a for t, a in enumerate(w, 1) if a != t])
    image = tuple(t if t < n and w[t-1] == t else next(weights)
                  for t in range(1, n+1))
    assert next(weights, None) is None
    return image


def inverse_on_image(w):
    assert w and admissible(w)
    n = len(w)
    assert w[-1] < n
    unmarked = [a for t, a in enumerate(w, 1) if a != t]
    assert unmarked and unmarked[0] == 0
    weights = iter(unmarked[1:])
    pre = tuple(t if a == t else next(weights)
                for t, a in enumerate(w[:-1], 1))
    assert next(weights, None) is None and admissible(pre)
    return pre


def check():
    counts = []
    permutation_count = 0
    code_count = 0
    step_count = 0
    image_count = 0

    # Empty permutation maps separately to the singleton.
    assert avoids_pair(()) and avoids_pair((1,))
    assert inv(()) == inv((1,)) == 0
    permutation_count += 1
    image_count += 1
    counts.append(1)
    print("n=0 avoiders=1 images=1 (empty -> singleton)")

    for n in range(1, 9):
        actual = set()
        # Direct enumeration independent of the weighted rule.
        for p in permutations(range(1, n+1)):
            permutation_count += 1
            if avoids_pair(p):
                actual.add(p)

        decoded = set()
        weights = Counter()
        for w in product(*(range(t+1) for t in range(1, n))):
            code_count += 1
            if admissible(w):
                p = decode(w)
                assert p not in decoded and encode(p) == w
                assert inv(p) == sum(w)
                decoded.add(p)
                weights[sum(w)] += 1
        assert actual == decoded
        assert weights == Counter(inv(p) for p in actual)
        counts.append(len(actual))

        images = set()
        new_weights = Counter()
        for p in actual:
            d = state(p)
            assert 0 <= d <= n-1
            # All possible prepend ranks, valid and invalid, checked directly.
            for a in range(n+1):
                q = prepend(p, a)
                step_count += 1
                assert inv(q) == inv(p) + a
                ok = avoids_pair(q)
                assert ok == (d <= a)
                if ok:
                    assert state(q) == (d if a == n else a)
            # Marked zero-insertion, checked by actual output permutation.
            w = encode(p)
            assert decode(w) == p and admissible(w)
            image = inject_code(w)
            assert admissible(image) and sum(image) == sum(w)
            assert len(image) == n and inverse_on_image(image) == w
            q = decode(image)
            assert len(q) == n+1 and q not in images
            assert avoids_pair(q) and inv(q) == inv(p) and encode(q) == image
            images.add(q)
            new_weights[inv(q)] += 1
            image_count += 1
        assert len(images) == len(actual) and new_weights == weights
        print(f"n={n} avoiders={len(actual)} images={len(images)} "
              f"weights={len(weights)}")

    print("avoidance counts n=0..8:", ",".join(map(str, counts)))
    print(f"direct permutations={permutation_count}; bounded code words={code_count}")
    print(f"prepend rank checks={step_count}; injection images={image_count}")
    print("PASS: exact sets, inversion weights, prepend rule, injection and left inverse.")


if __name__ == "__main__":
    check()
