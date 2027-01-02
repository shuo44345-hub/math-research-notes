---
title: "Group inverses of signed matrices on tree digraphs"
---

# Abstract

We establish Conjecture 5.1 of Catral, Olesky and van den Driessche (2008) for every real singular matrix whose digraph is a bidirected tree and whose maximum-matching weight sum is nonzero. The argument uses the classical path-cofactor identity for ordinary inverses of tree matrices, applied to the resolvent, and the matching expansion of the characteristic polynomial. Extracting the constant Laurent coefficient gives the conjectured entries, including cancellation of signed weights. We also explain how the earlier symmetric weighted-tree formula entails the same conclusion by diagonal similarity and polynomial continuation. These are deductions from existing tools, not new ordinary-inverse or symmetric-tree formulas.

# 1. Exact statement

Let $T$ be a finite undirected tree on $n$ vertices. Consider a real $n\times n$ matrix $A=(a_{ij})$ with zero diagonal and with $a_{ij}\ne0$ precisely when $\{i,j\}$ is an edge of $T$. The two directed entries for an edge are independent: neither symmetry nor positivity is assumed. A tree digraph in [1, p. 220] is strongly connected and has only directed cycles of length two; equivalently it has this bidirected-tree form. In fact every arc in a strongly connected digraph lies on a cycle, so each has its reverse, and an undirected cycle would give a forbidden longer directed cycle.

For an edge $e=\{u,v\}$, write $w_e=a_{uv}a_{vu}$, and for a matching $M$ write $w(M)=\prod_{e\in M}w_e$. Empty products equal one. If $F$ is any induced subforest of $T$, let $\nu(F)$ be its matching number, the maximum possible number of edges in a matching, and put

$$
\Delta_F=\sum_{\substack{M\text{ a matching of }F\\|M|=\nu(F)}}w(M).
$$

In particular $\nu(\varnothing)=0$ and $\Delta_\varnothing=1$. Write $m=\nu(T)$ and $\Delta=\Delta_T$. The term rank $r$ of the tree matrix in [1] is $2m$: its convention counts the vertices covered by a maximum collection of disjoint directed 2-cycles. Thus our $\Delta$ is the $\Delta_A$ of [1]. We use maximum matching to mean maximum cardinality, not merely inclusion-maximal.

The group inverse $A^\#$ is the unique matrix, when it exists, satisfying

$$
AA^\#=A^\#A,\qquad AA^\# A=A,\qquad A^\# AA^\#=A^\#.
$$

For distinct vertices $i,j$, let $i=v_0,v_1,\ldots,v_\ell=j$ be their unique path, let $F_{ij}$ be the forest obtained by deleting all its vertices, and define the directed path product

$$
P_{ij}=\prod_{k=0}^{\ell-1}a_{v_k,v_{k+1}}.
$$

**Theorem 1 (Catral--Olesky--van den Driessche, Conjecture 5.1).** Suppose $A$ is singular and $\Delta\ne0$. Then $A^\#$ exists, and its entries for a path of odd length $\ell=2s+1$ are

$$
(A^\#)_{ij}=
\begin{cases}
(-1)^s P_{ij}\Delta_{F_{ij}}/\Delta,
  &\nu(F_{ij})=m-s-1,\\
0,&\nu(F_{ij})<m-s-1.
\end{cases}
\tag{1}
$$

All entries with even path length, including the diagonal entries, are zero.

This is exactly [1, Conjecture 5.1, equation (5.1), p. 232]: the term-rank condition there is $r-2(s+1)$ for the residual forest. We show below that the two cases in (1) exhaust the possibilities. Importantly, even in the first case the sum $\Delta_{F_{ij}}$ may vanish, because the weights are signed. The conjecture is not an assertion that this entry always has nonzero value.

# 2. Matching polynomials and the known existence criterion

For a subset of vertices of $T$ inducing a forest $F$, let $A_F$ denote the associated principal submatrix. Define

$$
p_F(t)=\det(tI-A_F),
$$

with $p_\varnothing(t)=1$. The determinant expansion over permutations gives

$$
p_F(t)=\sum_{M\text{ a matching of }F}
       (-1)^{|M|}w(M)t^{|V(F)|-2|M|}.
\tag{2}
$$

Indeed a nonzero determinant term consists only of fixed points and transpositions along edges. A cycle of length at least three would give an undirected cycle in a forest. Each fixed point contributes $t$, and each transposition along $e=\{u,v\}$ contributes $(-1)(-a_{uv})(-a_{vu})=-w_e$. This is the characteristic-polynomial expansion already used by [1, Proposition 1.1].

For completeness, $\operatorname{rank}(A_F)=2\nu(F)$ even for signed weights. Use the bipartition of $F$ to write the matrix, after a simultaneous row and column permutation, as

$$
A_F=\begin{pmatrix}0&B\\ C&0\end{pmatrix}.
$$

If a square minor of $B$ is nonzero, its determinant expansion contains a nonzero term and hence a matching of the same number of edges. Thus $\operatorname{rank}(B)\le\nu(F)$, and the same holds for $C$. Conversely a maximum matching specifies a square submatrix of $B$ with a perfect matching. The induced bipartite graph of that submatrix is a forest, so it has at most one perfect matching: the symmetric difference of two distinct perfect matchings would contain an alternating cycle. The specified matching therefore yields the unique nonzero determinant term, with nonzero product. This proves $\operatorname{rank}(B)=\nu(F)$; the reverse arcs give the same assertion for $C$. The two blocks have separate row and column sets, giving the asserted rank. This is also a special case of the rank theorem for nearly reducible matrices of Britz, Olesky and van den Driessche [2], cited in [1].

Set $h=n-2m$. Equation (2) gives

$$
p_T(t)=t^h\bigl((-1)^m\Delta+O(t^2)\bigr)
\quad(t\to0).
\tag{3}
$$

As $\Delta\ne0$, the multiplicity of zero as a root is $h=n-\operatorname{rank}(A)$, equal to the dimension of the kernel. Hence the eigenvalue zero is semisimple and the group inverse exists. This is the already proved existence part of [1, Proposition 1.1]. No assumption of diagonalizability at nonzero eigenvalues is needed.

In particular the space is the direct sum of $\ker A$ and $\operatorname{im} A$, and the restriction of $A$ to $\operatorname{im} A$ is invertible. The group inverse is zero on the former and that ordinary inverse on the latter. If $E$ denotes the projection onto $\ker A$ along $\operatorname{im} A$, expanding on these two subspaces shows that

$$
(tI-A)^{-1}=t^{-1}E-A^\#+O(t).
\tag{4}
$$

The constant Laurent coefficient is therefore $-A^\#$.

# 3. The path-cofactor formula and its constant coefficient

For distinct vertices $i,j$, the classical path-cofactor formula for the ordinary inverse gives, whenever $tI-A$ is invertible,

$$
\bigl((tI-A)^{-1}\bigr)_{ij}
   =P_{ij}\frac{p_{F_{ij}}(t)}{p_T(t)}.
\tag{5}
$$

This is the tree case of the ordinary inverse formula studied by Klein [3] and the general path/determinant identities of Maybee, Olesky, van den Driessche and Wiener [4]. The original authors explicitly cite these results in [1, pp. 226--227, Theorem 3.5]. We include the elementary determinant argument to make the signs and the orientation in (5) transparent.

For any matrix $W$ the entry $\operatorname{adj}(W)_{ij}$ is the cofactor obtained by differentiating the determinant with respect to the entry $W_{ji}$, with entries first treated as independent variables. Expand this derivative as a sum over permutations with the mapping $j\mapsto i$ forced, omitting the factor for that mapping. Now substitute $W=tI-A$. For a nonzero summand, the cycle of the permutation containing $j\mapsto i$ must complete itself by the unique directed path from $i$ to $j$ on distinct vertices of the tree. Its length as a permutation cycle is $\ell+1$ and its sign is $(-1)^\ell$. The remaining factors on that path give $(-1)^\ell P_{ij}$. The two signs cancel, and all vertices outside the path contribute exactly the determinant $p_{F_{ij}}(t)$, independently of the cycle. Thus the cofactor is $P_{ij}p_{F_{ij}}(t)$, proving (5). The argument applies even if the differentiated entry is zero, as the differentiation preceded substitution.

Now suppose $\ell=2s+1$. The path itself has a perfect matching of $s+1$ edges. Such a matching is disjoint from every matching of $F_{ij}$. By their union,

$$
s+1+\nu(F_{ij})\le m.
\tag{6}
$$

Writing $k=m-s-1-\nu(F_{ij})\ge0$, we have

$$
|V(F_{ij})|-2\nu(F_{ij})
      =n-2s-2-2\nu(F_{ij})=h+2k.
$$

Consequently (2) implies that $p_{F_{ij}}(t)$ is divisible by $t^{h+2k}$, whether or not its lowest structurally possible coefficient vanishes. If $k>0$, (3) and (5) give a zero constant Laurent coefficient. If $k=0$, the coefficient of $t^h$ in the numerator of (5) is $P_{ij}(-1)^{m-s-1}\Delta_{F_{ij}}$, while that in the denominator is $(-1)^m\Delta$. The quotient is regular at zero and its constant coefficient is

$$
(-1)^{s+1}P_{ij}\frac{\Delta_{F_{ij}}}{\Delta}.
\tag{7}
$$

Equation (4) gives the negative of (7) for the group inverse, which is the first case of (1). This also handles cancellations in $\Delta_{F_{ij}}$.

Finally let $J$ be the diagonal matrix whose diagonal is $+1$ on one bipartition class of $T$ and $-1$ on the other. Then $JAJ=-A$. The defining equations and uniqueness of the group inverse imply $(JAJ)^\#=JA^\#J$ and $(-A)^\#=-A^\#$. Hence $JA^\#J=-A^\#$, giving zero entries between vertices in the same bipartition class, including all diagonal entries. Those are exactly the even-distance pairs. This proves Theorem 1.

# 4. Earlier symmetric case and polynomial continuation

We make the relation to the prior symmetric formula explicit. Pavlíková and Širáň [5, Theorem 1, equations (1)--(3), pp. 248--249] prove the group-inverse formula for arbitrary real nonzero symmetric edge weights. Their result is also a consequence of the Moore--Penrose inverse formula of [2]. In their alternating-maximum-matching formulation, an odd path of length $2s+1$ has its first and last edge in a maximum matching, so precisely $s+1$ alternating path edges are matched. Removing these edges and all vertices of the path identifies such matchings with matchings of $F_{ij}$ of size $m-s-1$. Thus their formula agrees with (1) in the symmetric case, where $w_e$ is the square of the edge weight.

For a fixed tree with independently varying positive arc weights, there is a real positive diagonal matrix $D$ for which $S=D^{-1}AD$ is symmetric. Choose a root, set its diagonal value to one and, for each oriented parent--child edge $u,v$, assign the values by

$$
\frac{D_{vv}}{D_{uu}}=\sqrt{\frac{a_{vu}}{a_{uv}}}.
$$

This is consistent because there are no cycles, and gives $S_{uv}=S_{vu}=\sqrt{a_{uv}a_{vu}}$. The matching products are unchanged, and the path product for $S$ is $(D_{jj}/D_{ii})P_{ij}$. Group inversion is equivariant under similarity by its defining equations. The known symmetric formula therefore gives (1) for every positive assignment of the arc weights.

If $R$ denotes the matrix of polynomial numerators in (1), with zeros for the structurally inadmissible and even entries, the candidate is $R/\Delta$. The structural matching sizes depend only on the fixed tree. For all positive assignments $\Delta>0$ and the three group inverse equations give the polynomial identities

$$
AR=RA,\qquad ARA=\Delta A,\qquad RAR=\Delta R.
$$

These vanish on the positive orthant of the independent arc variables, a nonempty open subset of a real Euclidean space. They are polynomial identities and therefore hold identically for all real assignments. With the original nonzero arc condition and $\Delta\ne0$, division shows that $R/\Delta$ satisfies all three group-inverse equations. This is a second deduction of (1) from the prior symmetric result and clarifies the extent of that prior work. The direct proof in Section 3 does not require the symmetric theorem.

# 5. Scope, priority and exact checks

The original [1] proved existence, the path case (Theorem 3.7) and the star case (Example 5.2), and reported checking matrices of tree digraphs of order at most seven. The authors later treated broom graphs [6]. Nandi and Sivakumar [7] proved the conjecture for the class of directed trees in which every non-pendant vertex is adjacent to a pendant vertex. Nandi [8, Definition 1.1, Theorems 1.3--1.4] explicitly recalls this restricted tree result and extends it to the corresponding class of simple symmetric digraphs (bidirected edges, not necessarily equal arc weights). The latter paper does not impose symmetry of the matrix entries, but does retain the pendant condition. Nandi [9, Theorem 2.4] also recalls the known symmetric weighted-tree formula of [5]. The 2026 work [10] treats double-star and linked-star digraphs and [11] studies ordinary tree adjacency matrices through null decomposition. Neither is an assertion of the unrestricted signed directed-tree formula in the original conjecture.

Our contribution is the explicit deduction for the original unrestricted signed nonsymmetric tree case. The determinant/path identity, characteristic matching expansion, existence criterion, symmetric formula and basic group-inverse facts are all prior mathematics. We make no claim of a new ordinary inverse theorem or a result about arbitrary digraphs with cycles. Targeted academic and public-claim searches identified no earlier explicit full proof of this exact unrestricted formulation; this is a bounded priority check, not an assertion of absolute originality.

The accompanying standard-library verifier enumerates all labeled trees on one through five vertices by Prüfer words, and samples 24 Prüfer words for each order from six through twelve. It uses three assignments of integer arc weights per tree instance (positive, independently signed and symmetric). It obtains matching coefficient sums by vertex deletion, retaining the structurally maximal index even when its coefficient is zero. The formula is checked against an independent full rank factorization $A=UV$ and exact rational Gaussian elimination: if $VU$ is invertible, the group inverse is $U(VU)^{-2}V$, as follows directly from multiplication and the three defining equations. The code checks the group inverse equations, the rank criterion when $\Delta=0$, and the ordinary determinant and resolvent identities at two nonzero shifts whenever appropriate.

There are also two explicit signed examples. On six vertices labeled $0,\ldots,5$, the directed pairs on edges $(0,1),(0,2),(2,3),(2,4),(1,5)$ respectively are $(2,1),(3,1),(1,1),(1,-1),(2,1)$. The full matching number is two and $\Delta=6$. Removing vertices $0,1$ leaves a forest with matching number one but weight sum $1+(-1)=0$, so $(A^\#)_{01}=(A^\#)_{10}=0$ even though the residual term-rank condition holds. A three-vertex star with products $1,-1$ has $\Delta=0$ and fails the group-inverse existence criterion. These exact finite examples and checks illustrate, but do not replace, the proof.

# References

[1] M. Catral, D. D. Olesky and P. van den Driessche, Group inverses of matrices with path graphs, *Electronic Journal of Linear Algebra* 17 (2008), 219--233. DOI [10.13001/1081-3810.1260](https://doi.org/10.13001/1081-3810.1260). [Full article](https://emis.de/ft/34634).

[2] T. Britz, D. D. Olesky and P. van den Driessche, The Moore--Penrose inverse of matrices with an acyclic bipartite graph, *Linear Algebra and its Applications* 390 (2004), 47--60. DOI [10.1016/j.laa.2004.04.007](https://doi.org/10.1016/j.laa.2004.04.007).

[3] D. J. Klein, Treediagonal matrices and their inverses, *Linear Algebra and its Applications* 42 (1982), 109--117. DOI [10.1016/0024-3795(82)90142-2](https://doi.org/10.1016/0024-3795(82)90142-2).

[4] J. S. Maybee, D. D. Olesky, P. van den Driessche and G. Wiener, Matrices, digraphs, and determinants, *SIAM Journal on Matrix Analysis and Applications* 10 (1989), 500--519. DOI [10.1137/0610036](https://doi.org/10.1137/0610036).

[5] S. Pavlíková and J. Širáň, Inverting non-invertible weighted trees, *Australasian Journal of Combinatorics* 75(2) (2019), 246--255. [Full article](https://ajc.maths.uq.edu.au/pdf/75/ajc_v75_p246.pdf).

[6] M. Catral, D. D. Olesky and P. van den Driessche, Graphical description of group inverses of certain bipartite matrices, *Linear Algebra and its Applications* 432 (2010), 36--52. DOI [10.1016/j.laa.2009.07.025](https://doi.org/10.1016/j.laa.2009.07.025).

[7] R. Nandi and K. C. Sivakumar, Group inverses of matrices of directed trees, *Electronic Journal of Linear Algebra* 38 (2022), 617--631. DOI [10.13001/ela.2022.7093](https://doi.org/10.13001/ela.2022.7093).

[8] R. Nandi, Matrices with simple symmetric digraphs and their group inverses, [arXiv:2312.08691v3](https://arxiv.org/abs/2312.08691v3) (2025).

[9] R. Nandi, Group inverses of weighted trees, *Bulletin of the Malaysian Mathematical Sciences Society* 47 (2024), 44. DOI [10.1007/s40840-023-01640-w](https://doi.org/10.1007/s40840-023-01640-w), [arXiv:2304.03020](https://arxiv.org/abs/2304.03020).

[10] C. Mendes Araújo et al., On generalized inverses of matrices associated with certain graph classes, *Mediterranean Journal of Mathematics* 23 (2026), 58. DOI [10.1007/s00009-026-03059-6](https://doi.org/10.1007/s00009-026-03059-6).

[11] D. A. Jaume, C. Panelo, R. Sota and M. E. Vega, Null decomposition and a combinatorial-block generalized inversion of trees, *Electronic Journal of Linear Algebra* 42 (2026), 499--521. DOI [10.13001/ela.2026.10029](https://doi.org/10.13001/ela.2026.10029).
