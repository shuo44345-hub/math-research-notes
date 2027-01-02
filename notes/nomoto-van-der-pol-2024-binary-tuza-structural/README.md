---
title: "Coset-density and quadratic regimes for Tuza's conjecture for binary geometries"
date: "2027-01-02"
---

# Abstract

Let $E$ be a set of nonzero vectors in a binary vector space. Write $\nu(E)$ for the maximum number of pairwise point-disjoint triangles in $E$, and $\tau(E)$ for the minimum number of points whose deletion eliminates all triangles. Nomoto and van der Pol conjectured $\tau(E)\le 2\nu(E)$ for every simple binary geometry with no Fano-plane restriction. We give two unbounded structural regimes and a robustness result. For a codimension-two subspace, a quantitative condition on its inside population and the deficit in its three outer cosets suffices; if two outer cosets are full, the inequality holds for every Fano-free choice of the remaining points. This includes explicit rank-unbounded geometries of critical number three that are not graphic, cographic, tripartite, or nontrivial full fibre lifts. Independently, the inequality holds on the set of ones of every nonsingular binary quadratic form. In dimensions at least six we obtain the stronger factors $3/2$ or $7/4$, according to its type, by elementary explicit packings. The latter constructions also prove the conjectured inequality after arbitrary deletions of up to specified positive fractions of the points. The general conjecture remains open in this note.

# 1. Problem and previous scope

We use vector-space rank throughout. Over $\mathbb F_2$ a simple represented matroid can be identified with a subset $E\subseteq V\setminus\{0\}$, where $V$ is a finite-dimensional vector space. When $E$ spans $V$, its critical number $\chi(E)$ is the least codimension of a linear subspace disjoint from $E$. A triangle is a set $\{a,b,a+b\}$ contained in $E$ with $a,b$ distinct and nonzero. We call $E$ Fano-free if there is no three-dimensional linear subspace $W$ with $W\setminus\{0\}\subseteq E$. This excludes the Fano plane as a restriction, not as a minor.

The exact source problem is Conjecture 1.2 in the 2024 paper of K. Nomoto and J. van der Pol [1]:

$$
\tau(E)\le 2\nu(E)
\quad\text{for simple binary geometries without a Fano-plane restriction}.
$$

The authors record Haxell's general estimate $66\nu/23$ transferred to Fano-free simple binary geometries in Theorem 1.3 and the cographic case in Theorem 1.4. Their Section 4 includes projective-geometric spread cases, Bose--Burton cases (in the applicable nonexceptional ranks), and all critical numbers at most two (Proposition 4.7). They also record computational verification for at most fourteen elements. We credit these results. In particular, a subset of the three nonzero cosets of a fixed codimension-two subspace is an old case of critical number at most two. Our new coset statements permit points *inside* the subspace, and our witnesses genuinely have critical number three. We use a direct construction of the full three-coset spread in rank at least four (cf. [1, Lemma 4.4]). As printed, that lemma includes rank three, where such a partition is impossible: the six points obtained by deleting one Fano point cannot contain two point-disjoint lines, because every two lines of the Fano plane meet. Our arguments do not use this exceptional instance.

The nonsingular quadratic point sets used here belong to a class of even-plane binary geometries studied in [2], including their high-critical-number behavior. We do not claim the underlying geometries themselves are new. The results below concern the triangle packing and covering inequalities, and explicit deletion margins. The graph-theoretic Tuza problem is a special context, not a theorem proved here; the separately formulated extension to general tent-free hypergraphs in [3] is false by [4], which does not refute the binary-geometric conjecture. A late-2026 public manuscript [5] reports eventual inequalities for full linear fibre lifts of fixed geometric hypergraphs. We use no such lift theorem or its proof. Our exhibited examples are not nontrivial full fibre lifts; the arbitrary-deletion result also allows partial, not necessarily complete, families. A targeted priority check of the literature and public problem notes found no matching statement of the precise coset and quadratic bounds below. This is a scoped mathematical note, not a claim of absolute priority.

We first record two elementary facts. For any $E$, a uniformly random linear functional $f:V\to\mathbb F_2$ has $f(x)=0$ with probability $1/2$ for every fixed nonzero $x$. The set of points with $f(x)=1$ is triangle-free, since three ones do not sum to zero in $\mathbb F_2$. Therefore, deleting the points in $\ker f$ for a suitable $f$ gives

$$
\tau(E)\le |E|/2.
\tag{1}
$$

Also, small ambient ranks cause no difficulty for the required inequality. In rank at most two there is at most one triangle. In rank three, if $E$ is Fano-free, some nonzero point $p$ is absent. Delete from $E$ the other points, at most two, on any line containing $p$. The remainder is in the complement of the line's two-dimensional linear subspace, hence triangle-free. If $E$ has a triangle, this is a cover of size at most $2\le2\nu(E)$, while if it has none then $\tau(E)=\nu(E)=0$.

# 2. Three outer cosets

Let $V=\mathbb F_2^r$, $r\ge4$, and let $U$ be a codimension-two subspace. Put $Q=|U|=2^{r-2}$. Choose vectors $v,w$ whose projections form a basis of $V/U$. The three other cosets are

$$
A=v+U,\qquad B=w+U,\qquad C=v+w+U.
$$

For a point set $E\subseteq V\setminus\{0\}$ put

$$
D=E\cap U,\quad d_0=|D|,\quad
a=|E\cap A|,\quad b=|E\cap B|,\quad c=|E\cap C|,\quad
d=3Q-a-b-c.
$$

## 2.1. A full outer-coset partition

There is a linear map $L:U\to U$ for which both $L$ and $I+L$ are invertible. Indeed, $\dim U\ge2$ can be written as a sum of twos and threes: use only twos when even, and one three followed by twos when odd. On each two-dimensional or three-dimensional summand take multiplication by the residue of $t$ in the fields with defining polynomials $t^2+t+1$ and $t^3+t+1$, respectively. These polynomials have no roots in $\mathbb F_2$ and are irreducible in their indicated degrees. In each field the residues of $t$ and $1+t$ are nonzero, so their multiplication maps are invertible. Take the direct sum of the maps.

For each $u\in U$ form the triangle

$$
\{v+u,\ w+Lu,\ v+w+(I+L)u\}.
\tag{2}
$$

The vectors sum to zero. As $u$ varies, each of the three cosets is enumerated exactly once, by invertibility of the three maps. Thus (2) partitions $A\cup B\cup C$ into $Q$ triangles. This argument proves the rank-at-least-four spread instance needed below without the small-rank issue mentioned in Section 1.

## 2.2. A density criterion

**Theorem 1.** With the notation above,

$$
\tau(E)\le d_0+\min(a,b,c),\qquad
\nu(E)\ge Q-d.
\tag{3}
$$

Consequently $\tau(E)\le2\nu(E)$ whenever

$$
d_0+\min(a,b,c)\le 2(Q-d).
\tag{4}
$$

A sufficient numerical condition, independent of how the deficit is divided among the three cosets, is

$$
d_0+\frac{5d}{3}\le Q.
\tag{5}
$$

**Proof.** Delete the points of $D$ and all occupied points of a smallest outer coset. A triple of points in the other two nonzero cosets cannot sum to zero in $V/U$: three points in two nonzero labels have at least one label of odd multiplicity, and the resulting sum is nonzero. This gives the upper bound. Each of the $d$ missing outer points lies in a unique triangle of (2), and so destroys at most one triangle of that partition. This gives the lower bound on $\nu$. Condition (4) follows immediately. Finally,

$$
\min(a,b,c)\le\frac{a+b+c}{3}=Q-\frac d3,
$$

which converts (5) into (4). $\square$

Neither bound (3) by itself assumes Fano-freeness; in particular Theorem 1 gives a sufficient condition for the desired inequality in the Fano-free domain of [1].

## 2.3. Two full outer cosets

**Theorem 2.** Suppose $A\cup B\subseteq E$. Write $C'=E\cap C$. Then $E$ is Fano-free if and only if both

$$
D\text{ is triangle-free},\qquad (C'+C')\cap D=\varnothing
\tag{6}
$$

hold. In that case

$$
\tau(E)\le |D|+|C'|,\qquad
\nu(E)\ge\max(|D|,|C'|).
\tag{7}
$$

In particular $\tau(E)\le2\nu(E)$, without requiring the density condition (5).

**Proof of (6).** Suppose $D$ contains the three nonzero vectors of a two-dimensional subspace $R$ of $U$. For any $a_0\in A$, the span of $R$ and $a_0$ has all its nonzero points in $D\cup A\subseteq E$. Thus this would be a Fano restriction. Next, if $x\in D$ and $c_0,c_0+x\in C'$, choose any $a_0\in A$. The independent vectors $x,c_0,a_0$ span a three-dimensional subspace. Its nonzero points consist of $x$, the pair in $C'$, a pair in $A$, and a pair in $B$, all in $E$. This too is a Fano restriction.

Conversely, suppose all seven nonzero points of a three-dimensional subspace $W$ lie in $E$. The projection to the two-dimensional space $V/U$ has nontrivial kernel on $W$. If $\dim(W\cap U)\ge2$, its nonzero vectors contain a triangle in $D$. Otherwise $W\cap U=\{0,x\}$ for some $x\in D$, and the image of $W$ is all of $V/U$. Its two points in $C$ then differ by $x$ and both belong to $C'$. In either case (6) fails. $\square$

**Proof of (7).** Deletion of $D\cup C'$ gives the cover bound. In the full outer partition (2), each member of $C'$ lies in its own triangle, whose other two points are in the full cosets $A,B$. Hence $\nu(E)\ge |C'|$.

Independently, we can pack a triangle through each point of $D$. If $D$ is empty there is nothing to prove. Otherwise $D$ is a sum-free subset of $U$ by (6). For any $x_0\in D$, the sets $D$ and $x_0+D$ are disjoint, so $|D|\le Q/2$. Process the distinct points $x\in D$ in any order. The pairs $\{a_0,a_0+x\}$ as $a_0$ varies over $A$ partition $A$ into $Q/2$ pairs; the analogous pairs partition $B$. For this $x$ there are thus $Q$ disjoint candidate pairs in the two full cosets combined. Before processing $x$ at a step when $t<|D|$ triangles have been chosen, only $2t<Q$ outer points have been used. They block at most $2t$ of the $Q$ pairs. A surviving pair together with $x$ is a triangle disjoint from all previous triangles. The process therefore yields $|D|$ disjoint triangles. Taking the larger of the two packings proves (7). $\square$

## 2.4. Witnesses beyond critical number two and the old geometric cases

For every $r\ge5$, let $e_1,\ldots,e_{r-2}$ be a basis of $U$ and put

$$
\begin{split}
D&=\{e_1\},\\
C'&=\left\{v+w+z_2z_3e_1+
\sum_{i=2}^{r-2}z_i e_i: z_i\in\mathbb F_2\right\},\\
E&=A\cup B\cup C'\cup D .
\end{split}
\tag{8}
$$

The set $C'$ contains exactly one point from each pair in $C$ differing by $e_1$. Consequently (6) holds. Theorem 2 applies. The full $A,B$ span $V$, since their differences span $U$ and their quotient projections form a basis.

We verify the critical number precisely. If a codimension-two subspace $P$ is disjoint from $E$, its image in $V/U$ cannot contain the label of either $A$ or $B$. If its image is zero, $P=U$ and it contains $e_1$. Otherwise its image is the line generated by the label of $C$. The set $P\cap C$ would then be an affine subspace of $C$ of size $Q/2$. It would have to be exactly $C\setminus C'$. But relative to the origin $v+w$ this missing set is the graph with first coordinate $1+z_2z_3$. It is not affine: it contains $e_1,e_1+e_2,e_1+e_3$ but not their sum $e_1+e_2+e_3$. Thus no such $P$ exists. A hyperplane of $U$ avoiding $e_1$ is disjoint from $E$ and has codimension three in $V$. Hence $\chi(E)=3$.

In fact its triangle hypergraph is not tripartite, meaning that there is no assignment of three colors to the points so that every triangle gets all three colors. Suppose such a coloring exists and let $e_1$ have color 1. The $e_1$-pairs in $A$ and $B$, together with $e_1$, are triangles; all points of $A,B$ have colors 2 or 3, with opposite colors in each pair. For every $c_0\in C'$ and $a_0\in A$, the points $\{a_0,a_0+c_0,c_0\}$ form a triangle with $a_0+c_0\in B$. Thus $c_0$ has color 1 and the colors of $a_0$ and $a_0+c_0$ are opposite. Comparing this for two points $c_0,c_1\in C'$ gives equality of the colors of $a_0$ and $a_0+c_0+c_1$ for every $a_0\in A$. The differences $c_0+c_1$ span $U$: the graph defining $C'$ contains, relative to $v+w$, the points $0,e_2,e_3,e_1+e_2+e_3$ and the remaining $e_i$ for $i\ge4$. The coloring of $A$ must therefore be constant, contradicting the opposite colors in each $e_1$-pair.

For completeness, use the elementary size bounds for simple graphic and cographic matroids of rank $r$:

$$
|E|\le\binom{r+1}{2}\quad\text{(graphic)},\qquad
|E|\le3r\quad\text{(cographic)}.
\tag{9}
$$

The first follows by representing the matroid by a simple graph and summing the complete-graph bound over its nontrivial components. For the second, a graph representing the dual of a simple cographic matroid has no bridge or two-edge bond (they would give a loop or a parallel pair of the cographic matroid). In the graph after removal of graph loops, every nontrivial component therefore has minimum degree at least three. If it has $m$ edges, $n$ vertices and $k$ components, including isolated vertices if any, the nontrivial components give $m\le 3(m-n+k)$ after summing $2m_i\ge3n_i$; isolated vertices contribute zero. Graph loops each add one to the cographic rank and one to the size, preserving the stated inequality. This proves (9).

The size in (8) is $5Q/2+1=5\cdot 2^{r-3}+1$, exceeding both bounds in (9) for every $r\ge5$ (at rank five it is $21>15$, and doubling the exponential term preserves the strict inequalities). Thus these are neither graphic nor cographic. Their cardinality is odd, so they cannot be inverse images of point sets under a quotient with nonzero binary kernel, which would have even cardinality. They are therefore not positive-dimensional full binary fibre lifts either. This is an unbounded family in the new regime of Theorem 2, not a classification of all critical-number-three geometries.

# 3. Nonsingular quadratic geometries

Let $V=\mathbb F_2^{2s}$, $s\ge1$, and let $q:V\to\mathbb F_2$ be a quadratic form. Thus $q(0)=0$ and its polar form

$$
B(x,y)=q(x+y)+q(x)+q(y)
$$

is bilinear and alternating. We assume that $B$ is nonsingular: for nonzero $x$, $B(x,y)=1$ for some $y$. Write

$$
E(q)=\{x\in V:q(x)=1\},\qquad m=|E(q)|.
$$

The restriction of $q$ to a three-dimensional linear subspace is a polynomial of degree at most two in three binary coordinates. Each of its monomials has zero sum modulo two over the eight coordinate vectors. Therefore the number of its ones is even, and cannot be seven (the origin has value zero). In particular $E(q)$ is Fano-free.

We distinguish the two usual binary planes $H$ and $A_2$, whose quadratic forms in coordinates $(x,y)$ are

$$
H(x,y)=xy,\qquad A_2(x,y)=x+y+xy .
\tag{10}
$$

The second plane is anisotropic: its three nonzero vectors all have value one. We use $A_2$ rather than $A$ here to distinguish a quadratic plane from the coset $A$ of Section 2.

**Theorem 3.** The conjectured inequality $\tau(E(q))\le2\nu(E(q))$ holds for every nonsingular $q$ as above. More precisely:

- If $q$ is isometric to an orthogonal sum $A_2^s$ of $s$ anisotropic planes, $E(q)$ has a perfect partition into triangles. Hence $\tau(E(q))\le(3/2)\nu(E(q))$.
- For the other type, isometric to $H\perp A_2^{s-1}$, when $s\ge3$ there is a triangle packing leaving at most $m/7$ points. Hence $\tau(E(q))\le(7/4)\nu(E(q))$.
- The other type in dimensions two and four is handled directly.

The form type describes all nonsingular binary forms, not a subclass of a single Arf invariant.

## 3.1. Elementary form reduction

Split off a plane with basis $e,f$ satisfying $B(e,f)=1$ and take its orthogonal complement, on which the polar form remains nonsingular. Each plane is isometric to $H$ or $A_2$. If both basis vectors have value one, so does their sum, and the plane is $A_2$. If just one of the basis vectors has value one, replacing that vector by their sum gives a basis of two vectors of value zero, and if both already have value zero it is $H$. Induction gives a decomposition into binary planes.

Two hyperbolic planes together are isometric to two anisotropic planes. For an explicit basis check, label the vectors of $\mathbb F_2^4$ by four binary bits, with the first coordinate the least significant bit. In $H\perp H$, the vector pairs $(3,13)$ and $(7,11)$ consist of vectors of value one, have polar form one within each pair, and every cross-pair polar value is zero. Their block-diagonal polar matrix is nonsingular, so the four vectors are a basis exhibiting $A_2\perp A_2$. The change is reversible. Replacing pairs of hyperbolic planes yields precisely the two forms in Theorem 3. They are distinct: the signed sum $\sum_x(-1)^{q(x)}$ is $2$ for $H$ and $-2$ for $A_2$, and multiplies under orthogonal sums. In particular the cardinality of $E(q)$ is one of

$$
m=\frac{4^s-2^s}{2},\quad \frac{4^s+2^s}{2}
\tag{11}
$$

according to that signed sum. The type $A_2^s$ has Arf invariant congruent to $s$ modulo two in the customary convention; we will only use the explicit plane description.

## 3.2. The type with a perfect partition

On each $A_2$ take the linear automorphism $g_0$ cycling the three nonzero vectors. For example, in an anisotropic basis $e,f$ take $g_0(e)=f$, $g_0(f)=e+f$. It preserves $A_2$ and satisfies $I+g_0+g_0^2=0$. On $A_2^s$ let $g$ act as $g_0$ in each factor. It is an isometry of order three with no nonzero fixed vector. Every orbit on $E(q)$ thus consists of three distinct nonzero vectors $x,gx,g^2x$ with sum zero. These orbits partition $E(q)$ into triangles, proving $\nu(E(q))=m/3$. In view of (1), $\tau(E(q))\le m/2=(3/2)\nu(E(q))$.

## 3.3. The other type in dimensions at least six

We construct packings simultaneously in the two nonzero level sets

$$
E_i(q)=\{x\ne0:q(x)=i\},\qquad
m_i=|E_i(q)|,\qquad i\in\{0,1\}.
$$

The base $H^3$, on six bits, is isometric to $H\perp A_2^2$ by Section 3.1. Give a binary vector the integer label with the first coordinate the least significant bit. Thus, for the seed, $q(x)=x_0x_1+x_2x_3+x_4x_5$ in binary coordinates, and vector addition is bitwise exclusive-or of the integer labels. The following explicit disjoint triangle lists are used.

For the zero level, excluding the zero vector, take

$$
\begin{gathered}
(5,33,36),\ (15,21,26),\ (6,32,38),\ (1,60,61),\\
(4,51,55),\ (2,40,42),\ (8,16,24),\ (18,41,59),\\
(17,47,62),\ (9,22,31).
\end{gathered}
$$

For the one level take

$$
\begin{gathered}
(12,23,27),\ (28,45,49),\ (7,50,53),\ (19,35,48),\\
(11,39,44),\ (14,54,56),\ (3,29,30),\ (13,52,57).
\end{gathered}
$$

Each triple has exclusive-or zero, its three vectors are distinct, and each has the required quadratic value. All entries are pairwise distinct within each list. The nonzero zero level has size $35$ and the one level size $28$, either by counting directly or by (11). The leftover sets are $\{10,20,25,34,37\}$ and $\{43,46,58,63\}$, respectively. We record their sizes as $\ell_0=5=m_0/7$ and $\ell_1=4=m_1/7$. These finite identities are also checked by the supplied verifier.

Suppose the two nonzero level sets of a quadratic space $W$ have such packings, leaving $\ell_0,\ell_1$ points. Extend it by an orthogonal anisotropic plane $A_2$ with three nonzero vectors $\alpha,\beta,\gamma$ (sum zero). The nonzero one level in the extension is the disjoint union

$$
(E_1(q)\times\{0\})\ \dot\cup\
(E_0(q)\times\{\alpha,\beta,\gamma\})\ \dot\cup\
(\{0\}\times\{\alpha,\beta,\gamma\}),
$$

while the nonzero zero level is

$$
(E_0(q)\times\{0\})\ \dot\cup\
(E_1(q)\times\{\alpha,\beta,\gamma\}).
$$

Copy each old triangle into its own level with second coordinate zero. For any old triangle $\{x,y,z\}$, its product with the nonzero vectors of $A_2$ can be partitioned into three triangles

$$
\begin{split}
&\{(x,\alpha),(y,\beta),(z,\gamma)\},\\
&\{(x,\beta),(y,\gamma),(z,\alpha)\},\\
&\{(x,\gamma),(y,\alpha),(z,\beta)\}.
\end{split}
$$

They are distinct, disjoint, and sum to zero because both coordinate triples sum to zero. These new triangles belong to the opposite level. Finally the three points over the zero vector of $W$ form a triangle entirely in the one level. This is a genuine construction of both new packings, with exact recurrences

$$
\begin{array}{lll}
m_0'=m_0+3m_1,&\qquad&\ell_0'=\ell_0+3\ell_1,\\
m_1'=m_1+3m_0+3,&&\ell_1'=\ell_1+3\ell_0.
\end{array}
\tag{12}
$$

The invariant $\ell_i\le m_i/7$ is preserved by these recurrences. Starting from $H^3$ we obtain the desired packings in every $H^3\perp A_2^{s-3}$, $s\ge3$. These forms are isometric to $H\perp A_2^{s-1}$ by Section 3.1. Thus, on the one level, for this second form type,

$$
\nu(E(q))\ge\frac{m-\ell_1}{3}\ge\frac{2m}{7}.
$$

Together with (1) this gives $\tau(E(q))\le(7/4)\nu(E(q))$. In particular the bound is strict in factor compared with two whenever $\nu(E(q))>0$.

## 3.4. Small remaining dimensions

For $s=1$ the other type is $H$, whose one level consists of a single point. It has no triangle, so $\tau=\nu=0$.

For $s=2$ the other type is $H\perp A_2$. Label vectors by four bits as in Section 3.1, with the first two bits the $H$ coordinates, and set $q(x)=x_0x_1+x_2+x_3+x_2x_3$. Its one level is

$$
\{3,4,5,6,8,9,10,12,13,14\}.
$$

It has two disjoint triangles $(3,5,6)$ and $(4,8,12)$, and deleting the four points $\{3,4,8,12\}$ leaves the triangle-free set $\{5,6,9,10,13,14\}$. To see the latter, the six remaining points have first two bits either $01$ or $10$. The sum of these two bits equals one for each remaining point, so that set is triangle-free. Hence $\tau\le4\le2\nu$. This completes the proof of Theorem 3. $\square$

# 4. Arbitrary deletions of quadratic point sets

The constructive bound yields another regime.

**Theorem 4.** Suppose $E(q)$ admits a triangle packing leaving $\ell$ of its $m$ points. Delete an arbitrary subset $S\subseteq E(q)$ of size $d$, and put $E'=E(q)\setminus S$. If

$$
9d\le m-4\ell,
\tag{13}
$$

then $\tau(E')\le2\nu(E')$. In particular:

- for the type $A_2^s$, any $d\le m/9$ suffices;
- for the other type $H\perp A_2^{s-1}$ with $s\ge3$, any $d\le m/21$ suffices.

**Proof.** Each deleted point destroys at most one triangle of the packing, so

$$
\nu(E')\ge(m-\ell)/3-d.
$$

By (1), $\tau(E')\le(m-d)/2$. The inequality $(m-d)/2\le2((m-\ell)/3-d)$ is exactly (13). In the type with a perfect partition take $\ell=0$. For the other type constructed above $\ell\le m/7$, and hence $m-4\ell\ge3m/7$. The two fractions follow. $\square$

The condition is on the number of points deleted with no restriction on their arrangement. Fano-freeness is inherited upon deletion. We do not assert that arbitrary such deletions must preserve the critical number. The following observations exhibit genuinely high-critical-number examples in both full and punctured families.

# 5. Scope of the quadratic examples

For $s\ge2$, $E(q)$ spans $V$. In fact if a nonzero functional vanished on $E(q)$, $q$ would vanish on the complementary affine hyperplane $a+P$, with $P$ its kernel and $a\notin P$. Since $q(a)=0$, the identity $q(a+y)=q(y)+B(a,y)$ for $y\in P$ would give $q(y)=B(a,y)$ on $P$. Thus $B$ would vanish on pairs in $P$. A subspace on which a nonsingular alternating form vanishes has dimension at most half the ambient dimension: it lies inside its own orthogonal complement, whose dimension is $2s-\dim P$. This contradicts $\dim P=2s-1>s$.

Likewise any linear subspace disjoint from $E(q)$ is totally singular for $q$ and hence totally isotropic for $B$. Its dimension is at most $s$, so

$$
\chi(E(q))\ge s.
\tag{14}
$$

For $s\ge3$ the one level therefore has critical number at least three. Its size (11) exceeds both bounds (9) of rank $2s$: the smaller size at $s=3$ is $28>21$, and it grows by more than a factor of three per increase of $s$, while the polynomial rank bounds grow by less than a factor of two. The same inequalities hold after deleting a single point. Full binary fibre lifts with nonzero kernel have a nonzero translation period. A period $t$ of $E(q)$ would give $q(x+t)=q(x)$ for every $x\in V$, and thus $q(t)+B(x,t)=0$ for every $x$. Taking $x=0$ and using nonsingularity gives $t=0$. Hence $E(q)$ itself is not a nontrivial full fibre lift.

These full examples are also nontripartite. Any nonsingular form in dimension $2s$, $s\ge3$, has $H\perp A_2$ as an orthogonal summand: for the second type this is immediate, and for the first type replace two anisotropic planes by two hyperbolic planes and retain one anisotropic plane. In the $H\perp A_2$ summand the four integer-labeled points $3,5,9,13$ all have value one and all six pairwise sums also have value one (checked directly from (10)). Hence every two are in a common triangle of $E(q)$, needing different colors. No three-color rainbow triangle coloring is possible.

There are likewise punctured examples with unbounded critical number and without a full-lift explanation. For every $s\ge3$, delete exactly one point from $E(q)$. Both deletion fractions of Theorem 4 allow this (the smaller $m$ for $s=3$ is $28$). To check that the punctured set still spans $V$, note that restriction of $q$ to any affine hyperplane has degree at most two in its $2s-1\ge5$ free binary variables. Its number of ones is even, by summing its monomials modulo two. If the punctured set were in a linear hyperplane, there would have been at most one point of $E(q)$ in the complementary affine hyperplane, and thus none, contrary to the spanning assertion for $E(q)$.

If a linear subspace of dimension greater than $s$ were disjoint from the punctured set, restriction of $q$ to it would again have degree at most two on at least three variables, and hence an even number of ones. That number would be at most one, so would be zero. This contradicts the isotropic dimension bound. Thus the punctured set still has critical number at least $s$. The cardinalities in (11) are even for $s\ge2$, so deleting one leaves odd cardinality, ruling out any positive-dimensional full binary fibre lift. These examples are outside the old critical-number-at-most-two result and the graphic/cographic size ranges. No claim is made that *every* Fano-free geometry of critical number three or larger belongs to either regime of this note.

# 6. Checkable certificates and scope

The proofs of Theorems 1--4 are mathematical arguments for all indicated parameters. The only fixed-dimension triangle lists used in the induction are displayed explicitly. The accompanying standard-library Python verifier checks those seeds, the small-dimensional cases and form basis change, the concrete coset witnesses and full partitions in several ranks, actual anisotropic-extension packings through rank twelve, and the integer recurrence and deletion margins through larger illustrative ranks. The verifier is not a finite search offered as a proof of the unrestricted conjecture. Its complete output is included in the accompanying verification text.

In particular, Theorem 1 gives a sufficient condition, Theorem 2 solves the two-full-coset case, Theorem 3 establishes both quadratic types, and Theorem 4 establishes a deletion neighborhood. We have not proved a stronger universal bound in [1], solved the entire critical-number-three case, or resolved Conjecture 1.2 outside the stated regimes.

This is AI-assisted exploratory mathematics, independently checked within the research team. Separate final source audits precede public release. The code uses exact integer arithmetic. Internal review and public availability are not external peer review or formal journal publication.

# References

[1] K. Nomoto and J. van der Pol, "Tuza's Conjecture for Binary Geometries," *SIAM Journal on Discrete Mathematics* 38(2) (2024), 1676--1685. DOI: [10.1137/22M1511229](https://doi.org/10.1137/22M1511229). [Author full text](https://epubs.siam.org/eprint/4CCHVG53FK4KHYYHTEUN/full); [preprint](https://arxiv.org/abs/2112.06385). Conjecture 1.2, Theorems 1.3--1.4, Section 4 (especially Lemma 4.4 and Proposition 4.7).

[2] M. Bonamy, F. Kardoš, T. Kelly, P. Nelson and L. Postle, "The structure of binary matroids with no induced claw or Fano plane restriction," *Advances in Combinatorics* (2019), article 1, 17 pp. DOI: [10.19086/aic.10256](https://doi.org/10.19086/aic.10256). [arXiv:1806.04188v4](https://arxiv.org/abs/1806.04188v4). In particular the example class of geometries meeting every plane evenly and its high-critical-number context.

[3] R. Aharoni and S. Zerbib, "A generalization of Tuza's conjecture," *Journal of Graph Theory* 94 (2020), 445--462. DOI: [10.1002/jgt.22533](https://doi.org/10.1002/jgt.22533). The related tent-free question is distinct from the simple binary geometry conjecture.

[4] V. Guruswami and S. Sandeep, "Approximate Hypergraph Vertex Cover and Generalized Tuza’s Conjecture," *SIAM Journal on Discrete Mathematics* 39(2) (2025), 1312--1334. [arXiv:2008.07344](https://arxiv.org/abs/2008.07344); journal version DOI: [10.1137/23M1570351](https://doi.org/10.1137/23M1570351). Its arbitrary hypergraph counterexamples are not asserted here to be binary geometries.

[5] "Linear fibre lifts of finite geometric hypergraphs and eventual binary Tuza inequalities," public manuscript status dated 2026-12-29, [pinned source](https://github.com/blakestone-x/math/blob/64b234dcc6b82be78bce4a0aa8d92278690e7d4e/Combinatorics/Kelvin-Geometric-Fibre-Lifts-Eventual-Tuza-20261229/manuscript.tex). Cited solely for publicly stated full-lift scope, not for a proof or external validation.

# Appendix: exact verifier

The following code is supplied verbatim in the standalone verifier.

```python
#!/usr/bin/env python3
"""Exact finite checks for the constructive parts of the note."""
from itertools import combinations
from math import comb


def span(xs):
    s = {0}
    for x in xs:
        s |= {x ^ y for y in s}
    return s


def check_pack(target, triples):
    seen = set()
    for a, b, c in triples:
        t = {a, b, c}
        assert len(t) == 3 and a ^ b ^ c == 0
        assert t <= target and not t & seen
        seen |= t
    return target - seen


def hyperbolic(x, s):
    return sum((x >> (2*i) & 1)*(x >> (2*i+1) & 1)
               for i in range(s)) % 2


def aniso(x):
    assert 0 <= x < 4
    return int(x != 0)


def L(x, n):
    # Quotient fields by t^2+t+1, t^3+t+1; multiply by t.
    sizes = ([3] if n % 2 else []) + [2]*(n//2 - (n % 2))
    y = 0
    shift = 0
    for k in sizes:
        v = (x >> shift) & ((1 << k)-1)
        w = v << 1
        if w >> k:
            w ^= (1 << k) | 3
        y |= w << shift
        shift += k
    assert shift == n
    return y


def full_outer(n):
    Q = 1 << n
    A = set(range(Q, 2*Q))
    B = set(range(2*Q, 3*Q))
    C = set(range(3*Q, 4*Q))
    triples = [(Q+u, 2*Q+L(u, n), 3*Q+(u ^ L(u, n)))
               for u in range(Q)]
    assert not check_pack(A | B | C, triples)
    return A, B, C, triples


for r in range(4, 10):
    A, B, C, T = full_outer(r-2)
    print("BB partition", r, len(T))

for r in range(5, 9):
    n = r-2
    Q = 1 << n
    A, B, C, T = full_outer(n)
    D = {1}
    C1 = {3*Q+z+((z >> 1 & 1)*(z >> 2 & 1))
          for z in range(0, Q, 2)}
    E = A | B | C1 | D
    assert len(C1) == Q//2
    assert not any(c ^ 1 in C1 for c in C1)
    assert len(span(E)) == 4*Q
    assert len(span([c ^ next(iter(C1)) for c in C1])) == Q
    missing = C - C1
    assert len(span([c ^ next(iter(missing)) for c in missing])) == Q
    assert len(T) == Q
    pack = [t for t in T if set(t) <= E]
    assert len(pack) == len(C1)
    check_pack(E, pack)
    assert all(not (a ^ b in A | B) for a, b in combinations(A | B, 2))
    assert len(E) == 5*Q//2+1 > max(3*r, comb(r+1, 2))
    assert len(E) % 2
    print("two-full witness", r, len(E), len(pack), len(C1)+1)

# Directly enumerate all rank-3 subspaces and codimension-2
# subspaces for the smallest witness, independently of the lemma.
r = 5
Q = 1 << (r-2)
A, B, C, _ = full_outer(r-2)
C1 = {3*Q+z+((z >> 1 & 1)*(z >> 2 & 1))
      for z in range(0, Q, 2)}
E = A | B | C1 | {1}
spaces = {frozenset(span(t)-{0}) for t in
          combinations(range(1, 1 << r), 3) if len(span(t)) == 8}
assert all(S & E and not S <= E for S in spaces)
print("rank-5 subspaces: no F7 and no disjoint codim-2", len(spaces))

# Hyperbolic square equals anisotropic square.
basis = [3, 13, 7, 11]
assert len(span(basis)) == 16
for mask in range(16):
    x = 0
    for i, b in enumerate(basis):
        if mask >> i & 1:
            x ^= b
    assert hyperbolic(x, 2) == (aniso(mask & 3) ^ aniso(mask >> 2))
print("H^2 = A^2 basis map: all 16 vectors")

# The exceptional 4-dimensional H+A geometry.
q = lambda x: hyperbolic(x & 3, 1) ^ aniso(x >> 2)
E = {x for x in range(16) if q(x)}
assert len(E) == 10
check_pack(E, [(3, 5, 6), (4, 8, 12)])
cover = {3, 4, 8, 12}
assert not any(a ^ b in E-cover for a, b in combinations(E-cover, 2))
assert all(q(x) for x in [3, 5, 9, 13])
assert all(q(a ^ b) for a, b in combinations([3, 5, 9, 13], 2))
print("H+A: size 10, packing 2, cover 4, four pairwise co-triangular points")

# Six-dimensional hyperbolic-cube seed.
packs = [
    [(5,33,36),(15,21,26),(6,32,38),(1,60,61),(4,51,55),
     (2,40,42),(8,16,24),(18,41,59),(17,47,62),(9,22,31)],
    [(12,23,27),(28,45,49),(7,50,53),(19,35,48),
     (11,39,44),(14,54,56),(3,29,30),(13,52,57)]
]
q_seed = lambda x: hyperbolic(x, 3)
q = q_seed
lefts = [{10,20,25,34,37}, {43,46,58,63}]
for i in (0, 1):
    E = {x for x in range(1, 64) if q(x) == i}
    rem = check_pack(E, packs[i])
    assert rem == lefts[i] and 7*len(rem) == len(E)
    print("H^3 seed", i, len(E), len(packs[i]), sorted(rem))

for s in range(3, 7):
    targets = [{x for x in range(1, 4**s) if q(x) == i}
               for i in (0, 1)]
    remainders = [check_pack(targets[i], packs[i]) for i in (0, 1)]
    assert all(7*len(remainders[i]) <= len(targets[i]) for i in (0, 1))
    m, ell = len(targets[1]), len(remainders[1])
    d = (m-4*ell)//9
    assert d >= m//21
    assert 2*m <= 7*len(packs[1])
    assert 3*(m-d) <= 4*(m-ell)-12*d
    print("anisotropic extensions", s, len(targets[0]), m,
          len(remainders[0]), ell, d)
    if s == 6:
        break
    shift = 2*s
    extended = [[tuple(t) for t in p] for p in packs]
    for i in (0, 1):
        for t in packs[i]:
            for j in range(3):
                extended[1-i].append(tuple(x | ((1+(j+k)%3) << shift)
                                         for k, x in enumerate(t)))
    extended[1].append(tuple(j << shift for j in (1, 2, 3)))
    old = q
    q = lambda x, old=old, shift=shift: (
        old(x & ((1 << shift)-1)) ^ aniso(x >> shift))
    packs = extended

# The exact recurrence and deletion margins at larger ranks;
# no claim that a finite check proves the unbounded statements.
m0, m1, ell0, ell1 = 35, 28, 5, 4
for s in range(3, 51):
    assert m0+m1 == 4**s-1
    assert 7*ell0 <= m0 and 7*ell1 <= m1
    assert m1-4*ell1 >= 3*m1//7
    d = m1//21
    assert 9*d <= m1-4*ell1
    m0, m1 = m0+3*m1, m1+3*m0+3
    ell0, ell1 = ell0+3*ell1, ell1+3*ell0
print("integer recurrence: s=3..50")
print("PASS")
```
