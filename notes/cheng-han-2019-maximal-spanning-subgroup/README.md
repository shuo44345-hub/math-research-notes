---
title: "A subgroup criterion for maximal spanning vectors: two-row Specht modules and arbitrary adjoint multiplicity"
date: "2 January 2027"
---

## Abstract

Cheng and Han's Conjecture 3.1 asks whether every irreducible projective unitary representation of a finite group has a maximal spanning vector, i.e. whether one orbit of a rank-one orthogonal projector spans the full matrix algebra. We prove a sufficient condition using a subgroup on which the original representation is cyclic and has a stable line. The condition includes representations with a simple-spectrum group element and representations whose restriction to a normal abelian subgroup has distinct one-dimensional constituents. It also applies to every ordinary irreducible representation of a symmetric group indexed by a partition with at most two rows or at most two columns. Two explicit families show that the condition is not confined to adjoint multiplicities at most two: those multiplicities can be arbitrarily large. In particular, a wreath-product family has an explicit maximal spanning vector. The result is a partial answer to the conjecture, not its general resolution.

# 1. The problem and the result

Let $G$ be a finite group, $V$ a complex Hilbert space of dimension $d>0$, and $\pi:G\to U(V)$ an irreducible projective unitary representation. Thus $\pi(g)\pi(h)=\alpha(g,h)\pi(gh)$ for a unit-modulus multiplier $\alpha$. Put

$$
\operatorname{Ad}_{\pi}(g)T=\pi(g)T\pi(g)^*
\qquad(T\in\operatorname{End}(V)).
$$

This is an ordinary representation, since the multiplier cancels. Write $uv^*$ for the linear operator with matrix entries $u_i\overline{v_j}$, in an orthonormal basis.

Cheng and Han [1, §3.1, pp. 301–302, Conjecture 3.1] ask for a vector $x\in V$ such that

$$
\operatorname{span}_{\mathbb C}\{\operatorname{Ad}_{\pi}(g)(xx^*):g\in G\}
=\operatorname{End}(V). \tag{1}
$$

This is their maximal spanning property: the identification of $V\otimes V^*$ with the space of matrix coefficients of the irreducible projective representation intertwines the two actions [1, §3.1]. Equivalently, the rank-one orbit spans the $d^2$-dimensional complex matrix space. It determines arbitrary matrices from the corresponding linear trace measurements, which is stronger than phaseless injectivity on vectors.

The following criterion gives genuine high-multiplicity cases.

**Theorem 1.** Suppose that some subgroup $H\le G$ has both of the following properties:

* There is a nonzero vector $y\in V$ whose line $\mathbb C y$ is invariant under every $\pi(h)$, $h\in H$.
* The restriction of $\pi$ to $H$ is cyclic: there exists $u\in V$ for which $\operatorname{span}_{\mathbb C}\{\pi(h)u:h\in H\}=V$.

Then a maximal spanning vector exists. In fact the set of such vectors is open and dense in $V$; its complement is a proper real algebraic subset.

**Corollaries.** Theorem 1 applies in each of these situations.

1. Some $\pi(g)$ has $d$ distinct eigenvalues.
2. On a normal abelian subgroup $A$, the restriction is a direct sum of pairwise inequivalent one-dimensional projective constituents (with the restricted multiplier). In particular this holds for an ordinary representation induced from a character of a normal abelian subgroup if its conjugate characters are distinct.
3. The representation is an ordinary irreducible Specht representation $S^{(a,b)}$ of $S_{a+b}$, where $a\ge b\ge0$, or the representation indexed by the transpose of such a partition.

The first two consequences require neither a bound on adjoint multiplicities nor an abelian quotient of $G$. The third has examples with unbounded adjoint multiplicities, as does the second.

# 2. Proof of the subgroup criterion

First consider two independent vectors $u,y$. By the stable line assumption, for $h\in H$ we have $\pi(h)y=\xi_h y$ with $|\xi_h|=1$, and therefore

$$
\operatorname{Ad}_{\pi}(h)(uy^*)
=\overline{\xi_h}\,(\pi(h)u)y^*.
$$

Let $L$ be the span of the entire $G$-orbit of $uy^*$. It is invariant under $\operatorname{Ad}_{\pi}(G)$. The displayed identity and cyclicity of $u$ under $H$ give $Vy^*\subseteq L$, where $Vy^*=\{vy^*:v\in V\}$. Applying $\operatorname{Ad}_{\pi}(g)$, and using invertibility of $\pi(g)$, gives $V(\pi(g)y)^*\subseteq L$ for every $g\in G$. Irreducibility implies that the $\pi(g)y$ span $V$, so these spaces together span $\operatorname{End}(V)$. Hence $L=\operatorname{End}(V)$.

It remains essential to obtain one vector, not merely two. In an orthonormal basis, let $s,z$ be independent complex column variables of length $d$; here $z$ denotes the coordinates of a row covector by transposition. Form the $d^2\times |G|$ matrix of columns

$$
\operatorname{vec}\bigl(\pi(g)s z^{\mathsf T}\pi(g)^*\bigr).
$$

Every entry is bilinear in $s,z$. The pair just constructed, evaluated at $s=u,\ z=\overline y$, shows that at least one $d^2$-column determinant $P(s,z)$ is a nonzero polynomial.

Write $s=p+iq,\ z=p-iq$, initially for independent complex column variables $p,q$. This is an invertible complex-linear change of $2d$ variables, so the polynomial $P(p+iq,p-iq)$ remains nonzero. A nonzero complex polynomial cannot vanish identically on the real coordinate space $\mathbb R^{2d}$ (successive univariate polynomial restrictions suffice). Thus for some real $p,q$, the vector $x=p+iq$ satisfies $P(x,\overline x)\ne0$, proving (1).

Moreover every maximal spanning vector is characterized by at least one such determinant being nonzero. The failure set is the common zero set of the real and imaginary parts of these finitely many determinant polynomials after the same substitution. It is proper, closed and has empty interior. This proves the asserted genericity, an algebraic feature already used in the earlier maximal-span literature [2].

For an ordinary representation, the cyclic restriction hypothesis has an equivalent numerical test. If

$$
V|_H\simeq\bigoplus_{\sigma\in\widehat H}
W_\sigma\otimes\mathbb C^{m_\sigma},
$$

then it is cyclic exactly when $m_\sigma\le\dim W_\sigma$ for all $\sigma$. Indeed the image of the complex group algebra on this direct sum consists of independent full matrix algebras on $W_\sigma$, acting trivially on the multiplicity coordinates. A vector in each isotypic block is a tuple of $m_\sigma$ vectors in $W_\sigma$, and has full cyclic span precisely when they are linearly independent. This is a restriction test, not a test of multiplicities of $\operatorname{Ad}_{\pi}$.

If one prefers this test also in the projective case, the stable line implies that the restriction's multiplier is the coboundary of the scalar function $\xi_h$. The matrices $\xi_h^{-1}\pi(h)$ are an ordinary representation of $H$, with the same cyclic spans.

For Corollary 1, take $H=\langle g\rangle$. The matrices of this cyclic subgroup are scalar multiples of powers of $\pi(g)$, so an eigenvector is a stable line. A vector having a nonzero component in every eigenspace is cyclic by the Vandermonde determinant for the distinct eigenvalues. For Corollary 2, take $H=A$. The same cyclicity follows from character orthogonality (or the identical orthogonality of the ordinary characters obtained by dividing by one of the projective characters). The inducing-character assertion is the standard restriction formula for induction from a normal subgroup: the restricted representation is the sum of the conjugates over coset representatives. Distinctness ensures multiplicity one. In fact the subgroup criterion does not need normality of $H$.

# 3. All ordinary two-row and two-column Specht representations

For partitions of a positive integer, use $S^\lambda$ for the ordinary complex irreducible Specht module. The one-row case $b=0$ of Corollary 3 is one-dimensional and automatic. Suppose now $a\ge b\ge1$; put $n=a+b$ and $V=S^{(a,b)}$. Choose the Young subgroup $H=S_a\times S_b$.

The classical Littlewood–Richardson restriction rule [5, §1.1, Theorem 1.1] is

$$
V|_H=\bigoplus_{\mu\vdash a,\ \nu\vdash b}
\left(S^\mu\boxtimes S^\nu\right)^{\oplus c_{\mu,\nu}^{(a,b)}}. \tag{2}
$$

There are two key features of (2). If the coefficient is nonzero, both $\mu$ and $\nu$ lie inside the two-row shape: this follows from the containment rule and its symmetry. For such two-row shapes the Littlewood–Richardson rule is the two-variable Schur product rule

$$
s_{(u,v)}s_{(w,z)}
=\sum_{t=0}^{\min(u-v,w-z)}
s_{(u+w-t,v+z+t)} \tag{3}
$$

in two variables. To see the rule directly, write

$$
s_{(u,v)}(X,Y)=(XY)^v
\sum_{j=0}^{u-v} X^{u-v-j}Y^j.
$$

Multiplying two such finite sums, one obtains (3) by counting the pairs of indices adding to each degree: for nonnegative $p,q$, the coefficient of $X^{p+q-j}Y^j$ in the product of the two sums is the number of integers $t$ with $0\le t\le\min(p,q,j,p+q-j)$. Schur polynomials with at most two rows are linearly independent in two variables, and those with more rows vanish; the coefficients of the two-row terms are therefore the actual Littlewood–Richardson coefficients.

Consequently every multiplicity in (2) is at most one, so $V|_H$ is cyclic. The coefficient $c_{(a),(b)}^{(a,b)}$ equals one, by (3) with $t=b$. Hence the restriction contains a trivial line. Theorem 1 now proves (1) for every $S^{(a,b)}$, including $a=b$. The transpose shape representation is the sign twist of $S^{(a,b)}$; multiplying each representing matrix by a scalar leaves $\operatorname{Ad}_\pi$ unchanged. This proves Corollary 3.

## Unbounded adjoint multiplicity in this class

For completeness, here is an elementary calculation of a known two-row Kronecker coefficient, to locate genuinely high-multiplicity instances. This is not a new Kronecker coefficient formula: full formulas were given by Remmel–Whitehead and Rosas [6].

Let $r\ge1$, and assume $b\ge r$, $a-b\ge r$. For $0\le s\le r$ put $H_s=S_{n-s}\times S_s$, with $S_0$ the trivial group. In restricting $V$ to $H_s$, the possible two-row partitions have the forms

$$
\mu=(n-s-i,i),\qquad \nu=(s-j,j)
$$

with $0\le j\le\lfloor s/2\rfloor$. For fixed $j$, (3) says exactly that $t=b-i-j$ is between zero and both $n-s-2i$ and $s-2j$. The resulting intervals for $i$ are simply

$$
b-s+j\le i\le b-j. \tag{4}
$$

Indeed $b\ge s$ makes their lower endpoints nonnegative; $n-s\ge2b$ ensures they are valid partitions; and $i\le b-j\le a-s+j$ makes $t\le n-s-2i$ automatic. Conversely the two remaining inequalities on $t$ give (4).

Each summand occurs once. By Schur's lemma,

$$
N_s:=\dim\operatorname{End}_{H_s}(V)
=\sum_{j=0}^{\lfloor s/2\rfloor}(s-2j+1).
$$

The permutation representation on $s$-subsets of $\{1,\dots,n\}$ is $\operatorname{Ind}_{H_s}^{S_n}\mathbf 1$. By the same rule (3) and the Littlewood–Richardson induction rule (Frobenius reciprocity applied to (2)), its constituents are $S^{(n-k,k)}$, $0\le k\le s$, once each. There are no other constituents, since multiplication of the one-row Schur functions is Pieri's horizontal-strip rule. Equivalently $c_{(n-s),(s)}^\lambda=1$ exactly for these shapes; for content $(s)$ the added boxes must have distinct columns and all lie in at most one new row.

By another application of Frobenius reciprocity,

$$
N_s=\dim\operatorname{Hom}_{S_n}
\bigl(\operatorname{Ind}_{H_s}^{S_n}\mathbf 1,\operatorname{End}(V)\bigr).
$$

Thus the multiplicity of $S^{(n-r,r)}$ in the adjoint representation is

$$
N_r-N_{r-1}=\left\lfloor\frac r2\right\rfloor+1. \tag{5}
$$

In the last equality one may use $N_{2k}=(k+1)^2$ and $N_{2k+1}=(k+1)(k+2)$. For example, choose $b=r$, $a=2r$ and $r\ge4$. The multiplicity in (5) is then at least three and tends to infinity with $r$. The argument for maximal spanning in §2–3 works throughout this range, well beyond a multiplicity-two test.

# 4. A monomial family with an explicit maximal vector

Let $r\ge4$, $K=S_r$, $m=|K|=r!$, $A=(\mathbb Z/3\mathbb Z)^K$, and let $K$ act by its left regular permutation of the coordinate labels in $K$. Consider the semidirect product $G=A\rtimes K$ and $V=\mathbb C^K$ with orthonormal basis $e_j$, $j\in K$. Let $\omega$ be a primitive cube root of unity. Define an ordinary unitary representation by

$$
\pi(a)e_j=\omega^{a_j}e_j,\qquad
\pi(k)e_j=e_{kj}
\quad(a\in A,\ k\in K).
$$

The compatibility relation is $\pi(k)\pi(a)\pi(k)^{-1}=\pi(k\cdot a)$ with $(k\cdot a)_j=a_{k^{-1}j}$. This representation is irreducible: the $A$-weight lines have distinct characters, so every invariant subspace is a sum of these lines, and their $K$-action is transitive. Theorem 1 already applies to $A$.

There is also an explicit real-coordinate vector $x$ with (1), namely

$$
x_e=m,\qquad x_j=1\quad(j\ne e),
$$

where $e$ is the group identity. The adjoint action of $A$ on the matrix unit $E_{ij}$ has character $a\mapsto\omega^{a_i-a_j}$. For $i\ne j$ these characters are nontrivial and pairwise distinct: their exponent lists modulo 3 have one $+1$ and one $-1$, distinguishing the ordered pair. The Fourier projector

$$
\frac1{|A|}\sum_{a\in A}\overline{\chi(a)}
\operatorname{Ad}_\pi(a)
$$

onto a nontrivial such character $\chi$ sends $xx^*$ to a nonzero multiple of the corresponding $E_{ij}$. Therefore every off-diagonal matrix unit lies in the orbit span.

The projector for the trivial character retains the diagonal. From $K$-translates of $xx^*$, its diagonal column vectors are $(m^2-1)e_k+\mathbf 1$, one for each $k\in K$. The matrix with these columns is $(m^2-1)I_m+J_m$, where $J_m$ is the all-ones matrix. It is invertible: its eigenvalues are $m^2-1$ on $\mathbf1^\perp$ and $m^2-1+m$ on the constant line. Thus the diagonal matrix units also lie in the orbit span, proving the claim.

Finally the subrepresentation of $\operatorname{End}(V)$ fixed by $A$ is exactly the diagonal space. As a representation of $K$ it is the regular representation. An irreducible representation of $K$ of degree $f$, inflated to $G$, therefore occurs in $\operatorname{End}(V)$ with multiplicity exactly $f$: its image lies in the $A$-fixed space, and the regular multiplicity is $f$. In particular, the standard representation of $S_r$ (the sum-zero subspace of its natural permutation representation) has multiplicity $r-1$. The quotient is nonabelian and the multiplicities are unbounded. This family is not obtained just by applying the previously known adjoint multiplicity-at-most-two theorem.

# 5. Exact finite checks and relation to existing results

The attached dependency-free `verify.py` gives exact, finite consistency checks for the formulas and the explicit vector. It does not replace the proofs.

* It evaluates the characters of the two-row representations by the difference of the numbers of invariant subsets of sizes $k$ and $k-1$; in cycle type $\lambda=(\lambda_i)_i$ these counts are the coefficients of $\prod_i(1+T^{\lambda_i})$. Weighted character sums over partitions check (5) for 549 parameter triples through $n=24$, including $r=0$ with the trivial multiplicity one.
* It checks the full restriction norm and each predicted two-row factor in (2) by exact character sums on $S_a\times S_b$, through $n=16$.
* It checks distinct off-diagonal weights and the explicit diagonal span for $r=4,5$; and, as a small actual matrix-orbit check, enumerates the $r=3$ instance (the same formula also holds for this smaller $r$) and verifies rank $m^2=36$ modulo 13. This is a certificate of complex rank because the entries belong to $\mathbb Z[\omega]$ and the substitution $\omega\mapsto3\bmod13$ preserves $\omega^2+\omega+1=0$.

Several older ingredients and partial results are important for interpreting the scope:

* Li, Juste, Brennan, Cheng and Han [2] proved the full abelian projective case, considered certain metacyclic examples, and established genericity once a maximal spanning vector exists. Cheng–Han [1, Proposition 3.2] showed that the unconstrained adjoint representation is cyclic; their Conjecture 3.1 specifically requires a cyclic vector of the diagonal rank-one form. Their paper also includes other partial cases, including the unramified situation and an $A_4$ example. The tensor characterization and unconstrained cyclicity are not new here.
* Cheng [3] treated unramified representations, the nontrivial irreducible affine representation over any finite field, and special and cuspidal representations of $\mathrm{GL}_2(\mathbb F_q)$. The available publisher preview describes §5 as a strategy for certain metabelian representations, including detailed split-metacyclic discussion and Weyl–Heisenberg representations; the complete section was not accessible in this search. We do not assert a new standalone metabelian classification.
* Cheng–Ji [4, Theorem 1.1] proved the maximal spanning property whenever all irreducible adjoint multiplicities are at most two; their Theorem 1.2 treats all ordinary irreducible representations of $\mathrm{GL}_2(\mathbb F_q)$. The multiplicity criterion already extends to projective representations: after scalar-normalizing each unitary matrix to determinant one (with the identity normalized to $I$), the new multiplier has values in the finite group $\mu_d$ of $d$-th roots of unity. The corresponding finite central extension consists of pairs $(g,\eta)$, multiplication $(g,\eta)(h,\theta)=(gh,\eta\theta\alpha'(g,h))$; it has an irreducible ordinary representation $(g,\eta)\mapsto\eta\pi'(g)$ with exactly the same adjoint action and rank-one orbits. Adjoint representations on the extension factor through $G$ and have the same irreducible multiplicities as on $G$. Thus neither projective multiplicity at most two nor the cited ordinary $\mathrm{GL}_2$ cases are new here.
* Führ–Oussa [7] obtained broad phase-retrieval results for nilpotent groups (in particular for certain finite prime-power groups); phaseless injectivity alone is not the matrix-spanning assertion (1). Classical Littlewood–Richardson and Kronecker formulas [5–6] are used only to establish the new sufficient condition's application and exhibit its range.

The conclusions claimed here are the subgroup sufficient condition and the stated applications; no general monomial, general symmetric-group or full Conjecture 3.1 solution is claimed. Targeted GitHub and academic literature searches found no directly matching general subgroup criterion or these high-multiplicity maximal-span applications. The searches were bounded, and this note neither asserts absolute priority nor represents external peer review.

# References

[1] C. Cheng and D. Han, *On twisted group frames*, Linear Algebra and its Applications **569** (2019), 285–310. DOI [10.1016/j.laa.2018.11.034](https://doi.org/10.1016/j.laa.2018.11.034). [Author manuscript, NSF public archive](https://par.nsf.gov/servlets/purl/10100569), §3, especially pp. 301–302.

[2] L. Li, T. Juste, J. Brennan, C. Cheng and D. Han, *Phase retrievable projective representation frames for finite abelian groups*, Journal of Fourier Analysis and Applications **25** (2019), 86–100 (online 2017). DOI [10.1007/s00041-017-9570-6](https://doi.org/10.1007/s00041-017-9570-6).

[3] C. Cheng, *On the phase retrievability of irreducible representations of finite groups*, Linear Algebra and its Applications **714** (2025), 64–95. DOI [10.1016/j.laa.2025.03.011](https://doi.org/10.1016/j.laa.2025.03.011). [Publisher preview and section descriptions](https://www.sciencedirect.com/science/article/abs/pii/S0024379525001120).

[4] C. Cheng and T. Ji, *Every irreducible representation of GL2(Fq) does phase retrieval*, Linear Algebra and its Applications **753** (15 January 2027), 22–41 (published online 2026). DOI [10.1016/j.laa.2026.08.024](https://doi.org/10.1016/j.laa.2026.08.024). Publisher abstract and indexed theorem statements.

[5] C. Bowman, M. De Visscher and R. Orellana, *The partition algebra and the Kronecker coefficients*, Transactions of the American Mathematical Society **367** (2015), 3647–3667. DOI [10.1090/S0002-9947-2014-06245-4](https://doi.org/10.1090/S0002-9947-2014-06245-4). [Author full manuscript](https://openaccess.city.ac.uk/id/eprint/7548/1/BowmanDeVisscherOrellana.pdf), §1.1, Theorem 1.1, recalling the classical Littlewood–Richardson restriction rule from James–Kerber.

[6] M. H. Rosas, *The Kronecker product of Schur functions indexed by two-row shapes or hook shapes*, Journal of Algebraic Combinatorics **14** (2001), 153–173. DOI [10.1023/A:1011942029902](https://doi.org/10.1023/A:1011942029902). See introduction, which also credits the earlier two-row formulas of Remmel and Whitehead.

[7] H. Führ and V. Oussa, *Phase retrieval for nilpotent groups*, Journal of Fourier Analysis and Applications **29** (2023), article 47. DOI [10.1007/s00041-023-10031-5](https://doi.org/10.1007/s00041-023-10031-5).
