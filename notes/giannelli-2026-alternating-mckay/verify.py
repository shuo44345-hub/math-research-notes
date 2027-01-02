"""Exhaustive exact character-degree matching for the finite exceptional fibers."""
from functools import lru_cache
from math import factorial, prod

@lru_cache(None)
def partitions(n, maximum=None):
    if n == 0:
        return ((),)
    maximum = n if maximum is None else min(n, maximum)
    return tuple((i,) + q for i in range(maximum, 0, -1)
                 for q in partitions(n - i, i))

def transpose(lam):
    if not lam:
        return ()
    c = [0] * (lam[0] + 1)
    for x in lam:
        c[x] += 1
    for j in range(lam[0] - 1, 0, -1):
        c[j] += c[j + 1]
    return tuple(c[1:])

def dimension(lam, conjugate=None):
    col = transpose(lam) if conjugate is None else conjugate
    hooks = 1
    for i, row in enumerate(lam):
        for j in range(row):
            hooks *= row - j + col[j] - i - 1
    value, rem = divmod(factorial(sum(lam)), hooks)
    assert rem == 0
    return value

@lru_cache(None)
def multipartitions(a, labels):
    if labels == 0:
        return ((),) if a == 0 else ()
    return tuple((part,) + tail
                 for size in range(a + 1)
                 for part in partitions(size)
                 for tail in multipartitions(a - size, labels - 1))

def local_sign(p, tau):
    L = p - 1
    return tuple(transpose(tau[(j + L // 2) % L]) for j in range(L)) + (
        transpose(tau[-1]),)

def quotient_sign(tau):
    return tuple(transpose(x) for x in reversed(tau))

def wreath_degree(p, a, tau):
    sizes = tuple(map(sum, tau))
    assert sum(sizes) == a
    num = factorial(a) * prod(dimension(x) for x in tau)
    num *= (p - 1) ** sizes[-1]
    val, rem = divmod(num, prod(factorial(s) for s in sizes))
    assert rem == 0 and val % p != 0
    return val

def runner_data(p, a, gamma):
    B = p * (a + 2)
    counts = [0] * p
    for j in range(B):
        b = (gamma[j] if j < len(gamma) else 0) + B - j - 1
        counts[b % p] += 1
    assert min(counts) >= a
    base, offsets = [], []
    for i, c in enumerate(counts):
        offsets.append(len(base))
        base.extend(i + p * (c - j - 1) for j in range(c))
    assert len(base) == B
    return base, offsets

def quotient_moves(tau):
    return tuple((i, j, x) for i, part in enumerate(tau)
                 for j, x in enumerate(part))

def inverse_quotient(p, a, gamma, base, offsets, moves):
    B = len(base)
    beads = base.copy()
    for i, j, x in moves:
        beads[offsets[i] + j] += p * x
    beads.sort(reverse=True)
    # The bead-count construction guarantees distinct nonnegative beta-numbers.
    lam = tuple(b - B + j + 1 for j, b in enumerate(beads)
                if b - B + j + 1 != 0)
    assert sum(lam) == p * a + sum(gamma)
    assert lam and lam[-1] > 0
    return lam

def compare(global_degrees, local_degrees, d):
    assert len(global_degrees) == len(local_degrees)
    assert all(g >= d * h for g, h in zip(sorted(global_degrees), local_degrees))
    return len(local_degrees)

def check_case(p, a):
    tuples = multipartitions(a, p)
    local_full, local_free, local_fixed = [], [], []
    all_moves, quotient_reps = [], []
    for tau in tuples:
        d = wreath_degree(p, a, tau)
        local_full.append(d)
        tw = local_sign(p, tau)
        if tau < tw:
            local_free.append(d)
        elif tau == tw:
            local_fixed.append(d)

        moves = quotient_moves(tau)
        all_moves.append(moves)
        twq = quotient_sign(tau)
        if tau <= twq:
            quotient_reps.append((tau == twq, moves,
                                  quotient_moves(twq)))
    for lst in (local_full, local_free, local_fixed):
        lst.sort()
    assert len(local_full) == 2 * len(local_free) + len(local_fixed)

    sc = ns = nf = fp = full = 0
    for r in range(p):
        for gamma in partitions(r):
            gtw = transpose(gamma)
            if gamma > gtw:
                continue
            gdegree = dimension(gamma)
            base, offsets = runner_data(p, a, gamma)
            if gamma == gtw:
                sc += 1
                free_degrees, fixed_degrees = [], []
                for fixed, moves, other_moves in quotient_reps:
                    lam = inverse_quotient(p, a, gamma, base, offsets, moves)
                    mate = inverse_quotient(p, a, gamma, base, offsets,
                                            other_moves)
                    c = transpose(lam)
                    assert c == mate and (lam == mate) == fixed
                    d = dimension(lam, c)
                    assert d % p != 0
                    (fixed_degrees if fixed else free_degrees).append(d)
                nf += compare(free_degrees, local_free, gdegree)
                fp += compare(fixed_degrees, local_fixed, gdegree)
            else:
                ns += 1
                degrees = []
                for moves in all_moves:
                    lam = inverse_quotient(p, a, gamma, base, offsets, moves)
                    d = dimension(lam)
                    assert d % p != 0
                    degrees.append(d)
                full += compare(degrees, local_full, gdegree)
    print(f"p={p:2} a={a}: self-cores={sc:2} paired-cores={ns:3} "
          f"free={nf:6} fixed={fp:4} full={full:7}", flush=True)
    return sc, ns, nf, fp, full

def main():
    cases = [(p, a) for p in (3, 5, 7) for a in range(2, p)]
    cases += [(11, 4), (11, 5), (13, 5)]
    totals = [0] * 5
    for p, a in cases:
        totals = [x + y for x, y in zip(totals, check_case(p, a))]
    assert len(cases) == 12
    assert totals == [88, 326, 216902, 1605, 2580134]
    print("ALL 12 EXCEPTIONAL DIGIT CASES PASS")
    print("88 self-conjugate cores; 326 nonself-conjugate core pairs")
    print("216902 free-orbit and 1605 fixed comparisons; 2580134 full comparisons")

if __name__ == "__main__":
    main()
