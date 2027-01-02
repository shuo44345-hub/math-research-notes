---
title: "Three monotonicity regimes for metered parking functions"
date: "2 January 2027"
---

## Abstract

Daugherty, Harris, Klein and McClinton conjecture in *Metered Parking Functions* (INTEGERS 25 (2025), A73, Conjecture 1) that the number of successful preference words decreases weakly when the parking meter increases, even though the corresponding sets are not nested. We establish three regimes. First, a meter of one gives at least as many successful words as every larger meter, for arbitrary positive numbers of cars and spaces. Second, on a street with $n\geq3$ spaces, the meter $n-2$ gives at least as many successful words as the meter $n-1$ for every number of cars. Third, adjacent meters $t$ and $t+1$ obey the conjectured comparison whenever $n$ is sufficiently large in terms of $t$, uniformly in the number of cars, with the explicit sufficient condition $n\geq65t^5$. In each regime we also prove strictness when the two schemes can actually differ, apart from the trivial small-street exceptions specified below. These results use weighted parking-outcome transfers, a periodic-product comparison, and conditional terminal-run bounds, respectively. They do not resolve the full conjecture or assert nesting of preference-word sets.

## 1. The problem and the precise parking convention

Let $m,n,t$ be positive integers. There are $m$ cars entering in the order $1,\ldots,m$ and $n$ parking spaces arranged on a one-way street, numbered $1,\ldots,n$. Each car $i$ has a preferred space $a_i\in[n]:=\{1,\ldots,n\}$. It parks in the first unoccupied space numbered at least $a_i$, and fails if none exists. The meter controls departures: **after** car $j$ parks, car $j-t$ departs immediately, if $j-t\geq1$. In particular the departure happens after the new car has found a space, not before. At the arrival of car $i$ the occupied spaces, on a successful prefix, are those of the preceding $\min(t,i-1)$ cars.

This is Definition 1 of [1, p. 3]. The authors explicitly allow $m>n$, as an arbitrary number of cars can park when $t<n$. Write

$$
F_t(m;n)=\operatorname{mpf}_{m,n}(t)
$$

for the number of successful words $(a_1,\ldots,a_m)\in[n]^m$, not the number of different parking outcomes. We adopt the harmless empty-word convention $F_t(0;n)=1$.

Conjecture 1 of [1, p. 10] asks whether

$$
F_{t_2}(m;n)\leq F_{t_1}(m;n)
\qquad (t_1<t_2)
$$

for all positive parameters. The preprint [2, Conjecture 2.10] states the same problem. The journal paper explicitly lists the conjecture as open in its future-work section [1, p. 31]. Example 3 of [1, p. 9] demonstrates that neither direction of inclusion between the sets of words is valid in general, so one cannot prove the cardinality assertion merely by declaring that a shorter meter frees an additional space.

We record the already known easy boundaries, which will also be used below. If $t\geq m-1$, there are no departures before any of the $m$ parking decisions, and the scheme is classical. If $m>n$ and $t\geq n$, car $n+1$ cannot park. The authors prove that every classical $(m,n)$-parking function, for $m\leq n$, is successful for every meter (Propositions 2--4 of [1]). Their Remark 2 treats the zero meter, where every word succeeds, and Corollary 2 gives $F_t(2;n)=n^2-1$ for every $t\geq1$. In addition to the usual classical formula, they derive a Lucas-type recurrence for meter one for $m\leq n$ (Theorem 2, which gives the recurrence for the next count up to $m+1$); enumerate meter $m-2$ in the range $2<m\leq n+1$ (Theorem 5); and characterize the periodic parking outcomes for meter $n-1$ and the resulting enumeration in Theorem 6 and Corollary 8. We do not claim any of these results as new.

**Theorem 1.** The following comparisons hold.

(i) For all positive $n,m$ and all $s\geq2$,

$$
F_s(m;n)\leq F_1(m;n).
$$

The inequality is strict for $n\geq2$ and $m\geq3$, and equality holds for $n=1$ or $m\leq2$. The assertions for $n\leq2$ are elementary boundary cases; the main claim is the comparison on arbitrary streets with at least three spaces and arbitrary numbers of cars.

(ii) For $n\geq3$ and every $m$,

$$
F_{n-1}(m;n)\leq F_{n-2}(m;n),
$$

with strict inequality if and only if $m\geq n$.

(iii) For $t\geq1$, put

$$
B(t)=4t^3+2t\binom{2t}{2}(t+2)^2+(t+1)(2t+1)(t+2).
$$

If $n\geq4t^2$ and $n>B(t)$, then for every $m$,

$$
F_{t+1}(m;n)\leq F_t(m;n),
$$

with strict inequality if and only if $m\geq t+2$. In particular $n\geq65t^5$ is sufficient.

The proof of (ii) will precede that of (i) because it supplies the three-space case of (i). The third assertion supplies an unbounded range of nontrivial adjacent-meter comparisons, with no restriction on $m$; for example $t$ may grow proportionally to $n^{1/5}$, with a sufficiently small constant. None of these comparisons establishes the conjecture for every pair of positive intermediate meters.

## 2. Weighted outcome histories

For a given meter the state just before an arrival is the ordered list $q$ of the occupied spaces, listed by the ages of the parked cars, oldest first. Let $V=[n]\setminus q$ be the set of vacancies. If $p\in V$, let

$$
v(p)=\max(\{0\}\cup\{v\in V:v<p\}).
$$

The number of possible preferences that make the next car park at $p$ is exactly

$$
w(p;q)=p-v(p).
$$

Indeed, these preferences are precisely the integers $v(p)+1,\ldots,p$. A preference less than or equal to $v(p)$ finds an earlier vacancy, when such a positive vacancy exists; a greater preference cannot park at $p$. If the car parks at $p$, the new state is formed by appending $p$ to $q$ and discarding its oldest entry if the list then has length $t+1$. This is a direct restatement of the original parking rule. It generalizes the familiar counting of preference words with prescribed classical outcomes and the product weights in [1, Corollary 8].

Consequently, the number of preference words inducing any valid finite parking-outcome history is the product of its step weights. A history that fails is excluded, and the number of successful words is the sum of the products over all valid histories. This observation permits us to compare continuation counts conditional on an earlier parking history, without incorrectly assuming containment between sets of preference words with different meters.

## 3. Comparing the last two nontrivial meters

Fix $n\geq3$. The first $n-1$ parking decisions are the same under the two meters $n-2$ and $n-1$: no earlier car has left at any of those decisions. Thus these schemes have the same successful prefixes up to length $n-1$, including the same parking outcomes. They also coincide for every length $m\leq n-1$.

For a successful prefix of length $n-1$, write its outcomes as $(b,c_1,\ldots,c_{n-2})$ in order of arrival, and let $a$ be the unique space not among those outcomes. Define the permutation

$$
\pi=(a,b,c_1,\ldots,c_{n-2})
$$

of the spaces. In the longer-meter scheme its only vacancy is $a$, while in the shorter-meter scheme its two vacancies are $a,b$. In both models the other parked cars are in the stated order; for the shorter one the car parked at $b$ has just left. We use the same permutation notation throughout the continuations even when it no longer represents a common prefix of the two schemes.

For a nonnegative integer $h$, let $G_h(\pi)$ denote the product of the first $h$ entries of the infinite periodic repetition of $\pi$, with $G_0(\pi)=1$. This is the number of successful continuations of length $h$ under the longer meter: the unique vacancy is always filled, there are exactly that many possible preferences for it, and the oldest car leaves after the new car parks. The vacancy/occupied order is thereby rotated. The periodicity itself is the earlier result [1, Theorem 6]; here we use the elementary rotation and its weights.

Let $H_h(\pi)$ be the shorter-meter continuation count when the vacancies are the first two entries $a,b$ and the remaining entries are the occupied spaces, in arrival order. Write

$$
\pi_a=(b,c_1,\ldots,c_{n-2},a),\qquad
\pi_b=(a,c_1,\ldots,c_{n-2},b).
$$

These describe the new shorter-meter states after parking at $a$ and $b$, respectively. The previous oldest occupied car, at $c_1$, becomes the second vacancy. By the weight rule,

$$
H_h(\pi)=w_aH_{h-1}(\pi_a)+w_bH_{h-1}(\pi_b)
\quad (h\geq1),
$$

where

$$
(w_a,w_b)=
\begin{cases}
(a,b-a),&a<b,\\
(a-b,b),&a>b.
\end{cases}
$$

On the other hand,

$$
G_h(\pi)=aG_{h-1}(\pi_a).
$$

We prove $H_h(\pi)\geq G_h(\pi)$ for every permutation and every $h$ by induction. Both counts are one for $h=0$. Suppose $h\geq1$ and use the induction hypothesis on the two new permutations. If $a<b$, the first term is already at least $aG_{h-1}(\pi_a)=G_h(\pi)$ and the second term is strictly positive. If $a>b$, the two products $G_{h-1}(\pi_b)$ and $G_{h-1}(\pi_a)$ have identical contributions from every complete period, and the remaining partial period either is empty or contains their distinct first entries but not their distinct last entries. Thus their ratio is

$$
\frac{G_{h-1}(\pi_b)}{G_{h-1}(\pi_a)}
=
\begin{cases}
1,&h-1\equiv0\pmod n,\\
a/b,&\text{otherwise}.
\end{cases}
$$

In particular $G_{h-1}(\pi_b)\geq G_{h-1}(\pi_a)$, giving

$$
\begin{aligned}
H_h(\pi)
&\geq(a-b)G_{h-1}(\pi_a)+bG_{h-1}(\pi_b)\\
&\geq aG_{h-1}(\pi_a)
=G_h(\pi).
\end{aligned}
$$

This exhausts the two cases. Summing over all successful common preference prefixes of length $n-1$ proves Theorem 1(ii) for $m\geq n-1$. For $m\geq n$, the prefix of direct preferences $(2,3,\ldots,n)$ has $a=1<b=2$ and contributes strict inequality by the first induction case, while every other prefix gives weak inequality. The smaller lengths were already dealt with. Notice that the proof compares weighted continuations even for arbitrarily many complete periods and does not assume that a shorter-meter outcome is itself periodic.

## 4. Comparing meter one with every larger meter

We first work with $n\geq4$. Write $F_m=F_1(m;n)$. Define $A_m$ as the number of words of length $m$ in $[n]$ that have no two occurrences of the preference $n$ at distance one or two. Every successful word for any meter $s\geq2$ has this property: if car $i$ prefers $n$, successful parking puts it at $n$, and it still occupies that space when car $i+1$ or $i+2$ arrives. Therefore

$$
F_s(m;n)\leq A_m\qquad(s\geq2).
$$

The constraint defining $A_m$ is merely a convenient necessary condition, not a characterization of the larger-meter words. By considering the final letter, with two preceding non-$n$ letters required when that letter equals $n$, we get

$$
A_0=1,\quad A_1=n,\quad A_2=n^2-1,\quad
A_m=(n-1)A_{m-1}+(n-1)^2A_{m-3}\quad(m\geq3).
$$

The numbers are positive and $A_m/A_{m-1}\leq n$ because a word has at most $n$ next letters. Define

$$
\ell=n-\frac2n+\frac1{n^2}
=n-1+\frac{(n-1)^2}{n^2},\qquad
U=n-1+\frac{(n-1)^2}{\ell^2}.
$$

From the recurrence and the upper bound $n$ on each ratio,

$$
\frac{A_m}{A_{m-1}}
=n-1+(n-1)^2\frac{A_{m-3}}{A_{m-1}}
\geq \ell \quad(m\geq3).
$$

For $m\geq5$, the last two ratios in the denominator on the right are themselves at least $\ell$, so

$$
\frac{A_m}{A_{m-1}}\leq U\quad(m\geq5).
$$

We now lower-bound the ratios for meter one. When the only currently parked car occupies $j$, let $v^k_j$ be the number of successful continuations of length $k$. Put $v^0_j=1$ for every $j$. The weight for parking at $i\ne j$ is $1+\mathbf 1_{\{i=j+1\}}$: when the preferred space $j$ is occupied, the car can park at $j+1$ (if that space exists), and there is one other preference for this same outcome, namely $j+1$. All other vacancies have weight one. Consequently

$$
v^{k+1}_j=\sum_{i=1}^n v^k_i-v^k_j+v^k_{j+1},\qquad v^k_{n+1}=0.
$$

The last expression is the action on a nonnegative vector by a fixed nonnegative matrix (the subtraction cancels the term $v^k_j$ in the sum). If $v^k_j\geq c v^{k-1}_j$ for every $j$ at one step, then the same pointwise inequality holds at every subsequent step by applying that matrix. For $m\geq1$, since the first car parks at its preferred spot, we have

$$
F_m=\sum_{j=1}^n v^{m-1}_j.
$$

Thus a pointwise ratio bound for the continuation vectors yields the same lower bound for all the subsequent ratios $F_m/F_{m-1}$.

### 4.1. Streets with at least five spaces

For $n\geq5$, direct application of the recurrence gives the following vectors, with repetition counts as indicated:

$$
\begin{aligned}
v^1&=(\underbrace{n,\ldots,n}_{n-1},\,n-1),\\
v^2&=(\underbrace{n^2-1,\ldots,n^2-1}_{n-2},\,n^2-2,\,n^2-n),\\
v^3&=(\underbrace{n^3-2n,\ldots,n^3-2n}_{n-3},\,
n^3-2n-1,\,n^3-3n+2,\,n^3-n^2-n).
\end{aligned}
$$

The four possible entrywise ratios $v^3_j/v^2_j$, corresponding to the indicated constant part and the three last entries, are

$$
n-\frac{n}{n^2-1},\quad
n-\frac1{n-1},\quad
n-\frac{n-2}{n^2-2},\quad
n-\frac1{n-1}.
$$

The minimum is $c=n-1/(n-1)$. Hence $F_m/F_{m-1}\geq c$ for all $m\geq4$. We check that $c>U$. If $n\geq7$, because $\ell\leq n$,

$$
\begin{aligned}
n-U
&=\frac{(\ell-(n-1))(\ell+(n-1))}{\ell^2}\\
&\geq\frac{(1-2/n)(2-1/n-2/n^2)}{n}\\
&\geq\frac{445}{343n}
>\frac7{6n}
\geq\frac1{n-1}=n-c.
\end{aligned}
$$

The last inequality uses $n\geq7$; the preceding one is an exact rational comparison. At $n=5,6$, directly substituting their integer values gives

$$
\left.c-U\right|_{n=5}=\frac{23}{3364}>0,\qquad
\left.c-U\right|_{n=6}=\frac{244}{8405}>0.
$$

The initial counts are

$$
\begin{aligned}
F_0&=A_0=1,\quad F_1=A_1=n,\quad F_2=A_2=n^2-1,\\
F_3&=n^3-2n,\qquad A_3=n^3-3n+2,\\
F_4&=n^4-3n^2+1,\qquad A_4=n^4-5n^2+6n-2.
\end{aligned}
$$

These follow from the displayed vectors and the recurrence for $A_m$. Both $F_3>A_3$ and $F_4>A_4$ for the present values of $n$. The ratio comparison for every $m\geq5$ now proves $F_m>A_m$ for every $m\geq3$, and equality of these two counts for $m\leq2$.

### 4.2. Four spaces

For $n=4$ the same transfer recurrence yields

$$
\begin{aligned}
v^0&=(1,1,1,1),& v^1&=(4,4,4,3),\\
v^2&=(15,15,14,12),& v^3&=(56,55,54,44),\\
v^4&=(208,208,199,165),& v^5&=(780,771,746,615),\\
v^6&=(2903,2887,2781,2297).
\end{aligned}
$$

The minimum of the entrywise ratios $v^6_j/v^5_j$ is $2903/780$. Here $\ell=57/16$ and $U=1339/361$, and

$$
\frac{2903}{780}-\frac{1339}{361}=\frac{3563}{281580}>0.
$$

By the nonnegative-matrix argument, $F_m/F_{m-1}\geq2903/780$ for every $m\geq7$, whereas $A_m/A_{m-1}\leq U$ for these values. The counts for $0\leq m\leq6$ obtained from the same vectors and the recurrence for $A_m$ are

| $m$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| $F_m$ | 1 | 4 | 15 | 56 | 209 | 780 | 2912 |
| $A_m$ | 1 | 4 | 15 | 54 | 198 | 729 | 2673 |

Thus again $F_m>A_m$ for every $m\geq3$ and the counts agree at smaller $m$. The finite arithmetic here is only needed for the initial conditions of an argument valid for all continuation lengths, rather than an assertion based on finite enumeration.

### 4.3. Smaller streets

For $n=3$, Theorem 1(ii) proves the required comparison of meters one and two for all $m$, with strictness for $m\geq3$. For larger meters on this street, when $m\leq3$ the schemes with meter at least two agree; when $m>3$ a meter of at least three has no successful word, whereas meter one has successful words, for example the word consisting only of preference 1 (which parks alternately at 1 and 2). Thus the strict comparison persists. With $n=2$ and any $s\geq2$, there are no successful words if $m>2$ and the meter-one count is positive by that same alternating example. At lengths at most two the counts agree. With $n=1$ and positive meters the counts are one at $m=1$ and zero thereafter. These are the previously noted elementary small-street cases.

Since $F_s(m;n)\leq A_m$ whenever $s\geq2$, the preceding arguments establish Theorem 1(i), including the stated strictness. In particular this covers all lengths $m>n$ as well as the range of the earlier closed enumeration for meter one.

## 5. A wide street: uniform comparison of adjacent meters

We will compare the ratios of consecutive prefix counts, not attempt to couple individual preference words. Fix $t\geq1$, let $s=t+1$, and assume $n\geq4t^2$ and $n>B(t)$ as in Theorem 1(iii). These assumptions ensure $n>s+1$. In the following, a successful prefix of length $j$ is drawn uniformly from all $F_u(j;n)$ such prefixes, at a specified meter $u$ equal to $t$ or $s$. Expectations and probabilities with respect to this uniform finite set will be denoted by $\mathbb E_u$ and $\Pr_u$; the length $j$ and street size $n$ are held fixed when these symbols are used.

Let $L_u(j)$ be the number of consecutive occupied spaces at the right end of the street immediately after the departures at prefix length $j$. For example, if space $n$ is unoccupied then $L_u(j)=0$; in general the occupied terminal interval is $\{n-L_u(j)+1,\ldots,n\}$. Only a preference in that interval fails at the next parking decision. Thus

$$
\frac{F_u(j+1;n)}{F_u(j;n)}
=n-\mathbb E_u L_u(j).
$$

Every successful prefix has at least $n-u$ extensions and at most $n$, since there are at most $u$ occupied spaces (a car preferring any of the first $n-u$ spaces must find a vacancy at or after its preference). Consequently all the denominators in this proof are positive, and for $0\leq k\leq j$,

$$
(n-u)^kF_u(j-k;n)\leq F_u(j;n)\leq n^kF_u(j-k;n).
$$

An elementary conditional suffix estimate follows. If an event prescribes membership in a given $b$-element preference set at $r$ specified positions among the final $k$ letters, there are at most $b^r n^{k-r}$ such suffixes per successful prefix of length $j-k$ (some of these suffixes may fail). Hence

$$
\Pr_u(\text{specified suffix event})
\leq \left(\frac bn\right)^r(1-u/n)^{-k}.
$$

The probability here is conditional on the entire length-$j$ prefix having succeeded, which is exactly why the preceding prefix-count factor is needed.

### 5.1. Upper bound for the terminal run at meter $t$

Assume $j\geq s$. The active $t$ cars have arrival indices $j-t+1,\ldots,j$. Every parked car is displaced by at most $t$ from its own preference, because at most $t$ spaces were occupied at its arrival (cf. [1, Proposition 5]). Consider the following event $D$ at meter $t$: at least two of the last $\min(j,2t)$ preferences belong to the top $t+2$ spaces,

$$
\{n-t-1,n-t,\ldots,n\}.
$$

If $L_t(j)\geq2$, two active cars are parked at spaces $n,n-1$ and both their preferred spaces belong to this band; in particular $D$ occurs. If instead $L_t(j)=1$ and the occupant of $n$ had preferred a smaller space, then at that car's arrival the space $n-1$ had to be occupied, since the car drove through it. That earlier occupant's index is at most $t$ earlier than the active car's index; both indices therefore belong to the specified suffix of length at most $2t$. The displacement bound again puts both preferences in the band. Finally, if $L_t(j)=1$ and the occupant of $n$ preferred $n$, there is an occurrence of $n$ among the last $t$ preferences.

Since $L_t(j)\leq t$, these observations prove the deterministic bound

$$
L_t(j)\leq
\sum_{i=j-t+1}^{j}\mathbf 1_{\{a_i=n\}}
+t\,\mathbf 1_D.
$$

Apply the preceding conditional suffix estimate with suffix length at most $2t$. For each single occurrence of $n$ use $b=1,r=1$; for each pair in the band use $b=t+2,r=2$ and sum over all possible pairs. Enlarging the suffix length exponent and pair count to $2t$ is legitimate since $1-t/n$ is between zero and one. We obtain

$$
\mathbb E_t L_t(j)
\leq
\left(\frac tn+
\frac{t\binom{2t}{2}(t+2)^2}{n^2}\right)
(1-t/n)^{-2t}.
$$

Bernoulli's inequality gives $(1-t/n)^{2t}\geq1-2t^2/n$. As $n\geq4t^2$, the subtracted term $2t^2/n$ is at most $1/2$, and using $1/(1-x)\leq1+2x$ for $0\leq x\leq1/2$ yields

$$
(1-t/n)^{-2t}\leq1+\frac{4t^2}{n}\leq2.
$$

Use the first bound for the single-occurrence term and the second for the pair term. This proves

$$
\mathbb E_t L_t(j)
\leq\frac tn+
\frac{4t^3+2t\binom{2t}{2}(t+2)^2}{n^2}
\qquad(j\geq s).
$$

### 5.2. Lower bound for the terminal run at meter $s=t+1$

Again let $j\geq s$, and put $k=\min(j,2s)$. Fix one target index $i$ among the last $s$ positions $j-s+1,\ldots,j$. In the last $k$ positions require the target preference $a_i=n$ and require all other preferences to lie in

$$
\{1,\ldots,n-s-1\}.
$$

We show that every suffix of this form extends every successful prefix of length $j-k$ successfully. Each low preference always finds a place and parks at most at space $n-1$ by the displacement bound $s$. If $j\geq2s$, even the earliest target $i=j-s+1$ is preceded by at least $s$ low-preference arrivals within the suffix. All cars active at its beginning have left before the target is to park; none of those newly arrived low-preference cars reached $n$. If $j<2s$, the suffix begins with the first car, so the street was initially empty and there is no earlier occupant at $n$ to remove. In either case the target car finds its preferred space $n$ free. Later low-preference cars also park successfully, and the target car is among the last $s$ arrivals, so it remains parked during the state at prefix length $j$. Therefore every such word has $L_s(j)\geq1$.

There are $(n-s-1)^{k-1}$ choices of the specified suffix for each prefix of length $j-k$, and the $s$ events obtained from the different target positions are disjoint. Using $F_s(j;n)\leq n^k F_s(j-k;n)$ in the probability denominator gives

$$
\begin{aligned}
\mathbb E_s L_s(j)
&\geq \frac{s(n-s-1)^{k-1}}{n^k}\\
&\geq\frac sn\left(1-\frac{s+1}{n}\right)^{2s-1}\\
&\geq \frac sn-\frac{s(2s-1)(s+1)}{n^2}.
\end{aligned}
$$

The middle inequality uses $k\leq2s$ and the last uses Bernoulli's inequality. All powers have valid nonnegative arguments under our assumptions.

### 5.3. Comparing the counts

Since $s=t+1$, subtracting the upper and lower bounds just obtained gives, for every $j\geq s$,

$$
\mathbb E_s L_s(j)-\mathbb E_t L_t(j)
\geq \frac1n-\frac{B(t)}{n^2}>0.
$$

Thus the next-prefix growth ratio at meter $s$ is strictly smaller than the one at meter $t$ at every length $j\geq s$. At lengths up to $s=t+1$, the two schemes coincide, as no departure distinguishes their parking decisions. Comparing the products of successive ratios starting from this common count now proves strict inequality $F_s(m;n)<F_t(m;n)$ for every $m\geq s+1$, and equality for smaller $m$.

To see the simpler sufficient cutoff, for $t\geq1$ use $t+2\leq3t$, $t+1\leq2t$, $2t+1\leq3t$, and $\binom{2t}{2}\leq2t^2$. Then

$$
B(t)\leq 4t^3+36t^5+18t^3\leq58t^5<65t^5.
$$

Also $65t^5\geq4t^2$. Hence $n\geq65t^5$ implies both required conditions. This proves Theorem 1(iii). A useful feature of the argument is that all the suffixes have bounded length in terms of the meter, regardless of how many cars have arrived on the street.

## 6. Scope, priority, and verification

All three assertions are cardinality comparisons. The first proves the entire part of the conjecture in which the smaller positive meter is one; the second proves the adjacent comparison at the top nontrivial values of the meter for every number of cars; the third gives a sufficient wide-street condition for adjacent meters in an unbounded regime, with no restriction such as $m\leq n$. The classical and zero-count boundaries are old as noted in Section 1. The periodic longer-meter description used in Section 3 is explicitly credited to [1]. We do not claim a new enumeration of meter $n-1$, or an answer to the separate lucky-statistic polynomiality question (Question 3 of [1]). In particular no statement is made that the missing interior comparisons in Conjecture 1 are solved.

The source was checked against both the original preprint and the final numbered journal problem. A bounded public literature and code-index search, repeated academically for the specific sectors proved here, did not identify an earlier result making these same monotonicity comparisons. The code search located the source-paper formalization [3], whose indexed description explicitly distinguishes the meter-monotonicity conjecture from its unconditional boundary cases. Its pinned README describes unrelated corrections to the source's statements, not a claimed resolution of Conjecture 1 in the inspected portion. This observation is not an assertion that an exhaustive search of all repositories or academic literature has been performed, nor is this note externally peer reviewed.

The accompanying Python file uses the standard library only. It directly implements the parking rule and independently counts weighted histories, checks finite tail products in Section 3, checks the exact continuation-vector arithmetic and growth comparisons for illustrative finite street sizes, and checks the terminal-run identity, hazard inequalities, and cutoff arithmetic. Its output is included separately. Those checks illustrate and validate the formulas; the arguments above, rather than a finite search, prove the statements for unbounded parameters.

### Reproducible verifier

```python
"""Exact finite illustrations for the three monotonicity regimes.
Run with Python 3 (standard library only). The note proves the infinite cases.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations, product
from math import comb, prod


def literal(word, n, t):
    parked = []
    for a in word:
        p = next((x for x in range(a, n + 1) if x not in parked), None)
        if p is None:
            return False
        parked.append(p)
        if len(parked) > t:
            parked.pop(0)
    return True


def distributions(n, t, horizon):
    d = {(): 1}
    yield d
    for _ in range(horizon):
        e = defaultdict(int)
        for q, ways in d.items():
            prev = 0
            for p in range(1, n + 1):
                if p not in q:
                    nxt = (q + (p,))[-t:] if t else ()
                    e[nxt] += ways * (p - prev)
                    prev = p
        d = dict(e)
        yield d


def counts(n, t, horizon):
    return [sum(d.values()) for d in distributions(n, t, horizon)]


def terminal_run(n, q):
    r = 0
    while n - r in q:
        r += 1
    return r


def step(v):
    return tuple(sum(v) - v[j] + (v[j+1] if j+1 < len(v) else 0)
                 for j in range(len(v)))


def separated(n, horizon):
    a = [1, n, n*n-1]
    for m in range(3, horizon+1):
        a.append((n-1)*a[-1]+(n-1)**2*a[-3])
    return a[:horizon+1]


def ratio_bound(n):
    ell = n-Q(2,n)+Q(1,n*n)
    return n-1+Q((n-1)**2)/ell**2


def wide_cutoff(t):
    return 4*t**3+2*t*comb(2*t,2)*(t+2)**2+(t+1)*(2*t+1)*(t+2)


def cycle_product(pi, h):
    q, r = divmod(h, len(pi))
    return prod(pi)**q*prod(pi[:r])


@lru_cache(None)
def short_tail(pi, h):
    if h == 0:
        return 1
    a, b, *tail = pi
    aa = (b, *tail, a)
    bb = (a, *tail, b)
    wa = a-b if a>b else a
    wb = b-a if b>a else b
    return wa*short_tail(aa,h-1)+wb*short_tail(bb,h-1)


# Literal preference words versus weighted parking-outcome transfers.
literal_cases = literal_words = 0
for n in range(1,5):
    for t in range(0,n+2):
        c = counts(n,t,6)
        for m in range(7):
            words = list(product(range(1,n+1), repeat=m))
            assert c[m] == sum(literal(w,n,t) for w in words)
            literal_cases += 1
            literal_words += len(words)
print("Literal versus weighted transfer:", literal_cases, "cases,", literal_words, "words")

# Exact states and tail induction in the near-capacity comparison.
state_cases = 0
for n in range(3,7):
    for pi in permutations(range(1,n+1)):
        for h in range(2*n+1):
            f, g = short_tail(pi,h), cycle_product(pi,h)
            assert f >= g
            if h and pi[0] < pi[1]:
                assert f > g
            state_cases += 1
print("Near-capacity tail states/horizons:", state_cases)

# Meter one versus all larger meters for illustrative finite rectangles.
comparison_cases = 0
for n in range(2,8):
    f = counts(n,1,14)
    for t in range(2,n+2):
        a = counts(n,t,14)
        for m in range(15):
            assert f[m] >= a[m]
            if m >= 3:
                assert f[m] > a[m]
            comparison_cases += 1
print("Meter-one comparisons:", comparison_cases)

# Arithmetic used in the all-m meter-one proof.
for n in range(5,1001):
    v2 = step(step((1,)*n))
    v3 = step(v2)
    c = Q(n)-Q(1,n-1)
    assert min(Q(y,x) for x,y in zip(v2,v3)) == c
    assert c > ratio_bound(n)
v = [(1,)*4]
for _ in range(6):
    v.append(step(v[-1]))
assert v[5] == (780,771,746,615)
assert v[6] == (2903,2887,2781,2297)
assert min(Q(y,x) for x,y in zip(v[5],v[6])) == Q(2903,780) > ratio_bound(4)
f = [1]+[sum(x) for x in v[:6]]
assert f == [1,4,15,56,209,780,2912]
assert separated(4,6) == [1,4,15,54,198,729,2673]
assert Q(5)-Q(1,4)-ratio_bound(5) == Q(23,3364)
assert Q(6)-Q(1,5)-ratio_bound(6) == Q(244,8405)
print("Meter-one exact vector/ratio checks: n=4,...,1000")

# The exact terminal-run identity and the two conditional hazard bounds.
hazard_cases = 0
for n in range(4,9):
    for t in range(1,min(4,n-2)):
        s = t+1
        d1 = list(distributions(n,t,8))
        d2 = list(distributions(n,s,8))
        up = (Q(t,n)+Q(t*comb(2*t,2)*(t+2)**2,n*n))*Q(n,n-t)**(2*t)
        low = Q(s,n)*Q(n-s-1,n)**(2*s-1)
        for j in range(s,8):
            f1, f2 = sum(d1[j].values()), sum(d2[j].values())
            l1 = Q(sum(c*terminal_run(n,q) for q,c in d1[j].items()),f1)
            l2 = Q(sum(c*terminal_run(n,q) for q,c in d2[j].items()),f2)
            assert Q(sum(d1[j+1].values()),f1) == n-l1
            assert Q(sum(d2[j+1].values()),f2) == n-l2
            assert l1 <= up and l2 >= low
            hazard_cases += 1
print("Exact conditional terminal-run/hazard checks:", hazard_cases)

# Sufficient cutoff arithmetic for an unbounded parameter theorem.
for t in range(1,1001):
    s = t+1
    b = wide_cutoff(t)
    assert 4*t*t <= b < 65*t**5
    n = b+1
    upper = Q(t,n)+Q(4*t**3+2*t*comb(2*t,2)*(t+2)**2,n*n)
    lower = Q(s,n)-Q(s*(2*s-1)*(s+1),n*n)
    assert lower > upper
print("Wide-street rational cutoff checks: t=1,...,1000")
print("All exact finite illustrations passed; unbounded statements are proved in the note.")
```


## References

[1] S. Daugherty, P. E. Harris, I. Klein and M. McClinton, *Metered Parking Functions*, INTEGERS 25 (2025), A73, 1--37, published 15 August 2025. DOI [10.5281/zenodo.16881806](https://doi.org/10.5281/zenodo.16881806). [Final journal PDF](https://math.colgate.edu/~integers/z73/z73.pdf). In particular Definition 1, Propositions 2--5, Remark 2, Example 3, Conjecture 1, Corollary 2, Theorems 2, 5 and 6, Corollary 8, and Section 6.

[2] S. Daugherty, P. E. Harris, I. Klein and M. McClinton, *Metered Parking Functions*, [arXiv:2406.12941v1](https://arxiv.org/abs/2406.12941v1), 17 June 2024, Conjecture 2.10 and Section 6.

[3] Google DeepMind, source-paper formalization of arXiv:2406.12941v1, [pinned README](https://github.com/google-deepmind/formal-papers-2024/blob/fa87d36320a2618e0579d4e98164f5dd451ec118/arxiv/2406.12941/README.md) and indexed description of [Basic.lean](https://github.com/google-deepmind/formal-papers-2024/blob/fa87d36320a2618e0579d4e98164f5dd451ec118/arxiv/2406.12941/Papers/arxiv_2406_12941/Basic.lean), consulted only to distinguish the source conjecture from the known boundary cases.
