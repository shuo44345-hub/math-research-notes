---
title: "A ternary-phase bound for sum-intersecting families"
date: "2 January 2027"
---

# Abstract

Berger and Mani [1, Conjecture 1.2] conjectured that a sum-intersecting
family of subsets of the first $n$ positive integers has density at most
$1/4$. They established the upper bound $8/25$. We improve it to $4/13$
by finding a new feasible choice of the two coefficients in their
Fourier linear-programming bound. The essential additional estimate
uses three translated phases of the middle-third circle interval,
split according to divisibility by three. One four-element case uses
the sizes of individual ternary cells. The proof is uniform in $n$ and
does not require a computation over sets of bounded integer values.
The conjectured $1/4$ bound remains unresolved here.

This is an AI-assisted mathematical research note. The accompanying
standard-library Python verifier checks exact illustrative instances and
the finite algebra of the phase argument. The theorem is proved
analytically; it is not inferred from the finite checks. No absolute
priority or external peer review is asserted.

# 1. Statement and previous bounds

Write $[n]=\{1,\ldots,n\}$ for $n\geq 1$. A family
$\mathcal F\subseteq 2^{[n]}$ is *sum-intersecting* when, for every
$A,B\in\mathcal F$, including $A=B$, there are $x,y,z\in A\cap B$ such
that $x+y=z$. Repeated elements are allowed, in particular $x=y$.
Thus for $n\geq 2$ the family of sets containing $\{1,2\}$ has density
$1/4$. Berger and Mani's conjecture is that no larger density is
possible [1, Definition 1.1 and Conjecture 1.2]. Their Theorem 1.3 gives
the density bound $8/25=0.32$.

**Theorem.** For every $n\geq1$ and every sum-intersecting family
$\mathcal F\subseteq 2^{[n]}$,
$$
|\mathcal F|\leq \frac4{13}2^n .
$$
In particular $4/13<8/25$ (the difference is $4/325$).

The linear-programming reduction and pair-measure identity below
are not new. We use the old middle-third sum-free distribution and
a different estimate of its zero-hit and one-hit probabilities.
The three-phase translation identity itself occurs in Shakan's
proof of a different sum-free-subset result [2, Lemma 2]. The
individual-cell measure estimate adapts the Bohr-set covering argument
of [1, Lemma 2.15].

# 2. The Fourier bound

For a finite set $T$ of positive integers and uniform $\alpha$ on the
circle $\mathbb R/\mathbb Z$, set
$$
D_T(\alpha)=\{t\in T:\{\alpha t\}\in[1/3,2/3)\},
\qquad
X_T=|D_T(\alpha)|,
\qquad
p_j(T)=\Pr(X_T=j).
$$
Here $\{u\}$ denotes fractional part. Every $D_T(\alpha)$ is sum-free:
two residues in the half-open middle third have a sum modulo one
outside that interval. Each individual positive integer is selected
with probability $1/3$, whence $\mathbb E X_T=|T|/3$.

The following is precisely the two-coefficient version of the
Berger--Mani bound [1, Lemma 2.2]. Use positive constants $a,b$ and
define
$$
\mu(T)=(-1)^{|T|}(a p_0(T)-b p_1(T)).
$$
If $\mu(T)\geq-1$ for every $T\subseteq[n]$, then
$$
|\mathcal F|2^{-n}\leq\frac1{1+a}.
$$

Here is a short justification, recording the normalization. Identify
subsets of $[n]$ with elements of the group $\mathbb F_2^n$. Use the
normalized real Fourier transform
$$
\widehat g(T)=2^{-n}\sum_{x\in\mathbb F_2^n}
                  g(x)(-1)^{|x\cap T|}.
$$
For each fixed sum-free $D\subseteq[n]$, consider the function
$h_D(U)=a\mathbf1_{\{U=\varnothing\}}-
b\mathbf1_{\{|U|=1\}}$ on the subsets of $D$. Its expansion in the
character basis has the form
$$
h_D(U)=\sum_{V\subseteq D}\gamma_{D,V}(-1)^{|U\cap V|}.
$$
Consequently
$$
(-1)^{|T|}h_D(T\cap D)
=\sum_{V\subseteq D}\gamma_{D,V}
               (-1)^{|T\cap([n]\setminus V)|}.
$$
The inverse transform of each character on the right is supported on
the single subset $[n]\setminus V$. If $A,B$ both belong to a
sum-intersecting family, their symmetric difference cannot be
$[n]\setminus V$: their intersection would lie in the sum-free set
$V$. Thus every such character has zero pairing against
$\widehat f(T)^2$, where $f=\mathbf1_{\mathcal F}$. Averaging with
$D=D_{[n]}(\alpha)$ gives
$$
0=\sum_{T\subseteq[n]}\widehat f(T)^2\mu(T).
$$
This is also the convolution identity in [1, Lemma 2.4].
Write $\delta=|\mathcal F|2^{-n}$. By Parseval,
$\sum_T\widehat f(T)^2=\delta$ and
$\widehat f(\varnothing)=\delta$. Since $\mu(\varnothing)=a$,
the assumed eigenvalue lower bound implies
$$
0\geq a\delta^2-(\delta-\delta^2).
$$
For $\delta>0$ division by $\delta$ gives the claimed density bound;
the result is immediate when $\delta=0$.

We will prove feasibility for
$$
a=\frac94,\qquad b=\frac32 .
$$
The original published choice was $a=17/8$, $b=5/4$, which gives
$8/25$.

# 3. Odd cardinalities

We recall Shakan's two-point identity [2, Proposition 1], reproduced
also as [1, Theorem 2.5]. For distinct positive integers $x,y$ put
$$
e(x,y)=\frac{\chi(uv)}{uv},
\qquad u=\frac{x}{\gcd(x,y)},\quad v=\frac{y}{\gcd(x,y)},
$$
where the character $\chi$ modulo three takes values $0,1,-1$ on
the residue classes $0,1,2$ respectively. The joint selection
probability is
$$
q(x,y)=\Pr(x,y\in D_{\{x,y\}})=\frac19+\frac29 e(x,y).
$$
For completeness, the nonzero Fourier coefficients of the
middle-third indicator $g$ are
$\widehat g(j)=-\sin(2\pi j/3)/(\pi j)
=-\sqrt3\chi(j)/(2\pi j)$, and its zeroth coefficient is $1/3$.
After removing the common gcd, integration of $g(u\alpha)g(v\alpha)$
pairs only frequencies $v j$ and $-u j$. Parseval's identity for
these square-integrable circle functions and the absolutely
convergent product series give
$$
q(x,y)=\frac19+
\frac{3\chi(uv)}{4\pi^2uv}
     \sum_{j\in\mathbb Z\setminus\{0\}}\frac{\chi(j)^2}{j^2}
=\frac19+\frac29 e(x,y),
$$
since the sum is $8\pi^2/27$.

If $e(x,y)>0$, the product $uv$ is congruent to $1$ modulo three.
Since the two positive coprime integers $u,v$ are distinct, the
positive values of $e(x,y)$ belong to
$\{1/4,1/7,1/10,\ldots\}$. The value $1/4$ occurs precisely at
ratio $4$ or $1/4$; likewise $1/7$ requires ratio $7$ or $1/7$.

**Lemma 1.** If $|T|\geq3$, then $p_0(T)\leq4/9$.

*Proof.* By restricting to three elements it suffices to consider
$T=\{x,y,z\}$. Inclusion--exclusion and the three marginal
probabilities $1/3$ give
$$
p_0(T)=q(x,y)+q(x,z)+q(y,z)-p_3(T).
$$
We claim that
$$
e(x,y)+e(x,z)+e(y,z)\leq\frac12,
$$
apart from a dilation and permutation of $\{1,4,16\}$. Indeed, if
all three terms are at most $1/7$, their sum is at most $3/7$.
If exactly one equals $1/4$ and the other two are at most $1/7$,
they cannot both equal $1/7$: this would force the ratio of the
pair with value $1/4$ to be $1$ or $49$ (or its reciprocal), not
$4$ or $1/4$. Hence the sum is at most
$1/4+1/7+1/10<1/2$. If two terms equal $1/4$, the three numbers must
be a dilation of $\{1,4,16\}$.

Outside that exception, dropping $p_3(T)\geq0$ now gives
$p_0(T)\leq1/3+(2/9)(1/2)=4/9$. For the exception, dilation does
not change the distribution, so use $\{1,4,16\}$. The three pair
terms in the error sum are $1/4,1/4,1/16$; their joint probabilities
sum to $11/24$. Among points where $\alpha$ and $4\alpha$ are both
in the middle third, the two intervals are
$[1/3,5/12)$ and $[7/12,2/3)$, up to endpoints. On each interval
the $16\alpha$ condition has measure $1/24$; thus $p_3=1/12$
and $p_0=3/8<4/9$. This proves the lemma.

This estimate is sufficient for our purpose. The stronger sharp
upper bound $7/18$ is already stated, without proof, in
[1, Remark 2.10]; we make no claim of improving that assertion.

For odd $|T|\geq3$, Lemma 1 gives
$$
\mu(T)=-a p_0(T)+b p_1(T)\geq-\frac94\frac49=-1.
$$
When $|T|=1$, $p_0=2/3$, $p_1=1/3$, and
$\mu(T)=-(2a-b)/3=-1$. When $T=\varnothing$, $\mu(T)=a>-1$.

# 4. Even cardinalities: the ternary phases

For the remainder assume $|T|$ is positive and even. We must show that
$$
b p_1(T)-a p_0(T)\leq1 .
$$
Removing a common power of three leaves the distribution unchanged:
multiplication by any positive integer preserves Haar measure on the
circle. We therefore assume at least one member of $T$ is not
divisible by three.

Let $T_0$ consist of the members not divisible by three, and
$T_1$ of the remaining members. Write $u=|T_0|$. Consider the
three values of the angle
$$
\alpha,\quad \alpha+1/3,\quad \alpha+2/3
$$
on the circle. All elements of $T_1$ have the same selection status
at the three angles. Let $h$ be their common selected count.
Each member of $T_0$ is selected at exactly one of the three
angles, because its residue modulo three is a unit. If $n_0,n_1,n_2$
are the selected counts from $T_0$ at the three angles, then
$n_0+n_1+n_2=u$, and the full hit counts are $h+n_0,h+n_1,h+n_2$.

Let $g(t)=b\mathbf1_{\{t=1\}}-a\mathbf1_{\{t=0\}}$ for
nonnegative integers $t$. By translation invariance, the objective
equals the expected phase average
$$
G(\alpha)=\frac13\sum_{j=0}^2 g(h+n_j),
\qquad
\mathbb E G=b p_1(T)-a p_0(T).
$$
If $h\geq2$, this average is zero. If $h=1$, at most two of the
$n_j$ vanish because $u\geq1$, so $G\leq2b/3$.
If $h=0$ and $u\ne3$, the three counts cannot all equal one;
there are at most two one-count phases and the negative zero-count
terms can only decrease the average. Thus $G\leq2b/3=1$ whenever
$u\ne3$.

Only $u=3$ remains. In this case the bound for $h=0$ is $G\leq b$,
and the other two bounds are unchanged.

## 4.1. Three unit elements and at least three multiples of three

Suppose $u=3$ and $|T|\geq6$. Choose any triple $U\subseteq T_1$,
and write $Y=X_U$. The number $h$ of selected multiples of three
satisfies $h\geq Y$ pointwise. The function
$$
F(t)=\begin{cases}
  1 & t=0,\\
  2/3 & t=1,\\
  0 & t\geq2
\end{cases}
$$
is nonincreasing. The pointwise bounds above show that
$G\leq b F(h)\leq b F(Y)$. Let
$H_j=\Pr(Y=j)$ for $j=0,1,2,3$. Since $\mathbb E Y=1$ and the
probabilities sum to one,
$$
H_0=H_2+2H_3,\qquad
H_0+\frac23 H_1=\frac23-\frac13 H_2\leq\frac23.
$$
Consequently $\mathbb E G\leq2b/3=1$.

## 4.2. A ternary-cell measure bound

We next establish a measure bound used for the remaining four-element
case. Partition the circle, up to endpoints of measure zero, by the
ternary digit of each fractional part $\{t\alpha\}$, $t\in T$.
Specifically, a digit $d_t$ in $\{0,1,2\}$ places the fractional
part in $[d_t/3,(d_t+1)/3)$. The cells of this partition may be
disconnected. Nevertheless each has measure at most $p_0(T)/2$.

To see this, define the Bohr set
$$
B=\{\beta:\|t\beta\|\leq1/3\text{ for all }t\in T\}
$$
where $\|v\|$ is distance to the nearest integer. Its measure is
$p_0(T)$ because excluding the middle third is exactly this
condition up to endpoints. Choose one fixed $t_*\in T$, and
let
$$
B^+=B\cap\{\beta:\{t_*\beta\}\in[0,1/3]\}.
$$
Reflection on the circle gives $|B^+|=|B|/2$; boundary sets
have zero measure as $t_*>0$.

Given a nonempty cell $C$, select an angle $\alpha_*$ in its
closure minimizing the $t_*$ fractional coordinate within the
chosen closed ternary bin. More explicitly, take a sequence of
points of $C$ with $t_*$ fractional values tending to their
infimum; a convergent subsequence of angles yields $\alpha_*$,
with the chosen fractional representatives converging in
all the closed bins after a further subsequence. For every
$\alpha\in C$ the differences in these representatives are in
$[-1/3,1/3]$, and the difference for $t_*$ is in $[0,1/3]$.
It follows that $C-\alpha_*\subseteq B^+$ up to a null set.
This proves the measure bound. The argument is the same
individual-cell translation mechanism used in [1, Lemma 2.15].

For the elements congruent to $-1$ modulo three, replace the
assigned ternary digit $d_t$ by $2-d_t$. This does not change
which digit is the middle one, or the cell measure. With this
normalization the translation $\alpha\mapsto\alpha+1/3$ increases
the normalized digit of every element of $T_0$ by one modulo
three. All digits of $T_1$ stay fixed.

## 4.3. Three unit elements and one multiple of three

Here $|T|=4$ and $u=3$. There is one element of $T_1$.
Therefore $h=0$ with probability $2/3$, and $h=1$ with
probability $1/3$.

Among the angles with $h=0$, let $d,m,c$ be the masses
(probabilities in the whole circle, not conditional probabilities)
of the three patterns of normalized digits of the unit elements:
all distinct, exactly two equal, and all equal, respectively.
These events are invariant under the three-phase translation.
In these three cases, the unordered list of the low hit counts
$(n_0,n_1,n_2)$ is, respectively,
$(1,1,1)$, $(2,1,0)$, and $(3,0,0)$. In particular
$$
d+m+c=\frac23,\qquad p_0(T)=\frac{m+2c}{3}.
$$
The latter equality follows from the proportions of zero phases,
and from the fact there are no zero phases with $h=1$.

The all-distinct event contributing to $d$ consists of at most
twelve ternary cells: the three low normalized digits form one of
six permutations of $(0,1,2)$, and the high digit can be either
$0$ or $2$. Each cell has measure at most $p_0(T)/2$ by the
previous subsection, so
$$
d\leq6p_0(T).
$$

On $h=0$ the phase averages in the three cases are $b$,
$(b-a)/3$, and $-2a/3$ respectively. Using
$m=4/3-2d-3p_0(T)$, their contribution to the expected
objective is
$$
\begin{aligned}
b d+\frac{b-a}{3}m-\frac{2a}{3}c
 &=b d+\frac b3 m-a p_0(T)\\
 &=\frac b3d+\frac{4b}{9}-(a+b)p_0(T)\\
 &\leq\frac{4b}{9}+(b-a)p_0(T).
\end{aligned}
$$
On $h=1$ the average is at most $2b/3$, so its contribution
is at most $2b/9$. Combining the two contributions,
$$
\mathbb E G\leq\frac{2b}{3}+(b-a)p_0(T)
\leq\frac{2b}{3}=1,
$$
since $b<a$.

This completes the even case. Together with the odd case in
Section 3, we have $\mu(T)\geq-1$ for all $T$. Substitution
into the Fourier bound of Section 2 gives
$$
|\mathcal F|\leq\frac{1}{1+9/4}2^n=\frac4{13}2^n,
$$
as asserted.

# 5. Scope and references

The upper bound is universal in $n$ and uses the same notion of
sum-intersection as [1]. It does not establish the conjectural
$1/4$, a stability theorem, or an extremizer classification. It
also makes no separate claim about the distinct-sum or higher-sum
questions in [1, Section 3]. The earlier paper explicitly suggests
improving its numerical upper bound with stronger estimates; we
credit both that suggestion and its spectral framework. The
new conclusion here is the stated feasible pair and the resulting
all-$n$ numerical bound from the phase and cell analysis.

A bounded public search through 2 January 2027 found an existing
machine-checked partial claim in [3] for one three-element
Fourier-moment inequality in a different proposed reduction of
Conjecture 1.2. Its pinned status explicitly leaves other
cardinalities and the full conjecture open. We have not used its
weights or implementation. Our certificate uses only the two
coefficients in [1, Lemma 2.2], not that earlier partial result.
The searches did not identify the same universal $4/13$ estimate;
this is a bounded priority check, not an absolute priority claim.

[1] A. Berger and N. Mani, *On sum-intersecting families of positive
integers*, European Journal of Combinatorics 120 (2024), 103963.
[DOI](https://doi.org/10.1016/j.ejc.2024.103963).
[Author preprint arXiv:2304.14167v1](https://arxiv.org/pdf/2304.14167v1),
Definitions 1.1 and 2.1, Conjecture 1.2, Theorem 1.3, Lemma 2.2,
Proposition 2.3, Lemma 2.4, Theorem 2.5, Lemma 2.9,
Remark 2.10, Lemma 2.15 and Section 3.

[2] G. Shakan, *On the largest sum-free subset problem in the
integers*, [arXiv:2207.14210v1](https://arxiv.org/pdf/2207.14210v1)
(2022), Lemma 2 and Proposition 1, pp. 3--4. The three-phase
averaging identity and the formula for two distinct integers are
earlier results used here.

[3] karnati-praveen/open-maths-problems, 
[Berger--Mani Conjecture 1.2: Lean 4 proof of the three-element
Fourier-moment case](https://github.com/karnati-praveen/open-maths-problems/blob/2585580de7ea10c74af96b8935faa7b54ba69594/berger-mani-sum-intersecting-2304.14167/README.md),
pinned commit 2585580de7ea10c74af96b8935faa7b54ba69594,
status lines 1--12. This is cited for its reported partial scope,
not as an independently verified formal proof.

# Appendix A. Exact illustrative checks

The standalone verifier below uses integer arithmetic to compute
all ternary cells exactly on the common grid with denominator
$3\,\mathrm{lcm}(T)$. The circle is split into intervals by
the boundaries $j/(3t)$ for $t\in T$. On each open interval, all
digits are constant, and the midpoint determines them exactly.
Endpoints form a null set. The program checks the pair formula for
all unordered pairs in $[40]$, the exceptional triple
distribution, all nonempty subsets of $[12]$, the phase identity,
and the cell inequalities, as well as finite examples of the
abstract phase and probability-law algebra. Neither this grid
enumeration nor any floating-point computation is needed for
the uniform proof in the main text.

The code is also supplied as `verify.py` and can be run with
Python 3 using only its standard library.

```python
#!/usr/bin/env python3
"""Exact finite checks accompanying the analytic proof."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, lcm


def cells(S):
    # All ternary boundaries occur at j/(3*s). Integer common grid.
    D = 3 * lcm(*S)
    cuts = sorted({j * (D // (3 * s)) for s in S
                   for j in range(3 * s + 1)})
    out = defaultdict(int)
    for x, y in zip(cuts, cuts[1:]):
        digits = tuple(3 * ((s * (x + y)) % (2 * D)) // (2 * D)
                       for s in S)
        # Reflect digit for residue -1, so +1/3 cycles all unit digits.
        digits = tuple(2 - t if s % 3 == 2 else t
                       for s, t in zip(S, digits))
        out[digits] += y - x
    assert sum(out.values()) == D
    return D, out


def distribution(S):
    D, C = cells(S)
    ans = [0] * (len(S) + 1)
    for digits, weight in C.items():
        ans[digits.count(1)] += weight
    return tuple(Q(x, D) for x in ans)


def chi(t):
    return (0, 1, -1)[t % 3]


def pair_probability(x, y):
    d = gcd(x, y)
    u, v = x // d, y // d
    return Q(1, 9) + Q(2 * chi(u * v), 9 * u * v)


def orbit_counts(digits, S):
    return tuple(sum((t + j) % 3 == 1 if s % 3 else t == 1
                     for s, t in zip(S, digits))
                 for j in range(3))


def check_sets(a, b):
    cases = defaultdict(int)
    exceptional = 0
    for k in range(1, 13):
        for T in combinations(range(1, 13), k):
            S = T
            while all(s % 3 == 0 for s in S):
                S = tuple(s // 3 for s in S)
            D, C = cells(S)
            p = [0] * (k + 1)
            for digits, weight in C.items():
                p[digits.count(1)] += weight
            assert sum(i * p[i] for i in range(k + 1)) * 3 == k * D
            assert all(2 * mass <= p[0] for mass in C.values())
            assert all(sum(C.get(tuple((d + j) % 3 if s % 3 else d
                                       for s, d in zip(S, digits)), 0)
                           for j in range(3)) == 3 * mass
                       for digits, mass in C.items())
            raw = a * p[0] - b * p[1]
            assert (-1)**k * raw >= -D
            if k >= 3:
                assert p[0] <= Q(4, 9) * D
            u = sum(s % 3 != 0 for s in S)
            if k % 2 == 0 and u != 3:
                assert all(orbit_counts(digits, S).count(1) <= 2
                           for digits in C)
            if k == 4 and u == 3:
                exceptional += 1
                d = 0
                for digits, mass in C.items():
                    low = [t for s, t in zip(S, digits) if s % 3]
                    high = [t for s, t in zip(S, digits) if s % 3 == 0]
                    assert len(high) == 1
                    if high[0] != 1 and len(set(low)) == 3:
                        d += mass
                assert d <= 6 * p[0]
            cases[k] += 1
    print("Exact subset checks:", sum(cases.values()), "on [12]")
    print("Four-element exceptional cases:", exceptional)
    print("All cell, phase and eigenvalue checks passed.")


def main():
    a, b = Q(9, 4), Q(3, 2)
    assert (2 * a - b) / 3 == 1
    assert 1 / (1 + a) == Q(4, 13) < Q(8, 25)
    pairs = 0
    for x, y in combinations(range(1, 41), 2):
        assert distribution((x, y))[2] == pair_probability(x, y)
        pairs += 1
    print("Exact pair formula checks:", pairs)
    p = distribution((1, 4, 16))
    assert p == (Q(3, 8), Q(1, 3), Q(5, 24), Q(1, 12))
    print("Exceptional triple distribution:", ", ".join(map(str, p)))
    assert a * Q(4, 9) == 1
    laws = 0
    for y in range(31):
        for z in range(31):
            # Nonnegative probability laws of mean one on {0,1,2,3}
            # with denominator 30; check the exact identity.
            p2, p3 = Q(y, 30), Q(z, 30)
            p0 = p2 + 2 * p3
            p1 = 1 - p0 - p2 - p3
            if p1 >= 0:
                assert p0 + Q(2, 3) * p1 == Q(2, 3) - p2 / 3
                laws += 1
    print("High-triple probability laws:", laws)
    orbit_cases = 0
    for u in range(1, 25):
        for n0 in range(u + 1):
            for n1 in range(u - n0 + 1):
                n2 = u - n0 - n1
                for h in range(4):
                    x = (h + n0, h + n1, h + n2)
                    g = (b * x.count(1) - a * x.count(0)) / 3
                    if u != 3:
                        assert g <= 2 * b / 3
                    else:
                        assert g <= (b if h == 0 else
                                     2 * b / 3 if h == 1 else 0)
                    orbit_cases += 1
    print("Orbit composition checks:", orbit_cases)
    check_sets(a, b)
    print("All illustrative checks passed (exact arithmetic).")
    print("Universal density bound: 4/13 < 8/25.")


if __name__ == "__main__":
    main()
```
