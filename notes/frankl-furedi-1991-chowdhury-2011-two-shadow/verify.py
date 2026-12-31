#!/usr/bin/env python3
"""Exact finite integer certificate and finite regressions. No external data."""
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, isqrt
from fractions import Fraction


def C(k):
    return k * (k - 1) // 2


def shadow(F):
    return {frozenset((x, y)) for row in F for x, y in combinations(row, 2)}


def exact_family(F, lam):
    assert len(F) == len(set(F))
    assert not set.intersection(*(set(f) for f in F))
    assert all(len(x & y) == lam for x, y in combinations(F, 2))


def certificate_four():
    pairs = [(x, y) for x in range(14) for y in range(x + 1)]
    visited = kept = 0
    failures = set()
    for triple in combinations_with_replacement(pairs, 3):
        visited += 1
        r = tuple(v for pair in reversed(triple) for v in pair)
        if sum(r) == 0:
            continue
        if not any(x*y for x, y in triple) and sum(v > 0 for v in r) < 3:
            continue
        kept += 1
        d = [max([2] + [(2 if j == (i ^ 1) else 1)*r[j]
                        for j in range(6) if j != i]) for i in range(6)]
        L = 6 + sum(r[i]*comb(d[i]+2, 2) for i in range(6))
        s = sum(r)
        if L < s*(s+1):
            failures.add((r, s, L, s*(s+1)))
    assert failures == {
        ((4, 0, 2, 2, 2, 2), 12, 150, 156),
        ((2, 1, 2, 1, 2, 1), 9, 87, 90),
    }
    return visited, kept, sorted(failures)


def four_geometry():
    # First deficient vector: at least three of four main petals have
    # size two, the fourth has size two or three. All other petals are
    # four-element transversals, and two nonopposite two-petal types
    # must have intersection one for each cross pair.
    checks = 0
    for sizes in ((2, 2, 2, 2), (2, 2, 2, 3)):
        main = []
        pos = 0
        for size in sizes:
            main.append(list(range(pos, pos + size)))
            pos += size
        trans = [frozenset(q) for q in product(*main)]
        for g1, g2 in combinations(trans, 2):
            if g1 & g2:
                continue
            for h in trans:
                checks += 1
                assert not (len(h & g1) == len(h & g2) == 1)
    # Second vector: three pairwise cross-intersecting perfect matchings
    # of four points. Every opposite singleton petal of size four equals
    # the whole union, so cannot meet another such petal in only one.
    V = frozenset(range(4))
    matchings = set()
    for edge in combinations(V, 2):
        a = frozenset(edge)
        matchings.add(frozenset((a, V-a)))
    assert len(matchings) == 3
    checks2 = 0
    for triple in combinations(matchings, 3):
        assert all(len(a&b)==1 for M,N in combinations(triple,2)
                   for a,b in product(M,N))
        singletons = [frozenset().union(*M) for M in triple]
        for a,b in combinations(singletons,2):
            checks2 += 1
            assert len(a&b) == 4
    return checks, checks2


def check_three():
    # Regression for the endpoint identities used in the all-input
    # concavity proof (the proof itself imposes no bound on a).
    def D(a,b,c):
        return 3 + a*C(b+2) + (b+c)*C(a+2) - (a+b+c+1)*(a+b+c)
    count = 0
    for a in range(1, 61):
        for b in range(1, a+1):
            assert D(a,1,1)==a-1
            if b<a:
                assert 2*(D(a,b+1,1)-D(a,b,1))==a*a+2*a*b+3*a-4*b-6
            assert D(a+1,b,b)-D(a,b,b)==C(b+2)+2*a*(b-1)-2
            for c in range(1,b+1):
                count += 1
                assert D(a,b,c) >= 0 or (a,b,c)==(2,2,2)
    core = frozenset(range(3))
    Fs = [core]
    for typ, matching in zip(combinations(core,2),
                             (((3,4),(5,6)),((3,5),(4,6)),((3,6),(4,5)))):
        for petal in matching:
            Fs.append(frozenset(typ + petal))
    old = {frozenset(x-1 for x in row) for row in
           ((1,2,4),(1,4,6,7),(1,2,5,7),(1,2,3,6),(2,3,4,7),
            (1,3,4,5),(2,4,5,6))}
    exact_family(Fs,2)
    assert len(shadow(Fs)) == 21
    assert sum(C(len(f)) for f in Fs) == 39
    assert any({frozenset(pi[x] for x in f) for f in Fs}==old
               for pi in permutations(range(7)))
    return count


class Field:
    """Finite field F_p[t]/(f), with f given low-coefficient first.

    All the specific moduli below are verified by checking that every
    nonzero element has a multiplicative inverse.
    """
    def __init__(self,p,mod):
        self.p=p
        self.mod=mod
        self.degree=len(mod)-1
        self.q=p**self.degree
        assert mod[-1]==1
        assert all(any(self.mul(x,y)==1 for y in range(1,self.q))
                   for x in range(1,self.q))

    def digits(self,x):
        out=[]
        for _ in range(self.degree):
            out.append(x%self.p)
            x//=self.p
        return out

    def pack(self,ds):
        return sum((a%self.p)*self.p**i for i,a in enumerate(ds))

    def sub(self,x,y):
        return self.pack([a-b for a,b in zip(self.digits(x),self.digits(y))])

    def mul(self,x,y):
        a=self.digits(x)
        b=self.digits(y)
        row=[0]*(2*self.degree-1)
        for i,j in product(range(self.degree),repeat=2):
            row[i+j]=(row[i+j]+a[i]*b[j])%self.p
        for j in range(len(row)-1,self.degree-1,-1):
            c=row[j]
            for i,v in enumerate(self.mod):
                row[j-self.degree+i]=(row[j-self.degree+i]-c*v)%self.p
        return self.pack(row[:self.degree])


def affine_examples():
    fields=[(2,(0,1)),(3,(0,1)),(2,(1,1,1)),(5,(0,1)),(7,(0,1)),
            (2,(1,1,0,1)),(3,(1,0,1)),(11,(0,1)),(13,(0,1)),
            (2,(1,1,0,0,1)),(5,(2,0,1))]
    rows=[]
    for prime,poly in fields:
        K=Field(prime,poly)
        q=K.q
        z=(-1,-1)
        F=[]
        for a,b in product(range(q),repeat=2):
            F.append(frozenset([(q,a),z]+[(s,K.sub(b,K.mul(s,a))) for s in range(q)]))
        B=frozenset((s,c) for s in (0,q) for c in range(q))
        F.append(B)
        exact_family(F,2)
        m=len(F)
        S=sum(C(len(f)) for f in F)
        N=len(set.union(set(),*(set(f) for f in F)))
        sh=len(shadow(F))
        assert (m,N)==(q*q+1,q*(q+1)+1)
        assert S==q*q*C(q+2)+C(2*q)
        deficit=m*(m-1)-S
        assert 2*deficit==q*(q**3-3*q*q-4*q+2)
        assert sh==q*q*C(q+1)+2*q*q and sh>C(m)
        # Exact weighted identities from the incidence projection on these
        # nonuniform examples. The theorem proves them for all families.
        weights=[Fraction(1,len(f)-2) for f in F]
        W=sum(weights)
        Q=1+2*W
        points=set.union(set(),*(set(f) for f in F))
        a={x:sum(w for f,w in zip(F,weights) if x in f) for x in points}
        assert all(v*(Q-2*v)<=Q for v in a.values())
        assert all(sum(a[x] for x in f)==Q for f in F)
        if q>=4:
            assert deficit>0 and len({len(f) for f in F})==2 and m!=7
        rows.append((q,m,N,deficit,sh))
    return rows


def arithmetic_large():
    count=0
    for k in range(4,101):
        d=C(k)
        for R in (2*d+3,2*d+4,3*d+9):
            assert R>=15
            assert C(2*R)>=R*(R+1)
            assert R*d+2*C(R+1)>=(R+2)*(R+1)
            for L in (3,(d-1)*R):
                assert L*C(R+1)-(R+L)*(R+L-1)>=0
                count+=1
    return count


def arithmetic_high():
    count=0
    for s in range(1,20001):
        for p in range(2,isqrt(s)+1):
            # p^2 + 3p sqrt(s) <= s, with nonnegative sides.
            if p*p>s or (s-p*p)**2<9*p*p*s:
                continue
            lhs=2*s-2*p*p+9*p
            assert lhs>=0 and lhs*lhs>=9*p*p*(4*s+5)
            assert p<=s
            count+=1
    return count


def arithmetic_eventual():
    count=0
    # These are finite rational regressions of general symbolic bounds
    # in Sections 5.1--5.5, not a check of arbitrary large families.
    assert 142*Fraction(1,20)-Fraction(441,200) > 0
    assert 99**2+Fraction(11,10)*99<10000
    for p in range(1,5001):
        s=p
        G=3*s+p*C(s+1)-(s+p)*(s+p-1)
        assert G==p*(p-5)*(p-2)//2
        if p>=5:
            assert G>=0 and (p-2)*s+4-Fraction(3,2)*p>0
        count+=1
    for s in range(5000,5201):
        assert 3*s+2*C(s+1)>=(s+2)*(s+1)
        for p in (3,4):
            assert 3*s+p*C(s+1)>=(s+p)*(s+p-1)
            count+=1
    for t in (Fraction(991,10),Fraction(100),Fraction(201,2),
              Fraction(126),Fraction(300),Fraction(1000)):
        s=t*t
        assert s>0
        c2=2*t+Fraction(3,4)
        D0=4*s+5
        c1_lb=D0/(c2+1)-1
        assert c1_lb>=2*t-Fraction(11,4)
        assert (c2+1)**2>=D0
        assert (s-5)/(t-Fraction(5,8))>=t+Fraction(9,16)
        assert Fraction(17,50)*s-7*t>0
        assert Fraction(7,2)-Fraction(15,8)/t>=1
        assert s*(t/16+1-Fraction(121,100)-Fraction(33,10))>0
        assert (2*t+Fraction(5,4)/t)**2>=4*s+5
        for p in range(2,int(Fraction(11,10)*t)+1):
            bc=lambda v:v*(v-1)/2
            T=bc(2*t-Fraction(11,4))+(p-1)*bc(2*t+Fraction(3,4))
            assert T==2*p*s+(Fraction(p,2)-7)*t+Fraction(168-3*p,32)
            assert s-p*p+Fraction(p,2)*t>=Fraction(17,50)*s
            assert s+T-2*p*s-p*(p-1)>0
            count+=1
    return count


def main():
    v,k,fail=certificate_four()
    print("Four-block integer triples:",v,"; necessary-support cases:",k)
    for r,s,L,target in fail:
        print("Deficient lower-bound certificate:",r,"s",s,"L",L,"target",target)
    g1,g2=four_geometry()
    print("Four-block geometry regressions:",g1,g2)
    print("Three-block arithmetic triples:",check_three(),"; Ryser isomorphism/shadow PASS")
    print("Fixed-minimum endpoint checks:",arithmetic_large())
    print("Almost-universal degree arithmetic:",arithmetic_high())
    print("Eventual-proof exact arithmetic regressions:",arithmetic_eventual())
    print("Affine planes (q,m,n,m(m-1)-S,shadow):")
    for row in affine_examples():
        print(*row)
    print("PASS (bounded integer certificate plus finite regressions)")


if __name__=="__main__":
    main()
