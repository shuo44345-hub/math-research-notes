from fractions import Fraction as Q
from itertools import combinations
from math import comb

def choose_set(s,k):
    return {frozenset(c) for c in combinations(sorted(s),k)}

def star_union(facets,x,r=4):
    return set().union(*(choose_set(f-{x},r-1) for f in facets if x in f))

# Overlap bounds and exact third-facet supplement.
assert min(2*comb(7,3)-comb(s-1,3) for s in range(1,6)) == 66
assert 2*comb(8,3)-comb(7,3)==77
assert comb(8,3)+comb(7,3)-comb(6,3)==71
F=frozenset(range(8)); G=frozenset([0,1,2,3,4,5,8,9])
assert len(star_union([F,G],0))==60
vals=[]
for H in choose_set(range(12),8)-{F,G}:
    if 0 in H and len(H&F)>=6 and len(H&G)>=6:
        vals.append(len(star_union([F,G,H],0)))
assert vals and min(vals)==65
print("overlap-six supplement:",len(vals),"third facets; minimum star",min(vals))

# Johnson clique dichotomy tested for all candidates relative to the first pair.
A=frozenset(range(8)); B=frozenset([0,1,2,3,4,5,6,8]); S=A&B
cand=[C for C in choose_set(range(11),8)-{A,B}
      if len(C&A)==len(C&B)==7]
assert all(S<=C or C<=A|B for C in cand)
for C,D in combinations(cand,2):
    if len(C&D)==7 and not S<=C:
        assert D<=A|B
print("Johnson-clique local cases:",len(cand))

# Exact weights, degree estimates, and surplus arithmetic.
def fw(a):
    return Q(comb(a-1,2))+Q((a-1)*(9-a),2)+Q(comb(9-a,2),3)
assert min(fw(a) for a in range(3,10))==12
assert min(fw(a) for a in range(4,10))==Q(83,6)
for d in range(1,14):
    q=next(q for q in range(2,14) if comb(q,2)>=d)
    w=max(Q(12),Q(7*q,2),Q(83,6) if d>=2 else Q(0))
    assert w>=12+Q(2,5)*(d-1)
margins=[(Q(4)+Q(8*c,b)+Q(2*c*(c-1),15*b)-c,b,c)
         for b in range(1,14) for c in range(1,b+1)]
assert min(margins)==(Q(3,5),13,13)
unpaid=max(4*(64-b)+2*b*(b-1) for b in range(1,14))
assert unpaid==516 and 516+13*860==11696
print("large-family constants: surplus",min(margins)[0],
      "unpaid",unpaid,"strict size >=",11697)

# Exact factorial inequalities used for the linear-facet theorem.
for r in range(2,25):
    for t in range(2,r+1):
        for m in range(2*r,2*r+13):
            assert comb(m-1,r-1)>t*comb(m-t,r-t)
print("linear-facet binomial regression: PASS")

# A Fano configuration in the affine plane over F_8, polynomial t^3+t+1.
def mul(a,b):
    s=0
    while b:
        if b&1: s^=a
        b>>=1; a<<=1
        if a&8: a^=0b1011
    return s
def inv(a):
    return next(b for b in range(1,8) if mul(a,b)==1)
def div(a,b): return mul(a,inv(b))
bits=[(i>>2&1,i>>1&1,i&1) for i in range(1,8)]
core=set()
for x,y,z in bits:
    h=x^mul(2,y)^mul(4,z)
    assert h
    core.add((div(y,h),div(z,h)))
assert len(core)==7
lines=[]
points={(x,y) for x in range(8) for y in range(8)}
for a,b,c in bits:
    line=frozenset((x,y) for x,y in points
         if (a^mul(mul(a,2)^b,x)^mul(mul(a,4)^c,y))==0)
    assert len(line)==8 and len(line&core)==3
    lines.append(line)
assert len(set(lines))==7
assert all(len(A&B)==1 and A&B<=core for A,B in combinations(lines,2))
fam=set()
for L in lines:
    C=L&core
    for y in L-C:
        fam.add(frozenset(C|{y}))
assert len(fam)==35 and all(A&B for A,B in combinations(fam,2))
support=set().union(*fam)
assert all(any(not (A&set(T)) for A in fam)
           for T in combinations(support,2))
assert all(A&(lines[0]&core) for A in fam)
max_degree=max(sum(x in A for A in fam) for x in support)
assert max_degree==15 and len(fam)-max_degree==20
print("Fano F8 witness: edges",len(fam),"cover 3; diversity",20)
print("All illustrative exact checks passed.")
