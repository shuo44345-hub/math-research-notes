---
title: "Two improved linear pairing bounds for geometric tic-tac-toe cubes"
date: "2027-01-02"
---

**Research note.** Partial progress on Conjecture 8 of Araujo-Pardo,
Fernández-Merchant, Hansberg, Lara, Montejano and Oliveros (2026),
equivalently the stronger Hales--Jewett pairing problem discussed by
Golomb--Hales and Beck. The new bounds concern unbounded dimensions.
They do not settle the counting threshold. This note has internal
mathematical and reproducibility checks, not external peer review.

## 1. Results and precise scope

For integers $n\geq 1$ and $t\geq 2$, let $C_t^n$ have vertex set
$[t]^n$. Its lines are the sets of $t$ distinct collinear vertices.
Equivalently, a full line has a parametrization by $i\in[t]$ in
which each coordinate is constant, $i$, or $t+1-i$, and at least
one coordinate varies. A private pairing assigns to each line
two of its points, with every assigned point distinct across
all lines.

**Theorem 1.** Every $C_t^n$ admits a private pairing when
$$
t\geq 2\left\lceil \frac{73n}{50}\right\rceil.
$$

**Theorem 2.** For every real $M>16/11$, there is an integer
$N(M)$ such that every $C_t^n$ admits a private pairing whenever
$n\geq N(M)$ and $t\geq 2\lceil Mn\rceil$.
In particular, if $T(n)$ is the least integer $t_0$ such that every
$t\geq t_0$ admits a private pairing, then
$$
\limsup_{n\to\infty}\frac{T(n)}n
\leq \frac{32}{11}=2.909090\ldots .
$$

Theorems 1 and 2 give separate finite and asymptotic sufficient
conditions. In both ranges the balanced upper chromatic number
is therefore exactly
$$
\overline{\chi}_b(C_t^n)=
\frac{3t^n-(t+2)^n}{2}.
\tag{1}
$$
A balanced coloring here is a partition into nonempty color
classes of sizes differing by at most one, with no line receiving
pairwise different colors.

We explain the equivalence and the prior results to distinguish
the improvement from known bounds. The number of lines is
$$
L=\frac{(t+2)^n-t^n}{2}.
$$
Indeed, for $s\geq 1$ varying coordinates there are
$\binom ns t^{n-s}2^{s-1}$ lines: select the support, fix
the constant coordinates, and specify the directions up to
simultaneous reversal. The count gives the necessary condition
$$
t^n\geq 2L,\qquad
t\geq \left\lceil \frac{2}{2^{1/n}-1}\right\rceil .
\tag{2}
$$
A pairing has exactly $L$ disjoint doubletons and leaves the
remaining points as singletons. Coloring each such class
differently gives $t^n-L$ colors. Conversely, under (2), a
balanced coloring with more than $t^n-L$ colors would use only
singletons and doubletons, with fewer than $L$ doubletons.
Since two distinct points lie together in at most one full line,
this cannot block every rainbow line. At equality there are
exactly $L$ doubletons (including the case $t^n=2L$). Each line
must contain one and each doubleton must block a different line:
this is a private pairing. Thus (1) and private pairing are
equivalent throughout the range (2).

The 2024 conference paper [1] proves (1) for $t\geq 4n-2$.
Its prose preceding Conjecture 1 gives the threshold
$2/(2^{1/n}-1)$; the printed inequality in the numbered
conjecture omits the factor two. The subsequent expanded
paper [2], p. 15, Conjecture 8, gives the corrected statement
(1) under (2), for $n\geq 2$. Its Corollary 3 gives the upper
bound in that range; Section 3 uses double matchings to obtain
the lower bound. Theorem 2 is the $4n-2$ sufficient condition.
The low-dimensional cases at and above (2) include $n=2,3$.
Theorem 7 of [2] gives the separate even-side lower bound
$(t/2)^n+\lfloor t/4\rfloor^n$, not the sharp expression
in this note.

There is an older, stronger bound that is essential to a
comparison. Beck [3], Open Problem 34.1(b), pp. 463--464,
states the Hales--Jewett pairing problem with exactly the
counting condition (2). Section 48, pp. 634--635, presents
Richard Schroeppel's Fractional Pairing Theorem: a sufficient
side length is $3n$ for even dimension $n$, and $3n-1$ for
odd dimension $n$. The stronger bound is stated there,
with details left as Exercise 48.1 on p. 638. The same
section's Lemma 1 supplies the extensions in side length.
We credit this older bound, rather than comparing only to
$4n-2$. Golomb--Hales [4], p. 168, distinguishes a private
pairing from the more general possibility of drawing the game.
In addition to the explicit $5^2$ and $8^3$ pairings, p. 174
reports pairings for $11^4$ and $14^5$. Together with the
older padding and Schroeppel bounds, these cover all
dimensions through five at and above (2). Neither theorem
here is a claim to these low-dimensional cases.

The linear asymptotic counting lower bound is
$2/\log 2=2.885390\ldots$, so our asymptotic improvement
over the previously stated coefficient $3$ is strict but leaves
a gap. In fact
$$
\frac{2}{\log 2}\leq
\liminf_{n\to\infty}\frac{T(n)}{n}
\leq \limsup_{n\to\infty}\frac{T(n)}{n}
\leq \frac{32}{11}<3.
$$
This is not the ordinary Hales--Jewett Ramsey theorem on
combinatorial lines, nor a claim about all drawing strategies.
Christofides [5] refutes Patashnik's stronger ratio conjecture
for sets of points, but that does not give a counterexample
to the pairing conjecture in the range (2). His Section 2
discusses this distinction and gives counterexamples to the
ratio conjecture by dimensions of order at most $t\log t$.
The arithmetic ceiling equality with
$\lfloor 2n/\log 2\rfloor$ discussed in [4] is another
distinct question.

## 2. Reflection reduction and matching

First take $t=2m$. Fold the two entries $j$ and $2m+1-j$,
for $j\in[m]$, to the symbol $j$. A folded point is a word
in $[m]^n$. A folded line is a template in
$([m]\cup\{*\})^n$ with a nonempty star set. It may be
filled by any single symbol $j\in[m]$ used simultaneously
in all star coordinates. Each template has $2^{n-1}$ full
geometric lines above it and each word has $2^n$ geometric
points above it. These counts follow by choosing the signs
of the fixed coordinates and the varying directions, identifying
opposite directions. The reflection correspondence between
geometric and combinatorial lines is already used by Christofides
[5, Section 2, end]; we do not claim it as new.

Assign to every template a probability distribution on its
$m$ fillings. Call the load of a word the sum of the assigned
probabilities of filling each incident template to obtain that
word. If every load is at most one, then each family of
templates has at least as many possible filled words as
templates: sum the assigned probabilities and then bound
the contributions word by word. Hall's marriage theorem
gives a distinct word for each template.

For any template assigned a word via symbol $j$, every
geometric line above it contains two points above that word.
They are obtained by opposite choices of the varying parameter
within the pair $\{j,2m+1-j\}$. The $2^{n-1}$ geometric
lines above the template use disjoint such pairs: for any
geometric point with the folded word and that star set,
the fixed coordinates and the signs of its varying coordinates
determine the unique incident geometric line above the template.
Different templates have distinct assigned words, hence disjoint
point sets. This proves the required private pairing.

Equivalently, the distributions lift to the usual fractional
pairing (give the probability of a symbol to each of its two
points on a geometric line); the point capacities are then
the same folded word loads. The conversion from a fractional
pairing to an integral pairing is the classical Hall argument
in [3, Section 48].

For an odd side $2m+1$, partition the points by the set $J$
of their coordinates equal to the center $m+1$. On each
layer the other coordinates range over the $2m$ noncentral
entries, with the order-preserving compression to $[2m]$
respecting reflection. To pair a full line, use only its
noncentral parameter values. The layer $J$ then consists
exactly of the line's fixed center coordinates; its remaining
coordinates form a full even-side line in that layer. Thus
even-side pairings in every dimension at most $n$ give an
odd-side pairing. A pairing in dimension $n$ also gives
one in any lower dimension by restriction to a coordinate
section (the full lines in that section already have their
two assigned points there). The dimension-zero layer has
no lines. This is also the even-to-odd extension in the
older Schroeppel padding lemma.

It now suffices to construct the probability distributions
for even side lengths.

## 3. A finite polynomial certificate for Theorem 1

Let $m/n\geq 73/50$. If a template has $d$ stars and symbol
$j$ occurs $b_j$ times in its fixed coordinates, assign
probability proportional to the following weight:
$$
\begin{array}{c|ccccc}
 & b_j=0 & b_j=1 & b_j=2 & b_j=3 & b_j\geq4\\ \hline
 d=1 &1&13/20&11/20&0&0\\
 d=2 &1&3/20&9/20&0&0\\
 d\geq3 &1&0&0&0&0 .
\end{array}
\tag{3}
$$
Denote these weights by $w_d(b_j)$. Since $m>n$, every
template has at least one empty symbol, so its normalization
is positive.

At a fixed word let $a_j$ denote the multiplicity of symbol
$j$ (including zeros), let $k$ be the number of nonempty
symbols, and put
$$
W_d=\sum_{j=1}^m w_d(a_j).
$$
Every incident template with $d$ stars that fills to this
word has its star set in the positions of a single symbol
$j$ with $a_j\geq d$. There are $\binom{a_j}d$ such
templates. In each the normalization is
$W_d+w_d(a_j-d)-w_d(a_j)$. The total word load is thus
$$
\sum_{d=1}^n\sum_{j:a_j\geq d}
\binom{a_j}d\,
\frac{w_d(a_j-d)}
{W_d+w_d(a_j-d)-w_d(a_j)}.
\tag{4}
$$
If the numerator weight is positive, then
$w_d(a_j-d)\geq w_d(a_j)$. For $d=1$ this follows by
monotonicity. For $d=2$ the only positive cases are
$a_j=2,3,4$, and for $d\geq3$ the only positive case is
$a_j=d$. Thus every active denominator in (4) is at
least $W_d$.

Let $f_h$ be the number of symbols of multiplicity $h$
divided by $n$, for $h\geq1$. Then $\sum_h h f_h=1$.
Set $z=m/n-\sum_h f_h$. Evaluating the binomial
coefficients in (4) using (3), and the denominator lower
bound just proved, gives the load upper bound
$$
\frac{f_1+(13/10)f_2+(33/20)f_3}
 {z+(13/20)f_1+(11/20)f_2}
+
\frac{f_2+(9/20)f_3+(27/10)f_4}
 {z+(3/20)f_1+(9/20)f_2}
+
\frac{\sum_{h\geq3}f_h}{z}.
\tag{5}
$$
For the third term, each multiplicity $h\geq3$ contributes
only when all its $h$ positions are stars. The denominators
are positive.

Write
$$
x_h=h f_h\quad (1\leq h\leq4),\qquad
x_5=\sum_{h\geq5}h f_h .
$$
These are nonnegative and sum to one. Since
$\sum_{h\geq5} f_h\leq x_5/5$, we can conservatively
replace the entire tail of the occupancy counts by $x_5/5$
at multiplicity five. This increases the third numerator and
decreases, or leaves unchanged, all denominators. Also reducing
$m/n$ to $M_0=73/50$ can only decrease the denominators.
Define the homogeneous linear forms
$$
\begin{aligned}
 Z&=\sum_{h=1}^5(M_0-1/h)x_h,\\
 A&=Z+(13/20)x_1+(11/40)x_2,\\
 B&=Z+(3/20)x_1+(9/40)x_2,\\
 C&=x_1+(13/20)x_2+(11/20)x_3,\\
 D&=x_2/2+(3/20)x_3+(27/40)x_4,\\
 H&=x_3/3+x_4/4+x_5/5 .
\end{aligned}
$$
It follows that (5) is bounded by $C/A+D/B+H/Z$.
Here $A,B,Z>0$ on the simplex. To prove the total load
at most one, it is enough to show
$$
ZAB-CBZ-DAZ-HAB\geq0 .
\tag{6}
$$

We give an exact certificate of (6) on the whole simplex,
not numerical samples. Multiply the cubic on the left
of (6) by $600^3$ and denote the resulting integer
polynomial by $P$. The coefficients of each of
$600Z,600A,600B,600C,600D,600H$ are integers. Explicitly,
their coefficient vectors in order $x_1,\ldots,x_5$ are
$$
\begin{aligned}
 600Z&:(276,576,676,726,756),\\
 600A&:(666,741,676,726,756),\\
 600B&:(366,711,676,726,756),\\
 600C&:(600,390,330,0,0),\\
 600D&:(0,300,90,405,0),\\
 600H&:(0,0,200,150,120).
\end{aligned}
$$
The polynomial
$$
P(x)(x_1+x_2+x_3+x_4+x_5)^{11}
\tag{7}
$$
has every degree-14 monomial coefficient strictly positive.
The accompanying standalone integer-arithmetic code constructs
$P$ from the six forms by exact convolution, then repeats
convolution with the five unit monomials eleven times. It
checks all $\binom{18}{4}=3060$ monomial coefficients:
the minimum is $6667056$ and the maximum is
$2399837379693600$. This is a finite exhaustive
certificate of the polynomial assertion. Since the variables
are nonnegative and not all zero, (7) is positive there.
On the simplex the added factor equals one. Consequently
(6) holds strictly, and every word has load less than one.
This proves the folded matching for $m\geq73n/50$.
The reflection reduction proves Theorem 1, including odd
sides. No exhaustive enumeration of cubes in unbounded
dimension is required.

## 4. An analytic distribution for Theorem 2

Here we use a different probability distribution, with a
bound depending just on the number of occupied symbols.
Fix a real $M$ with
$$
\frac{16}{11}< M<\frac32 .
$$
It suffices to prove the even-side result $m\geq Mn$ for
large $n$ in this interval: a larger $M$ only weakens the
sufficient condition.

For a template with $s\geq1$ stars and $r$ occupied fixed
symbols of multiplicities $b_1,\ldots,b_r$, choose among
occupied symbols with probabilities
$$
\frac{2\theta_r}{r\binom{b_j+s}{s}},
\qquad 1\leq j\leq r.
\tag{8}
$$
Distribute the remaining probability uniformly among the
$m-r$ empty symbols. Here the parameters
$0\leq\theta_r\leq3/5$ will be chosen below. If $r=0$,
use all symbols uniformly. The sum in (8) is at most
$\theta_r$, since all the binomial coefficients in (8)
are at least two. Thus these are valid probability distributions.

Consider a word with $k$ nonempty symbol classes of sizes
$a_1,\ldots,a_k$ summing to $n$. An incident template can
be obtained by removing all or a proper nonempty subset of
one class and replacing the removed positions with stars.
The two cases have respective loads as follows.

For a whole-class removal of class $i$ the chosen filling
is empty in that template, and $r=k-1$. Summing over
the $k$ possible removed classes, for $k\geq2$ the
whole-class contribution is
$$
\frac{k-
 \dfrac{2\theta_{k-1}}{k-1}
 \displaystyle\sum_{i\neq j}
 \binom{a_i+a_j}{a_i}^{-1}}
 {m-k+1}.
\tag{9}
$$
For positive integers $a,b$ we have
$$
\binom{a+b}{a}^{-1}\geq
 \frac12-\frac{a+b-2}{6}.
\tag{10}
$$
When $a+b\geq5$ the right side is nonpositive; otherwise
one checks $(a,b)=(1,1),(1,2),(2,2),(1,3)$ up to
order. Summing (10) over ordered pairs yields
$$
\sum_{i\neq j}\binom{a_i+a_j}{a_i}^{-1}
\geq (k-1)\frac{5k-2n}{6}.
$$
Thus (9) is bounded by
$$
\frac{k-\theta_{k-1}(5k-2n)/3}{m-k+1}.
\tag{11}
$$

In a proper nonempty subset removal in class $i$ with
size $s<a_i$, the chosen symbol is already occupied
and $r=k$. Exactly $\binom{a_i}{s}$ such removals
are possible, and (8) assigns each probability
$2\theta_k/(k\binom{a_i}{s})$. Their sum over all
$s\in[1,a_i-1]$ and all $i$ is exactly
$$
\frac{2\theta_k(n-k)}{k}.
\tag{12}
$$
Adding (11) and (12), we need to prove that
$$
\frac{k-\theta_{k-1}(5k-2n)/3}{m-k+1}
+\frac{2\theta_k(n-k)}{k}\leq1 .
\tag{13}
$$
If $k=1$, the whole-class removal contributes $1/m$ and
the proper-subset contribution is (12); our choice will have
$\theta_1=0$ for all sufficiently large $n$, giving the
desired bound directly.

For $k\geq2$ we choose the parameters using a function
of $x=k/n$. Define for $0<x\leq1$
$$
B_M(x)=\frac{5x-2}{3}
 -\frac{2(M-x)(1-x)}{x},\qquad x_0=M/2 .
$$
A direct calculation gives
$$
B_M(x_0)=\frac{11M-16}{6}>0 .
$$
Choose a real $\delta\in(0,x_0)$ sufficiently small that
$B_M(x)>0$ on $[x_0-\delta,x_0]$, which is possible
by continuity. Let
$$
\theta(x)=
\begin{cases}
 0,&0\leq x\leq x_0-\delta,\\
 (3/5)(x-x_0+\delta)/\delta,&x_0-\delta<x<x_0,\\
 3/5,&x_0\leq x\leq1.
\end{cases}
$$
Set $\theta_r=\theta(r/n)$. The function is Lipschitz
with constant $K=3/(5\delta)$. We first verify that
$$
G(x)=\theta(x)B_M(x)-2x+M
$$
is strictly positive for $0<x\leq1$. On
$0<x\leq x_0-\delta$, the first term vanishes and
$G(x)\geq2\delta$. On the ramp below $x_0$, the
last two terms are positive and the first is nonnegative.
At $x_0$ the first term is strictly positive. On
$[x_0,1]$ we have $\theta(x)=3/5$ and
$$
xG(x)=-\frac{11}{5}x^2+
 \left(\frac{11M}{5}+\frac45\right)x-\frac{6M}{5}.
\tag{14}
$$
This quadratic is concave. Its value at $x_0$ is
$(3/5)x_0 B_M(x_0)>0$ and its value at $1$ is
$M-7/5>0$. It is therefore positive throughout
this closed interval. The product $\theta(x)B_M(x)$
is identically zero near $0$, so $G$ has a continuous
extension with $G(0)=M$. We conclude that
$$
\gamma=\min_{0\leq x\leq1}G(x)>0.
\tag{15}
$$

Now return to the finite inequality (13). Its first numerator
is nonnegative: $(5k-2n)/3\leq k$ and
$\theta_{k-1}\leq3/5$. Thus replacing the denominator
$m-k+1$ by $n(M-x)$ can only increase the left
side. The resulting sufficient inequality for (13) is
$$
2x-M\leq
\theta_{k-1}\frac{5x-2}{3}
-\theta_k\frac{2(M-x)(1-x)}{x}.
\tag{16}
$$
The right side differs from $\theta(x)B_M(x)$ by
at most $K/n$, since
$|\theta((k-1)/n)-\theta(k/n)|\leq K/n$ and
$|(5x-2)/3|\leq1$. For all $n>K/\gamma$, (15)
implies (16). Also $\theta_1=0$ once
$1/n\leq x_0-\delta$. All words therefore have
load at most one. This proves the even-side bound and,
by the reflection reduction and padding, Theorem 2.
Because $M$ can be arbitrarily close to $16/11$
from above, the stated limiting upper bound follows.

For a fully explicit illustration of the analytic proof,
take $M=182/125=1.456$ and $\delta=1/4000$.
The derivative
$B_M'(x)=-1/3+2M/x^2$ is positive on $(0,1]$.
We have $B_M(x_0-\delta)=16021/11644000>0$.
On the lower half of the ramp, $M-2x\geq\delta$;
on the upper half, $\theta(x)\geq3/10$ and
$B_M(x)\geq B_M(x_0-\delta)$. On $[x_0,1]$,
(14) and $x\leq1$ give
$G(x)\geq\min\{(3/5)x_0 B_M(x_0),M-7/5\}$.
Together these estimates give $\gamma\geq1/4000$ and
$K=2400$. Thus $n\geq 9600001$ is a sufficient
explicit dimension threshold for this choice of $M$.
This example is not an optimized finite cutoff.

## 5. Scope of the exact verifier

The finite certificate (7) is reproduced by the code below
and by the separate identical `verify.py`. It requires
only the Python standard library. In addition to the complete
integer coefficient test, the code checks the actual occupancy
loads and their relaxation for all integer partitions through
dimension 15, the four nontrivial cases of (10), and the
rational constants of the analytic example. Those small checks
are illustrative; the mathematical load arguments establish
the unbounded dimension assertions. The computationally certified
polynomial assertion is over the entire five-variable nonnegative
simplex. The asymptotic result is analytic.

```python
#!/usr/bin/env python3
"""Exact certificate and illustrative checks for the pairing bounds."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb

# Homogeneous polynomial arithmetic: exponent tuples of length five.
units = [tuple(int(i == j) for i in range(5)) for j in range(5)]


def linear(values):
    scaled = [600 * v for v in values]
    assert all(v.denominator == 1 for v in scaled)
    return {u: int(v) for u, v in zip(units, scaled) if v}


def add(*polys):
    result = defaultdict(int)
    for poly in polys:
        for e, c in poly.items():
            result[e] += c
    return dict(result)


def neg(poly):
    return {e: -c for e, c in poly.items()}


def mul(p, q):
    result = defaultdict(int)
    for a, b in p.items():
        for c, d in q.items():
            result[tuple(i+j for i, j in zip(a, c))] += b*d
    return dict(result)


M = F(73, 50)
z = [M-F(1, j) for j in range(1, 6)]
Z = linear(z)
A = linear([z[0]+F(13, 20), z[1]+F(11, 40), *z[2:]])
B = linear([z[0]+F(3, 20), z[1]+F(9, 40), *z[2:]])
C = linear([F(1), F(13, 20), F(11, 20), F(0), F(0)])
D = linear([F(0), F(1, 2), F(3, 20), F(27, 40), F(0)])
H = linear([F(0), F(0), F(1, 3), F(1, 4), F(1, 5)])
P = add(mul(mul(Z, A), B), neg(mul(mul(C, B), Z)),
        neg(mul(mul(D, A), Z)), neg(mul(mul(H, A), B)))
assert len(P) == comb(7, 4) and all(sum(e) == 3 for e in P)
print("Cubic terms:", len(P), "minimum coefficient:", min(P.values()))
S = {u: 1 for u in units}
for _ in range(11):
    P = mul(P, S)
assert len(P) == comb(18, 4) == 3060
assert all(sum(e) == 14 and c > 0 for e, c in P.items())
assert min(P.values()) == 6667056
assert max(P.values()) == 2399837379693600
print("Degree-14 certificate:", len(P), "positive coefficients;",
      "min =", min(P.values()), "max =", max(P.values()))


# Check actual point loads, aggregating all multiplicity partitions.
# These finite checks illustrate the proof, not replace it.
def partitions(n, upper=None):
    if not n:
        yield ()
        return
    if upper is None:
        upper = n
    for k in range(min(n, upper), 1-1, -1):
        for tail in partitions(n-k, k):
            yield (k,)+tail


def weight(d, a):
    if d == 1:
        return (F(1), F(13, 20), F(11, 20))[a] if a < 3 else F(0)
    if d == 2:
        return (F(1), F(3, 20), F(9, 20))[a] if a < 3 else F(0)
    return F(int(a == 0))


def actual_load(parts, m):
    load = F(0)
    n = sum(parts)
    k = len(parts)
    for d in range(1, n+1):
        denom = m-k+sum(weight(d, a) for a in parts)
        for a in parts:
            if a >= d:
                w = weight(d, a-d)
                if w:
                    assert w >= weight(d, a)
                    load += comb(a, d)*w/(denom+w-weight(d, a))
    return load


def relaxed_load(parts, m):
    n = sum(parts)
    x = [F(j*parts.count(j), n) for j in range(1, 5)]
    x.append(F(sum(a for a in parts if a >= 5), n))
    assert sum(x) == 1
    z = sum((F(m, n)-F(1, j))*x[j-1] for j in range(1, 6))
    a = z+F(13, 20)*x[0]+F(11, 40)*x[1]
    b = z+F(3, 20)*x[0]+F(9, 40)*x[1]
    c = x[0]+F(13, 20)*x[1]+F(11, 20)*x[2]
    d = x[1]/2+F(3, 20)*x[2]+F(27, 40)*x[3]
    h = x[2]/3+x[3]/4+x[4]/5
    return c/a+d/b+h/z


tested = 0
for n in range(1, 16):
    m = (73*n+49)//50
    for parts in partitions(n):
        assert actual_load(parts, m) <= relaxed_load(parts, m) < 1
        tested += 1
print("Illustrative exact occupancy checks:", tested, "partitions, n=1..15")

# The reciprocal-binomial estimate reduces to four small cases;
# if a+b >= 5 its right-hand side is nonpositive.
for a, b in [(1, 1), (1, 2), (2, 2), (1, 3)]:
    assert F(1, comb(a+b, a)) >= F(5-a-b, 6)
for a in range(1, 40):
    assert sum(F(comb(a, d), comb(a, d)) for d in range(1, a)) == a-1

# Exact sample of the analytic argument, M=182/125 > 16/11.
# B(x) is increasing on (0,1], and G has positive margin as proved.
M = F(182, 125)
delta = F(1, 4000)
x0 = M/2
lo = x0-delta


def bracket(x):
    return (5*x-2)/3-2*(M-x)*(1-x)/x


assert bracket(x0) == (11*M-16)/6 > 0
assert bracket(lo) == F(16021, 11644000) > 0
assert M-F(7, 5) > 0
gamma = min(delta, F(3, 10)*bracket(lo),
            F(3, 5)*x0*bracket(x0), M-F(7, 5))
lipschitz = F(3, 5)/delta
assert gamma == delta and lipschitz == 2400
assert lipschitz/F(9600001) < gamma
print("Illustrative analytic M=182/125: margin >=", gamma,
      "; Lipschitz =", lipschitz)
print("All exact arithmetic checks passed.")
```

## References

[1] G. Araujo-Pardo, S. Fernández-Merchant, A. Hansberg,
D. Lara, A. Montejano and D. Oliveros,
*The exact balanced upper chromatic number of the n-cube over t
elements*, Proceedings of the 36th Canadian Conference on
Computational Geometry (CCCG 2024), pp. 159--165.
Conjecture 1 on p. 164 and preceding prose.
<https://www.cccg.ca/proceedings/2024/CCCG_2024_proceedings.pdf#page=174>.

[2] G. Araujo-Pardo, S. Fernández-Merchant, A. Hansberg,
D. Lara, A. Montejano and D. Oliveros,
*The balanced upper chromatic number of linear hypergraphs and
the n-cube over t elements*, arXiv:2608.12516v1
(12 August 2026), Corollary 3, Section 3, Theorem 2,
Theorem 7 and Conjecture 8 (p. 15).
<https://arxiv.org/abs/2608.12516v1>,
<https://arxiv.org/pdf/2608.12516v1>.

[3] J. Beck, *Combinatorial Games: Tic-Tac-Toe Theory*,
Cambridge University Press, 2008.
DOI <https://doi.org/10.1017/CBO9780511735202>.
Open Problem 34.1(b), pp. 463--464, and Section 48,
Schroeppel's Fractional Pairing Theorem, pp. 634--635,
Exercise 48.1 and Lemma 1, p. 638.
<https://www.cs.umd.edu/~gasarch/COURSES/752/S22/Combgamesttt.pdf>.

[4] S. W. Golomb and A. W. Hales, *Hypercube Tic-Tac-Toe*,
in More Games of No Chance, MSRI Publications, vol. 42,
2002, pp. 167--182. Counting and stronger pairing problem,
p. 168; known low-dimensional pairings and reported
dimensions four and five, pp. 171--174.
<https://library.slmath.org/books/Book42/files/golomb.pdf>.

[5] D. Christofides, *Induced lines in Hales-Jewett cubes*,
Journal of Combinatorial Theory, Series A 114(5) (2007),
906--918. DOI <https://doi.org/10.1016/j.jcta.2006.10.004>.
Conjectures 1 and 2, Theorem 3 and Section 2 end
(reflection correspondence).
<https://studylib.net/doc/12840592/induced-lines-in-hales-jewett-cubes-demetres-christofides>
(author manuscript text).

[6] A. W. Hales and R. I. Jewett, *Regularity and positional
games*, Transactions of the American Mathematical Society
106(2) (1963), 222--229.
DOI <https://doi.org/10.1090/S0002-9947-1963-0143712-1>.
Historical reference; the precise stronger pairing formulation
used here is sourced to [3--5].

The source and priority screening was bounded: primary and
author versions, the cited older pairing results, and targeted
current academic and GitHub searches. No same-core statement of
the coefficients $73/25$ or $32/11$ was found in this screening.
This is not an assertion of absolute priority or acceptance by
the original authors.
