---
title: "A quantitative determinant gap at skew Ehlich--Wojtas matrices"
author: "Math research notes"
date: "2 January 2027"
---

## Abstract

Klanderman, Montee, Piotrowski, Rice and Shader (2025, Conjecture 6.3) ask whether the set of absolute Pfaffians of tournament Seidel matrices has a gap at every even order at least eight. We prove a quantitative separation from the skew Ehlich–Wojtas upper bound at every order $n\equiv2\pmod4$, $n\geq6$: unless the Gram matrix has the extremal two-block form, its determinant is bounded by an explicit factor strictly smaller than that bound. In particular, whenever the skew Ehlich–Wojtas bound is attained at an order $n\geq14$, the odd integer two below the maximum absolute Pfaffian is absent. This proves the conjecture at the known attainable orders 14, 26, 42 and 62, and conditionally at any other such order. It does not establish attainability at further orders, or the full conjecture.

## 1. Statement and scope

A tournament Seidel matrix $S$ of order $n$ is real skew-symmetric, has zero diagonal, and has every off-diagonal entry in $\{-1,1\}$. For even $n$, its Pfaffian is an odd integer: the matching expansion has $(n-1)!!$ terms, each of sign $1$ or $-1$. In particular, $S$ is nonsingular and

$$\det S=(\operatorname{Pf}S)^2.$$

Define

$$\mathcal D(n)=\{|\operatorname{Pf}S|:S\text{ is a tournament Seidel matrix of order }n\},\qquad M(n)=\max\mathcal D(n).$$

The minimum of $\mathcal D(n)$ is 1, as witnessed by the transitive tournament. This follows also by expanding its Pfaffian along the first row and using induction. A *gap* means an odd integer absent from $\mathcal D(n)$ and strictly between 1 and $M(n)$. Conjecture 6.3 of [1] asserts such a gap for all even $n\geq8$. Their Figure 2 already establishes the orders 8, 10 and 12; their Theorem 6.1 and Corollary 6.2 establish gaps at orders admitting a skew-conference matrix (with the small order already covered).

For $n\equiv2\pmod4$, $n\geq6$, put

$$d=n-1,\qquad a=n-3,\qquad b=2n-3,\qquad m=n/2,\qquad U_n=\sqrt{b}\,a^{(n-2)/4}.$$

The old bound [1, Theorem 5.4], [2, Theorem 2.3] is $M(n)\leq U_n$. Attainment is equivalent to existence of a Seidel matrix with its Gram matrix, up to simultaneous signed permutation of rows and columns, equal to

$$G_*=\begin{pmatrix}aI_m+2J_m&0\\0&aI_m+2J_m\end{pmatrix}. \tag{1}$$

Here $I_m$ is the identity and $J_m$ the all-ones matrix. We call this the skew Ehlich–Wojtas Gram form. Equivalently, $I_n+S$ is a skew-type Ehlich–Wojtas matrix in the usual $\{-1,1\}$ matrix terminology. It is not presumed that $U_n$ is attained at every order, even if it is integral.

**Theorem A.** For every $n\equiv2\pmod4$, $n\geq6$, set

$$\delta_n=\min\left\{\frac{4}{b^2},\ \frac{32}{a^2b},\ \frac{16}{d^2}\right\}. \tag{2}$$

If $S$ is a tournament Seidel matrix of order $n$, then either its Gram matrix $SS^{\mathsf T}$ is of the form (1) up to simultaneous signed permutation, or

$$|\operatorname{Pf}S|^4=\det(SS^{\mathsf T})\leq U_n^4(1-\delta_n). \tag{3}$$

Thus the open interval $(U_n(1-\delta_n)^{1/4},U_n)$ contains no member of $\mathcal D(n)$, whether or not $U_n$ is attained. Its upper endpoint is in $\mathcal D(n)$ exactly when the Gram form (1) is realized.

**Corollary B.** If $n\equiv2\pmod4$, $n\geq14$, and a skew Ehlich–Wojtas matrix of order $n$ exists, then $M(n)=U_n$ and $M(n)-2\notin\mathcal D(n)$. In particular, Conjecture 6.3 of [1] holds at $n=14,26,42,62$. The attainments at these orders are old results, verified here from the supplementary difference sets in [4].

Theorem A is the new quantitative step. Its proof refines the classical determinant bound for positive definite matrices, specifically the induction of Wojtas presented in [3, Theorem 8, equation (8)]. The earlier equality characterization alone is not enough to exclude the next odd integer.

## 2. A quantitative block estimate

We give the needed version of the old induction, including the propagation of a strict deficit. For $s\geq1$ define

$$F(s)=(a+2s)a^{s-1}.$$

Consider a real symmetric positive definite $s\times s$ matrix $B$ with diagonal $d=a+2$ and all off-diagonal entries of absolute value at least 2. For $s\geq2$, order the matrix so that

$$B=\begin{pmatrix}B_0&z\\z^{\mathsf T}&d\end{pmatrix},$$

with $B_0$ its leading principal submatrix. By linearity of the determinant in the bottom-right entry,

$$\det B=a\det B_0+\det\begin{pmatrix}B_0&z\\z^{\mathsf T}&2\end{pmatrix}. \tag{4}$$

If the second determinant is nonpositive, it is at most $2a^{s-1}$. If it is positive, the displayed matrix is positive definite by Sylvester's criterion: all its leading principal minors of order less than $s$ are those of $B_0$, and its full determinant is positive. Its determinant is $2\det(B_0-zz^{\mathsf T}/2)$. The Schur complement is positive definite and has diagonal entries $d-z_i^2/2\leq d-2=a$. Hadamard's inequality gives the same upper bound $2a^{s-1}$. Consequently

$$\det B\leq a\det B_0+2a^{s-1}. \tag{5}$$

This is the old recurrence, specialized to the present parameters. Since $F(1)=d$ and $F(s)=aF(s-1)+2a^{s-1}$, induction gives $\det B\leq F(s)$. Moreover, if a principal submatrix $B_R$ of size $r$ obeys

$$\det B_R\leq F(r)-D,\qquad D>0,$$

then adding the remaining indices one at a time in (5) gives the quantitative propagation

$$\det B\leq F(s)-Da^{s-r}. \tag{6}$$

Now assume that all off-diagonal entries of $B$ are congruent to 2 modulo 4. We prove the alternatives below.

* If some entry has absolute value larger than 2, its absolute value is at least 6. The corresponding $2\times2$ principal submatrix has determinant at most $d^2-36=F(2)-32$. Thus (6) gives $\det B\leq F(s)-32a^{s-2}$.

* Suppose every off-diagonal entry has absolute value 2. Write each as $2\varepsilon_{ij}$, $\varepsilon_{ij}\in\{-1,1\}$. If some triangle has $\varepsilon_{ij}\varepsilon_{jk}\varepsilon_{ki}=-1$, its principal determinant is $d^3-12d-16$, whereas $F(3)=d^3-12d+16$. Again (6), with $r=3$, gives $\det B\leq F(s)-32a^{s-3}$.

* If neither defect exists, the signs are coherent: there is a sign vector $u\in\{-1,1\}^s$ with $\varepsilon_{ij}=u_i u_j$ for all distinct $i,j$. For $s\geq2$, take $u_1=1$ and $u_i=\varepsilon_{1i}$; each triangle through index 1 proves the required identity. The cases $s=1,2$ require no triangle. So $B=aI_s+2uu^{\mathsf T}$ and $\det B=F(s)$.

It follows that whenever $B$ is not of the coherent form and satisfies the indicated congruences,

$$\det B\leq F(s)\left(1-\frac{32}{a^2(a+2s)}\right). \tag{7}$$

Indeed the two-row deficit relative to $F(s)$ is $32/[a(a+2s)]$, which is at least the three-row relative deficit in (7), since $a\geq3$. We will only need (7) for the balanced blocks $s=m$.

## 3. The parity partition and cross-block estimate

Set $H=I_n+S$ and $G=SS^{\mathsf T}$. The identity

$$HH^{\mathsf T}=I_n+G$$

uses skew-symmetry and shows that the off-diagonal entries of $G$ are precisely row inner products of $H$. Let $\eta_i\in\{-1,1\}$ be the product of the entries in row $i$ of $H$. The product of all the $\eta_i$ is $(-1)^{n(n-1)/2}=-1$, since $h_{ij}h_{ji}=-1$ for $i\ne j$ and $h_{ii}=1$. Hence the two classes $\eta_i=1$ and $\eta_i=-1$ have odd and positive sizes $p,q$ with $p+q=n$.

For distinct rows, if their Hamming distance is $h$ then their inner product is $n-2h$ and the product of their row products is $(-1)^h$. Since $n\equiv2\pmod4$, this inner product is congruent to 2 modulo 4 within a parity class and to 0 modulo 4 across the classes. Ordering accordingly gives

$$G=\begin{pmatrix}B&C\\C^{\mathsf T}&D\end{pmatrix},$$

where $B,D$ are positive definite, diagonals $d$, and within-block off-diagonal entries congruent to 2 modulo 4. Every cross-block entry is divisible by 4. Fischer's inequality together with (5) gives

$$\det G\leq\det B\det D\leq F(p)F(q)
=a^{n-2}(a+2p)(a+2q)
=a^{n-2}\bigl(b^2-4(p-m)^2\bigr). \tag{8}$$

Since $U_n^4=a^{n-2}b^2$, the unbalanced case $p\ne m$ gives (3) with deficit at least $4/b^2$. This estimate even allows a smaller imbalance than parity permits.

Suppose now that $p=q=m$. If either diagonal block is not coherent, (7) and Fischer's inequality give (3) with deficit $32/(a^2b)$.

It remains to consider the cross block. In fact the following estimate is valid regardless of the two block sizes. Write

$$K=B^{-1/2}CD^{-1/2}.$$

The positive definite Schur complement implies that the singular values of $K$ are all less than 1, and

$$\det G=\det B\det D\,\det(I_q-K^{\mathsf T}K). \tag{9}$$

If some $C_{ij}$ is nonzero then $|C_{ij}|\geq4$. The unit vectors $B^{1/2}e_i/\sqrt d$ and $D^{1/2}e_j/\sqrt d$ show that

$$\|K\|_{\mathrm{op}}\geq \frac{|C_{ij}|}{d}\geq\frac4d.$$

Here $\|\cdot\|_{\mathrm{op}}$ is the Euclidean operator norm. All the factors in $\det(I_q-K^{\mathsf T}K)$ lie in $(0,1]$, including any eigenvalues equal to 1 due to zero singular values. Using just the factor belonging to the largest singular value gives

$$\det G\leq\det B\det D\left(1-\frac{16}{d^2}\right). \tag{10}$$

In particular this gives (3) with the third deficit in (2). If all these obstructions are absent then the two classes are balanced, the cross block vanishes, and the diagonal blocks are $aI_m+2uu^{\mathsf T}$ and $aI_m+2vv^{\mathsf T}$ for sign vectors $u,v$. Simultaneous sign changes on rows and columns put them into (1). Conversely (1) has determinant $a^{n-2}b^2$ by the eigenvalues of $J_m$. This finishes the proof of Theorem A.

## 4. The actual odd-integer gap

Assume $n\geq14$ and $n\equiv2\pmod4$. Each term defining $\delta_n$ is at least $4/n^3$: for the first, $(2n-3)^2\leq4n^2\leq n^3$; for the second, $(n-3)^2(2n-3)<2n^3$; for the third, $(n-1)^2<n^2$. Thus

$$U_n\left(1-(1-\delta_n)^{1/4}\right)\geq\frac{U_n\delta_n}{4}\geq\frac{U_n}{n^3}\geq5\left(\frac{11}{14}\right)^3>2. \tag{11}$$

The first inequality follows from concavity of $x^{1/4}$ and its tangent at 1. For the penultimate inequality, $\sqrt{2n-3}\geq5$ and $(n-2)/4\geq3$, so $U_n/n^3\geq5(1-3/n)^3$. The last comparison is the exact integer inequality $6655>2\cdot2744$.

Whenever a skew Ehlich–Wojtas matrix exists, $M(n)=U_n$ is an odd integer, at least 6655 for the orders under discussion. By (3) and (11), every nonextremal absolute Pfaffian is strictly smaller than $U_n-2$. Therefore $U_n-2$ is absent and lies strictly between the minimum 1 and maximum $U_n$. This proves the conditional assertion of Corollary B.

For clarity, when $U_n$ is not attained, (3) is still a quantitative upper bound, but its missing interval need not lie below the actual maximum $M(n)$. One cannot infer Conjecture 6.3 in that case from this argument.

## 5. Four known attainments, checked directly

The orders 14, 26 and 42 appear explicitly in [1, Theorem 5.4(e)]. The order 62 is also already known, by [4, section 6, Corollary 10 and Tables 2–3]. For a reproducible check, we use the explicit difference sets in [4, Table 3] and the circulant construction of [4, Lemma 4 and equation (10)].

Let $v=n/2$; given sets $A,B$ in $\mathbb Z/v\mathbb Z$, let $R_1,R_2$ be the circulant matrices whose $(i,j)$ entries are $-1$ when $j-i$ belongs to $A,B$, respectively, and $1$ otherwise. The pairs listed below satisfy $A\cap(-A)=\varnothing$, $A\cup(-A)=(\mathbb Z/v\mathbb Z)\setminus\{0\}$ and $R_1R_1^{\mathsf T}+R_2R_2^{\mathsf T}=(n-2)I_v+2J_v$. Form

$$H=\begin{pmatrix}R_1&R_2\\-R_2^{\mathsf T}&R_1^{\mathsf T}\end{pmatrix},\qquad S=H-I_n.$$

Both circulants and their transposes commute; thus $HH^{\mathsf T}$ is block diagonal with the indicated common diagonal block. Also $H+H^{\mathsf T}=2I_n$, so $S$ is a Seidel matrix and $SS^{\mathsf T}=G_*$. The old explicit pairs are:

- $v=7$: $A=\{3,5,6\}$, $B=\{0\}$.
- $v=13$: $A=\{4,7,8,10,11,12\}$, $B=\{0,2,8\}$.
- $v=21$: $A=\{2,3,9,11,13,14,15,16,17,20\}$, $B=\{0,1,7,9,12,17\}$.
- $v=31$: $A=\{4,6,7,12,16,17,18,20,21,22,23,26,28,29,30\}$, $B=\{0,1,4,5,8,11,16,18,20,29\}$.

The maximum and missing odd integer, respectively, are given without rounding by

$$
\begin{aligned}
n=14:&\quad 5\cdot11^3,\quad 5\cdot11^3-2,\\
n=26:&\quad 7\cdot23^6,\quad 7\cdot23^6-2,\\
n=42:&\quad 9\cdot39^{10},\quad9\cdot39^{10}-2,\\
n=62:&\quad 11\cdot59^{15},\quad11\cdot59^{15}-2.
\end{aligned}
$$

In particular the order-14 gap is 6653. This verification does not assert that the list of known attainable orders is exhaustive, much less that infinitely many such orders have been constructed.

## 6. Reproducibility and limits of the result

The accompanying standard-library Python program uses fraction-free exact integer determinants and rational bounds. It checks the four cited constructions, the parity partition and separation inequality on selected Seidel matrices including single-edge modifications, and the determinant recurrence and small defect witnesses on finite examples. These are checks of the stated formulas and examples, not an enumeration of all tournaments or a replacement for the proof by inequalities.

Relative to [1], the new content is the uniform explicit separation in (2)–(3) from the skew Ehlich–Wojtas bound and the resulting internal odd-integer gap at every attainable skew Ehlich–Wojtas order at least 14. The bound itself, its equality form, the classical determinant induction, and all four matrix constructions are credited to earlier work. The general nonattaining $n\equiv2\pmod4$ case and the general nonconference $n\equiv0\pmod4$ case remain outside the theorem.

## References

[1] S. Klanderman, M. Montee, A. Piotrowski, A. Rice, B. Shader, Determinants of Seidel tournament matrices, *Linear Algebra and its Applications* **707** (2025), 126–151. [doi:10.1016/j.laa.2024.11.011](https://doi.org/10.1016/j.laa.2024.11.011). [arXiv:2406.09697v1](https://arxiv.org/abs/2406.09697v1). Theorems 5.4, 6.1, Corollary 6.2, Conjecture 6.3; Figure 2.

[2] J. A. Armario, M. D. Frau, On skew E–W matrices, *Journal of Combinatorial Designs* **24**(10) (2016), 461–472. [doi:10.1002/jcd.21519](https://doi.org/10.1002/jcd.21519). Lemma 2.2 and Theorem 2.3 give the skew determinant bound and exact Gram equality form.

[3] P. Browne, R. Egan, F. Hegarty, P. Ó Catháin, A survey of the Hadamard maximal determinant problem, *Electronic Journal of Combinatorics* **28**(4) (2021), P4.41. [doi:10.37236/10367](https://doi.org/10.37236/10367). [arXiv:2104.06756v4](https://arxiv.org/abs/2104.06756v4). Section 3, Lemma 7 and Theorem 8, especially equation (8), present the old Wojtas induction used in Section 2 above.

[4] M. Araya, M. Harada, S. Suda, Supplementary difference sets related to a certain class of complex spherical 2-codes, *Australasian Journal of Combinatorics* **65**(1) (2016), 71–83. [arXiv:1602.02851v2](https://arxiv.org/abs/1602.02851v2). Lemma 4, equation (10), section 6, Corollary 10, Tables 2 and 3 contain the explicit skew circulant D-optimal constructions, including order 62.
