---
title: "A category-conditional construction and countable-codimension obstructions for Ricceri's antiproximinal conjecture"
subtitle: "Conditional positive resolution and unconditional exclusion theorems for Conjecture 1 (2002)"
date: "2027-01-02"
geometry: margin=1in
fontsize: 11pt
---

## Abstract

Ricceri asked whether there is an incomplete real normed space in which the closure of every nonempty convex set that is antiproximinal for every norm has nonempty interior. We prove that the answer is positive under the set-theoretic assumption $\operatorname{cov}(\mathcal M)=\mathfrak c$, which includes the continuum hypothesis: every separable infinite-dimensional real Banach space then has a dense subspace of algebraic dimension and codimension $\mathfrak c$ with the required property. The construction ensures a stronger property for all closed nowhere dense convex sets in the ambient Banach space. In the opposite direction, without additional set-theoretic assumptions, we show that every dense subspace of at most countable algebraic codimension in a separable Banach space admitting a closed generating cone with empty interior fails the required property. In particular this excludes such subspaces of $c_0$, $\ell^p$ ($1\leq p<\infty$), and $L^p([0,1])$ ($1\leq p<\infty$). The earlier route through internal points of totally antiproximinal convex sets cannot apply universally. The unrestricted existential question in ZFC remains unresolved here.

## 1. Statement and earlier results

All vector spaces and linear functionals here are over the real numbers. A nonempty subset $A$ of a normed space $E$ is *antiproximinal* for a norm $\|\cdot\|_*$ if

\[
\|x-a\|_* > \inf_{b\in A}\|x-b\|_*
\quad (x\in E\setminus A,\ a\in A).
\tag{1}
\]

It is *totally antiproximinal* (TAP) if (1) holds for every norm on the underlying vector space, including norms not equivalent to the original norm. The full space is trivially TAP. Write $\operatorname{aff}(A)$ for the algebraic affine hull and $\operatorname{span}(A)$ for the real algebraic linear span. All closures and interiors, unless qualified otherwise, are for the original norm topology. A set is called rare if its closure has empty interior.

Ricceri's original Conjecture 1 [1, p. 99] asserts existence of an incomplete real normed space $E$ such that every nonempty convex TAP subset $A\subseteq E$ has

\[
\operatorname{int}_E\overline A^E\ne\varnothing.
\tag{2}
\]

We call (2), for all such $A$, the strong antiproximinal property. García-Pacheco [2] proved that the analogous property restricted to absolutely convex sets is equivalent to barrelledness, and obtained the incomplete weak-property case. García-Pacheco and Hill [3, Corollary 2.4] extended the equivalence to quasi-absolutely convex sets. Their further work [4, Theorem 1.3, Corollary 1.4, Theorem 5.9 and Corollary 5.10] consolidates these results and the linear openness of the absolutely convex hull of a TAP convex set. In [4, Corollary 5.11], they exclude an attained finite algebraic support functional; [4, Scholium 5.12] shows that a TAP convex set with a nonempty algebraic interior is linearly open. The argument of [4, Theorem 4.2 and Example 4.3] for incomplete Baire spaces is expressly conditional on arbitrary TAP convex sets having absorbing translates. It is not an unconditional solution. García-Pacheco [5, p. 161] explicitly states that the strong question remains open.

Let $\mathfrak c=2^{\aleph_0}$, and let $\mathcal M$ be the ideal of meager sets of the real line. The covering number $\operatorname{cov}(\mathcal M)$ is the least cardinality of a family of meager sets covering the line. We use the standard equality of the meager covering number for all perfect Polish spaces [6, Introduction]. Our positive result assumes

\[
\operatorname{cov}(\mathcal M)=\mathfrak c.
\tag{H}
\]

The Baire category theorem implies (H) under the continuum hypothesis, since the covering number is uncountable and at most $\mathfrak c$. The arguments excluding low codimension do not require (H).

**Theorem A (conditional).** Assume (H). Every separable infinite-dimensional real Banach space $F$ has a dense real linear subspace $E$ with

\[
\dim_{\mathbb R}E=\dim_{\mathbb R}(F/E)=\mathfrak c
\tag{3}
\]

and with the following property: for any nonempty closed nowhere dense convex set $K\subseteq F$, the affine hull of $E\cap K$, when this intersection is nonempty, is not all of $E$. In particular $E$ is incomplete with the inherited norm and has the strong antiproximinal property. Thus (H) implies Conjecture 1.

For the second result, a convex cone $P\subseteq F$ means that $0\in P$, $P+P\subseteq P$, and $tP\subseteq P$ for $t\geq 0$. We allow lineality, i.e. $P\cap(-P)$ need not be zero. It is generating if $P-P=F$.

**Theorem B (ZFC).** Let $F$ be a real Banach space and $P\subseteq F$ a closed generating convex cone with empty interior. Suppose that there exists $u\in P$ such that $g(u)>0$ for every nonzero continuous linear functional $g$ nonnegative on $P$. In particular the existence of such a point is automatic if $F$ is separable. Then every dense linear subspace $E\subseteq F$ with

\[
\dim_{\mathbb R}(F/E)\leq\aleph_0
\tag{4}
\]

contains a nonempty rare convex TAP subset. Hence $E$ does not have the strong antiproximinal property.

In Theorem B even the complete space $E=F$ is allowed. Failure in these spaces is not a refutation of Ricceri's existential assertion.

## 2. The algebraic support test

For a subset $A$ of a normed real vector space, we say that an algebraic linear functional $f:E\to\mathbb R$ supports $A$ at $a\in A$ if $f\ne 0$ and

\[
f(a)=\sup_{b\in A} f(b)<\infty.
\tag{5}
\]

The following characterization combines the old necessary condition [4, Corollary 5.11] with the classical Hahn--Banach separation of a convex set from an open ball.

**Lemma 1.** A nonempty convex subset of a normable real vector space is TAP if and only if it has no algebraic support functional at any of its points.

**Proof.** First assume (5). Pick $w\in E$ with $f(w)=1$. With any initial norm $\|\cdot\|_0$, define a norm by

\[
\|z\|_* = |f(z)|+\|z-f(z)w\|_0.
\tag{6}
\]

The sum of these two seminorms is a norm, because if both terms vanish then $z=0$. Put $x=a+w$. Then $f(x)>f(a)$, so $x\notin A$. For all $b\in A$,

\[
\|x-b\|_*\geq |f(x-b)|\geq 1=\|x-a\|_*.
\]

Thus $a$ is a nearest point for the norm (6), contrary to TAP. This is the same obstruction as [4, Corollary 5.11], with an explicit norm.

Conversely, let (1) fail for some norm, some $x\notin A$ and some $a\in A$. Then $r=\|x-a\|_*=d_*(x,A)>0$. The open ball $B_*(x,r)$ is disjoint from $A$. Hahn--Banach separates this open convex ball from the convex set $A$, with a nonzero continuous linear functional for the norm $\|\cdot\|_*$ oriented so that

\[
\sup_{b\in A}f(b)\leq\inf_{z\in B_*(x,r)}f(z).
\]

Since $a$ belongs to the closure of that ball, the right side is at most $f(a)$. Hence equality holds at $a$, giving (5) for an algebraic linear functional. $\square$

In particular a nonempty TAP set cannot lie in a proper algebraic affine subspace: a nonzero linear functional vanishing on the direction space of that affine subspace would be constant on the set. This necessary condition is already a consequence of [4, Corollary 5.11].

## 3. Convex rare sets after adding finitely many directions

We first prove a geometric fact in the ambient norm topology.

**Lemma 2.** Let $K$ be a nonempty closed convex subset of a normed space $F$ with empty interior and with $\operatorname{aff}(K)=F$. For every finite-dimensional linear subspace $V\subseteq F$ and every real $R\geq 0$, the set

\[
K+R B_V
\tag{7}
\]

is closed and has empty interior. Here $B_V=\{v\in V:\|v\|\leq 1\}$ is the closed unit ball in $V$.

**Proof.** When $V=\{0\}$ the conclusion is immediate; otherwise put $d=\dim V$. The algebraic span of $K-K$ is $F$. Since $K-K$ is convex, symmetric and contains zero, each vector of a basis of $V$ can be written as a positive real multiple of a difference of two points of $K$. Equivalently, there are $a_i,b_i\in K$ for $1\leq i\leq d$ such that the vectors

\[
w_i=a_i-b_i
\]

form a basis of $V$. Set

\[
c_0=\frac{1}{2d}\sum_{i=1}^d(a_i+b_i)\in K.
\]

For real $t_i$ with $|t_i|\leq 1$, each $(1+t_i)a_i/2+(1-t_i)b_i/2$ belongs to $K$. Averaging these points over $i$ shows that

\[
c_0+\frac{1}{2d}\sum_{i=1}^d t_i w_i\in K.
\tag{8}
\]

The parallelotope in $V$ in (8) contains some closed norm ball $\delta B_V$ with $\delta>0$. Hence $c_0+\delta B_V\subseteq K$. Also, (7) is closed because $K$ is closed and $R B_V$ is compact.

Suppose now that an open norm ball $U\subseteq F$ is contained in (7). Choose $0<\theta<1$ such that $\theta R/(1-\theta)\leq\delta$. For every $x=k+v\in U$ with $k\in K$ and $v\in R B_V$,

\[
\begin{aligned}
(1-\theta)c_0+\theta x
&=\theta k+(1-\theta)
  \left(c_0+\frac{\theta}{1-\theta}v\right)\in K.
\end{aligned}
\tag{9}
\]

The right side is in $K$ by (8) and convexity. But the affine image of $U$ on the left is an open ball in $F$, contradicting $\operatorname{int}_F K=\varnothing$. $\square$

The requirement $\operatorname{aff}(K)=F$ matters: adding one transverse direction to a hyperplane can produce all of $F$.

## 4. Construction under the category assumption

**Proof of Theorem A.** Regard $\mathfrak c$ also as its initial ordinal. The ambient space $F$ is Polish with no isolated points and has cardinality $\mathfrak c$: a countable dense set gives the upper bound, and a real line gives the lower bound. A countable basis for its topology implies that there are at most $\mathfrak c$ closed subsets. Enumerate the nonempty closed nowhere dense convex sets as

\[
(K_\alpha)_{\alpha<\mathfrak c},
\]

allowing repetitions if necessary.

Fix a countable-dimensional dense vector subspace $E_0\subseteq F$, obtained as the real linear span of a countable dense set. Start $Z_0=\{0\}$. By transfinite recursion, construct increasing subspaces $E_\alpha,Z_\alpha$ such that $E_\alpha\cap Z_\alpha=\{0\}$ and each is spanned by the initial generators and the generators chosen before stage $\alpha$. At a limit ordinal take unions. At every $\alpha<\mathfrak c$, their algebraic dimensions are at most

\[
\kappa_\alpha=\max(\aleph_0,|\alpha|)<\mathfrak c.
\tag{10}
\]

To choose the next generator $x_\alpha$ of $E$, exclude $E_\alpha+Z_\alpha$ and, for each $\beta\leq\alpha$ for which $\operatorname{aff}(K_\beta)=F$, the set

\[
E_\alpha+\mathbb R K_\beta
  =\{e+t k:e\in E_\alpha,\ t\in\mathbb R,\ k\in K_\beta\}.
\tag{11}
\]

The notation $\mathbb R K_\beta$ denotes single scalar multiples, not their linear span. We check that the combined forbidden set $N_\alpha$ is a union of fewer than $\mathfrak c$ meager sets of $F$.

First, $E_\alpha+Z_\alpha$ is a union of at most $\kappa_\alpha$ finite-dimensional subspaces, using finite subsets of a spanning family of that cardinality. Each such finite-dimensional subspace is closed and nowhere dense in infinite-dimensional $F$. For (11), choose $a_\beta\in K_\beta$. Since $K_\beta-a_\beta$ is convex and contains zero,

\[
E_\alpha+\mathbb R K_\beta
\subseteq
\bigcup_{n\geq 1}
\left(
\bigl(n(K_\beta-a_\beta)\cup(-n)(K_\beta-a_\beta)\bigr)
  +E_\alpha+\mathbb R a_\beta
\right).
\tag{12}
\]

Indeed, a scalar multiple with absolute scalar at most $n$ is contained in the corresponding signed $n$-dilation of a convex set containing zero. The subspace $E_\alpha+\mathbb R a_\beta$ is a union of at most $\kappa_\alpha$ finite-dimensional subspaces $V$. For each such $V$, the sum of the corresponding signed dilation with $V$ is a countable union of sets of the form (7), by using $V=\bigcup_{m\geq 1}mB_V$. Lemma 2 applies because translations and nonzero dilations preserve full affine hull, closedness and empty interior. Thus each of these sums is meager. There are at most $\kappa_\alpha$ earlier sets, scalings, and finite-direction subspaces involved. By infinite cardinal arithmetic their finite products are still at most $\kappa_\alpha<\mathfrak c$. No regularity assumption on $\mathfrak c$ is needed here.

If $\operatorname{aff}(K_\alpha)\ne F$, put

\[
S_\alpha=\operatorname{span}(K_\alpha-K_\alpha)\subsetneq F.
\tag{13}
\]

In this case require in addition $x_\alpha\notin S_\alpha$. This extra restriction is compatible with (H) even if no category regularity of $S_\alpha$ is assumed: if $F=S_\alpha\cup N_\alpha$, translate this equality by any $w\notin S_\alpha$. The sets $S_\alpha$ and $w+S_\alpha$ are disjoint, so $F=N_\alpha\cup(w+N_\alpha)$. That would cover $F$ by fewer than $\mathfrak c$ meager sets, contrary to (H) and [6]. If there is no additional restriction, (H) alone assures a point outside $N_\alpha$. The choice of $x_\alpha$ is therefore always possible.

Let $E_{\alpha+1}=E_\alpha+\mathbb R x_\alpha$. Choose $z_\alpha$ outside $E_{\alpha+1}+Z_\alpha$, which again is a union of fewer than $\mathfrak c$ finite-dimensional subspaces. Put $Z_{\alpha+1}=Z_\alpha+\mathbb R z_\alpha$. The directness condition follows because $x_\alpha\notin E_\alpha+Z_\alpha$ and $z_\alpha\notin E_{\alpha+1}+Z_\alpha$. It also holds at limits, since every linear combination is finite.

At the end set

\[
E=\bigcup_{\alpha<\mathfrak c} E_\alpha,
\qquad
Z=\bigcup_{\alpha<\mathfrak c} Z_\alpha.
\]

Every successive $x_\alpha$ is independent of the preceding $E$-generators, and similarly for the $z_\alpha$. Consequently both spaces have algebraic dimension $\mathfrak c$; since $E\cap Z=\{0\}$, the quotient $F/E$ has dimension at least $\mathfrak c$ and at most $|F|=\mathfrak c$. This proves (3) and shows that $E$ is proper. The dense initial subspace makes $E$ dense, so $E$ is incomplete with its inherited norm.

We verify the stated property of $E$. Let $K=K_\beta$.

* If $\operatorname{aff}(K)=F$, then for every $\alpha\geq\beta$ the condition $x_\alpha\notin E_\alpha+\mathbb R K$ implies

\[
K\cap E_{\alpha+1}=K\cap E_\alpha.
\tag{14}
\]

In fact, if $e+t x_\alpha\in K$ with $e\in E_\alpha$ and $t\ne 0$, solving for $x_\alpha$ puts it in (11), a contradiction. Passing through limit stages shows $K\cap E\subseteq E_\beta$. Since $x_\beta\in E\setminus E_\beta$, this intersection cannot affinely span $E$.

* If $\operatorname{aff}(K)\ne F$, then $x_\beta\notin S_\beta$ by (13), whereas every difference of two points of $K\cap E$ belongs to $S_\beta$. An affine hull equal to $E$ would imply $E=\operatorname{span}((K\cap E)-(K\cap E))\subseteq S_\beta$, a contradiction.

Finally let $A\subseteq E$ be nonempty convex and TAP. If $\overline A^E$ had empty interior, its ambient closure $K=\overline A^F$ would be a nonempty closed nowhere dense convex set of $F$: an open ball in $K$ would meet the dense subspace $E$ in a nonempty relatively open subset of $K\cap E=\overline A^E$. The property just proved would imply $\operatorname{aff}(A)\subseteq\operatorname{aff}(K\cap E)\ne E$, contradicting Lemma 1. Hence (2) holds. $\square$

## 5. Positive functionals and countable-dimensional quotients

The arguments in this section do not assume (H).

**Lemma 3.** Let $P$ be a closed generating convex cone in a real Banach space $F$. Every algebraic linear functional $g$ nonnegative on $P$ is continuous for the Banach norm.

**Proof.** First $g$ is bounded on $P\cap B_F$. Otherwise there exist $k_n\in P$ with $\|k_n\|\leq 2^{-n}$ and $g(k_n)\geq n$. The norm sum $k=\sum_{n\geq 1} k_n$ belongs to $P$ by completeness and closedness, and $k-k_n\in P$ for every $n$. Positivity gives $g(k)\geq g(k_n)\geq n$ for all $n$, an impossibility. Thus for some finite $M\geq 0$, $0\leq g(k)\leq M\|k\|$ on $P$.

For completeness we prove the needed bounded decomposition, a classical Klee--Andô fact (see [7, Lemma 1]). Set $D=(P\cap B_F)-(P\cap B_F)$. It is balanced and convex. Since $P$ generates $F$,

\[
F=\bigcup_{n\geq 1}nD.
\]

The Baire category theorem implies that $\overline D$ contains a ball around zero: some $n\overline D$ has interior, and symmetry and convexity move an interior ball to the origin. Choose $r>0$ with $B_F(0,r)^\circ\subseteq\overline D$. For any $x$ with $\|x\|<r$, approximate $x$ by $d_1=k_1-l_1\in D$ with residual norm less than $r/2$. Then approximate the residual by $d_2=k_2-l_2\in 2^{-1}D$ with error less than $r/4$, and iterate. Here $k_j,l_j\in P$ have norms at most $2^{-(j-1)}$. The sums $k=\sum_j k_j$ and $l=\sum_j l_j$ exist in $P$, satisfy $x=k-l$, and have norms at most 2. Hence $|g(x)|\leq 4M$ on that open ball. Linearity now implies continuity. The proof does not require the cone to be pointed. $\square$

We also record the following positive-extension form of Hahn--Banach.

**Lemma 4.** If a linear subspace $E$ of $F$ majorizes $F$ with respect to $P$, meaning that for every $x\in F$ there is some $e\in E$ with $e-x\in P$, then every algebraic linear $f:E\to\mathbb R$ nonnegative on $P\cap E$ extends to an algebraic linear $g:F\to\mathbb R$ nonnegative on $P$.

**Proof.** Define

\[
p(x)=\inf\{f(e):e\in E,\ e-x\in P\}.
\tag{15}
\]

The set is nonempty by majorization. If $e'\in E$ majorizes $-x$, then $e+e'\in P\cap E$ for every candidate $e$ in (15), so $f(e)\geq -f(e')$. Thus $p$ is finite. Closure of the cone under addition and positive scaling shows that $p$ is sublinear. Also $p(e)=f(e)$ for $e\in E$, by using $e$ itself and the positivity on $P\cap E$. Algebraic Hahn--Banach extends $f$ to a linear $g\leq p$. For $k\in P$, the candidate 0 in (15) for $-k$ gives $g(-k)\leq p(-k)\leq 0$. Hence $g(k)\geq0$. $\square$

**Lemma 5.** Let $F$ be a real Banach space with closed generating convex cone $P$, and let $E$ be a dense linear subspace of at most countable algebraic codimension. Then $E$ majorizes $F$ with respect to $P$, and $P\cap E$ generates $E$.

**Proof.** Write $Q=F/E$ for the algebraic quotient and $\pi:F\to Q$ for the quotient map. The quotient is used algebraically; it is not assigned a Hausdorff quotient norm. Let $C=\pi(P)$, a convex cone with $C-C=Q$. We prove

\[
C=Q.
\tag{16}
\]

This is immediate if $Q=\{0\}$. Otherwise choose a finite or countable algebraic basis $(b_j)_{j\in J}$ of $Q$. Since $P$ generates $F$, choose $p_j,q_j\in P$ with $b_j=\pi(p_j-q_j)$. Take positive scalars $\varepsilon_j$ such that

\[
v=\sum_{j\in J}\varepsilon_j(p_j+q_j)
\tag{17}
\]

is norm convergent, for example choose $\varepsilon_j=2^{-j}/(1+\|p_j\|+\|q_j\|)$ after numbering $J$ starting at 1. The sum and all positive tails belong to $P$. In particular

\[
v+\varepsilon_j(p_j-q_j),\quad
v-\varepsilon_j(p_j-q_j)\in P.
\]

Thus $\pi(v)\pm\varepsilon_j b_j\in C$ for every $j$. We do not interchange the algebraic quotient map with an infinite sum; $v$ is first formed in the Banach space. By convexity, for any finite linear combination $d=\sum_j a_jb_j\in Q$, sufficiently small real $t$ obeying $|t|\sum_j|a_j|/\varepsilon_j\leq1$ has $\pi(v)+td\in C$. So $\pi(v)$ is an algebraic interior point of $C$.

If $C\ne Q$, a convex cone with nonempty algebraic interior has a nonzero algebraic linear functional $h$ nonnegative on it. This is the algebraic Hahn--Banach separation theorem (separate an outside point from the interior and use positive rescaling of the cone; the cone is contained in the algebraic closure of its interior by taking segments to an interior point). Then $h\circ\pi$ is a nonzero algebraic positive functional on $P$. Lemma 3 makes it continuous on $F$, but it vanishes on the dense subspace $E$, which is impossible. This proves (16).

Given any $x\in F$, choose $k\in P$ with $\pi(k)=-\pi(x)$, possible by (16). Then $x+k\in E$, and $x+k$ majorizes $x$. If $e\in E$, write $e=p-q$ with $p,q\in P$. Their images in $Q$ coincide; choose $k\in P$ with the opposite image. Both $p+k$ and $q+k$ belong to $P\cap E$ and their difference is $e$. This proves the generating assertion. $\square$

The countable dimension in Lemma 5 is important in (17). Merely having a generating algebraic quotient cone would not justify separation without an algebraic interior point.

## 6. The unconditional obstruction

**Proof of Theorem B.** Write $P_E=P\cap E$. By Lemmas 3--5, every algebraic linear functional nonnegative on $P_E$ extends positively to $F$ and hence is continuous on $E$. A nonzero such functional has a nonzero extension.

Choose $u\in P$ as in the statement. By (16) there is $k\in P$ with $\pi(k)=-\pi(u)$. Thus $a_0=u+k\in P_E$. For every nonzero algebraic positive $f$ on $P_E$, let $g$ be its positive extension. Then $f(a_0)=g(u)+g(k)>0$. Define

\[
A=\{a\in P_E:f(a)>0\text{ for every nonzero algebraic linear }
f:E\to\mathbb R\text{ nonnegative on }P_E\}.
\tag{18}
\]

The set is nonempty since $a_0\in A$. It is convex, stable under multiplication by positive scalars, and satisfies $A+P_E\subseteq A$. Suppose that a nonzero algebraic linear functional $h$ attained its finite supremum at $a\in A$. Positive-scaling invariance implies $h\leq0$ on $A$ and the supremum is zero (scale any point by scalars decreasing to zero). Therefore $h(a)=0$. For every $p\in P_E$ and $t\geq0$, $a+tp\in A$, so $h(p)\leq0$. It follows that $f=-h$ is a nonzero algebraic positive functional on $P_E$. But (18) implies $f(a)>0$, a contradiction. Lemma 1 now shows that $A$ is TAP.

Its closure in $E$ is contained in $P_E$, which is relatively closed and has empty interior: if a relatively open ball in dense $E$ was contained in $P$, then closedness of $P$ in $F$ would imply that the corresponding ambient open ball lies in $P$. This contradicts the hypothesis on $P$. Thus $A$ is rare.

To verify the separable case of the statement, a closed subset $P$ of separable metric $F$ is separable. Choose a norm-dense sequence $(k_j)_{j\geq 1}$ in $P$ and put

\[
u=\sum_{j\geq 1}\frac{2^{-j}}{1+\|k_j\|}k_j\in P.
\tag{19}
\]

For any nonzero continuous positive functional $g$ on $P$, generatingness means it is not identically zero on $P$. Density and continuity give $g(k_j)>0$ for some $j$. All terms in (19) are nonnegative under $g$, and that one is strictly positive. Hence $g(u)>0$. $\square$

For concrete examples, the coordinatewise nonnegative cones in $c_0$ and $\ell^p$ for $1\leq p<\infty$ are closed and generating, with empty interior. For any vector in either cone the coordinates tend to zero, so making one sufficiently late coordinate slightly negative gives an arbitrarily small perturbation outside the cone. In $L^p([0,1])$ for $1\leq p<\infty$, the cone of nonnegative almost-everywhere functions is also closed and generating. It has empty interior: for any $f\geq0$, one of the sets $\{f\leq M\}$ has positive measure for a finite $M$; by nonatomicity there is a positive-measure subset of arbitrarily small measure on which subtracting $(M+1)$ changes the sign with arbitrarily small $L^p$ norm. All these Banach spaces are separable. Thus Theorem B applies.

The obstruction also pulls back along a continuous open linear surjection of normed spaces. Indeed the inverse image of a rare convex set is rare (its closure is contained in the inverse image of the closed rare closure, which has no interior by openness). For a nonempty convex TAP set in the target, any algebraic functional supporting its inverse image would vanish on the kernel, since the inverse image contains each full kernel translate of any one of its points. The functional would descend to a nonzero support functional in the target, contradicting Lemma 1. This observation, or Theorem B itself with a cone having lineality, yields further examples, without a claim about arbitrary Banach spaces.

## 7. Scope

Theorem A is a proof in ZFC augmented by (H). It does not prove that (H) is necessary, imply independence of the conjecture from ZFC, or settle the conjecture under $\operatorname{cov}(\mathcal M)<\mathfrak c$. The construction only requires separability and infinite dimension of the Banach completion and gives precisely continuum algebraic codimension. Its mechanism is exclusion of all rare convex sets of full affine span on the constructed subspace, rather than the old conditional assertion about absorbing translates.

Theorem B holds in ZFC. It rules out the finite and countable algebraic codimensions in Banach completions satisfying the stated hypotheses. This includes the standard countable-codimension incomplete Baire-subspace route in the listed separable Banach lattices: [4, Example 4.3] cites such subspaces in arbitrary separable infinite-dimensional Banach spaces, under its additional absorbing-translate hypothesis. We do not assert that every infinite-dimensional Banach space carries the cone of Theorem B. Nor does Theorem B address arbitrary dense subspaces of uncountable codimension. Already the complete examples with $E=F$ supply rare TAP convex sets with empty algebraic interior (the algebraic interior would give an absorbing translate, hence a non-rare set by Baire, as in [4, Lemma 4.1]). Therefore a universally valid theorem that all convex TAP sets have absorbing translates cannot be used for the conjecture.

Targeted searches of later literature and public research indexes found no identical construction under the category assumption or exact countable-codimension exclusion. The original weak/barrelled, quasi-absolutely convex, support and conditional absorbing-translate results, the standard category and Hahn--Banach tools, and the Klee--Andô decomposition are explicitly credited. No claim of absolute priority is made.

The small standard-library Python verifier checks finite rational identities underlying the support norm, the homothety in (9), the finite-coordinate form of (17), and a finite example of (15). It is strictly illustrative: neither transfinite existence nor the infinite-dimensional exclusion is established by a finite experiment. Those conclusions follow from the proofs.

## References

[1] B. Ricceri, Some research perspectives in nonlinear functional analysis, *Seminar on Fixed Point Theory Cluj-Napoca* **3** (2002), 99--110, Conjecture 1, p. 99. [Original paper](https://www.math.ubbcluj.ro/~nodeacj/download.php?f=020Ricceri.pdf).

[2] F. J. García-Pacheco, An approach to a Ricceri's Conjecture, *Topology Appl.* **159** (2012), 3307--3313. [DOI 10.1016/j.topol.2012.07.010](https://doi.org/10.1016/j.topol.2012.07.010).

[3] F. J. García-Pacheco and J. R. Hill, A partial positive solution to a conjecture of Ricceri, *Topol. Methods Nonlinear Anal.* **46** (2015), 57--67, especially Corollary 2.4. [Publisher PDF](https://www.tmna.ncu.pl/static/published/2015/v46n1-05.pdf).

[4] F. J. García-Pacheco and J. R. Hill, Advances on Ricceri's most famous conjecture, *Filomat* **29** (2015), 829--838. [DOI 10.2298/FIL1504829G](https://doi.org/10.2298/FIL1504829G); [publisher PDF](https://www.pmf.ni.ac.rs/filomat-content/2015/29%20-%204/F29-4-18%20-%20554.pdf). In particular Sections 4--5, Theorem 4.2 and Example 4.3 with their stated assumption, and Corollary 5.11.

[5] F. J. García-Pacheco, The order topology in partially ordered sets, *Ann. Acad. Rom. Sci. Ser. Math. Appl.* **18**, no. 1 (2026), p. 161 dedication. [DOI 10.56082/annalsarscimath.2026.1.161](https://doi.org/10.56082/annalsarscimath.2026.1.161); [publisher PDF](https://aos.ro/wp-content/anale/MVol18Nr1Art.12.pdf).

[6] W. Brian, Cardinal invariants of a meager ideal, *Topology Appl.* **379** (2026), 109516, Introduction. [DOI 10.1016/j.topol.2025.109516](https://doi.org/10.1016/j.topol.2025.109516). Standard covering-number definitions and invariance among perfect Polish spaces.

[7] T. Andô, On fundamental properties of a Banach space with a cone, *Pacific J. Math.* **12** (1962), 1163--1169, Lemma 1. [Publisher PDF](https://msp.org/pjm/1962/12-4/pjm-v12-n4-p01-p.pdf). Classical bounded decomposition for closed generating cones.
