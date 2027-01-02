#!/usr/bin/env python3
"""Exact illustrations and the exhaustive p=3, D=3 case."""
from collections import Counter
from itertools import product
from math import gcd
import random


def solve_mod(M, rhs, p):
    """A solution (free variables zero), and the rank, over F_p."""
    A = [list(row) + [b % p] for row, b in zip(M, rhs)]
    n, m = len(A), len(M[0])
    pivots = []
    for j in range(m):
        i = next((i for i in range(len(pivots), n) if A[i][j] % p), None)
        if i is None:
            continue
        k = len(pivots)
        A[k], A[i] = A[i], A[k]
        z = pow(A[k][j] % p, -1, p)
        A[k] = [(x * z) % p for x in A[k]]
        for i in range(n):
            if i != k:
                z = A[i][j] % p
                A[i] = [(x - z*y) % p for x, y in zip(A[i], A[k])]
        pivots.append(j)
    if any(not any(row[:-1]) and row[-1] for row in A):
        return None, len(pivots)
    x = [0]*m
    for i, j in enumerate(pivots):
        x[j] = A[i][-1]
    assert all(sum(a*b for a, b in zip(row, x)) % p == c % p
               for row, c in zip(M, rhs))
    return x, len(pivots)


def collision(p, q):
    return next((a, b) for a in range(1, p) for b in range(a+1, p)
                if pow(a, q, p) == pow(b, q, p))


def check_diamond(f, D, X, Y):
    C = set(X) | set(Y)
    changed = {i for i in C if X.get(i, 0) != Y.get(i, 0)}
    assert changed
    for i in range(min(changed)-D, max(changed)+1):
        assert f([X.get(k, 0) for k in range(i, i+D+1)]) == \
               f([Y.get(k, 0) for k in range(i, i+D+1)])


def offset_checks():
    rng = random.Random(1949)
    total = balanced = 0
    for p in (3, 5, 7, 11, 13):
        for D in range(3, 10):
            n = D-1
            I = [j for j in range(1-n, n) if j]
            for kind in ("star", "mixed"):
                # Inject a full-rank star; the second choice also allows
                # arbitrary extra edges among the leaves.
                C = [[0]*(D) for _ in range(D)]
                for j in range(2, D):
                    C[1][j] = C[j][1] = rng.randrange(1, p)
                if kind == "mixed":
                    for j in range(2, D):
                        for k in range(j+1, D):
                            C[j][k] = C[k][j] = rng.randrange(p)
                R = [[C[j][j+d] if 1 <= j+d < D else 0 for d in I]
                     for j in range(1, D)]
                U = [[rng.randrange(p) for _ in range(p)] for _ in range(D)]
                if kind == "star" and D >= 4:
                    U[2] = [0]*p
                    U[3] = [C[1][3]*x % p for x in range(p)]
                    # For each fixed center, one of these leaf maps
                    # is permutive, even after all other variables are fixed.
                    for x in range(p):
                        assert any(len({(U[j][y]+C[1][j]*x*y) % p
                                        for y in range(p)}) == p
                                   for j in (2, 3))
                    balanced += 1
                t, tp = 1, p-1
                rhs = [-(U[j][t]-U[j][tp])*pow((t-tp) % p, -1, p) % p
                       for j in range(1, D)]
                z, rank = solve_mod(R, rhs, p)
                if kind == "star":
                    assert rank == D-1
                if z is None:
                    # The solvability criterion includes arbitrary rank.
                    # Produce a consistent right-hand side and realize it
                    # as differences of the independently chosen unary maps.
                    w = [rng.randrange(p) for _ in I]
                    rhs = [sum(a*b for a, b in zip(row, w)) % p for row in R]
                    for j in range(1, D):
                        U[j][t] = (U[j][tp]-rhs[j-1]*(t-tp)) % p
                    z, rank = solve_mod(R, rhs, p)
                assert z is not None
                def f(x):
                    return (x[0]**2+x[D]**2+sum(U[j][x[j]] for j in range(1,D))
                            +sum(C[j][k]*x[j]*x[k] for j in range(1,D)
                                 for k in range(j+1,D))) % p
                X, Y = dict(zip(I,z)), dict(zip(I,z))
                X[0], Y[0] = t, tp
                check_diamond(f, D, X, Y)
                total += 1
    print("offset-matrix finite collisions:", total)
    print("balanced bilinear-star parameter choices:", balanced)


def nonlinear_checks():
    rng = random.Random(1948)
    total = 0
    for p in (3, 5, 7, 11, 13):
        for D in range(4, 10):
            A = list(range(p))
            rng.shuffle(A)
            B = [None, None]
            for j in range(2, D):
                perm = list(range(p))
                rng.shuffle(perm)
                B.append(perm)
            c = [0,0]+[rng.randrange(1,p) for _ in range(2,D)]
            U = [rng.randrange(p) for _ in range(p)]
            V = [None, None]+[[rng.randrange(p) for _ in range(p)]
                             for j in range(2,D)]
            V[2] = [0]*p
            V[3] = [c[3]*v % p for v in B[3]]
            for x in range(p):
                assert any(len({(V[j][y]+c[j]*A[x]*B[j][y]) % p
                                for y in range(p)}) == p for j in (2,3))
            t, tp = 1, p-1
            z = {}
            for j in range(2,D):
                z[1-j] = next(w for w in range(p)
                              if (V[j][t]-V[j][tp]+c[j]*A[w]*(B[j][t]-B[j][tp]))%p==0)
                z[j-1] = 0
            def center_diff():
                return U[t]-U[tp]+sum(c[j]*(A[t]-A[tp])*B[j][z[j-1]]
                                      for j in range(2,D))
            for w in range(p):
                z[1] = w
                if center_diff()%p == 0:
                    break
            assert center_diff()%p == 0
            def f(x):
                return (x[0]**2+x[D]**2+U[x[1]]
                        +sum(V[j][x[j]]+c[j]*A[x[1]]*B[j][x[j]]
                             for j in range(2,D)))%p
            X,Y=dict(z),dict(z)
            X[0],Y[0]=t,tp
            check_diamond(f,D,X,Y)
            total += 1
    print("balanced nonlinear permutation-star finite collisions:",total)


def adjacent_checks():
    rng = random.Random(1950)
    total = coprime = varied = 0
    for p in (3,5,7,11,13):
        exps = [q for q in range(1,p) if gcd(q,p-1)>1]
        for D in range(4,10):
            for q,r in product(exps, repeat=2):
                for kind in ("equal","varied"):
                    c = [0,0]+[1 if kind=="equal" else rng.randrange(1,p)
                                for _ in range(2,D)]
                    rho = next((h for h in range(1,p)
                                if all((c[j]+h*c[j+1])%p
                                       for j in range(2,D-1))), None)
                    if rho is None:
                        continue
                    U = [[rng.randrange(p) for _ in range(p)] for _ in range(D)]
                    U[2] = [0]*p
                    U[3] = [c[3]*x%p for x in range(p)]
                    for x in range(p):
                        assert any(len({(U[j][y]+c[j]*x*y)%p
                                        for y in range(p)})==p for j in (2,3))
                    def f(x):
                        return (pow(x[0],q,p)+pow(x[D],r,p)+U[1][x[1]]
                                +sum(U[j][x[j]]+c[j]*x[1]*x[j]
                                     for j in range(2,D)))%p
                    a,b = collision(p,r)
                    e,h = collision(p,q)
                    d0 = (a-b)%p
                    scale = rho*d0*pow((e-h)%p,-1,p)%p
                    X,Y = {0:a,1:scale*e%p},{0:b,1:scale*h%p}
                    assert (X[1]-Y[1])%p == rho*d0%p
                    def out(i, Z):
                        return f([Z.get(j,0) for j in range(i,i+D+1)])
                    for i,k in [(i,i+1) for i in range(-D+1,-1)]+[(-1,2),(0,D-1)]:
                        for z in range(p):
                            X[k]=Y[k]=z
                            if out(i,X)==out(i,Y):
                                break
                        assert out(i,X)==out(i,Y)
                    check_diamond(f,D,X,Y)
                    total += 1
                    coprime += gcd(q,r,p-1)==1
                    varied += len(set(c[2:]))>1
    assert coprime>0 and varied>0
    print("balanced adjacent-site finite collisions:",total)
    print("  including no-common-collision exponent pairs:",coprime)
    print("  including genuinely unequal coupling choices:",varied)


def conv(a,b,p):
    return [sum(a[i]*b[(j-i)%p] for i in range(p)) for j in range(p)]


def minus(a,p):
    return [a[-i%p] for i in range(p)]


def freq(values,p):
    c=Counter(v%p for v in values)
    return [c[i] for i in range(p)]


def spaced_checks():
    total = coprime = 0
    sample = None
    for p in (3,5,7,11,13):
        exps=[q for q in range(1,p) if gcd(q,p-1)>1]
        for D in range(4,11):
            J=set(range(1,D))-{2,D-2}
            u,v=min(J),max(J)
            s=v-u
            assert J & {j+s for j in J} == {v}
            assert not ({0,D,s,D+s} & (J | {j+s for j in J}))
            extra=[j for j in sorted(J) if j not in (u,v)]
            A,B=1,1
            Dmid=[0]*p
            conditional=[]
            for x in range(p):
                a=freq((A*(x-y)**2+B*(x+y) for y in range(p)),p)
                for j in extra:
                    c=j%(p-1)+1
                    a=conv(a,freq((c*z*z for z in range(p)),p),p)
                assert sum(a)==p**(len(J)-1) and len(set(a))>1
                conditional.append(a)
                Dmid=[z+w for z,w in zip(Dmid,a)]
            assert Dmid==[p**(len(J)-1)]*p
            diff=[0]*p
            for a in conditional:
                diff=[z+w for z,w in zip(diff,conv(a,minus(a,p),p))]
            for q,r in product(exps, repeat=2):
                g=freq((pow(x,q,p) for x in range(p)),p)
                h=freq((pow(x,r,p) for x in range(p)),p)
                corr=conv(conv(conv(diff,g,p),minus(g,p),p),
                          conv(h,minus(h,p),p),p)
                assert sum(corr)==p**(2*len(J)+3)
                assert len(set(corr))>1
                if (p,D,q,r)==(7,4,2,3):
                    # Direct enumeration of all distinct input coordinates
                    # for this especially small instance of (13).
                    S=sorted({0,D,s,D+s}|J|{j+s for j in J})
                    def f(z,i):
                        x,y=z[i+u],z[i+v]
                        return (pow(z[i],q,p)+pow(z[i+D],r,p)
                                +A*(x-y)**2+B*(x+y))%p
                    brute=freq((f(dict(zip(S,x)),0)-f(dict(zip(S,x)),s)
                                for x in product(range(p),repeat=len(S))),p)
                    assert brute==corr
                    sample=corr
                total+=1
                coprime+=gcd(q,r,p-1)==1
    assert sample is not None and coprime>0
    print("balanced spaced-correlation choices:",total)
    print("  including no-common-collision exponent pairs:",coprime)
    print("  F_7,D=4,q=2,r=3 exact difference counts:",sample)


def exhaustive_ternary():
    # Every length-L output is encoded as a base-3 integer.
    # Precompute the input-window indices for L=2,3,4.
    def windows(L):
        return [tuple(27*x[i]+9*x[i+1]+3*x[i+2]+x[i+3] for i in range(L))
                for x in product(range(3),repeat=L+3)]
    all_windows={L:windows(L) for L in (2,3,4)}
    local_inputs=list(product(range(3),repeat=4))
    old, new, tables, additive = Counter(),Counter(),0,0
    for t in product(range(3),repeat=9):
        if any(t.count(x)!=3 for x in range(3)):
            continue
        tables+=1
        sep=all((t[3*i+j]-t[3*i]-t[j]+t[0])%3==0
                for i,j in product(range(3),repeat=2))
        additive+=sep
        for a,b in product((1,2),repeat=2):
            f=[(a*w*w+t[3*x+y]+b*z*z)%3 for w,x,y,z in local_inputs]
            assert freq(f,3)==[27]*3
            for L in (2,3,4):
                C=[0]*(3**L)
                for indices in all_windows[L]:
                    o=0
                    for i in indices:
                        o=3*o+f[i]
                    C[o]+=1
                if C!=[27]*(3**L):
                    (old if sep else new)[L]+=1
                    break
            else:
                raise AssertionError("not excluded by lengths through 4")
    assert (tables,additive)==(1680,96)
    assert old=={2:336,3:48}
    assert new=={2:5928,3:384,4:24}
    print("balanced ternary D=3 tables:",tables)
    print("  additive tables / rules:",additive,4*additive)
    print("  nonadditive rules:",sum(new.values()))
    print("  nonadditive first imbalance by length:",dict(sorted(new.items())))


if __name__ == "__main__":
    offset_checks()
    nonlinear_checks()
    adjacent_checks()
    spaced_checks()
    exhaustive_ternary()
    print("PASS: exact finite checks; structural theorems proved separately.")
