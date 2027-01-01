#!/usr/bin/env python3
"""Exact rational regression checks for the quadrilateral note."""
from fractions import Fraction as F
from itertools import combinations, product


def point(x, y):
    return F(x), F(y)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def mul(a, s):
    return tuple(x * s for x in a)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def edges(poly):
    return zip(poly, poly[1:] + poly[:1])


def area(poly):
    return abs(sum((det(a, b) for a, b in edges(poly)), F(0))) / 2


def intersection(a, b, c, d):
    e, f = sub(b, a), sub(d, c)
    denom = det(e, f)
    assert denom != 0
    s = det(sub(c, a), f) / denom
    t = det(sub(c, a), e) / denom
    o = add(a, mul(e, s))
    assert o == add(c, mul(f, t))
    return o, s, t


def diameter_sq(poly):
    return max(dot(sub(a, b), sub(a, b)) for a, b in combinations(poly, 2))


def check_examples():
    examples = [
        ([point(20, 0), point(-3, 15), point(-10, 0), point(2, -10)],
         F(375), F(900), (F(2, 3), F(3, 5)), -1, (1, 1)),
        ([point(20, 0), point(3, 15), point(-10, 0), point(-2, -10)],
         F(375), F(900), (F(2, 3), F(3, 5)), 1, (1, 1)),
        ([point(2, 0), point(3, 0), point(F(-1, 2), 5), point(F(-1, 10), 1)],
         F(13, 2), F(149, 4), (F(1, 13), F(5, 13)), 1, (-1, 1)),
    ]
    for P, expect_A, expect_D2, split, sign_diag, sign_rays in examples:
        assert all(det(sub(P[(i+1)%4], P[i]), sub(P[(i+2)%4], P[(i+1)%4])) > 0
                   for i in range(4))
        A, D2 = area(P), diameter_sq(P)
        assert (A, D2) == (expect_A, expect_D2)
        assert D2/A < 6 and (D2/A)**2 < 37
        a, b, c, d = P
        O, s, t = intersection(a, c, b, d)
        assert (s, t) == split
        assert 0 < s < 1 and 0 < t < 1
        short1, short2 = min(s, 1-s), min(t, 1-t)
        assert short1 != short2 and max(short1, short2) < F(1, 2)
        long1 = sub(a if s > F(1, 2) else c, O)
        long2 = sub(b if t > F(1, 2) else d, O)
        assert sign_diag * dot(long1, long2) > 0
        for j, sign in enumerate(sign_rays):
            a1, b1, c1, d1 = P[j:] + P[:j]
            R, r, z = intersection(a1, b1, c1, d1)
            # Neither line intersection belongs to a side segment.
            assert not 0 <= r <= 1 and not 0 <= z <= 1
            # Side endpoint vectors on each ray point the same way.
            assert dot(sub(a1, R), sub(b1, R)) > 0
            assert dot(sub(c1, R), sub(d1, R)) > 0
            assert sign * dot(sub(a1, R), sub(c1, R)) > 0
        print("example", A, D2, "D^2/A", D2/A, "short fractions",
              short1, short2, "diagonal sign", sign_diag, "ray signs", sign_rays)
    assert min(F(1, 3), F(2, 5))/2 == F(1, 6)


def clip(poly, nx, ny, h):
    """Closed half-plane nx*x+ny*y>=h, exact polygon clipping."""
    out = []
    for a, b in edges(poly):
        q = nx*a[0] + ny*a[1] - h
        r = nx*b[0] + ny*b[1] - h
        if q >= 0:
            out.append(a)
        if q*r < 0:
            out.append(add(a, mul(sub(b, a), q/(q-r))))
    return out


def diagonal_caps():
    # Choose rational median offsets by choosing ratios with rational
    # sqrt((a+c)/(2a)) and sqrt((b+d)/(2b)).
    configs = [(25, 7, 49, 23, 5, 7),
               (16, 2, 25, 7, 4, 5),
               (9, 9, 25, 7, 0, 5)]
    checks = 0
    for a, c, b, d, m, n in configs:
        for swapped in (False, True):
            if swapped:
                a, c, b, d, m, n = b, d, a, c, n, m
            Q = [point(a, 0), point(0, b), point(-c, 0), point(0, -d)]
            A = area(Q)
            M = clip(Q, 1, 0, F(m))
            assert area(M) == A/2
            for sgn, L in [(1, b), (-1, d)]:
                f = F(L, b+d)
                for j in range(1, 17):
                    r = F(j, 16)
                    p = f*r*r
                    h = L*(1-r)
                    C = clip(Q, 0, sgn, h)
                    assert area(C) == A*p
                    if p <= F(1, 2):
                        assert area(clip(M, 0, sgn, h)) <= A*p/2
                        checks += 1
                # Every height-branch section has scaled interval endpoints.
                for j in range(1, 17):
                    r = F(j, 16)
                    g = max(F(0), a*r-m)/((a+c)*r)
                    prev = F(j-1,16)
                    prev_g = max(F(0), a*prev-m)/((a+c)*prev) if prev else F(0)
                    assert g >= prev_g
                    checks += 1
    return checks


def interval_tail(left, right, m):
    assert left < right
    return min(F(1), max(F(0), (right-m)/(right-left)))


def wedge_sections():
    checks = 0
    for a, b, d, c in product(range(1, 5), repeat=4):
        if not a < b or not d < c:
            continue
        # Both coordinate versions of the section formula are tested.
        for A, B, D, C in [(a,b,d,c), (d,c,a,b)]:
            Q = [point(A,0), point(B,0), point(0,C), point(0,D)]
            former = None
            for k in range(1, 12):
                y = F(k*C,12)
                l = max(F(0), A*(1-y/D))
                r = B*(1-y/C)
                # Independently calculate the intersection of the horizontal
                # line with all non-horizontal edge segments.
                xs = []
                for P1, P2 in edges(Q):
                    if P1[1] != P2[1] and min(P1[1],P2[1]) <= y <= max(P1[1],P2[1]):
                        f = (y-P1[1])/(P2[1]-P1[1])
                        xs.append(P1[0]+f*(P2[0]-P1[0]))
                assert l == min(xs) and r == max(xs)
                assert l < r
                if former:
                    l0,r0 = former
                    assert l <= l0 and r <= r0
                    for j in range(0,13):
                        m = F(j*B,12)
                        assert interval_tail(l,r,m) <= interval_tail(l0,r0,m)
                        checks += 1
                former = l,r
    return checks


def cap_crossings():
    # In each polygon collect rational-slope caps with equal exact areas.
    # Compare every two distinct slopes within each group and several
    # arbitrary right-halfplane thresholds, not only a true median.
    polys = [
        [point(0,0), point(4,0), point(4,4), point(0,4)],
        [point(0,0), point(4,0), point(3,4), point(0,3)],
        [point(1,0), point(4,0), point(0,5), point(0,2)],
    ]
    checks = pairs = 0
    for Q in polys:
        groups = {}
        A = area(Q)
        for slope in [F(i,2) for i in range(-8,9)]:
            for h in [F(i,2) for i in range(-16,25)]:
                C = clip(Q, -slope, F(1), h)
                ar = area(C)
                if 0 < ar <= A/2:
                    groups.setdefault(ar, []).append((slope,C))
        for ar, caps in groups.items():
            for (s1,C1),(s2,C2) in combinations(sorted(caps, key=lambda q:q[0]),2):
                if s1 == s2:
                    continue
                pairs += 1
                for m in [F(i,4) for i in range(0,17)]:
                    assert area(clip(C1,1,0,m)) >= area(clip(C2,1,0,m))
                    checks += 1
    assert pairs > 0
    return pairs, checks


if __name__ == "__main__":
    check_examples()
    print("diagonal exact cap and section checks", diagonal_caps())
    print("wedge exact section and upper-tail monotonicity checks", wedge_sections())
    print("single-crossing exact equal-area slope pairs / threshold checks", *cap_crossings())
    print("All finite rational regression checks PASS.")
