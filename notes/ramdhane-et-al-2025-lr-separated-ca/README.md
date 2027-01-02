---
title: "Finite collision and correlation obstructions for LR-separated cellular automata"
author: "Math research notes"
date: "2 January 2027"
---

## Abstract

We establish structural cases of Conjecture 1 of Ben Ramdhane, Dennunzio, Margara and Menara in its corrected version (arXiv:2504.15949v3, 28 November 2026). The conjecture concerns surjectivity of one-dimensional cellular automata over an odd prime field whose two extremal essential variables occur as separate monomials. When neither extremal monomial is a permutation, we give a finite-collision criterion for arbitrary unary terms and mixed bilinear terms in the middle map, expressed as solvability of an offset matrix equation. A nonlinear star variant and a two-adjacent-site collision argument give further classes, the latter without a common collision of the two extremal maps. Separately, a two-output Fourier correlation rules out a class of middle maps with matching nonuniform conditional laws at their extremal active coordinates. These criteria include balanced, nonseparable middle maps of unbounded essential span and examples in which the kernels of the extremal power maps have coprime orders. An exact finite check also settles the case of essential span three over the three-element field. These are partial results, not a proof of the full conjecture.

## 1. The conjecture and the balance obstruction

Let $p$ be an odd prime, and let $\mathbb F_p$ be the field of $p$ elements. A cellular automaton (CA) on $\mathbb F_p^{\mathbb Z}$ is specified by a local map $f$. We normalize the leftmost and rightmost essential offsets to $0$ and $D$, respectively, with $D>0$:

$$F(x)_i=f(x_i,\ldots,x_{i+D}).$$

A uniform translation of the offsets composes the global map with a shift, so this normalization does not affect surjectivity. The essential span $D$ need not be the original nominal diameter. In the LR-separated class of [1, Definition 1 and Remark 3], the normalized local map has the form

$$f(x_0,\ldots,x_D)=g(x_0)+\pi(x_1,\ldots,x_{D-1})+h(x_D),\qquad
g(t)=a t^q,\quad h(t)=b t^r,\tag{1}$$

where $a,b\in\mathbb F_p^*$, $q,r$ are positive integers, and the middle map $\pi$ is arbitrary.

Conjecture 1 in [1, p. 12] states that an LR-separated CA over an odd prime field is surjective if and only if at least one of its two extremal monomials is a permutation of the field. The latter condition in (1) is $\gcd(q,p-1)=1$ or $\gcd(r,p-1)=1$. The shift-like case with only one essential coordinate is separate and immediate. The source for the conjecture is the corrected third version of the amplified preprint, not the overly broad converse of the first version (April 2025), which the authors subsequently revised. The conference paper [2] is the earlier published version.

The implication from extremal permutivity to surjectivity is already [1, Theorem 3]. The converse is known for a middle map that is not balanced [1, Proposition 2], where balanced means that every field value has the same number of preimages. Proposition 3 of [1] proves it when the local map is a sum of arbitrary single-variable functions, including all essential spans at most two. The discussion following that proposition also covers a Latin middle table for $p=3,D=3$, since such tables are additive. The global sign-even case $f(-x)=f(x)$, in particular homogeneous quadratic forms, is excluded by the pairing argument of [1, Lemma 2 and Corollary 1]. Thus the remaining conjecture concerns $D\geq3$, both extremal exponents with nontrivial gcd with $p-1$, and balanced but nonseparable middle maps. Our examples are within that remaining class; we do not restrict $\pi$ to a homogeneous quadratic form or reprove the previously settled single-variable-sum case.

Two consequences of the classical Hedlund balance theorem will be used throughout. For a normalized span-$D$ local map, if $F$ is surjective then every output word of length $m\geq1$ has exactly $p^D$ preimage words of length $m+D$ [3; 1, Theorem 1]. In particular, for independent uniform field elements $X_j$, the output sequence

$$Y_i=f(X_i,\ldots,X_{i+D})$$

is also independent uniform: every finite consecutive block has this law, and hence every selection of positions does.

**Lemma 1 (finite collision).** Suppose that two configurations $X,X'$ agree except on a nonempty finite set of sites, but $F(X)=F(X')$. Then $F$ is not surjective.

**Proof.** Choose a finite interval containing all differences and with at least $D$ agreeing input symbols on either side of them. Let its length be $L>D$, and denote the two resulting words by $w,w'$. They are distinct, have the same prefix and suffix of length $D$, and have identical local output words of length $L-D$. Concatenate $k$ copies, choosing either $w$ or $w'$ independently at each copy. All the $2^k$ resulting input words of length $kL$ give the same output word of length $kL-D$: the windows inside a copy agree by the hypothesis, and the windows crossing a boundary agree because the boundary symbols are fixed. For $2^k>p^D$ this contradicts the balance theorem. $\square$

This is the finite-disagreement obstruction, as opposed to ordinary noninjectivity. Ordinary noninjectivity alone does not contradict surjectivity on the full shift.

## 2. One-site finite collisions

We initially allow $g,h$ in (1) to be arbitrary single-variable maps with a common collision, that is,

$$t\ne t',\qquad g(t)=g(t'),\qquad h(t)=h(t').\tag{2}$$

For the nonzero monomial maps in (1), such a pair exists precisely when $\gcd(q,r,p-1)>1$. Indeed, a nontrivial collision must involve two nonzero field elements, and their ratio lies in the intersection of the two power-map kernels in the cyclic multiplicative group.

### 2.1. A matrix criterion

Let $D\geq3$ and suppose

$$\pi(x_1,\ldots,x_{D-1})=
\sum_{j=1}^{D-1}u_j(x_j)+\sum_{1\leq j<k\leq D-1}c_{jk}x_jx_k,\tag{3}$$

where the $u_j:\mathbb F_p\to\mathbb F_p$ are arbitrary and the mixed coefficients belong to $\mathbb F_p$. Extend the coefficients by $c_{kj}=c_{jk}$ and $c_{jj}=0$. Put

$$I=\{-(D-2),\ldots,-1,1,\ldots,D-2\}.$$

Form the $(D-1)\times(2D-4)$ matrix $R$, with columns indexed by $d\in I$ and rows indexed by $1\leq j\leq D-1$, by

$$R_{j,d}=
\begin{cases}
c_{j,j+d},&1\leq j+d\leq D-1,\\
0,&\text{otherwise}.
\end{cases}\qquad
\eta_j=\frac{u_j(t)-u_j(t')}{t-t'}.\tag{4}$$

**Theorem 2.** Under (2) and (3), if $Rz=-\eta$ has a solution over $\mathbb F_p$, then $F$ is not surjective. In particular, full row rank of $R$ suffices for any choice of the unary maps in (3).

**Proof.** Take configurations that differ only at site $0$, with input values $t,t'$ there and common values $z_d$ at offsets $d\in I$. All other common values can be chosen arbitrarily. Only outputs at $-D,-D+1,\ldots,0$ can differ. Outputs at $-D$ and $0$ coincide by (2). In output $-j$, for $1\leq j\leq D-1$, the changed input is middle coordinate $j$, and the common value at middle coordinate $k\ne j$ is $z_{k-j}$. Its output difference is exactly

$$u_j(t)-u_j(t')+(t-t')\sum_{k\ne j}c_{jk}z_{k-j}
=(t-t')(\eta_j+(Rz)_j)=0.$$

Thus the two configurations have the same whole output. Lemma 1 applies. Full row rank makes every right-hand side solvable. $\square$

For example, let the mixed coefficients form a star centered at the first interior coordinate:

$$\pi(x_1,\ldots,x_{D-1})=u_1(x_1)+
\sum_{j=2}^{D-1}\bigl(u_j(x_j)+c_j x_1x_j\bigr),
\qquad c_j\ne0.\tag{5}$$

For a leaf row $j\geq2$, the only nonzero entry of $R$ is in column $1-j$, and these negative columns are distinct. The center row is nonzero and uses only positive columns. Consequently $R$ has full row rank, for every $D\geq3$.

This example yields genuinely balanced and nonseparable middle maps for every $D\geq4$. In (5) choose two leaves, say $2,3$, with

$$u_2(x)=b_2x,\quad u_3(x)=b_3x,\qquad b_2/c_2\ne b_3/c_3.\tag{6}$$

The other unaries are unrestricted. For each fixed center value $x_1$, at least one of $c_2 x_1+b_2$ and $c_3 x_1+b_3$ is nonzero. Hence, fixing that center value and the other leaves, the middle map is a permutation in the indicated leaf. Every center slice is balanced, so the middle map is balanced. The mixed terms are not separable, as witnessed by their nonzero mixed differences. At least one of $b_2,b_3$ is nonzero; sign reversal changes the middle function for some inputs, so this is not the homogeneous quadratic or sign-even case. Taking $q=r=2$ supplies nonpermutative extremal maps with a common collision over every odd prime field. This gives examples in the old unresolved class for unbounded essential spans.

### 2.2. A nonlinear star criterion

Consider a more general star middle map

$$\pi(x_1,\ldots,x_{D-1})=U(x_1)+\sum_{j=2}^{D-1}
\bigl(V_j(x_j)+H_j(x_1,x_j)\bigr),\tag{7}$$

where each $H_j$ is an arbitrary two-variable function. Continue to assume (2).

**Theorem 3.** The CA is not surjective if both of the following conditions hold:

1. For every $j=2,\ldots,D-1$ there is $w_j\in\mathbb F_p$ such that

   $$V_j(t)-V_j(t')+H_j(w_j,t)-H_j(w_j,t')=0.$$

2. The element $U(t')-U(t)$ belongs to the sum of the following subsets of $\mathbb F_p$:

   $$\sum_{j=2}^{D-1}\{H_j(t,z)-H_j(t',z):z\in\mathbb F_p\}.$$

In particular, it suffices that all the maps $w\mapsto H_j(w,t)-H_j(w,t')$ are onto, and at least one of the maps $z\mapsto H_j(t,z)-H_j(t',z)$ is onto.

**Proof.** Again change only the input at site $0$ from $t$ to $t'$. For the output with index $-j$, $j\geq2$, the changed input is leaf $j$, and its center is input site $1-j$. Choose the common value at that site to be $w_j$ as in condition 1. These sites are distinct and negative. For the output with index $-1$, the changed input is the center, and the leaves occur at the distinct positive sites $j-1$. Choose those values using condition 2, which makes the center difference vanish. All affected middle-coordinate outputs now agree, as do the two extremal outputs by (2). Lemma 1 finishes the proof. If each leaf difference map is onto, condition 1 holds; if one center difference map is onto, the indicated sumset is the entire field. $\square$

In particular, if

$$H_j(x,y)=c_j A_j(x) B_j(y),\qquad c_j\ne0,\tag{8}$$

with $A_j,B_j$ arbitrary permutations of the field, both difference maps for every leaf are onto: each is the composition of a permutation with multiplication by a nonzero constant. Thus Theorem 3 applies with completely arbitrary unary summands. For balanced examples choose all $A_j$ equal to a permutation $A$, take $V_2=b_2B_2$ and $V_3=b_3B_3$ with the distinct ratios of (6), and take any remaining unaries. For each fixed center value at least one of these two leaf maps is a permutation, exactly as in (6). Each mixed difference in (8) is nonzero when both arguments are changed to distinct values; the middle map is genuinely nonseparable. For instance, over $\mathbb F_5$ one can take $A(x)=x^3$ and $B_j(x)=x^3$, with $c_j=1,b_2=0,b_3=1,U=0$ and all the other $V_j=0$. This balanced middle map is not sign-even (the linear-in-$B_3$ term changes sign) and is not homogeneous quadratic. With square extremal maps it gives a family beyond the old results for every $D\geq4$.

## 3. Two changed sites: no common extremal collision required

The next criterion applies to (5) with monomial extremal maps as in (1), both nonpermutative. They need not have a common collision.

**Theorem 4.** Suppose $D\geq4$, all $c_j$ in (5) are nonzero, $\gcd(q,p-1)>1$ and $\gcd(r,p-1)>1$. If there exists

$$\rho\in\mathbb F_p^*\quad\text{such that}\quad
c_j+\rho c_{j+1}\ne0\quad(2\leq j\leq D-2),\tag{9}$$

then $F$ is not surjective, for arbitrary unary maps $u_j$. Condition (9) holds in particular when all couplings $c_j$ are equal, with $\rho=1$, and also whenever $D\leq p+1$.

**Proof.** Let $X,X'$ be two configurations that differ only at sites $0,1$. At site $0$ choose two distinct elements in the same fiber of $h$, and at site $1$ choose two distinct elements in the same fiber of $g$. Write the differences at these two sites as $\delta_0=X_0-X'_0$ and $\delta_1=X_1-X'_1$. Both are nonzero. A collision of a monomial is preserved when both its arguments are multiplied by the same nonzero scalar. Scale the two pairs separately so that $\delta_1=\rho\delta_0$. Write $z_i$ for a common input at every other site.

Only outputs at $i=-D,\ldots,1$ need be considered. We choose common values so that each difference is zero, as follows.

At $i=-D$ only the right extremal value changes, and at $i=1$ only the left extremal value changes. These two differences are already zero by our choices of collision pairs.

At $i=-D+1$ site $0$ is leaf $D-1$ and site $1$ is the right extremum. The shared center is site $-D+2$. The output difference is an affine function of $z_{-D+2}$ with nonzero linear coefficient $c_{D-1}\delta_0$; any difference of the right extremal values is simply part of the constant term. Choose this center value to make the difference zero.

For each $i=-D+2,\ldots,-2$, both changed sites are leaves, specifically $j=-i$ and $j+1$. Their shared center is site $i+1$, and the output difference is an affine function of $z_{i+1}$ with coefficient

$$c_j\delta_0+c_{j+1}\delta_1
=(c_j+\rho c_{j+1})\delta_0\ne0.$$

All other mixed terms and unaries cancel because their coordinates are unchanged. These choices of center values are independent: the indicated center sites are distinct negative integers, none equal to $-D+2$.

At $i=-1$ the changed sites are the center and leaf $2$. The remaining leaves have indices $j=3,\ldots,D-1$ and occupy the positive sites $2,\ldots,D-2$. There is at least one such site since $D\geq4$. The difference is affine in each of their common values, with coefficient $c_j\delta_0\ne0$ at the site $j-1$. Choose all but one arbitrarily and then choose that one value to set the difference to zero. Neither extremal term changes here.

Finally at $i=0$ the changed sites are the left extremum and the center. The shared leaves are at sites $2,\ldots,D-1$. The value $z_{D-1}$ has not yet been chosen in a mixed term of any earlier output difference (it occurs as the unchanged right extremum in output $-1$). Its coefficient in this last difference is $c_{D-1}\delta_1\ne0$. Choose it to make the last difference zero, leaving all earlier equalities intact.

All other inputs can be the same arbitrarily. Lemma 1 proves nonsurjectivity. When the $c_j$ are equal, (9) holds with $\rho=1$ because $p$ is odd. In general at most $D-3$ nonzero ratios are forbidden, fewer than $p-1$ if $D\leq p+1$. $\square$

The balanced examples (6) apply here as well. In particular, over $\mathbb F_7$ take $g(x)=x^2$, $h(x)=x^3$, all $c_j=1$, $u_2=0$, $u_3(x)=x$ and all other unaries zero. The two power-map kernels have orders $2$ and $3$, so no common collision exists, but the hypotheses of Theorem 4 hold for every $D\geq4$. The middle maps are balanced and nonseparable, with nonzero linear terms. More generally the same exponents work over every prime $p\equiv1\pmod6$.

## 4. A two-output correlation criterion

The following obstruction uses conditional laws rather than a common collision or a star form. We allow arbitrary nonpermutation maps $g,h:\mathbb F_p\to\mathbb F_p$, in particular the extremal maps in (1) with both gcds greater than one.

Let the middle map depend only on coordinates in a set $J\subseteq\{1,\ldots,D-1\}$ with at least two elements, and set

$$u=\min J,\quad v=\max J,\quad s=v-u>0.$$

Assume

$$s\notin J,\qquad D-s\notin J.\tag{10}$$

For independent uniform field inputs on $J$, write $\mathcal L(\pi\mid x_j=a)$ for the distribution of the middle output conditional on coordinate $j$ having the indicated value.

**Theorem 5.** Suppose (10) holds and

$$\mathcal L(\pi\mid x_u=a)=\mathcal L(\pi\mid x_v=a)\qquad
\text{for every }a\in\mathbb F_p.\tag{11}$$

If this common conditional law is nonuniform for at least one $a$, then $F$ is not surjective.

**Proof.** Take $\zeta$ to be a primitive $p$-th root of unity. The elementary prime-field character fact of [1, Lemma 4] extends to any rational probability vector $(b_0,\ldots,b_{p-1})$: for $c\in\mathbb F_p^*$,

$$\sum_{k=0}^{p-1} b_k\zeta^{ck}=0
\quad\Longleftrightarrow\quad b_0=\cdots=b_{p-1}.\tag{12}$$

Indeed, $1+z+\cdots+z^{p-1}$ is the minimal polynomial of a primitive $p$-th root over $\mathbb Q$, so every rational polynomial of degree at most $p-1$ that vanishes there has all its coefficients equal. In particular the expectations $\mathbb E\zeta^{c g(X)}$ and $\mathbb E\zeta^{c h(X)}$ are nonzero for any $c\ne0$ when $X$ is uniform, because a nonpermutation on a set of $p$ elements has nonuniform output law.

Consider the two outputs $Y_0,Y_s$ under independent uniform inputs at all sites. The sets of middle coordinates are $J$ and $J+s$ and meet at exactly the single point $v$, since $u+s=v$ and the maximum of $J$ is $v$. The four extremal input sites $0,D,s,D+s$ are distinct and do not belong to either middle set: the two possible incidences of extremal sites with the other middle set are excluded by (10). Thus the extremal factors in the Fourier expectation of $Y_0-Y_s$ are independent of each other and of the middles. Conditional on the common middle value $X_v=a$, the remaining middle inputs of the two outputs are independent, and the middle conditional Fourier means agree by (11).

Define $M_c(a)=\mathbb E(\zeta^{c\pi}\mid x_u=a)$, equal by (11) to the conditional mean for $x_v=a$. It follows that

$$\mathbb E\zeta^{c(Y_0-Y_s)}
=\left|\mathbb E\zeta^{c g(X)}\right|^2
 \left|\mathbb E\zeta^{c h(X)}\right|^2
\,\frac1p\sum_{a\in\mathbb F_p}|M_c(a)|^2.\tag{13}$$

Every factor on the right is strictly positive for $c\ne0$, by (12), the nonpermutation hypothesis, and the existence of a nonuniform conditional law in (11). But for independent uniform outputs the expectation on the left would vanish. The balance theorem implies such independent uniform outputs if $F$ is surjective, a contradiction. $\square$

Here is a balanced family satisfying the spacing and conditional-law hypotheses. For any $D\geq4$ let

$$J=\{1,\ldots,D-1\}\setminus\{2,D-2\},
\qquad u=1,\quad v=D-1,\quad s=D-2.$$

Thus (10) holds. Let

$$\pi(x_J)=A(x_u-x_v)^2+B(x_u+x_v)
+\sum_{j\in J\setminus\{u,v\}} C_j x_j^2,
\qquad A,B,C_j\ne0.\tag{14}$$

The pair of variables $(x_u-x_v,x_u+x_v)$ gives invertible coordinates over an odd prime field. With their first coordinate and all extra middle values fixed, (14) is a permutation in their second coordinate. Hence the middle map is balanced. It is invariant under interchanging $x_u$ with $x_v$, so (11) holds. Conditional on either $x_u=a$ or $x_v=a$, its dependence on the other of these two variables is a univariate quadratic with nonzero leading coefficient, which is not a permutation. Each extra quadratic also has nonzero leading coefficient and is not a permutation. By independence and (12), the conditional mean $M_c(a)$ is a product of nonzero Fourier factors, multiplied by a unit-modulus constant, so it is nonzero for every $a$ and nonzero $c$. This proves the required conditional nonuniformity.

The middle map (14) is nonseparable because the mixed coefficient $-2A$ is nonzero, and its linear coefficient $B$ rules out the old sign-even and homogeneous quadratic cases. Choosing again $p=7$, $q=2$, $r=3$ (or these exponents at any prime $p\equiv1\pmod6$) gives a balanced example without a common extremal collision, for every $D\geq4$. The number of active middle coordinates in (14) is unbounded as $D$ increases.

## 5. Exact finite illustration for $p=3$, essential span three

For an arbitrary LR-separated rule over $\mathbb F_3$ with essential span $D=3$ and both extremal maps nonpermutative, those two monomials as functions on the field are $a x_0^2$ and $b x_3^2$, with $a,b\in\{1,2\}$. The old Proposition 2 disposes of an unbalanced middle map. There remain exactly

$$\frac{9!}{(3!)^3}=1680$$

balanced labeled $3\times3$ tables for the middle map $\pi$, since each of $0,1,2$ occurs three times. Precisely 96 of them are additive, i.e. have the form $u(x_1)+v(x_2)$. The additive condition can be tested by the equality $\pi(i,j)=\pi(i,0)+\pi(0,j)-\pi(0,0)$ at every entry. The old Proposition 3 covers these tables for all four choices of $(a,b)$.

The accompanying exact program enumerates every balanced table and all four coefficient pairs. For each of the $1584\cdot4=6336$ nonadditive rules, it counts the preimages of consecutive output words of lengths two, three and four in order, stopping at the first length with at least one incorrect count. The numbers of rules with first incorrect count at these lengths, respectively, are

$$5928,\qquad384,\qquad24.$$

Each count is an integer and is compared with $3^3=27$, the required uniform preimage count. One-symbol balance already holds because the middle table is balanced. Thus every rule in this finite remaining case is nonsurjective. Together with the old cases, this completes Conjecture 1 for $p=3,D=3$ by exact finite enumeration. It does not extend an enumeration to arbitrary $D$, nor is it used to prove Theorems 2--5.

## 6. Scope and verification

The main contribution is the finite-collision offset matrix criterion, its nonlinear star variant, the two-adjacent-site construction without a common collision, and the spaced conditional-law Fourier obstruction. They apply to arbitrary sizes of the essential neighborhood and to prime fields in the indicated classes. They cover balanced interactions not covered by the results on sums of unary maps, unbalanced middle maps, or sign-even rules. The balance theorem and the prime-field single-function Fourier fact used in the arguments are classical and are already used in [1]. We use them for the specific multi-output and finite-collision constructions above.

The finite verification is in standard-library Python, using modular linear algebra, direct checks of the affected outputs for the two finite-collision constructions, and integer convolution of exact distributions for the examples of the Fourier criterion. It also implements the exhaustive calculation in section 5. Running the verifier reproduces the included log. The parameter checks illustrate the structural results; the arbitrary-parameter assertions in Theorems 2--5 are proved independently of the finite checks.

An arbitrary balanced nonseparable middle map need not meet any of these hypotheses. We leave the full prime-field conjecture open. No claim is made for the converse over composite rings or for a characterization of reversibility. These notes contain an internally checked mathematical argument, not a report of journal peer review or a claim of absolute priority.

## References

[1] F. Ben Ramdhane, A. Dennunzio, L. Margara and G. Menara, *Structural Properties of Non-Linear Cellular Automata: Permutivity, Surjectivity and Reversibility*, arXiv:2504.15949v3, 28 November 2026. [Versioned abstract](https://arxiv.org/abs/2504.15949v3), [PDF](https://arxiv.org/pdf/2504.15949v3). Numbering in this note refers to the versioned PDF: Theorem 1, Definition 1, Remark 3, Lemma 2, Corollary 1, Proposition 2, Theorem 3, Conjecture 1, Lemma 4 and Proposition 3. The full residual is explicitly described immediately after Proposition 3.

[2] F. Ben Ramdhane, A. Dennunzio, L. Margara and G. Menara, *Structural Properties of Non-Linear Cellular Automata: Permutivity, Surjectivity, and Reversibility*, ICTCS 2025, Proceedings of the 26th Italian Conference on Theoretical Computer Science, CEUR Workshop Proceedings **4039** (2025), 224--229. [Publisher PDF](https://ceur-ws.org/Vol-4039/paper27.pdf), [institutional record](https://hdl.handle.net/10281/578661). We use the later corrected preprint [1] for the conjecture and exact prior scope.

[3] G. A. Hedlund, *Endomorphisms and automorphisms of the shift dynamical system*, Mathematical Systems Theory **3** (1969), 320--375. [DOI](https://doi.org/10.1007/BF01691062). The word-balance theorem is recalled in [1, Theorem 1].
