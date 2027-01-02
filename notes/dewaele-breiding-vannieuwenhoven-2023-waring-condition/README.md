---
title: "A counterexample to the Waring–Segre condition-number conjecture, and minimal orthogonal compression for Waring decompositions"
date: 2027-01-02
---

# 1. Problem, results, and scope

Dewaele, Breiding and Vannieuwenhoven [1, Conjecture 1.2] compare the condition numbers of a real symmetric tensor decomposition interpreted either as a Waring (Veronese) decomposition or as a general rank-one (Segre) decomposition. Their accepted manuscript explicitly does not require the prescribed number of summands to be minimal. For degree $D\geq 3$, write the ordered summands as

$$
A_i=\alpha_i a_i^{\otimes D},\qquad
\alpha_i\in\mathbb R\setminus\{0\},\quad
a_i\in\mathbb R^n,\quad \|a_i\|=1,\quad 1\leq i\leq R.
$$

The conjecture states $\kappa_V(A_1,\ldots,A_R)=\kappa_S(A_1,\ldots,A_R)$. These are the condition numbers of the *given decompositions*, not an infimum over all decompositions of their sum. We use the full-domain smallest singular value convention in [1, equations (2)–(3)] and [3, Theorem 1.1]: a noninjective tangent addition map has smallest singular value zero and condition number infinity. Tangent metrics are induced by the Euclidean tensor norm, and the product of tangent spaces has its orthogonal direct-sum metric. The nonzero multipliers $\alpha_i$ do not affect these tangent spaces.

The inequality $\kappa_V\leq\kappa_S$ and equality for $R\leq 2$ are known [1]. The authors also prove equality of Waring condition numbers under nonminimal orthogonal Tucker compression [1, Theorem 1.1] and discuss the comparison for minimal compression. The thesis [2, Section 8.2, p. 148] restates the conjecture and records two weaker questions: whether the two condition numbers are simultaneously finite, and whether the Waring condition number is invariant under minimal orthogonal compression.

Here we give an exact counterexample to the full conjecture and its simultaneous-finiteness weakening. It uses $D=3$, $n=8$, $R=15$, and rational unit directions; its Waring tangent map is invertible onto the space of symmetric cubics, but its Segre tangent map has an explicit nonzero kernel. We also prove the other weaker assertion: the Waring condition number is invariant under every orthogonal compression containing all summand directions, including their minimal span. This holds irrespective of injectivity, for every degree $D\geq 2$. Finally, we give sufficient conditions for equality or simultaneous finiteness that explain some regimes in which the original conjecture survives.

There is no claim that the counterexample attains the least possible rank, dimension, or number of summands. It addresses the literal formulation in [1], not a version restricted to rank-minimal decompositions. Nor does singularity of the Segre derivative by itself assert a positive-dimensional fiber of the nonlinear addition map.

# 2. Exact counterexample

**Theorem 1.** There are fifteen real unit vectors in $\mathbb R^8$ whose cubes define a Waring decomposition with finite condition number and a Segre decomposition with infinite condition number.

**Proof.** Put

$$
C=\begin{pmatrix}
-1& 2& 1&-3&-4& 1& 0& 7\\
 4& 1& 5& 3&-2& 5& 0&-1\\
-2& 4& 5&-3& 4&-1&-3&-1\\
-5& 1&-1& 6& 1& 2&-3& 2\\
 0& 0& 3& 3& 3&-3& 6& 3\\
 1& 7&-4& 0& 1& 2& 3&-1\\
-3&-3& 0&-3& 3& 6& 3& 0\\
 5&-1&-2& 0& 5& 1&-3& 4
\end{pmatrix}.
$$

Direct multiplication gives $C^TC=81I_8$. Let $b_1,\ldots,b_8$ be the columns of $C/9$, let $b=b_8$, and take the fifteen directions

$$
(a_1,\ldots,a_{15})=(e_1,\ldots,e_8,b_1,\ldots,b_7).
$$

Here $e_k$ are the standard unit vectors. Every summand is $a_i^{\otimes 3}$.

First show that the Segre tangent addition map has a kernel. Set $s_i=1$ for $i\leq 8$ and $s_i=-1$ otherwise. Completeness of the two orthonormal bases gives

$$
\sum_i s_i a_i a_i^T=bb^T.
$$

The vectors $v_i=s_i(b-(a_i\cdot b)a_i)$ are orthogonal to $a_i$. The following tensor is therefore an element of the tangent space of the $i$th Segre summand:

$$
T_i=v_i\otimes a_i\otimes a_i-a_i\otimes v_i\otimes a_i.
$$

The part involving $(a_i\cdot b)a_i$ cancels in each $T_i$. Consequently,

$$
\begin{aligned}
\sum_i T_i
&=b\otimes\left(\sum_i s_i a_i\otimes a_i\right)
 -\sum_i s_i a_i\otimes b\otimes a_i\\
&=b^{\otimes3}-b^{\otimes3}=0 .
\end{aligned}
$$

For every retained $b_j$, the corresponding $v_i=-b$ is a unit vector perpendicular to $a_i=b_j$. Thus the two slot terms in its $T_i$ are orthogonal and $T_i\ne 0$. The tuple $(T_i)_i$ is a nonzero element of the kernel, proving $\kappa_S=\infty$.

To prove that the Waring tangent addition map is injective, identify symmetric tensors with homogeneous polynomials via evaluation on $x^{\otimes3}$. The Waring tangent space at $a_i^{\otimes3}$ is represented by the cubics $(a_i\cdot x)^2(y\cdot x)$, where $y\in\mathbb R^8$; the factor of three in the derivative is immaterial. It suffices to show that the 120 polynomials

$$
(a_i\cdot x)^2x_k,\qquad
1\leq i\leq 15,\quad 1\leq k\leq 8,
$$

are linearly independent. This is a square question: $\dim\operatorname{Sym}^3(\mathbb R^8)=\binom{10}{3}=120$.

The first 64 polynomials $x_i^2x_k$ are exactly the distinct cubic monomials with a repeated variable. Quotient by their span. The remaining 56 rows correspond to squarefree monomials $x_u x_v x_w$, $u<v<w$. With rows indexed by triples $I=\{u,v,w\}$ in lexicographic order, and columns $(j,k)$ in the order $j=1,\ldots,7$ followed within each $j$ by $k=1,\ldots,8$, define the integer matrix

$$
M_{I,(j,k)}=
\begin{cases}
C_{rj}C_{sj},& k\in I,\quad\{r,s\}=I\setminus\{k\},\\
0,& k\notin I.
\end{cases}
$$

The actual coefficient block of the remaining polynomials is $(2/81)M$. Exact integer elimination gives

$$
\det M=2^{18}3^{148},\qquad
\det((2/81)M)=\frac{2^{74}}{3^{76}}\ne 0 .
$$

A short independent certificate of nonvanishing is $\det M\equiv897\pmod{1009}$. For reproducibility, the following specifies the modular check completely: construct $M$ from the displayed integer matrix $C$; in each column $h=1,\ldots,56$, choose the first row $r\ge h$ with nonzero entry in column $h$ modulo $1009$, exchange it with row $h$ if necessary (changing the determinant sign), multiply the determinant accumulator by the pivot, and subtract the pivot row times $(M_{ih}/M_{hh})$ from each row $i>h$ modulo $1009$. Start the accumulator at one. All 56 pivots are nonzero and the final signed accumulator is $897$. The accompanying standalone program gives this calculation and a fraction-free integer determinant independently. Since $1009$ is prime and does not divide $81$, this certifies injectivity over $\mathbb Q$ and hence over $\mathbb R$ without using numerical singular values.

Thus all 120 tangent columns are independent; $\kappa_V<\infty$. This completes the proof.

# 3. Tangent blocks and notation

We give the tangent calculation used for the remaining results. It is also useful for locating precisely the obstruction in Theorem 1. The separation of symmetric and nonsymmetric modes is part of the comparison discussed in [1, Section 3]. Here we derive the relevant quadratic forms explicitly.

Write $c_{ij}=a_i\cdot a_j$, $G=(c_{ij})_{i,j=1}^R$, and let $G^{\circ t}$ denote its entrywise $t$th power. Let $P_i=I-a_i a_i^T$ be orthogonal projection onto $a_i^\perp$. We use $\lambda_V=\kappa_V^{-2}$ and $\lambda_S=\kappa_S^{-2}$, with $\infty^{-2}=0$. These are squared smallest singular values.

For a unit vector $a$ and $v\perp a$, let

$$
E_d(a,v)=a^{\otimes(d-1)}\otimes v\otimes a^{\otimes(D-d)}.
$$

The Segre tangent space is the orthogonal sum of the radial direction $a^{\otimes D}$ and the $D$ slot copies of $a^\perp$. The Veronese tangent space uses the same radial direction and the normalized symmetric slot sum $D^{-1/2}\sum_d E_d(a,v)$. Different summands need not have orthogonal tangent spaces.

For arbitrary $y_i\in\mathbb R^n$, the tensor

$$
L_i(y_i)=\frac{1}{\sqrt D}\sum_{d=1}^D
a_i^{\otimes(d-1)}\otimes y_i\otimes a_i^{\otimes(D-d)}
$$

parametrizes the entire Veronese tangent space. Its coefficient vector in an orthonormal tangent basis consists of radial coordinate $\sqrt D (a_i\cdot y_i)$ and tangent vector $P_i y_i$. Therefore

$$
\begin{aligned}
\sum_i\|L_i(y_i)\|^2
 &=\sum_i\big(\|y_i\|^2+(D-1)(a_i\cdot y_i)^2\big),\\
\left\|\sum_i L_i(y_i)\right\|^2
 &=\sum_{i,j}\big(c_{ij}^{D-1}(y_i\cdot y_j)
  +(D-1)c_{ij}^{D-2}(y_i\cdot a_j)(a_i\cdot y_j)\big).
\end{aligned} \tag{1}
$$

For $D=2$ the factor $c^0$ is interpreted as one, including when $c=0$. The formulas follow by separating equal and unequal slot indices in the tensor inner product.

For the Segre comparison, use an orthogonal basis of the $D$ slot-coordinate space whose first vector is the constant vector divided by $\sqrt D$ and whose other $D-1$ vectors have coordinate sum zero. For two summands, the cross inner product of their slot columns is $c_{ij}^{D-1}(u\cdot v)$ at matching slots and $c_{ij}^{D-2}(u\cdot a_j)(a_i\cdot v)$ at different slots, for $u\perp a_i$, $v\perp a_j$. The radial cross inner products with slot columns are independent of the slot index. This orthogonal change of basis consequently splits the entire Segre Gram matrix into the Veronese Gram matrix and $D-1$ identical blocks $K$, with quadratic form on $\bigoplus_i a_i^\perp$

$$
\begin{aligned}
K(v,v)&=\sum_{i,j}c_{ij}^{D-2}
 \big(c_{ij}(v_i\cdot v_j)-(v_i\cdot a_j)(a_i\cdot v_j)\big)\\
&=\left\|\sum_i a_i^{\otimes(D-2)}\otimes(a_i\wedge v_i)\right\|^2 .
\end{aligned} \tag{2}
$$

The Euclidean bivector metric satisfies

$$
\langle a\wedge v,b\wedge w\rangle
=(a\cdot b)(v\cdot w)-(a\cdot w)(v\cdot b).
$$

In particular $v_i\mapsto a_i\wedge v_i$ is an isometry on $a_i^\perp$. Thus, when the nonsymmetric block has positive dimension,

$$
\lambda_S=\min\{\lambda_V,\lambda_{\min}(K)\},\qquad
\lambda_{\min}(K)\geq\lambda_{\min}(G^{\circ(D-2)}).
\tag{3}
$$

The second assertion follows by viewing $K$ as the compression of $G^{\circ(D-2)}\otimes I_{\Lambda^2\mathbb R^n}$ through the direct sum of these isometries. The matrix $G^{\circ(D-2)}$ is positive semidefinite because it is the Gram matrix of $a_i^{\otimes(D-2)}$. If $n=1$, there are no nonsymmetric blocks and the two tangent spaces are already identical. Formula (3) also makes clear why singularity of $G^{\circ(D-2)}$ alone is *not* a certificate of a Segre kernel: the kernel must meet the compressed subspace. Theorem 1 provides such a certificate directly.

# 4. Minimal orthogonal compression for every Waring decomposition

**Theorem 2.** Let $D\geq2$ and let $E\subseteq\mathbb R^n$ be any linear subspace containing all the $a_i$. The Waring condition number of the ordered decomposition equals its Waring condition number in $E^{\otimes D}$, with the induced inner product. In particular this holds for the minimal choice $E=\operatorname{span}\{a_1,\ldots,a_R\}$ and for infinite condition numbers.

**Proof.** Set $m=\dim E\geq1$. Within the ambient Waring tangent coefficient space, the intrinsic coefficients (radial plus tangent in $E$) form an orthogonal direct summand. For each vector $w$ of an orthonormal basis of $E^\perp$, the normal slot-sum columns $L_i(w)$ constitute another coefficient block. By (1) the output inner products across the intrinsic and normal blocks vanish, and those between different normal basis vectors vanish. Each normal block has Gram matrix $G^{\circ(D-1)}$. If $E=\mathbb R^n$ the statement is immediate; otherwise we must show that no normal block lowers the intrinsic smallest squared singular value.

Let $z\in\mathbb R^R$ be a unit eigenvector of $G^{\circ(D-1)}$ for its smallest eigenvalue $\eta\geq0$. For each vector $w$ of an orthonormal basis of $E$, consider the intrinsic coefficient vector corresponding to $y_i=z_i w$ in (1). Denote the squared output norm by $N_w$ and the squared coefficient norm by $B_w$. Then

$$
\begin{aligned}
\sum_w B_w&=m+D-1,\\
\sum_w N_w
 &=\sum_{i,j}z_i z_j
 \big(m c_{ij}^{D-1}+(D-1)c_{ij}^{D-2}(a_i\cdot a_j)\big)\\
 &=(m+D-1)\eta.
\end{aligned}
$$

Indeed $\sum_w(a_i\cdot w)(a_j\cdot w)=a_i\cdot a_j$, as every $a_i$ belongs to $E$. Every $B_w>0$. The weighted average of the ratios $N_w/B_w$ is $\eta$, so at least one such Rayleigh quotient is at most $\eta$. The smallest intrinsic squared singular value is therefore at most $\eta$. Adding the normal blocks cannot lower it, proving the equality, including when it is zero.

For an orthogonal Tucker compression this argument applies by identifying $E$ isometrically with $\mathbb R^m$. It does not rely on the compressed subspace having any extra unused dimension. It also compares the given summands, rather than asserting that an unrelated decomposition of the compressed tensor has the same condition number.

This proves the second weaker question from [2]. The prior nonminimal Waring compression theorem in [1] is fully consistent with this extension. Orthogonal Tucker results for general polyadic and structured block-term decompositions had already been obtained in [4, Theorem 5.1]; those are distinct from the intrinsic Veronese tangent comparison proved here.

# 5. Domains of simultaneous finiteness

Theorem 1 disproves simultaneous finiteness in general. It nevertheless holds in a natural degree range and throughout binary span.

**Theorem 3.** Suppose $D\geq3$, and put $m=\dim\operatorname{span}\{a_i\}$. If $D\geq R-m+3$, then $\kappa_S$ and $\kappa_V$ are simultaneously finite or infinite. The same conclusion holds without this degree bound when $m\leq2$.

**Proof.** If two directions represent the same real projective line, their radial tangent columns are proportional, so both tangent maps have a kernel. Otherwise the directions are pairwise projectively distinct. If the Veronese map is singular, so is the Segre map. We need only treat the finite Veronese case.

For any target $a_i$, choose $m-1$ of the other directions that together with $a_i$ form a basis of the span. There is a linear form vanishing on these $m-1$ directions but not at $a_i$. For each remaining other direction, choose a linear form vanishing there but not at $a_i$; projective distinctness ensures existence. Their product has degree $R-m+1$. If $D-2\ge R-m+1$, multiply by a power of any linear form nonzero at $a_i$ to reach degree $D-2$. The resulting homogeneous polynomial vanishes at every other direction but not at $a_i$. Contracting any linear relation among $a_i^{\otimes(D-2)}$ against this polynomial isolates the $i$th coefficient. These powers are therefore independent. By (3) the nonsymmetric block has strictly positive smallest eigenvalue, and finiteness of the Veronese condition number implies finiteness of the Segre condition number.

In the one-dimensional span case there are no distinct projective directions when $R>1$, and $R=1$ is trivial. For a two-dimensional span $E$, apply Theorem 2. In the intrinsic binary space the annihilator of the Veronese tangent span consists of homogeneous polynomials of degree $D$ vanishing with multiplicity at least two at the $R$ projective directions: the tangent evaluations are precisely the values and first derivatives (up to invertible coordinate scalings). For example, choose a projective chart in which all directions have finite distinct coordinates $t_i$. The corresponding univariate polynomials of degree at most $D$ vanish, with their first derivatives, at each $t_i$, or equivalently are divisible by $\prod_i(t-t_i)^2$. The kernel dimension of these evaluation constraints is $\max(D+1-2R,0)$, so the binary Waring tangent map is injective exactly when $2R\leq D+1$. If this holds and $D\geq3$, then $D-2\geq R-1$ (also for $R=1$). The projectively distinct powers of degree $D-2$ are linearly independent by the same single-target separating-polynomial argument, using one factor per other point. Formula (3) again gives the assertion in the entire ambient space.

In particular this theorem includes $D\geq R$ for spans of dimension at least three. It establishes only the equivalence of finiteness, not equality of the finite condition numbers, in these degree and binary-span regimes.

# 6. A spectral sufficient condition for equality

The following test supplies actual equality of the condition numbers for various families with many nonorthogonal summands.

For $0\le r\le1$ define

$$
L_D(r)=\frac{(D-1)(1-r^2)+
\sqrt{(D-1)^2(1-r^2)^2+4r^2}}{2}.
$$

For $D\geq3$ we have $L_D(r)\geq1$, since the polynomial $x^2-(D-1)(1-r^2)x-r^2$ has value $(2-D)(1-r^2)\le0$ at $x=1$.

**Proposition 4.** Suppose $D\geq3$, $R\geq2$, and let

$$
W=G^{\circ(D-2)},\qquad
B=\max_{i<j}|c_{ij}|^{D-2}L_D(|c_{ij}|).
$$

If $\lambda_{\min}(W)\geq1-B$, then $\kappa_S=\kappa_V$.

**Proof.** Coincident projective lines give both condition numbers infinite. For distinct directions, a pair with $r=|c_{ij}|=0$ has zero cross Gram entries and supplies the upper bound $\lambda_V\le1$. Otherwise, changing the sign of one representative if needed, let $a_i\cdot a_j=r\in(0,1)$ and $s=\sqrt{1-r^2}$. Such sign changes do not change the tangent spaces. Choose planar unit tangents $u_i=(a_j-ra_i)/s$ and $u_j=(a_i-ra_j)/s$. Their inner product is $-r$, and their inner products with the other directions are both $s$.

Take the two orthonormal basis columns consisting of the radial and the normalized symmetric planar tangent at each of these summands. Their cross Gram block, by the same slot inner products as (1), is

$$
r^{D-2}
\begin{pmatrix}
r^2&\sqrt D\,rs\\
\sqrt D\,rs&-r^2+(D-1)s^2
\end{pmatrix}.
$$

The displayed matrix without the scalar factor has trace $(D-1)s^2$, determinant $-r^2$, and positive eigenvalue $L_D(r)$. Consequently the principal Gram matrix of the four columns, with identity diagonal blocks, has smallest eigenvalue at most $1-r^{D-2}L_D(r)$. For example one can take opposite copies of a unit eigenvector realizing that cross eigenvalue. Allowing all the remaining columns can only lower the minimum Rayleigh quotient. This proves $\lambda_V\le1-B$. By (3), $\lambda_{\min}(K)\ge\lambda_{\min}(W)\ge1-B\ge\lambda_V$, as required.

**Corollary 5 (sparse nonorthogonality).** Let $\mu=\max_{i<j}|c_{ij}|$ and suppose the graph on summands with an edge when $c_{ij}\ne0$ has maximum degree $\Delta\geq2$. If $D\geq\Delta+2$ and

$$
\mu^2\leq\frac{D-1-\Delta}{D-1-1/\Delta},
$$

then the two condition numbers are equal.

Indeed the absolute row sum of $W-I$ is at most $\Delta\mu^{D-2}$, implying $\lambda_{\min}(W)\geq1-\Delta\mu^{D-2}$. The displayed condition is equivalent to $L_D(\mu)\geq\Delta$ (evaluate its quadratic polynomial at $\Delta$), and a maximizing pair gives $B\ge\mu^{D-2}L_D(\mu)$. Proposition 4 applies. More generally the same argument allows the spectral radius of the matrix $(|W-I|_{ij})$ of entrywise absolute values instead of its maximum row sum.

This is a continuous unbounded family even for fixed degree $D\geq4$. For instance, take any $R\geq3$ and a Gram matrix $G=I+\mu A(P_R)$, where $A(P_R)$ is the adjacency matrix of a path and $0<\mu<1/2$. It is strictly positive definite by diagonal dominance, so it is realized by independent unit vectors in $\mathbb R^R$, with a connected nonorthogonality graph. For $\Delta=2$ the displayed bound holds for $D\geq4$. These examples have finite Veronese condition number: for independent direction linear forms extended to coordinates of a basis, the polynomials $(a_i\cdot x)^{D-1}(y\cdot x)$ for basis choices of $y$ give distinct monomials when $D\geq3$. Thus neither the equality nor its finiteness in this family is vacuous.

**Corollary 6 (ultrametric similarities).** Suppose, possibly after changing direction signs, the entries of $W$ are nonnegative and satisfy $W_{ik}\geq\min(W_{ij},W_{jk})$ for all distinct $i,j,k$. Then the condition numbers are equal.

If $\theta=\max_{i<j}W_{ij}$, for $0<\tau\le\theta$ the relation $W_{ij}\ge\tau$ (with each vertex related to itself) is an equivalence relation. Its block-indicator matrix $J_\tau$ is positive semidefinite, being a disjoint collection of all-ones blocks. The identity

$$
W=(1-\theta)I+\int_0^\theta J_\tau\,d\tau
$$

holds entrywise and is just a finite sum over the distinct threshold values. Hence $\lambda_{\min}(W)\ge1-\theta\ge1-B$, and Proposition 4 applies. Changing the direction signs does not change the Segre or Veronese tangent spaces.

# 7. Equiangular and constant signed correlation families

**Theorem 7.** Suppose $D\geq3$ and $|c_{ij}|=\rho$ whenever $i\ne j$. The two condition numbers are equal in each of the following cases:

1. $D$ is even, with no restriction on the signs;
2. the directions can be signed so that all correlations are equal to $+\rho$;
3. the directions can be signed so that all correlations are equal to $-\rho$.

In particular, every equiangular triple of directions has equality for all $D\ge3$.

**Proof.** The cases $R\le2$ are already covered by [1, Proposition 1.3]. If $\rho=1$ and $R\ge2$ both maps are singular; if $\rho=0$ they are orthogonal direct-sum maps and both condition numbers equal one. Assume $R\ge3$ and $0<\rho<1$.

For even $D$ or positive correlations after sign changes,

$$
W=(1-\rho^{D-2})I+\rho^{D-2}J,
$$

where $J$ is the all-ones matrix. Its smallest eigenvalue is $1-\rho^{D-2}$. Proposition 4 gives equality since $L_D(\rho)\ge1$.

For negative correlations, it remains to consider odd $D$. The Gram matrix is $(1+\rho)I-\rho J$, so $\rho\le1/(R-1)$. Define $F_0(v)=\sum_i a_i\wedge v_i$ on the direct sum of the perpendicular spaces. With $t=D-2$ odd, (2) becomes the exact quadratic form

$$
K=(1+\rho^t)I-\rho^t F_0^*F_0.
$$

To compute $\|F_0\|^2$, let the eigenvalues of $\sum_i a_i a_i^T$ be $\sigma_j$ in an orthonormal eigenbasis. For a bivector $z$ with coordinates $z_{pq}$ in the induced orthonormal wedge basis, contraction with $a_i$ is perpendicular to $a_i$ and represents the $i$th component of $F_0^*z$. Summing squared contraction norms gives

$$
\|F_0^*z\|^2=\sum_{p<q}(\sigma_p+\sigma_q)z_{pq}^2.
$$

Thus the operator norm squared is the sum of the two largest $\sigma_j$, both $1+\rho$ because the nonzero eigenvalues are those of the direction Gram matrix and $R\ge3$. It follows that

$$
\lambda_{\min}(K)=1-(1+2\rho)\rho^{D-2}.
$$

For odd $D\ge5$, the inequality

$$
L_D(\rho)\ge(D-1)(1-\rho^2)\ge3\ge 1+2\rho
$$

holds as $\rho\le1/2$. For $D=3$ and $R\ge4$, use $\rho\le1/3$ to obtain $L_3(\rho)\ge2(1-\rho^2)\ge16/9>5/3\ge1+2\rho$. In these regimes the pair bound from Proposition 4's proof directly gives $\lambda_V\le\lambda_{\min}(K)$, hence equality by (3).

For the remaining case $D=3,R=3$ with all correlations negative, put $g=1-2\rho\ge0$, $b=a_2-a_3$, and $s=a_1+a_2+a_3$. Use the full directional vectors in (1)

$$
y_1=b,\qquad y_2=a_1,\qquad y_3=-a_1.
$$

We have $b\perp a_1,s$, $\|b\|^2=2(1+\rho)$, $\|s\|^2=3g$, and $a_1\cdot s=g$. Let $\operatorname{Sym}$ denote the average over the six permutations of three tensor factors. The elementary polynomial identity

$$
(a_1\cdot x)^2((a_2-a_3)\cdot x)
+\big((a_2\cdot x)^2-(a_3\cdot x)^2\big)(a_1\cdot x)
=(s\cdot x)(a_1\cdot x)(b\cdot x)
$$

gives $\sum_i L_i(y_i)=\sqrt3\,\operatorname{Sym}(s\otimes a_1\otimes b)$. Orthogonality of $b$ to the other two vectors yields squared output norm $(1+\rho)g(3+g)$: in the six permutation terms only equal-position placements of $b$ contribute, with remaining factors giving $\|s\|^2\|a_1\|^2+(s\cdot a_1)^2$. Formula (1) gives total squared coefficient norm $4+2\rho+4\rho^2$. Their ratio is at most $(1+\rho)g=1-(1+2\rho)\rho=\lambda_{\min}(K)$, since $3+g=4-2\rho\le4+2\rho+4\rho^2$. The coefficient norm is positive even if $g=0$. This proves equality also in this last case.

Finally for $R=3$ and $\rho>0$, the product of the three signs is invariant under sign changes. By first choosing the signs of directions 2 and 3 relative to direction 1, one can make all pair signs positive if the product was positive, or all negative if it was negative. Thus every equiangular triple falls within the proved cases. Arbitrarily signed equiangular families for odd $D$ with $R\geq4$ are not asserted to have equality here.

# 8. Reproducibility and status

The accompanying standard-library Python verifier recomputes the exact integer identity $C^TC=81I$, both quotient and complete cubic coefficient determinants, and an independent modular determinant certificate; it checks the rational tangent directions, nonzero direct slot difference and all coordinates of the resulting Segre kernel. It also checks the tangent quadratic formulas, the trace averaging, and the negative equicorrelation trial with rational arithmetic on exact Gram data. These latter finite calculations illustrate the general algebra; none replaces the universal proofs. The run transcript records the actual checks.

The counterexample resolves the literal Conjecture 1.2 of [1] negatively, including simultaneous finiteness, whereas Theorem 2 proves the stated weaker minimal-compression property in [2] positively. The additional positive results in Sections 5–7 are restricted to their hypotheses. They are not a characterization of all decompositions having equal condition numbers or simultaneous finiteness. In particular no assertion is made here about the full conjecture restricted to rank-minimal decompositions, or about unbounded ratios of two finite condition numbers.

The source comparison distinguishes the previously established two-summand result, nonminimal Waring compression, polyadic Tucker invariance and the known tangent comparison from the exact counterexample and the subsequent properties proved here. Targeted bibliographic checks by the research group did not identify a published resolution of the literal conjecture or of the minimal Waring compression question, but this is not a claim of exhaustive historical priority. The manuscript has a reproducible exact certificate and internal mathematical checks, not external peer review.

# References

[1] N. Dewaele, P. Breiding and N. Vannieuwenhoven, *Three decompositions of symmetric tensors have similar condition numbers*, Linear Algebra and its Applications **664** (2023), 253–263. DOI [10.1016/j.laa.2023.01.020](https://doi.org/10.1016/j.laa.2023.01.020); [accepted author manuscript, January 18, 2023](https://lirias.kuleuven.be/retrieve/f4cdad0c-5719-41fe-8870-937236805a63). Earlier preprint [arXiv:2110.04172v1](https://arxiv.org/abs/2110.04172v1). Conjecture 1.2, equations (2)–(3), Proposition 1.3, Theorem 1.1 and Section 3.

[2] N. Dewaele, *Geometry of numerical sensitivity*, PhD thesis, KU Leuven, 2024. [Author PDF](https://nikdwal.github.io/thesis.pdf), Section 8.2, p. 148, Conjecture 5.2 and the weaker conjectures discussed there.

[3] P. Breiding and N. Vannieuwenhoven, *The condition number of join decompositions*, SIAM Journal on Matrix Analysis and Applications **39**(1) (2018), 287–309. DOI [10.1137/17M1142880](https://doi.org/10.1137/17M1142880), [arXiv:1611.08117](https://arxiv.org/abs/1611.08117). Theorem 1.1.

[4] N. Dewaele, P. Breiding and N. Vannieuwenhoven, *The condition number of many tensor decompositions is invariant under Tucker compression*, Numerical Algorithms **94** (2023), 1003–1029, DOI [10.1007/s11075-023-01526-9](https://doi.org/10.1007/s11075-023-01526-9), [arXiv:2106.13034](https://arxiv.org/abs/2106.13034), Theorem 5.1. Used here only to distinguish the earlier Tucker-compression theorem for polyadic and structured block-term decompositions.
