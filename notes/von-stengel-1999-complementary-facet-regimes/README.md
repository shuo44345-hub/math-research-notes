# Two structural regimes of von Stengel's complementary-facet conjecture

**Status:** research note; internally independently checked; not external peer review.  
**Question:** von Stengel (1999), the single-polytope question in Section 1 of [1]; Bremner and Klee, Conjecture 4.10 in [2]; Leroux and Rademacher, Conjecture 1 in [3].

## Abstract

Let a simplicial $d$-polytope have exactly $2d$ vertices. Von Stengel conjectured that it has at most $2^{d-1}$ unordered pairs of disjoint facets. We establish this bound in two regimes. First, the graph of missing edges of the simplicial polytope may have a matching of size at least $d-5$. This includes every nonneighborly six-dimensional example and follows from an explicit reduction to lower-dimensional pairs of face figures and the known small bimatrix-game bounds. Second, in a normalized simple polar, a weighted scaled-orthogonality condition on its matrix of facet inequalities suffices. The latter includes simplicial prismatoids that are affine or projective equivalents of hulls of two regular simplices in parallel hyperplanes, with arbitrary relative scale and rotation. We give nontrivial families in unbounded dimensions, and a rational six-dimensional example satisfying the second regime but not the first. No general solution in dimension $d\ge6$ is claimed.

## 1. Scope, conventions and earlier results

Write $e(P)$ for the number of **unordered** pairs of estranged facets of a simplicial $d$-polytope $P$ on exactly $2d$ vertices, where estranged means that their vertex sets are disjoint. A facet has $d$ vertices, so such a pair partitions the entire vertex set. If $Q$ is a simple polar of $P$, the pair corresponds to two vertices of $Q$ such that the active facet labels at those two vertices partition all $2d$ labels. We call these *complementary vertices* and count ordered pairs unless explicitly specified. The number of ordered complementary pairs in $Q$ equals $2e(P)$. A cube has $2^d$ ordered pairs, hence its polar cross-polytope has $2^{d-1}$ unordered pairs.

The original question [1, p. 557] uses the ordered convention. The distinct question in that same article about two differently labeled simple polytopes, and the associated maximal number of Nash equilibria, cannot be substituted for the single-polytope conjecture. The latter is stated in unordered inner-diagonal form in [2, p. 4, Conjecture 4.10] and estranged-facet form in [3, p. 4, Conjecture 1]. The first reference establishes a counterexample to the two-polytope bound from dimension six, not to this single-polytope bound; the Gaussian expected count in [3, Theorem 3] is also not a deterministic upper bound.

We debit **all dimensions $d\le5$**, including a direct consequence of newer work. Bremner and Klee report the bound and uniqueness of the cube for $d\le4$ [2, p. 4]. In [1, Proposition 2.1, pp. 560--561], any pair of simple $r$-polytopes with $2r$ identically labeled facets and at least one complementary vertex pair is transformed into the two best-response polytopes of a nondegenerate $r\times r$ bimatrix game; the chosen ordered pair represents the artificial zero-zero solution, and all the other complementary pairs are exactly its Nash equilibria. The simple polytopes have precisely $r$ independent active inequalities at each vertex, which is the nondegeneracy criterion used there. Applying this to two copies of the *same* labeled polytope is allowed. Ickstadt, Theobald and von Stengel [4, Theorem 5] prove at most 31 genuine Nash equilibria for nondegenerate $5\times5$ games. Thus an identical pair of simple five-polytopes has at most 32 ordered complementary pairs and the single-polytope bound in dimension five follows. The 2025 theorem in [3] predates this published small-game conclusion. We do not present the dimension-five deduction as a new resolution.

Here and below both the polytopes and their faces are convex, full-dimensional in their respective affine spaces. Face figures and polar duals are used in their standard combinatorial sense [5]. The graph of missing edges of $P$ has vertex set $V(P)$ and edge $vw$ precisely when $vw$ is not an edge of $P$.

## 2. A matching of missing edges

**Theorem 1.** If the graph of missing edges of a simplicial $d$-polytope on $2d$ vertices has a matching of size at least $d-5$, then
$$
e(P)\le 2^{d-1}.
$$

**Proof.** Choose $t$ vertex-disjoint missing edges, where $r=d-t\le5$. Every ordered estranged pair $(F,G)$ splits the endpoints of each missing edge: no simplex facet can contain both endpoints. Fix one of the at most $2^t$ choices of these splits, and denote by $A\subseteq F$ and $B\subseteq G$ the chosen sets of $t$ labels. If the selected $A$ or $B$ is not a face, there are no such pairs. If $r=0$, there is at most one completion. We therefore assume $1\le r\le5$ and that both sets are faces. If $t=0$, the following face figures are understood to be $P$ itself.

The link of the simplex face $A$ is the boundary complex of a simplicial $r$-dimensional face figure of $P$: a facet $F$ containing $A$ corresponds to the link facet $F\setminus A$, and analogously for $B$. No label of $B$ can occur in the link of $A$, because it is the endpoint of a missing edge whose other endpoint lies in $A$. The symmetric assertion holds for the other link. Thus both link vertex sets are subsets of the same $2r$ unmatched labels. The completions are exactly the pairs of link facets whose two label sets are complementary in these $2r$ labels. In particular each facet of one link has at most one partner.

For $r=1,2,3$, the upper bound theorem for convex polytopes, or the usual low-dimensional face counts, bounds the number of facets of either link by $2,4,8$ respectively. More generally the upper bound theorem bounds the number of vertices of a simple dual by the number of facets of the cyclic polytope on the same number of vertices [5, 6]. In dimension four, if a link has at most seven vertices, its facet count is at most 14; in dimension five, if it has at most nine vertices, its facet count is at most 30. In all these cases the number of ordered completions is at most $2^r$.

The remaining case is $r=4$ or 5 with both links using all $2r$ labels. Polarize each link to obtain a pair of simple $r$-polytopes with precisely $2r$ labeled facets. If there is a complementary pair, von Stengel's Proposition 2.1 in [1] gives a nondegenerate $r\times r$ game with one fewer genuine equilibrium than the number of ordered complementary pairs. The established bound of $2^r-1$ genuine equilibria for $r=4$ (see [1, pp. 558, 567] and [4, introduction]) and $r=5$ ([4, Theorem 5]) bounds the ordered completions by $2^r$. If there is no pair the same bound is immediate.

Consequently each of the $2^t$ splits contributes at most $2^r$ ordered pairs. Their sum is at most $2^d$, proving the claimed unordered bound. $\square$

The statement concerns arbitrarily high dimensions, not just a check of small polytopes. It gives the first residual dimension six whenever the simplicial polytope is not 2-neighborly (the latter means that every pair of vertices is an edge): take a single missing edge. It does not resolve the general 2-neighborly case.

### 2.1. An indecomposable almost-extremal construction

For $d\ge4$ put $m=d-1$, choose $\epsilon=1/(2m)$, and set
$$
w=\frac{1+\epsilon}{m}(1,\ldots,1)\in\mathbb R^m.
$$
In $\mathbb R^m\times\mathbb R$ take the $2m$ base points $(\pm e_i,0)$, $1\le i\le m$, and two apices $u=(w,1)$ and $v=(w,-1)$. Let $P_d$ be their convex hull. All are genuine vertices, since $w_i<1$ and $\pm e_i$ are the respective unique base-coordinate extrema, while the apices are the unique extrema in the last coordinate. The hull is full-dimensional.

The base cross-polytope has a facet $B_\sigma$ for each sign vector $\sigma\in\{-1,1\}^m$, given by $\sigma\cdot x=1$, with vertices $(\sigma_i e_i,0)$. Let $A=B_{(1,\ldots,1)}$. The point $w$ is beyond $A$ and strictly beneath every other base facet. For every $B_\sigma\ne A$, attaching either apex gives a simplex facet: its supporting functional is
$$
(x,z)\longmapsto \sigma\cdot x\; \pm (1-\sigma\cdot w)z.
$$
The sign is chosen for the indicated apex, and the other apex is strictly below the supporting value 1.

There are also $m$ facets consisting of the two apices and all but one of the positive base vertices. For the facet omitting $+e_i$, the supporting functional is independent of $z$, with coefficient 1 at all coordinates except $i$, where its coefficient is $1-m\epsilon/(1+\epsilon)\in(-1,1)$. It has value 1 on $w$ and on precisely the listed base vertices.

These are all the facets. A facet entirely in the base hyperplane would have the two apices on opposite sides of its supporting hyperplane. A facet with just one apex exposes a base face of dimension at least $m-1$, hence a base facet; the outside facet $A$ cannot occur by the sign of $1-\sigma\cdot w$. A facet with both apices has zero coefficient at $z$ and exposes a base face of dimension at least $m-2$. A full base facet is impossible because no base facet has its supporting value at $w$. The exposed ridge must have all positive base signs, since otherwise a supporting normal scaled to value 1 on that ridge has some coordinate $-1$ and all others at most 1, giving value strictly less than 1 at $w$. The missing coordinate is then forced to have the coefficient displayed above. Thus $P_d$ is simplicial.

None of the opposite pairs of base vertices is an edge, so the missing-edge matching has size $m=d-1$. The two-apex facets have no complementary facet, since an entirely base facet does not exist. A one-apex facet $B_\sigma\cup\{u\}$ has complement $B_{-\sigma}\cup\{v\}$ precisely if $B_\sigma$ and $B_{-\sigma}$ both differ from $A$. Therefore
$$
e(P_d)=2^{d-1}-2.
$$

This is not simply a suspension of a smaller example. In the boundary complex, each opposite base pair, the set of all positive base vertices, and each triple $\{u,v,-e_i\}$ are minimal nonfaces, as follows from the facet list above. A minimal nonface is a set that is not a face but all its proper subsets are faces. These minimal nonfaces connect all vertex labels in their incidence hypergraph. In a nontrivial join on disjoint vertex sets, every minimal nonface belongs wholly to one factor, so the boundary of $P_d$ cannot be a nontrivial join. Equivalently its simple polar is not a nontrivial Cartesian product. Its two apices are adjacent to all vertices, also showing that the construction is not the cross-polytope.

## 3. A weighted scaled-orthogonality condition

In the simple polar $Q$, if there is no complementary pair there is nothing to prove. Otherwise choose one pair as anchors. The $d$ affine slack coordinates for the facets at the first anchor are independent; they give an affine coordinate system, with the first anchor at $0$ and all coordinates nonnegative. At the second anchor every such coordinate is strictly positive; rescale each so that the second anchor becomes $\mathbf 1$. The remaining $d$ facets have strictly positive slack at $0$, so rescale each corresponding inequality to obtain
$$
Q(M)=\{x\in\mathbb R^d:x\ge0,\ Mx\le\mathbf 1\},
\qquad M\mathbf 1=\mathbf 1.
$$
Here vector inequalities are coordinatewise and $M$ is invertible since the remaining $d$ active normals at $\mathbf 1$ are independent. This is an affine change of coordinates, not a change in the combinatorial problem.

**Theorem 2.** Suppose a simple $d$-polytope with $2d$ facets has a normalization $Q(M)$ as above for which there exist positive diagonal matrices $D,E$ and a positive real $\lambda$ such that, writing $e=E\mathbf1$,
$$
\mathbf1^\top D\mathbf1=\mathbf1^\top E\mathbf1=s,
\qquad M^\top D M=\lambda E+(1-\lambda)ee^\top/s.
\tag{1}
$$
Then it has at most $2^d$ ordered complementary vertex pairs. Its simplicial polar thus satisfies the conjectured bound.

**Proof.** Multiplication of (1) on the right by $\mathbf1$, using $M\mathbf1=\mathbf1$ and $e^\top\mathbf1=s$, gives $M^\top D\mathbf1=e$. In particular all $x\in Q(M)$ satisfy $0\le e^\top x\le s$.

Let $(x,y)$ be an ordered complementary pair. At each of the $d$ lower inequalities $x_i\ge0$, exactly one of the two vertices is active, so the supports $I=\{i:x_i>0\}$ and $I^c=\{i:y_i>0\}$ are disjoint and complementary. Likewise, at each upper inequality exactly one of $(Mx)_j,(My)_j$ equals 1 and the other is strictly less than 1. Consequently
$$
(Mx)_j(My)_j=(Mx)_j+(My)_j-1.
$$
Set $p=e^\top x$ and $q=e^\top y$. On summing this identity with weights $D_{jj}$, and evaluating the same scalar product by (1) and the disjoint coordinate supports, we obtain
$$
p+q-s=x^\top M^\top DM y=(1-\lambda)pq/s.
$$
It follows that
$$
q=\frac{s-p}{1+(\lambda-1)p/s}.
\tag{2}
$$
The denominator is at least $\min(1,\lambda)>0$ for $p\in[0,s]$, and the derivative of (2) is $-\lambda/(1+(\lambda-1)p/s)^2<0$.

First take $\lambda\ge1$. Consider two ordered complementary pairs $(x,y)$ and $(x',y')$ with the same support $I$ for $x,x'$. Write $a=M(x-x')$ and $b=M(y-y')$. For every row $j$, their active upper labels either agree, in which case at least one of $a_j,b_j$ is zero, or differ, in which case one is strictly positive and the other strictly negative. Thus $a_jb_j\le0$, with strict inequality exactly when the row assignments differ. But the supports of $x-x'$ and $y-y'$ are disjoint, and by (1)
$$
a^\top Db=(1-\lambda)(p-p')(q-q')/s\ge0
$$
because of (2). Positivity of the diagonal weights forces identical row assignments. Combined with the same lower active labels, the two vertices $x,x'$ have identical active facet sets and hence are equal; the same holds for $y,y'$. We have proved that the map from ordered complementary pairs to $I\subseteq[d]$ is injective. The number is therefore at most $2^d$.

For $0<\lambda<1$ use the affine map $z=\mathbf1-Mx$. It maps $Q(M)$ bijectively to $Q(M^{-1})$ and exchanges the two groups of facet labels. The new left weight matrix is $E$, the new right weight matrix is $D$, and the parameter is $1/\lambda$. To verify the last claim, put
$$
R=D^{1/2}M E^{-1/2},\qquad
u=E^{1/2}\mathbf1/\sqrt s,\qquad
w=D^{1/2}\mathbf1/\sqrt s.
$$
These are unit vectors, $Ru=w$, and
$$
R^\top R=\lambda I_d+(1-\lambda)uu^\top.
$$
In particular $R^\top w=u$ and on the orthogonal complements of $u,w$ the operator $R$ is a scaled isometry with factor $\sqrt\lambda$. Hence
$$
RR^\top=\lambda I_d+(1-\lambda)ww^\top,
\qquad
R^{-\top}R^{-1}=\lambda^{-1} I_d+(1-\lambda^{-1})ww^\top.
$$
Conjugating the last identity by $D^{1/2}$ gives
$$
(M^{-1})^\top E M^{-1}=
\lambda^{-1}D+(1-\lambda^{-1})
(D\mathbf1)(D\mathbf1)^\top/s.
$$
The case already proved applies. The affine map preserves the number of ordered complementary pairs, completing the proof. $\square$

For $\lambda=1$, this includes the simpler hypothesis that the columns of $M$ are mutually orthogonal for some positive diagonal inner product. Indeed if $M^\top DM=E$ is diagonal, positivity and invertibility imply that $E$ is positive diagonal, and $M\mathbf1=\mathbf1$ gives equality of the two total weights. The full theorem also permits relative scale parameters different from 1.

### 3.1. Regular-simplex prismatoids

In the particular case $D=E=I_d$, condition (1) reads
$$
M^\top M=\lambda I_d+(1-\lambda)\mathbf1\mathbf1^\top/d,
\qquad M\mathbf1=M^\top\mathbf1=\mathbf1.
$$
Then $MM^\top$ has the same expression, by the scaled-isometry argument above. Put the origin at $\mathbf1/2$ in $Q(M)$. It is an interior point and the polar of the translated polytope is the convex hull of the two groups of vertices
$$
-2e_i,\quad 2 M_{j,*}^\top,
\qquad 1\le i,j\le d,
$$
where $M_{j,*}$ is row $j$ of $M$. The two groups are in the parallel hyperplanes with coordinate sums $-2$ and $2$, and their centroids are $-2\mathbf1/d$ and $2\mathbf1/d$. The first base simplex is regular and the second is regular, with every edge length $\sqrt\lambda$ times the corresponding lower edge length. This follows by applying the Gram identity for $MM^\top$ to row differences.

Conversely, a prismatoid given by the convex hull of two regular $(d-1)$-simplices in distinct parallel hyperplanes has an affine normalization of this form: shear to align both centroids on a common perpendicular, translate, rotate and rescale within the hyperplanes so the lower simplex is the one with vertices $-2e_i$, and rescale the last direction so that the upper plane has coordinate sum 2. The centered upper simplex differs from a centered regular reference simplex by an orthogonal transformation on $\mathbf1^\perp$ and a positive scale $\sqrt\lambda$. Thus its normalized row matrix has row and column sums 1 and the stated Gram identity. Since affine and projective equivalences of polytopes preserve facet incidences, we obtain the following corollary.

**Corollary.** Every simplicial $d$-polytope projectively equivalent to the hull of two regular $(d-1)$-simplices in parallel hyperplanes satisfies the conjectured bound, for arbitrary relative rotations and positive size ratios.

The simpliciality assumption matters: the theorem is about the stipulated $2d$-vertex simplicial objects, not arbitrary nonsimplicial prisms. Each candidate polar $Q(M)$ in (1) is bounded by $e^\top x\le s$, has the interior point $\mathbf1/2$, and has all $2d$ true inequalities as facets. The latter follows at $0$ from the $d$ independent coordinate normals, and at $\mathbf1$ from the $d$ independent rows of $M$ (the other inequalities are strict at each anchor). For the theorem one must additionally have simplicity.

## 4. Witnesses for the matrix regime

### 4.1. A noncube family

Here is an infinite structural example, including even dimensions $d\ge6$, for which the bound is not merely inherited from a cube. Set $m=d-1$, choose distinct positive rational $v_1,\ldots,v_m$ sufficiently close to 1, and put $S=\sum_{i\le m}v_i$, $v_d=-S$ and $s_0=v^\top v$. Use the Householder matrix
$$
M=I_d-2vv^\top/s_0.
$$
It satisfies $M^2=I_d$, $M^\top M=I_d$, and $M\mathbf1=\mathbf1$, so (1) holds with unit weights and $\lambda=1$.

We check that the choices can be made so that $Q(M)$ is simple. For every $x\in Q(M)$ let $c=2v^\top x/s_0$; its inequalities are
$$
0\le x_i\le 1+cv_i.
$$
Feasibility requires $-1/\max_{i\le m}v_i\le c\le1/S$. At most one upper cap can be zero, because the positive maximum is unique and there is a single negative entry. If no cap is zero, at most $d$ inequalities are active. More than $d$ active inequalities requires one zero cap, say at $i$, and every other coordinate at an endpoint. Let $J\subseteq[d]\setminus\{i\}$ be the set of remaining coordinates at their upper endpoints. Substituting $c=-1/v_i$ into the defining equation for $c$, we get
$$
s_0-2\sum_{j\in J}v_j^2+2v_i\sum_{j\in J}v_j=0.
\tag{3}
$$
For every $i,J$ this polynomial is not identically zero on the subspace $\sum_i v_i=0$: among the $d-1\ge3$ remaining indices choose two distinct indices with the same membership in $J$, and evaluate at their difference of unit vectors, giving $2$ or $-2$. Consequently generic rational vectors in the specified near-equal neighborhood avoid the finite collection of zero sets of (3). The positive entries can also be chosen distinct. The full-dimensional polytope then has exactly $d$ active inequalities at each vertex, and is simple.

To see it is not a cube, denote the lower facets by $F_i=\{x_i=0\}$ and the upper facets by $U_i=\{(Mx)_i=1\}$. At $c=1/S$, the last upper cap is zero, giving $F_d\cap U_d$. On this section the other coordinates range between 0 and $1+v_i/S$ subject to
$$
\sum_{i=1}^m v_i x_i=s_0/(2S).
$$
The maximum possible sum without this equality is $s_0/S$. Each individual contribution $v_i(1+v_i/S)$ is strictly smaller than half that maximum for the near-equal choice and $m\ge3$. Thus any one positive coordinate may be fixed at either endpoint and the remaining intervals still admit the target value of the sum. The facet $F_d$ meets every other facet. In a cube each facet has an opposite disjoint facet, so $Q(M)$ is not combinatorially a cube.

The family also has exponentially many complementary pairs, even without computing all of them. For a subset $I\subseteq[m]$ with $|I|<m/2$, take
$$
c=\frac{2\sum_{i\in I}v_i}{s_0-2\sum_{i\in I}v_i^2},
\quad t_i=1+cv_i,
\quad x_i=t_i\ (i\in I),\ x_i=0\ (i\notin I),
\quad y_i=t_i-x_i.
$$
At the equal positive values 1, with $j=|I|<m/2$, one has $c=2j/(md-2j)<1/m$; all caps are positive and the denominator is positive. These strict conditions persist in a common sufficiently small neighborhood for all the finitely many subsets $I$. Then $v^\top x=c s_0/2$ by definition and $v^\top y=c s_0/2$ since $v^\top t=c s_0$. Both vertices satisfy the capped inequalities. At each coordinate one is at the lower endpoint and the other at the upper endpoint. Each has $d$ active facet labels and the two sets partition all labels. To verify they are indeed vertices, the equality system at $x$ reduces on its support $I$ to
$$
(I_{|I|}-2v_Iv_I^\top/s_0)x_I=\mathbf1,
$$
whose eigenvalues are 1 on $v_I^\perp$ and $1-2\|v_I\|^2/s_0\ne0$ in the remaining direction (with the empty case immediate). The complementary support matrix is also nonsingular, with its exceptional eigenvalue the negative of that one. Thus both equality systems have unique solutions. Distinct $I$ give distinct unordered pairs, because $x_d=0$ and $y_d>0$ canonically orient each pair. For even $d\ge6$, $m$ is odd and the count is exactly $2^{m-1}=2^{d-2}$ subsets $I$; this is a lower bound on the total number of estranged pairs of the polar.

For completeness in these even dimensions, the family is not a nontrivial Cartesian product either. A collection of simple-polytope facets has empty total intersection exactly when the corresponding dual vertex set is a nonface. On $F_d$ and after fixing a set $J\subseteq[m]$ of the upper positive coordinates, feasibility is equivalent to
$$
\sum_{j\in J}v_j(1+v_j/S)\le s_0/(2S).
\tag{4}
$$
Indeed $x_d=0$ implies $0\le c\le1/S$, and a necessary inequality is $\sum_{j\in J}v_j\le c(s_0/2-\sum_{j\in J}v_j^2)$, with the coefficient of $c$ positive in our neighborhood. At $c=1/S$ this is exactly (4), and it is sufficient by adjusting the remaining coordinates, whose total attainable mass before the equality is $s_0/S$. Near equal positive coordinates, (4) holds for $|J|\le(m-1)/2$ and fails for $|J|\ge(m+1)/2$. It follows that all sets of facet labels $\{F_d\}\cup\{U_j:j\in J\}$ of size $1+(m+1)/2$ of this form are minimal nonfaces in the polar. Omitting $F_d$ leaves a set of upper facets all meeting at $\mathbf1$.

Also $F_i$ and $U_i$ are disjoint for every positive index except the unique maximizing index, since their coincidence would require a zero upper cap at an infeasible $c=-1/v_i$. The affine involution $x\mapsto\mathbf1-Mx$ exchanges every $F_i$ with $U_i$ and gives the mirrored minimal nonfaces. Together these nonfaces connect all labels: the first family joins $F_d$ to all positive upper labels, the mirrored family joins $U_d$ to all positive lower labels, and the disjoint pairs at nonmaximal positive indices connect these two groups. A Cartesian product would split the labels into two nonempty groups with every minimal nonface contained in one group. Hence the family is product-indecomposable. These examples may also satisfy Theorem 1; they are not offered as a separation of the two criteria.

### 4.2. A rational example outside the missing-matching criterion

Here is an exact six-dimensional illustration of independent applicability of Theorem 2. Use $M=N/18040$ with
$$
N=\begin{pmatrix}
3577&-2602&-1461&12344&-5041&11223\\
-5475&2510&8495&-5640&5875&12275\\
7816&9684&10412&-148&-7588&-2136\\
8809&-8574&7863&3188&9683&-2929\\
9978&8192&-8854&-2804&7506&4022\\
-6665&8830&1585&11100&7605&-4415
\end{pmatrix}.
$$
Direct integer arithmetic gives $N\mathbf1=18040\mathbf1$ and $N^\top N=18040^2I_6$. Thus this is an instance of Theorem 2. The exact calculation provided below enumerates the 924 possible choices of six active inequalities. In detail, for each possible support-label set $I\subseteq[6]$ and each upper-label set $T$ of size $|I|$, it solves $N_{T,I}x_I=18040\mathbf1$ with exact fractions and other coordinates zero. All these square systems are nonsingular, including the empty convention; all feasible solutions have $x_I>0$ and all unspecified rows strictly below their bounds. They give exactly 95 distinct simple-polytope vertices, and each of the 66 unordered facet-label pairs occurs in at least one vertex's active set. Therefore the simplicial polar is 2-neighborly: there are no missing edges at all. Its exact number of unordered complementary pairs is 22. This is outside the hypothesis of Theorem 1 for $d=6$, but is covered by Theorem 2. This example is only a finite check of the independence of the sufficient criteria, not a proof of the general 2-neighborly case.

## 5. Reproducibility and limits

The attached verifier uses only the Python standard library and exact integers/rational arithmetic. It checks the displayed supports and estranged counts in the displaced construction in several dimensions, exact genericity and the certified family of complementary pairs for selected Householder choices, and all the active sets of the explicit rational six-dimensional example. These are finite illustrations; the arguments in Sections 2--4 establish the stated structural results without using any finite extrapolation.

The new claims of this note are the matching-link sufficient condition with its old small-game dependency, and the weighted scaled-orthogonality sufficient condition. The general single-polytope conjecture remains outside our results, as does the distinct two-polytope equilibrium maximization question. The related fixed-origin Birch-partition viewpoint is that Gale complements of facets are positive circuits and complementary facets correspond to two disjoint origin-containing simplices. Hell [7] studies the number of Birch partitions and provides related terminology; we use no general Birch-partition upper bound. We do not use or claim results for arbitrary numbers of Birch blocks. Targeted searches for the particular structural bounds and the original estranged-facet problem found no matching earlier claim; this is not a guarantee of absolute novelty.

## References

[1] B. von Stengel, *New maximal numbers of equilibria in bimatrix games*, Discrete & Computational Geometry **21** (1999), 557--568. [doi:10.1007/PL00009438](https://doi.org/10.1007/PL00009438); [publisher PDF](https://link.springer.com/content/pdf/10.1007/PL00009438.pdf), p. 557 (single-polytope question), Proposition 2.1 pp. 560--561.

[2] D. Bremner and V. Klee, *Inner diagonals of convex polytopes*, Journal of Combinatorial Theory, Series A **87** (1999), 175--197. [doi:10.1006/jcta.1998.2953](https://doi.org/10.1006/jcta.1998.2953); [CCCG extended abstract](https://www.cccg.ca/proceedings/1999/c51.pdf), p. 4, Conjecture 4.10 and the following paragraph, which explicitly cover the formulation and dimensions at most four.

[3] B. Leroux and L. Rademacher, *Estranged facets and k-facets of Gaussian random point sets*, Journal of Applied Probability **62** (2025), 859--875. [doi:10.1017/jpr.2024.114](https://doi.org/10.1017/jpr.2024.114); [author-hosted published PDF](https://www.math.ucdavis.edu/~lrademac/estranged-facets-and-k-facets-of-gaussian-random-point-sets.pdf), p. 4, Conjecture 1; Theorem 3.

[4] C. Ickstadt, T. Theobald and B. von Stengel, *A stable-set bound and maximal numbers of Nash equilibria in bimatrix games*, Mathematics of Operations Research **51** (2026), 2898--2909. [doi:10.1287/moor.2024.0809](https://doi.org/10.1287/moor.2024.0809); [arXiv:2411.12385v3](https://arxiv.org/pdf/2411.12385v3), Section 6, Theorem 5 (nondegenerate 5-by-5 games), and introduction (old 4-by-4 case).

[5] G. M. Ziegler, *Lectures on Polytopes*, Graduate Texts in Mathematics 152, Springer, 1995. [doi:10.1007/978-1-4613-8431-1](https://doi.org/10.1007/978-1-4613-8431-1). Chapters on face lattices and polarity, and the upper bound theorem.

[6] P. McMullen, *The maximum numbers of faces of a convex polytope*, Mathematika **17** (1970), 179--184. [doi:10.1112/S0025579300002850](https://doi.org/10.1112/S0025579300002850). Upper bound theorem, attained by cyclic polytopes.

[7] S. Hell, *On the number of Birch partitions*, Discrete & Computational Geometry **40** (2008), 586--594. [doi:10.1007/s00454-008-9083-9](https://doi.org/10.1007/s00454-008-9083-9). Related terminology and study of fixed-origin partitions.

## Exact verifier


~~~python
#!/usr/bin/env python3
"""Exact illustrative checks; the proofs in the note cover the stated infinite classes."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def subsets(xs):
    xs = tuple(xs)
    for k in range(len(xs)+1):
        yield from combinations(xs, k)


def estranged(facets, n):
    fac = set(facets)
    universe = frozenset(range(n))
    return sum((universe-f) in fac for f in fac)//2


def missing(facets, face):
    return not any(set(face) <= f for f in facets)


def displaced(d):
    m = d-1
    eps = Q(1, 2*m)
    w = [Q(1+eps, m)]*m
    points = []
    for sign in (1, -1):
        for i in range(m):
            points.append(tuple(sign*(i == j) for j in range(m))+(0,))
    points += [tuple(w)+(1,), tuple(w)+(-1,)]
    facets = []
    def face(normal):
        vals = [sum(a*b for a,b in zip(normal,p)) for p in points]
        assert max(vals) == 1
        f = frozenset(i for i,v in enumerate(vals) if v == 1)
        assert len(f) == d
        facets.append(f)
    for sig in product((1,-1), repeat=m):
        if sig == (1,)*m:
            continue
        a = 1-sum(x*y for x,y in zip(sig,w))
        assert a > 0
        for sign in (1,-1):
            face(sig+(sign*a,))
    for i in range(m):
        normal = [Q(1)]*m
        normal[i] = 1-m*eps/(1+eps)
        face(tuple(normal)+(0,))
    assert len(facets) == len(set(facets)) == 2*(2**m-1)+m
    assert estranged(facets, 2*d) == 2**m-2
    nonfaces = [{i,i+m} for i in range(m)]
    nonfaces += [set(range(m))]
    nonfaces += [{2*m, 2*m+1, i+m} for i in range(m)]
    for f in nonfaces:
        assert missing(facets, f)
        assert all(not missing(facets, f-{i}) for i in f)
    return len(facets)


def householder(d):
    m=d-1
    L=100*m
    v=list(range(L+1,L+m+1))
    S=sum(v)
    v.append(-S)
    s=sum(a*a for a in v)
    R=set(range(d))
    # Exact genericity certificates for these particular rational choices.
    checks=0
    for i in R:
        for J in subsets(R-{i}):
            assert s-2*sum(v[j]**2 for j in J)+2*v[i]*sum(v[j] for j in J) != 0
            checks+=1
    M=[[Q(i==j)-Q(2*v[i]*v[j],s) for j in R] for i in R]
    assert all(sum(row)==1 for row in M)
    assert all(sum(M[k][i]*M[k][j] for k in R)==(i==j) for i in R for j in R)
    weight=[Q(v[i])*(1+Q(v[i],S)) for i in range(m)]
    half=Q(s,2*S)
    assert sum(weight)==2*half and max(weight)<half
    for J in subsets(range(m)):
        assert (sum(weight[i] for i in J)<half)==(len(J)<m/2)
    pairs=0
    for I in subsets(range(m)):
        if 2*len(I)>=m:
            continue
        c=Q(2*sum(v[i] for i in I),s-2*sum(v[i]**2 for i in I))
        cap=[1+c*a for a in v]
        assert all(a>0 for a in cap)
        x=[cap[i] if i in I else Q(0) for i in R]
        y=[Q(0) if i in I else cap[i] for i in R]
        assert sum(v[i]*x[i] for i in R)==sum(v[i]*y[i] for i in R)==c*s/2
        a=[sum(M[i][j]*x[j] for j in R) for i in R]
        b=[sum(M[i][j]*y[j] for j in R) for i in R]
        assert all(max(a[i],b[i])==1 and min(a[i],b[i])<1 for i in R)
        pairs+=1
    assert pairs==2**(d-2)
    return checks,pairs


def solve(B,D):
    k=len(B)
    A=[[Q(x) for x in row]+[Q(D)] for row in B]
    for c in range(k):
        r=next((r for r in range(c,k) if A[r][c]), None)
        assert r is not None
        A[c],A[r]=A[r],A[c]
        z=A[c][c]
        A[c]=[x/z for x in A[c]]
        for r in range(k):
            if r!=c:
                z=A[r][c]
                A[r]=[a-z*b for a,b in zip(A[r],A[c])]
    return [r[-1] for r in A]


def orthogonal_six():
    D=18040
    A=[
        [3577,-2602,-1461,12344,-5041,11223],
        [-5475,2510,8495,-5640,5875,12275],
        [7816,9684,10412,-148,-7588,-2136],
        [8809,-8574,7863,3188,9683,-2929],
        [9978,8192,-8854,-2804,7506,4022],
        [-6665,8830,1585,11100,7605,-4415],
    ]
    R=set(range(6))
    assert all(sum(row)==D for row in A)
    assert all(sum(row[i]*row[j] for row in A)==D*D*(i==j)
               for i in R for j in R)
    F=set()
    checks=0
    for I in subsets(range(6)):
        for T in combinations(range(6),len(I)):
            p=solve([[A[j][i] for i in I] for j in T],D)
            checks+=1
            v=[sum(A[j][i]*x for i,x in zip(I,p)) for j in range(6)]
            if any(x<0 for x in p) or any(z>D for z in v):
                continue
            assert all(x>0 for x in p)
            assert all(v[j]<D for j in R-set(T))
            F.add(frozenset((R-set(I)) | {6+j for j in T}))
    assert checks==comb(12,6)==924
    assert len(F)==95
    # Every pair of the twelve simple-polytope facets intersects at a vertex.
    assert all(any({i,j}<=f for f in F) for i,j in combinations(range(12),2))
    assert estranged(F,12)==22
    return checks,len(F),comb(12,2),estranged(F,12)


if __name__=="__main__":
    for d in range(4,11):
        print(f"displaced d={d}: facets={displaced(d)}, estranged={2**(d-1)-2}")
    for d in (4,6,8,10):
        g,p=householder(d)
        print(f"Householder d={d}: genericity={g}, certified pairs={p}")
    a,b,c,e=orthogonal_six()
    print(f"orthogonal d=6: active sets={a}, vertices={b}, intersecting facet pairs={c}, estranged={e}")
    print("All exact illustrative checks passed.")
~~~
