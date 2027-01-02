#!/usr/bin/env python3
"""Exact, independent arithmetic certificates; Python standard library only."""

from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import factorial, prod, isqrt

C = [
    [-1, 2, 1, -3, -4, 1, 0, 7],
    [4, 1, 5, 3, -2, 5, 0, -1],
    [-2, 4, 5, -3, 4, -1, -3, -1],
    [-5, 1, -1, 6, 1, 2, -3, 2],
    [0, 0, 3, 3, 3, -3, 6, 3],
    [1, 7, -4, 0, 1, 2, 3, -1],
    [-3, -3, 0, -3, 3, 6, 3, 0],
    [5, -1, -2, 0, 5, 1, -3, 4],
]

def dot(x, y):
    return sum(a*b for a, b in zip(x, y))

def scale(a, x):
    return tuple(a*b for b in x)

def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))

def eye(n):
    return [tuple(int(i == j) for j in range(n)) for i in range(n)]

def bareiss(matrix):
    """Integer fraction-free determinant (with exact division assertions)."""
    a = [list(row) for row in matrix]
    n = len(a)
    assert all(len(row) == n for row in a)
    last, sign, swaps = 1, 1, 0
    for h in range(n-1):
        r = next((r for r in range(h, n) if a[r][h]), None)
        if r is None:
            return 0, swaps
        if r != h:
            a[h], a[r] = a[r], a[h]
            sign = -sign
            swaps += 1
        x = a[h][h]
        for i in range(h+1, n):
            for j in range(h+1, n):
                numerator = a[i][j]*x - a[i][h]*a[h][j]
                a[i][j], remainder = divmod(numerator, last)
                assert remainder == 0
            a[i][h] = 0
        last = x
    return sign*a[-1][-1], swaps

def moddet(matrix, p):
    """Independent ordinary finite-field Gaussian elimination."""
    assert p > 1 and all(p % q for q in range(2, isqrt(p)+1))
    a = [[x % p for x in row] for row in matrix]
    n = len(a)
    ans, pivots = 1, []
    for h in range(n):
        r = next((r for r in range(h, n) if a[r][h]), None)
        if r is None:
            return 0, pivots
        if r != h:
            a[h], a[r] = a[r], a[h]
            ans = -ans
        x = a[h][h]
        pivots.append(x)
        ans = ans*x % p
        inv = pow(x, -1, p)
        for i in range(h+1, n):
            f = a[i][h]*inv % p
            for j in range(h, n):
                a[i][j] = (a[i][j]-f*a[h][j]) % p
    return ans % p, pivots

def homogeneous_column(a, k, D):
    """Coefficient dict of (a.x)^(D-1)*x_k, by direct multinomial expansion."""
    out = {}
    n = len(a)
    for indices in product(range(n), repeat=D-1):
        coeff = prod(a[i] for i in indices)
        mon = tuple(sorted(indices + (k,)))
        out[mon] = out.get(mon, 0) + coeff
    return out

def witness():
    cols = list(zip(*C))
    assert all(dot(a,b) == 81*int(i == j)
               for i,a in enumerate(cols) for j,b in enumerate(cols))
    print("C^T C = 81 I_8 (64 integer checks)")

    triples = list(combinations(range(8), 3))
    colids = list(product(range(7), range(8)))
    M = []
    for I in triples:
        row = []
        for j,k in colids:
            row.append(prod(C[r][j] for r in I if r != k) if k in I else 0)
        M.append(row)
    assert len(M) == len(M[0]) == 56
    det, sw = bareiss(M)
    assert det == 2**18*3**148
    residue, pivots = moddet(M, 1009)
    assert len(pivots) == 56 and residue == 897
    assert Q(det)*Q(2,81)**56 == Q(2**74,3**76)
    print(f"squarefree 56 x 56 determinant = 2^18 * 3^148; Bareiss swaps {sw}")
    print(f"independent mod 1009 determinant = {residue}; nonzero pivots {len(pivots)}")
    print("normalized squarefree determinant = 2^74 / 3^76")

    # Independent full coefficient-matrix construction: unscaled C columns.
    unscaled = eye(8) + cols[:7]
    monomials = list(combinations_with_replacement(range(8),3))
    polys = [homogeneous_column(a,k,3) for a in unscaled for k in range(8)]
    A = [[p.get(mon,0) for p in polys] for mon in monomials]
    assert len(A) == len(A[0]) == 120
    detA, swA = bareiss(A)
    assert detA == 2**74*3**148
    residueA, pivotsA = moddet(A,1009)
    assert len(pivotsA) == 120 and residueA == detA % 1009
    assert Q(detA,81**56) == Q(2**74,3**76)
    print(f"complete cubic 120 x 120 determinant (integer columns) = 2^74 * 3^148; Bareiss swaps {swA}")
    print(f"complete mod 1009 determinant = {residueA}; nonzero pivots {len(pivotsA)}")

    directions = eye(8) + [scale(Q(1,9),c) for c in cols[:7]]
    b = scale(Q(1,9),cols[7])
    signs = [1]*8 + [-1]*7
    vs = [scale(s,sub(b,scale(dot(a,b),a))) for a,s in zip(directions,signs)]
    assert all(dot(a,a) == 1 for a in directions)
    assert all(dot(a,v) == 0 for a,v in zip(directions,vs))
    assert all(v == scale(-1,b) for v in vs[8:])
    assert all(sum(s*a[i]*a[j] for s,a in zip(signs,directions)) == b[i]*b[j]
               for i,j in product(range(8),repeat=2))

    # The first two slots, not the wedge certificate alone, are checked.
    coords = list(product(range(8),repeat=3))
    T = [[v[i]*a[j]*a[k] - a[i]*v[j]*a[k] for i,j,k in coords]
         for a,v in zip(directions,vs)]
    assert all(sum(t[h] for t in T) == 0 for h in range(len(coords)))
    assert all(dot(t,t) == 2 for t in T[8:])
    wedgecoords = list(combinations(range(8),2))
    assert all(sum(a[k]*(a[i]*v[j]-a[j]*v[i]) for a,v in zip(directions,vs)) == 0
               for k in range(8) for i,j in wedgecoords)
    print(f"all 15 directions unit; 15 tangencies; 7 retained-basis slot differences of squared norm 2")
    print(f"exact kernel: {len(coords)} tensor coordinates and {8*len(wedgecoords)} wedge-tensor coordinates vanish")
    print("D=3, n=8, R=15: Veronese injective; Segre noninjective")

def normal_column(a,y,D,indices):
    """Unnormalized symmetric sum; division by sqrt(D) handled in norm."""
    return sum(y[indices[k]]*prod(a[indices[j]] for j in range(D) if j != k)
               for k in range(D))

def formula(a,ys,D):
    domain = sum(dot(y,y)+(D-1)*dot(x,y)**2 for x,y in zip(a,ys))
    image = sum(dot(x,z)**(D-1)*dot(y,w)
                +(D-1)*dot(x,z)**(D-2)*dot(y,z)*dot(x,w)
                for x,y in zip(a,ys) for z,w in zip(a,ys))
    return domain,image

def check_formula(a,ys,D):
    n = len(a[0])
    indices = list(product(range(n),repeat=D))
    target = [sum(normal_column(x,y,D,I) for x,y in zip(a,ys)) for I in indices]
    domain = sum(sum(normal_column(x,y,D,I)**2 for I in indices)
                 for x,y in zip(a,ys))/Q(D)
    image = sum(z*z for z in target)/Q(D)
    assert (domain,image) == formula(a,ys,D)

def quadratic_wedge(a,vs,D):
    n = len(a[0])
    assert all(dot(x,v) == 0 for x,v in zip(a,vs))
    coords = [(I,j,k) for I in product(range(n),repeat=D-2)
              for j,k in combinations(range(n),2)]
    val = sum(sum(prod(x[i] for i in I)*(x[j]*v[k]-x[k]*v[j])
                  for x,v in zip(a,vs))**2 for I,j,k in coords)
    formulaK = sum(dot(x,z)**(D-2)*(dot(x,z)*dot(v,w)-dot(v,z)*dot(x,w))
                   for x,v in zip(a,vs) for z,w in zip(a,vs))
    # Direct slot-1 minus slot-2 calculation, with norm factor 1/2.
    slot = Q(1,2)*sum(sum((v[I[0]]*x[I[1]]-x[I[0]]*v[I[1]])
                        *prod(x[j] for j in I[2:]) for x,v in zip(a,vs))**2
                      for I in product(range(n),repeat=D))
    assert val == formulaK == slot

def illustrate():
    a = [tuple(map(Q,v)) for v in [(1,0,0),(0,1,0),
         (Q(3,5),Q(4,5),0),(0,Q(5,13),Q(12,13))]]
    assert all(dot(x,x) == 1 for x in a)
    m = 3
    zs = [(Q(1),Q(2),Q(-1),Q(3)), (Q(2,3),Q(-4,5),Q(1,7),Q(-2))]
    vector_checks = trace_checks = wedge_checks = 0
    for D in range(2,7):
        ys = [tuple(Q((i+1)*(j+2)-3, j+1) for j in range(m)) for i in range(len(a))]
        check_formula(a,ys,D)
        vector_checks += 1
        for z in zs:
            sums = [Q(0),Q(0)]
            for w in eye(m):
                v = [scale(c,w) for c in z]
                check_formula(a,v,D)
                vector_checks += 1
                dd,nn = formula(a,v,D)
                sums[0] += dd
                sums[1] += nn
            gram = sum(z[i]*z[j]*dot(x,y)**(D-1)
                       for i,x in enumerate(a) for j,y in enumerate(a))
            assert sums == [(m+D-1)*dot(z,z),(m+D-1)*gram]
            trace_checks += 1
        vs = [sub(y,scale(dot(x,y),x)) for x,y in zip(a,ys)]
        quadratic_wedge(a,vs,D)
        wedge_checks += 1
    print(f"exact direct tensor formula checks: {vector_checks}; trace sums: {trace_checks}; wedge/slot identities: {wedge_checks}")

    # Evaluate the R=3,D=3 trial directly in Gram coordinates. y_i
    # are combinations of the three formal vectors, so no square roots.
    trial_checks = 0
    for rho in [Q(0), Q(1,10), Q(1,3), Q(2,5), Q(1,2)]:
        G = [[Q(1) if i==j else -rho for j in range(3)] for i in range(3)]
        def gp(x,y):
            return sum(x[i]*G[i][j]*y[j] for i,j in product(range(3),repeat=2))
        E = eye(3)
        Y = [(0,1,-1),(1,0,0),(-1,0,0)]
        B = sum(gp(y,y)+2*gp(e,y)**2 for e,y in zip(E,Y))
        N = sum(gp(e,f)**2*gp(y,w)+2*gp(e,f)*gp(y,f)*gp(e,w)
                for e,y in zip(E,Y) for f,w in zip(E,Y))
        g = 1-2*rho
        assert B == 4+2*rho+4*rho*rho
        assert N == (1+rho)*g*(3+g)
        assert N <= B*(1+rho)*g
        trial_checks += 1
    print(f"negative-equicorrelation cubic trial: {trial_checks} exact Gram checks")
    print("All exact checks passed.")

if __name__ == "__main__":
    witness()
    illustrate()
