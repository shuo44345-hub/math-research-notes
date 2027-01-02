---
title: "A uniform separation of the O'Meara–Pereira contraction parameters"
author: "AI-assisted mathematical research note (internal independent checks)"
date: "2 January 2027"
geometry: margin=1in
---

## Abstract

O'Meara and Pereira (Linear and Multilinear Algebra 61, 2013, 23–34)
conjectured equality of the radial contraction parameters $\lambda_n$
for the convex hull of squared-entry Hermitian unitaries inside the
symmetric bistochastic matrices and $\rho_n$ for the real cut polytope
inside the elliptope. We prove
$$
\lambda_n\ge
\begin{cases}
(n-2)/(2(n-1)),&n\ge4\text{ even},\\
2(n-1)/(5n),&n\ge3\text{ odd}.
\end{cases}
$$
Edmonds' matching polytope gives the even estimate; in odd dimension
we add a permutation-average of a Fourier-conjugated diagonal
Hermitian unitary, then use the same polytope. By the classical
complete-graph Grothendieck estimates, $\rho_n=\Theta(1/\log n)$.
It follows that the conjectured equality fails for every sufficiently
large dimension, of either parity. A quantitative adaptation of the
earlier Grothendieck net-and-replication argument gives the explicit,
nonoptimized cutoff $n\ge100\cdot3^{32}$ for strict separation.
The full values of $\lambda_n$ are not determined.

## 1. The precise conjecture

For $n\ge1$ write $I_n$ for the identity, $J_n$ for the all-ones
matrix, and $W_n=J_n/n$. Let
$$
\begin{aligned}
\mathcal B_n^{\mathrm{sym}}
&=\{M\in\mathbb R_{\ge0}^{n\times n}:M=M^T,\ M\mathbf1=\mathbf1\},\\
\mathcal B_n^h
&=\operatorname{conv}\{ (|U_{ij}|^2)_{i,j=1}^n:
 U=U^*,\ U^*U=I_n\},\\
\mathcal E_n
&=\{C\in\mathbb R^{n\times n}: C=C^T,\ C\succeq0,\ C_{ii}=1\},\\
\mathcal Q_n
&=\operatorname{conv}\{ss^T:s\in\{-1,1\}^n\}.
\end{aligned}
$$
Here a Hermitian unitary can be complex. Its squared-entry matrix
is symmetric bistochastic. The real symmetric matrices in
$\mathcal E_n$ are correlation (Gram) matrices of real unit vectors;
$\mathcal Q_n$ uses the real sign rank-one correlation matrices.

The intended parameters of O'Meara and Pereira [1] are
$$
\begin{aligned}
\lambda_n&=\max\{\alpha\in[0,1]:
 \alpha\mathcal B_n^{\mathrm{sym}}+(1-\alpha)W_n
 \subseteq\mathcal B_n^h\},\\
\rho_n&=\max\{\alpha\in[0,1]:
 \alpha\mathcal E_n+(1-\alpha)I_n
 \subseteq\mathcal Q_n\}.
\end{aligned}
$$
Conjecture 1 in Section 6 of their 2012 author manuscript [1, v2,
p. 10], corresponding to the paper published in 2013, asserts
$\lambda_n=\rho_n$ for all $n$. The correct maximization conventions
and the correct first target set follow directly from Problem 1
and Theorem 3 [1, v2, p. 3]. The Section 6 summary instead prints
"smallest" for these parameters, and prints the symmetric
bistochastic set rather than the convex hull of the H-unistochastic
matrices on the right of the first inclusion. Taken literally
these summary conventions do not agree with the problem or any
of its nontrivial values. We address the intended, nontrivial
conjecture, not those typographical errors.

Theorem 3 of [1] gives $\lambda_1=\lambda_2=1$ and
$\lambda_3=\lambda_4=2/3$. The correlation constants
$\rho_1=\rho_2=1$ and $\rho_3=\cdots=\rho_6=2/3$ are credited
there to Marshall [2]; the already known $\rho_7=2/3$ also
follows from Laurent and Varvitsiotis [4] (the remark after
Theorem 3.6). Proposition 5 of [1, v2, p. 8] addresses a
symmetric bistochastic extreme point with Katz blocks all
of the same size, at their rank-two correlation contraction
parameter $\rho_{n,2}$. Their Corollary 8 gives the general
correlation rank bound $1/r$ for rank $r$. We do not reassert
these as new results.

In contrast, our bounds on $\lambda_n$ hold for *every* symmetric
bistochastic matrix, with no restriction on its extreme-point
blocks. They stay bounded away from zero as the dimension grows.

The author manuscript [1] was read directly; the final journal
bibliography and abstract were checked against the publisher's
indexed record (the full publisher text was not accessible
directly here). A bounded exact GitHub priority search returned
archival metadata and a related sparse Schur-channel length
discussion, not a claim about the equality of these contraction
parameters. Targeted current title and abstract searches, including
the original title, H-unistochastic matrices, matching polytopes
and Grothendieck constants, did not surface an earlier same-core
result. This is not a claim of absolute priority. The note has
internal independent mathematical/source and reproducibility
checks; it has not been externally peer reviewed or accepted
by a journal.

## 2. The matching-polytope reduction

Let $\mathcal I_n$ be the convex hull of the symmetric permutation
matrices of size $n$. A symmetric permutation matrix is the matrix
of an involution of $[n]$: each transposition is an edge of a
matching in the loopless complete graph, and each unmatched
vertex is a fixed point. Since the permutation matrix is itself
a real Hermitian unitary, $\mathcal I_n\subseteq\mathcal B_n^h$.

For a symmetric bistochastic matrix $A$ define, for
$S\subseteq[n]$,
$$
b_A(S)=\sum_{i\in S}A_{ii}+\sum_{i\in S,\ j\notin S}A_{ij}.
$$
From its row sums and symmetry,
$$
2\sum_{\{i,j\}\subseteq S,\ i<j}A_{ij}=|S|-b_A(S).
$$
The off-diagonal entries $A_{ij}$, $i<j$, are nonnegative
and have incident edge sum $1-A_{ii}\le1$ at each vertex.
Edmonds' matching polytope theorem [3, p. 126, Theorem (P)]
says that a vector on the edges of a finite loopless graph
belongs to the convex hull of matching indicators if and only
if it is nonnegative, satisfies each vertex degree bound
one, and satisfies the odd-set inequalities
$$
\sum_{\{i,j\}\subseteq S,\ i<j}A_{ij}\le\frac{|S|-1}{2}
\qquad(|S|\text{ odd},\ |S|\ge3).
$$
Thus in our setting
$$
A\in\mathcal I_n\ \Longleftrightarrow\
b_A(S)\ge1\quad\text{for every odd }S.
$$
The singleton inequalities hold automatically because
$b_A(\{i\})=1$. This equivalence follows from Edmonds' theorem
on off-diagonal entries; restoring the diagonal as one minus
the off-diagonal row sum is an affine map and sends each
matching indicator to the corresponding symmetric permutation
matrix. No perfect-matching assumption is made.

In particular put $s=|S|$. The two exchangeable matrices
satisfy
$$
b_{W_n}(S)=\frac{s(n-s+1)}{n},
\qquad b_{I_n}(S)=s.
$$
Both formulas will be used to obtain positive uniform
contractions.

## 3. The even-dimensional bound

**Theorem 1.** For every even $n\ge4$,
$$
\lambda_n\ge \frac{n-2}{2(n-1)}.
$$

**Proof.** Let $M\in\mathcal B_n^{\mathrm{sym}}$ be arbitrary,
put $a=(n-2)/(2(n-1))$ and $A=aM+(1-a)W_n$.
It is enough to show $A\in\mathcal I_n$.

An odd set $S$ of size $s\ge3$ has $3\le s\le n-1$.
The function $s(n-s+1)$ is concave in $s$, so its minimum
over the displayed interval is at one of the endpoints.
Those two endpoint values are $3(n-2)$ and $2(n-1)$,
of which the latter is no greater for $n\ge4$. Thus
$$
b_A(S)\ge (1-a)b_{W_n}(S)
\ge \frac{n}{2(n-1)}\frac{2(n-1)}n=1,
$$
using entrywise nonnegativity of $M$. Singleton sets satisfy
the constraint as well. Section 2 now gives $A\in\mathcal I_n
\subseteq\mathcal B_n^h$.

In fact the bound of Theorem 1 is the exact universal contraction
constant for the *smaller* hull $\mathcal I_n$ when $n$ is even,
$n\ge4$. To see this, take $M$ to be the direct sum of one-half
the adjacency matrix of the cycle of length $n-1$ and the
$1$ by $1$ identity block. The set $S$ consisting of the cycle
vertices is odd and satisfies $b_M(S)=0$, so its odd-set
inequality forces
$$
(1-a)b_{W_n}(S)=(1-a)\frac{2(n-1)}n\ge1.
$$
This proves the matching upper bound for $\mathcal I_n$ only.
In odd dimension $n\ge3$, the smaller-hull universal contraction
constant is zero: take $M$ to be one-half the adjacency matrix
of the entire odd cycle and $S=[n]$, so $b_M(S)=0$ and
$b_{W_n}(S)=1$. The zero endpoint is feasible by Section 2.
These smaller-hull statements do not claim optimality of
either bound on $\lambda_n$.

## 4. The odd-dimensional bound

The smaller hull cannot by itself give a positive contraction
in odd dimension. The H-unistochastic hull contains another
useful exchangeable point.

**Theorem 2.** For every odd $n\ge3$,
$$
\lambda_n\ge \frac{2(n-1)}{5n}.
$$

**Proof.** Let $F_n$ be the normalized complex Fourier matrix,
with entries $n^{-1/2}\exp(2\pi i jk/n)$ for $0\le j,k<n$.
Choose a list of $n$ signs $\varepsilon_k$ having sum one
(possible since $n$ is odd). Then
$$
U=F_n\operatorname{diag}(\varepsilon_0,\ldots,\varepsilon_{n-1})F_n^*
$$
is Hermitian and unitary. Because all Fourier entries have
squared modulus $1/n$, each $U_{jj}$ is $1/n$.
Let $Q_n$ be the average of the squared-entry matrix of $U$
under all simultaneous permutation similarities of its rows
and columns. Each summand is H-unistochastic (the corresponding
unitary is obtained by the same permutation similarity of $U$),
so $Q_n\in\mathcal B_n^h$. Its diagonal is constant $1/n^2$,
and by permutation symmetry and its unit row sums its
off-diagonal entry is $(n+1)/n^2$. Equivalently,
$$
Q_n=(1+1/n)W_n-I_n/n.
$$
This use of a permutation average is finite and exact; it does
not assume the existence of a real Hadamard matrix.

For an arbitrary $M\in\mathcal B_n^{\mathrm{sym}}$ form
$$
C=\frac{2(n-1)}{3n}M+\frac13 W_n+\frac{2}{3n}I_n.
$$
The coefficients are nonnegative and sum to one. Hence $C$ is
symmetric bistochastic. For an odd set $S$ with $3\le s\le n$,
its latter two summands give
$$
b_C(S)\ \ge\ \frac{s(n-s+1)}{3n}+\frac{2s}{3n}
=\frac{s(n-s+3)}{3n}\ge1.
$$
For the last inequality, subtracting $3n$ from the numerator
gives the nonnegative product $(s-3)(n-s)$. Singletons again
give equality automatically. Section 2 yields
$C\in\mathcal I_n\subseteq\mathcal B_n^h$.

Finally the exact convex combination
$$
\begin{aligned}
\frac25 Q_n+\frac35 C
&= \frac{2(n-1)}{5n}M
 +\left(\frac35+\frac{2}{5n}\right)W_n\\
&=\frac{2(n-1)}{5n}M+
 \left(1-\frac{2(n-1)}{5n}\right)W_n
\end{aligned}
$$
belongs to $\mathcal B_n^h$. As $M$ was arbitrary, this proves
Theorem 2.

## 5. Separation from the real correlation parameter

The known order of magnitude of $\rho_n$ supplies the
other side of the comparison. For completeness we give the
precise identification with the real graph-theoretic
Grothendieck constant. For the loopless complete graph $K_n$,
write $\pi$ for projection onto one coordinate for each
unordered off-diagonal pair $i<j$; write
$$E=\pi(\mathcal E_n),\qquad P=\pi(\mathcal Q_n).$$
Because all diagonal entries are one, membership in either
original matrix set is determined by its projected coordinates.
In particular $\rho\mathcal E_n+(1-\rho)I_n\subseteq\mathcal Q_n$
is equivalent to $\rho E\subseteq P$. For $n\ge2$,
the cut polytope $P$ contains the origin in its interior:
the equal-weight average of the sign products is zero, and
for a nonzero edge coefficient vector $w$ the quadratic form
$\sum_{i<j}w_{ij}s_i s_j$ is not identically zero, by
orthogonality of the distinct sign monomials under the
uniform sign measure. Its mean is zero, so it takes both
positive and negative values. This also shows all nonzero
support denominators below are positive.

By support-function comparison, or equivalently
Laurent–Varvitsiotis [4, Lemma 2.1],
$$
\begin{aligned}
\rho_n&=\frac1{\kappa(K_n)},\\
\kappa(K_n)&=\sup_{w\ne0}
\frac{\displaystyle\max_{v_1,\ldots,v_n\in S^{n-1}}
  \sum_{i<j}w_{ij}\langle v_i,v_j\rangle}
{\displaystyle\max_{s_1,\ldots,s_n\in\{-1,1\}}
  \sum_{i<j}w_{ij}s_i s_j}.
\end{aligned}
$$
Here $S^{n-1}\subseteq\mathbb R^n$, and the Gram representation
is equivalent to the real elliptope. This is the **one-sided**
Grothendieck constant for the loopless complete graph, not
the classical real bipartite Grothendieck constant and not
the absolute-value or positive-semidefinite-only versions.

Alon, K. Makarychev, Y. Makarychev and Naor [5, Definition 2.1,
Theorem 4.2 and the upper estimate in Section 3] proved
$\kappa(K_n)=\Theta(\log n)$. Consequently
$\rho_n=\Theta(1/\log n)$ and in particular $\rho_n\to0$.
This is established earlier work, not a novelty of our note.

**Corollary.** O'Meara–Pereira Conjecture 1 is false.
Indeed, the even lower bounds of Theorem 1 tend to $1/2$,
and the odd lower bounds of Theorem 2 tend to $2/5$.
Therefore
$$
\liminf_{n\to\infty}\lambda_n\ge\frac25,
\qquad
\lim_{n\to\infty}\rho_n=0.
$$
For every sufficiently large $n$ the inequality
$\lambda_n>\rho_n$ holds, not merely for an infinite
subsequence. Neither exact general value of $\lambda_n$
nor the smallest counterexample dimension is claimed.

## 6. An explicit, nonoptimized cutoff

For an optional numerical dimension bound we give a short
quantitative adaptation of the earlier net and replication
method in Alon et al. [5, Section 4]. This is included only
to make the strict separation dimension explicit, not as a
new Grothendieck theorem independent of the earlier work.

**Lemma.** For $n\ge100\cdot3^{32}$, one has $\rho_n<3/10$.

Choose a finite maximal $1$-separated set $X$ on the real
unit sphere $S^{15}\subseteq\mathbb R^{16}$, with
distinct elements at Euclidean distance greater than one.
A greedy construction terminates: the open radius-$1/2$
balls centered on its points are disjoint and lie in the
ball of radius $3/2$ around the origin. Comparing volumes
gives $H:=|X|\le3^{16}$. Maximality implies that every
unit vector is within distance one of an element of $X$,
so for every unit $y$ there is an $x\in X$ with
$\langle x,y\rangle\ge1/2$.

Set $k=100\cdot3^{16}$ and $N_0=Hk$.
Take the Gram matrix of $N_0$ unit vectors obtained by
making $k$ labeled copies of every $x\in X$. If $n>N_0$,
adjoin extra orthogonal unit vectors to obtain a correlation
matrix of size $n$ (there is no rank limitation). Suppose
$\rho=\rho_n\ge3/10$. By the definition of $\rho_n$,
the contracted Gram matrix lies in $\mathcal Q_n$, so
it is realized by a finite probability distribution of signs.
Restrict this distribution to the $N_0$ labeled copies.
Realize its finitely many outcomes on a probability interval
$[0,1]$ with Lebesgue measure; write their sign functions
as $\sigma_{x,i}(t)$ for $x\in X$ and $1\le i\le k$.
Define the real functions
$$
f_x=\frac{1}{k\sqrt\rho}\sum_{i=1}^k\sigma_{x,i}
\quad\text{in }L^2[0,1].
$$
For distinct $x,y$ every sign-coordinate pair has expectation
$\rho\langle x,y\rangle$. For each $x$, the off-diagonal pairs
of distinct copies of $x$ have expectation $\rho$ and
the $k$ diagonal pairs have expectation one. Therefore
$$
\langle f_x,f_y\rangle=
\begin{cases}
\langle x,y\rangle,&x\ne y,\\
1+\epsilon,&x=y,
\end{cases}
\qquad
\epsilon=\frac{1/\rho-1}{k}\in[0,7/(3k)].
$$
Pointwise $|f_x|\le1/\sqrt\rho\le\sqrt{10/3}$.

Let $u_x=x\oplus\sqrt\epsilon\,e_x$ in
$\mathbb R^{16}\oplus\mathbb R^H$, where $e_x$ are its second
summand's standard basis vectors. Their Gram matrix is
exactly the above Gram matrix of $f_x$. Equality of the Gram
matrices defines a linear isometry of the span of the $u_x$
onto the span of the $f_x$, since all linear relations have
the same squared norm on the two sides. Extend it to a linear
isometry from the whole finite-dimensional ambient space into
the infinite-dimensional real $L^2[0,1]$ by choosing additional
orthonormal functions in the complementary subspace.
Write $T$ for its restriction to the first summand
$\mathbb R^{16}$. Then, for all $x\in X$,
$$
\|f_x-Tx\|_2^2=\epsilon.
$$

The sixteen coordinate functions $\psi_j=T(e_j)$ are
orthonormal. Choose measurable versions and put
$g(t)=(\psi_1(t),\ldots,\psi_{16}(t))$. Since $X$ is finite,
all identities $Tx(t)=\langle x,g(t)\rangle$ hold simultaneously
almost everywhere. By the net property, also when $g(t)=0$,
$$
\max_{x\in X}|Tx(t)|\ge\tfrac12\|g(t)\|,
\qquad
\left\|\max_{x\in X}|Tx|\right\|_2\ge\tfrac12\sqrt{16}=2.
$$
On the other hand the triangle inequality, the pointwise
bound on $f_x$, and the elementary bound of a maximum of
squares by their sum give
$$
\begin{aligned}
\left\|\max_{x\in X}|Tx|\right\|_2
&\le \left\|\max_{x\in X}|f_x|\right\|_2
 +\left\|\max_{x\in X}|Tx-f_x|\right\|_2\\
&\le \sqrt{10/3}+\sqrt{\sum_{x\in X}\|Tx-f_x\|_2^2}\\
&\le \sqrt{10/3}+\sqrt{7/300}\\
&< 11/6+1/6=2.
\end{aligned}
$$
The penultimate bound uses $H/k\le1/100$.
The strict last line follows by squaring the two respective
positive bounds. This is a contradiction and proves the lemma.

For even $n\ge4$ and odd $n\ge5$ our lower bounds exceed
$3/10$. Thus the lemma gives the explicit statement
$$
\lambda_n>\rho_n
\qquad\text{for every integer }n\ge
100\cdot3^{32}=185302018885184100.
$$
This coarse cutoff is a proof bound only, not an estimate of
the first dimension where equality fails. The earlier exact
small-dimensional values are unaffected. In particular the
argument does not require constructing or storing a matrix
of this enormous order.

## 7. Reproducibility

The following standalone Python program uses only exact integer
and rational arithmetic. It checks the scalar odd-set inequalities
for both parity formulas, the precise mixing coefficients,
the exchangeable Fourier average's diagonal and off-diagonal
identities, and a finite set of illustrative Katz extreme-point
types (all allowed size partitions for $3\le n\le10$). For these
representatives it checks every actual odd subset, and the matching
upper witnesses in the even case. The cutoff arithmetic is also
checked exactly; the argument in Section 6 is analytical, not a
finite search at that dimension. The theorem relies on the
published matching-polytope result and the analytic proofs above,
not extrapolation from the finite checks. The identical source
is in `verify.py` and its captured output is in
`verification.txt`.

```python
#!/usr/bin/env python3
"""Exact arithmetic checks supporting the OP contraction proof."""

from fractions import Fraction as F
from itertools import combinations
from math import comb


def even_alpha(n):
    return F(n - 2, 2 * (n - 1))


def odd_alpha(n):
    return F(2 * (n - 1), 5 * n)


def loop_cross(A, S):
    n = len(A)
    S = set(S)
    return sum(A[i][i] for i in S) + sum(
        A[i][j] for i in S for j in range(n) if j not in S)


def stochastic(A):
    return (all(v >= 0 for row in A for v in row)
            and all(sum(row) == 1 for row in A)
            and all(A[i][j] == A[j][i]
                    for i in range(len(A)) for j in range(len(A))))


def diagonal(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def uniform(n):
    return [[F(1, n)] * n for _ in range(n)]


def linear(*terms):
    n = len(terms[0][1])
    return [[sum(c * A[i][j] for c, A in terms)
             for j in range(n)] for i in range(n)]


def katz(parts):
    """One representative of each specified Katz block type."""
    n = sum(parts)
    M = [[F(0) for _ in range(n)] for _ in range(n)]
    base = 0
    for m in parts:
        if m == 1:
            M[base][base] = F(1)
        elif m == 2:
            M[base][base + 1] = M[base + 1][base] = F(1)
        else:
            assert m >= 3 and m % 2
            for i in range(m):
                j = (i + 1) % m
                M[base + i][base + j] = F(1, 2)
                M[base + j][base + i] = F(1, 2)
        base += m
    assert stochastic(M)
    return M


def partitions(n, low=1):
    if n == 0:
        yield ()
    else:
        for m in range(low, n + 1):
            if m <= 2 or m % 2:
                for tail in partitions(n - m, m):
                    yield (m,) + tail


def check_all_sizes():
    ne = no = tests = 0
    for n in range(3, 129):
        if n % 2 == 0:
            ne += 1
            a = even_alpha(n)
            for s in range(3, n, 2):
                assert F(s * (n - s + 1), n) >= F(2 * (n - 1), n)
                assert (1 - a) * F(s * (n - s + 1), n) >= 1
                tests += 1
            assert (1 - a) * F(2 * (n - 1), n) == 1
        else:
            no += 1
            a = odd_alpha(n)
            # Exact coefficients of the M,W,I decomposition.
            assert F(3, 5) * F(2 * (n - 1), 3 * n) == a
            assert F(2, 5) * (1 + F(1, n)) + F(1, 5) == 1 - a
            assert -F(2, 5 * n) + F(3, 5) * F(2, 3 * n) == 0
            # A sign list of odd length with trace one exists.
            plus, minus = (n + 1) // 2, (n - 1) // 2
            assert plus + minus == n and plus - minus == 1
            # Diagonal and off-diagonal of the conjugation average Q.
            d, o = F(1, n * n), F(n + 1, n * n)
            assert d + (n - 1) * o == 1
            assert d == (1 + F(1, n)) / n - F(1, n)
            assert o == (1 + F(1, n)) / n
            for s in range(3, n + 1, 2):
                assert F(s * (n - s + 3), 3 * n) >= 1
                assert s * (n - s + 3) - 3 * n == (s - 3) * (n - s)
                tests += 1
    print(f"size inequalities n=3..128: even {ne}, odd {no}, tests {tests}")


def check_katz():
    count = checks = 0
    for n in range(3, 11):
        W, I = uniform(n), diagonal(n)
        types = list(partitions(n))
        for parts in types:
            M = katz(parts)
            if n % 2 == 0:
                a = even_alpha(n)
                A = linear((a, M), (1 - a, W))
                R = A
            else:
                a = odd_alpha(n)
                A = linear((a, M), (1 - a, W))
                Q = linear((1 + F(1, n), W), (-F(1, n), I))
                assert stochastic(Q)
                R = linear((F(2 * (n - 1), 3 * n), M),
                           (F(1, 3), W), (F(2, 3 * n), I))
                assert A == linear((F(2, 5), Q), (F(3, 5), R))
            assert stochastic(R)
            for s in range(1, n + 1, 2):
                for S in combinations(range(n), s):
                    assert loop_cross(R, S) >= 1
                    checks += 1
            count += 1
        print(f"Katz types n={n}: {len(types)}, "
              f"odd subsets per type={2 ** (n - 1)}")
        if n % 2 == 0:
            M = katz((n - 1, 1))
            S = tuple(range(n - 1))
            assert loop_cross(M, S) == 0
            assert loop_cross(W, S) == F(2 * (n - 1), n)
            a = even_alpha(n)
            assert loop_cross(linear((a, M), (1 - a, W)), S) == 1
            b = (1 + a) / 2
            assert loop_cross(linear((b, M), (1 - b, W)), S) < 1
    print(f"Katz representatives={count}, actual odd-set checks={checks}")
    print("even smaller-hull upper witnesses verified at n=4,6,8,10")


def cutoff_arithmetic():
    N = 100 * 3 ** 32
    Hmax = 3 ** 16
    k = 100 * Hmax
    assert Hmax * k == N
    assert F(7, 3 * k) * Hmax == F(7, 300)
    assert F(10, 3) < F(11, 6) ** 2
    assert F(7, 300) < F(1, 6) ** 2
    assert even_alpha(4) > F(3, 10)
    assert odd_alpha(5) > F(3, 10)
    assert even_alpha(N) > F(3, 10)
    assert odd_alpha(N + 1) > F(3, 10)
    print(f"explicit cutoff N={N}, net cap={Hmax}, replicas={k}")
    print("strict squared inequalities: 10/3<121/36 and 7/300<1/36")


def main():
    check_all_sizes()
    check_katz()
    cutoff_arithmetic()
    print("PASS: exact rational checks for both parities and cutoff constants")


if __name__ == "__main__":
    main()
```


## References

[1] C. O'Meara and R. Pereira, *Self-dual maps and symmetric
bistochastic matrices*, Linear and Multilinear Algebra **61**(1)
(2013), 23–34, DOI:
[10.1080/03081087.2012.661427](https://doi.org/10.1080/03081087.2012.661427).
Author manuscript [arXiv:1210.2579v2](https://arxiv.org/pdf/1210.2579v2),
13 November 2012; Section 1 (definitions and Katz theorem),
Problem 1 and Theorem 3, Corollary 8 and Proposition 5,
Section 6 Conjecture 1.

[2] M. Marshall, *Error Estimates in the Optimization of Degree
Two Polynomials on a Discrete Hypercube*, SIAM Journal on
Optimization **16**(1) (2005), 297–309,
DOI: [10.1137/030602228](https://doi.org/10.1137/030602228).
Earlier correlation-parameter results cited in [1].

[3] J. Edmonds, *Maximum Matching and a Polyhedron With
0,1-Vertices*, Journal of Research of the National Bureau
of Standards, Section B **69B**(1–2) (1965), 125–130,
DOI: [10.6028/JRES.069B.013](https://doi.org/10.6028/JRES.069B.013).
[Author paper, NIST](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn1-2p125_A1b.pdf),
p. 126, inequalities (1)–(3) and Theorem (P).

[4] M. Laurent and A. Varvitsiotis, *Computing the Grothendieck
constant of some graph classes*, Operations Research Letters
**39**(6) (2011), 452–456,
DOI: [10.1016/j.orl.2011.09.003](https://doi.org/10.1016/j.orl.2011.09.003).
[Author manuscript](https://homepages.cwi.nl/~monique/files/grothendieck_journal.pdf),
Lemma 2.1 (p. 2), remark after Theorem 3.6 (p. 4).

[5] N. Alon, K. Makarychev, Y. Makarychev and A. Naor,
*Quadratic forms on graphs*, Inventiones Mathematicae
**163**(3) (2006), 499–522,
DOI: [10.1007/s00222-005-0465-9](https://doi.org/10.1007/s00222-005-0465-9).
[Author manuscript at IAS](https://www.ias.edu/sites/default/files/math/csdm/04-05/nalon_quadratic_forms_on_graphs.pdf),
Definition 2.1, Section 3 and Theorem 4.2; original net
and replication method in Section 4.
