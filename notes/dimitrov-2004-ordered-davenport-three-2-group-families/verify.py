"""Exact regression checks for the triangular-number construction.

Normal coordinates: (x,y,z) denotes a**x c**z b**y, with y reduced
modulo the quotient order B (not necessarily the order of b).
The conjugation action by b is phi(x,z)=(x,z)+(x-u*z)*(u,1).
The central carry b**B=a**k is allowed in the nonsplit model.
"""
from itertools import product
from random import Random


class Model:
    def __init__(self, A, B, q, u, k=0):
        self.A, self.B, self.q, self.u, self.k = A, B, q, u, k
        self.one = (0, 0, 0)
        self.a = (1 % A, 0, 0)
        self.b = (k % A if B == 1 else 0, 1 % B, 0)
        self.c = (0, 0, 1 % q)
        self.h = (u % A, 0, 1 % q)

    def mul(self, left, right):
        x, y, z = left
        xx, yy, zz = right
        # Move a**xx c**zz past b**y via phi**(-y).
        d = -y * (xx - self.u * zz)
        carry, yr = divmod(y + yy, self.B)
        return ((x + xx + self.u * d + carry * self.k) % self.A,
                yr, (z + zz + d) % self.q)

    def power(self, g, n):
        assert n >= 0
        result = self.one
        while n:
            if n & 1:
                result = self.mul(result, g)
            g = self.mul(g, g)
            n //= 2
        return result

    def elements(self):
        return product(range(self.A), range(self.B), range(self.q))

    def order(self, g, bound):
        assert self.power(g, bound) == self.one
        assert bound == 1 or self.power(g, bound // 2) != self.one

    def verify(self, h_order, b_order, rng):
        A, B, q, u, k = self.A, self.B, self.q, self.u, self.k
        assert q & (q - 1) == 0 and q >= 1 and B % q == 0
        # Well-defined phi on the cyclic factors and compatible with b**B.
        assert A % q == 0
        assert (u * u * q) % A == 0
        assert self.power(self.h, B) == self.one
        assert self.power(self.h, k) == self.one
        self.order(self.a, A)
        self.order(self.b, b_order)
        self.order(self.c, q)
        self.order(self.h, h_order)
        assert self.power(self.b, B) == self.power(self.a, k)
        assert self.mul(self.a, self.c) == self.mul(self.c, self.a)
        # h=[a,b] and [c,b]=h**(-u).
        ab = self.mul(self.a, self.b)
        assert ab == self.mul(self.mul(self.b, self.a), self.h)
        assert self.mul(self.c, self.b) == self.mul(
            self.mul(self.b, self.c), self.power(self.h, (-u) % h_order))
        for g in (self.a, self.b, self.c):
            assert self.mul(g, self.h) == self.mul(self.h, g)
        # Test associativity independently of the collection formula.
        volume = A * B * q
        def sample():
            return rng.randrange(A), rng.randrange(B), rng.randrange(q)
        samples = (product(list(self.elements()), repeat=3)
                   if volume <= 16
                   else ((sample(), sample(), sample()) for _ in range(256)))
        assoc = 0
        for g, h, i in samples:
            assert self.mul(self.mul(g, h), i) == self.mul(g, self.mul(h, i))
            assoc += 1

        # Test (ab)**t collection, then every possible ordered count triple
        # of the three-block list. Quotient pruning gives the equivalent
        # exhaustive check for bigger cases: a product-one triple must
        # have s=(-t)%B.
        as_ = [self.power(self.a, r) for r in range(A)]
        bs = [self.power(self.b, s) for s in range(B)]
        all_count_triples = A * B * (2*q - 1)
        inspected = 0
        for t in range(2*q - 1):
            tail = self.power(ab, t)
            rhs = self.mul(
                self.mul(self.power(self.a, t), self.power(self.b, t)),
                self.power(self.h, (-t*(t-1)//2) % h_order))
            assert tail == rhs
            for s in (range(B) if all_count_triples <= 50000 else [(-t) % B]):
                partial = self.mul(bs[s], tail)
                # Adding a**r to the left changes only the a coordinate.
                for r in range(A):
                    candidate = self.mul(as_[r], partial)
                    assert (candidate == self.one) == (r == s == t == 0)
                    inspected += 1
        return assoc, inspected, all_count_triples


def main():
    # The arithmetic fact is checked independently over many powers of 2.
    triangular = 0
    for exponent in range(15):
        q = 1 << exponent
        for t in range(2*q):
            assert ((t*(t+1)//2) % q == 0) == (t in (0, 2*q-1))
            triangular += 1
    rng = Random(20270101)
    stats = {}
    def check(family, model, ho, bo, L):
        assert model.A + model.B + 2*model.q - 3 == L
        counters = stats.setdefault(family, [0, 0, 0, 0])
        counters[0] += 1
        for i, value in enumerate(model.verify(ho, bo, rng), 1):
            counters[i] += value

    for alpha in range(1, 6):
        for beta in range(1, alpha+1):
            for gamma in range(1, beta+1):
                A, B, q = 1<<alpha, 1<<beta, 1<<gamma
                check("G1", Model(A, B, q, 0), q, B, A+B+2*q-3)
    for alpha, beta, gamma, sigma in product(range(1, 6), repeat=4):
        if beta >= gamma > sigma >= 1 and alpha+sigma >= 2*gamma:
            A, B, q = 1<<alpha, 1<<beta, 1<<sigma
            check("G3", Model(A, B, q, 1<<(alpha-gamma)),
                  1<<gamma, B, A+B+2*q-3)
    for gamma in range(1, 7):
        A, B, q = 1<<(gamma+1), 1<<gamma, 1<<(gamma-1)
        check("G4", Model(A, B, q, 2, B), B, A, (1<<(gamma+2))-3)

    print("Triangular residues checked:", triangular)
    for family, (models, assoc, inspected, total) in stats.items():
        print(f"{family}: {models} models; {assoc} associativity checks;"
              f" {inspected} actual count triples;"
              f" {total} count triples covered including quotient pruning")
    print("PASS: exact arithmetic regression; all-parameter proof is analytic.")


if __name__ == "__main__":
    main()
