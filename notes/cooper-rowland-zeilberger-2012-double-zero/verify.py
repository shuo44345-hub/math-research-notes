#!/usr/bin/env python3
"""Exact finite diagnostics for the partial path-tree results."""
from itertools import product, combinations
from functools import reduce
from operator import xor


def tree(s):
    n = len(s) + 2
    l, r = 0, n
    chords, depth = set(), [0] * n
    for j, step in enumerate(s, 1):
        if step == "L":
            depth[l] = j
            l += 1
        else:
            assert step == "R"
            r -= 1
            depth[r] = j
        chords.add((l, r))
    assert r == l + 2 and len(chords) == n - 2
    depth[l] = depth[l + 1] = n - 1
    gaps = {i for i in range(1, n) if abs(depth[i-1] - depth[i]) == 1}
    assert gaps == {i for i in range(1, n) if sum(i in e for e in chords) == 1}
    return chords, l+1, gaps


def residual(a, b):
    return abs(a[1]-b[1]) >= 2 and not (a[2] & b[2])


def graph(n, a, b):
    edges = a[0] | b[0] | {(i, i+1) for i in range(n)} | {(0, n)}
    g = {i: set() for i in range(n+1)}
    for u, v in edges:
        g[u].add(v)
        g[v].add(u)
    return g


def proper(g, c):
    return set(c) == set(g) and all(c[u] in range(4) and c[u] != c[v]
                                     for u in g for v in g[u])


def eval_tree(s, word):
    """Evaluate the actual ordered binary tree, from bottom upward."""
    n = len(word)
    assert n == len(s) + 2
    l, r = 0, n - 1
    peeled = []
    for step in s:
        if step == "L":
            peeled.append(word[l])
            l += 1
        else:
            peeled.append(word[r])
            r -= 1
    assert r == l+1
    x, y = word[l:r+1]
    if not x or not y or x == y:
        return None
    root = x ^ y
    for x in reversed(peeled):
        if not x or x == root:
            return None
        root ^= x
    return root


def checked(s, t, word):
    assert len(word) == len(s)+2 == len(t)+2
    assert set(word) <= {1,2,3}
    assert any(a == b for a, b in zip(word, word[1:]))
    r = eval_tree(s, word)
    assert r in (1,2,3) and eval_tree(t, word) == r
    assert r == reduce(xor, word, 0)
    return word


def from_coloring(s, t, g, c):
    assert proper(g, c)
    return checked(s, t, tuple(c[i] ^ c[i-1] for i in range(1, len(g))))


def fourcolor(g):
    """Exact backtracking with a saturation ordering, not a general proof."""
    c = {}
    def go():
        if len(c) == len(g):
            return True
        uncolored = [u for u in g if u not in c]
        u = max(uncolored, key=lambda v:
                (len({c[w] for w in g[v] if w in c}), len(g[v]), -v))
        forbidden = {c[v] for v in g[u] if v in c}
        used = set(c.values())
        for a in range(4):
            if a in forbidden:
                continue
            c[u] = a
            if go():
                return True
            del c[u]
            if a not in used:
                break
        return False
    if not go():
        return None
    assert proper(g, c)
    return c


def peel(g, x, y):
    """Quotient peel; return a lifted coloring only for the path certificate."""
    assert x != y and y not in g[x]
    def representative(v):
        return x if v == y else v
    h = {v: set() for v in g if v != y}
    for u in g:
        for v in g[u]:
            a, b = representative(u), representative(v)
            assert a != b
            h[a].add(b)
    keep = set(h)
    order = []
    while True:
        low = sorted(v for v in keep if v != x and len(h[v] & keep) <= 3)
        if not low:
            break
        for v in low:
            order.append(v)
            keep.remove(v)
    allowed = {x, y, *order}
    reached, stack = {x}, [x]
    while stack:
        u = stack.pop()
        for v in (g[u] & allowed) - reached:
            reached.add(v)
            stack.append(v)
    if y not in reached:
        return None
    core = {v: h[v] & keep for v in keep}
    c = fourcolor(core)
    assert c is not None
    for v in reversed(order):
        used = {c[u] for u in h[v] if u in c}
        assert len(used) <= 3
        c[v] = min(set(range(4))-used)
    c[y] = c[x]
    assert proper(g,c) and c[x] == c[y]
    return c


def graph_certificate(g):
    n = len(g)-1
    for x in range(n-1):
        y = x+2
        if y in g[x]:
            continue
        if g[x] <= g[y] or g[y] <= g[x]:
            c = fourcolor(g)
            assert c is not None
            if g[x] <= g[y]:
                c[x] = c[y]
            else:
                c[y] = c[x]
            assert proper(g,c)
            return c
        c = peel(g,x,y)
        if c is not None:
            return c
    return None


def palette_certificate(g,p,q):
    p,q = sorted((p,q))
    n = len(g)-1
    intervals = [list(range(0,p)),list(range(p,q+1)),list(range(q+1,n+1))]
    for j, k in combinations(range(3),2):
        if max(len(intervals[j]),len(intervals[k])) < 3:
            continue
        l = 3-j-k
        for a,b in product(range(2), repeat=2):
            c = {v:(i+a)%2 for i,v in enumerate(intervals[j])}
            c.update({v:2+(i+b)%2 for i,v in enumerate(intervals[k])})
            paths = {None:()}
            for v in intervals[l]:
                permitted = set(range(4)) - {c[u] for u in g[v] if u in c}
                nxt = {}
                for end, path in paths.items():
                    for d in sorted(permitted):
                        if end != d:
                            nxt[d] = path+(d,)
                paths = nxt
                if not paths:
                    break
            if paths:
                path = paths[min(paths)]
                assert len(path) == len(intervals[l])
                c.update(zip(intervals[l],path))
                assert proper(g,c)
                return c
    return None


def mirror(s):
    return s.translate(str.maketrans("LR","RL"))


def alternating(s):
    return all(a != b for a,b in zip(s,s[1:]))


def bounded(s):
    return "LLL" not in s and "RRR" not in s


def main_word(s,t):
    assert residual(tree(s),tree(t))
    n = len(s)+2
    if n <= 5:
        for w in product((1,2,3),repeat=n):
            if (any(a==b for a,b in zip(w,w[1:])) and
                    eval_tree(s,w) and eval_tree(t,w)):
                return checked(s,t,w)
        raise AssertionError("base case failed")
    if alternating(t) and not alternating(s):
        return main_word(t,s)
    if s[0] == t[0]:
        inner = main_word(s[1:],t[1:])
        root = reduce(xor,inner,0)
        d = min({1,2,3}-{root})
        return checked(s,t,(d,)+inner if s[0]=="L" else inner+(d,))
    if s[0] == "R":
        return checked(s,t,main_word(mirror(s),mirror(t))[::-1])
    # Opposite starts: s starts L, t starts R.
    if alternating(s):
        if t.startswith("RL"):
            inner = main_word(s[2:],t[2:])
            d = min({1,2,3}-{reduce(xor,inner,0)})
            return checked(s,t,(d,)+inner+(d,))
        assert s.startswith("LRLR") and t.startswith("RR")
        g = graph(n,tree(s),tree(t))
        assert g[n] == {0,1,n-1}
        assert g[n-1] == {0,1,2,n-2,n}
        c = peel(g,0,2)
        assert c is not None
        return from_coloring(s,t,g,c)
    assert bounded(s) and bounded(t)
    if s.startswith("LR") and t.startswith("RL"):
        inner = main_word(s[2:],t[2:])
        d = min({1,2,3}-{reduce(xor,inner,0)})
        return checked(s,t,(d,)+inner+(d,))
    if s.startswith("LL") and t.startswith("RL"):
        return checked(s,t,main_word(mirror(t),mirror(s))[::-1])
    assert t.startswith("RRL")
    g = graph(n,tree(s),tree(t))
    assert g[0] == {1,n,n-1,n-2}
    c = peel(g,n-2,n)
    assert c is not None
    return from_coloring(s,t,g,c)


def explicit_odd(m, changed=()):
    base = "RRR"+"LR"*m+"RL"
    chars = list(base)
    for h in changed:
        start = 3+2*h
        assert "".join(chars[start:start+4]) == "LRLR"
        chars[start:start+4] = "LLRR"
    s = "".join(chars)
    t = mirror(s)
    n = len(s)+2
    a,b = tree(s),tree(t)
    p,q = a[1],b[1]
    assert p == m+2 and q == m+5 and n == 2*m+7
    D = ({(0,n-j) for j in range(1,4)} |
         {(j,n-j-d) for j in range(1,m+1) for d in (2,3)} |
         {(m,m+3),(m+1,m+3)})
    U = {m+1,m+4,n-2,n-1}
    for h in changed:
        D.remove((h+1,n-4-h))
        D.add((h+2,n-3-h))
        U.update((h+1,n-4-h))
    assert a[0] == D and a[2] == U
    assert b[0] == {(n-v,n-u) for u,v in D}
    assert b[2] == {n-u for u in U}
    assert all(u+v<n for u,v in D)
    assert residual(a,b) and not(a[0]&b[0])
    g = graph(n,a,b)
    if not changed:
        assert {i for i in g if len(g[i])<=4} == {p,q}
        for z in (p,q):
            assert all(y in g[x] for x,y in combinations(sorted(g[z]),2) if y-x==2)
    c = {i:((i-p)%2 if i<p else (0,2,1,3)[i-p] if i<=q else
            2+(i-p)%2) for i in range(n+1)}
    assert all(c[n-i]==3-c[i] for i in c) and c[0]==c[2]
    from_coloring(s,t,g,c)
    return s,t


def run():
    sizes = []
    for n in range(4,13):
        data = [("".join(w),tree("".join(w))) for w in product("LR",repeat=n-2)]
        counts = [0]*5
        for (s,a),(t,b) in combinations(data,2):
            if not residual(a,b):
                continue
            counts[0]+=1
            g = graph(n,a,b)
            eligible = alternating(s) or alternating(t) or (bounded(s) and bounded(t))
            if eligible:
                main_word(s,t)
                counts[1]+=1
            c = graph_certificate(g)
            if c is not None:
                from_coloring(s,t,g,c)
                counts[2]+=1
            p = palette_certificate(g,a[1],b[1])
            if p is not None:
                from_coloring(s,t,g,p)
                counts[3]+=1
            counts[4] += bool(eligible or c is not None or p is not None)
        sizes.append(counts)
        print("n=%2d residual=%4d main=%4d graph=%4d palette=%4d union=%4d" %
              (n,*counts))
    print("small total:", *(sum(c[j] for c in sizes) for j in range(5)))
    larger = 0
    for n in range(13,17):
        s = ("LR"*((n-1)//2))[:n-2]
        a = tree(s)
        count = 0
        for w in product("LR",repeat=n-2):
            t = "".join(w)
            if residual(a,tree(t)):
                main_word(s,t)
                count += 1
        print("alternating n=%d residual=%d" % (n,count))
        larger += count
    print("larger alternating total:",larger)
    for m in range(5,41):
        n=2*m
        s,t="L"*m+"R"+"L"*(m-4)+"R","RR"+"LR"*(m-2)
        a,b=tree(s),tree(t)
        assert a[0] == ({(j,n) for j in range(1,m+1)} |
                        {(j,n-1) for j in range(m,2*m-3)} | {(2*m-4,n-2)})
        assert b[0] == ({(0,n-1),(0,n-2)} |
                        {(j,n-j-d) for j in range(1,m-1) for d in (1,2)})
        assert a[2] == set(range(1,m)) | set(range(m+1,2*m-4)) | {2*m-2}
        assert b[2] == {m,n-1}
        assert residual(a,b) and not (a[0]&b[0])
        g=graph(n,a,b)
        c=peel(g,n-2,n)
        assert c is not None
        from_coloring(s,t,g,c)
    print("even family: 36 cases, m=5..40")
    for m in range(2,41):
        explicit_odd(m)
    print("odd base family: 39 cases, m=2..40")
    total=0
    for k in range(1,9):
        m=2*k+4
        choices=list(range(2,m-3,2))
        assert len(choices)==k
        seen=set()
        for bits in product((0,1),repeat=k):
            pair=explicit_odd(m,tuple(h for h,b in zip(choices,bits) if b))
            assert pair not in seen
            seen.add(pair)
        assert len(seen)==2**k
        total+=len(seen)
    print("exponential family: %d distinct cases over k=1..8" % total)
    print("PASS: all claimed finite certificates and original parse words")


if __name__ == "__main__":
    run()
