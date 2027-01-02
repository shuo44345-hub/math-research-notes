"""Exact finite illustrations for the free-Lie kernel theorem."""
from collections import defaultdict
from fractions import Fraction
from itertools import product

X, Y = {"x": 1}, {"y": 1}

def lin(*terms):
    out = defaultdict(int)
    for c, p in terms:
        for w, a in p.items():
            out[w] += c*a
    return {w: a for w, a in out.items() if a}

def bracket(p, q):
    out = defaultdict(int)
    for u, a in p.items():
        for v, b in q.items():
            out[u+v] += a*b
            out[v+u] -= a*b
    return {w: a for w, a in out.items() if a}

def deriv(p, old="y", new="x"):
    out = defaultdict(int)
    for w, a in p.items():
        for i, c in enumerate(w):
            if c == old:
                out[w[:i]+new+w[i+1:]] += a
    return {w: a for w, a in out.items() if a}

def E(p):
    return deriv(p)

def F(p):
    return deriv(p, "x", "y")

def P(p):
    return bracket(p, E(p))

class Span:
    """Sparse exact rational column elimination, with optional lifts."""
    def __init__(self):
        self.rows = {}

    def reduce(self, v, lift=None):
        v = {w: Fraction(a) for w, a in v.items() if a}
        while v:
            w = min(v)
            if w not in self.rows:
                break
            q, l = self.rows[w]
            c = v[w]
            v = lin((1, v), (-c, q))
            if lift is not None:
                lift = lin((1, lift), (-c, l))
        return v, lift

    def add(self, v, lift=None):
        v, lift = self.reduce(v, lift)
        if not v:
            return False, lift
        w = min(v)
        c = v[w]
        v = {u: a/c for u, a in v.items()}
        if lift is not None:
            lift = {u: a/c for u, a in lift.items()}
        self.rows[w] = (v, lift)
        return True, lift

    def vectors(self):
        return [p for p, _ in self.rows.values()]

    def __len__(self):
        return len(self.rows)

def basis(vectors):
    s = Span()
    for p in vectors:
        s.add(p)
    return s

def kernel(vectors, operator):
    image, ker = Span(), Span()
    for p in vectors:
        ok, lift = image.add(operator(p), p)
        if not ok:
            assert lift is not None
            assert not operator(lift)
            added, _ = ker.add(lift)
            assert added
    assert len(image)+len(ker) == len(vectors)
    return ker

def mobius(n):
    mu, p = 1, 2
    while p*p <= n:
        if n%p == 0:
            n //= p
            if n%p == 0:
                return 0
            mu = -mu
        p += 1
    return -mu if n > 1 else mu

def witt(n):
    return sum(mobius(d)*2**(n//d) for d in range(1,n+1) if n%d==0)//n

def main():
    # For the word inner product, the coefficient of any replacement
    # from u to v equals that of its reverse replacement from v to u.
    checks = 0
    for n in range(1,11):
        words = ["".join(w) for w in product("xy", repeat=n)]
        e = {w: E({w: 1}) for w in words}
        f = {w: F({w: 1}) for w in words}
        for u in words:
            for v,c in e[u].items():
                assert f[v].get(u) == c
                checks += 1
            for v,c in f[u].items():
                assert e[v].get(u) == c
    print("word adjoint replacement checks", checks)

    lie = {1: basis([X,Y])}
    print("degree dim-L dim-ker-E dim-ker-E2-prev rank-polarized")
    total = 0
    for n in range(2,11):
        previous = lie[n-1].vectors()
        lie[n] = basis(bracket(g,p) for p in previous for g in (X,Y))
        assert len(lie[n]) == witt(n)
        s = kernel(lie[n].vectors(), E)
        k2 = kernel(previous, lambda p: E(E(p)))
        images = Span()
        for a in k2.vectors():
            assert not E(E(a))
            h = lin((1,bracket(X,a)),(-1,bracket(Y,E(a))))
            p = lin((1,Y),(1,a))
            assert not E(E(p))
            assert not E(P(p)) and not E(P(Y)) and not E(P(a))
            assert h == lin((-1,P(p)),(1,P(Y)),(1,P(a)))
            assert not E(h)
            assert not s.reduce(h)[0]
            images.add(h)
            total += 1
        assert len(images)==len(s)
        assert all(not images.reduce(h)[0] for h in s.vectors())
        print(n,len(lie[n]),len(s),len(k2),len(images))
    print("exact polarization checks",total)
    print("Finite illustrations only; arbitrary degree follows from the proof.")

if __name__ == "__main__":
    main()
