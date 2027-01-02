---
title: "A counterexample to the Fan–Guo–Liu complement conjecture and three hereditary obstructions"
author: "AI-assisted mathematical research note (internal independent checks)"
date: "2 January 2027"
geometry: margin=1in
---

## Abstract

Conjecture 1.3 of Fan, Guo and Liu (Advances in Applied Mathematics 157,
2024, 102691) characterizes permutations admitting a Schubert polynomial
complement by six forbidden patterns. Its necessity direction is false:
$w=3614527$ and $v=4712536$ lie in $S_7$, and for the partition
$\mu=(7,7,1,1,1,0,0)$ one has
$x^\mu\mathfrak S_w(x^{-1})=\mathfrak S_v(x)$ although $w$ contains
$361452$. Three divided differences from a dominant monomial suffice on
each side. The identity extends to a growing-degree family and also to
fixed-point embeddings with the coordinatewise bound $\mu\leq\delta_n$.
Separately, we prove that any permutation containing $14253$, $24153$ or
$31524$ admits no Schubert polynomial complement, using the
Fink–Mészáros–St. Dizier Newton-polytope formula, a four-row matroid rank
functional, and uniqueness of an interval-uniform rank decomposition.
We do not propose a replacement characterization.

## 1. Precise source and scope

Let $\mathfrak S_w$ be the ordinary single Schubert polynomial, written
in variables $x_1,x_2,\ldots$, with finite support, and regard permutations
as embedded by trailing fixed points. A partition here means a
weakly decreasing sequence of nonnegative integers with finitely many
nonzero entries. The complement for a partition $\mu$ is
$x^\mu\mathfrak S_w(x^{-1})$, where $x^{-1}$ denotes componentwise
inversion. By a pattern occurrence we mean a subsequence in the usual
relative order.

Fan, Guo and Liu [1, Conjecture 1.3; author manuscript v2, p. 3]
conjecture the equivalence
$$
\begin{split}
&\exists\ \text{partition }\mu:
  x^\mu\mathfrak S_w(x^{-1})\text{ is a Schubert polynomial}\\
&\hspace{1cm}\Longleftrightarrow\
w\in\operatorname{Av}(1432,13254,14253,24153,31524,361452).
\end{split}
$$
There is no staircase bound on $\mu$ in this statement. The same
manuscript's Remark 1 explicitly allows embedding a permutation into
a larger symmetric group when discussing arbitrary complements.
In any event, our counterexample has both permutations in the same
symmetric group. By padding to rank nine it also satisfies
$\mu_i\le n-i$, if one adds that extra inequality.

The published Theorem 1.1 of [1] already shows that an arbitrary
composition giving a Schubert polynomial complement must be a
partition. Theorem 1.2 solves the different fixed-shift problem
$\mu=\delta_n=(n-1,n-2,\ldots,0)$, with patterns $132$ and $312$.
Section 4 proves the nonexistence of a complement for the specific
permutation $1432$ and suggests the positive-subpolynomial pattern
result of Fink, Mészáros and St. Dizier [3] as a possible approach.
These earlier statements are not results of this note.

The 2020 version [2, p. 3] stated a different Conjecture 1.3 concerning
only permutations containing $1432$. Its reported finite check was
for $w,w'\in S_7$, and did not assert the six-pattern equivalence of the
2024 revision. The counterexample below concerns that revised
equivalence, not the earlier $1432$ statement, the partition necessity
theorem, or the staircase theorem. We distinguish existence of a
shift from equality with the staircase shift: the padded example
satisfies the inequality $\mu\le\delta_n$, not equality.

The primary author manuscript [1] was checked against the indexed
published statement (the publisher's full-text page did not open
directly in our environment). Bounded exact GitHub and targeted
scholarly/title searches, including searches for the witness
permutations and the six-pattern complement conjecture, did not surface
an earlier same-core result. Those checks do not establish absolute
priority. This note is an AI-assisted result subjected to internal
independent mathematical and reproducibility checks, not an externally
peer-reviewed or journal-accepted work.

## 2. An exact counterexample

**Theorem 1.** The necessity implication in [1, Conjecture 1.3] is
false even with both permutations in $S_7$. Explicitly, let
$$
w=3614527,\qquad v=4712536,\qquad
\mu=(7,7,1,1,1,0,0).
$$
Then
$$x^\mu\mathfrak S_w(x^{-1})=\mathfrak S_v(x).$$
The first six entries of $w$ have pattern $361452$.

**Proof.** Put $h_d(X)$ and $e_d(X)$ for the complete homogeneous and
elementary symmetric polynomials of degree $d$ in a finite list $X$.
We use the ordinary divided differences
$$
\partial_i F=\frac{F-s_i F}{x_i-x_{i+1}},
$$
where $s_i$ interchanges the two indicated variables. If $p_i>p_{i+1}$,
then $\mathfrak S_{ps_i}=\partial_i\mathfrak S_p$, where on the
permutation side $s_i$ interchanges positions. For a permutation $p$ let
$$
d_i(p)=|\{j>i:p_j<p_i\}|
$$
be the Lehmer code. We use the standard dominant-monomial identity:
if the code is a partition, then $\mathfrak S_p=x^{d(p)}$
([1, Lemma 3.3 and proof of Theorem 1.2], which recall the classical
code characterization and monomial formula).

Start from $u=6345127$, whose code is $(5,2,2,2,0,0,0)$.
The descending adjacent swaps give
$$
6345127\xrightarrow{4}6341527\xrightarrow{3}6314527
\xrightarrow{1}3614527.
$$
The corresponding polynomials, in chronological order, are
$$
\begin{aligned}
&x_1^5 x_2^2 x_3^2 x_4^2,\\
&x_1^5 x_2^2 x_3^2(x_4+x_5),\\
&x_1^5 x_2^2(x_3x_4+x_3x_5+x_4x_5),\\
&x_1^2 x_2^2 h_2(x_1,x_2)e_2(x_3,x_4,x_5).
\end{aligned}
$$
For the other side, use $z=7451236$, whose code is
$(6,3,3,0,0,0,0)$. Its descending chain is
$$
7451236\xrightarrow{3}7415236\xrightarrow{4}7412536
\xrightarrow{1}4712536.
$$
One obtains
$$
\begin{aligned}
&x_1^6x_2^3x_3^3,\\
&x_1^6x_2^3 h_2(x_3,x_4),\\
&x_1^6x_2^3 h_1(x_3,x_4,x_5),\\
&x_1^3x_2^3 h_2(x_1,x_2)h_1(x_3,x_4,x_5).
\end{aligned}
$$
All six transitions are instances of the defining recursion, and the
displayed expressions follow just by subtracting and dividing. For
example,
$$
\partial_3\bigl(x_3^2(x_4+x_5)\bigr)
=x_3x_4+x_3x_5+x_4x_5,\qquad
\partial_4 h_2(x_3,x_4)=h_1(x_3,x_4,x_5).
$$
Consequently
$$
\begin{aligned}
\mathfrak S_w&=x_1^2x_2^2 h_2(x_1,x_2)e_2(x_3,x_4,x_5),\\
\mathfrak S_v&=x_1^3x_2^3 h_2(x_1,x_2)h_1(x_3,x_4,x_5).
\end{aligned}
$$
The elementary identities
$$
\begin{aligned}
(x_1x_2)^2h_2(x_1^{-1},x_2^{-1})&=h_2(x_1,x_2),\\
x_3x_4x_5 e_2(x_3^{-1},x_4^{-1},x_5^{-1})
&=h_1(x_3,x_4,x_5)
\end{aligned}
$$
give precisely the asserted complement. All exponents of $\mu$ are
nonnegative and weakly decreasing. This proves the theorem.

The nine monomials on either side have coefficient one. For clarity,
the following table lists the exponents on the first five variables;
the last two exponents are zero. Each right-hand tuple is obtained by
subtracting the left-hand tuple from $(7,7,1,1,1)$.

| exponent in $\mathfrak S_w$ | exponent in $\mathfrak S_v$ |
|---|---|
| $(2,4,0,1,1)$ | $(5,3,1,0,0)$ |
| $(2,4,1,0,1)$ | $(5,3,0,1,0)$ |
| $(2,4,1,1,0)$ | $(5,3,0,0,1)$ |
| $(3,3,0,1,1)$ | $(4,4,1,0,0)$ |
| $(3,3,1,0,1)$ | $(4,4,0,1,0)$ |
| $(3,3,1,1,0)$ | $(4,4,0,0,1)$ |
| $(4,2,0,1,1)$ | $(3,5,1,0,0)$ |
| $(4,2,1,0,1)$ | $(3,5,0,1,0)$ |
| $(4,2,1,1,0)$ | $(3,5,0,0,1)$ |

One may append $8,9$ as fixed points to both permutations and two
zeros to $\mu$. This gives the same identities in $S_9$ with
$$
(7,7,1,1,1,0,0,0,0)\le (8,7,6,5,4,3,2,1,0)=\delta_9.
$$
This padding also follows directly from the same two dominant codes
with appended zeros and the same six swaps. Thus the failure is not
an artifact of allowing the target permutation to have larger rank
or of allowing the shift to exceed the staircase coordinatewise.

## 3. Growing-degree counterexamples

The calculation admits an exact parameter extension, without merely
adding fixed points. Let $a\ge5$ be an integer and $n=a+2$. Let $U,Z$
be the permutations in $S_n$ with Lehmer codes
$$
d(U)=(a,2,2,2,0,\ldots,0),\qquad
d(Z)=(a+1,3,3,0,\ldots,0).
$$
These are partitions satisfying all Lehmer bounds. Decode a Lehmer code
by selecting, at each position $i$, the $(d_i+1)$-st smallest element
of the unused values. In particular $U$ begins
$(a+1,3,4,5,1,2)$ and $Z$ begins $(a+2,4,5,1,2,3)$.
Set
$$
W=Us_4s_3s_1,\qquad V=Zs_3s_4s_1.
$$
The indicated swaps are descending at every step. The first six entries
of $W$ are $(3,a+1,1,4,5,2)$, and those of $V$ are
$(4,a+2,1,2,5,3)$. In particular $W$ contains $361452$ for every $a$.
Only the powers of $x_1$ in the initial dominant monomials have changed
relative to the calculation of Section 2. The final divided difference
uses
$$
\partial_1(x_1^a x_2^2)
=x_1^2x_2^2 h_{a-3}(x_1,x_2),\qquad
\partial_1(x_1^{a+1}x_2^3)
=x_1^3x_2^3 h_{a-3}(x_1,x_2).
$$
Thus the exact formulas are
$$
\begin{aligned}
\mathfrak S_W&=x_1^2x_2^2 h_{a-3}(x_1,x_2)e_2(x_3,x_4,x_5),\\
\mathfrak S_V&=x_1^3x_2^3 h_{a-3}(x_1,x_2)h_1(x_3,x_4,x_5).
\end{aligned}
$$
Since $(x_1x_2)^{a-3}h_{a-3}(x_1^{-1},x_2^{-1})=
h_{a-3}(x_1,x_2)$, they are complements with shift
$$
\mu(a)=(a+2,a+2,1,1,1,0,\ldots,0).
$$
There are $3(a-2)$ distinct monomials in each polynomial, each of
coefficient one, and the degrees are $a+3$ and $a+4$, respectively.
Again two trailing fixed points and two zero coordinates make
$\mu(a)\le\delta_{n+2}$. Hence this is a growing family of exact
counterexamples, not a finite numerical check.

## 4. A four-row hereditary obstruction

The counterexample does not preclude positive results for other
patterns in the conjectured list. We now prove three of its
hereditary necessary conditions.

**Theorem 2.** If $x^\mu\mathfrak S_w(x^{-1})$ is a Schubert
polynomial (with any integral shift $\mu$ for which the identity
holds), then $w$ avoids $14253$ and $24153$. Moreover, every
Rothe-diagram column of $w$ has no subsequence of entries
$0,1,0,1$ in its membership indicator read from top to bottom.

We recall the polytope ingredients and give the rank certificate in
full. Work on a common finite ordered ground set $[N]$ large enough
for both permutations and the shift, padding by fixed points.
The Rothe column with value $j$ of $w$ is
$$
D_j=\{i:i<w^{-1}(j),\ w_i>j\}.
$$
For $C=\{c_1<\cdots<c_k\}\subseteq[N]$, the Schubert matroid
$M(C)$ has bases $B=\{b_1<\cdots<b_k\}$ with $b_i\le c_i$ for all $i$.
The polytope $P(M(C))$ is the convex hull of its basis indicator
vectors. Fink, Mészáros and St. Dizier [4, Theorems 4 and 7;
author manuscript v2, p. 5] give
$$
P_w:=\operatorname{Newton}(\mathfrak S_w)
=\sum_{j=1}^N P(M(D_j)).
$$
This is a Minkowski sum. For such a polytope $P$ and a subset $S$
of its ground set, set $r_P(S)=\max_{y\in P}\sum_{i\in S} y_i$.
For a matroid basis polytope this is exactly its matroid rank
function, and $r_P$ is additive under Minkowski sums. Translation
adds a modular function $S\mapsto\sum_{i\in S}t_i$.
Reflection of a basis polytope satisfies
$-P(M)=P(M^*)-\mathbf{1}$, where $M^*$ has the complementary
bases. This is immediate on the basis indicators.

On an ordered four-element set relabeled $[4]$, define the linear
functional on set functions
$$
\begin{aligned}
\mathcal L(r)={}&r(12)-r(13)+r(24)-r(124)\\
 &-r(34)+r(134)-r(2)+r(3).
\end{aligned}
$$
Here, for example, $r(124)=r(\{1,2,4\})$.
Each of the four coordinate modular functions is annihilated,
as is any constant function. The exact finite table, obtained
by evaluating the rank as $\max_B|S\cap B|$ over the bases just
defined, is as follows.

| maximal base $C$ | $\mathcal L(r_{M(C)})$ | $\mathcal L(r_{M(C)^*})$ |
|---|---:|---:|
| $\varnothing$ | 0 | 0 |
| $1$ | 0 | 0 |
| $2$ | 0 | 0 |
| $3$ | 0 | 0 |
| $4$ | 0 | 0 |
| $12$ | 0 | 0 |
| $13$ | 0 | 0 |
| $14$ | 0 | 0 |
| $23$ | 0 | 0 |
| $24$ | 1 | -1 |
| $34$ | 0 | 0 |
| $123$ | 0 | 0 |
| $124$ | 0 | 0 |
| $134$ | 0 | 0 |
| $234$ | 0 | 0 |
| $1234$ | 0 | 0 |

This table is a small deterministic certificate; the accompanying
program computes every entry directly from the basis definition.
For instance $M(24)$ has all two-element bases except $34$,
and its dual has all two-element bases except $12$.

To apply the table to arbitrary row indices, suppose a column $D$
has four ordered rows $I=\{i_1<i_2<i_3<i_4\}$ with
$D\cap I=\{i_2,i_4\}$. Choose a linear weight on the coordinates:
zero on $I$, and distinct powers of two in absolute value on
$[N]\setminus I$, positive on $D\setminus I$ and negative on
the other outside rows. In any individual basis polytope,
all maximizing bases have the same outside subset. Indeed the
highest differing nonzero power of two exceeds the sum of all
smaller ones. For the designated column $D$, its own index set
is a basis and realizes the uniquely best possible outside
subset, namely $D\setminus I$.

We record why projecting the maximizing face of any column onto
$I$ gives another Schubert matroid basis polytope. If the fixed
outside set is $T$, contract the included elements $T$ and
delete all other outside elements. Its bases are exactly the
remaining bases with the fixed outside choice; its rank is the
original rank minus $|T|$, since at least one such basis exists.
The bases are closed under replacing an included row by a smaller
unused row of $I$, because this replacement preserves the Gale
inequalities of the original Schubert matroid and the outside
choice. Any matroid with this downset property is a Schubert
matroid: its greedy basis in descending row order maximizes the
number chosen in each suffix. Every basis is therefore
componentwise at most that greedy basis, and conversely the
downset property gives every equally large set lying componentwise
below it. This proves the claim, also for rank zero or full rank.
For the designated column, the greedy basis of the residual
matroid is exactly $\{i_2,i_4\}$: it is feasible, and every
other residual basis is componentwise no greater than it by the
Gale inequalities with the same outside elements.

Let $P$ denote the chosen maximizing face of $P_w$, projected
onto $I$. A maximizing face of a Minkowski sum is the sum of
the maximizing faces, so $P$ is a Minkowski sum of four-row
Schubert matroid polytopes, with at least one summand of type
$M(24)$. The same construction with the negated weight and
a putative target permutation $v$ yields a projected face $Q$
of $P_v$, also a sum of four-row Schubert matroid polytopes.
If $P_v=\mu-P_w$, these projected faces satisfy
$$Q=\mu|_I-P.$$
By the table, $\mathcal L(r_Q)\ge0$ as a sum of forward
matroid ranks. But the displayed affine reflection makes
$\mathcal L(r_Q)$ a sum of dual matroid values, all nonpositive
and at least one equal to $-1$. This contradiction excludes
the original $0101$ column pattern.

Finally an occurrence of $14253$ or $24153$ has five positions
$i_1<i_2<i_3<i_4<i_5$. For the Rothe column with value
$w_{i_5}$, the preceding four rows have exactly membership
$0,1,0,1$, since their values are respectively below, above,
below and above $w_{i_5}$. This proves Theorem 2.

## 5. A third hereditary obstruction from interval signatures

**Theorem 3.** If a permutation contains $31524$, then it has
no Schubert polynomial complement with any integral shift.

We first give the structural consequence of Theorem 2 for a
complementible permutation. A column lacking $0101$ is either
a prefix $[a]$ (possibly empty) or has the form
$$
D=[a]\cup[b,c],\qquad b\ge a+2,\quad b\le c.
$$
This follows by reading its binary indicator: after the first
omission there can be at most one nonempty run of ones.
Here $[a]=\{1,\ldots,a\}$, with $[0]=\varnothing$, and
$[b,c]$ denotes the integer interval. The matroid of a prefix
has a single basis. For a nonprefix column the first $a$
elements are forced, those after $c$ are loops, and the
remaining selected set is any $r=c-b+1$ elements of
$I=[a+1,c]$. To see the last assertion, its maximal allowed
$r$-subset consists of the $r$ greatest elements of $I$, so
all $r$-subsets satisfy the Gale inequalities. Thus modulo
a modular function its rank is the uniform interval rank
$$
u_{I,r}(S)=\min(r,|S\cap I|),
\qquad 1\le r<|I|.
$$
The nonprefix columns are recorded by the multiset of pairs
$(I,r)$.

**Uniqueness of the multiset.** Suppose a set function is a sum
of such uniform interval ranks plus a modular function.
For $p<q$, $1\le k\le q-p$, take any
$S\subseteq[p+1,q-1]$ with $|S|=k-1$ and use the second difference
$$
F(p,q,k)=f(S\cup\{p\})+f(S\cup\{q\})-f(S)
-f(S\cup\{p,q\}).
$$
It annihilates the modular term. An interval not containing both
endpoints contributes zero. An interval containing both endpoints
contains $S$, and its uniform summand contributes one exactly
when its rank is $k$, and zero otherwise. Consequently this
difference is independent of the choice of $S$ and counts all
interval summands of rank $k$ containing $[p,q]$.
The number of exact copies of $( [p,q],k)$ equals
$$
F(p,q,k)-F(p-1,q,k)-F(p,q+1,k)+F(p-1,q+1,k),
$$
where out-of-ground endpoint values have count zero. The
enlarged intervals still admit internal sets of the required
size. This proves uniqueness, including multiplicities, up to
modular functions.

The reflected rank signature of a uniform interval rank $r$
is the uniform interval rank $|I|-r$: the basis subsets are
complemented within $I$, and the other coordinates contribute
only translation. If $P_v=\mu-P_w$, applying Theorem 2 in
both directions (the polynomial identity is involutive)
shows that both Rothe diagrams have the above column structure.
The uniqueness argument now implies that each nonprefix
column $[a]\cup[b,c]$ of $w$ has a corresponding nonprefix
column of $v$ with the same $a,c$ and complementary rank,
namely
$$
[a]\cup[a+r+1,c],\qquad r=c-b+1.
$$
There is one such column for each occurrence in the signature
multiset. No assertion about its value or column order is
needed.

Suppose, towards a contradiction, that there is a
$31524$ occurrence at positions $i<j<k<\ell<m$.
Let $D$ be the Rothe column of value $w_\ell$ and $E$ the
column of value $w_m$. The relative order is
$$w_j<w_\ell<w_i<w_m<w_k.$$
Thus $D$ contains $i,k$, not $j$, while $E$ contains
$k$, not $i,j,\ell$. Under the hypothesis of a complement,
Theorem 2 excludes $0101$. The column $D$ therefore has
the form $[a]\cup[b,c]$ with $a\ge i$ and $a<j$:
otherwise there would be a missing row before $i$, followed
by $i,j,k$ of membership $1,0,1$. Similarly $E$ is
$[A]\cup[B,C]$, with $A<i$ and $C<\ell$.
The latter bound holds because $i,k,\ell$ have membership
$0,1,0$ in $E$, and any later one would yield $0101$.
Both are nonprefix columns. Also $E\subseteq D$ because
all rows in $E$ occur before $\ell$ and have value greater
than $w_m>w_\ell$. In particular the second run of $E$,
which contains $k$ but omits $j$, is contained in the second
run of $D$. Hence
$$
A<a,\qquad B\ge b,\qquad C\le c,\qquad
r_E=C-B+1\le r_D=c-b+1.
$$
By the signature argument the target has columns
$$
D'=[a]\cup[a+r_D+1,c],\qquad
E'=[A]\cup[A+r_E+1,C].
$$
These columns are distinct, in particular because $A<a$.
Their restrictions to $[C]$ are incomparable:
$A+1\le a<C$ belongs to $D'$ but not $E'$, whereas
$$t=\max(a+1,A+r_E+1)$$
belongs to $E'$ but not $D'$. Indeed both terms in the maximum
are at most $C$ (use $a<j<k\le C$ and $B\ge A+2$), and both
are strictly smaller than $a+r_D+1$ (use $r_D\ge1$, $A<a$
and $r_E\le r_D$).

On the other hand, both columns have an occupied row at
or beyond $C$, so their corresponding permutation values in
the target occur strictly after position $C$. On the prefix
$[C]$ their membership conditions are therefore just that the
row value exceed the respective column value. Any two such
threshold sets on the common prefix are nested. This contradicts
the incomparability just obtained and proves Theorem 3.

Theorems 2 and 3 establish three of the original conjecture's
hereditary exclusions independently of its failure for
$361452$. We do not assert that the three remaining
conditions can simply be dropped, that $1432$ or $13254$
is unnecessary, or that the four-row and interval tests
are sufficient. In particular none of this changes the fixed
staircase theorem of [1].

## 6. Reproducibility

The following standalone Python program checks the elementary
identity through two routes: the displayed dominant chains and
the defining divided-difference recursion from the longest
permutation (sparse integer coefficients, without using a
Schubert package). It checks the nine monomials, the fixed-point
padding, several members of the growing family, and each row of
the rank table directly from its basis enumeration. The proof of
the infinite family and the three hereditary obstructions is
analytic; these exact finite checks are supporting certificates,
not extrapolations. The separate file `verify.py` is the same code;
`verification.txt` contains its exact output.

```python
#!/usr/bin/env python3
"""Exact certificates for the Schubert-complement note. Standard library only."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, chain


def code(w):
    return tuple(sum(a > b for b in w[i + 1:]) for i, a in enumerate(w))


def swap(w, i):
    """Swap positions i and i+1, zero-based."""
    v = list(w)
    v[i], v[i + 1] = v[i + 1], v[i]
    return tuple(v)


def difference(f, i):
    """Apply (f - s_i f)/(x_i - x_{i+1}) over Z, zero-based i."""
    result = Counter()
    for alpha, coeff in f.items():
        a, b = alpha[i:i + 2]
        sign = 1 if a > b else -1
        for t in range(abs(a - b)):
            beta = list(alpha)
            beta[i] = max(a, b) - 1 - t
            beta[i + 1] = min(a, b) + t
            result[tuple(beta)] += sign * coeff
    return {a: c for a, c in result.items() if c}


@lru_cache(None)
def schubert(w):
    """Recursive definition starting only at the longest permutation."""
    n = len(w)
    for i in range(n - 1):
        if w[i] < w[i + 1]:
            return difference(schubert(swap(w, i)), i)
    return {tuple(range(n - 1, -1, -1)): 1}


def pad(w, n):
    assert n >= len(w)
    return w + tuple(range(len(w) + 1, n + 1))


def complement(f, mu):
    result = {}
    for alpha, c in f.items():
        beta = tuple(a - b for a, b in zip(mu, alpha))
        assert all(x >= 0 for x in beta)
        result[beta] = c
    return result


def product_form(n, target=False):
    """Explicit h2 times e2 or h1, times the stated monomial."""
    result = {}
    for j in range(3):
        for B in combinations(range(2, 5), 1 if target else 2):
            a = [0] * n
            base = 3 if target else 2
            a[0], a[1] = base + j, base + 2 - j
            for i in B:
                a[i] += 1
            result[tuple(a)] = 1
    return result


def descending_chain(w, steps):
    f = schubert(w)
    assert len(f) == 1 and f == {code(w): 1}
    for i in steps:
        i -= 1
        assert w[i] > w[i + 1]
        w = swap(w, i)
        f = difference(f, i)
        assert f == schubert(w)
    return w, f


def decode(c):
    available = list(range(1, len(c) + 1))
    return tuple(available.pop(i) for i in c)


def growing_family(a):
    n = a + 2
    u = decode((a, 2, 2, 2) + (0,) * (n - 4))
    z = decode((a + 1, 3, 3) + (0,) * (n - 3))
    w, F = descending_chain(u, (4, 3, 1))
    v, G = descending_chain(z, (3, 4, 1))
    assert w[:6] == (3, a + 1, 1, 4, 5, 2)
    assert v[:6] == (4, a + 2, 1, 2, 5, 3)
    M = (a + 2, a + 2, 1, 1, 1) + (0,) * (n - 5)
    assert complement(F, M) == G
    assert len(F) == len(G) == 3 * (a - 2)
    assert all(c == 1 for c in F.values()) and all(c == 1 for c in G.values())
    print(f"growing parameter {a}, rank {n}: degrees "
          f"{sum(next(iter(F)))}, {sum(next(iter(G)))}, terms {len(F)}")
    W, V = pad(w, n + 2), pad(v, n + 2)
    M += (0, 0)
    assert all(x <= n + 1 - i for i, x in enumerate(M))
    assert complement(schubert(W), M) == schubert(V)


def subsets(I):
    return chain.from_iterable(combinations(I, k) for k in range(len(I) + 1))


def rank(bases, S):
    return max(len(set(B).intersection(S)) for B in bases)


def L(r):
    return (r((1, 2)) - r((1, 3)) + r((2, 4)) - r((1, 2, 4))
            - r((3, 4)) + r((1, 3, 4)) - r((2,)) + r((3,)))


def four_row_certificate():
    I = (1, 2, 3, 4)
    print("four-row rank separator: C : L, L-dual")
    for C in subsets(I):
        bases = [B for B in combinations(I, len(C))
                 if all(b <= c for b, c in zip(B, C))]
        dual = [tuple(i for i in I if i not in B) for B in bases]
        a = L(lambda S: rank(bases, S))
        b = L(lambda S: rank(dual, S))
        assert (a, b) == ((1, -1) if C == (2, 4) else (0, 0))
        label = "".join(map(str, C)) or "empty"
        print(f"{label}: {a}, {b}")
    for i in I:
        assert L(lambda S: int(i in S)) == 0
    print("all four coordinate modular functions annihilated")


def main():
    w = (3, 6, 1, 4, 5, 2, 7)
    v = (4, 7, 1, 2, 5, 3, 6)
    mu = (7, 7, 1, 1, 1, 0, 0)
    assert code((6, 3, 4, 5, 1, 2, 7)) == (5, 2, 2, 2, 0, 0, 0)
    assert code((7, 4, 5, 1, 2, 3, 6)) == (6, 3, 3, 0, 0, 0, 0)
    a, F = descending_chain((6, 3, 4, 5, 1, 2, 7), (4, 3, 1))
    b, G = descending_chain((7, 4, 5, 1, 2, 3, 6), (3, 4, 1))
    assert (a, b) == (w, v)
    assert F == product_form(7) and G == product_form(7, True)
    assert complement(F, mu) == G
    print("dominant chains: 6345127 --4,3,1--> 3614527")
    print("                 7451236 --3,4,1--> 4712536")
    print("first six entries of w: 361452 (forbidden)")
    print("nine exact monomials: exponent pairs (omit trailing zeros)")
    for alpha, c in sorted(F.items()):
        beta = tuple(a - b for a, b in zip(mu, alpha))
        assert c == G[beta] == 1
        print(f"{alpha[:5]} -> {beta[:5]}")
    for n in (7, 9, 12):
        W, V = pad(w, n), pad(v, n)
        M = mu + (0,) * (n - len(mu))
        assert all(a >= b for a, b in zip(M, M[1:]))
        F, G = schubert(W), schubert(V)
        assert F == product_form(n) and G == product_form(n, True)
        assert complement(F, M) == G
        cap = all(a <= n - i - 1 for i, a in enumerate(M))
        assert cap == (n >= 9)
        print(f"rank {n}: direct recursion, terms {len(F)}, {len(G)}, "
              f"staircase bound on shift {cap}")
    for a in (5, 6, 7, 10):
        growing_family(a)
    four_row_certificate()
    print("PASS: exact counterexample, padded and growing examples, rank tables")


if __name__ == "__main__":
    main()
```


## References

[1] N. J. Y. Fan, P. L. Guo and N. Y. Liu, *Complements of Schubert
polynomials*, Advances in Applied Mathematics **157** (2024), 102691,
DOI: [10.1016/j.aam.2024.102691](https://doi.org/10.1016/j.aam.2024.102691).
Author manuscript [arXiv:2001.03922v2](https://arxiv.org/pdf/2001.03922v2),
16 March 2024; Remark 1, Theorems 1.1–1.2, Conjecture 1.3,
Section 2, Lemma 3.3 and Section 4. Published statement as indexed
on [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0196885824000228).

[2] N. J. Y. Fan, P. L. Guo and N. Y. Liu, *Complements of Schubert
polynomials*, earlier manuscript [arXiv:2001.03922v1](https://arxiv.org/pdf/2001.03922v1),
12 January 2020, p. 3, earlier Conjectures 1.2–1.3 and finite checks.

[3] A. Fink, K. Mészáros and A. St. Dizier, *Zero-one Schubert
polynomials*, Mathematische Zeitschrift **297** (2021), 1023–1042,
DOI: [10.1007/s00209-020-02544-2](https://doi.org/10.1007/s00209-020-02544-2).
Pattern-positive subpolynomial theorem, distinct from the complement
identity.

[4] A. Fink, K. Mészáros and A. St. Dizier, *Schubert polynomials as
integer point transforms of generalized permutahedra*, Advances in
Mathematics **332** (2018), 465–475,
DOI: [10.1016/j.aim.2018.05.028](https://doi.org/10.1016/j.aim.2018.05.028).
Author manuscript [arXiv:1706.04935v2](https://arxiv.org/pdf/1706.04935v2),
Theorems 4 and 7 (Newton-polytope sum formula).
