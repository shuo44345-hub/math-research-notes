"""Exact finite consistency checks; not part of the unbounded-order proof."""
from itertools import combinations
from random import Random
rng=Random(2372)

def check_latin(L):
    n=len(L); S=set(range(n))
    assert all(set(row)==S for row in L)
    assert all({L[r][c] for r in range(n)}==S for c in range(n))

def cyclic(n):
    return [[(i+j)%n for j in range(n)] for i in range(n)]

def dihedral(m):
    # (rotation i, reflection bit b) encoded i + m*b.
    def mul(a,b):
        i,j=a%m,b%m
        s,t=a//m,b//m
        return (i+(-1 if s else 1)*j)%m + m*(s^t)
    return [[mul(i,j) for j in range(2*m)] for i in range(2*m)]

def relabeled_cyclic(m):
    p,q,s=[rng.sample(range(m),m) for _ in range(3)]
    return [[s[(p[i]+q[j])%m] for j in range(m)] for i in range(m)]

def half_square(m):
    # Four independently relabeled order-m blocks. Symbol halves alternate.
    B=[[relabeled_cyclic(m) for j in range(2)] for i in range(2)]
    return [[B[i//m][j//m][i%m][j%m]+m*((i//m)^(j//m))
             for j in range(2*m)] for i in range(2*m)]

def pairs(xs):
    assert len(xs)%2==0
    return list(zip(xs[::2],xs[1::2]))

def check_good(L,R,C):
    n=len(L)
    assert sorted(x for e in R for x in e)==list(range(n))
    assert sorted(x for f in C for x in f)==list(range(n))
    for a,b in R:
        for c,d in C:
            assert len({L[a][c],L[a][d],L[b][c],L[b][d]})==4
    return len(R)*len(C)

def group_check(L,t):
    n=len(L)
    R=[(x,L[x][t]) for x in range(n) if x<L[x][t]]
    banned=[(a,L[t][a]) for a in range(n) if a<L[t][a]]
    C=[(a,banned[(i+1)%len(banned)][1]) for i,(a,b) in enumerate(banned)]
    for x,y in R:
        for a,b in banned:
            assert L[x][a]==L[y][b] and L[x][b]==L[y][a]
    return check_good(L,R,C)

def half_check(L,m):
    n=2*m
    if m%2==0:
        R=[(i,i+m) for i in range(m)]
        C=pairs(list(range(m)))+pairs(list(range(m,n)))
        return check_good(L,R,C)
    C=[(0,m)]+pairs(list(range(1,m)))+pairs(list(range(m+1,n)))
    allowed=[[v for v in range(m,n)
              if L[u][0]!=L[v][m] and L[u][m]!=L[v][0]]
             for u in range(m)]
    assert all(len(a)>=m-2 for a in allowed)
    match={}
    def dfs(u,seen):
        for v in allowed[u]:
            if v in seen: continue
            seen.add(v)
            if v not in match or dfs(match[v],seen):
                match[v]=u
                return True
        return False
    for u in range(m): assert dfs(u,set())
    R=sorted((u,v) for v,u in match.items())
    return check_good(L,R,C)

def matchings(V):
    if not V:
        yield ()
        return
    a=V[0]
    for k in range(1,len(V)):
        b=V[k]
        for Q in matchings(V[1:k]+V[k+1:]):
            yield ((a,b),)+Q

def exact_check(L):
    n=len(L); check_latin(L)
    E=list(combinations(range(n),2)); idx={e:i for i,e in enumerate(E)}
    F=[0]*len(E); H=[0]*len(E)
    for k,(x,y) in enumerate(E):
        for l,(a,b) in enumerate(E):
            if L[x][a]==L[y][b] or L[x][b]==L[y][a]:
                F[k]|=1<<l; H[l]|=1<<k
    def degrees(mask):
        D=[0]*n
        for k,(i,j) in enumerate(E):
            if mask>>k&1: D[i]+=1;D[j]+=1
        return D
    assert all(max(degrees(f))<=2 for f in F+H)
    allbits=(1<<len(E))-1
    MS=list(matchings(tuple(range(n))))
    msks=[sum(1<<idx[e] for e in M) for M in MS]
    def columns(M):
        forbidden=0
        for e in M: forbidden|=F[idx[e]]
        return allbits^forbidden
    A=[columns(M) for M in MS]
    switches=0
    for j,h in enumerate(H):
        valid=msks
        for k in range(len(E)):
            if not (h>>k&1): continue
            good=[m for m in valid if not (m>>k&1)]
            bad=len(valid)-len(good)
            assert len(good)>0 and len(good)>=(n-6)*bad
            valid=good
            switches+=1
        count=sum(bool(a>>j&1) for a in A)
        assert count==len(valid)
        assert count*(n-5)**n>=len(MS)*(n-6)**n
    transpositions=0
    for k in range(0,len(MS),max(1,len(MS)//37)):
        M=MS[k];a0=A[k]
        for x,y in E:
            def tr(i): return y if i==x else x if i==y else i
            M1=tuple(tuple(sorted(map(tr,e))) for e in M)
            a1=columns(M1)
            assert max(degrees(a0^a1))<=8
            assert all(abs(u-v)<=8 for u,v in zip(degrees(a0),degrees(a1)))
            transpositions+=1
    # Confirm existence on these examples using a direct search,
    # independently checking the resulting 2x2 blocks.
    found=False
    for R,a in zip(MS,A):
        for C,cm in zip(MS,msks):
            if cm&a==cm:
                check_good(L,R,C); found=True;break
        if found: break
    assert found
    return len(MS),len(E),switches,transpositions

def main():
    cases=blocks=0
    for m in range(2,23):
        for L,s in [(cyclic(2*m),m),(dihedral(m),m)]:
            check_latin(L)
            blocks+=group_check(L,s);cases+=1
        if m!=3:
            for _ in range(3):
                L=half_square(m);check_latin(L)
                blocks+=half_check(L,m);cases+=1
    print("structural examples",cases,"rainbow blocks",blocks,"PASS")
    M=f=s=t=0
    for n in (8,10,12):
        for L in (cyclic(n),dihedral(n//2),half_square(n//2)):
            m,a,b,c=exact_check(L)
            M+=m;f+=a;s+=b;t+=c
    print("compatibility examples 9; row matchings",M,
          "edge marginals",f,"conditional counts",s,
          "transposition couplings",t,"PASS")
    assert 13*47>50*12 and 10**6>18*50176 and 7**9>4*10**6
    assert 10**6//28>1
    print("explicit threshold rational checks PASS")

if __name__=="__main__":
    main()
