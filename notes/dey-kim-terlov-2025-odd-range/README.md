---
title: "The odd-time collaboration inequality for simple random walks and small stationary masses"
subtitle: "Partial resolution of Dey–Kim–Terlov's Conjecture 3.1"
date: "2027-01-02"
geometry: margin=1in
fontsize: 11pt
---

## Abstract

Dey, Kim and Terlov proved that independent stationary-started reversible random walks collectively cover at least as many vertices in expectation as a single walk with the same total lifetime, in discrete time when the total lifetime is even or the chain is sufficiently lazy. They conjectured that the parity restriction can be removed. We prove the conjectured inequality for all connected finite simple unweighted graphs and also for all finite reversible chains with maximum stationary mass at most $1/3$. We give further sufficient local conditions for weighted chains. The proof bounds the negative part of the spectral measure of a killed transition matrix using the nonnegative vector of one-step killing probabilities. We also give an exact weighted counterexample to the stronger single-target avoidance inequality for mixed-parity lifetimes; it is not a counterexample to the aggregate expected-range conjecture. The unrestricted weighted case is not resolved.

## 1. Statement and the previous parity restriction

Let $P$ be a reversible transition matrix on a finite state space $V$ with stationary distribution $\pi$, and assume irreducibility. Thus $\pi(x)>0$ and $\pi(x)P(x,z)=\pi(z)P(z,x)$ for all $x,z$. Loops are permitted unless we explicitly consider simple graphs. We do not require aperiodicity in our results.

For a walk $(X_0,X_1,\ldots)$ started in $\pi$, let $R(t)=\{X_0,\ldots,X_t\}$, for integer $t\geq0$. For $k$ independent copies, each with an independent stationary start, use $R_i(t_i)$ for the range of the $i$th walk. The comparison is

\[
\mathbb E\left|\bigcup_{i=1}^k R_i(t_i)\right|
     \geq \mathbb E |R(T)|,\qquad
T=\sum_{i=1}^k t_i.
\tag{1}
\]

Dey, Kim and Terlov [1, arXiv version, Assumption I and Theorem 1.1, pp. 2--3] assume a finite time-homogeneous reversible irreducible aperiodic common chain, independent stationary starts for (1), and $k\geq2$. They prove (1) in continuous time with rate-one exponential clocks, for half-lazy discrete chains, and for discrete chains whenever $T$ is even. Their Conjecture 3.1 (p. 9) asks for the discrete-time result without the parity restriction. The theorem discussion takes positive lifetimes; we also allow zero, with range still including time zero. In the introduction to our proof we retain their old same-parity spectral comparison as an explicitly credited tool.

The main result is as follows.

**Theorem 1.** Inequality (1) holds for every $k\geq2$ and nonnegative integer lifetimes in each of these settings:

1. $P$ is the simple random walk on a finite connected simple unweighted graph;
2. $P$ is any finite irreducible reversible transition matrix with $\max_{y\in V}\pi(y)\leq1/3$;
3. more generally, each target vertex $y$ with $\pi(y)>1/3$ satisfies the following condition. Remove $y$ and then all zero rows of the resulting killed transition matrix, along with their corresponding columns. If there are remaining vertices, their total stationary mass is $m_y$ and the mean one-step survival probability on them, with weights $\pi(x)/m_y$, is at least $1/2$.

The third condition includes every unweighted graph in the first assertion. In all three settings we prove the stronger single-target inequality

\[
\prod_{i=1}^k \mathbb P_\pi(\tau_y>t_i)
      \leq\mathbb P_\pi(\tau_y>T)\qquad(y\in V),
\tag{2}
\]

where $\tau_y=\min\{t\geq0:X_t=y\}$. Aperiodicity is unnecessary. A one-state chain is trivial, so the proof assumes at least two states.

## 2. Avoidance probabilities and killed spectra

Fix $y$, put $\eta=\pi(y)$, and define

\[
q_j=\mathbb P_\pi(\tau_y>j),\qquad q_0=1-\eta=:m.
\]

Let $Q$ be the principal submatrix of $P$ on $V\setminus\{y\}$ and let $D$ be the diagonal matrix of the positive stationary masses on that set. Reversibility implies that $A=D^{1/2}QD^{-1/2}$ is real symmetric and entrywise nonnegative. Let $v$ have coordinates $\sqrt{\pi(x)}$ on this set. We then have

\[
q_j=v^\top A^jv,\qquad
w:=(I-A)v\geq0,\qquad w_x=\sqrt{\pi(x)}P(x,y).
\tag{3}
\]

All eigenvalues of $A$ are in $[-1,1]$, since it is a principal submatrix of the symmetric matrix similar to the reversible stochastic matrix $P$. Equation (3) follows by summing the mass of paths staying outside $y$ through time $j$. Its spectral representation is $q_j=\sum_\lambda \alpha_\lambda \lambda^j$, where $\alpha_\lambda$ is the squared norm of the projection of $v$ onto the eigenspace for $\lambda$ and $\sum\alpha_\lambda=m$. This is the same killed-chain representation used in [1, Section 2].

The identity

\[
\mathbb E\left|\bigcup_i R_i(t_i)\right|=|V|-\sum_{y\in V}\prod_i q_{t_i}(y),\qquad
\mathbb E|R(T)|=|V|-\sum_{y\in V}q_T(y)
\tag{4}
\]

follows by summing indicators of nonvisited vertices and using independence. Hence a per-target inequality $q_s q_t\leq q_{s+t}$ for arbitrary nonnegative $s,t$ implies (2) by induction, and then (1) by (4). Conversely, a violation for a single target need not violate (1).

The elementary moment covariance inequality for a nonnegative measure $\mu$ and two nondecreasing real functions $f,g$ reads

\[
\mu(1)\int fg\,d\mu\geq \left(\int f\,d\mu\right)\left(\int g\,d\mu\right).
\tag{5}
\]

Indeed, their difference is one half of the double integral of $(f(x)-f(z))(g(x)-g(z))$. Apply this to the spectral measure of $A$ when both $s,t$ are odd (both signed powers increase on $[-1,1]$), or to the absolute value of the spectrum when both are even. We obtain the old comparison $q_s q_t\leq m q_{s+t}$ in either same-parity case; compare [1, equations (6)--(8)]. The case with either time zero is trivial for the unnormalized inequality, since $m\leq1$. We must address mixed parity with $s$ odd, $t$ even and positive, so $t\geq2$ and $s+t\geq3$.

The additional constraint not available for an arbitrary signed spectral moment sequence is the nonnegative killing vector $w$ in (3).

## 3. The mixed-parity estimate

For $j\geq0$, write

\[
U_j=\sum_{\lambda\geq0}\alpha_\lambda\lambda^j,\qquad
N_j=\sum_{\lambda<0}\alpha_\lambda|\lambda|^j,\qquad
F_j=U_j+N_j.
\tag{6}
\]

Here powers of degree zero are interpreted as $1$, including at zero. Then $q_j=U_j+(-1)^jN_j$, and $F_j$ is the absolute spectral moment. If positive lifetimes are at issue, an isolated zero row of $Q$ (necessarily also a zero column after symmetrization) contributes only to $q_0$. We may omit such coordinates and use $v,A,w$ on the remaining space for $j\geq1$. In that convention, let $m'$ be the squared norm of the remaining $v$, so $m'\leq m$, $U_0\leq m'$, and the positive moments $q_j$ are unchanged. Equation (3) still holds on the remaining coordinates. If the remaining space is empty, all $q_j=0$ for $j\geq1$.

If $q_1>0$, then $U_1>0$ and $U_0>0$. More generally, if $U_1=0$, then $q_1=0$ and monotonicity of survival implies that all $q_j=0$ for $j\geq1$, so there is nothing to prove. In the nontrivial case set

\[
r=\frac{U_1}{U_0}\in(0,1].
\]

By (5), or the Cauchy--Schwarz moment inequality, the ratios $U_j/U_{j-1}$ are nondecreasing. In particular,

\[
U_j\geq r U_{j-1}\quad(j\geq1),\qquad
r\geq\frac{q_1}{m'}.
\tag{7}
\]

The latter inequality uses $U_1\geq q_1$ and $U_0\leq m'$.

**Lemma 2.** For positive even $t$, and odd $n\geq3$, respectively,

\[
N_t\leq a(r) U_t,\qquad
N_n\leq b(r) U_n,
\qquad
a(r)=\frac{1-r}{16r^2},\quad
b(r)=\frac{1-r}{16r^3}.
\tag{8}
\]

**Proof.** For every positive odd integer $\ell$, nonnegativity of $A$ and $w$ gives

\[
0\leq w^\top A^\ell w
=\sum_{\lambda\geq0}\alpha_\lambda(1-\lambda)^2\lambda^\ell
 -\sum_{\lambda<0}\alpha_\lambda(1+|\lambda|)^2|\lambda|^\ell.
\tag{9}
\]

For $0\leq x\leq1$ we have $x/(1+x)^2\leq1/4$ and $x^2/(1+x)^2\leq1/4$. For even $t\geq2$, take $\ell=t-1$ in (9), multiply the negative summands by the bound on $x/(1+x)^2$, and use $x(1-x)\leq1/4$ on the positive side:

\[
\begin{aligned}
N_t
&\leq\frac14 \sum_{\lambda\geq0}\alpha_\lambda(1-\lambda)^2\lambda^{t-1}\\
&\leq \frac{U_{t-2}-U_{t-1}}{16}
 \leq \frac{1-r}{16r^2}U_t .
\end{aligned}
\]

For odd $n\geq3$, use $\ell=n-2$ and $x^2/(1+x)^2\leq1/4$ to obtain

\[
\begin{aligned}
N_n
&\leq\frac14\sum_{\lambda\geq0}\alpha_\lambda(1-\lambda)^2\lambda^{n-2}\\
&\leq \frac{U_{n-3}-U_{n-2}}{16}
 \leq \frac{1-r}{16r^3}U_n .
\end{aligned}
\]

These bounds also apply when $\ell=1$ and the exponents $t-2$ or $n-3$ are zero. In each case the last step is (7). $\square$

**Corollary 3 (local criterion).** For positive lifetimes, the mixed-parity inequality $q_s q_t\leq q_{s+t}$ holds for every odd $s$ and even $t$ if

\[
U_0(1+a(r))+b(r)\leq1 .
\tag{10}
\]

In particular it suffices for $m'(1+a(r_*))+b(r_*)\leq1$, where $r_*=q_1/m'>0$.

**Proof.** Write $n=s+t$ (odd). By (5) for the nonnegative spectrum, $U_n\geq U_s U_t/U_0$. Lemma 2 implies $q_t=U_t+N_t\leq(1+a(r))U_t$, while $q_s=U_s-N_s\leq U_s$ and $q_s\geq0$. Under (10) we have $b(r)<1$ and

\[
q_n\geq(1-b(r)) U_n
   \geq\frac{1-b(r)}{U_0} U_s U_t
   \geq (1+a(r))U_s U_t\geq q_s q_t .
\]

The functions $a(r)$ and $b(r)$ are nonnegative and nonincreasing on $(0,1]$, and (7) supplies $r\geq r_*$. Replacing $U_0$ by $m'$ and $r$ by $r_*$ therefore gives the sufficient variant. $\square$

## 4. Consequences for stationary mass and for simple graphs

For the small-stationary-mass result, retain every killed coordinate, so that $m'=m=1-\eta$. In stationarity, inclusion-exclusion at times zero and one shows

\[
q_1=1-2\eta+\eta P(y,y)\geq1-2\eta.
\tag{11}
\]

Suppose $\eta\leq1/3$. Then $r_*=q_1/m\geq r_0=(1-2\eta)/(1-\eta)>0$. Direct substitution gives

\[
b(r_0)+m a(r_0)=\frac{\eta(1-\eta)^3}{8(1-2\eta)^3}
  \leq\eta
\quad\Longleftrightarrow\quad
\eta\leq\frac13 .
\tag{12}
\]

Thus $m(1+a(r_*))+b(r_*)\leq1$, so Corollary 3 applies at every such target. This proves Theorem 1(2) by the same-parity comparison and (4).

Suppose next $\eta>1/3$. On omitting zero killed rows and columns, the mean one-step survival probability on the remaining states is precisely $q_1/m'$: the omitted rows have survival probability zero. If the space is nonempty and $q_1/m'\geq1/2$, then $r\geq1/2$ and $U_0\leq m'\leq1-\eta<2/3$. Hence

\[
a(r)\leq\frac18,\qquad b(r)\leq\frac14,\qquad
U_0(1+a(r))+b(r)\leq\frac23\cdot\frac98+\frac14=1.
\tag{13}
\]

If no states remain, all positive avoidance probabilities are zero and the comparison is trivial. Thus all targets of Theorem 1(3) satisfy the required inequalities. This includes weighted chains in which every nonzero surviving row at a high-mass target retains at least half its transition mass, but the stated average condition is slightly more general.

For the simple random walk on an unweighted connected simple graph, a remaining vertex $x$ after removal of target $y$ and zero rows has at least one neighbor different from $y$. It had at most one edge to $y$. Thus it retains either all its transition mass, or at least half. This is precisely the rowwise sufficient condition in the preceding paragraph. Here deleting a zero row does not affect any other row of the killed matrix, because the row is also a zero column. Therefore Theorem 1(3) proves Theorem 1(1) without any degree, parity or nonbipartiteness restriction. In the two-vertex graph the active space is empty for either target; the argument includes it.

The induction from (2) to (4) uses only the unnormalized two-lifetime inequality, so no extra parity restriction on intermediate sums is needed. Deleting zero rows was used only for positive times; for any zero lifetimes the factor $q_0\leq1$ can simply be inserted. $\square$

## 5. Other local sufficient conditions

For clarity we give three complementary conditions for the same per-target conclusion in arbitrary finite irreducible reversible chains. In this section keep the original killed vector and its mass $m=1-\eta>0$. Put

\[
M_1=q_1/m,\qquad M_2=q_2/m,\qquad
c=\max_{x\ne y}P(x,y),\qquad
\beta=\max\bigl(\{0\}\cup\{-\lambda:\lambda<0,\ \lambda\in\operatorname{spec}(A)\}\bigr).
\]

**Proposition 4.** Each of the following conditions independently gives $q_s q_t\leq q_{s+t}$ at the target $y$ for all nonnegative times:

1. $q_2\geq m^3$;
2. $M_2>0$ and $c^2\leq2M_2\eta/m$;
3. $\beta\leq M_1$.

Together with Corollary 3 these are local tests: different targets may satisfy different sufficient conditions. If every target satisfies one of them, (1) follows. When $q_2=0$ we have $Av=0$, so all positive-time avoidance probabilities vanish and the conclusion is automatic.

**Proof of (1).** Let $M_j=q_j/m$ and take $s$ odd and $t>0$ even. Cauchy--Schwarz for the signed spectral measure with even powers gives $M_s^2\leq M_{s-1}M_{s+1}$. The ratios between consecutive even moments are nondecreasing, so $M_{s+1}/M_{s-1}\geq M_2$. If the denominator vanishes, all positive even moments vanish and we are in the trivial case. It follows that $M_{s+1}\geq \sqrt{M_2}M_s\geq m M_s$ by hypothesis. Monotonicity of survival and the old even comparison give

\[
q_{s+t}\geq q_{s+t+1}\geq q_t q_{s+1}/m\geq q_t q_s .
\]

**Proof of (2).** In (3), $0\leq w\leq c v$ coordinatewise; multiplication by the nonnegative matrix $A$ preserves this order. For an odd total $n=s+t=2j+1$ with positive mixed-parity times,

\[
N_n\leq\frac14\sum_\lambda\alpha_\lambda(1-\lambda)^2\lambda^{2j}
      =\frac14\|A^j w\|^2
      \leq\frac{c^2}{4}q_{n-1}.
\tag{14}
\]

The first bound uses $4x\leq(1+x)^2$ for $x=|\lambda|$ on negative eigenvalues. The even ratio bound gives $q_{n+1}\geq M_2 q_{n-1}$, and survival monotonicity gives $q_n\geq q_{n+1}$. Thus

\[
F_n=q_n+2N_n\leq q_n\left(1+\frac{c^2}{2M_2}\right).
\]

The positive absolute spectral moments satisfy $F_sF_t\leq mF_n$ by (5). Since $q_s,q_t$ are nonnegative and at most their respective absolute moments, we obtain the desired inequality from $m(1+c^2/(2M_2))\leq1$.

**Proof of (3).** For $s$ odd and $t>0$ even, Jensen's inequality for the absolute spectral measure, normalized by $m$, gives

\[
\frac{F_t}{m}\geq
   \left(\frac{F_1}{m}\right)^t\geq M_1^t\geq\beta^t .
\]

By the definition of $\beta$, $N_{s+t}\leq\beta^t N_s\leq (F_t/m)N_s$. Since $F_{s+t}\geq F_s F_t/m$, we get the stronger mixed-parity bound

\[
q_{s+t}=F_{s+t}-2N_{s+t}
   \geq (F_s-2N_s) F_t/m=q_s q_t/m\geq q_s q_t.
\]

Each proof leaves the old same-parity comparisons and the trivial zero-time case unchanged. $\square$

The tests are expressed in terms of readily interpretable chain parameters. For example, (1) in Proposition 4 is equivalent to

\[
2P(y,y)+(P^2)(y,y)-P(y,y)^2\geq3\eta-\eta^2
\]

by inclusion-exclusion at times $0,1,2$. This gives a return-probability sufficient condition. Conditions (2) and (3) instead use a bound on the maximum single-step killing probability and on the negative killed spectral radius. They are not needed for the all-unweighted theorem, but provide complementary tests on weighted chains.

## 6. Why a general single-target proof cannot work

The per-target inequality (2) is false for some weighted reversible chains without the parity restriction. Here is an exact example. Take five vertices $y,1,2,3,4$ and symmetric off-diagonal conductances

\[
c_{12}=1,\qquad c_{y2}=399,\qquad c_{34}=50,\qquad
c_{y3}=c_{y4}=1950,
\]

with all other conductances zero. Use the standard random walk $P(x,z)=c_{xz}/d_x$, where $d_x=\sum_z c_{xz}$. The degrees are

\[
(d_1,d_2,d_3,d_4,d_y)=(1,400,2000,2000,4299),\qquad
\sum_xd_x=8700 .
\]

The chain is connected and reversible, with $\pi(x)=d_x/8700$, and aperiodic because it has the triangle $y,3,4$.

Killing $y$ leaves two isolated two-vertex blocks, one with an internal symmetrized off-diagonal entry $1/20$ and the other $1/40$. Their block weights yield, for $j\geq0$,

\[
\begin{aligned}
q_{2j}(y)&=\frac{401\,(1/20)^{2j}+4000\,(1/40)^{2j}}{8700},\\
q_{2j+1}(y)&=\frac{2\,(1/20)^{2j}+100\,(1/40)^{2j}}{8700}.
\end{aligned}
\]

These formulas also follow directly by multiplying the two killed two-state matrices. In particular

\[
q_1(y)=\frac{102}{8700},\qquad
\frac{q_9(y)}{q_8(y)}
  =\frac{2+100/256}{401+4000/256}
  =\frac{153}{26664}
  <\frac{102}{8700}.
\tag{15}
\]

Thus $q_1(y)q_8(y)>q_9(y)$ for this target, even though the lifetime sum is odd as in the conjecture and the chain obeys the original Assumption I. The five-state example does not refute the expected-range inequality: directly summing avoidance over all five targets for these particular times gives a positive expected-range gap (the supplied verifier checks this exactly). It refutes only the universal mixed-parity *per-target* comparison used as a sufficient step in Section 2.

## 7. Context, scope and verification

The killed-matrix setup and parity argument in Section 2 were established in [1]. Moment comparisons for raw adjacency walk counts by Lagarias and collaborators, discussed in [2], likewise identify the same-parity versus mixed-parity distinction, and mixed-parity failures are known there. The recent result of Kosub and Täubig [3] gives precise shifted walk-count inequalities for subdivision graphs and certain bipartite graphs. These are inequalities for adjacency walk counts, not stationary avoidance probabilities of killed Markov chains. We do not treat those results as new or as resolutions of the range conjecture.

Our extension uses the nonnegative *killing vector* to control negative spectral moments. It removes the parity restriction in all connected simple unweighted graphs, all finite reversible chains with maximum stationary mass at most $1/3$, and the other local sectors specified above. The pointwise example (15) prevents extending that particular sufficient inequality to every weighted chain. The aggregate expected-range Conjecture 3.1 remains unresolved here for unrestricted weighted chains. Neither stochastic domination (the separate Question 3.6) nor other collaboration schemes are asserted. Targeted searches of later literature and public result indexes found no identical result in the stated sectors; no claim of absolute priority is made.

The accompanying standard-library Python verifier works with exact rational transition probabilities, enumerates illustrative finite connected simple graphs, tests the mixed-parity inequalities and the local mass criterion, and verifies (15) and the exact aggregate sign for that example. It also checks the one-step and two-step avoidance identities and selected explicit weighted chains. The all-time results follow from the proofs above, not from finite enumeration.

## References

[1] P. S. Dey, D. Kim and G. Terlov, Collaboration of random walks on graphs, *Proc. Amer. Math. Soc.* **153** (2025), 4961--4974. [DOI 10.1090/proc/17332](https://doi.org/10.1090/proc/17332). The primary version used for theorem and question numbering is the authors' [arXiv:2302.14241v1](https://arxiv.org/abs/2302.14241v1) (2023), Assumption I, Theorem 1.1, equations (6)--(8), Conjecture 3.1.

[2] H. Täubig, J. Weihmann, S. Kosub, R. Hemmecke and E. W. Mayr, Inequalities for the number of walks in graphs, *Algorithmica* **66** (2013), 804--828. [DOI 10.1007/s00453-013-9766-3](https://doi.org/10.1007/s00453-013-9766-3). Introduction and Section 2 discuss the old even-sum adjacency walk inequalities and mixed-parity obstructions.

[3] S. Kosub and H. Täubig, Shifted walk inequalities for subdivision graphs, [arXiv:2612.49979v1](https://arxiv.org/abs/2612.49979v1), 31 December 2026. Adjacent walk-count setting.
