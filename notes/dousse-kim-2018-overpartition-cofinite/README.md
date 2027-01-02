---
title: "Cofinite unimodality of overpartition Gaussian polynomials"
date: "2027-01-02"
---

## Abstract

We prove that the overpartition analogue of the Gaussian polynomial is unimodal in its weight variable for all but finitely many positive rectangle dimensions. This is an asymptotic resolution of Dousse and Kim's Conjecture 7.2, not a proof for every rectangle. More explicitly, we establish unimodality when the shorter side is at most $12$, with an exact integer certificate for widths $4$ through $12$ and no bound on the longer side. For arbitrary width $m\ge5$ and height $n\ge m^{5m^2}$ we give a separate effective analytic proof. Finally, a uniform argument establishes unimodality whenever both dimensions are sufficiently large, with no restriction on their ratio. This last threshold is not evaluated numerically. Together the results leave only a finite, not yet exhausted, set of possible exceptions.

## 1. Problem, prior results, and reduction

An overpartition is an ordinary integer partition in which one occurrence of each distinct positive part size may be specially marked. Write $P_{m,n}(q)$ for the weight generating polynomial of overpartitions with at most $n$ parts and largest part at most $m$. The empty overpartition contributes $1$. The symmetry $P_{m,n}=P_{n,m}$ follows from the conjugation result in Dousse and Kim [1, Section 1], or from the symmetric multinomial formula below. We henceforth take $1\le m\le n$.

Dousse and Kim introduced these polynomials in [2]. The unimodality question appears in Dousse's 2015 thesis [3, Conjecture 14.17, p. 274] and in the joint article [1, Conjecture 7.2, arXiv version p. 18]. The question is whether the coefficient sequence of $P_{m,n}(q)$ is unimodal for every positive $m,n$. Unimodality is weak: nondecreasing up to some index and nonincreasing thereafter.

For $a\ge0$ put $(q)_a=\prod_{i=1}^a(1-q^i)$, with empty product $1$. Use the standard notation

$$
{a\brack b}_q=\frac{(q)_a}{(q)_b(q)_{a-b}},\qquad
{a+b+c\brack a,b,c}_q
=\frac{(q)_{a+b+c}}{(q)_a(q)_b(q)_c}.
$$

By [1, Theorem 2.2 and Eq. (2.2)],

$$
P_{m,n}(q)=\sum_{j=0}^m q^{j(j+1)/2}
{m+n-j\brack j,m-j,n-j}_q.
$$

Equivalently its summand indexed by $j$ is

$$
Q_j(q)=q^{j(j+1)/2}{m\brack j}_q{m+n-j\brack m}_q.
$$

These summands are shifts of symmetric unimodal $q$-multinomials, the classical result already invoked in [1, Section 7, Remark 1]. No new unimodality for an individual summand is claimed. The smallest and largest exponents of $Q_j$ are $j(j+1)/2$ and $mn-j(j-1)/2$. Its center is

$$
\mu_j=\frac{mn+j}{2}.
$$

The centers differ, so unimodality of their sum is not automatic. The distinct Conjecture 7.1 of [1] concerns the bivariate polynomial before setting the marking variable equal to $1$. Its fixed-mark-count, weight-unimodality direction is already known; the other direction fixes weight and varies marking count. We do not settle that other direction. Similarly, the fixed-weight multicolor conjecture of Keith [4] and bounded-multiplicity generalizations of Ghemit and Ahmia [5] are distinct. In a bounded priority search a claimed counterexample to Keith's multicolor conjecture was encountered under a Dousse--Kim title; its [stated scope](https://mathdb.com/p/345259/dousse-kim-unimodality-conjecture-for-overpartitions-in-a-bo) fixes the weight and does not address the weight-unimodality problem here.

Write $a_k=[q^k]P_{m,n}(q)$ with zero coefficients outside the support; define

$$
d_k=a_k-a_{k-1},\qquad b_k=d_k-d_{k-1}=[q^k](1-q)^2P_{m,n}(q).
$$

For a symmetric unimodal summand with center $\mu_j$, its difference at $k$ is nonnegative if $k-\tfrac12\le\mu_j$ and nonpositive if $k-\tfrac12\ge\mu_j$. Equality of these arguments gives zero. Consequently $d_k\ge0$ when $k-\tfrac12\le mn/2$, and $d_k\le0$ when $k-\tfrac12\ge(mn+m)/2$. The only possible mixed-sign indices are

$$
u=\left\lfloor\frac{mn+1}{2}\right\rfloor+1
\ \le k\le\
v=\left\lfloor\frac{mn+m}{2}\right\rfloor.
$$

An empty interval or an interval of one integer causes no difficulty: the differences pass from nonnegative to nonpositive at most once. In particular the entire range $m\le3$ follows immediately (using the exact half-integer endpoints). More generally the sufficient condition we shall prove is

$$
b_k\le0\quad\text{for all }u+1\le k\le v.
\qquad\qquad\text{(central test)}
$$

This is local concavity on the small central difference window, not global concavity or log-concavity.

**Theorem 1.** The polynomial $P_{m,n}(q)$ is unimodal in each of the following ranges.

1. $1\le m\le12$, $n\ge m$.
2. $m\ge5$, $n\ge m^{5m^2}$.
3. $n\ge m\ge M$, for an absolute integer $M$.

In range 1, widths $1$ through $3$ are immediate from the center bounds. Widths $4$ through $12$ are certified in Section 2 by exact arithmetic on residue polynomials, with the proof of validity for all heights included. Range 2 is an explicit analytic bound in Section 3. Range 3 is established in Section 4; we do not evaluate $M$. Symmetry exchanges the roles of the dimensions.

**Corollary 2.** The set of positive integer pairs for which Conjecture 7.2 could fail is finite. In the ordering $m\le n$ every such pair satisfies

$$
13\le m<M,\qquad m\le n<m^{5m^2}.
$$

The remaining finite set is neither enumerated nor verified here.

## 2. Odd poles and exact bounded-width certificates

### 2.1. A rational expansion

Set

$$
R_a(q)=\prod_{i=1}^a\frac{1+q^i}{1-q^i},\qquad R_0(q)=1.
$$

We will use the exact identity

$$
P_{m,n}(q)=R_m(q)+
2\sum_{\ell=1}^m(-1)^\ell q^{\ell(n+1)}
\frac{R_{m-\ell}(q)R_{\ell-1}(q)}{1-q^\ell}.
\qquad\text{(rational expansion)}
$$

To derive it, first write the known multinomial formula as

$$
P_{m,n}(q)=\frac1{(q)_m}
\sum_{j=0}^m q^{j(j+1)/2}{m\brack j}_q
\prod_{i=1}^m(1-q^{n-j+i}).
\qquad\text{(product formula)}
$$

The finite $q$-binomial identity

$$
\prod_{i=1}^m(1+zq^i)
=\sum_{j=0}^m z^j q^{j(j+1)/2}{m\brack j}_q
$$

follows, for example, from the ordinary Gaussian recursion. Apply it first to the product in the product formula with $z=-q^{n-j}$, and then sum over $j$. This gives

$$
\frac1{(q)_m}\sum_{\ell=0}^m
(-1)^\ell q^{\ell n+\ell(\ell+1)/2}{m\brack\ell}_q
\prod_{i=1}^m(1+q^{i-\ell}).
$$

The term $\ell=0$ is $R_m$. For $\ell\ge1$, the last product equals

$$
2q^{-\ell(\ell-1)/2}
\prod_{i=1}^{\ell-1}(1+q^i)
\prod_{i=1}^{m-\ell}(1+q^i).
$$

Canceling the Gaussian denominator gives the rational expansion. Negative exponents used in the intermediate identity have canceled. Rational functions are expanded at $q=0$.

For the second differences define

$$
H_0=(1-q)^2R_m,\qquad
H_\ell=(1-q)^2\frac{R_{m-\ell}R_{\ell-1}}{1-q^\ell}
\quad(1\le\ell\le m).
$$

Denote $h_{\ell,s}=[q^s]H_\ell$, with value zero if $s<0$. Then

$$
b_k=h_{0,k}+2\sum_{\ell=1}^m(-1)^\ell h_{\ell,k-\ell(n+1)}.
\qquad\text{(second differences)}
$$

**Lemma 3.** For $m\ge4$, each sequence $h_{\ell,s}$ at $s\ge3$ is polynomial in $s$ separately on each residue class modulo

$$
L=\operatorname{lcm}\{i:1\le i\le m,\ i\text{ odd}\},
$$

with degree at most $m-3$.

Indeed, at a primitive root of unity of even order $2d$, the denominator of $R_a$ has $\lfloor a/(2d)\rfloor$ zeros and the numerator has $\lfloor(a+d)/(2d)\rfloor$ zeros. Thus the denominator is canceled there. In $R_{\ell-1}/(1-q^\ell)$, if $2d\mid\ell$, the extra denominator zero is also canceled: the numerator of $R_{\ell-1}$ has $\ell/(2d)$ zeros and its denominator has $\ell/(2d)-1$. Thus $H_\ell$ has no pole at an even-order root.

The pole order at $1$ is at most $m-2$, since total multiplicity before multiplying by $(1-q)^2$ is $m$. At an odd-order root of order $r\ge3$ the pole order is at most $\lfloor m/r\rfloor\le m-2$. For $H_\ell$ with $\ell\ge1$, this follows from

$$
\left\lfloor\frac{m-\ell}{r}\right\rfloor+
\left\lfloor\frac{\ell-1}{r}\right\rfloor+
{\boldsymbol 1}_{r\mid\ell}
\le\left\lfloor\frac mr\right\rfloor;
$$

for $H_0$ it is immediate. Every pole has order as a root of unity dividing $L$. The polynomial part of each rational function has degree at most $2$ by comparing numerator and denominator degrees. The proper rational remainder is a linear combination of $(1-q/\zeta)^{-a}$ with $a\le m-2$ and $\zeta^L=1$. Its coefficient at $q^s$ is the corresponding linear combination of $\zeta^{-s}\binom{s+a-1}{a-1}$. The polynomial part does not contribute for $s\ge3$. This proves Lemma 3.

### 2.2. The finite certificate proves infinitely many heights

For a fixed $m\ge4$ set

$$
T=\begin{cases}L,&m\text{ even},\\2L,&m\text{ odd},\end{cases}
\qquad p=m-3.
$$

Take a residue represented by $n_0\in[m,m+T-1]$ and a central index $k_0$ satisfying the central test's index condition at $n=n_0$. Along

$$
n=n_0+tT,\qquad k=k_0+tmT/2,\qquad t\in\mathbb Z_{\ge0},
$$

the central condition is unchanged: $mT$ is even, so both endpoints shift by $tmT/2$. These progressions cover every height $n\ge m$ and its entire second-difference window.

We justify that the second-differences formula on each such progression is exactly a polynomial of degree at most $p$ in $t$. If $\ell<m/2$ and $k$ is in the central test, then $k-\ell(n+1)\ge3$ for all $n\ge m$. For even $m$, the smallest positive slope in $n$ is $1$. For odd $m=2r+1$ it is $1/2$, attained at $\ell=r$. In the latter case the argument is $\lfloor n/2\rfloor+(k-\lfloor mn/2\rfloor)-r$. For even $n\ge m$ the first term is at least $r+1$ and the middle term at least $2$; for odd $n\ge m$ they are at least $r$ and $3$, respectively. This proves the bound; the even-width case is at least as large. The argument for $\ell=0$ is also at least $3$. Each change in an argument on the progression is $(m/2-\ell)T$, an integer multiple of $L$. Thus Lemma 3 applies. If $m$ is even and $\ell=m/2$, the argument is constant, even if negative. If $\ell>m/2$ the argument is negative, since $k\le\lfloor(mn+m)/2\rfloor$ and $\ell(n+1)>(mn+m)/2$. Such coefficients are zero. This is exact polynomial dependence, with no eventuality or sampling hypothesis.

Let $B(t)$ be this polynomial. For a polynomial of degree at most $p$, the Newton expansion is

$$
B(t)=\sum_{i=0}^p \binom ti\,\Delta^iB(0),
$$

where $\Delta$ is the forward difference in $t$. The identity follows from the triangular basis $\binom ti$ or by induction using $\Delta\binom ti=\binom t{i-1}$. For every nonnegative integer $t$, all $\binom ti$ are nonnegative. Thus it is enough to check $p+1$ exact integer inequalities $\Delta^iB(0)\le0$. These are computed from the first $p+1$ values of the progression; their sufficiency follows from Lemma 3, not extrapolation.

The accompanying program verifies these inequalities for widths $4$ through $12$. It computes truncated formal power series for the actual $H_\ell$ by repeated division by $1-q^i$ and multiplication by $1+q^i$; each step uses ascending or descending index order as appropriate. It then evaluates the second-differences formula and explicitly checks every Newton coefficient. All are strictly negative. The largest (least negative) coefficient for each width is recorded below.

| Width $m$ | Height period $T$ | Residue/offset rows | Newton coefficients | Largest coefficient |
|---:|---:|---:|---:|---:|
| 4 | 3 | 3 | 6 | -4 |
| 5 | 30 | 30 | 90 | -8 |
| 6 | 15 | 30 | 120 | -20 |
| 7 | 210 | 420 | 2100 | -58 |
| 8 | 105 | 315 | 1890 | -182 |
| 9 | 630 | 1890 | 13230 | -596 |
| 10 | 315 | 1260 | 10080 | -2092 |
| 11 | 6930 | 27720 | 249480 | -7662 |
| 12 | 3465 | 17325 | 173250 | -29200 |

Thus the central test holds for all heights at these nine widths. Combined with the earlier center bounds, this proves Theorem 1(1). The separate program checks using the old $t=1$ Pascal recurrence of [1, Theorem 2.3] validate the series computation and indexing, but are not the basis for extending a finite sample to an infinite range.

## 3. Effective fixed-width theorem

We prove Theorem 1(2) by an explicit pole estimate using the product formula, with no large-minimum hypothesis.

### 3.1. A coefficient estimate

Fix $m\ge5$ and put $p=m-3$,

$$
J(q)=\frac{(1-q)^2}{(q)_m},\qquad
A=\frac1{m!p!},\qquad C=m^{3m^2}.
$$

Let $J_s=[q^s]J(q)$, zero for negative $s$. We claim that, for $s\ge0$,

$$
\left|J_s-A s^p\right|\le C(s+1)^{p-1}.
\qquad\text{(coefficient estimate)}
$$

The pole at $1$ has order $m-2=p+1$ and leading partial fraction coefficient $1/m!$. Other roots of unity have order at most $\lfloor m/2\rfloor$ as poles, at most $p$ for $m\ge5$. The total pole multiplicity is

$$
I=\frac{m(m+1)}2-2\le m^2.
$$

Factor the denominator of $J$ as $\prod_\zeta(1-q/\zeta)^{h_\zeta}$, canceling two factors at $1$. The roots $\zeta$ have orders at most $m$. Two distinct such roots are separated by at least $4/m^2$: their fractions of a full turn differ, modulo integers, by at least $1/m^2$, and for angular distance at most $\pi$ the chord is at least $2/\pi$ times the angle.

Set $\delta=m^{-2}$. For any pole $\zeta$ of order $h$, the analytic function $(1-q/\zeta)^hJ(q)$ has modulus at most $\delta^{-(I-h)}$ on $|q-\zeta|=\delta$, since each remaining factor is at distance at least $3\delta$. Cauchy's coefficient bound in the variable $1-q/\zeta$ shows that its Taylor coefficients up to order $h-1$ have modulus at most $m^{2I}$. These are precisely the coefficients of the principal-part terms. Since $J$ is proper rational, it has at most $I$ such partial fraction terms. Except for the leading term at $1$, each contributes at most $m^{2I}(s+m)^{p-1}$ in modulus. The leading term contributes $(1/m!)\binom{s+p}p$. Telescoping the product $(s+1)\cdots(s+p)$ against $s^p$ bounds the difference from $A s^p$ by $A p(p+1)(s+p)^{p-1}/2$. Finally $(s+m)\le m(s+1)$ and $I\le m^2$ imply

$$
\left(I m^{2I}+p^2\right)m^{p-1}\le m^{3m^2}
$$

for $m\ge5$. This proves the coefficient estimate.

### 3.2. The central leading term is strictly negative

For central $k$ expand the numerator in the product formula: choose $j$, a monomial with its nonnegative coefficient in $\displaystyle{m\brack j}_q$, and a subset $S\subseteq\{1,\ldots,m\}$ of size $\ell$ from the product, with sign $(-1)^\ell$. A coefficient term of $(1-q)^2P_{m,n}$ then uses $J_s$ where

$$
s=(m/2-\ell)n+b,\qquad |b|\le B=4m^2.
$$

If the monomial degree is $r\in[0,j(m-j)]$, the offset is $k-mn/2-j(j+1)/2-r-\sum_{i\in S}(i-j)$. In the central window $|k-mn/2|\le m+1$ and the other three absolute terms together are less than $3m^2$ for $m\ge5$. The sum of the absolute multiplicities over all terms is $4^m$, evaluating the Gaussian at $1$ and summing the subset counts.

Assume $n>2B$. If $\ell<m/2$ then $s>0$ and replace $J_s$ by $A(m/2-\ell)^p n^p$. The coefficient estimate and the mean-value inequality for the $p$th power bound the error by $n^{p-1}$ times

$$
A p B(m/2+1)^{p-1}+C(m/2+2)^{p-1}.
$$

If $\ell>m/2$ the coefficient is zero. If $\ell=m/2$ is an integer, the argument is bounded by $B$ in absolute value and the contribution to the error is at most $A B^p+C(B+1)^{p-1}$, absorbed into a bound of this coefficient times $n^{p-1}$. Summing the leading terms gives

$$
b_k=\frac{2^m}{m!p!}n^p
\sum_{\ell<m/2}(-1)^\ell\binom m\ell(m/2-\ell)^p
+\mathcal E,\qquad |\mathcal E|\le E n^{p-1},
\qquad\text{(leading term)}
$$

where

$$
E=4^m\bigl[
A pB(m/2+1)^{p-1}+C(m/2+2)^{p-1}
+A B^p+C(B+1)^{p-1}
\bigr].
$$

The binomial weights in the leading term are exact: for fixed $\ell$ there are $\binom m\ell$ subsets in the product formula, and summing Gaussian coefficients at $1$ over $j$ gives $\sum_j\binom mj=2^m$.

Let $f_r$ be the density of the sum of $r$ independent uniform random variables on $[0,1]$. Inclusion-exclusion for the volume of a clipped simplex, followed by differentiation, gives

$$
f_m(x)=\frac1{(m-1)!}\sum_{\ell=0}^m
(-1)^\ell\binom m\ell(x-\ell)_+^{m-1},
$$

where $x_+=\max(x,0)$. Differentiation twice at $x=m/2$ is legitimate for $m\ge5$; the sum in the leading term equals $p! f_m''(m/2)$. Convolution by two further uniform variables shows

$$
f_m''(m/2)
=2\left[f_{m-2}((m-2)/2+1)-f_{m-2}((m-2)/2)\right]<0.
$$

For the strict inequality, induct on $r$ to see that $f_r$ is symmetric about $r/2$, strictly increasing on $(0,r/2)$ and strictly decreasing on $(r/2,r)$ for $r\ge2$. The base $f_2$ is triangular. For $r\ge3$, $f_r'(x)=f_{r-1}(x)-f_{r-1}(x-1)$; for $0<x<r/2$ the first point lies in the support and is strictly closer to the center $(r-1)/2$ than the second. Hence the derivative is positive by the previous case, and symmetry gives the other half.

Let $D$ be the absolute value of the leading coefficient of $n^p$. Each $(m/2-\ell)^p$ has denominator dividing $2^p$, and the sum is nonzero. Thus

$$
D\ge\frac{2^m}{m!p!2^p}=\frac8{m!p!}\ge8m^{-2m}.
$$

For $m\ge5$, $B+1\le m^3$, $m/2+2\le m$, $4^m\le m^m$ and $A\le1$ show $E\le m^{3m^2+4m+1}$. Consequently

$$
E/D<m^{5m^2}
$$

since $3m^2+6m+1<5m^2$. Also $m^{5m^2}>2B$. The leading term bound now gives $b_k<0$ throughout the central window whenever $n\ge m^{5m^2}$. This proves Theorem 1(2), with an explicit nonoptimal threshold.

## 4. A uniform theorem for large shorter side

The fixed-width threshold alone does not imply cofiniteness, because it grows with $m$. We now prove a uniform version using Fourier estimates for ordinary $q$-multinomials from Canfield, Janson and Zeilberger [6]. The application below is a second-difference argument for the shifted sum; unimodality of this sum is not a conclusion of [6].

For a polynomial with nonnegative coefficients, dividing by its value at $1$ defines a probability generating function. Its centered characteristic function is its generating function at $q=e^{i\theta}$ multiplied by the phase removing its mean. Define

$$
W_j=Q_j(1)=\frac{(m+n-j)!}{j!(m-j)!(n-j)!},
\qquad \phi_j(\theta)=e^{-i\mu_j\theta}Q_j(e^{i\theta})/W_j.
$$

The contribution of $Q_j$ to $b_k$, divided by $W_j$, is exactly

$$
-\frac1{2\pi}\int_{-\pi}^{\pi}
4\sin^2(\theta/2)e^{-i(k-\mu_j-1)\theta}\phi_j(\theta)\,d\theta.
\qquad\text{(Fourier integral)}
$$

This follows by $(1-e^{i\theta})^2=-4e^{i\theta}\sin^2(\theta/2)$ and coefficient extraction. The integral is real. In the central window $|k-\mu_j-1|=O(m)$ uniformly in $j$.

We split into $m\le n\le m^5$ and $n\ge m^5$. Each conclusion holds uniformly as $m$ tends to infinity.

### 4.1. Polynomially bounded aspect ratio

Write $N=m+n-j$ and $N_*=N-\max\{j,m-j,n-j\}$. Zero multiplicities can simply be deleted. The normalized $q$-multinomial in $Q_j$ is the inversion-number distribution of a uniform word with these three multiplicities. Its variance $\sigma_j^2$ is the same as that of $Q_j$, since shifts do not change the variance.

We use the following bounds with the numbering of [6, arXiv:0908.2089v1]. Lemma 3.1 gives

$$
N^2N_*/36\le\sigma_j^2\le N^2N_*/6.
$$

Eq. (3.5) gives the small-angle expansion for the centered characteristic function

$$
\phi_j(\theta)=
\exp\left(-\sigma_j^2\theta^2/2+O(N^4N_*\theta^4)\right)
\quad (|\theta|\le 1/N).
$$

Lemma 4.1 gives an absolute $\tau\in(0,1]$ such that for $|\theta|\le\tau/N$,

$$
|\phi_j(\theta)|\le e^{-\sigma_j^2\theta^2/4};
$$

Lemma 4.4, Eq. (4.4), gives $c>0$ (for this fixed $\tau$) such that for $\tau/N\le|\theta|\le\pi$,

$$
|\phi_j(\theta)|\le e^{-cN_*}.
$$

The constants are uniform in the multiplicities. The later corrigendum [7] supplements historical attribution for the distributional results; the estimates used here are from the explicitly identified version of [6].

Call an index good if $N_*\ge m/2$. As $m\le n$, the largest multiplicity may be taken to be either $n-j$ or $j$. In the first case $N_*=m$; in the second $N_*=m+n-2j\le m$. Thus for good indices $m/2\le N_*\le m$. Substitute $\theta=t/\sigma_j$ in the Fourier integral. For bounded $t$ the expansion gives $\phi_j(t/\sigma_j)\to e^{-t^2/2}$ uniformly over good indices, with exponent error $O(t^4/N_*)$. The phase tends uniformly to $1$ since $m/\sigma_j=O(m^{-1/2})$ by $N\ge n\ge m$. The inner domain grows to the real line because $\tau\sigma_j/N\ge\tau\sqrt{m/72}$. On that domain the scaled kernel $\sigma_j^2 4\sin^2(t/(2\sigma_j))$ is bounded by $t^2$ and converges to $t^2$, and $\exp(-t^2/4)$ dominates the characteristic function. Truncation on a bounded $t$ interval followed by this uniform integrable bound shows that the inner contribution is asymptotic to

$$
-\frac{\sigma_j^{-3}}{2\pi}\int_{\mathbb R}t^2e^{-t^2/2}\,dt
=-\frac1{\sqrt{2\pi}\,\sigma_j^3}.
$$

The outer part is $O(e^{-cm/2})$. Since $n\le m^5$, we have $\sigma_j^3=O(m^{33/2})$, so the outer integral is $o(\sigma_j^{-3})$ uniformly. Thus each good index contributes

$$
-\frac{W_j}{\sqrt{2\pi}\,\sigma_j^3}(1+o(1))
\qquad\text{(good contribution)}
$$

to $b_k$, uniformly, and all such contributions are strictly negative for sufficiently large $m$.

It remains to control the other indices. If $N_*<m/2$, then the largest multiplicity is $j$, and $j>n/2+m/4\ge3m/4$. Define $j_0=\lceil2m/3\rceil$. For $m\ge12$ it is good: either $N_*=m$ or $N_*\ge2m-2j_0\ge m/2$. The exact ratio

$$
\frac{W_{j+1}}{W_j}=
\frac{(m-j)(n-j)}{(j+1)(m+n-j)}
\le\frac{m-j}{j+1}
$$

is at most $1/2$ for $j\ge j_0$. Hence the sum of $W_j$ over bad indices is at most $(m+1)2^{-m/12+1}W_{j_0}$. A normalized second difference of a probability mass function has absolute value at most $4$. The total absolute bad contribution is thus at most $4(m+1)2^{-m/12+1}W_{j_0}$. This is smaller than the magnitude of the good contribution at $j_0$ for sufficiently large $m$, since $\sigma_{j_0}^3$ is at most a fixed power of $m$. The negative total establishes the central test uniformly when $m\le n\le m^5$.

### 4.2. Arbitrarily long rectangles

Now suppose $n\ge m^5$. An exponential error dependent only on $m$ is no longer enough for all heights. We instead use an exact sampling expansion of the Gaussian factor of $Q_j$.

For the current $j$ set $L'=m+n-j\ge n$. The distribution with generating function $\displaystyle{L'\brack m}_q/\binom{L'}m$ is the sum of a uniformly chosen $m$-subset of $\{0,\ldots,L'-1\}$, shifted by $m(m-1)/2$: the increasing indices, after subtracting $0,1,\ldots,m-1$, enumerate partitions in the corresponding rectangle. Its centered distribution is therefore the centered sum of $m$ draws without replacement from that finite population. Define

$$
\chi_{L'}(\theta)=\frac1{L'}
\sum_{x=0}^{L'-1}\exp\bigl(i\theta(x-(L'-1)/2)\bigr)
=\frac{\sin(L'\theta/2)}{L'\sin(\theta/2)}
$$

with continuous value at zero. Let $\psi_j$ be the centered characteristic function of $\displaystyle{m\brack j}_q/\binom mj$. Then $|\psi_j|\le1$ and $|\psi_j(\theta)-1|\le m^2|\theta|$, since the centered support is contained in $[-m^2,m^2]$. The exact cycle expansion of the centered characteristic function is

$$
\phi_j(\theta)=
\psi_j(\theta)\frac{(L')^m}{(L')^{\underline m}}
\sum_{\pi\in S_m}(-1)^{r(\pi)}(L')^{-r(\pi)}
\prod_{\gamma\in\operatorname{cyc}(\pi)}
\chi_{L'}(|\gamma|\theta),\qquad
r(\pi)=m-|\operatorname{cyc}(\pi)|.
\qquad\text{(cycle expansion)}
$$

Here $(L')^{\underline m}=L'(L'-1)\cdots(L'-m+1)$ and $\operatorname{cyc}(\pi)$ is the set of cycles of the permutation $\pi$. To prove the expansion, before dividing by the number of distinct ordered samples expand the product of sums for each permutation, identifying variables within each cycle. For any resulting ordered sample, the permutations whose cycles respect its equality blocks have total sign equal to a product of sign sums of symmetric groups on those blocks. This product is $1$ for a sample of distinct entries and $0$ otherwise, since a symmetric group on at least two objects has equally many even and odd permutations. Divide by $(L')^{\underline m}$ and factor out $(L')^m$. The independent Gaussian factor indexed by $j$ supplies $\psi_j$. The centers of the two factors sum with the shift to $\mu_j$ as required.

We analyze the Fourier integral using the cycle expansion. The common prefactor $(L')^m/(L')^{\underline m}$ is positive and tends uniformly to $1$ for $L'\ge m^5$ (its logarithm is $O(m^2/L')$). It does not affect sign. The identity permutation term contains $\chi_{L'}(\theta)^m$. We show that its integral is negative with magnitude asymptotic to a positive constant times $(L')^{-3}m^{-3/2}$, and all other terms have total error of smaller order.

For $|\theta|\le1/L'$ use

$$
|\chi_{L'}(\theta)|^2=\mathbb E\cos(\theta(X-Y))
\le 1-(L')^2\theta^2/32
$$

where $X,Y$ are independent uniform population entries. Indeed $|\theta(X-Y)|\le1$, $1-\cos z\ge z^2/4$ on that interval, and $\mathbb E(X-Y)^2=((L')^2-1)/6\ge(L')^2/8$ for $L'\ge2$. It follows that $|\chi_{L'}(\theta)|\le e^{-(L')^2\theta^2/64}$. With the substitution $\theta=t/(L'\sqrt m)$, Taylor expansion at zero gives uniformly for bounded $t$ and $L'\ge m^5$,

$$
\chi_{L'}(t/(L'\sqrt m))^m\longrightarrow e^{-t^2/24}.
$$

This follows from the variance $((L')^2-1)/12$ of a population entry and the fourth-moment bound $(L')^4$, giving $\log\chi_{L'}(\theta)=-((L')^2-1)\theta^2/24+O((L')^4\theta^4)$ for sufficiently small $L'|\theta|$. At the same scale $\psi_j(\theta)\to1$ and the phase in the Fourier integral tends uniformly to $1$ over $j$ and central $k$. The scaled kernel is bounded by $t^2$ and converges to $t^2$. The inner domain $|t|\le\sqrt m$ grows to the real line, with integrable uniform bound $t^2e^{-t^2/64}$.

The identity term outside this domain is negligible uniformly in $L'$. Write $u=L'\theta$ and take a fixed $K=4\pi$. On $1\le|u|\le K$, the modulus of $\chi_{L'}(u/L')$ is bounded by an absolute $\rho<1$ for all sufficiently large $L'$, by uniform convergence to $\sin(u/2)/(u/2)$ on this compact interval away from zero. For $|\theta|\ge K/L'$ use $|\chi_{L'}(\theta)|\le\pi/(L'|\theta|)$ for $|\theta|\le\pi$. The kernel is bounded by $\theta^2$. Integrating the middle and outer regions then gives $O((L')^{-3}(\rho^m+4^{-m}))$ for $m\ge4$. Thus the identity term in the Fourier integral, before multiplication by the common positive prefactor, is

$$
-\frac{(L')^{-3}m^{-3/2}}{2\pi}
\left(\int_{\mathbb R}t^2 e^{-t^2/24}\,dt+o(1)\right).
\qquad\text{(identity contribution)}
$$

All these estimates are uniform. In particular the constant in parentheses has strictly positive limit.

For other permutations put $r=r(\pi)$. The number of permutations of a given $r$ is at most $m^{2r}$: a permutation with $m-r$ cycles is a product of $r$ transpositions, by decomposing each cycle separately, and there are at most $m^2$ possibilities for each transposition. Also there are at least $m-2r$ fixed points, because a nontrivial cycle of length $a$ uses $a\le2(a-1)$ points and contributes $a-1$ to $r$. For $1\le r\le(m-4)/2$ this supplies at least four copies of $\chi_{L'}(\theta)$; all other characteristic-function factors are bounded by $1$. The weighted integral of its absolute value is $O((L')^{-3})$, since

$$
\int_{-\pi}^{\pi}\theta^2
\min\{1,\pi/(L'|\theta|)\}^4\,d\theta
=O((L')^{-3}).
$$

Summing over these $r$ with the weights in the cycle expansion bounds their total contribution by $O(m^2(L')^{-4})$ using the geometric series with ratio $m^2/L'$. Relative to the identity contribution this is $O(m^{7/2}/L')=o(1)$.

For $r\ge R=\lfloor(m-4)/2\rfloor+1$ the crude integral bound $O(1)$ suffices, with total $O((m^2/L')^R)$. Relative to the identity contribution, for $R>3$, this is

$$
O\bigl(m^{2R+3/2}(L')^{3-R}\bigr)
=O\bigl(m^{33/2-3R}\bigr)=o(1)
$$

uniformly since $L'\ge m^5$ and $R\to\infty$. This covers large-angle effects of all longer cycles as well. No assumption about the signs of nonidentity terms is needed.

It follows that the normalized second difference in the Fourier integral is strictly negative for every $j$ when $m$ is sufficiently large, uniformly for $n\ge m^5$ and central $k$. The positive weights $W_j$ give $b_k<0$ in the whole required window. Together with Section 4.1 this gives an absolute $M$ such that the central test holds for all $n\ge m\ge M$. This proves Theorem 1(3) and completes the proof of Corollary 2.

## 5. Scope, reproducibility and references

The accompanying exact Python program is included below and separately as the identical file **verify.py**. It reproduces the residue certificates and independent coefficient checks. The finite width certificate, coupled to the proved rational-pole and residue-polynomial lemmas, applies to infinitely many heights. The analytic theorems are proved in Sections 3 and 4 and not deduced from computational samples. The uniform large-minimum cutoff $M$ is not numerically evaluated. No claim is made that the finite remaining box pairs satisfy the conjecture, nor that the full conjecture, bivariate Conjecture 7.1 or multicolor analogue is resolved.

This is a research note prepared for internal mathematical review. The cited prior results and distinctions above are part of its scope; publication of a note does not constitute external peer review or establish absolute priority.

**[1]** J. Dousse and B. Kim, *An overpartition analogue of q-binomial coefficients, II: Combinatorial proofs and (q,t)-log concavity*, Journal of Combinatorial Theory, Series A **158** (2018), 228--253. [DOI 10.1016/j.jcta.2018.03.011](https://doi.org/10.1016/j.jcta.2018.03.011); [arXiv:1701.07915v2](https://arxiv.org/pdf/1701.07915v2), Theorems 2.2--2.3, Eq. (2.2), Section 7 and Conjecture 7.2 (p. 18 of the author version).

**[2]** J. Dousse and B. Kim, *An overpartition analogue of the q-binomial coefficients*, The Ramanujan Journal **42** (2017), 267--283. [DOI 10.1007/s11139-015-9718-4](https://doi.org/10.1007/s11139-015-9718-4); [arXiv:1410.5301](https://arxiv.org/abs/1410.5301).

**[3]** J. Dousse, *Integer partitions: Rogers-Ramanujan type identities and asymptotics*, Ph.D. thesis, Université Paris Diderot, 2015, Conjecture 14.17, p. 274 (PDF page 285). [Author's thesis](https://www.unige.ch/~doussej/thesis.pdf#page=285); [author's homepage, degree and title](https://www.unige.ch/~doussej/).

**[4]** W. J. Keith, *Restricted k-color partitions, II*, International Journal of Number Theory (2020), [DOI 10.1142/S1793042120400151](https://doi.org/10.1142/S1793042120400151); [arXiv:2001.08351](https://arxiv.org/abs/2001.08351), Conjecture 1 (the distinct fixed-weight multicolor question).

**[5]** Y. Ghemit and M. Ahmia, *Overpartition analogues of q-bisnomial coefficients: Basic properties and log-concavity*, The Ramanujan Journal, [DOI 10.1007/s11139-023-00706-4](https://doi.org/10.1007/s11139-023-00706-4). Distinct bounded-multiplicity and parameter log-concavity questions.

**[6]** E. R. Canfield, S. Janson and D. Zeilberger, *The Mahonian probability distribution on words is asymptotically normal*, Advances in Applied Mathematics **46** (2011), 109--124. [DOI 10.1016/j.aam.2009.10.001](https://doi.org/10.1016/j.aam.2009.10.001); [arXiv:0908.2089v1](https://arxiv.org/pdf/0908.2089v1). We use the numbering of the latter version: Lemma 3.1, Eq. (3.5), Lemma 4.1, and Lemma 4.4/Eq. (4.4).

**[7]** E. R. Canfield, S. Janson and D. Zeilberger, *Corrigendum to “The Mahonian probability distribution on words is asymptotically normal”*, Advances in Applied Mathematics **49** (2012), 77. [DOI 10.1016/j.aam.2012.04.002](https://doi.org/10.1016/j.aam.2012.04.002); [author's corrigendum](https://www2.math.uu.se/~svantejs/papers/sj239-erratum.pdf#page=1).

### Exact verifier

```python
"""Exact integer checks used by the bounded-width theorem.
The residue-polynomial argument in proof.md, not interpolation alone,
certifies every height. This program checks its finite Newton certificates.
The analytic asymptotic arguments are proved in the text, not by testing.
"""
from functools import lru_cache
from math import comb, lcm

EXPECTED = {
    4: (3, 3, 6, -4),
    5: (30, 30, 90, -8),
    6: (15, 30, 120, -20),
    7: (210, 420, 2100, -58),
    8: (105, 315, 1890, -182),
    9: (630, 1890, 13230, -596),
    10: (315, 1260, 10080, -2092),
    11: (6930, 27720, 249480, -7662),
    12: (3465, 17325, 173250, -29200),
}


def second_coefficients(m, ell, limit):
    """Coefficients of H_ell through q^limit, by exact series operations."""
    a = [0] * (limit + 1)
    a[0] = 1
    factors = (list(range(1, m + 1)) if ell == 0 else
               list(range(1, m - ell + 1)) + list(range(1, ell)))
    for i in factors:
        # Divide by 1-q^i, then multiply by 1+q^i.
        for k in range(i, limit + 1):
            a[k] += a[k - i]
        for k in range(limit, i - 1, -1):
            a[k] += a[k - i]
    if ell:
        for k in range(ell, limit + 1):
            a[k] += a[k - ell]
    # Multiply by (1-q)^2. Descending order preserves old entries.
    for k in range(limit, 1, -1):
        a[k] += a[k - 2] - 2 * a[k - 1]
    if limit >= 1:
        a[1] -= 2 * a[0]
    return a


def central_indices(m, n):
    return range((m * n + 1) // 2 + 2, (m * n + m) // 2 + 1)


@lru_cache(None)
def rectangle_direct(m, n):
    """Independent old Delannoy/Pascal recurrence at t=1."""
    if m > n:
        return rectangle_direct(n, m)
    if m == 0:
        return (1,)
    a = [0] * (m * n + 1)
    for shift, b in ((0, rectangle_direct(m, n - 1)),
                     (n, rectangle_direct(m - 1, n)),
                     (n, rectangle_direct(m - 1, n - 1))):
        for k, x in enumerate(b):
            a[k + shift] += x
    return tuple(a)


def certify(m):
    L = lcm(*range(1, m + 1, 2))
    T = L * (2 if m % 2 else 1)
    p = m - 3
    nmax = m + T - 1 + p * T
    series = []
    for ell in range(m // 2 + 1):
        # This safely covers all central sample indices with nonnegative
        # coefficient arguments. The slope in n is nonnegative.
        limit = max(0, (m * nmax + m) // 2 - ell * (nmax + 1) + 1)
        series.append(second_coefficients(m, ell, limit))

    def value(n, k):
        v = series[0][k]
        for ell in range(1, m // 2 + 1):
            s = k - ell * (n + 1)
            if s >= 0:
                v += (-2 if ell % 2 else 2) * series[ell][s]
        return v

    # Cross-check the rational formula against the independent recurrence.
    compared = 0
    for n in range(m, min(30, nmax) + 1):
        a = rectangle_direct(m, n)
        for k in central_indices(m, n):
            assert value(n, k) == a[k] - 2 * a[k - 1] + a[k - 2]
            compared += 1

    rows = checks = 0
    largest = None
    for n0 in range(m, m + T):
        for k0 in central_indices(m, n0):
            d = [value(n0 + j * T, k0 + j * (m * T // 2))
                 for j in range(p + 1)]
            while d:
                x = d[0]
                assert x < 0, (m, n0, k0, x)
                checks += 1
                largest = x if largest is None else max(largest, x)
                d = [b - a for a, b in zip(d, d[1:])]
            rows += 1
    assert (T, rows, checks, largest) == EXPECTED[m]
    print(f"m={m:2d} period={T:4d} rows={rows:5d} "
          f"Newton={checks:6d} max={largest:6d} direct={compared}")
    return rows, checks, compared


if __name__ == "__main__":
    totals = [0, 0, 0]
    for m in range(4, 13):
        for i, x in enumerate(certify(m)):
            totals[i] += x
    # A separate finite illustration of the density curvature constant.
    for m in range(5, 41):
        p = m - 3
        scaled = sum((-1)**j * comb(m, j) * (m - 2*j)**p
                     for j in range((m + 1) // 2))
        assert scaled < 0
    # Direct finite rectangle sanity checks, not the proof of any range.
    boxes = 0
    for m in range(1, 13):
        for n in range(m, 31):
            a = rectangle_direct(m, n)
            falling = False
            for x, y in zip(a, a[1:]):
                if y < x:
                    falling = True
                elif y > x:
                    assert not falling, (m, n)
            boxes += 1
    print(f"Totals: {totals[0]} residue/offset rows; "
          f"{totals[1]} Newton coefficients; {totals[2]} direct comparisons.")
    print(f"Sanity checks: {boxes} finite rectangles; 36 scaled curvature sums.")
    print("PASS: exact bounded-width Newton certificates; no finite-exception claim.")
```
