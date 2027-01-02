"""Finite-grid numerical illustrations, not an error-certified integration proof."""
from math import exp, isclose
from itertools import product


def grid(lambdas, rho, n):
    # x/sqrt(rho) in the positive orthant. The common volume,
    # normalizing and symmetry factors cancel in ratios of moments.
    d = len(lambdas)
    sq = [((k + 0.5) / n) ** 2 for k in range(n)]
    ws = [[exp(-rho * z / (2 * lam)) for z in sq] for lam in lambdas]
    Z = 0.0
    first = [0.0] * d
    mixed = [[0.0] * d for _ in range(d)]
    # Coordinate bins also retain the total squared norm's moment,
    # giving an independent finite conditional expectation check.
    marg = [[0.0] * n for _ in range(d)]
    totals = [[0.0] * n for _ in range(d)]
    count = 0
    for ks in product(range(n), repeat=d):
        y = [sq[k] for k in ks]
        T = sum(y)
        if T >= 1.0:
            continue
        w = 1.0
        for i, k in enumerate(ks):
            w *= ws[i][k]
        Z += w
        count += 1
        for i, k in enumerate(ks):
            wi = w * y[i]
            first[i] += wi
            marg[i][k] += w
            totals[i][k] += w * T
            for j in range(d):
                mixed[i][j] += wi * y[j]

    m = [v / Z for v in first]
    C = [[mixed[i][j] / Z - m[i] * m[j]
          for j in range(d)] for i in range(d)]
    row = [C[i][i] - sum(abs(C[i][j]) for j in range(d) if j != i)
           for i in range(d)]
    # Identity (7) for the finite-grid measure, by direct pair sums.
    for i in range(d):
        active = [k for k in range(n) if marg[i][k] > 0.0]
        g = {k: totals[i][k] / marg[i][k] for k in active}
        pair = sum(marg[i][k] * marg[i][l]
                   * (sq[k] - sq[l]) * (g[k] - g[l])
                   for k in active for l in active) / (2 * Z * Z)
        assert isclose(pair, sum(C[i]), rel_tol=1e-8, abs_tol=1e-12)
        assert C[i][i] > 0.0
    assert all(C[i][j] < 0.0 for i in range(d) for j in range(d) if i != j)
    assert min(row) > 0.0
    return count, min(row)


def main():
    cases = [
        ((1.0,), 0.5), ((0.25,), 2.0),
        ((1.0, 1.0), 0.5), ((0.2, 3.0), 2.0),
        ((1.0, 2.0), 8.0),
        ((1.0, 1.0, 1.0), 0.5), ((0.5, 2.0, 5.0), 2.0),
        ((1.0, 2.0, 4.0), 9.0),
        ((1.0, 1.0, 1.0, 1.0), 1.0),
        ((0.5, 1.0, 2.0, 5.0), 4.0),
    ]
    total = 0
    rows = 0
    for lam, rho in cases:
        d = len(lam)
        levels = {1: (128, 256), 2: (48, 96),
                  3: (24, 48), 4: (16, 32)}[d]
        c1, a = grid(lam, rho, levels[0])
        c2, b = grid(lam, rho, levels[1])
        total += c1 + c2
        rows += 2 * d
        print(f"nu={d}, lambda={lam}, rho={rho}: "
              f"minimum scaled margin {a:.6f}, {b:.6f}")
    print(f"PASS (numerical only): {len(cases)} cases, "
          f"{2 * len(cases)} grids, {total} accepted grid points, "
          f"{rows} row and pair-identity checks.")


if __name__ == "__main__":
    main()
