---
title: "Counterexamples in every order at least five to the Lew--Nevo--Peled--Raz stiffness-sum conjecture"
date: "2027-01-02"
---

**Research note.** We give an explicit infinite family refuting
Conjecture 5.3 of Lew--Nevo--Peled--Raz, *Israel Journal of Mathematics*
256 (2023), 479--511. For each integer $n\geq 5$ the example has $n$
affinely independent points, hence may be realized in dimension $n-1$.
Its squared distances are rational, and the strict inequality is certified
by exact arithmetic and a proved quadratic perturbation estimate.
No numerical eigenvalue approximation is used in the proof.
The note has independent internal mathematical and reproducibility reviews,
not external peer review.

## 1. Statement and context

Let $p_1,\ldots,p_n\in\mathbb R^d$ be distinct. With $e_i$ denoting
the $i$th coordinate vector of $\mathbb R^n$, put
$$
r_{ij}=(e_i-e_j)\otimes\frac{p_i-p_j}{\|p_i-p_j\|},
\qquad 1\leq i<j\leq n.
$$
These are the columns of the normalized rigidity matrix $R$ of the
complete graph. Its stiffness matrix is $L=RR^T$.
Write $S_n(L)$ for the sum of its $n$ largest eigenvalues, counting
multiplicities, including zeros when necessary. The authors' preprint
[1, p. 28, Conjecture 5.3] proposes
$$
S_n(L)\geq \frac{n(n+1)}2
$$
for injective $p:[n]\to\mathbb R^d$. We address its substantive range
$n\geq3$; the small cases $n=1,2$ are not used. The original lower bound
[1, Lemma 5.1, p. 25] is $n^2/3+n$.
The largest eigenvalue equals $n$ [1, Lemma 4.1; 2, Lemma 4.3].
For points on a sphere with center at their centroid, [1, Proposition 4.2]
already gives at least $n-1$ eigenvalues equal to $n/2$, so the conjectured
sum bound holds on that class. Wang--Lu [3] subsequently settle the
second-largest-eigenvalue part of the distinct centered-sphere Conjecture
4.3 and disprove its exact multiplicity assertion.

For clarity, the new examples are not small-order exceptions, repeated
points, unnormalized rigidity matrices, or a claim about the optimized
minimum nontrivial eigenvalue $a_d(K_n)$. They disprove the proposed
inequality for individual injective configurations in every order
$n\geq5$.

**Theorem 1.** For every integer $n\geq5$ let
$$
k=n-2,\qquad q=\binom n2,\qquad
\delta_n=\frac{(k-2)(k-1)}{6k(k+1)(3k+2)},\qquad
C_n=\frac{nq}{4}+\frac{q^2}{2(n-2)},
\qquad t_n=\frac{\delta_n}{2C_n}.
$$
Take $s_1=s_2=1$ and $s_i=2$ for $3\leq i\leq n$. The
squared-distance prescription
$$
d_{ij}=s_i+s_j+t_n\,\mathbf 1_{\{i,j\}=\{1,3\}}
\quad (i\ne j)
$$
is realizable by $n$ affinely independent points in $\mathbb R^{n-1}$,
and their normalized stiffness matrix satisfies
$$
S_n(L)\leq \frac{n(n+1)}2-\frac{\delta_n t_n}{2}
<\frac{n(n+1)}2.
$$

The proof follows. We first identify a family where equality holds and
then perturb one squared distance across the two types of vertices.

## 2. Exact realization and the lower stiffness matrix

For a general parameter $t\in[0,1/10]$ use
$$
p_1=e_1,\qquad p_2=e_2,\qquad
p_3=-\frac t2 e_1+\sqrt{2-\frac{t^2}{4}}\,e_3,
\qquad p_i=\sqrt2\,e_i\quad(4\leq i\leq n)
$$
in $\mathbb R^n$. Their squared norms are $s_i$, and the only nonzero
inner product of two distinct points is $p_1^Tp_3=-t/2$.
Consequently their squared distances are exactly the prescription in
Theorem 1 with $t$ in place of $t_n$. They are linearly independent:
the coefficient of $e_3$ in $p_3$ is positive, and all other vectors
are nonzero multiples of distinct coordinate vectors.
In particular the points are affinely independent. Translating to
their affine span and choosing orthonormal coordinates realizes the
same configuration in $\mathbb R^{n-1}$. Its lower stiffness matrix
depends only on the distances, so this change of realization preserves
the nonzero eigenvalues.

Let $\mathcal E=\binom{[n]}2$. The lower stiffness matrix
$M(t)=R^TR$ has size $q\times q$. It has the same nonzero eigenvalues
as $L$, with the same multiplicities. Since both sizes are at least
$n$ in our setting, their sums of the $n$ largest eigenvalues agree.
In edge coordinates the formula from [1, Lemma 2.1] is
$$
M_{ef}(t)=
\begin{cases}
2,&e=f,\\
\displaystyle\frac{d_e(t)+d_f(t)-d_g(t)}
 {2\sqrt{d_e(t)d_f(t)}},&
 |e\cap f|=1,\quad g=e\mathbin{\triangle}f,\\
0,&e\cap f=\varnothing.
\end{cases}
$$
Here $d_{\{i,j\}}(t)=\|p_i-p_j\|^2$ denotes a squared distance.
For the middle case the expression is the cosine of the angle at the
common endpoint. This follows also directly by taking the inner
product of the two columns of $R$. The sign is independent of
how the unordered edge is written, since reversing an edge reverses
both factors of its column.

Let $B$ be the unsigned $q\times n$ vertex-edge incidence matrix,
$B_{ei}=\mathbf 1_{i\in e}$. Put
$$
D(t)=\operatorname{diag}(d_e(t):e\in\mathcal E),\qquad
A=\operatorname{diag}(s_1,\ldots,s_n),\qquad
W(t)=D(t)^{-1/2}B.
$$
In the additive case $t=0$, the cosine formula gives the identity
$$
M(0)=I_q+W(0)AW(0)^T.
$$
Indeed, the second term has diagonal entry
$(s_i+s_j)/d_{ij}(0)=1$, adjacent-edge entry
$s_i/\sqrt{d_{ij}(0)d_{i\ell}(0)}$ at common vertex $i$, and
zero disjoint-edge entries. This identity also holds for any
prescription $d_{ij}=s_i+s_j>0$ with all $s_i\geq0$ realized by
distinct Euclidean points. In that case the added matrix is positive
semidefinite, has rank at most $n$ and trace $q$.
For $q\geq n$, the top $n$ eigenvalues of $M(0)$ therefore sum to
$n+q=n(n+1)/2$. This elementary equality family is the starting
point of the perturbation, not a claim that every configuration is
additive.

For our strictly positive $s_i$, $W(0)$ has full column rank:
$B^TB=(n-2)I_n+J_n$, where $J_n$ has every entry equal to one.
Write
$$
H=W(0)^TW(0)=B^TD(0)^{-1}B,\qquad
P=W(0)H^{-1}W(0)^T.
$$
Then $P$ is the orthogonal projector onto the top $n$ eigenvectors
of $M(0)$ in the sense of their entire invariant subspace. The
eigenvalues on its orthogonal complement are all $1$.
There is a uniform positive separation from this complement:
as $d_e(0)\leq4$ and $A\succeq I_n$,
$$
H\succeq \frac{(n-2)I_n+J_n}{4},\qquad
\lambda_{\min}(A^{1/2}HA^{1/2})\geq\frac{n-2}{4}.
$$
The nonzero eigenvalues of $W(0)AW(0)^T$ equal those of
$A^{1/2}HA^{1/2}$. Thus a valid spectral gap across the top $n$
subspace is $\gamma=(n-2)/4$. Also
$\operatorname{tr}(PM(0))=n+q$.

## 3. Exact first-order change

Let $e_*=\{1,3\}$ and $\eta_e=\mathbf 1_{e=e_*}$.
Define the symmetric constant $q\times q$ matrix $T$ by
$$
T_{ef}=
\begin{cases}
\eta_e,&e=f,\\
(\eta_e+\eta_f-\eta_{e\triangle f})/2,&|e\cap f|=1,\\
0,&e\cap f=\varnothing.
\end{cases}
$$
The cosine formula gives the exact decomposition
$$
M(t)=I_q+W(t)AW(t)^T+
t D(t)^{-1/2}T D(t)^{-1/2}.
$$
For a diagonal entry the last term supplies
$t\eta_e/d_e(t)$, making the whole entry equal to $2$.
For adjacent edges it supplies precisely the three varied distances
in the cosine law. Disjoint-edge entries are zero throughout.

Differentiating the middle term at zero gives
$W'(0)AW(0)^T+W(0)AW'(0)^T$. Because $PW(0)=W(0)$, its trace
against $P$ equals its ordinary trace, by cyclic invariance of
the trace. The ordinary trace of the middle term is
$$
\sum_{e=\{i,j\}}\frac{s_i+s_j}{d_e(t)}
=q-1+\frac{3}{3+t}.
$$
Its derivative at zero is $-1/3$. For the last term the
derivative at zero is $D(0)^{-1/2}T D(0)^{-1/2}$. Thus, writing
$N=BH^{-1}B^T$, we have
$$
\operatorname{tr}(PM'(0))=
-\frac13+\sum_{e,f\in\mathcal E}
\frac{T_{ef}N_{ef}}{d_e(0)d_f(0)}.
\tag{1}
$$

We now compute this trace exactly in terms of $k=n-2$.

### 3.1 The inverse incidence matrix

Split the vertices into the two small vertices $1,2$ and the $k$
large vertices $3,\ldots,n$. The entries of $H$ are as follows:
small diagonal $1/2+k/3$, small off-diagonal $1/2$;
large diagonal $2/3+(k-1)/4$, large off-diagonal $1/4$;
and mixed entry $1/3$. This is immediate from the unsigned
incidence formula for $H$.

On the subspace of small-coordinate contrasts, $H$ acts as $k/3$,
and on large-coordinate contrasts it acts as $(3k+2)/12$.
On vectors constant on each group its matrix in the two constants
is
$$
Q=\begin{pmatrix}
1+k/3&k/3\\
2/3&(3k+1)/6
\end{pmatrix},\qquad
Q^{-1}=\frac{1}{(k+1)^2}
\begin{pmatrix}3k+1&-2k\\-4&2(k+3)\end{pmatrix}.
$$
A contrast is a vector whose coordinates in the relevant group sum
to zero, with zero coordinates in the other group.
Every vector decomposes uniquely as the two group means plus
these contrasts. Inverting the three actions gives the five
entry values of $H^{-1}$:
$$
\begin{aligned}
a_d&=\frac{6k^2+7k+3}{2k(k+1)^2},
& a_o&=-\frac{5k+3}{2k(k+1)^2},\\
b_d&=\frac{2(6k^2+9k+5)}{(k+1)^2(3k+2)},
& b_o&=-\frac{2(3k+1)}{(k+1)^2(3k+2)},\\
c&=-\frac{2}{(k+1)^2}.
\end{aligned}
\tag{2}
$$
Here $a_d,a_o$ are the small diagonal and off-diagonal entries,
$b_d,b_o$ are the corresponding large entries, and $c$ is the mixed
entry. For example, the mixed entry is $(Q^{-1})_{12}/k$;
the small diagonal is $3/(2k)+(Q^{-1})_{11}/2$ and
the small off-diagonal is $-3/(2k)+(Q^{-1})_{11}/2$.
The large diagonal and off-diagonal are respectively
$(1-1/k)12/(3k+2)+(Q^{-1})_{22}/k$ and
$-12/(k(3k+2))+(Q^{-1})_{22}/k$.
These expressions simplify to (2).

### 3.2 Cancellation of the affected edge pairs

Put $a=1$ and $b=3$, so $e_*=ab$ is a mixed edge with
$d_{ab}(0)=3$. We use $ij$ as shorthand for $\{i,j\}$.
The sum in (1) has its diagonal term at $ab$ and, for every
vertex $w\notin\{a,b\}$, the following three unordered pairs:
$(ab,aw)$ with coefficient $1/2$, $(ab,bw)$ with coefficient
$1/2$, and $(aw,bw)$ with coefficient $-1/2$.
Each unordered off-diagonal pair occurs twice in the ordered sum.
No other entry of $T$ is nonzero. Consequently the sum in (1)
is exactly
$$
\frac{N_{ab,ab}}{9}
+\sum_{w\notin\{a,b\}}
\left(
\frac{N_{ab,aw}}{3d_{aw}(0)}
+\frac{N_{ab,bw}}{3d_{bw}(0)}
-\frac{N_{aw,bw}}{d_{aw}(0)d_{bw}(0)}
\right).
\tag{3}
$$
For any two edges $e,f$ we have
$N_{ef}=\sum_{i\in e,j\in f}(H^{-1})_{ij}$.

First, the diagonal term in (3) is
$(a_d+2c+b_d)/9$.
If $w$ is the one additional small vertex, $d_{aw}(0)=2$ and
$d_{bw}(0)=3$. In (3) the first and third terms cancel:
their numerators both equal $a_d+a_o+2c$.
The second term is $(a_o+2c+b_d)/9$.
If $w$ is any of the $k-1$ additional large vertices,
$d_{aw}(0)=3$ and $d_{bw}(0)=4$. Now the second and third terms
cancel, with the common numerator $b_d+b_o+2c$.
The first term is $(a_d+2c+b_o)/9$.
Combining all terms of (3) gives
$$
\operatorname{tr}(PM'(0))=
-\frac13+
\frac{k a_d+a_o+2b_d+(k-1)b_o+2(k+1)c}{9}.
$$
Substitution from (2) simplifies this to
$$
\boxed{\displaystyle
\operatorname{tr}(PM'(0))=
-\frac{(k-2)(k-1)}{6k(k+1)(3k+2)}=-\delta_n<0.}
\tag{4}
$$
For a direct check of the simplification, use the common denominator
$D_*=2k(k+1)^2(3k+2)$ for the five entries in (2).
The respective numerators are
$$
\begin{gathered}
(6k^2+7k+3)(3k+2),\quad -(5k+3)(3k+2),\\
4k(6k^2+9k+5),\quad -4k(3k+1),\quad -4k(3k+2).
\end{gathered}
$$
The linear combination of these numerators with weights
$k,1,2,k-1,2(k+1)$, minus $3D_*$, is
$-3(k+1)(k-1)(k-2)$. Dividing by $9D_*$ yields (4);
the accompanying verifier independently checks this polynomial identity.

## 4. A finite perturbation with a certified strict inequality

We use the Ky Fan variational characterization [4]:
the sum of the $n$ largest eigenvalues of a real symmetric
matrix equals the maximum of its trace against an orthogonal projector
of rank $n$. The following short estimate makes the perturbation
rigorous without any eigenvalue computation.

Let $E(t)=M(t)-M(0)$. For any rank-$n$ orthogonal projector $U$, set
$z=\operatorname{tr}((I_q-P)U)$. Since $P$ and $U$ have the same
rank, $z=\operatorname{tr}(P(I_q-U))\geq0$.
The spectral separation from Section 2 implies
$$
\operatorname{tr}((U-P)M(0))\leq-\gamma z.
$$
To see this, diagonalize $M(0)$ in a basis respecting $P$.
The sum of the lost diagonal weights on the top subspace is $z$,
each with eigenvalue at least $1+\gamma$, while the sum of the
gained weights on its complement is $z$, each with eigenvalue $1$.
All weights lie between zero and one.
Also $\|U-P\|_F^2=2z$, using $P^2=P$ and $U^2=U$.
Here $\|\cdot\|_F$ denotes the Frobenius norm.
The trace Cauchy--Schwarz inequality therefore gives
$$
\begin{aligned}
\operatorname{tr}(UM(t))
&\leq \operatorname{tr}(PM(0))
   +\operatorname{tr}(PE(t))
   -\gamma z+\sqrt{2z}\,\|E(t)\|_F\\
&\leq n+q+\operatorname{tr}(PE(t))
   +\frac{\|E(t)\|_F^2}{2\gamma}.
\end{aligned}
$$
The second inequality follows by maximizing the quadratic in
$\sqrt z\geq0$. Maximizing over $U$ yields
$$
S_n(M(t))\leq n+q+\operatorname{tr}(PE(t))
+\frac{\|E(t)\|_F^2}{2\gamma}.
\tag{5}
$$
The projector $P$ itself also supplies a lower bound with no
last term, so the first-order trace in (4) is indeed the
right derivative of this top-eigenvalue sum at zero.

### 4.1 Entrywise derivative bounds

All squared distances throughout $0\leq t\leq1/10$ are at
least $2$. The diagonal and disjoint-edge entries of $M(t)$ are
constant. For adjacent edges, write the relevant entry as
$$
f(t)=\frac{N_0(t)}{2\sqrt{d_e(t)d_f(t)}},
$$
where $N_0(t)=d_e(t)+d_f(t)-d_{e\triangle f}(t)$.
Since the three edges are distinct and only one squared distance
varies, $N_0$ is affine with $|N_0'|\leq1$. The matrix entry
is a cosine, so $|f(t)|\leq1$.
If neither denominator distance varies, the first derivative has
magnitude at most $1/4$ and the second derivative is zero.
If one varies, say $d_e(t)$, then $d_e'=1$, $d_f'=0$, and
$$
f'=\frac{N_0'}{2\sqrt{d_e d_f}}-\frac{f}{2d_e},
\qquad
f''=-\frac{N_0'}{2d_e\sqrt{d_e d_f}}+\frac{3f}{4d_e^2}.
$$
The same formula with the roles interchanged covers the other
denominator. These formulas give $|f'|\leq1/2$ and
$|f''|\leq1/8+3/16<1/2$ uniformly.

Applying these entrywise bounds to the $q\times q$ matrix, the
fundamental theorem of calculus and the integral Taylor remainder
give
$$
\|E(t)\|_F\leq\frac{qt}{2},\qquad
\|E(t)-tM'(0)\|_F\leq\frac{qt^2}{4}.
$$
The Frobenius norm of $P$ is $\sqrt n$. Using (4),
$$
\operatorname{tr}(PE(t))
\leq-\delta_n t+\frac{\sqrt n\,q t^2}{4}
\leq-\delta_n t+\frac{nqt^2}{4}.
$$
With $\gamma=(n-2)/4$ in (5), this proves the fully explicit
bound
$$
S_n(M(t))\leq n+q-\delta_n t+C_n t^2
\quad (0\leq t\leq1/10).
\tag{6}
$$
There is no approximation in (6).

### 4.2 The parameter and conclusion

For $k\geq3$, the number $\delta_n$ is strictly positive and
less than $1/(6(3k+2))\leq1/66$. Also $C_n\geq nq/4\geq25/2$.
It follows that $t_n=\delta_n/(2C_n)$ belongs to $(0,1/10)$.
Substituting this parameter in (6) gives
$$
S_n(L)=S_n(M(t_n))\leq n+q-\frac{\delta_n t_n}{2}
<n+q=\frac{n(n+1)}2.
$$
All squared distances are rational and the configuration is
affinely independent by Section 2. This proves Theorem 1.

For instance, $n=5$ gives $\delta_5=1/396$,
$C_5=175/6$ and $t_5=1/23100$. One can also choose
$t=1/100000$ in this order: the right side of (6) is
$15-t/396+(175/6)t^2<15$.
The example consists of five points spanning an affine
four-dimensional space. For every fixed $n\geq5$, (6)
actually yields the same strict inequality throughout
$0<t\leq t_n$.

## 5. Scope and reproducibility

The LP-free, finite-dimensional argument resolves the proposed
universal lower bound negatively. It does not identify the
optimal general value of $S_n(L)$, nor does it assert a result for
all configurations of a fixed ambient dimension as $n$ grows.
The original Lemma 5.1 lower estimate is not contradicted.
The centered-sphere results in [1, 3], the separate repeated-point
blow-up conjecture (subsequent work [5]), and the optimized
$d$-dimensional algebraic connectivity questions (for example [6])
are distinct. In the planar case the old largest eigenvalue and
rank bound already immediately give the proposed inequality:
for a full planar affine span the remaining eigenvalues have
sum $n(n-2)$ and at most $2n-4$ nonzero entries after the largest
one, so the largest $n-1$ of them have average at least $n/2$
when $n\geq3$. The collinear case is the complete-graph Laplacian
up to zero eigenvalues. Neither case is the basis of the result
here.

Our bounded searches of the original and related literature and
public GitHub metadata did not identify an earlier claim of the
same counterexamples or a disproof of this precise conjecture.
This is not an assertion of absolute priority.

The following standard-library Python verifier is supplied as
`verify.py`. It checks the polynomial identity, independently
inverts the incidence Gram matrix and sums the full first-order
trace at several orders, and checks the rational parameter
inequalities over an illustrating finite range. The proof of the
all-order claim is the preceding argument, not a finite sample.

```python
"""Exact arithmetic checks for the stiffness counterexample family.

No numerical eigensolver or third-party package is used. The proof gives
the all-n estimates; the finite matrix checks independently replay them.
"""
from fractions import Fraction as F
from itertools import combinations


def add(*polys):
    out = [0] * max(map(len, polys))
    for p in polys:
        for i, a in enumerate(p):
            out[i] += a
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out)


def mul(*polys):
    out = (1,)
    for p in polys:
        nxt = [0] * (len(out) + len(p) - 1)
        for i, a in enumerate(out):
            for j, b in enumerate(p):
                nxt[i+j] += a*b
        out = tuple(nxt)
    return out


def polynomial_check():
    # Coefficients in increasing degree; common denominator
    # D = 2*k*(k+1)^2*(3*k+2).
    k, kp, km, v = (0, 1), (1, 1), (-1, 1), (2, 3)
    D = mul((2,), k, kp, kp, v)
    ad = mul((3, 7, 6), v)
    ao = mul((-3, -5), v)
    bd = mul((4,), k, (5, 9, 6))
    bo = mul((-4,), k, (1, 3))
    c = mul((-4,), k, v)
    lhs = add(mul(k, ad), ao, mul((2,), bd), mul(km, bo),
              mul((2,), kp, c), mul((-3,), D))
    rhs = mul((-3,), kp, km, (-2, 1))
    assert lhs == rhs
    return lhs


def inverse(H):
    n = len(H)
    A = [list(map(F, row)) + [F(i == j) for j in range(n)]
         for i, row in enumerate(H)]
    for i in range(n):
        j = next(j for j in range(i, n) if A[j][i])
        A[i], A[j] = A[j], A[i]
        p = A[i][i]
        A[i] = [x/p for x in A[i]]
        for j in range(n):
            if j != i:
                p = A[j][i]
                A[j] = [x-p*y for x, y in zip(A[j], A[i])]
    assert all(A[i][j] == (i == j)
               for i in range(n) for j in range(n))
    return [row[n:] for row in A]


def group_inverse(n):
    k = n-2
    ad = F(6*k*k+7*k+3, 2*k*(k+1)**2)
    ao = -F(5*k+3, 2*k*(k+1)**2)
    bd = F(2*(6*k*k+9*k+5), (k+1)**2*(3*k+2))
    bo = -F(2*(3*k+1), (k+1)**2*(3*k+2))
    c = -F(2, (k+1)**2)
    return [[(ad if i == j else ao) if i < 2 and j < 2
             else (bd if i == j else bo) if i >= 2 and j >= 2
             else c for j in range(n)] for i in range(n)]


def delta(n):
    k = n-2
    return F((k-2)*(k-1), 6*k*(k+1)*(3*k+2))


def constants(n):
    q = n*(n-1)//2
    C = F(n*q, 4) + F(q*q, 2*(n-2))
    t = delta(n)/(2*C)
    assert 0 < t < F(1, 10)
    deficit = delta(n)*t-C*t*t
    assert deficit == delta(n)*t/2 > 0
    return C, t, deficit


def matrix_check(n):
    s = [1, 1] + [2]*(n-2)
    E = list(combinations(range(n), 2))
    q = len(E)
    d = [s[i]+s[j] for i, j in E]
    h = [[sum(F(1, z) for e, z in zip(E, d) if i in e and j in e)
          for j in range(n)] for i in range(n)]
    K = inverse(h)
    assert K == group_inverse(n)
    assert all(sum(h[i][r]*K[r][j] for r in range(n)) == (i == j)
               for i in range(n) for j in range(n))
    # Direct summation of the residual derivative trace, using the full
    # edge-pair formula, not the cancellation simplification.
    target = (0, 2)
    def mark(e):
        return int(e == target)
    corr = F(0)
    nterms = 0
    for e, a in zip(E, d):
        for f, b in zip(E, d):
            if e == f:
                c = F(mark(e))
            elif len(set(e) & set(f)) == 1:
                opposite = tuple(sorted(set(e) ^ set(f)))
                c = F(mark(e)+mark(f)-mark(opposite), 2)
            else:
                c = F(0)
            if c:
                Nij = sum(K[i][j] for i in e for j in f)
                corr += c*Nij/(a*b)
                nterms += 1
    deriv = corr-F(1, 3)
    assert deriv == -delta(n)
    # A second route via group inverse entries and third-vertex cancellation.
    ad, ao, bd, bo, c = K[0][0], K[0][1], K[2][2], K[2][3], K[0][2]
    k = n-2
    assert corr == (k*ad+ao+2*bd+(k-1)*bo+2*(k+1)*c)/9
    assert q >= n and nterms > 0
    C, t, deficit = constants(n)
    if n == 5:
        assert deriv == -F(1, 396)
        small = F(1, 100000)
        assert delta(n)*small-C*small*small > 0
    return deriv, corr, q


def main():
    coeffs = polynomial_check()
    print("symbolic common-denominator identity:", coeffs)
    for n in range(5, 21):
        deriv, corr, q = matrix_check(n)
        print(f"n={n}: edges={q}, trace correction={corr}, derivative={deriv}")
    for n in range(5, 10001):
        constants(n)
    C, t, deficit = constants(5)
    small = F(1, 100000)
    print("n=5: C =", C, "; prescribed t =", t)
    print("n=5: prescribed certified deficit =", deficit)
    print("n=5: t=1/100000 certified deficit =", delta(5)*small-C*small*small)
    print("positive rational parameters and deficits: n=5..10000")
    print("PASS: exact polynomial, independent matrix and strict-gap checks")


if __name__ == "__main__":
    main()
```

The recorded output is in `verification.txt`.
The TeX rendering is generated directly from this Markdown source.

## References

1. Alan Lew, Eran Nevo, Yuval Peled and Orit E. Raz,
   *On the d-dimensional algebraic connectivity of graphs*,
   Israel Journal of Mathematics 256(2) (2023), 479--511,
   [DOI 10.1007/s11856-023-2519-3](https://doi.org/10.1007/s11856-023-2519-3).
   The statements, definitions and equation locators in this note
   use the authors' accessible
   [arXiv:2205.05530v1](https://arxiv.org/abs/2205.05530v1),
   pp. 1--2, Lemmas 2.1, 4.1 and 5.1, Proposition 4.2,
   Conjectures 4.3, 5.3, 6.3. The publisher record confirms
   the journal bibliographic details.
2. Tibor Jordán and Shin-ichi Tanigawa,
   *Rigidity of random subgraphs and eigenvalues of stiffness matrices*,
   SIAM Journal on Discrete Mathematics 36(3) (2022), 2367--2392,
   [DOI 10.1137/20M1349849](https://doi.org/10.1137/20M1349849),
   Lemma 4.3 and Theorem 4.4.
3. Tingting Wang and Lu Lu,
   *The second largest eigenvalue of stiffness matrices of normalized complete frameworks*,
   [arXiv:2607.05472v1](https://arxiv.org/abs/2607.05472v1),
   6 July 2026. This concerns the centroid-centered spherical setting.
4. Ky Fan, *On a theorem of Weyl concerning eigenvalues of linear
   transformations. I*, Proceedings of the National Academy of Sciences
   35 (1949), 652--655,
   [DOI 10.1073/pnas.35.11.652](https://doi.org/10.1073/pnas.35.11.652).
5. *Stiffness matrices of graph blow-ups and the d-dimensional algebraic
   connectivity of complete bipartite graphs*,
   [arXiv:2504.01181](https://arxiv.org/abs/2504.01181),
   1 April 2025. The abstract addresses the balanced blow-up conjecture
   of [1], not Conjecture 5.3.
6. Alan Lew, Eran Nevo, Yuval Peled and Orit E. Raz,
   *Rigidity expander graphs*, Combinatorica 45 (2025), article 24,
   [DOI 10.1007/s00493-025-00149-z](https://doi.org/10.1007/s00493-025-00149-z).
