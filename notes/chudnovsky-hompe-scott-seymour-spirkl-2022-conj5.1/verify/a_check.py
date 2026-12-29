#!/usr/bin/env python3
"""Exact arithmetic checks for the explicit rational threshold; not a graph scan."""
from fractions import Fraction as F
from itertools import product

x=F(70439,200000)
z=1-x
D=((1-2*x)**2-2*x**3)/4
assert D==F(94464770962,32000000000000000)
eps=F("0.000003")
assert 0<D<eps
print("x =",x,"z =",z,"Delta =",D)
checks = [
    ("q bound",eps/x**3 < F(".00007")),
    ("sqrt bound", F(".001733")**2>eps),
    ("t bound",(F(".001733")+eps/x**2)/z < F(".003")),
    ("mean slack",eps/(F(".647")*F(".497")**2) < F(".000019")),
    ("B1 omitted",F(".000019")/F(".005")==F(".0038")),
    ("mean B1 column",x/(2*F(".503")) > F(".3499")),
    ("r2 upper",x*(1-F(1,2)/z)/F(".497") < F(".164")),
    ("error difference", (F(".007")*F(".497"))**2 > 4*eps),
    ("good B1 column",F(".3499")-F(".012")/F(".836") > F(".335")),
    ("mean A1 row", x/(2*z*F(".503")) > F(".539")),
    ("bad A1 mass", eps/(F(".647")*(F(".099")*F(".497"))**2) < F(".002")),
    ("good A1 row",F(".44")-F(".0038") > F(".43")),
    ("B2 nonempty",x*x/F(".503") > F(".24") > F(".003")),
    ("bad A0 mass", F(".003")/F(".09")==F(1,30)),
    ("good A0 row",x/F(".503")-F(".09") > F(".60")),
    ("first forbidden reach",z-F(".002")+F(".003") > z),
    ("second forbidden reach",x-F(1,30)+F(".335") > F(".648") > z),
    ("mixed upper",F(".57")+F(".40") == F(".97")),
]
for name,good in checks:
    assert good,name
    print(name,"PASS")

# The following independent substitution tests check the square completion
# as a polynomial identity on a finite rational grid. The displayed
# algebra in the proof establishes the identity for arbitrary parameters.
count=0
for a,q,t,v in product([F("0.1"),F("0.35"),F("0.4"),F("0.65")],
        [F(0),F(1,3),F(1,2),F(2,3),F(1)],
        [F(1,7),F(2,5),F(1,2),F(9,10)],
        [F(0),F(1,19),F(1,9),F(2)]):
    b=1-a
    u=(a*q*(1-2*t-a)+a*t+v+a*a*q*q/b)/(t*(1-t))
    right=((1-2*a)**2-2*a**3)/4
    left=b*t*(1-t)*(b-u)+(b*t-a*q+(a-b)/2)**2+b*v+a**3*(q-F(1,2))
    assert left==right
    count+=1
print(len(checks),"exact numerical checks and",count,"rational square-completion substitutions PASS")
