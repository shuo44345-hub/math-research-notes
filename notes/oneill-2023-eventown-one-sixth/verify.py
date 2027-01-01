#!/usr/bin/env python3
"""Exact rational certificate for the continuous bounds (16) and (18)."""
from fractions import Fraction as F
from math import isqrt

D = 10**9
L = 192
t = F(7, 6)
target = F(1, 12)


def upper_sqrt(q):
    """Strict rational upper bound on sqrt(q), with exact inequalities."""
    assert q >= 0
    scaled = q*D*D
    u = isqrt(scaled.numerator // scaled.denominator)
    lo, hi = F(u, D), F(u+1, D)
    assert lo*lo <= q < hi*hi
    return hi


def Glo(a, y, B):
    """Lower bound (19); not the infimum G itself."""
    assert 0 <= a < 1 and y >= 0 and B >= 0
    if a == 0:
        return B
    c1 = max(F(0), a*(2*y+1-a-upper_sqrt((1-a)*(1-a+4*y)))/4)
    w = max(B, a*(3*(1-a)-8*y)/32)
    c2 = (a*(4*y+1-a)
          - upper_sqrt(a*a*(1-a)*(8*y+1-a)+32*a*(1-a)*w))/8
    return max(B+c1, w+c2, B)


def Ilo(v):
    """Nonnegative lower bound on I(max(0,v)) from (20)."""
    if v <= 0:
        return F(0)
    return max(F(0), (v*v+v-((1+4*v)*upper_sqrt(1+4*v)-1)/6)/4)


# Closed intervals cover [1/2,2/3]; the lower corner in (21)
# follows from monotonicity of the exact G, not monotonicity of Glo.
assert F(96,L) == F(1,2) and F(128,L) == F(2,3)
big = []
for i in range(96,128):
    al, au = F(i,L), F(i+1,L)
    assert al < au and t-au >= F(1,2)
    g = Glo(al, t-au, F(0))
    assert g > target, ("case 1", i, g)
    big.append((g,i))
assert len(big) == 32
assert min(big) == (F(2166177767,24000000000),96)


# Closed rectangles cover 0 <= b <= a <= 1/2. For each fixed i
# the j=0..i intervals include every admissible b, including edges.
# The uniform lower bound on a whole rectangle is (23).
small = []
assert F(96,L) == F(1,2)
for i in range(96):
    al, au = F(i,L), F(i+1,L)
    assert al < au <= F(1,2)
    for j in range(i+1):
        bl, bu = F(j,L), F(j+1,L)
        assert 0 <= bl < bu <= au and t-au-bu >= F(1,6)
        J = Ilo(t-au-2*bu)
        B = Glo(bl, t-au-bu, J)
        g = Glo(al, t-au, B)
        assert g > target, ("case 2", i, j, g)
        small.append((g,i,j))
assert len(small) == 96*97//2 == 4656
assert min(small) == (F(96871376933,1152000000000),40,40)

g,i = min(big)
print(f"case 1: {len(big)} closed intervals; all bounds > {target}")
print(f"minimum {g} at i={i}; exact gap {g-target}")
g,i,j = min(small)
print(f"case 2: {len(small)} closed rectangles; all bounds > {target}")
print(f"minimum {g} at (i,j)=({i},{j}); exact gap {g-target}")
print(f"integer square-root enclosure denominator D={D}; grid L={L}")
print("PASS: complete continuous scalar certificate, no set-family enumeration")
