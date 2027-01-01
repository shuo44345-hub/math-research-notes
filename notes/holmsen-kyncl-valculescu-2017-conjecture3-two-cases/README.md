---
title: "Two cases of colorful convex equipartitions with more colors than dimensions"
author: "AI-assisted research note"
date: "2027-01-01"
---

## Abstract

We give two partial results for Conjecture 3 of Holmsen, Kynčl and Valculescu (2017) on colorful islands. In three dimensions, with four colors and \(n\) a power of two, we prove the conjecture for arbitrary point configurations in general position when one color occurs exactly \((k-2)n\) times, each of the other colors occurs at most \(n\) times, and the least of their sizes is at most four. Here \(k\ge4\) is unrestricted. The proof uses a particular line of feasible mass divisions, the Borsuk–Ulam theorem, and a two-sided discrete rounding argument. Independently, in arbitrary dimension \(d\ge3\) with \(d+1\) well-separated color classes, we prove the conjecture for every \(k\ge d+1\) and every positive integer \(n\). An explicit combinatorial allocation of color multiplicities allows successive application of the discrete \(\alpha\)-ham-sandwich theorem. The full conjecture is not settled.

## 1. Setting and results

For a finite set \(X\subset\mathbb R^d\), general position means that every subset of at most \(d+1\) points is affinely independent. A set is \(d\)-colorful if it contains points from at least \(d\) distinct color classes. We use islands in the sense of Holmsen, Kynčl and Valculescu [1]: the convex hull of a subset \(Y\subset X\) is an island if \(X\cap\operatorname{conv}Y=Y\). For a partition of \(X\), pairwise disjoint convex hulls are necessarily islands. Disjointness here is disjointness of the closed hulls, not merely of their interiors.

Conjecture 3 of [1] asserts the following. For \(k,m\ge d\ge2\), \(n\ge1\), and an \(m\)-colored set \(X\) of \(kn\) points in general position in \(\mathbb R^d\), the existence of a combinatorial partition into \(n\) \(d\)-colorful \(k\)-element sets implies the existence of such a partition with pairwise disjoint convex hulls. Empty color classes are allowed. By Lemma 4 of [1], if the color sizes in decreasing order are \(c_1,\ldots,c_m\), the necessary and sufficient condition for the combinatorial partition is
\[
\sum_{i=1}^{j}c_i\le (k-d+j)n\qquad (1\le j<d).
\tag{1}
\]

The original paper proves the conjecture for every planar case and for \(k=d+1,m=d\). All \(m=d\) cases follow from Blagojević, Rote, Steinmeyer and Ziegler [2, Theorem 4], who prove simultaneous discrete equipartition of the color classes and the entire point set into convexly separated parts. We use this result, including when suitable colors can be merged. Kano and Kynčl [3, Theorem 4] settle \(k=d,m=d+1\). The purely combinatorial merging lemma of [1, Lemma 8] reduces \(k\ge d+1\) to at most \(2d-2\) colors; thus for \(d=3,k\ge4\) it is enough to consider four colors. The continuous results of Blagojević, Palić, Soberón and Ziegler [4] address a related measure-partition problem rather than the general discrete conjecture. See also [5, Conjecture 3.2.1] for the survey formulation.

**Theorem A (a tight-color case in three dimensions).** Let \(n\) be a positive power of two (including \(n=1\)), \(k\ge4\), and let \(X\subset\mathbb R^3\) consist of \(kn\) points in general position in four color classes of sizes
\[
a=(k-2)n,\qquad b_1+b_2+b_3=2n,\qquad
0\le b_i\le n,\qquad \min_i b_i\le4 .
\tag{2}
\]
Then \(X\) can be partitioned into \(n\) three-colorful \(k\)-element sets with pairwise disjoint convex hulls.

Condition (2) is on the boundary of (1): the largest color attains its allowed maximum, and every part must therefore contain exactly \(k-2\) of its points and two points of distinct other colors. The class includes genuinely nonmergeable color counts \((a,b_1,b_2,b_3)=((k-2)n,n-1,n-3,4)\) for every power of two \(n\ge8\). In that example all three smaller sizes are strictly less than \(n\).

**Theorem B (well-separated color classes).** Let \(d\ge3\), \(k\ge d+1\), \(n\ge1\), and let an \((d+1)\)-colored set of \(kn\) points in general position in \(\mathbb R^d\) satisfy (1). Suppose all \(d+1\) color classes are nonempty and well separated, meaning that no hyperplane meets all of their convex hulls. Then there is a partition as in Conjecture 3 of [1]. If a class is empty, the same conclusion holds without the separation assumption by [2].

The geometric hypothesis in Theorem B is a standard strong separation of color classes: every selection of one point from each of their convex hulls is affinely independent. In particular, their ordered transversals have a common orientation. It is not a claim for arbitrary four-colored configurations. Theorem A, in contrast, imposes no separation assumption.

## 2. A balanced bisection with one small color

We use the following intermediate claim for even \(n=2h\). Suppose the color sizes are
\[
a=(k-2)n,\qquad b+c+e=2n,\qquad
0\le b,c,e\le n,\qquad 0<e\le h .
\tag{3}
\]
There is a hyperplane avoiding \(X\) such that each of its open sides has \(a/2\) points of the first color, \(n\) points of the other three colors combined, and at most \(h\) points of each of these three colors.

The following construction is an adaptation of the centered-line and projection argument in the proof of the hamburger theorem [3, Section 2]. Its older balance condition bounds *every* color by the corresponding fraction \(1/d\) of the total, and does not apply directly here: the first color comprises at least half of the points. We use a line specific to (3), and impose both complementary discrete capacity bounds in the rounding.

First replace each point by a ball of radius \(\varepsilon>0\) carrying unit mass with constant density, and use the sums of the balls belonging to the four colors as four absolutely continuous measures. Put
\[
T=(a,b,c,e),\quad P=(a/2,h,h,0),\quad P'=T-P.
\tag{4}
\]
As \(b,c\le n\) and \(b+c=2n-e\), we have \(b,c\ge n-e\ge h\). Thus \(P,P'\) both belong to the closed box \([0,a]\times[0,b]\times[0,c]\times[0,e]\). Each has first coordinate \(a/2\) and three remaining coordinates summing to \(n\), each between \(0\) and \(h\). Consequently every point of the segment \([P,P']\) satisfies these same constraints, and its complement in \(T\) does as well.

An oriented halfspace can be parametrized by \((u,t)\in S^3\subset\mathbb R^3\times\mathbb R\), using
\[
H(u,t)=\{x:u\cdot x+t>0\}.
\]
At \(u=0\) the two poles give the full space and the empty set. Let \(F_\varepsilon(u,t)\in\mathbb R^4\) give the four masses on this side. Compact support and absolute continuity make this map continuous, including at the poles. We have \(F_\varepsilon(-u,-t)=T-F_\varepsilon(u,t)\). Let \(L=\mathbb R(P-T/2)\). It is a one-dimensional subspace because \(e>0\). The map given by the orthogonal projection of \(F_\varepsilon-T/2\) onto \(L^\perp\cong\mathbb R^3\) is continuous and odd. The Borsuk–Ulam theorem gives a zero, hence
\[
F_\varepsilon \in T/2+L.
\]
Since the last coordinate varies from \(0\) at \(P\) to \(e>0\) at \(P'\), the intersection of this line with the mass box is exactly \([P,P']\). In particular these halfspaces split the first color's positive mass exactly in half, so neither pole is a solution.

Now take radii tending to zero and a convergent subsequence of their parameters in the compact sphere. The limiting parameter cannot be a pole: sufficiently near a pole all points and their balls (with bounded radii) lie strictly on one side, contradicting the prescribed first-color mass. Thus the limit is a proper hyperplane \(H\). By passing to a further subsequence we may assume the limiting mass vector \(f\) exists. It belongs to \([P,P']\). Let \(\ell_i\) be the number of points of color \(i\) in the strictly positive side of \(H\) and let \(u_i\) (now an integer count) be that number plus the number of that color on \(H\). Every point off \(H\) contributes exactly zero or one to the limiting mass, so
\[
\ell_i\le f_i\le u_i .
\tag{5}
\]

We choose integer counts for the positive side and assign the boundary points accordingly. The first color must have count \(a/2\), an integer in its interval. For the three other colors, write their respective total sizes as \(B_i\in\{b,c,e\}\) with the corresponding indices. The integer intervals for their positive-side counts are
\[
I_i=[\,\max(\ell_i,B_i-h),\ \min(u_i,h)\,].
\tag{6}
\]
The upper bound ensures at most \(h\) points on the positive side; the lower bound also ensures at most \(h\) on the negative side. By (5) and the segment conditions, all these intervals contain the respective components of \(f\), which sum to \(n\). The intervals have integer endpoints. Their lower endpoints sum to at most \(n\) and upper endpoints sum to at least \(n\), so there exist integer choices from them summing to \(n\) (increase lower endpoints, within the intervals, until the desired sum is reached). This gives a choice among the boundary points of every color, since all the selected counts lie between \(\ell_i\) and \(u_i\).

Finally, general position ensures \(H\) contains at most three points of \(X\), and these points are affinely independent. For any assignment of them to sides, there exists an affine-linear function taking prescribed positive or negative values on them, because evaluation on affinely independent points gives independent linear constraints on the coefficients of an affine function. Add a sufficiently small positive multiple of this function to the defining affine form of \(H\). All points formerly off \(H\) retain their strict signs, and the points on \(H\) receive their prescribed strict signs. Hence the new proper hyperplane avoids \(X\), and the two sides have precisely the chosen counts. Their finite point sets have disjoint closed convex hulls, being contained in opposite open halfspaces. This proves the claim.

## 3. Proof of Theorem A

Use induction on the exponent in \(n=2^s\), \(s\ge0\). For \(n=1\), the two other-color points have different colors by (2), so the single part is colorful. More generally suppose any minority has size \(n\). Merge the other two minority colors, whose sum is \(n\); the resulting three color classes have sizes \((k-2)n,n,n\). By [2, Theorem 4] there is a partition with disjoint convex hulls, each part containing \(k-2,1,1\) points of those merged colors. Each part is three-colorful for the original coloring: its two minority points belong to disjoint original color subcollections. This case includes all possibilities with an empty minority, because the other two then each have size \(n\).

It remains to consider the case where all three minority sizes are strictly less than \(n\). We have \(n\ge4\): for \(n=1,2\) the sum of three strictly smaller nonnegative integers cannot be \(2n\). If \(n=4\), their sum eight forces the sizes \(3,3,2\) in some order. If \(n\ge8\), their minimum is at most \(4\le n/2\). Thus in either case a smallest minority can be used as the color of size \(e\) in (3).

Apply the preceding balanced bisection. Each half has exactly \(kh\) points with \(h=n/2\); its first color has \((k-2)h\) points, its minorities sum to \(2h\), and every minority size is at most \(h\). The distinguished small minority has size at most four in both halves because its entire original size was at most four. Each half is in general position and satisfies the induction hypothesis, including the possible merge case. Apply the induction to both halves. The resulting \(n\) hulls are disjoint within each half, and also between halves by strict separation. This proves Theorem A.

## 4. Combinatorial allocation for Theorem B

Let \(C_i\) be the size of the \(i\)-th color. Call colors with \(C_i\ge n\) large and the remaining ones small. Let \(t\) be the number of large colors and \(r=d+1-t\) the number of small ones. Since \(kn\ge(d+1)n\), at least one color is large. If there are at least \(d-1\) large colors, we can merge to \(d\) colors, each of size at least \(n\): when \(t=d-1\), the two small colors have sum at least \(n\) by (1) with \(j=d-1\); when \(t=d\), merge the sole small color with a large one; when \(t=d+1\), merge any two. Apply [2, Theorem 4] to this coloring (which needs no separation hypothesis). Its \(d\)-colorful parts remain \(d\)-colorful in the original colors.

Now assume \(1\le t\le d-2\), so \(r\ge3\). Let the small color sizes be \(C_1',\ldots,C_r'\), and write \(S=\sum_i C_i'\). The condition on the \(t\) largest colors in (1) gives
\[
(r-1)n=(d-t)n\le S\le r(n-1).
\tag{7}
\]
We will make a combinatorial partition with all \(t\) large colors and exactly \(r-1\) distinct small colors in each part, hence exactly \(d\) colors per part.

Set \(E=S-(r-1)n\). Then \(0\le E<n\). There are nonnegative integers \(e_i\le\lfloor C_i'/2\rfloor\) whose sum is \(E\). Indeed
\[
\sum_i\lfloor C_i'/2\rfloor\ge (S-r)/2\ge S-(r-1)n=E,
\]
where the second inequality follows from \(S\le r(n-1)\le 2(r-1)n-r\). Put \(D_i=C_i'-e_i\), so \(e_i\le D_i\le n\) and
\[
\sum_i D_i=(r-1)n.
\tag{8}
\]
Construct \(n\) preliminary lists of small colors by omitting color \(i\) in exactly \(n-D_i\) lists. These omission numbers are nonnegative integers summing to \(n\); each list omits exactly one small color and contains each other small color once. Thus color \(i\) occurs in exactly \(D_i\) lists.

We assign \(e_i\) additional occurrences of color \(i\) to distinct lists containing that color, with at most one additional occurrence of any color per list. A bipartite matching gives this assignment. On one side put the \(E\) additional occurrences as distinct objects; on the other side put the \(n\) lists; an object's neighbors are the lists containing its color. For a collection of objects of a single color \(i\), there are \(D_i\ge e_i\) neighbors. A collection using at least two colors has all \(n\) lists as neighbors, because a list omits only one color. Hall's condition holds since \(E<n\). All the extra occurrences can therefore be assigned.

Next put one occurrence of each large color into each list. Each list now has \(d\) or \(d+1\) entries, never more than \(k\). All unused color occurrences belong to large colors. Their total number equals the total number of vacancies up to \(k\) in the lists. Fill these vacancies arbitrarily with them. Each completed list has exactly \(k\) entries, represents exactly \(d\) distinct colors, and the overall multiset of entries has precisely the original color multiplicities.

## 5. Geometric realization of the lists

We recall the discrete \(\alpha\)-ham-sandwich theorem. For \(d\) ordered, well-separated nonempty point sets \(P_1,\ldots,P_d\) in \(\mathbb R^d\) in weak general position, and integers \(1\le \alpha_i\le |P_i|\), there is an oriented hyperplane through one point of every \(P_i\) and with exactly \(\alpha_i-1\) of its other points of \(P_i\) on the oriented negative side. Here the negative side of the hyperplane through ordered points \(p_1,\ldots,p_d\) is defined by the negative determinant of the augmented rows \((p_1,1),\ldots,(p_d,1),(x,1)\). Thus the closed negative side contains exactly \(\alpha_i\) points of color \(i\). This is the theorem of Steiger and Zhao [6], with proofs in Borzechowski, Haslebacher, Hoang, Schnider and Weber [7, Definition 2 and Theorem 3]. The latter paper reports a gap in the original inductive proof and supplies two different proofs; we use the theorem as established there.

For a family of \(d+1\) nonempty convex hulls meeting the hypothesis of Theorem B, the determinant of an ordered selection of one point from each hull is nonzero: a vanishing determinant would give a hyperplane meeting them all. Its sign is constant on the connected product of the hulls, by continuity. Each subfamily of \(d\) of them is well separated for the \(\alpha\)-ham-sandwich theorem, since a \((d-2)\)-flat meeting those \(d\) hulls, together with a point of the omitted hull, would lie in a hyperplane meeting all \(d+1\). Equivalently, any selection of one point from each of the \(d\) hulls is affinely independent. These properties are inherited by nonempty subsets. The general position of \(X\) also implies weak general position in every subfamily.

Take the completed lists of Section 4 in any order, and proceed with the remaining points. The next list specifies positive integers \(\alpha_i\) for exactly \(d\) colors, no more than their respective remaining sizes. If the omitted color has no remaining points, order the participating colors arbitrarily. Otherwise, order them so that all determinants with one point from each participating hull followed by a point of the omitted hull have positive sign; this is possible by reversing two participating colors if necessary. Apply [7, Theorem 3] with this order and quotas. For its hyperplane, every omitted-color point is on the positive side, so no such point lies in the closed negative halfspace. The latter halfspace contains precisely the prescribed points of every participating color. No other point can lie on the hyperplane: it already contains one point of each of the \(d\) participating colors, and \(X\) is in general position. A sufficiently small parallel translation toward the positive side moves these selected boundary points to the strictly negative side, leaving all strict signs unchanged. The selected part and all the unselected points now have disjoint closed convex hulls.

Remove the selected part. All further quotas remain available by construction and the separation properties persist on the remaining nonempty hulls. Repeating gives every list as an actual part. At each step the part is strictly separated from every subsequent part, so the final closed hulls are pairwise disjoint. This proves Theorem B.

For a nonvacuity example in every \(d\ge3\), take \(n=d\), any \(k\ge d+1\), one color of size \((k-d+1)n\), and \(d\) small colors each of size \(n-1\). Their sum is \(dn-d=(d-1)n\), and (1) holds: the first \(j<d\) sizes sum to \((k-d+1)n+(j-1)(n-1)\le(k-d+j)n\). There is just one large color, so the simple merging case above does not apply for \(d\ge3\). Place the classes in sufficiently small neighborhoods of the \(d+1\) vertices of a nondegenerate simplex, using a general-position choice of points in each neighborhood. By continuity of the determinant, the neighborhoods can be chosen so that every colorful selection from their convex hulls has the same nonzero orientation, yielding well separation. This example has no bound on \(k\), and other feasible sizes allow arbitrarily large \(n\).

## 6. Scope and reproducibility

These arguments use established cut and equipartition theorems; the new applications here concern the tight-color bisection with complementary capacity constraints, its restricted recursion, and the exact quotas for the well-separated setting. We do not assert a new general \(\alpha\)-ham-sandwich theorem, a full proof of Conjecture 3, or a solution for arbitrary four-colored sets with unrestricted sizes. The remaining original conjecture is explicitly left open.

The accompanying Python 3 program checks finite instances of the segment and rounding construction, the recursion's numerical premises, and the quota allocation. It also checks concrete integer-coordinate geometric bisections and well-separated realizations. These are regression checks of the arguments, not exhaustive verification of the conjecture and not substitutes for the proofs.

This AI-assisted note has been independently checked by two internal AI reviewers. It is not external peer review and makes no claim of absolute priority.

## References

1. A. F. Holmsen, J. Kynčl and C. Valculescu, *Near equipartitions of colored point sets*, Computational Geometry 65 (2017), 35–42. Conjecture 3, Lemmas 4 and 8, Theorems 1–2. [DOI: 10.1016/j.comgeo.2017.05.001](https://doi.org/10.1016/j.comgeo.2017.05.001); [arXiv:1602.02264v5](https://arxiv.org/abs/1602.02264v5).

2. P. V. M. Blagojević, G. Rote, J. K. Steinmeyer and G. M. Ziegler, *Convex Equipartitions of Colored Point Sets*, Discrete & Computational Geometry 61 (2019), 355–363. Theorem 4. [DOI: 10.1007/s00454-017-9959-7](https://doi.org/10.1007/s00454-017-9959-7); [arXiv:1705.03953v2](https://arxiv.org/abs/1705.03953v2).

3. M. Kano and J. Kynčl, *The hamburger theorem*, Computational Geometry 68 (2018), 167–173. Theorem 4, Section 2, and discrete rounding in Section 3. [DOI: 10.1016/j.comgeo.2017.06.012](https://doi.org/10.1016/j.comgeo.2017.06.012); [arXiv:1503.06856v4](https://arxiv.org/abs/1503.06856v4).

4. P. V. M. Blagojević, N. Palić, P. Soberón and G. M. Ziegler, *Cutting a part from many measures*, Forum of Mathematics, Sigma 7 (2019), e37. [DOI: 10.1017/fms.2019.33](https://doi.org/10.1017/fms.2019.33); [arXiv:1710.05118v3](https://arxiv.org/abs/1710.05118v3).

5. E. Roldán-Pensado and P. Soberón, *A survey of mass partitions*, Bulletin of the American Mathematical Society 59 (2022), 227–267. Section 3.2. [DOI: 10.1090/bull/1725](https://doi.org/10.1090/bull/1725); [arXiv:2010.00478v3](https://arxiv.org/abs/2010.00478v3).

6. W. Steiger and J. Zhao, *Generalized Ham-Sandwich Cuts*, Discrete & Computational Geometry 44 (2010), 535–545. Theorem 1 and Definitions 1–4. [DOI: 10.1007/s00454-009-9225-8](https://doi.org/10.1007/s00454-009-9225-8).

7. M. Borzechowski, S. Haslebacher, H. P. Hoang, P. Schnider and S. Weber, *Splitting Sandwiches Unevenly via Unique Sink Orientations and Rainbow Arrangements*, 42nd International Symposium on Computational Geometry (SoCG 2026), LIPIcs 367, 19:1–19:16. Definition 2 and Theorem 3. [DOI: 10.4230/LIPIcs.SoCG.2026.19](https://doi.org/10.4230/LIPIcs.SoCG.2026.19).
