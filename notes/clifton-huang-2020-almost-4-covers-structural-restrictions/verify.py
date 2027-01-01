"""Exact finite regression checks; the general results are proved in README.md."""
from fractions import Fraction as F
from itertools import combinations, product, permutations
from math import comb, factorial
from random import Random

rng = Random(490117)


def genbinom(a, k):
    z = F(1)
    for i in range(k):
        z *= F(a-i, i+1)
    return z


def residue_functional(r, d):
    at_zero = (-1)**(r+1)*comb(2*r-d, r-d) if d <= r else 0
    at_one = genbinom(d-r-1, r)
    return at_zero+at_one


residue_checks = 0
for r in range(4):
    for d in range(2*r+2):
        assert residue_functional(r,d) == (d == 2*r+1)
        residue_checks += 1


def cubic_difference(cols):
    """t_i t_j t_k minus the RHS of (4)."""
    a,b,c = cols
    t,u,v = (sum(z)-2 for z in cols)
    ab = sum(x*y for x,y in zip(a,b))
    ac = sum(x*y for x,y in zip(a,c))
    bc = sum(x*y for x,y in zip(b,c))
    abc = sum(x*y*z for x,y,z in zip(a,b,c))
    return t*u*v-t*bc-u*ac-v*ab+2*abc


def squarefree_cubic(cols):
    # In the ring where each of three variables squares to zero:
    # start with product (1 + 2*x_i), then multiply linear factors.
    p = [2**mask.bit_count() for mask in range(8)]
    for row in zip(*cols):
        q = p.copy()
        for mask in range(8):
            for i in range(3):
                if not (mask >> i & 1):
                    q[mask | (1 << i)] -= p[mask]*row[i]
        p = q
    return p[7]


cubic_checks = 0
for _ in range(300):
    cols = [[F(rng.randrange(-5,9),rng.randrange(1,5))
             for _ in range(3+rng.randrange(1))] for _ in range(3)]
    assert squarefree_cubic(cols) == -cubic_difference(cols)
    cubic_checks += 1

# In the comparison below, pairwise intersections occur only in the core.
distinct_checks = 0
for c in range(5):
    for _ in range(25):
        core = [[F(rng.randrange(1,9),rng.randrange(1,5))
                 for _ in range(c)] for _ in range(3)]
        petals = [[F(1), F(1), F(rng.randrange(4),2)] for _ in range(3)]
        cols, adjusted = [], []
        for i in range(3):
            orig = core[i] + [F(0)]*9
            orig[c+3*i:c+3*i+3] = petals[i]
            cols.append(orig)
            new = core[i] + [F(0)]*3
            new[c+i] = sum(petals[i])-2
            adjusted.append(new)
        distinct = sum(adjusted[0][u]*adjusted[1][v]*adjusted[2][w]
                       for u,v,w in permutations(range(c+3),3))
        assert cubic_difference(cols) == distinct
        distinct_checks += 1

anchor_checks = 0
# Two anchors with common core (0,1) and disjoint petals.
a = [1,1,1,1,0,0,0,0,0]
b = [1,1,0,0,1,1,0,0,0]
for _ in range(150):
    j = [F(rng.randrange(-5,9),rng.randrange(1,5)) for _ in range(9)]
    j[2:6] = [0]*4
    assert cubic_difference([a,j,b]) == 2*(sum(j)-2-j[0]-j[1])
    anchor_checks += 1


def counts(rows, x):
    return sum(sum(a*b for a,b in zip(row,x)) == 1 for row in rows)


def cube(n):
    return product((0,1), repeat=n)


def unit(n,i):
    return [int(i==j) for j in range(n)]


def check_cover(rows,n):
    assert counts(rows,(0,)*n)==0
    assert len(rows) in (n+5,n+6)
    for x in cube(n):
        if any(x):
            assert counts(rows,x)>=4


def triple_row(n,start):
    return [int((j-start)%n<3) for j in range(n)]


small = {}
small[3] = [row for i in range(3) for row in [unit(3,i)]*2]+[[1,1,1]]*2
small[4] = [unit(4,i) for i in range(4)]+[
    [int(j in (i,3)) for j in range(4)] for i in range(3)
]+[[1,1,1,0],[1,1,1,1]]
small[5] = [unit(5,i) for i in range(5)]+[triple_row(5,i) for i in range(5)]
small_cubics = 0
for n,rows in small.items():
    check_cover(rows,n)
    for i in range(n):
        col = [row[i] for row in rows]
        for _ in range(4):
            col.remove(1)
        assert sum(x*y*z for x,y,z in combinations(col,3))==0
        small_cubics += 1
    for ids in combinations(range(n),3):
        cols = [[row[i] for row in rows] for i in ids]
        assert cubic_difference(cols)==0
        assert squarefree_cubic(cols)==0
        small_cubics += 1

upper_vertices = 0
for n in range(3,11):
    rows = [unit(n,i) for i in range(n)]
    for t in (1,2,3):
        rows += [[F(1,t)]*n]*(4-t)
    check_cover(rows,n)
    upper_vertices += 2**n-1

# Synthetic residual matrix: two constant rows and three injective rows,
# with many available coordinates to exercise selection for each y.
M=5
I=list(range(1,1001))
coeff = [[F(1)]*len(I),[F(1,2)]*len(I)]
coeff += [[F(j+h,1001+h) for j in I] for h in (1,3,7)]
b = [[F(rng.randrange(-3,5),2) for _ in range(4)] for _ in range(M)]
const = [len(set(row))==1 for row in coeff]
assert const == [True,True,False,False,False]
delta=F(1,28*M)
for row in coeff[2:]:
    assert 1 < delta*len(I)
extract_checks=0
for y in cube(4):
    target=[1-sum(x*z for x,z in zip(row,y)) for row in b]
    # A deterministic finite selection on this illustrative array only.
    for ids in combinations(range(len(I)),3):
        if all(sum(coeff[h][ids[j]] for j in range(3) if mask>>j&1)!=target[h]
               for h in range(2,M) for mask in range(1,8)):
            break
    else:
        raise AssertionError("no avoiding triple")
    for mask in range(1,8):
        originals = sum(sum(coeff[h][ids[j]] for j in range(3) if mask>>j&1)==target[h]
                        for h in range(M))
        compressed = sum((coeff[h][0] if const[h] else 0)*mask.bit_count()==target[h]
                         for h in range(M))
        assert compressed>=originals
        extract_checks+=1


def multiply_linear(p,root):
    q=[0]*(len(p)+1)
    for i,x in enumerate(p):
        q[i]-=root*x
        q[i+1]+=x
    return q


R=[1]
for t,mult in enumerate((4,3,2,1)):
    for _ in range(mult):
        R=multiply_linear(R,t)
assert len(R)==11 and R[-1]==1 and R[0]==0


def remainder_monomial(k):
    p=[0]*k+[1]
    for i in range(k,9,-1):
        c=p[i]
        for j in range(11):
            p[i-10+j]-=c*R[j]
    return p[:10]


degree_checks=0
for r in range(18):
    for a in range(r+6):
        for k in range(r+6-a):
            rem=remainder_monomial(k)
            for j,c in enumerate(rem):
                if c:
                    assert j<=k and a+j<=r+5
            degree_checks+=1

B=10*factorial(6)*10**6
assert B==7_200_000_000
assert B+1>3
assert 2*B+4-B >= (2*B+4-3+1)//2
print("Residue monomial identities:",residue_checks)
print("Exact cubic expansions:",cubic_checks)
print("Distinct-label and two-anchor identities:",distinct_checks,anchor_checks)
print("Known small 4-covers and cubic identities:",len(small),small_cubics)
print("Standard upper construction, nonzero vertices:",upper_vertices)
print("Synthetic compressed coverage checks:",extract_checks)
print("Monic remainder degree checks:",degree_checks)
print("Sunflower bound:",B,"; all checks passed")
