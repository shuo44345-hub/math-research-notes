"""Exact finite checks for the accompanying Hanusa--Nath note."""
from collections import Counter


def partition_numbers(N):
    p = [0] * (N + 1)
    p[0] = 1
    for d in range(1, N + 1):
        for k in range(d, N + 1):
            p[k] += p[k - d]
    return p


def self_conjugate_counts(N, p):
    s = [0] * (N + 1)
    j, T = 0, 0
    while T <= N:
        for m in range(T, N + 1, 4):
            s[m] += p[(m - T) // 4]
        j += 1
        T = j * (j + 1) // 2
    return s


def odd_product(N):
    s = [0] * (N + 1)
    s[0] = 1
    for d in range(1, N + 1, 2):
        for m in range(N, d - 1, -1):
            s[m] += s[m - d]
    return s


def odd_diagonals(n, maximum):
    if n == 0:
        yield ()
    else:
        upper = min(n, maximum)
        if upper % 2 == 0:
            upper -= 1
        for d in range(upper, 0, -2):
            for rest in odd_diagonals(n - d, d - 2):
                yield (d,) + rest


def direct_hook_counts(n):
    counts = Counter()
    for delta in odd_diagonals(n, n):
        first = tuple(i + (d - 1) // 2
                      for i, d in enumerate(delta, 1))
        shape = first + tuple(sum(length >= k for length in first)
                              for k in range(len(first) + 1,
                                             first[0] + 1))
        assert sum(shape) == n
        assert all(a >= b for a, b in zip(shape, shape[1:]))
        assert all(d > 0 for d in shape)
        assert shape == tuple(sum(length >= j for length in shape)
                              for j in range(1, shape[0] + 1))
        recovered = tuple(2 * (shape[i] - i - 1) + 1
                          for i in range(len(shape)) if shape[i] >= i + 1)
        assert recovered == delta
        hooks = [shape[i] + shape[j] - i - j - 1
                 for i in range(len(shape)) for j in range(shape[i])]
        assert len(hooks) == n and all(h > 0 for h in hooks)
        counts[(all(h % 10 for h in hooks),
                all(h % 12 for h in hooks))] += 1
    return counts


def main():
    N = 12 * 999 - 1
    p = partition_numbers(N // 4)
    s = self_conjugate_counts(N, p)
    assert s[:257] == odd_product(256)
    print("Gauss triangular convolution / direct odd product: 257 exact coefficients")
    for r in range(2, 16):
        gap = p[r] - p[r - 1]
        assert gap > 0 and 4 * r * gap * gap >= p[r] * p[r]
    for m in range(8, 12):
        assert (s[m], s[m - 4]) == (2, 1)
    assert all(s[m] >= 3 for m in range(12, 18))
    assert 4 * (4 * 21 + 4 * 15) < 3 * 15 * 21
    assert 8**30 > 256 * 1000**3 * 3**30
    print("Integer checks: 14 ordinary ratios, 10 self-conjugate small cases, exact constant inequalities")

    def S(m):
        return s[m] if m >= 0 else 0

    signs = Counter()
    exceptions = []
    for t in range(3, 1000):
        a = t * (t - 3) // 2
        b = (t + 1) * (t - 2) // 2
        for n in range(8 * t, 12 * t):
            x, y = n - 4 * t, n - 8 * t
            D = t * S(x) - (t + 1) * S(x - 4) + b * S(y - 8) - a * S(y)
            signs[(D > 0) - (D < 0)] += 1
            if D <= 0:
                exceptions.append((t, n, D))
    assert sum(signs.values()) == 1997988
    assert (signs[-1], signs[0], signs[1]) == (0, 1, 1997987)
    assert exceptions == [(5, 40, 0)]
    print(f"Exact band t=3..999, 8t<=n<12t: {sum(signs.values())} comparisons")
    print(f"Positive {signs[1]}, zero {signs[0]}, negative {signs[-1]}; exceptions {exceptions}")
    assert (S(40), S(20), S(16), S(0)) == (46, 7, 5, 1)
    assert S(40) - 5 * S(20) + 5 * S(0) == S(40) - 6 * S(16) == 16
    counts = direct_hook_counts(40)
    expected = {(True, True): 6, (True, False): 10,
                (False, True): 10, (False, False): 20}
    assert dict(counts) == expected
    print("n=40: 46 self-conjugates; both cores 6, 10 only 10, 12 only 10, neither 20")
    print("sc10(40)=sc12(40)=16 (already tabulated by Hanusa--Nath)")
    print("PASS: exact finite portion and illustrative independent checks")


if __name__ == "__main__":
    main()
