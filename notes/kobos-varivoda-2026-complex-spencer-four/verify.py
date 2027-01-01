"""Exact finite checks of proof identities and examples, not a grid proof."""
from fractions import Fraction as F
from itertools import combinations, permutations, product


def sgn(t):
    assert t != 0
    return 1 if t > 0 else -1


def partitions():
    return [((0, j), tuple(k for k in range(1, 4) if k != j))
            for j in range(1, 4)]


def crossing(order, pair):
    (i, j), (k, l) = pair
    pos = {a: n for n, a in enumerate(order)}
    return ((min(pos[k], pos[l]) < pos[i] < max(pos[k], pos[l])) !=
            (min(pos[k], pos[l]) < pos[j] < max(pos[k], pos[l])))


def circle_signs():
    orders = list(permutations(range(4)))
    parts = partitions()
    count = 0
    for alpha, beta in product(orders, repeat=2):
        pa = {r: n for n, r in enumerate(alpha)}
        pb = {r: n for n, r in enumerate(beta)}
        ca = [P for P in parts if crossing(alpha, P)]
        cb = [P for P in parts if crossing(beta, P)]
        assert len(ca) == len(cb) == 1
        equivalent = any(beta == alpha[j:] + alpha[:j] or
                         beta == alpha[::-1][j:] + alpha[::-1][:j]
                         for j in range(4))
        assert equivalent == (ca == cb)
        for P in parts:
            (i, j), (k, l) = P
            sign = lambda pos, m: sgn((pos[k]-pos[m])*(pos[l]-pos[m]))
            old = sign(pa, i)*sign(pb, j)
            new = sign(pa, j)*sign(pb, i)
            assert (old != new) == (crossing(alpha, P) != crossing(beta, P))
            count += 1
    return count


def compositions(n):
    for cuts in combinations(range(1, n), 3):
        marks = (0,) + cuts + (n,)
        yield tuple(marks[j+1]-marks[j] for j in range(4))


def gap_checks():
    count = 0
    for n in range(4, 11):
        for a, b in product(compositions(n), repeat=2):
            s = (a[0]+b[1], a[3]+b[2])
            t = (a[1]+b[0], a[2]+b[3])
            assert sum(s)+sum(t) == 2*n
            assert min(sum(s), sum(t)) <= n
            count += 1
    return count


def pair_bounds():
    q_checks = corner_checks = 0
    # Rational sine and cosine pairs for angles in (0, pi).
    vals = [F(i, j) for j in range(1, 8) for i in range(1, 8)]
    unit = {((1-z*z)/(1+z*z), 2*z/(1+z*z)) for z in vals}
    for (cx, sx), (cy, sy) in product(sorted(unit), repeat=2):
        assert cx*cx+sx*sx == cy*cy+sy*sy == 1
        C = cx*cy-sx*sy
        q = (1-sx*sx-sy*sy)/(2*sx*sy)
        assert q == C+C*C/(2*sx*sy)
        assert min(q, 1) >= C
        assert q >= F(-1, 2)
        q_checks += 1
    # Prove the stronger rational corner bound on a finite grid:
    # u^2+v^2-sqrt(2)uv <= u^2+v^2-uv <= c^2 for 0<=u,v<=c.
    for m in range(1, 21):
        c = F(m, 20)
        for i, j in product(range(m+1), repeat=2):
            u, v = F(i, 20), F(j, 20)
            assert u*u+v*v-u*v <= c*c
            corner_checks += 1
    return q_checks, corner_checks


def sparse_and_cycles():
    triangles = [tuple(combinations(T, 2))
                 for T in combinations(range(4), 3)]
    hall = lifts = 0
    for n in range(1, 5):
        for rows in product(triangles, repeat=n):
            if n == 4 and len(set(rows)) == 1:
                continue
            for m in range(1, n+1):
                for ix in combinations(range(n), m):
                    assert len(set().union(*(set(rows[i]) for i in ix))) >= m
            assert any(len(set(E)) == n for E in product(*rows))
            hall += 1
    # In units pi/3, each closed arc lift is [c-1,c+1].
    # Test all integer-center lifts on the 3- and 4-cycles.
    for n in (3, 4):
        for centers in product(range(6), repeat=n):
            low, high = sum(centers)-n, sum(centers)+n
            target = 6*((low+5)//6)
            assert low <= target <= high
            assert any((sum(centers)+sum(d)) % 6 == 0
                       for d in product((-1, 0, 1), repeat=n))
            lifts += 1
    return hall, lifts


def add(a, b):
    return (a[0]+b[0], a[1]+b[1])


def sub(a, b):
    return (a[0]-b[0], a[1]-b[1])


def mul(a, b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])


def scale(a, r):
    return (r*a[0], r*a[1])


def norm2(a):
    return a[0]*a[0]+a[1]*a[1]


one, minus = (F(1), F(0)), (F(-1), F(0))
I, negI, zero = (F(0), F(1)), (F(0), F(-1)), (F(0), F(0))
four = (one, I, minus, negI)


def dot(row, x):
    z = zero
    for a, b in zip(row, x):
        z = add(z, mul(a, b))
    return z


def check_matrix(M, x):
    assert all(norm2(z) <= 1 for row in M for z in row)
    assert all(norm2(z) == 1 for z in x)
    vals = [norm2(dot(row, x)) for row in M]
    assert max(vals) <= 4
    return max(vals)


def example_checks():
    peaks = []
    # Nonorthogonal unit-entry crossing-order example.
    U = [(one, one, one, one),
         (one, I, one, minus),
         (one, minus, one, I),
         (one, negI, one, negI)]
    x = (one, minus, minus, one)
    peaks.append(check_matrix(U, x))
    # Same phase solution is valid for row-specific paired moduli.
    M = [tuple(scale(z, r if j < 2 else s) for j, z in enumerate(row))
         for row, (r, s) in zip(U, [(F(2,3), F(1)),
                                    (F(1), F(3,5)),
                                    (F(1,4), F(4,5)),
                                    (F(0), F(2,7))])]
    peaks.append(check_matrix(M, x))
    # Distinct orders with no antipodal pairs, all angles in [0,pi/2].
    # Rational phases make squared norm checking exact.
    u, v = (F(4,5), F(3,5)), (F(3,5), F(4,5))
    U2 = [(one, a, g, mul(g, b)) for a, b, g in
          zip((one,u,v,I), (one,v,u,I), (one,u,v,one))]
    peaks.append(check_matrix(U2, x))
    # For delta=pi/2, (1+1/sqrt(2))/2 < 7/8. Use arbitrary,
    # unequal rational moduli >=7/8 to illustrate robustness.
    assert F(3,4)**2 > F(1,2)
    M2 = [tuple(scale(z, F(56+(5*i+3*j)%9,64))
                for j,z in enumerate(row)) for i,row in enumerate(U2)]
    peaks.append(check_matrix(M2, x))
    # Sparse and heavy-triple examples, same designated pair selection.
    # Check an exact phase witness by a small rational candidate set.
    base = [(one,I,minus,one), (I,one,negI,minus),
            (minus,I,one,negI), (negI,minus,I,one)]
    for sparse in (True, False):
        M3 = [tuple(scale(z, (F(0) if sparse else F(1,6))
                          if i==j else F(7,10))
                    for j,z in enumerate(row)) for i,row in enumerate(base)]
        for xyz in product(four, repeat=3):
            xx = (one,)+xyz
            if all(norm2(dot(row,xx)) <= 4 for row in M3):
                peaks.append(check_matrix(M3, xx))
                break
        else:
            raise AssertionError("illustrative witness missing")
    return peaks


if __name__ == "__main__":
    print(f"circular order and crossing sign checks: {circle_signs()}")
    print(f"half-gap exchange checks: {gap_checks()}")
    q, c = pair_bounds()
    print(f"rational trigonometric identities: {q}; corner bounds: {c}")
    h, e = sparse_and_cycles()
    print(f"support-family Hall checks: {h}; discrete cycle lifts: {e}")
    print("example squared maxima:", ", ".join(map(str, example_checks())))
    print("PASS (exact finite identities and examples; continuous proof in note)")
