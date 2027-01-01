---
title: "Three sufficient conditions for uneven orthogonal partitions of convex quadrilaterals"
subtitle: "Conditional sections and a one-crossing comparison"
---

# Abstract

Let \(Q\) be a convex quadrilateral of area one. Grünbaum's quadrupartition conjecture asks for perpendicular lines cutting a planar convex body into four cyclically ordered regions of prescribed areas \(t,t,1/2-t,1/2-t\), for every \(0\le t\le 1/4\). We prove the conjecture for every target on two classes of quadrilaterals: when the two longer diagonal half-rays, taken from the intersection of the diagonals, meet at an obtuse or right angle, and when the two rays from the intersection of a pair of extended opposite sides toward the corresponding side segments meet at an obtuse or right angle. We also give an explicit interval of admissible targets for every convex quadrilateral, in terms of the four diagonal half-lengths. The proof uses elementary conditional uniform distributions on sections and monotonicity of an equal-area cap overlap. Examples outside the earlier thin-body and affine-reflection classes illustrate all three conditions. This is a partial result on Martínez-Sandoval's Problem 8.1, not a solution for all quadrilaterals.

# 1. Problem and context

In the 2010 collection *Fete of Combinatorics and Computer Science*, Bárány and Grünbaum's contribution “Quadrupartitions” [1, Section 2, Conjecture 1] asks whether any area-one compact planar convex set can be split by two orthogonal lines with cyclic areas

\[
 t,\quad t,\quad \frac12-t,\quad \frac12-t
 \qquad \left(0\le t\le \frac14\right).
\]

The endpoints are classical. Arocha, Jerónimo-Castro, Montejano and Roldán-Pensado [2] proved the statement for convex bodies of diameter at least \(\sqrt{37}\) times their minimum width, and with the improved factor \(3\) for centrally symmetric bodies. Their proof also gives a width-direction criterion [2, Lemma 2], and a reflection-property criterion for centrally symmetric bodies [2, Lemma 3].

Martínez-Sandoval [3, Problem 1.1] treats this conjecture explicitly, establishing the result for bodies with an orientation-reversing affine automorphism [3, Corollary 7.1], including all triangles and trapezoids [3, Corollaries 7.2–7.3]. The general quadrilateral case is asked separately in Problem 8.1 of that work (arXiv:2609.16757v2, Section 8). The same paper shows that the related statement for general line-null measures, even for strongly log-concave densities, fails [3, Theorem 1.4], and exhibits a discrete counterexample [3, Theorem 1.6]. These are different from uniform area measure on a compact convex body.

Here and below a convex quadrilateral has four distinct extreme vertices with nonempty interior. We can work with normalized area measure without physically changing the scale of a quadrilateral. Straight lines are considered in the original Euclidean plane: the auxiliary oblique coordinate systems in the proof do not change what perpendicular means.

# 2. Main result

Let \(O\) be the intersection of the diagonals of \(Q\), and let \(a,c>0\) be the lengths of one diagonal's two half-segments, \(b,d>0\) those of the other. Define

\[
 \eta(Q)=
 \min\left\{\frac{\min(a,c)}{a+c},
            \frac{\min(b,d)}{b+d}\right\}.
\]

**Theorem 1.** A convex quadrilateral \(Q\) has the prescribed partition for each of the targets specified below.

1. Every \(0\le t\le 1/4\), if the longer half-rays of its two diagonals from \(O\) form an angle of at least \(\pi/2\).
2. Every \(0\le t\le \eta(Q)/2\), without any assumption on the angles of the quadrilateral.
3. Every \(0\le t\le 1/4\), if some pair of nonparallel opposite sides has supporting lines meeting at a point \(P\) such that the rays from \(P\) containing the two side segments form an angle of at least \(\pi/2\).

In part 1 a diagonal split into equal halves may be resolved by either choice of half-ray. In fact a median split of either diagonal already gives an orientation-reversing affine involution and is covered by [3]. The present argument gives the nontrivial unequal-split cases as well. Part 3 uses the rays containing the side segments, not the smaller unoriented angle between their supporting lines.

The three conditions are sufficient, not necessary. In particular, the assertion does not settle all targets when both longer half-rays meet at an acute angle and neither pair of nonparallel opposite sides has an obtuse or right ray angle as specified in part 3.

# 3. Overlap of a median and a cap

Let \(K\) be a compact convex body of positive area in the Euclidean plane, with normalized uniform area measure \(\mu\). Fix \(0<p\le 1/2\); later \(p=2t\). For each unit vector \(u\), let \(M_u\) be the median half-plane with outward direction \(u\), meaning

\[
 M_u=\{z:\langle z,u\rangle\ge m(u)\},\qquad \mu(M_u)=\frac12.
\]

For each unit vector \(v\), likewise define

\[
 C_v=\{z:\langle z,v\rangle\ge q_p(v)\},\qquad \mu(C_v)=p.
\]

Every line is a null set for \(\mu\). Between the two extreme projections in any direction, every open strip of positive width intersects the interior of \(K\) in positive area. Therefore the projection distribution is continuous and strictly increasing between those extrema, so the thresholds are unique. They vary continuously in their directions: for a convergent sequence of directions the thresholds are bounded by a common enclosing ball, and any subsequential limit has the required area by dominated convergence off the limiting boundary line. Uniqueness then implies convergence of the whole sequence.

Set

\[
 F(u,v)=\mu(M_u\cap C_v)-\frac p2.
\]

In particular, writing \(J\) for counterclockwise rotation through \(\pi/2\), define the continuous orthogonality defect

\[
 \Delta(u)=F(u,Ju).
\]

The notation is the same overlap principle used by Martínez-Sandoval [3, equations (1) and section 2]; in particular \(F(-u,v)=-F(u,v)\). Here no smooth strictly positive density on the entire plane is assumed. If \(\Delta(u)=0\), the cap is bisected by the median boundary and the remaining mass is likewise bisected: the four sectors bounded by the two perpendicular boundary lines have masses \(p/2,p/2,(1-p)/2,(1-p)/2\) in cyclic order, with the starting sector chosen appropriately. These equal the required masses for \(p=2t\).

We use a direct monotone comparison for uniform convex bodies (the paired-direction approach in [3, Section 5] gives a related monotonicity statement for regular measures).

**Lemma 2 (single crossing).** Fix \(u\), and parameterize \(v\) in the counterclockwise open half-circle from \(u\) to \(-u\) by its angle \(\phi\in(0,\pi)\) from \(u\). Then \(F(u,v)\) is nonincreasing in \(\phi\). Consequently,

\[
 \begin{split}
 F(u,v)\le 0,\ \phi\le \pi/2 &\ \Longrightarrow\ \Delta(u)\le 0,\\
 F(u,v)\ge 0,\ \phi\ge \pi/2 &\ \Longrightarrow\ \Delta(u)\ge 0.
 \end{split}
\]

*Proof.* Take orthonormal coordinates \(X,Y\) with positive coordinate directions \(u,Ju\), respectively. Then \(M_u\) is \(X\ge m(u)\). Since \(\sin\phi>0\), the cap condition can be written

\[
 Y\ge h(\phi)-(\cot\phi)X,\qquad h(\phi)=q_p(v)/\sin\phi.
\]

For \(\phi_1<\phi_2\), the corresponding boundary lines have strictly increasing slopes. They cross at a unique abscissa \(X_0\). To the left of \(X_0\), the new cap includes the old cap, and to the right it is included in the old cap. This inclusion is preserved on intersection with \(K\). By Fubini, the difference of the cap section lengths as a function of \(X\) is nonnegative for \(X<X_0\) and nonpositive for \(X>X_0\). Its integral over the full axis is zero because both caps have area \(p\) in normalized units.

The integral of this difference over \(X\ge m(u)\) is nonpositive: if \(m(u)\ge X_0\), the integrand is nonpositive there; if \(m(u)<X_0\), the integral equals minus that over \(X<m(u)\), where the integrand is nonnegative. This integral is exactly the change in \(\mu(M_u\cap C_v)\), up to the positive normalization factor. The comparison and both consequences follow. \(\square\)

It follows from continuity on the circle that two directions with opposite weak signs of \(\Delta\) suffice. In this use of the lemma no existence theorem for paired directions, no strict angular monotonicity, and no smoothing approximation are needed.

# 4. Diagonal coordinates

We may choose a Euclidean reflection if necessary to make the coordinate system positively oriented. Such a reflection preserves perpendicularity, area, and the prescribed cyclic order up to reversal and a change of starting sector. Relabel the positive diagonal rays so that each is a longer half-ray of its diagonal, choosing either in the case of equality. Scale their direction vectors to unit vectors \(e_1,e_2\). After translating the diagonal intersection to the origin,

\[
 Q=\operatorname{conv}(a e_1,b e_2,-c e_1,-d e_2),
 \qquad a\ge c>0,\quad b\ge d>0 .
\]

In the oblique coordinates \(z=x e_1+y e_2\), normalized area remains a normalized constant density on the quadrilateral \(Q_0=\operatorname{conv}((a,0),(0,b),(-c,0),(0,-d))\), because the affine Jacobian is a positive constant. Write \(u_x,u_y\) for the unit Euclidean vectors in the directions of the gradients of the coordinate functions \(x,y\), respectively. Thus the median and cap in direction \(u_x\) are coordinate upper tails in \(x\), and likewise for \(u_y\). The counterclockwise angle \(\theta\in(0,\pi)\) from \(u_x\) to \(u_y\) is

\[
 \theta=\pi-\angle(e_1,e_2).
\]

Indeed \(u_x\) is obtained by clockwise rotation of \(e_2\) through \(\pi/2\), and \(u_y\) by counterclockwise rotation of \(e_1\) through \(\pi/2\); positive orientation gives the indicated choice of the angle. This relation is the place where the original Euclidean geometry enters the argument.

Let \(x_0\) be the median of \(x\). The triangular halves of \(Q_0\) to the right and left of \(x=0\) have fractions \(a/(a+c)\) and \(c/(a+c)\) of the total area. Therefore \(x_0\ge 0\). For a fixed height \(y\) strictly between \(-d\) and \(b\), the conditional distribution of \(x\) is uniform on

\[
 [-cL(y),aL(y)],\qquad
 L(y)=
 \begin{cases}
  1-y/b,&0\le y<b,\\
  1+y/d,&-d<y<0 .
 \end{cases}
\]

Let \(f_+=b/(b+d)\) and \(f_-=d/(b+d)\) be the probabilities of the two height branches. The marginal density of \(y\) is proportional to \(L(y)\), because the section length is \((a+c)L(y)\). On each branch, the change of variable from \(y\) to \(L\) has a constant absolute Jacobian. Consequently the distribution of \(L\) conditional on either branch has density \(2\ell\) on \(0<\ell<1\), and its unconditional distribution is the same.

Define

\[
 g(\ell)=\Pr\{x\ge x_0\mid L=\ell\}
        =\frac{(a\ell-x_0)_+}{(a+c)\ell}
        \quad (0<\ell\le 1),
\]

where \(r_+=\max(r,0)\). This expression follows by uniformity on the section; it is a nondecreasing function of \(\ell\) since \(x_0\ge 0\). Its expectation under the law with density \(2\ell\) is \(1/2\), by the defining property of the median. If \(a=c\), then \(x_0=0\) and \(g\) is identically \(1/2\).

**Lemma 3 (a small cap in one branch).** Suppose the cap in direction \(u_y\) has mass \(p\le f_+\). Then \(F(u_x,u_y)\le 0\). The same conclusion holds for the cap in direction \(-u_y\), namely \(F(u_x,-u_y)\le 0\), when \(p\le f_-\).

*Proof.* Consider the positive branch; the negative branch is identical with \(d\) in place of \(b\). The cap is contained in \(y\ge0\) and selects the portion \(0<L\le r\) of this branch, where

\[
 r^2=p/f_+\le 1.
\]

Its conditional \(L\)-law is that of \(r Z\), with \(Z\) of density \(2z\) on \(0<z<1\). This follows from the branch density and its truncated cumulative distribution. Since \(r\le 1\) and \(g\) is nondecreasing, the conditional cap expectation of \(g(L)\) is at most the expectation of \(g(Z)\), which is \(1/2\). In terms of \(F\), this gives

\[
 F(u_x,u_y)
 =p\left(\Pr\{x\ge x_0\mid C_{u_y}\}-\frac12\right)\le0 .
\]

It also covers \(p=f_+\), when \(r=1\). \(\square\)

Applying the same argument with \(x,y\) interchanged, the median \(y_0\) satisfies \(y_0\ge0\); the conditional distribution of \(y\) at a fixed \(x\) is uniform on the corresponding scaled interval with lengths \(b,d\). The branch fractions are now \(a/(a+c)\) and \(c/(a+c)\).

We prove parts 1 and 2 of Theorem 1 for \(p=2t>0\). Since \(a\ge c\), \(b\ge d\), and \(p\le 1/2\), the two positive branches always meet the hypothesis of Lemma 3. Hence

\[
 F(u_x,u_y)\le 0,\qquad F(-u_y,u_x)\ge0.
\]

The angle of the first ordered pair is \(\theta\) and the angle of the second is \(\pi-\theta\). When the two longer rays meet at an obtuse or right angle, \(\theta\le\pi/2\), so Lemma 2 implies \(\Delta(u_x)\le0\) and \(\Delta(-u_y)\ge0\). This proves part 1.

Now suppose \(p\le\eta(Q)\). Both negative branch caps also satisfy Lemma 3. If \(\theta\le\pi/2\), part 1 already applies. Otherwise \(\theta\ge\pi/2\), and using the negative branch caps and the median sign identity gives

\[
 F(-u_x,-u_y)\ge0,\qquad F(u_y,-u_x)\le0.
\]

The corresponding angles are \(\theta\) and \(\pi-\theta\), respectively. Lemma 2 yields \(\Delta(-u_x)\ge0\) and \(\Delta(u_y)\le0\). Thus the required perpendicular partition exists, proving part 2. All weak inequalities remain valid for equal diagonal splits.

At \(p=0\) the endpoint statement is classical [1, 2]. For example take a diameter of \(Q\), and use a support line perpendicular to it at a diameter endpoint, together with an area-median line perpendicular to that support line; the two exterior sectors have area zero. This shows the assertion without a cap-quantile convention at \(p=0\).

# 5. Opposite-side rays

We turn to part 3. Consider a pair of nonparallel opposite sides whose supporting lines meet at \(P\). Since each side line supports the convex quadrilateral, the intersection lies outside the quadrilateral and not on either segment: otherwise a vertex of one side would lie on the supporting line of the other, contrary to having four extreme vertices. Each of the two segments is therefore contained in a ray starting at \(P\).

After translating \(P\) to the origin, relabeling the vertices, and reflecting if needed, write the quadrilateral in the positively oriented basis of the two unit ray directions \(e_1,e_2\) as

\[
 Q=\operatorname{conv}(a e_1,b e_1,c e_2,d e_2),
 \qquad 0<a<b,\quad 0<d<c.
\]

In oblique coordinates the region lies in the first quadrant between the joining segments of the two inner and the two outer endpoints. For fixed \(0<y<c\), except on null boundaries, the \(x\)-section is

\[
 \left[a(1-y/d)_+,\ b(1-y/c)\right].
\]

Both endpoints are nonincreasing in \(y\). In particular, the distribution of \(x\) conditional on \(y\) is uniform on an interval whose endpoints both move to the left as \(y\) increases. A uniform random variable on \([\ell,r]\) can be represented as \((1-U)\ell+Ur\), with \(U\) uniform on \([0,1]\); using the same \(U\) shows that the conditional probability of \(x\) being above any fixed threshold is nonincreasing in \(y\). In particular, with \(x_0\) the unconditional median of \(x\),

\[
 g_0(y)=\Pr\{x\ge x_0\mid y\}
\]

is nonincreasing, and its unconditional expectation is \(1/2\). Conditioning on \(y\) in an upper interval of probability \(p\) cannot increase the expectation of a nonincreasing function. To see this, each value in the upper interval is at most each value in the lower interval, so the upper conditional expectation is at most the weighted average of the two expectations. We conclude \(F(u_x,u_y)\le0\).

Similarly, for fixed \(0<x<b\) the \(y\)-section is

\[
 \left[d(1-x/a)_+,\ c(1-x/b)\right].
\]

Both endpoints are nonincreasing. Thus \(F(u_y,u_x)\le0\), or equivalently \(F(-u_y,u_x)\ge0\). As before, the Euclidean dual angle \(\theta\) from \(u_x\) to \(u_y\) is \(\pi-\angle(e_1,e_2)\). For a right or obtuse ray angle, Lemma 2 gives

\[
 \Delta(u_x)\le0,\qquad \Delta(-u_y)\ge0 .
\]

Continuity gives a zero of the orthogonality defect. This works for every \(0<p\le1/2\). The zero target is handled as in Section 4. Theorem 1 is proved.

# 6. Examples and comparison with earlier results

To distinguish these sufficient classes from the previously known thin or affine-symmetric cases, we give three explicit quadrilaterals in ordinary Euclidean coordinates. Scaling to area one preserves all the ratios and angles.

For any compact planar convex body of area \(A\), diameter \(D\), and minimum width \(w\), a rectangle with side lengths \(w\) and the width in its perpendicular direction contains the body. The latter width is at most \(D\); hence \(A\le wD\) and

\[
 \frac{D}{w}\le\frac{D^2}{A}.
\]

The examples will have \(D^2/A<6<\sqrt{37}\), which also excludes [2, Lemma 2]'s width-direction hypothesis \(w(v^\perp)\ge6w\) when \(w(v)=w\).

For the symmetry comparison, an orientation-reversing affine automorphism of a convex quadrilateral must permute its four extreme vertices in one of the four reversing permutations of their cyclic order. A reversal fixing two opposite vertices swaps the other two, and so the intersection of the diagonals is the midpoint of the swapped diagonal. A reversal swapping two pairs of adjacent vertices exchanges the diagonals and must preserve their unordered two half-length fractions (the affine parameter on a segment is preserved, even when the metric lengths change). Thus if neither diagonal is bisected at its midpoint and the two unordered split fractions are different, there is no orientation-reversing affine automorphism. In particular the affine symmetry criterion of [3] does not apply to such a quadrilateral. These facts also exclude central symmetry, which would bisect both diagonals. The split calculation may itself be made in oblique coordinates, since the ratios along each line are affine invariants.

**Example A (part 1).** Let \(Q\) have the cyclically ordered vertices

\[
 (20,0),\quad (-3,15),\quad (-10,0),\quad (2,-10).
\]

The diagonals meet at the origin and their ordered longer-to-shorter ratios are \(2:1\) and \(3:2\). The two longer vectors have dot product \(-60<0\). Therefore part 1 applies to every target. The opposite sides are not parallel, so \(Q\) is not a trapezoid. The two split fractions are distinct and neither is \(1/2\), excluding reversing affine symmetry. The shoelace area is \(375\); the squared diameter is \(900\), obtained on the horizontal diagonal (checking the six vertex pairs suffices for a polygon). Hence \(D^2/A=12/5\), strictly below \(6\). For completeness the other two ray-angle tests (part 3) are acute: for the original cyclic labeling \(A,B,C,D\) the intersection points of the lines \(AB,CD\) and \(BC,DA\) are \((-118,90)\) and \((-41/2,-45/2)\), respectively. At these intersections the dot products of the vectors toward \(A,C\) and toward \(B,D\), respectively, are \(23004>0\) and \(1725/2>0\).

**Example B (part 2 in the acute case).** Replace those vertices by

\[
 (20,0),\quad (3,15),\quad (-10,0),\quad (-2,-10).
\]

The area, squared diameter, and diagonal split fractions are unchanged, with no affine reversing symmetry and no parallel opposite sides. Now the longer diagonal vectors have dot product \(60>0\). The opposite supporting intersections are \((-82,90)\) and \((-59/2,-45/2)\); the corresponding dot products toward the side segments are \(15444>0\) and \(2725/2>0\). Neither all-target angle condition holds in this example. Nevertheless Theorem 1, part 2 yields all \(0\le t\le 1/6\), since \(\eta(Q)=1/3\).

**Example C (part 3).** Take the vertices

\[
 (2,0),\quad (3,0),\quad (-1/2,5),\quad (-1/10,1).
\]

The opposite side lines containing the first and the third sides meet at the origin, with respective ray directions \((1,0)\) and \((-1/10,1)\). Their dot product is negative. The quadrilateral satisfies part 3, for every target. Neither opposite pair of sides is parallel. Its two diagonal intersection fractions from the first and the second vertices are \(1/13\) and \(5/13\) (the complementary fractions are \(12/13,8/13\)); thus there is no affine reversing symmetry. Both longer diagonal rays point toward the third and fourth vertices, and their dot product is positive, since the full directed diagonals have dot product \(51/4>0\). Part 1 therefore does not apply. The shoelace area is \(13/2\), the squared diameter is \(149/4\), and \(D^2/A=149/26<6\).

These explicit examples are nondegenerate. The strict inequalities describing the angles, lack of symmetry, and diameter-to-area ratios persist in open neighborhoods of Examples A and C; they represent genuine families rather than only special symmetric shapes. The results neither assert a converse nor settle the unrestricted quadrilateral problem.

# 7. Reproducibility and scope

The companion Python program uses only the standard library and exact rational arithmetic. It verifies the three examples (areas, vertex-pair diameters, diagonal split parameters, both types of dot products, nonparallel opposite sides, absence of reversing affine symmetry via the split fractions, and the sufficient width bound). It also checks finite instances of diagonal conditional-cap imbalance, wedge-section monotonicity, and the one-crossing comparison by exact polygon clipping. These checks are illustrations and regression tests of the formulas and conditions, not a computational proof of the unbounded statements or a search for counterexamples. The arguments in Sections 3–5 are self-contained exact proofs.

These notes were developed with collaborative AI assistance and two independent internal mathematical and source reviews. They do not represent external peer review, a formal publication, or a claim of absolute priority. The specific scope is Theorem 1, a partial answer to [3, Problem 8.1] and hence to [1, Conjecture 1]. The old endpoint, thin-body, affine-involution, triangle and trapezoid results are not claimed as new, nor are the basic overlap or paired-cap principles.

# References

[1] I. Bárány and B. Grünbaum, “Quadrupartitions,” Section 2 of “Open Problems,” in G. O. H. Katona, A. Schrijver, T. Szőnyi and G. Sági (eds.), *Fete of Combinatorics and Computer Science*, Bolyai Society Mathematical Studies 20, Springer, 2010, chapter pp. 355–365, Conjecture 1. [Chapter DOI](https://doi.org/10.1007/978-3-642-13580-4_14). [Exact indexed institutional book excerpt](https://ndl.ethernet.edu.et/bitstream/123456789/77650/1/108.pdf#page=357). The publisher metadata and indexed original conjecture text were checked; the full institutional book was not independently downloadable in the research environment.

[2] J. Arocha, J. Jerónimo-Castro, L. Montejano and E. Roldán-Pensado, “On a conjecture of Grünbaum concerning partitions of convex sets,” *Periodica Mathematica Hungarica* 60 (2010), 41–47. [DOI](https://doi.org/10.1007/s10998-010-1041-7). The publisher abstract gives both thin-body bounds. The full text in an author-uploaded copy gives Lemmas 1–3, Theorems 1–2. [Author text](https://www.academia.edu/90380528/On_a_conjecture_of_Gr%C3%BCnbaum_concerning_partitions_of_convex_sets).

[3] L. Martínez-Sandoval, “Counterexamples and symmetry for uneven orthogonal mass partitions in the plane,” [arXiv:2609.16757v2](https://arxiv.org/html/2609.16757v2), October 2026. Problems 1.1–1.2 and 8.1; Theorems 1.4–1.6; equation (1), Section 5 and Corollaries 7.1–7.3. The quadrilateral question in Section 8 is the precise residual question studied here.
