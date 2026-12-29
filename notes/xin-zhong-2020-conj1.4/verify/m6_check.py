"""Exact infinite m=6 certificate (not an extrapolation from a finite n scan).

Given d=gcd(6,n) in {2,3}, evaluate (1-q^2) Cbar via inclusion/exclusion.
The proof of global quasipolynomiality and domain coverage is in PROOF.md, Sections 4 and 4.1.
All polynomials on rays/orthants have total degree <=3. Nonnegative Newton
coefficients therefore prove nonnegativity at every integer point there.
"""
from math import gcd, comb
from itertools import combinations

L=60

def conv(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y: c[i+j]+=x*y
    return c

num={}
for d,parts,initial in ((2,(3,4,5,6),[1,1]),(3,(1,4,5,6),[1])):
    a=initial[:]
    for w in parts:
        assert L%w==0
        v=[int(i%w==0) for i in range(L-w+1)]
        a=conv(a,v)
    assert len(a)-1<4*L
    num[d]=a+[0]*(4*L-len(a))

def part(d,t):
    if t<0: return 0
    b,s=divmod(t,L)
    return sum(num[d][s+L*j]*comb(b-j+3,3)
               for j in range(4) if b>=j)

terms=[(j,sum(J),(-1)**j) for j in range(6)
       for J in combinations(range(1,6),j)]

def diffcoef(d,n,k):
    return sum(sign*part(d,k-size*n-weight) for size,weight,sign in terms)

# Independent recurrence regression for the residue coefficient formula.
for d,parts in ((2,(3,4,5,6)),(3,(1,4,5,6))):
    p=[0]*1001
    p[0]=1
    for w in parts:
        for i in range(w,len(p)): p[i]+=p[i-w]
    if d==2:
        p=[p[i]+(p[i-1] if i else 0) for i in range(len(p))]
    assert all(part(d,i)==v for i,v in enumerate(p))

def ceildiv(a,b): return -(-a//b)

def delta1(f):
    vals=[f(x) for x in range(4)]
    out=[]
    while vals:
        out.append(vals[0])
        vals=[b-a for a,b in zip(vals,vals[1:])]
    return out

def delta2(f):
    rows=[delta1(lambda y:f(x,y)) for x in range(4)]
    return [delta1(lambda x:rows[x][j])[i]
            for j in range(4) for i in range(4-j)]

counts={'chambers':0,'rays':0,'quadrants':0,'newton_coefficients':0}
minimum=float('inf')
def check(vals,kind):
    global minimum
    assert min(vals)>=0, (kind,vals)
    minimum=min(minimum,min(vals))
    counts[kind]+=1
    counts['newton_coefficients']+=len(vals)

for n0 in range(30,150):
    d=gcd(6,n0)
    if d not in (2,3): continue
    # k lower and upper = constant + 60*slope*a, n=n0+120a.
    # Singletons activate at n+i, pairs at 2n+i+j; triples cannot
    # activate through the center (5n-6+d)/2.
    chambers=[(2,n0+j,2,n0+j) for j in range(1,5)]
    chambers.append((2,n0+5,4,2*n0+2))
    chambers += [(4,2*n0+j,4,2*n0+j) for j in range(3,9)]
    assert (5*n0-6+d)%2==0
    chambers.append((4,2*n0+9,5,(5*n0-6+d)//2))
    for l,lc,u,uc in chambers:
        p=u-l
        for s in range(L):
            counts['chambers']+=1
            lo=ceildiv(lc-s,L)
            hi=(uc-s)//L

            def f(a,b):
                n=n0+120*a
                k=s+L*b
                assert a>=0 and 60*l*a+lc<=k<=60*u*a+uc
                assert 2*k<=5*n-6+d
                return diffcoef(d,n,k)

            if p==0:
                for b in range(lo,hi+1):
                    check(delta1(lambda a:f(a,l*a+b)),'rays')
                continue

            for e in range(p):
                c=(hi-lo-e)//p
                # Write b=la+lo+pz+e (z >= 0); then z<=a+c.
                # First finite many constant-z rays, then full quadrant.
                for z in range(max(c,0)):
                    check(delta1(lambda a:f(a,l*a+lo+p*z+e)),'rays')
                z0=max(0,c)
                def g(x,y):
                    z=z0+x
                    a=z-c+y
                    return f(a,l*a+lo+p*z+e)
                check(delta2(g),'quadrants')

small=0
for n in range(6,30):
    d=gcd(n,6)
    if d not in (2,3): continue
    for k in range((5*n-6+d)//2+1):
        assert diffcoef(d,n,k)>=0
        small+=1

print('m=6 exact residue/chamber certificate')
print('numerator degrees', {d:max(i for i,v in enumerate(a) if v) for d,a in num.items()})
print('part coefficient recurrence cross-checks:',2*1001)
print('counts:',counts)
print('minimum Newton coefficient:',minimum)
print('small center coefficients:',small)
print('PASS: all gcd=2,3 n>=6; other residues known by prior theorems.')
