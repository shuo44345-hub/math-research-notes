---
title: Dense power-law concentration for the lower measure in the Green--Sawhney invariant-set asymptotic
author: AI-assisted research note
date: 2027-01-01
---

## Abstract

Green and Sawhney's asymptotic formula for the limiting probability that a random permutation fixes a set of size $k$ involves two finite positive measures $\mu,\mu'$ on the circle. They leave open whether the periodic factor in their asymptotic is constant. We prove a structural result for the lower measure $\mu'$: at every phase $\log_2 q$ modulo one, for every positive integer $q$, the mass of a sufficiently short left-hand arc of length $\varepsilon$ is at least $c_q\varepsilon^{2/5}$ for some $c_q>0$. These phases are dense. In particular $\mu'$ has full support and has no $L^{5/3}$ density on any nonempty open arc. The bound also implies that if the periodic factor were constant, the other measure $\mu$ would necessarily satisfy a uniform interval-mass bound $O(\varepsilon^{3/5})$. The proof uses the established conditioned-walk representation, a finite seed of repeated integers, a Poisson change of intensity, and a bound on the subsequent loss of distinct subset sums. The nonconstancy problem itself is not resolved.

## 1. Background and statement

For a positive integer $k$, let $p(k)$ be the limit as $n\to\infty$ of the probability that a uniform random permutation of $n$ letters preserves some $k$-element subset. The second question in Green's Problem 87 [1] asks whether there is an absolute constant $C$ such that
$$
p(k)=(C+o(1))k^{-\delta}(\log k)^{-3/2},
\qquad
\delta=1-\frac{1+\log\log 2}{\log 2}.
$$
Here and below an unadorned logarithm is natural. Green and Sawhney [2, Theorem 1.1] proved the corresponding formula with a smooth positive periodic factor:
$$
p(k)=(1+o(1))f(\{\log_2 k\}) k^{-\delta}(\log k)^{-3/2},
\qquad f=c_0g*\mu*\mu',
\tag{1}
$$
where $c_0>0$, the two measures $\mu,\mu'$ are finite, positive and nonzero on $\mathbb T=\mathbb R/\mathbb Z$, and
$$
g(t)=\sum_{D\in\mathbb Z}(\log 2)^{D-t}(1-e^{-2^{D-t}}).
$$
The function $g$ is smooth, positive and nonconstant. In fact [2, Lemma 10.1] gives nonzero Fourier coefficients of $g$ at every nonzero integer frequency. Thus $f$ is constant precisely if $\mu*\mu'$ is a constant multiple of Haar probability measure on $\mathbb T$. The authors explicitly left this question, and obtaining information about the two measures, open in the remarks after Theorem 1.1. Their established representation of $\mu'$ is the essential input here.

For $x\in\mathbb T$ and $0<\varepsilon<1$, write $[x-\varepsilon,x]_{\mathbb T}$ for the image of the corresponding real interval in the circle. The interval has length $\varepsilon$.

**Theorem 1.** For every integer $q\geq 1$ there exist constants $A_q>0$ and $\varepsilon_q>0$ such that the lower measure $\mu'$ in (1) satisfies
$$
\mu'([\log_2 q-\varepsilon,\log_2 q]_{\mathbb T})
\geq A_q\varepsilon^{2/5}
\qquad(0<\varepsilon<\varepsilon_q).
\tag{2}
$$

**Corollary 2.** The measure $\mu'$ has full support on $\mathbb T$ and its restriction to no nonempty open arc is given by an $L^{5/3}$ density with respect to Haar measure. In particular it is not uniform. For each nonzero integer $r$,
$$
|\widehat{\mu'}(r)|<\mu'(\mathbb T).
\tag{3}
$$
Moreover, if $f$ in (1) is constant, then there is a constant $B<\infty$ such that every arc $J$ of sufficiently small length $\varepsilon$ satisfies
$$
\mu(J)\leq B\varepsilon^{3/5}.
\tag{4}
$$
This is a necessary interval-mass (Frostman) condition on $\mu$ under the constant-factor hypothesis.

We emphasize that (2)--(4) do not establish whether $f$ is constant. Nonuniformity of one factor does not rule out a uniform convolution. The result also does not assert that $\mu'$ is singular with respect to Haar measure; a density failing the indicated local integrability condition is not excluded.

## 2. Established representation of the lower measure

We state precisely the parts of Green--Sawhney [2] used in the proof. The notation below distinguishes unconditioned probabilities from finite, generally unnormalized, measures on infinite paths.

Let $(P_j)_{j\geq1}$ be independent $\operatorname{Pois}(1)$ variables under an ordinary probability $\mathbb P$. Set
$$
N_j=\sum_{i=1}^j P_i,
\qquad
W_j=j-N_j,\qquad W_0=0.
$$
This is the lower walk $\boldsymbol{\beta}'$ of [2]. Conditional on its path, there are $P_j$ independent labeled integers in bin $j$, obtained by mapping independent uniforms on $(j-1,j]$ through the function $\phi$ in [2, Definition 5.1 and Section 5.3]. Explicitly, with $H_t=\sum_{i=1}^t i^{-1}$ and $H_0=0$, an arrival $s$ maps to integer $t\geq1$ when
$$
H_{t-1}/\log 2<s\leq H_t/\log 2.
$$
Labels in a bin may be left in their independent sampling order, since distinct subset sums do not depend on that order. Each bin's law is supported on finitely many positive integers and has an atom of positive probability. By [2, Lemma 5.4, equation (5.6)], there is an absolute constant $C_1$ such that the mass of any atom in bin $j$ is at most $C_1 2^{-j}$.

For a fixed realization let $S_j$ be the set of all distinct subset sums of the multiset of integers in the first $j$ bins, including the empty sum. Put
$$
T_j=2^{-N_j}|S_j|,\qquad T_0=1.
$$
On a specified lower path this is exactly the variable $\tau^*_{\mathbf{x}\mid\beta'}(j)$ from [2, Definition 6.1 and equation (6.9)]. It satisfies $0<T_j\leq1$ and is nonincreasing, because adding $r$ labels creates at most $2^r$ translates of the preceding sum set. Consequently $T_\infty=\lim_jT_j$ exists, and may in general be zero.

Write
$$
h(m)=\lim_{L\to\infty}\sqrt L\,
\mathbb P\big(\min_{1\leq j\leq L}W_j\geq-m\big)
\qquad(m\geq0).
$$
This function is called $h'$ in [2, equation (8.2)]; we use $h$ only for this lower walk. Proposition 8.1 of [2] proves both
$$
h(m)=\sqrt{2/\pi}\,m+O(1),\qquad h(m)\asymp m+1.
\tag{5}
$$
For each fixed $m\geq0$, ordinary survival above $-m$ to time $L$ therefore tends to zero as $L\to\infty$. The finite Doob-conditioned measure denoted $\omega_m'$ in [2, Section 8.1] has total mass $h(m)$. Its mass on any cylinder specifying a legal path $w_1,\ldots,w_L$ with every $w_j\geq-m$ is
$$
\omega'_m(W_1=w_1,\ldots,W_L=w_L)
=h(m+w_L)\mathbb P(W_1=w_1,\ldots,W_L=w_L).
\tag{6}
$$
The measure is supported on paths which stay above that barrier forever. The normalized probability law is denoted $\mathbb Q_m=\omega'_m/h(m)$. Under either law the counts determine the path, and the distribution of the labels given the path remains the independent distribution already specified. We use the same notation for the extended measure including labels.

The endpoint bound from [2, Lemma 8.6, equation (8.15)], in its lower-walk version, gives a constant $C_2$ such that
$$
\omega'_m(W_j=s)\leq C_2(m+1)^2(s+m+1)^2j^{-3/2}
\qquad(m\geq0,\ s\geq-m,\ j\geq1).
\tag{7}
$$

Finally put $c=-\log\log 2/\log 2>0$. Proposition 15.6 and equation (15.24) of [2] give weak convergence of positive measures $\mu'^{(L)}$ to $\mu'$, where for a Lipschitz test function $\psi$,
$$
\int\psi\,d\mu'^{(L)}
=\sum_{m\geq0}\int_{\{\min W=-m,\ \operatorname{argmin}W\leq L\}}
\mathbb E\left[T_L^c\psi(\log_2 T_L)\mid W\right]\,d\omega'_m(W).
\tag{8}
$$
The minimum includes time zero, and the relevant minimum has been attained in the first $L$ steps. In particular every path under $\omega'_0$ has minimum zero attained at time zero. The $m=0$ term of (8) is therefore the entire positive weighted pushforward
$$
\int T_L^c\psi(\log_2 T_L)\,d\omega'_0
\tag{9}
$$
on paths and labels. Formula (8) holds as a measure identity, by identifying positive pushforward measures on the circle through their Lipschitz integrals. Thus (9) provides a lower bound on the mass of any Borel arc for $\mu'^{(L)}$. No quantitative convergence in (8) is required for our proof.

## 3. Two estimates for the conditioned tail

We first give an elementary estimate of the loss in $T_j$. The argument is related to the translate-overlap calculation in [2, Lemma 6.4], but its conditional form will be explicit.

**Lemma 3.** Conditional on any complete lower path and any fixed labels through bin $j-1$, the expected loss in bin $j$ is at most
$$
\mathbb E[T_{j-1}-T_j\mid W,\ \text{labels through bin }j-1]
\leq C_1\,2^{-W_j}.
\tag{10}
$$

**Proof.** Write $r=P_j$ and $M=|S_{j-1}|$. The multiset of candidates for the new distinct sums consists of one copy of every $s+\sum_{i=1}^r\epsilon_i X_i$ for each $s\in S_{j-1}$ and each $\epsilon\in\{0,1\}^r$, where $X_i$ are the independent new labels. Its cardinality with multiplicity is $2^r M$. The number of duplicate occurrences beyond the first copy of each value is at most the number of distinct pairs of equal candidates. Equality of candidates with the same $\epsilon$ forces equality of their preceding sums, so no such pair of distinct candidates needs counting. For $\epsilon\neq\epsilon'$, on conditioning on all but a label with nonzero coefficient in
$$
\sum_{i=1}^r(\epsilon_i-\epsilon'_i)X_i=s'-s,
$$
the remaining coefficient is $1$ or $-1$, and at most one value of that label can create equality. The probability is at most $C_1 2^{-j}$. There are at most $4^r M^2$ ordered pairs of candidates. Dividing the expected duplicate count by $2^{N_j}$ and using $M\leq2^{N_{j-1}}$ gives
$$
C_1 2^{-j}\frac{4^r M^2}{2^{N_{j-1}+r}}
\leq C_1 2^{N_j-j}.
$$
The left-hand normalized duplicate count is exactly $T_{j-1}-T_j$. If $r=0$ there is no loss. This proves (10). $\square$

**Lemma 4.** Under $\mathbb Q_H$, where $H$ is a nonnegative integer, let the absolute future height be $Y_j=H+W_j$. For any integer $a$ with $0\leq a\leq H$, the event $E_a=\{Y_j\geq a\text{ for all }j\geq1\}$ has probability
$$
\mathbb Q_H(E_a)=\frac{h(H-a)}{h(H)}.
\tag{11}
$$
Conditional on $E_a$, the shifted future height $Y_j-a$ has the law of $(H-a)+W_j$ under $\mathbb Q_{H-a}$. In particular there is an absolute constant $C_3$ such that
$$
\mathbb E_{\mathbb Q_H}\left[\sum_{j\geq1}2^{-Y_j}\,\middle|\,E_a\right]
\leq C_3(H+1)2^{-a}.
\tag{12}
$$

**Proof.** To avoid any assumption about an infinite-time stopping operation, put $m=H-a$. For a cylinder $C$ involving the first finitely many steps, require the ordinary walk to stay above $-m$ through time $K$, with $K$ larger than the cylinder length. By (6) the unnormalized mass under $\omega'_H$ of this finite event is the ordinary expectation of $h(H+W_K)$ on the event. The corresponding expression with $h(m+W_K)$ is precisely $\omega'_m(C)$; the latter measure is supported above $-m$. On the ordinary survival event, (5) bounds the difference between the two integrands uniformly in $W_K$ by $O(a+1)$. For each fixed $H,a$, ordinary survival above $-m$ tends to zero. Hence the difference of the two expectations tends to zero. By continuity from above of finite measures,
$$
\omega'_H(C\cap E_a)=\omega'_m(C)
$$
for every cylinder $C$ (an illegal cylinder on either side has mass zero). Consequently the restricted measures agree, and normalization proves (11) and the conditional law.

By (7) and $h(m)\asymp m+1$,
$$
\mathbb Q_m(W_j=s)\leq C_4(m+1)(s+m+1)^2j^{-3/2}.
$$
Therefore, writing $u=s+m$,
$$
\begin{aligned}
\mathbb E_{\mathbb Q_H}\left[\sum_{j\geq1}2^{-Y_j}\,\middle|\,E_a\right]
&=2^{-a}\sum_{j\geq1}\sum_{u\geq0}2^{-u}
\mathbb Q_m(W_j=u-m)\\
&\leq C_4(m+1)2^{-a}
\left(\sum_{j\geq1}j^{-3/2}\right)
\left(\sum_{u\geq0}(u+1)^2 2^{-u}\right).
\end{aligned}
$$
Both series converge, and $m\leq H$, proving (12). $\square$

Formula (6) also shows directly that, after any legal prefix ending at height $H$ under $\omega'_0$, the future relative walk has law $\mathbb Q_H$. This depends on the prefix counts only through $H$. The conditional label law is still independent in the future bins.

## 4. A favorable prefix

Fix the integer $q\geq1$ for Theorem 1. Choose an integer $b\geq\max(1,q-1)$ and a positive integer $v$ having positive probability in the law of bin $b$. Specify the following seed in the ordinary process: every bin before $b$ is empty, and bin $b$ contains exactly $q-1$ labels, all equal to $v$. This event has positive probability; for $q=1$ the bin is simply empty. No walk height is negative on this prefix. Its subset-sum set is
$$
\{0,v,2v,\ldots,(q-1)v\},\qquad
t_q:=\frac{q}{2^{q-1}}.
\tag{13}
$$
The normalized distinct-sum count is $t_q$. Require also that the next $J$ bins are empty, where the fixed integer $J$ will be chosen large enough below. Put $L=b+J$. Thus the first $L$ bins contain exactly the seed, and $W_L=L-(q-1)\geq0$.

For the next $n$ bins, temporarily replace the independent Poisson count law of mean one by independent counts of mean
$$
\lambda=\frac58.
$$
The distribution of labels conditional on counts is unchanged. If $M_j$ is the cumulative new count through the $j$th new bin, write
$$
\lambda_1=\frac{17}{27},\qquad \eta=\frac1{1000}.
$$
We have $\lambda<\lambda_1<1$ and $3^{\lambda_1}<2$, the latter following from $3^{17}<2^{27}$. Under the tilted count law, the event
$$
M_j\leq\lambda_1j\ (1\leq j\leq n),\qquad
|M_n-\lambda n|\leq\eta n
\tag{14}
$$
has probability bounded below by a fixed positive constant for all sufficiently large $n$.

For completeness, condition initially on the first $K$ tilted bins being empty. For $j>K$, the remaining count to time $j$ is $\operatorname{Pois}(\lambda(j-K))$. By exponential Markov's inequality there is $d>0$, depending only on $\lambda,\lambda_1$, such that the probability of exceeding $\lambda_1 j$ conditional on these empty bins is at most $e^{-dj}$. Indeed one can take a sufficiently small $u>0$ with $u\lambda_1>\lambda(e^u-1)$. Choose $K$ large enough that the sum of these upper bounds over $j>K$ is less than $1/4$. Also the probability of the endpoint condition in (14), given the first $K$ bins are empty, tends to one by the variance estimate for the remaining Poisson variable. Combining these observations with the fixed probability $e^{-\lambda K}$ of the empty bins proves the assertion.

For any counts satisfying (14), the walk stays nonnegative throughout this new prefix, and its terminal height $H=W_{L+n}$ satisfies
$$
H=L+n-(q-1)-M_n\geq (1-\lambda-\eta)n=\frac{187}{500}n.
\tag{15}
$$
We next show that for a fixed such count path, with conditional label probability at least $3/4$, the new labels create *no coincidences* between distinct pairs consisting of a seed sum and a subset of the new labels.

A coincidence involving at least one nonzero difference coefficient of a new label can be written
$$
uv+\sum_{i}\theta_i X_i=0,\qquad
-(q-1)\leq u\leq q-1,\quad
\theta_i\in\{-1,0,1\},
\tag{16}
$$
where $u$ is an integer, the variables $X_i$ range over the new labels, and the vector $(\theta_i)$ is nonzero. Take $j$ to be the latest new bin containing any nonzero difference coefficient. The number of potential coefficient vectors for the labels through this bin is at most $3^{M_j}$, and there are $2q-1$ possibilities for $u$. In each such vector choose a nonzero coefficient in bin $L+j$ by its independent label index. On revealing all other labels, at most one integer value of the chosen label can satisfy (16). Its probability is at most $C_1 2^{-L-j}$. No conditioning on collision events is used in this bound. Hence the conditional probability of any such collision is bounded by
$$
C_1(2q-1)2^{-L}\sum_{j=1}^n3^{M_j}2^{-j}
\leq C_1(2q-1)2^{-L}\sum_{j\geq1}
\left(\frac{3^{\lambda_1}}{2}\right)^j.
\tag{17}
$$
The infinite geometric series is finite. By increasing the fixed $J$, this upper bound is less than $1/4$, uniformly in $n$ and in the count paths in (14). Distinct seed sums themselves are different since $v>0$. Thus on the desired collision-free event the new sum set has exactly $q\,2^{M_n}$ distinct members. Since the total number of labels is $q-1+M_n$,
$$
T_{L+n}=t_q.
\tag{18}
$$
The seed could have had many coincident subset representations; it was only the new distinct sums that were required not to collide.

On the new count prefix the Radon--Nikodym ratio of the original independent mean-one law to the independent mean-$\lambda$ law is
$$
e^{-(1-\lambda)n}\lambda^{-M_n}.
$$
The endpoint condition in (14) yields the lower bound
$$
e^{-In},\qquad
I=1-\lambda+(\lambda-\eta)\log\lambda.
\tag{19}
$$
All the initial seed and empty-bin conditions are under the original law and have a fixed positive probability depending on $q,b,J,v$. The labels keep the same law under the tilt. It follows from (14), (17), and (19) that for all sufficiently large $n$, the ordinary probability of this entire favorable finite prefix is at least $c_q^{(1)}e^{-In}$ for some $c_q^{(1)}>0$. Under the finite measure $\omega'_0$ the favorable prefix receives additionally the factor $h(H)$ in (6). By (5) this factor is bounded below by a positive absolute constant. After absorbing it, the favorable prefix still has $\omega'_0$ mass at least
$$
c_q^{(2)}e^{-In}.
\tag{20}
$$
The terminal height also has the deterministic upper bound $H\leq L+n$, as all counts are nonnegative.

## 5. Stabilization after the favorable prefix

For each favorable prefix ending at height $H$, choose the integer
$$
a=\lfloor 19H/20\rfloor.
$$
For all sufficiently large $n$, (5), (11) and (15) imply that the conditional probability under $\omega'_0$ that the future height never falls below $a$ is bounded below by a positive absolute constant. Indeed $(H-a)/(H+1)$ is bounded below by a positive constant for large $H$, and $h(H-a)/h(H)\asymp(H-a+1)/(H+1)$.

Given this event, apply (10) at every subsequent bin and sum the conditional expected losses. The estimate holds uniformly in the already fixed prefix labels. The conditional future height law in Lemma 4 yields
$$
\mathbb E[T_{L+n}-T_\infty\mid\text{prefix, future stays above }a]
\leq C_5(H+1)2^{-a}.
\tag{21}
$$
Justification of the infinite sum is immediate from nonnegativity of each loss and monotone convergence. In more detail, condition first on the full future count path and use (10) for the labels sequentially; then average over the conditioned future path using (12).

Put $\epsilon_n=2^{-n/3}$. Equations (15) and the definition of $a$ give
$$
a\geq \frac{19}{20}\frac{187}{500}n-1
=\frac{3553}{10000}n-1.
$$
Since $3553/10000>1/3$ and $H\leq L+n$, the right-hand side of (21) is $o(\epsilon_n)$, uniformly over favorable prefixes. Markov's inequality shows that, for all sufficiently large $n$, conditional probability at least $1/2$ on the future-height event satisfies $T_{L+n}-T_\infty\leq\epsilon_n$. Combining with (18), (20) and the positive lower bound on the future-height event, we have constructed events $F_n$ of mass
$$
\omega'_0(F_n)\geq c_q^{(3)}e^{-In},
\qquad
t_q-\epsilon_n\leq T_\infty\leq T_{L+n}=t_q
\quad\text{on }F_n.
\tag{22}
$$
All constants may depend on the fixed $q$ and seed choices but not on $n$. In particular $T_\ell\in[t_q-\epsilon_n,t_q]$ for every $\ell\geq L+n$ on $F_n$, by monotonicity.

## 6. Passing to the limiting measure

For all sufficiently large $n$ take $\epsilon_n<t_q/2$. Then on $F_n$ every $T_\ell$ for $\ell\geq L+n$ has $T_\ell^c\geq(t_q/2)^c>0$, and its logarithm modulo one lies in the closed arc
$$
A_n=[\log_2(t_q-\epsilon_n),\log_2 t_q]_{\mathbb T}.
$$
The $m=0$ term (9) gives
$$
\mu'^{(\ell)}(A_n)\geq (t_q/2)^c\,\omega'_0(F_n)
\geq c_q^{(4)}e^{-In}
\qquad(\ell\geq L+n).
$$
Here $n$ is held fixed while taking $\ell\to\infty$. By the closed-set part of the Portmanteau theorem and weak convergence in (8), we obtain
$$
\mu'(A_n)\geq c_q^{(4)} e^{-In}.
\tag{23}
$$
Thus a lower bound for this limiting measure has been proved without exchanging the tilted-prefix length with the weak-limit index.

The right endpoint of $A_n$ is $\log_2 q$ modulo one, since $\log_2 t_q=\log_2 q-(q-1)$. Its length is at most $D_q\epsilon_n$ for $D_q=2/(t_q\log 2)$, by the mean-value theorem on $[t_q/2,t_q]$. For sufficiently large $n$ this length is less than one. Define $d_n=D_q 2^{-n/3}$. The arc ending at $\log_2 q$ of length $d_n$ contains $A_n$. The cost in (19) satisfies
$$
I=\frac38-\frac{78}{125}\log(8/5)
<\frac38-\frac{78}{125}\frac6{13}
=\frac{87}{1000}.
$$
The strict bound $\log(8/5)>6/13$ follows by integrating $2/(1-z^2)$ from $0$ to $z=3/13$, and similarly $\log 2>2/3$. Consequently
$$
a_0:=\frac{3I}{\log 2}<\frac{783}{2000}<\frac25.
\tag{24}
$$
(The nonnegative cost $I$ is also clear from the usual Poisson relative entropy, or $\log x\leq x-1$, and $\lambda-\eta<\lambda<1$.) Equation (23) is a lower bound of order $d_n^{a_0}$ on the larger arc. Given any sufficiently small $\varepsilon>0$, choose $n$ with
$$
d_n\leq\varepsilon<d_{n-1}=2^{1/3}d_n.
$$
Monotonicity in arc length and (24) yield (2), after adjusting the positive constant for this fixed $q$. This proves Theorem 1.

We record that no finite subset-sum experiment, no numerical approximation to $\mu'$, and no rate for its weak convergence are involved in Theorem 1.

## 7. Consequences for the measure and the open problem

The phases $\log_2 q$ modulo one for integers $q\geq1$ are dense in the circle. One way to see this is to take integers in $[2^j,2^{j+1})$, divide by $2^j$, and let $j$ grow. The resulting meshes are dense in $[1,2]$; $\log_2$ maps this interval continuously onto $[0,1]$. By (2) every nonempty open arc contains a smaller closed left-hand arc with positive mass. This proves full support.

Suppose the restriction of $\mu'$ to a nonempty open arc $U$ had a density $w\in L^{5/3}(U)$. Choose a phase $\log_2 q$ in the interior and let $B_\varepsilon=[\log_2 q-\varepsilon,\log_2 q]_{\mathbb T}\subset U$. Hölder's inequality gives
$$
\mu'(B_\varepsilon)\leq
\|w\,1_{B_\varepsilon}\|_{5/3}\,\varepsilon^{2/5}
=o(\varepsilon^{2/5}),
$$
because the local $L^{5/3}$ norm tends to zero as the arc shrinks. This contradicts (2), proving the asserted absence of a local $L^{5/3}$ density, and in particular nonuniformity. The same conclusion holds on every open arc, not merely near one phase.

If $r\neq0$ and the modulus of the Fourier coefficient attained the total mass, equality in the triangle inequality for the integral of $e^{-2\pi irx}$ would force this character to be constant $\mu'$-almost everywhere. Its level sets are finite, whereas $\mu'$ has full support. This proves (3). It also follows from full support and continuity and nonconstancy of $g$ that, pointwise,
$$
\min g\,\mu'(\mathbb T)<(g*\mu')(x)<\max g\,\mu'(\mathbb T).
$$
Taking extrema on the compact circle and convolving with the other positive measure gives the strict comparison
$$
\frac{\max f}{\min f}<\frac{\max g}{\min g}.
$$
This strict inequality is not an assertion that the ratio on the left is greater than one.

Finally, suppose $f$ is constant. Since $\widehat g(r)\neq0$ at every nonzero integer $r$, (1) implies $\mu*\mu'$ is Haar measure multiplied by $\mu(\mathbb T)\mu'(\mathbb T)$. For $0<\varepsilon<1/2$, put $B=[-\varepsilon,0]_{\mathbb T}$. Theorem 1 with $q=1$ gives $\mu'(B)\geq A_1\varepsilon^{2/5}$ for all sufficiently small $\varepsilon$. If $J$ is an arbitrary arc of length $\varepsilon$, its Minkowski sum with $B$ is contained in a closed arc of length $2\varepsilon$ in the circle. By the definition of convolution and positivity,
$$
\mu(J)\mu'(B)
\leq(\mu*\mu')(J+B)
\leq2\varepsilon\,\mu(\mathbb T)\mu'(\mathbb T).
$$
Rearranging gives (4), with a constant independent of $J$. Thus a violation of this necessary interval-mass condition by the upper measure $\mu$ would settle the nonconstancy problem. We have not established such a violation, or a common nonzero Fourier coefficient.

The contribution of this note is the power-law concentration and full support of $\mu'$, with its local integrability obstruction and necessary condition for constant $f$. The asymptotic (1), the walk representation, and all fluctuation and bin estimates explicitly invoked in Section 2 are due to [2]. The proof does not address the monotonicity question in Problem 87 or claim a resolution of its constant-factor question.

## 8. Verification and references

The accompanying standard-library Python script checks the exact arithmetic of the parameter choices, the finite seed/collision reduction, and the translate-overlap counting argument (including finite nonuniform label laws). The output is included as a regression record. These checks are not a numerical simulation of $\mu'$ and are not used to prove the limiting claims. The proof uses the cited results of Green and Sawhney and the analytic arguments above.

[1] B. Green, *100 Open Problems*, Problem 87, printed pages 41--42, including the 2025 update. Author's document: <https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf>.

[2] B. Green and M. Sawhney, *The proportion of permutations fixing a k-set*, arXiv:2604.28116v1, 30 April 2026. Theorem 1.1, Proposition 1.4, Definition 5.1, Sections 5.3 and 8.1, Lemma 5.4, Definition 6.1, Lemma 6.4, Proposition 8.1, Lemma 8.6, Lemma 10.1 and Proposition 15.6. <https://arxiv.org/abs/2604.28116v1>, full text <https://arxiv.org/html/2604.28116v1>.
