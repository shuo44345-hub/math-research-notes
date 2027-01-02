#!/usr/bin/env python3
"""Exact finite illustrations, not an all-time proof."""
from fractions import Fraction as F
from itertools import combinations


def graph(n, edges):
    W = [[0] * n for _ in range(n)]
    for i, j, c in edges:
        assert W[i][j] == 0 and i != j and c > 0
        W[i][j] = W[j][i] = c
    return W


def connected(W):
    seen = {0}
    todo = [0]
    while todo:
        x = todo.pop()
        for y, c in enumerate(W[x]):
            if c and y not in seen:
                seen.add(y)
                todo.append(y)
    return len(seen) == len(W)


def chain(W):
    n = len(W)
    assert connected(W) and all(W[i][j] == W[j][i] >= 0
                                for i in range(n) for j in range(n))
    d = list(map(sum, W))
    assert min(d) > 0
    P = [[F(c, dx) for c in row] for row, dx in zip(W, d)]
    pi = [F(dx, sum(d)) for dx in d]
    assert all(sum(row) == 1 for row in P)
    assert all(pi[i]*P[i][j] == pi[j]*P[j][i] for i in range(n) for j in range(n))
    return P, pi


def avoid(P, pi, y, limit):
    n = len(P)
    u = [F(int(x != y)) for x in range(n)]
    q = [sum(a*b for a, b in zip(pi, u))]
    for _ in range(limit):
        u = [sum(P[x][z]*u[z] for z in range(n)) if x != y else F(0)
             for x in range(n)]
        q.append(sum(a*b for a, b in zip(pi, u)))
    assert all(0 <= q[j+1] <= q[j] <= 1 for j in range(limit))
    eta = pi[y]
    ret2 = sum(P[y][z]*P[z][y] for z in range(n))
    assert q[0] == 1-eta
    assert q[1] == 1-2*eta+eta*P[y][y]
    assert q[2] == 1-3*eta+eta*(2*P[y][y]+ret2-P[y][y]**2)
    return q


def main_criterion(P, pi, y, q):
    active = [x for x in range(len(P)) if x != y and P[x][y] < 1]
    mp = sum(pi[x] for x in active)
    if not mp:
        assert all(a == 0 for a in q[1:])
        return True
    if q[1] == 0:
        return True
    r = q[1]/mp
    a = (1-r)/(16*r*r)
    b = (1-r)/(16*r*r*r)
    if pi[y] > F(1,3) and r >= F(1,2):
        assert mp <= F(2,3) and a <= F(1,8) and b <= F(1,4)
        assert mp*(1+a)+b <= 1
    return mp*(1+a)+b <= 1


def local_tests(P, pi, y, q):
    eta = pi[y]
    m = 1-eta
    if q[2] == 0:
        return (True, True, True)
    c = max(P[x][y] for x in range(len(P)) if x != y)
    return main_criterion(P,pi,y,q), q[2] >= m**3, c*c <= 2*(q[2]/m)*eta/m


def pairs(limit):
    for s in range(limit+1):
        for t in range(s, limit-s+1):
            yield s,t


def verify_graph(W, limit, require_all):
    P, pi = chain(W)
    qq = [avoid(P,pi,y,limit) for y in range(len(P))]
    count = odd = 0
    sectors = [0,0,0]
    for y, q in enumerate(qq):
        flags = local_tests(P,pi,y,q)
        for i, flag in enumerate(flags):
            sectors[i] += int(flag)
        if require_all:
            assert flags[0], (W,y,q)
        if require_all or any(flags):
            for s,t in pairs(limit):
                assert q[s]*q[t] <= q[s+t], (W,y,s,t)
                count += 1
                odd += int(s>0 and t>0 and (s+t)%2==1)
    if require_all or all(any(local_tests(P,pi,y,q)) for y,q in enumerate(qq)):
        for s,t in pairs(limit):
            assert sum(q[s]*q[t] for q in qq) <= sum(q[s+t] for q in qq)
    return qq, count, odd, sectors


def main():
    # Exact scalar identity and threshold at a finite set of rational masses.
    for d in range(3,51):
        for i in range(1,(d-1)//2+1):
            eta = F(i,d)
            m = 1-eta
            r0 = (1-2*eta)/m
            lhs = (1-r0)/(16*r0**3)+m*(1-r0)/(16*r0**2)
            assert lhs == eta*m**3/(8*(1-2*eta)**3)
            assert (lhs <= eta) == (eta <= F(1,3))
    print("Rational scalar threshold identity: all denominators 3..50 checked.")

    graphs = total = odd_total = high = 0
    for n in range(2,6):
        ee = list(combinations(range(n),2))
        g = c = o = h = 0
        for mask in range(1<<len(ee)):
            W = graph(n, [(x,y,1) for j,(x,y) in enumerate(ee) if mask>>j&1])
            if not connected(W):
                continue
            qq, ct, od, _ = verify_graph(W, 9, True)
            g += 1; c += ct; o += od
            h += sum(1-q[0]>F(1,3) for q in qq)
        graphs += g; total += c; odd_total += o; high += h
        print(f"Simple n={n}: connected labeled {g}, target pairs {c}, mixed-positive {o}, high-mass targets {h}")
    assert graphs == 771
    print(f"Simple totals: {graphs} graphs, {total} target pairs, {odd_total} mixed-positive, {high} high-mass targets.")

    # Weighted examples, including loops and active-average high-mass criterion.
    weighted = [
        [[0,3,0,1],[3,0,1,0],[0,1,0,3],[1,0,3,0]],
        [[2,1,1],[1,1,2],[1,2,1]],
        graph(4, [(0,1,4),(0,2,1),(1,2,2),(2,3,3),(0,3,1)]),
        graph(4, [(0,1,8),(0,2,1),(0,3,1),(2,3,2)]),
    ]
    for i,W in enumerate(weighted,1):
        _, c, o, sf = verify_graph(W, 17, False)
        print(f"Weighted {i}: checked target pairs {c}, mixed-positive {o}, criterion target counts {tuple(sf)}")

    W = graph(5, [(1,2,1),(0,2,399),(3,4,50),(0,3,1950),(0,4,1950)])
    P,pi = chain(W)
    q = [avoid(P,pi,y,9) for y in range(5)]
    for j in range(5):
        assert q[0][2*j] == (401*F(1,20)**(2*j)+4000*F(1,40)**(2*j))/8700
        assert q[0][2*j+1] == (2*F(1,20)**(2*j)+100*F(1,40)**(2*j))/8700
    assert q[0][1] == F(102,8700) and q[0][9]/q[0][8] == F(153,26664)
    assert q[0][1]*q[0][8] > q[0][9]
    gap = sum(a[9]-a[1]*a[8] for a in q)
    assert gap > 0
    print(f"Pointwise obstruction: q9/q8={q[0][9]/q[0][8]} < q1={q[0][1]}; aggregate gap strictly positive.")
    print("All exact finite checks passed.")


if __name__ == "__main__":
    main()
