#!/usr/bin/env python3
"""Exact finite checks for the attachment and signed-face constructions."""
from collections import defaultdict, deque
from itertools import product
from random import Random


def edge(u, v):
    return tuple(sorted((u, v)))


def spectra(colors):
    s = defaultdict(list)
    for (u, v), c in colors.items():
        s[u].append(c)
        s[v].append(c)
    return s


def holes(values):
    a = set(values)
    assert len(a) == len(values)
    return max(a) - min(a) + 1 - len(a)


def check(colors):
    s = spectra(colors)
    assert all(holes(a) <= 1 for a in s.values())
    return s


def is_extreme(s, u, v, c):
    return all(c in (min(s[x]), max(s[x])) for x in (u, v))


def face_colors(r, same):
    assert r >= 4
    if r % 2 == 0:
        if same:
            return [1, 2] * ((r - 2) // 2) + [1]
        return [1, 0, -1] + [0, -1] * ((r - 4) // 2)
    if same:
        return [1, 2] * ((r - 5) // 2) + [1, 2, 3, 1]
    return [1, 2, 0, -1] + [0, -1] * ((r - 5) // 2)


def strip_colors(t, same):
    assert t >= 2
    if not same:
        return list(range(1, t + 1)), list(range(-1, t - 1))
    a = [2, 1] + list(range(3, t + 1))
    b = ([1, 0, 2, 5] + list(range(3, t - 1)))[:t]
    assert len(a) == len(b) == t
    return a, b


def apply(colors, boundary, u, v, parameter, strip):
    """Attach one unit to boundary edge uv and return new chain and transform."""
    s0 = check(colors)
    q = edge(u, v)
    assert q in boundary and is_extreme(s0, u, v, colors[q])
    k = colors[q]
    sign = 1 if k == max(s0[u]) else -1
    same = k == (max(s0[v]) if sign == 1 else min(s0[v]))
    f = lambda x: k + sign * x
    count = parameter if strip else parameter - 2
    start = max(s0) + 1
    X = list(range(start, start + count))
    chain = [v] + X + [u]
    added_boundary = [edge(a, b) for a, b in zip(chain, chain[1:])]
    assert len(set(added_boundary)) == len(added_boundary)
    if strip:
        a, b = strip_colors(parameter, same)
        for x, c in zip(X, a):
            colors[edge(u, x)] = f(c)
        for e, c in zip(added_boundary[:-1], b):
            colors[e] = f(c)
    else:
        # face_colors describes the path from u to v, not from v to u.
        path = list(reversed(chain))
        for (a, b), c in zip(zip(path, path[1:]), face_colors(parameter, same)):
            colors[edge(a, b)] = f(c)
    boundary.remove(q)
    boundary.update(added_boundary)
    s1 = check(colors)
    assert holes(s1[u]) == holes(s0[u]) and holes(s1[v]) == holes(s0[v])
    assert all(s1[w] == s0[w] for w in s0 if w not in (u, v))
    if strip and parameter >= 3:
        z = X[-1]
        assert is_extreme(s1, u, z, colors[edge(u, z)])
    if not strip:
        assert all(is_extreme(s1, a, b, colors[edge(a, b)])
                   for a, b in zip(chain, chain[1:]))
    return X, added_boundary, f, same


def cycle(r):
    c = [1 + (i % 2) for i in range(r)]
    if r % 2:
        c[-1] = 3
    colors = {edge(i, (i + 1) % r): c[i] for i in range(r)}
    return colors, set(colors)


def local_tests():
    count = 0
    for same, sg in product((True, False), (1, -1)):
        for a, b in product(range(2, 7), repeat=2):
            for ga, gb in product((None, 1), repeat=2):
                U = [sg * (-j) for j in range(a + 1) if j != ga]
                V = [(sg if same else -sg) * (-j)
                     for j in range(b + 1) if j != gb]
                d = {(0, 1): 0}
                nxt = 2
                for u, S in ((0, U), (1, V)):
                    for c in S:
                        if c:
                            d[edge(u, nxt)] = c
                            nxt += 1
                for strip, param in [(False, r) for r in range(4, 20)] + [
                        (True, t) for t in range(2, 21)]:
                    apply(d.copy(), {(0, 1)}, 0, 1, param, strip)
                    count += 1
    return count


def random_grammar():
    rng = Random(20270102)
    count = 0
    for r in range(3, 10):
        for _ in range(12):
            C, B = cycle(r)
            eligible = set(B)
            for _ in range(25):
                u, v = rng.choice(sorted(eligible))
                if rng.randrange(2):
                    u, v = v, u
                is_strip = bool(rng.randrange(2))
                param = rng.randrange(3, 14) if is_strip else rng.randrange(4, 14)
                X, E, _, _ = apply(C, B, u, v, param, is_strip)
                eligible.remove(edge(u, v))
                eligible.update([edge(u, X[-1])] if is_strip else E)
                s = check(C)
                assert all(is_extreme(s, *e, C[e]) for e in eligible)
                assert eligible <= B and len(B) == len(s)
                count += 1
    return count


def eulerian_witness(T):
    C, B = cycle(3)
    strips = []
    for u, v, t in zip((0, 1, 2), (1, 2, 0), T):
        X, _, f, same = apply(C, B, u, v, t, True)
        strips.append((X, f, same))
    for X, f, same in strips:
        for i in range(1, len(X), 2):
            u, v = X[i-1:i+1]
            if same and i == 1:
                a, b = -1, -2
            elif same and i == 3:
                a, b = 4, 6
            else:
                a, b = i-3, i-2
            z = max(spectra(C)) + 1
            C[edge(u, z)], C[edge(v, z)] = f(a), f(b)
            B.remove(edge(u, v))
            B.update((edge(u, z), edge(v, z)))
            check(C)
    S = check(C)
    n = len(S)
    assert len(B) == n and len(C) == 2*n - 3
    assert all(len(a) % 2 == 0 for a in S.values())
    assert len(C) % 2 == 1
    assert max(map(len, S.values())) == max(T) + 3
    assert not all(holes(a) == 0 for a in S.values())
    return n


def sign_choices(face, marked, assigned):
    """Partition face vertices into matching pairs and singletons."""
    assert len(face) % 2 == 0
    s = len(face) // 2
    pairs = [tuple(e) for e in sorted(marked)]
    used = {v for e in pairs for v in e}
    assert len(used) == 2*len(pairs) and len(pairs) <= s-2
    groups = pairs + [(v,) for v in face if v not in used]
    forced_plus = 0
    free = []
    out = dict(assigned)
    for G in groups:
        vals = {assigned[v] for v in G if v in assigned}
        assert len(vals) <= 1
        if vals:
            a = vals.pop()
            out.update({v: a for v in G})
            forced_plus += len(G) * (a == 1)
        else:
            free.append(G)
    # finite subset-sum for the constructive existence proof
    target = s-forced_plus
    dp = {0: ()}
    for i, G in enumerate(free):
        dp.update({j+len(G): I+(i,) for j,I in list(dp.items())})
    assert target in dp
    chosen = set(dp[target])
    for i, G in enumerate(free):
        out.update({v: 1 if i in chosen else -1 for v in G})
    assert sum(out[v] for v in face) == 0
    assert all(out[u] == out[v] for u, v in marked)
    return out


def signed_coloring(faces, marks):
    signs = {}
    for F, M in zip(faces, marks):
        signs = sign_choices(F, M, signs)
    base = set(signs)
    all_faces = list(faces)
    new = max(base) + 1
    gap_faces = []
    for F, M in zip(faces, marks):
        for u, v in M:
            # orient ear opposite the shared base-face edge
            if F[(F.index(u)+1) % len(F)] != v:
                u, v = v, u
            assert F[(F.index(u)+1) % len(F)] == v
            signs[new] = -signs[u]
            all_faces.append([v, u, new])
            gap_faces.append(new)
            new += 1
    A = defaultdict(list)
    for F in all_faces:
        total = 0
        for i, v in enumerate(F):
            e, g = edge(F[i-1], v), edge(v, F[(i+1) % len(F)])
            d = signs[v] * (2 if v not in base else 1)
            total += d
            A[e].append((g, d))
            A[g].append((e, -d))
        assert total == 0
    root = next(iter(A))
    C = {root: 0}
    Q = deque([root])
    while Q:
        e = Q.popleft()
        for f, d in A[e]:
            if f not in C:
                C[f] = C[e]+d
                Q.append(f)
            else:
                assert C[f] == C[e]+d
    assert len(C) == len(A)
    assert set(C.values()) == set(range(min(C.values()), max(C.values())+1))
    S = check(C)
    assert all(holes(S[v]) == 0 for v in base)
    assert all(holes(S[v]) == 1 for v in gap_faces)
    return len(gap_faces), max(map(len, S.values()))


def marked_tests():
    rng = Random(8675309)
    count = ears = 0
    max_degree = 0
    for _ in range(120):
        r = 2*rng.randrange(3, 9)
        F = [list(range(r))]
        B = set(edge(i, (i+1) % r) for i in range(r))
        nxt = r
        for j in range(12):
            u, v = rng.choice(sorted(B))
            # Orient the chosen edge as it is oriented in its unique old face.
            old = next(Q for Q in F if u in Q and v in Q and (
                Q[(Q.index(u)+1) % len(Q)] == v or Q[(Q.index(v)+1) % len(Q)] == u))
            if old[(old.index(u)+1) % len(old)] != v:
                u, v = v, u
            r = 2*rng.randrange(3, 9)
            Q = [u] + list(range(nxt, nxt+r-2)) + [v]
            nxt += r-2
            B.remove(edge(u, v))
            B.update(edge(a,b) for a,b in zip(Q,Q[1:]))
            F.append(Q)
        marks = []
        for Q in F:
            possible = [edge(a,b) for a,b in zip(Q,Q[1:]+Q[:1]) if edge(a,b) in B]
            rng.shuffle(possible)
            M = set()
            used = set()
            for e in possible:
                if len(M) < len(Q)//2-2 and not (set(e) & used):
                    M.add(e)
                    used.update(e)
            marks.append(M)
        a,b = signed_coloring(F, marks)
        ears += a
        max_degree = max(max_degree, b)
        count += 1
    return count, ears, max_degree


def main():
    print("Exact finite checks; the general proofs are in the note.")
    print("Local attachment formula cases:", local_tests())
    print("Recursive grammar attachments:", random_grammar())
    profiles = list(product((5, 7, 9, 15, 31), repeat=3))
    orders = [eulerian_witness(T) for T in profiles]
    print("Eulerian non-interval witnesses:", len(profiles),
          "order range", min(orders), max(orders))
    a,b,c = marked_tests()
    print("Marked-ear examples:", a, "ears total", b, "largest degree", c)
    print("PASS")


if __name__ == "__main__":
    main()
