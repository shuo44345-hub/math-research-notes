---
title: "Eventual strict monotonicity in Kelly's two Condorcet conjectures for even electorates"
author: "AI-assisted research note"
date: "1 January 2027"
---

## Abstract

Under impartial culture, let $C(m,n)$ be the probability that at least one of $m$ candidates is a weak Condorcet winner among $n$ voters, with ties in pairwise contests permitted. We prove two strict eventual inequalities. For each fixed $m\ge3$,

$$
C(m,2k)-C(m,2k+2)\sim A_m k^{-3/2},
\qquad A_m>0.
\tag{1}
$$

The case $m=3$ of eventual positivity was established in 1979; the result for every fixed $m\ge4$ is the new range of Kelly's second conjecture. For each fixed even $n=2\ell\ge4$, let $h=\ell+1$, $d=n/h$, and $E_h$ be the $h$-th elementary symmetric polynomial in $n$ variables. Then

$$
C(m,n)-C(m+1,n)\sim (d-1)K_n m^{-d},
\qquad
K_n=\int_{\mathbb R_+^n}e^{-E_h(z)}\,dz\in(0,\infty).
\tag{2}
$$

Thus Kelly's first conjecture holds for every fixed even electorate size $n\ge6$ when the number of alternatives is sufficiently large. The first proof treats a lattice finite difference directly, with a positive coefficient on pivotal tie faces. The second uses a scaled independent-score integral and controls the change in the overcount from multiple weak winners. Neither result asserts strict monotonicity for all even parameter values or a threshold uniform in the other parameter.

**Status.** An AI-assisted mathematical research note with two independent internal AI reviews and exact finite regression checks. It is not externally peer-reviewed or formally verified in Lean. Literature scope is limited to the consulted sources; no absolute priority claim is made.

## 1. The two conjectures and the even-electorate gap

Each of the $n$ voters independently selects a uniform strict ranking of $m$ labeled alternatives. A candidate is a weak Condorcet winner if, against each other candidate, at least half the voters rank it higher. Thus there may be several weak winners. Write $C(m,n)$ for the probability of one or more such winners. We use $m$ for alternatives and $n$ for voters throughout, including when a cited source uses the notation in the opposite order.

The two conjectures of Kelly [1], as recorded and investigated by Fishburn, Gehrlein and Maskin [2, pp. 229--230, Conjectures 1 and 2], are:

- $C(m,n)>C(m+1,n)$ for $m\ge3$ and $n=3$ or $n\ge5$.
- $C(m,n)>C(m,n+2)$ for $m\ge3$ and $n=1$ or $n\ge3$.

Their even-electorate ranges are therefore $n\ge6$ and $n\ge4$ respectively. The exception $n=2$ in the second conjecture is necessary, since $C(3,2)=C(3,4)=1$ [2]. The 1979 paper proves the second inequality for three alternatives and all sufficiently large even electorates [2, Theorem 5]; it does not prove the corresponding general result for arbitrary fixed $m$. Its earlier single-designated-candidate inequalities are not statements about the union of winner events.

Kim and Shin [3, Theorems 1.1 and 1.2] prove both conjectures for odd electorates, where pairwise ties cannot occur and at most one candidate can be a winner. They explicitly distinguish their strict-winner definition from Kelly's tie-permitting one. The odd results cannot be used to replace the probability of a union of weak-winner events by the expected number of weak winners in even electorates.

The literature contains substantial asymptotic estimates. Krishnamoorthy and Raghavachari [4] prove strict monotonicity in the candidate count of the limiting impartial-culture winner probability as the number of voters tends to infinity. This entails the first inequality for a fixed $m$ and sufficiently large $n$, which is not the order of limits addressed by (2). Caizergues, Durand, Noy, de Panafieu and Ravelomanana [5, Section 8, Theorem 10] derive asymptotic corrections to the probability for a designated candidate. Their paper also explains how to change the threshold for a designated weak winner [5, Section 3.1]. Their explicit scope limitation, however, excludes the union calculation when several designated winner events may occur. We need the sign of the difference at consecutive even electorates, not merely a leading asymptotic or a designated-candidate correction.

For a fixed odd electorate, Sauermann [6, Theorem 1] determines the sharp large-alternative asymptotic using the elementary symmetric polynomial integral. The independent-score representation and integrability of these elementary symmetric integrals [6, Lemma 3] are established techniques. We give a short integrability argument for completeness. Pittel [7] and the related recent public work surveyed in [8] concern strict winners and/or joint growth; these do not address the two weak-winner first differences established here. Bounded searches of the recent literature and public GitHub sources did not find a proof of either new even-electorate range. The original Kelly publication metadata are given in [1]; the exact historical conjecture statements used here were checked directly in [2].

## 2. A lattice representation for consecutive even electorates

Fix the number $m\ge3$ of alternatives, and put $D=\binom m2$. Index the coordinates of $\mathbb R^D$ by unordered pairs $\{i,j\}$ with $i<j$. For a single uniformly random ranking, write $Y_{ij}=1$ if $i$ is ranked ahead of $j$ and $Y_{ij}=-1$ otherwise. Reversing the ranking changes every coordinate's sign, so $Y$ is centrally symmetric.

For two independent voters define the integer-valued vector

$$
X=\frac{Y^{(1)}+Y^{(2)}}{2}\in\{-1,0,1\}^D.
$$

Let $X_1,X_2,\ldots$ be independent copies of $X$, and let $S_k=X_1+\cdots+X_k$. With $2k$ voters the pairwise majority outcomes are given by the signs of $S_k$; zero means a tied contest. Define $E\subseteq\mathbb R^D$ to consist of the sign configurations in which at least one candidate has no pairwise loss. Then

$$
C(m,2k)=\mathbb P(S_k\in E).
\tag{3}
$$

The law of $X$ is symmetric, has mean zero, and has support containing $0$ and every signed coordinate vector $\pm e_{ij}$. Indeed, a ranking together with its reverse yields $X=0$. Choose a ranking in which $i,j$ are adjacent, interchange just those entries, and take the first ranking and the reverse of the interchanged ranking. Their pair-comparison signs cancel except in the $ij$ coordinate, which gives one of the signed unit vectors. Both signs follow by reversing both votes. These events have positive probabilities.

Consequently the covariance matrix $\Sigma=\operatorname{Cov}(X)$ is positive definite: any nonzero linear functional takes genuinely distinct values on the support. Also the characteristic function $\chi(t)=\mathbb E e^{\mathrm i t\cdot X}$ has modulus strictly smaller than one on the fundamental cube $[-\pi,\pi]^D$ except at $t=0$. In fact, equality in the triangle inequality for this expectation would make all support phases equal; the atoms $0,\pm e_{ij}$ then force every coordinate of $t$ to be a multiple of $2\pi$. Thus there are no additional lattice periodicity terms.

Let

$$
f(x)=\frac{1}{(2\pi)^{D/2}\sqrt{\det\Sigma}}
     \exp\left(-\frac12 x^{\mathsf T}\Sigma^{-1}x\right),
$$

the centered Gaussian density of covariance $\Sigma$, and define

$$
g(x)=-\frac12\sum_{a,b=1}^{D}
     \Sigma_{ab}\frac{\partial^2 f}{\partial x_a\partial x_b}(x).
\tag{4}
$$

All constants in the rest of this section may depend on the fixed $m$, but not on $k$.

**Lemma 1 (local finite-difference estimate).** Uniformly for $z\in\mathbb Z^D$,

$$
\mathbb P(S_k=z)-\mathbb P(S_{k+1}=z)
=k^{-D/2-1}g(z/\sqrt k)+O_m(k^{-D/2-2}).
\tag{5}
$$

**Proof.** Fourier inversion on the integer lattice gives the difference as

$$
(2\pi)^{-D}\int_{[-\pi,\pi]^D}
e^{-\mathrm i t\cdot z}\chi(t)^k(1-\chi(t))\,dt.
\tag{6}
$$

Symmetry makes $\chi$ real and even. Finite support gives an analytic characteristic function. In a sufficiently small neighborhood of zero, $\chi>0$ and

$$
1-\chi(t)=\tfrac12 t^{\mathsf T}\Sigma t+O_m(|t|^4),
\qquad
\log\chi(t)=-\tfrac12 t^{\mathsf T}\Sigma t+O_m(|t|^4).
$$

Since $\Sigma$ is positive definite, we can choose a fixed sufficiently small radius $\delta>0$ and constant $c>0$ such that both $\log\chi(t)$ and $-t^{\mathsf T}\Sigma t/2$ are at most $-c|t|^2$ for $|t|\le\delta$. The mean-value inequality for the exponential function then gives

$$
\left|\chi(t)^k-e^{-kt^{\mathsf T}\Sigma t/2}\right|
\le Ck|t|^4e^{-ck|t|^2}.
$$

Thus the difference between the integrand factor $\chi(t)^k(1-\chi(t))$ and $e^{-kt^{\mathsf T}\Sigma t/2}\,t^{\mathsf T}\Sigma t/2$ is at most

$$
C'(k|t|^6+|t|^4)e^{-ck|t|^2}
$$

on this neighborhood. The integral of this error is $O_m(k^{-D/2-2})$, by substituting $t=u/\sqrt k$. On the complement of the neighborhood in the fundamental cube, compactness and the strict modulus bound give an exponentially small error. The tail of the Gaussian-polynomial integral beyond the neighborhood is also exponentially small. The unit-modulus oscillatory factor in (6) makes these bounds uniform in $z$.

Replacing the integral by its leading Gaussian-polynomial expression over $\mathbb R^D$ and setting $u=t\sqrt k$ gives (5), because multiplication by $u_a u_b$ in the Fourier integral corresponds to minus the mixed second derivative of the Gaussian density. $\square$

**Lemma 2 (summation of the finite difference).** With $s=k^{-1/2}$,

$$
C(m,2k)-C(m,2k+2)
=k^{-1}s^D\sum_{z\in E\cap\mathbb Z^D}g(sz)
+o_m(k^{-3/2}).
\tag{7}
$$

**Proof.** Restrict the sum in (5) initially to $\|z\|_\infty\le\sqrt k\log k$. There are $O_m(k^{D/2}(\log k)^D)$ such lattice points. The accumulated error in (5) is therefore $O_m(k^{-2}(\log k)^D)=o_m(k^{-3/2})$ for fixed $m$.

For $S_k$ and $S_{k+1}$, the bounded independent mean-zero increments give, by the elementary Hoeffding inequality and a union bound over the $D$ coordinates, total tail probability at most $O_m(\exp(-c_m(\log k)^2))$ at this cutoff (for all sufficiently large $k$). The density derivative $g$ is a polynomial times a positive definite Gaussian density. Its weighted lattice tail outside the same scaled cutoff $\|sz\|_\infty\le\log k$ is also smaller than any prescribed power of $k^{-1}$; this follows by bounding the polynomial times the Gaussian by $C\exp(-c'\|x\|^2)$ and comparing the resulting one-dimensional Gaussian lattice sums with integrals. Thus both tails can be restored with error $o_m(k^{-3/2})$. Equation (3) now yields (7). $\square$

## 3. A strictly positive coefficient on the tie faces

A sign stratum consists of points with a prescribed sign in $\{-,0,+\}$ at each coordinate, with $+$ and $-$ meaning strict positivity and strict negativity. A stratum with no zero entries is an open orthant, which we also call a chamber. The event $E$ is a union of whole sign strata. At a chamber, existence of a weak winner is the same as existence of a strict winner.

For a stratum $F$ with exactly one zero entry, denote by $O_+(F)$ and $O_-(F)$ its two adjacent open chambers obtained by changing this zero respectively to a positive and to a negative sign. Call $F$ pivotal if exactly one of these chambers is contained in $E$. Let $\mathcal F_m$ be the finite collection of pivotal strata. We integrate on such a face with $(D-1)$-dimensional coordinate Lebesgue measure, denoted $d\sigma$.

**Lemma 3 (one-tie face rule).** A stratum $F$ with exactly one tied comparison is contained in $E$ if and only if at least one of its adjacent chambers is contained in $E$.

**Proof.** Let the one tied contest be between $a,b$. A weak winner other than $a,b$ is unaffected by resolving this tie in either direction. If $a$ or $b$ is a weak winner, that candidate has strictly beaten all other alternatives, since there are no other ties, and becomes a strict winner when the single tie is resolved in its favor. Conversely, a strict winner in either adjacent chamber cannot acquire a loss when that one contest is changed to a tie. This proves the assertion even when both $a,b$ are weak winners on the face. $\square$

For a smooth rapidly decreasing function $u$ on the real line, the trapezoidal form of the Euler--Maclaurin formula gives

$$
s\sum_{j\ge1}u(sj)
=\int_0^\infty u(x)\,dx-\frac{s}{2}u(0)+O(s^2).
\tag{8}
$$

For completeness, the sum with the half-weight endpoint is the composite trapezoidal approximation to the integral; its total error is bounded by a constant times $s^2\int_0^\infty|u''(x)|\,dx$. The negative half-line follows by reflection. Applying this formula to each coordinate of a fixed-dimensional orthant gives the integral, minus $s/2$ times the integral over each coordinate face, plus $O(s^2)$. For the functions here the derivative bounds are integrable in each remaining coordinate, since every derivative is a polynomial times a positive definite Gaussian. Iterating the one-dimensional estimates or the product trapezoidal rule therefore gives the stated multivariate bound. For a fixed stratum of codimension $j$, the factor $s^D$ gives $s^j$ times its lower-dimensional Riemann sum; these sums remain bounded. This includes the zero-dimensional origin, whose measure is taken to be one.

**Lemma 4 (pivotal-face expansion).**

$$
s^D\sum_{z\in E\cap\mathbb Z^D} g(sz)
=\frac{s}{2}\sum_{F\in\mathcal F_m}\int_F g(x)\,d\sigma(x)
+O_m(s^2).
\tag{9}
$$

**Proof.** First consider the contribution of all good no-zero chambers. Applying (8) in each coordinate gives their bulk integrals and a contribution $-s/2$ times the face integral for each of their incident one-zero strata. Each good one-zero stratum contributes its leading $+s$ face integral. All strata with at least two zeros have total contribution $O_m(s^2)$, since there are finitely many.

For a one-zero stratum, let $a,b\in\{0,1\}$ indicate whether its two adjacent chambers are good. By Lemma 3 the stratum itself has indicator $\max(a,b)$. Its net coefficient at order $s$ is

$$
\max(a,b)-\tfrac12(a+b)
=\begin{cases}1/2,&a\ne b,\\0,&a=b.\end{cases}
$$

This is exactly the pivotal-face coefficient.

To evaluate the bulk term, put $f_t(x)=t^{-D/2}f(x/\sqrt t)$ for $t>0$. Differentiating the Gaussian density, or its Fourier transform, verifies

$$
\frac{\partial f_t}{\partial t}
=\frac12\sum_{a,b}\Sigma_{ab}\partial_a\partial_b f_t,
\qquad g=-\left.\partial_t f_t\right|_{t=1}.
\tag{10}
$$

Any chamber is a cone invariant under positive scaling, so its Gaussian mass $\int_O f_t$ is independent of $t$. Its integral of $g$ is consequently zero by (10). Differentiation under the integral is justified by a Gaussian bound on the derivative for $t$ in a compact neighborhood of one. Thus all bulk terms vanish individually, completing the proof. $\square$

On an individual pivotal face $F$ the same scaling gives

$$
\int_F f_t(x)\,d\sigma(x)=t^{-1/2}\int_F f(x)\,d\sigma(x),
$$

because the stratum is a $(D-1)$-dimensional cone. Differentiate at $t=1$, using (10), to obtain

$$
\int_F g(x)\,d\sigma(x)=\frac12\int_F f(x)\,d\sigma(x).
\tag{11}
$$

Combining (7), (9) and (11) proves (1) with

$$
A_m=\frac14\sum_{F\in\mathcal F_m}\int_F f(x)\,d\sigma(x).
\tag{12}
$$

The scale in (12) is important: $f$ has the covariance of the paired increment $X=(Y^{(1)}+Y^{(2)})/2$, and the difference is indexed by $k$, the number of voter pairs, not the number of individual voters.

It remains to check strict positivity. For any $m\ge3$, choose distinct candidates $a,b,c$, tie $a$ with $b$, let $a$ strictly defeat every candidate other than $b$, and let $b$ strictly lose to $c$. Choose arbitrary strict directions for all other pair coordinates. If the single tie is resolved in favor of $a$, then $a$ is a strict winner. If it is resolved in favor of $b$, then $a$ loses to $b$, $b$ loses to $c$, and every other candidate loses to $a$. Therefore the resulting one-tie stratum is pivotal. Its Gaussian surface integral is strictly positive, since $\Sigma$ is positive definite and this stratum is relatively open and nonempty in its coordinate hyperplane. The integrals are finite by Gaussian decay. We have proved $0<A_m<\infty$.

**Theorem 5 (Kelly C2 in the fixed-alternative, large-even-electorate regime).** For every fixed $m\ge3$ there exists $k_0(m)$ such that

$$
C(m,2k)>C(m,2k+2)\qquad(k\ge k_0(m)).
$$

More precisely, the positive asymptotic difference is (1) and (12). For $m=3$ the eventual inequality was already known from [2, Theorem 5]; the new range comprises all fixed $m\ge4$. The proof establishes a direct asymptotic for the difference, not merely two separate approximations whose errors could overwhelm the difference.

## 4. Fixed even electorate and a large number of alternatives

In this section fix $n=2\ell\ge4$ and set $h=\ell+1$, so $1<h<n$ and $d=n/h>1$. All implicit constants may depend on this fixed $n$.

For each voter and each candidate choose an independent uniform score on $[0,1]$, with larger scores ranked higher. The resulting rankings are independent uniform permutations, and ties in scores occur with probability zero. This representation is standard [3, Lemma 2.1; 6]. Given one candidate's score vector, let $x\in[0,1]^n$ be its coordinatewise deficit from one. A random rival beats this candidate in voter $i$ with probability $x_i$. The candidate is beaten in a pairwise majority contest exactly when the rival is preferred by at least $h$ voters. Put

$$
q(x)=\mathbb P\left(\sum_{i=1}^n B_i\ge h\right),
\qquad
p(x)=1-q(x),
$$

where the $B_i$ are independent Bernoulli random variables of respective parameters $x_i$.

Write

$$
E_h(x)=\sum_{\substack{I\subseteq[n]\\|I|=h}}\prod_{i\in I}x_i.
$$

The event defining $q$ is the union over $h$-subsets of voters of the event that all those voters prefer the rival. The union bound and the largest term give

$$
\frac{E_h(x)}{\binom nh}\le q(x)\le E_h(x).
\tag{13}
$$

Moreover, as a polynomial in the coordinates of $x$, $q$ has zero terms of total degree below $h$, and its homogeneous part of degree $h$ is precisely $E_h$. One way to see this is to sum over the subsets of voters who prefer the rival, multiply their Bernoulli parameters and the complementary failure factors, and observe that only subsets of size $h$ contribute to degree $h$. In particular, for every fixed $z\ge0$,

$$
m q(m^{-1/h}z)\longrightarrow E_h(z).
\tag{14}
$$

The expression on the left is used for sufficiently large $m$ so that its coordinate arguments belong to the unit cube.

**Lemma 6 (integrability and homogeneity).** For each $c>0$ the function $\exp(-cE_h(z))$ is integrable on the nonnegative orthant, and

$$
0<K_n:=\int_{\mathbb R_+^n}e^{-E_h(z)}\,dz<\infty,
\qquad
\int_{\mathbb R_+^n}E_h(z)e^{-E_h(z)}\,dz=dK_n.
\tag{15}
$$

**Proof.** The finiteness of this family of integrals is a known fact [6, Lemma 3]. Here is a direct proof in the required range. By symmetry sort the coordinates, $z_1\ge\cdots\ge z_n\ge0$. Ignoring the boundary of measure zero, write $t=z_h>0$, $w_i=z_i/t\ge1$ for $i<h$. The $n-h$ lower coordinates are in $[0,t]$, a set of volume at most $t^{n-h}$. The change of variables for the upper $h-1$ coordinates and $z_h$ has Jacobian $t^{h-1}$. Also $E_h(z)\ge z_1\cdots z_h=t^h\prod_{i<h}w_i$. Dropping the extra ordering among the $w_i$ bounds the integral by a constant times

$$
\int_{[1,\infty)^{h-1}}\int_0^\infty
t^{n-1}\exp\left(-ct^h\prod_{i<h}w_i\right)\,dt\,dw.
$$

The integral in $t$ is a finite positive constant (depending only on $c,n,h$) times $\prod_{i<h}w_i^{-n/h}$. As $d=n/h>1$, the remaining integrals converge. Positivity of $K_n$ is immediate. Since $E_h$ is homogeneous of degree $h$, the change of variables $z=c^{-1/h}u$ gives

$$
\int_{\mathbb R_+^n}e^{-cE_h(z)}\,dz=c^{-d}K_n.
$$

Differentiating at $c=1$ proves the second part of (15); domination by a constant times $e^{-E_h(z)/2}$ on a sufficiently small neighborhood of $c=1$ justifies the differentiation. $\square$

Let $N_m$ be the random number of weak winners among $m$ independent random score vectors. Conditional on the vector of a designated candidate, the other candidates' vectors are independent. Hence the expected number of weak winners is

$$
T_m=\mathbb E N_m=m\int_{[0,1]^n}p(x)^{m-1}\,dx.
\tag{16}
$$

This is not the existence probability. We first compute its difference exactly:

$$
T_m-T_{m+1}
=\int_{[0,1]^n}((m+1)q(x)-1)p(x)^{m-1}\,dx.
\tag{17}
$$

**Lemma 7 (one-candidate expectation difference).** As $m\to\infty$,

$$
T_m\sim K_n m^{1-d},
\qquad
T_m-T_{m+1}\sim(d-1)K_n m^{-d}.
\tag{18}
$$

**Proof.** In (16)--(17), set $x=m^{-1/h}z$, so $dx=m^{-d}dz$ and the scaled cube grows to the full nonnegative orthant. For fixed $z$, (14) gives $p(m^{-1/h}z)^{m-1}\to e^{-E_h(z)}$. Extend the scaled integrands by zero outside their cube. Using (13) and $1-q\le e^{-q}$, for $m\ge2$ we have, on the cube,

$$
p(x)^{m-1}\le\exp(-c_0 E_h(z))
$$

for a fixed $c_0>0$. For the integrand of (17), its absolute value is likewise bounded by $(1+2E_h(z))e^{-c_0E_h(z)}$, since $(m+1)q(x)\le2E_h(z)$. Both dominating functions are integrable by Lemma 6. Dominated convergence thus gives

$$
m^{d-1}T_m\to K_n,\qquad
m^{d}(T_m-T_{m+1})
\to\int(E_h(z)-1)e^{-E_h(z)}\,dz=(d-1)K_n>0.
$$

The second equality uses (15). $\square$

## 5. Correcting for multiple weak winners

Let $R_m=\mathbb E(N_m-1)_+$, where $u_+=\max(u,0)$. For every nonnegative integer $N$, $1_{\{N\ge1\}}=N-(N-1)_+$. Consequently,

$$
C(m,n)=T_m-R_m.
\tag{19}
$$

A leading estimate on $R_m$ alone would not suffice for the first difference of $C(m,n)$. We need to control $R_m-R_{m+1}$ at its own smaller scale.

For two specified candidate deficits $x,y$, define $p_2(x,y)$ as the probability that both candidates avoid a strict pairwise loss to an independent new rival. Conditional on $x,y$, this event may have dependence between the two contests, but it is an event involving only one rival vector. In particular,

$$
1-p_2(x,y)\ge \max(q(x),q(y))
\ge\tfrac12(q(x)+q(y)).
\tag{20}
$$

In examining two old candidates both being weak winners, the additional requirement that neither loses to the other can be omitted for an upper bound. All remaining rival vectors are independent conditional on the two designated vectors.

It follows from (13) and Lemma 6 that, for all fixed $c>0$,

$$
\int_{[0,1]^n}e^{-cmq(x)}\,dx=O_n(m^{-d}).
\tag{21}
$$

Indeed, rescale as before and use the lower bound on $q$ in (13). By nonnegativity and (20)--(21),

$$
\iint_{[0,1]^{2n}}p_2(x,y)^{m-b}\,dx\,dy=O_n(m^{-2d})
\tag{22}
$$

for each fixed integer $b$ and all large enough $m$. A useful refinement is

$$
\iint q(x)p_2(x,y)^{m-2}\,dx\,dy=O_n(m^{-1-2d}).
\tag{23}
$$

To see this, put $v=1-p_2(x,y)$. By (20), $q(x)\le v\le1$. For sufficiently large $m$,

$$
q(x)(1-v)^{m-2}\le v e^{-(m-2)v}
\le \frac{C}{m}e^{-mv/4}
\le\frac{C}{m}\exp\left(-\frac m8(q(x)+q(y))\right).
$$

The middle inequality follows from the boundedness of $t e^{-t/4}$ on the nonnegative half-line, with $t=mv$. Integration and (21) give (23). Equations (20)--(23) need no independence of the two contests against any one rival.

**Lemma 8 (first difference of the overcount).** For the fixed even electorate with $n\ge4$,

$$
R_m=O_n(m^{2-2d}),\qquad
|R_m-R_{m+1}|=O_n(m^{1-2d}).
\tag{24}
$$

**Proof.** Since $(N_m-1)_+\le\binom{N_m}{2}$, condition on two specified old candidate vectors and omit their mutual contest. They can both be weak winners only if both avoid a pairwise loss to each of the $m-2$ other old candidates. Conditional independence of these rivals gives the upper bound $p_2(x,y)^{m-2}$. Summing over pairs and using (22) gives the first part of (24).

For the second part, use a common independent sequence of candidate vectors and add the $(m+1)$-st vector to the first $m$. Adding an alternative cannot make an old non-winner become a weak winner: all old contests are unchanged. Let $L$ be the number of old weak winners defeated strictly by the new alternative, and let $I$ be the indicator that the new alternative is a weak winner among all $m+1$. Then

$$
N_{m+1}=N_m-L+I.
$$

Writing $r(u)=(u-1)_+$ for nonnegative integers, we have the deterministic bounds

$$
r(N_m)-r(N_{m+1})\le L\,1_{\{N_m\ge2\}},
\qquad
r(N_{m+1})-r(N_m)
\le 1_{\{I=1,\ N_m-L\ge1\}}.
\tag{25}
$$

For the first, if $N_m\le1$ the left side is nonpositive; otherwise $r$ is nondecreasing and one-Lipschitz, so losing $L$ old winners can reduce it by at most $L$. For the second, an increase requires both the newly added winner and at least one surviving old winner and can then be at most one.

Bound the first expectation in (25) by summing over ordered distinct old candidate labels $(a,b)$: candidate $a$ was a weak winner, another old candidate $b$ was a weak winner, and the new candidate strictly defeats $a$. Given the two old vectors $x,y$, omitting their mutual encounter gives probability at most

$$
p_2(x,y)^{m-2}q(x).
$$

Here the $m-2$ other old rivals and the one new rival are independent conditional on $x,y$, and the new rival's event is just the strict defeat of $a$. By (23) this expectation is $O_n(m^{1-2d})$ after summing over $m(m-1)$ choices.

For the second expectation in (25), sum over the $m$ possible surviving old winners. On this event the new candidate and that old candidate are both weak winners in the enlarged election, so against each of the $m-1$ other candidates both must avoid a strict defeat. Given the new and old candidate vectors, and again omitting the mutual contest, the conditional probability is at most $p_2(x,y)^{m-1}$. Equation (22) gives another bound $O_n(m^{1-2d})$. These two one-sided bounds give the absolute difference asserted in (24). They account for all possibilities for multiple old or new weak winners without assuming that the weak winner is unique. $\square$

By (18), (19) and (24), since $d>1$,

$$
C(m,n)\sim K_n m^{1-d},
\qquad
C(m,n)-C(m+1,n)\sim(d-1)K_n m^{-d}.
$$

Indeed, $m^{2-2d}=o(m^{1-d})$ and $m^{1-2d}=o(m^{-d})$. This proves (2).

**Theorem 9 (Kelly C1 in the fixed-even-electorate, large-alternative regime).** For each fixed even $n\ge6$ there exists $m_0(n)$ such that $C(m,n)>C(m+1,n)$ for all $m\ge m_0(n)$. In fact the difference has the positive asymptotic (2) for all fixed even $n\ge4$. The case $n=4$ is an additional consequence outside the stated range of Kelly's first conjecture, not an assertion for every $m$ when $n=4$.

## 6. Scope and reproducibility

Theorem 5 advances the second conjecture from the old fixed-$m=3$ eventual result to every fixed candidate count. Theorem 9 gives the first conjecture for large candidate counts at each fixed even electorate. Both results concern the original weak winner convention in impartial culture. Their bounds are asymptotic with one parameter fixed. We make no claim about a uniform cutoff, strict monotonicity at every finite parameter value, the general joint-growth regime, or a solution of the full even-electorate conjectures.

The sign of each first difference is established directly, not deduced by subtracting leading asymptotic equivalents without controlling the difference error. In particular, the multi-winner correction is essential to both arguments.

The supplementary Python 3 regression program checks the precise sign-stratum OR rule, pivotal strata, support and covariance properties of the paired lattice, finite exact election counts, Bernoulli polynomial expansions, the two-candidate joint probability inequality and the deterministic overcount inequalities (25). Run:

```text
python3 -B verify.py
```

All its finite arithmetic is exact. The regression is not the source of the mathematical asymptotics. The accompanying log is actual deterministic output.

## References

[1] J. S. Kelly, *Voting anomalies, the number of voters, and the number of alternatives*, Econometrica 42 (1974), 239--251. [DOI 10.2307/1911974](https://doi.org/10.2307/1911974). Historical bibliographic information and the conjecture statements are confirmed in [2]; the original 1974 full text was not directly accessible in our bounded source check.

[2] P. C. Fishburn, W. V. Gehrlein and E. Maskin, *Condorcet proportions and Kelly's conjectures*, Discrete Applied Mathematics 1 (1979), 229--252. [DOI 10.1016/0166-218X(79)90001-5](https://doi.org/10.1016/0166-218X(79)90001-5). [Author-posted original PDF](https://maskin.scholars.harvard.edu/sites/g/files/omnuum10606/files/maskin/files/condorcet_proportions_and_kellys_conjectures.pdf), Conjectures 1 and 2, printed p. 230; Theorem 5, printed p. 242.

[3] S. Kim and H. Shin, *Kelly's conjectures on Condorcet winner probabilities for odd electorates*, [arXiv:2610.29904v1](https://arxiv.org/abs/2610.29904v1), 21 October 2026, Theorems 1.1 and 1.2 and Lemma 2.1.

[4] M. S. Krishnamoorthy and M. Raghavachari, *Condorcet winner probabilities: a statistical perspective*, [arXiv:math/0511140](https://arxiv.org/abs/math/0511140), 2005. Monotonicity of the limiting probability in the number of candidates.

[5] E. Caizergues, F. Durand, M. Noy, É. de Panafieu and V. Ravelomanana, *Probability of a Condorcet winner for large electorates: an analytic combinatorics approach*, [arXiv:2505.06028v1](https://arxiv.org/abs/2505.06028v1), 2025. Section 1 (limitations concerning the union of multiple candidate events), Section 3.1 (weak threshold extension), Section 8 and Theorem 10 (designated-candidate asymptotics).

[6] L. Sauermann, *On the probability of a Condorcet winner among a large number of alternatives*, [arXiv:2203.13713v1](https://arxiv.org/abs/2203.13713v1), 2022. Theorem 1 (fixed odd electorates); elementary symmetric integrability in Lemma 3.

[7] B. Pittel, *On likelihood of a Condorcet winner for uniformly random and independent voter preferences*, [arXiv:2506.20613v5](https://arxiv.org/abs/2506.20613v5). Uses strict pairwise victories and studies joint growth.

[8] Public related source and scope notes for the strict joint-growth regime, [mxym/math, fixed revision 8c90ffb829bb33da58eff844bf50ec6a8b7de2b6](https://github.com/mxym/math/blob/8c90ffb829bb33da58eff844bf50ec6a8b7de2b6/research/condorcet-joint-growth/SOURCES.md). The note records the prior odd-electorate theorem and distinguishes its strict-even growth bounds from that result. This is not cited as peer-reviewed evidence of a weak-winner monotonicity result.

## Provenance

This note and its verification program were developed through AI collaboration. Mathematical proofs, references, scope and exact regression output received two independent internal AI reviews. The note has not received independent human expert peer review.
