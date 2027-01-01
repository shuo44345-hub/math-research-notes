#!/usr/bin/env python3
"""Exact finite illustrations; not a simulation or proof of density."""
from fractions import Fraction as Q
from itertools import product

V = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
I = tuple(tuple(Q(i == j) for j in range(3)) for i in range(3))
ZERO = (Q(0),)*3
ID = (I, ZERO)
LABELS = tuple(range(4))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def mv(A, x):
    return tuple(dot(row, x) for row in A)


def matmul(A, B):
    return tuple(tuple(dot(row, col) for col in zip(*B)) for row in A)


def add(x, y):
    return tuple(a+b for a, b in zip(x, y, strict=True))


def compose(g, h):
    A, b = g
    C, d = h
    return matmul(A, C), add(mv(A, d), b)


def apply(g, v):
    return add(mv(g[0], v), g[1])


def reflection(v):
    # Opposite face has equation v·x = -1, |v|²=3.
    A = tuple(tuple(Q(i == j)-Q(2*v[i]*v[j], 3)
                    for j in range(3)) for i in range(3))
    b = tuple(Q(-2*a, 3) for a in v)
    return A, b


def reduce_word(w):
    ans = []
    for i in w:
        if ans and ans[-1] == i:
            ans.pop()
        else:
            ans.append(i)
    return tuple(ans)


def reduced_words(maxlen):
    yield ()
    level = [()]
    for _ in range(maxlen):
        level = [w+(i,) for w in level for i in LABELS if not w or w[-1]!=i]
        yield from level


def main():
    S = tuple(reflection(v) for v in V)
    for i, g in enumerate(S):
        assert compose(g, g) == ID
        assert all(apply(g, V[j]) == V[j] for j in LABELS if j != i)
        assert apply(g, V[i]) != V[i]
        assert matmul(g[0], tuple(zip(*g[0]))) == I
    rotation_checks = 0
    for a,b in product(LABELS,repeat=2):
        if a == b:
            continue
        g = compose(S[a],S[b])
        assert sum(g[0][i][i] for i in range(3)) == Q(-5,9)
        assert all(apply(g, V[j]) == V[j] for j in LABELS if j not in (a,b))
        rotation_checks += 1
    print("Exact affine face reflections:",len(S))
    print("Ordered edge rotations, trace -5/9 and both edge vertices fixed:",
          rotation_checks)

    choices = 0
    for last, first in product((None,)+LABELS,repeat=2):
        w = () if last is None else (last,)
        v = () if first is None else (first,)
        a,b = next((a,b) for a,b in product(LABELS,repeat=2)
                   if a != b and a != last and b != first)
        for N in range(1,6):
            padded = w+(a,b)*N+v
            assert reduce_word(padded) == padded
            assert len(padded) == len(w)+2*N+len(v)
            choices += 1
    print("Finite reduced padding checks:", choices)

    checks = 0
    edges = {}
    for w in reduced_words(5):
        for a in LABELS:
            conj = reduce_word(w+(a,)+w[::-1])
            assert (conj == (a,)) == (w in ((), (a,)))
            edge = frozenset((w, reduce_word(w+(a,))))
            if conj in edges:
                assert edges[conj] == edge
            else:
                edges[conj] = edge
            checks += 1
    print("Free-product finite centralizer/edge checks:", checks)
    print("Finite illustrations PASS; the dense-ray proof is analytic.")


if __name__ == "__main__":
    main()
