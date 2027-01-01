#!/usr/bin/env python3
"""Exact finite regressions; the manuscript supplies the infinite proofs."""
from collections import deque
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import comb, gcd


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def rank(rows):
    if not rows:
        return 0
    m = [list(map(Fraction, r)) for r in rows]
    i = 0
    for j in range(len(m[0])):
        pivot = next((u for u in range(i, len(m)) if m[u][j]), None)
        if pivot is None:
            continue
        m[i], m[pivot] = m[pivot], m[i]
        d = m[i][j]
        m[i] = [x/d for x in m[i]]
        for u in range(i+1, len(m)):
            if m[u][j]:
                d = m[u][j]
                m[u] = [x-d*y for x, y in zip(m[u], m[i])]
        i += 1
        if i == len(m):
            break
    return i


def components(adj, verts):
    left = set(verts)
    result = []
    while left:
        seen = {left.pop()}
        todo = list(seen)
        while todo:
            u = todo.pop()
            new = left & adj[u]
            left -= new
            seen |= new
            todo.extend(new)
        result.append(seen)
    return result


def distances(adj, root):
    dist = {root: 0}
    todo = deque([root])
    while todo:
        u = todo.popleft()
        for w in adj[u]:
            if w not in dist:
                dist[w] = dist[u]+1
                todo.append(w)
    return dist


def sign_square(M, lam, mu):
    n = len(M)
    for i in range(n):
        for j in range(n):
            assert dot(M[i], M[j]) == (n-1)*(i==j)+(lam-mu)*M[i][j]


def cover(M, lam, mu):
    n = len(M)
    k = n-1
    adj = [set() for _ in range(2*n)]
    for i in range(n):
        for j in range(i+1, n):
            for a in range(2):
                b = a if M[i][j] == 1 else 1-a
                u, v = 2*i+a, 2*j+b
                adj[u].add(v)
                adj[v].add(u)
    for u in range(2*n):
        assert len(adj[u]) == k
        dist = distances(adj, u)
        assert len(dist)==2*n and dist[u^1]==3
        assert [list(dist.values()).count(i) for i in range(4)] == [1,k,k,1]
        for w in range(2*n):
            if u == w:
                continue
            c = len(adj[u]&adj[w])
            assert c == (0 if w==u^1 else lam if w in adj[u] else mu)
        assert len(components(adj, adj[u])) == 1
    return adj


def symplectic(b):
    n = 1 << (2*b)
    mask = (1 << b)-1
    def beta(x, y):
        return (((x&mask)&(y>>b)).bit_count()+((y&mask)&(x>>b)).bit_count())%2
    return [[0 if x==y else (-1)**beta(x,y) for y in range(n)] for x in range(n)]


def taylor_checks():
    for b in (2,3):
        M = symplectic(b)
        n = len(M)
        lam, mu = n//2-2, n//2
        sign_square(M, lam, mu)
        adj = cover(M, lam, mu)
        print(f"symplectic dimension={2*b}: order={len(adj)}, k={n-1}, lambda={lam}, mu={mu}: PASS")
    # A symmetric conference matrix on 6 pairs; order-12 cover.
    n = 6
    M = [[0 if i==j else 1 if i==5 or j==5 or (i-j)%5 in (1,4)
          else -1 for j in range(n)] for i in range(n)]
    sign_square(M, 2, 2)
    adj = cover(M, 2, 2)
    cnt = cuts = 0
    for pattern in product((-1,0,1), repeat=n):
        R = [2*i+b for i,b in enumerate(pattern) if b>=0]
        cs = components(adj, R)
        if len(cs)>=3:
            cuts += 1
            a = n-len(R)
            Q = [[int(u==v)+2*int(v in adj[u]) for v in R] for u in R]
            P = [[dot(Q[i],Q[j])-5*int(i==j) for j in range(len(R))]
                 for i in range(len(R))]
            assert len(cs)<=rank(P)<=a+2
            assert 2*n-len(R)>=5+len(cs)-1
        cnt += 1
    print(f"conference cover: partial sections={cnt}, sections with >=3 components={cuts}, cut ranks PASS")


def masks(n, d):
    return [sum(1<<x for x in c) for c in combinations(range(n), d)]


def odd_checks():
    vertices = distances_checked = pairs_checked = incidences = cycles = 0
    for k in range(3,8):
        n = 2*k-1
        ground = (1<<n)-1
        V = masks(n,k-1)
        ids = {a:i for i,a in enumerate(V)}
        adj = []
        for a in V:
            avail = ground ^ a
            adj.append({ids[avail ^ (1<<j)] for j in range(n) if avail>>j&1})
        vertices += len(V)
        assert all(len(a)==k for a in adj)
        # Pair-transitivity lets one compute all distance categories at a single root.
        ds = distances(adj, 0)
        assert max(ds.values())==k-1 and len(ds)==len(V)
        for a in V:
            i = (a&V[0]).bit_count()
            assert ds[ids[a]]==min(2*(k-1-i),2*i+1)
            distances_checked += 1
        # No repeated two-step endpoint pair, and no triangle.
        seen = set()
        for u, nb in enumerate(adj):
            for a,b in combinations(sorted(nb),2):
                assert b not in adj[a]
                assert (a,b) not in seen
                seen.add((a,b))
                pairs_checked += 1
        circ = [sum(1<<((j*(k-1)+r)%n) for r in range(k-1)) for j in range(n)]
        assert len(set(circ))==n
        assert all(circ[j]&circ[(j+1)%n]==0 for j in range(n))
        core = (1<<(k-2))-1
        three = [core | (1<<(k-2+i)) for i in range(3)]
        six = [a for i in range(3) for a in
               (three[i],ground ^ (three[i]|three[(i+1)%3]))]
        assert len(set(six))==6
        assert all(six[i]&six[(i+1)%6]==0 for i in range(6))
        cycles += 2
        for j in range(k):
            T = (1<<j)-1
            for u,a in enumerate(V):
                actual = sum((V[w]&T)==T for w in adj[u])
                assert actual == (k-j)*int((a&T)==0)
                incidences += 1
    for k in range(7,129):
        g, M = 2*k-1, k*(k-2)
        assert (k+1)**2>=4*(2*k-2)
        assert (2*k-1)*(k-1)>2*M
        assert M-1<(k-1)**2
        assert k*k*(k-k+2)-k*(k+1)==k*(k-1)>0
        assert k*k*(M-k+2)-M*(M+1)==k*(k-1)*(k-2)>0
        v = comb(2*k-1,k-1)
        assert v>=comb(2*k-1,2)
        assert (v%2)==int(k&(k-1)==0)
        h = k-1 if k%2 else k-2
        assert (k*(h-1)+8<=12*(k-2))==(k<=12)
    print(f"odd graphs k=3..7: vertices={vertices}, root distances={distances_checked}, unique neighbor pairs={pairs_checked}, explicit cycles={cycles}, incidence identities={incidences}: PASS")
    print("odd graph endpoint, parity, Sun threshold arithmetic: k=7..128 (122 values): PASS")


def qint(q,n):
    return (q**n-1)//(q-1)


@lru_cache(None)
def gaussian(q,n,d):
    if d<0 or d>n:
        return 0
    if d==0:
        return 1
    return gaussian(q,n-1,d-1)+q**d*gaussian(q,n-1,d)


def subspaces(q,n,d):
    """All RREF row spaces over the prime field; represented by vector code sets."""
    powers = [q**i for i in range(n)]
    result = []
    for piv in combinations(range(n),d):
        cells = [(i,j) for i in range(d) for j in range(piv[i]+1,n) if j not in piv]
        for coeff in product(range(q),repeat=len(cells)):
            rows = [[int(j==p) for j in range(n)] for p in piv]
            for (i,j),c in zip(cells,coeff):
                rows[i][j] = c
            words = frozenset(sum((sum(a*rows[i][j] for i,a in enumerate(x))%q)*powers[j]
                                  for j in range(n))
                              for x in product(range(q),repeat=d))
            result.append(words)
    assert len(set(result))==len(result)==gaussian(q,n,d)
    return result


def grassmann_checks():
    # Small field enumeration of all d-space vertices and actual incidence values.
    for q,n,d in ((2,4,2),(3,4,2),(2,6,3)):
        V = subspaces(q,n,d)
        adj = [set() for _ in V]
        for i,j in combinations(range(len(V)),2):
            if len(V[i]&V[j])==q**(d-1):
                adj[i].add(j)
                adj[j].add(i)
        k = q*qint(q,d)*qint(q,n-d)
        mu = qint(q,2)**2
        assert all(len(a)==k for a in adj)
        # Root representative for every distance; pairs are transitive by intersection dimension.
        ds = distances(adj,0)
        assert len(ds)==len(V)
        for i,W in enumerate(V):
            dist = next(j for j in range(d+1) if len(W&V[0])==q**(d-j))
            assert ds[i]==dist
            if dist==2:
                assert len(adj[i]&adj[0])==mu
        count = 0
        # Use a representative T for each dimension; GL(n,q) transitive on T.
        for i in range(1,d+1):
            T = subspaces(q,n,i)[0]
            supports = [a for a,W in enumerate(V) if T<=W]
            support = set(supports)
            for a,W in enumerate(V):
                actual = len(adj[a]&support)
                expected = (q*qint(q,d-i)*qint(q,n-d) if T<=W else
                            qint(q,d-i+1) if len(T&W)==q**(i-1) else 0)
                assert actual==expected
                count += 1
        print(f"Grassmann explicit q={q}, N={n}, d={d}: order={len(V)}, k={k}, mu={mu}, incidence identities={count}: PASS")
    tested = even = 0
    for q in (3,4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32):
        for d in range(3,11):
            for n in range(2*d,2*d+7):
                k = q*qint(q,d)*qint(q,n-d)
                mu = qint(q,2)**2
                eta = [q**(i+1)*qint(q,d-i)*qint(q,n-d-i)-qint(q,i)
                       for i in range(d+1)]
                alt = [q*qint(q,d-i)*qint(q,n-d)-qint(q,i)*qint(q,d-i+1)
                       for i in range(d+1)]
                assert eta==alt and eta[0]==k and eta[-1]==-qint(q,d)
                assert all(a>b for a,b in zip(eta,eta[1:]))
                assert q*eta[1]<k
                assert 4*q*mu<=k and 39*(-eta[-1])<=k
                assert 2*(eta[1]+mu)<k and eta[1]-eta[-1]+2*mu<k
                order = gaussian(q,n,d)
                assert order%2==(comb(n,d)%2 if q%2 else 1)
                tested += 1
                even += int(order%2==0)
    print(f"Grassmann parameter cases={tested}, even orders={even}: exact spectral inequalities and Gaussian parity PASS")


def main():
    print("Exact finite regressions (not a matching enumeration or proof substitute).")
    taylor_checks()
    odd_checks()
    grassmann_checks()
    print("PASS all three families.")


if __name__ == "__main__":
    main()
