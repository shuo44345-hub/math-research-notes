---
title: "Two structural cases of Corzatt's four-direction lattice line-cover conjecture"
date: "2027-01-01"
---

**Scope.** We prove two sufficient cases of Corzatt's conjecture on minimum-cardinality line covers of finite convex lattice sets in the plane. For sufficiently elongated sets a minimum cover has at most four directions. For sets containing a square lattice grid and lying within a linear margin of its bounding square, we give the exact minimum cardinality and a cover using at most two directions. Both classes include polygons with unbounded optimal covering number for which no all-parallel cover is optimal. The unrestricted conjecture is not resolved.

This is AI-assisted mathematical research with independent internal checks, not external peer review or a claim of absolute priority.

# 1. Statement and background

Let \(S\) be a finite nonempty convex lattice set in the plane. After choosing lattice coordinates we take \(S\subseteq\mathbb Z^2\), with

\[
P=\operatorname{conv}(S),\qquad P\cap\mathbb Z^2=S.
\]

This formulation includes the lattice points of any bounded convex set: its finite lattice-point set is unchanged on passing to its convex hull. Define \(\tau(S)\) to be the least number of affine straight lines whose union contains \(S\). Lines need not have any prescribed directions and may intersect. Parallel lines count as one direction; opposite choices of a direction vector are identified.

Corzatt's conjecture [1] asserts that there is a cover by \(\tau(S)\) lines using at most four directions. Equivalently, if \(S\) is covered by \(n\) lines, then it has a cover by at most \(n\) lines with at most four directions. This is the precise conjecture recorded in [2, Section 10.2, Conjecture 1], [3, Section 2, p. 43], and [4, Section 4.4.1]. The original 1974 dissertation and 1985 conference paper are identified in these sources; we were unable to inspect their original full texts in the access available for this note. The later authoritative statements agree. The problem is also listed as open on Brose's current research page [9].

The number of directions of a minimum cover is not the number of directions of a longest lattice segment. In [3, Theorem 2], a different question concerning maximal lattice diameter is analyzed. In particular, there are at most four lattice diameter directions for a polygon of lattice diameter greater than one. The related lattice-width bound [3, Theorem 3] likewise concerns a different parameter. Neither result determines the directions of an optimal line cover. Our arguments will not rely on those bounds, or on the covering results for continuous planks.

We work in lattice-affine coordinates: an integer translation and a linear change of basis of determinant \(1\) or \(-1\). Such a change preserves lattice-convexity, the number of covering lines and their parallelism. Lengths and spans below are in the chosen coordinate units, not physical distances after a general change of basis.

**Theorem 1 (elongated convex lattice sets).** Suppose that in some lattice-affine coordinates the vertical span of \(P\) is \(w\) and its maximum horizontal chord length is \(L\). If

\[
L\geq \frac{5w}{3}, \tag{1}
\]

then \(S\) has a minimum line cover using at most four directions.

**Theorem 2 (square core with linear margins).** Suppose that \(P\) contains the square \([0,m-1]^2\), where \(m\geq4\) is an integer. Write the extreme coordinate values as

\[
\begin{aligned}
\min_{P}x&=-a_-, &\max_{P}x&=m-1+a_+,\\
\min_{P}y&=-b_-, &\max_{P}y&=m-1+b_+.
\end{aligned} \tag{2}
\]

Here \(a_-,a_+,b_-,b_+\) are nonnegative integers. Assume

\[
a_-+a_+\leq\frac{m-1}{4},\qquad
b_-+b_+\leq\frac{m-1}{4}. \tag{3}
\]

Set

\[
R_x=m+a_-+a_+,\qquad R_y=m+b_-+b_+.
\]

Let \(\varepsilon_y=1\) if \(b_->0\) and \(b_+>0\) and each of the two extreme horizontal levels contains exactly one point of \(S\); let \(\varepsilon_y=0\) otherwise. Define \(\varepsilon_x\) by exchanging the coordinates. Then

\[
\boxed{\tau(S)=\min\{R_y-\varepsilon_y,\ R_x-\varepsilon_x\}.} \tag{4}
\]

There is a cover attaining the minimum in (4) with at most two directions. The same formula applies after any lattice-affine change of coordinates satisfying the hypotheses. The allowed margins in (3) can grow linearly with \(m\).

The proofs of the two theorems are independent. Both use geometric constraints on the number of lattice points on unselected levels, and the second uses a known grid-cover argument followed by an iterative forcing argument for the exterior levels.

# 2. The elongated case

Translate vertically so that the minimum and maximum heights of \(P\) are \(0\) and \(w\). Since \(P\) is a lattice polygon (possibly degenerate), \(w\) is a nonnegative integer. When \(w\leq1\), at most two horizontal lines cover \(S\), so the conclusion is immediate.

Suppose \(w\geq2\). The intersection of \(P\) with each horizontal line at a height \(y\in[0,w]\) is a closed interval; let its length in the \(x\) coordinate be \(\ell(y)\). The length function is concave, by taking convex combinations of the two endpoints of two chords. In particular, at a height \(y_0\) where the maximum \(L\) is attained,

\[
\begin{array}{ll}
\ell(y)\geq Ly/y_0,&0\leq y\leq y_0,\quad y_0>0,\\
\ell(y)\geq L(w-y)/(w-y_0),&y_0\leq y\leq w,\quad y_0<w.
\end{array} \tag{5}
\]

These are also obtained simply by taking convex combinations of the maximal chord and one extreme point at the appropriate end. At an endpoint maximum only one of the two inequalities is needed.

There is a cover by the \(w+1\) horizontal lattice levels. If \(\tau(S)=w+1\), this is a minimum cover of one direction. Otherwise take a minimum cover of \(n=\tau(S)\leq w\) distinct lines, \(h\) horizontal and \(r=n-h\) nonhorizontal. A minimum cover contains no line missing all points of \(S\). Consequently each horizontal line in it selects an integer level.

There are at least

\[
w+1-h\ \geq\ r+1
\]

unselected integer levels, including any levels with no lattice points. Every such level contains at most \(r\) points of \(S\), since each of the nonhorizontal lines can meet it in at most one point. A closed interval of real length at least the positive integer \(r+1\) contains at least \(r+1\) integers. Therefore every unselected level satisfies

\[
\ell(y)<r+1. \tag{6}
\]

By (1), \(L\geq w+1\) when \(w\geq2\); also \(r+1\leq w+1\). Put \(\theta=(r+1)/L\leq1\). From (5), all integer levels satisfying (6) belong to

\[
[0,\theta y_0)\ \cup\ (w-\theta(w-y_0),w].
\]

An interval of the form \([0,z)\) with \(z\geq0\) contains \(\lceil z\rceil\) nonnegative integers; the reflected statement holds at the integer endpoint \(w\). If \(y_0\) is an endpoint, the corresponding zero-length interval is empty. Thus the number of short integer levels is at most

\[
\begin{aligned}
\lceil\theta y_0\rceil+\lceil\theta(w-y_0)\rceil
&< \theta w+2\\
&=(r+1)w/L+2.
\end{aligned} \tag{7}
\]

Combining (6)--(7) with the lower bound \(r+1\) on unselected levels gives

\[
(r+1)(1-w/L)<2. \tag{8}
\]

Under (1), \(1-w/L\geq2/5\), so \(r+1<5\). Hence \(r\leq3\). There is at most one horizontal direction and at most \(r\) other directions. This proves Theorem 1, including the case of empty intermediate integer levels.

# 3. A square core and its exterior levels

## 3.1. The known grid forcing argument

We record the following consequence of an earlier grid-boundary argument, which we use as a tool rather than a new result. The proof using deletion of the selected rows and columns appears in the grid path problem in the discussion by joriki and Naslund [6] and in Keszegh [5, Lemmas 2--3]. The pure skew-line square case is also given in [7, Remark 3]. For affine lines rather than segments the same boundary argument applies directly.

**Grid fact.** A cover of the \(m\times m\) Cartesian grid by fewer than \(2m-2\) lines contains all \(m\) grid-row lines or all \(m\) grid-column lines.

To see this, let \(h\) grid-row lines and \(v\) grid-column lines belong to the cover. If \(h=m\) or \(v=m\), there is nothing to prove. Otherwise delete the selected rows and columns. The uncovered-by-axis-lines portion is a Cartesian grid with

\[
a=m-v\geq1,\qquad b=m-h\geq1
\]

columns and rows, respectively. The spacings of the surviving levels need not be uniform. If \(a,b\geq2\), the boundary of their bounding rectangle contains \(2a+2b-4\) grid points. Every non-axis-parallel line contains at most two such boundary points. Any remaining axis-parallel line of the original cover is outside the core levels and contributes no points of this residual grid. Consequently at least \(a+b-2\) further lines are needed. If \(a=1\) or \(b=1\), every remaining line contains at most one point of the residual grid; at least \(a+b-1\) further lines are needed. In all cases the total is at least

\[
h+v+a+b-2=2m-2.
\]

This proves the grid fact. The statement concerns only the core grid, with no restriction on where other lines of the cover may extend.

## 3.2. The exterior-level forcing argument

Consider the square core of Theorem 2. All horizontal integer levels between the extreme values in (2) are nonempty on \(S\). Indeed the levels in the core are nonempty. If the upper exterior height \(T=b_+\) is positive, choose an extreme lattice point at height \(m-1+T\). Take the convex hull of this point and the top edge of the core square. At height \(m-1+j\) with \(1\leq j<T\), the resulting chord lies in \(P\) and has length

\[
(m-1)(1-j/T)\ \geq\ (m-1)/T\ \geq4. \tag{9}
\]

The final inequality follows from (3). Every such interior exterior level contains lattice points, and the extreme level contains the chosen lattice point. The analogous argument holds for the lower exterior levels and for the two vertical sides. Thus \(R_y\) and \(R_x\) are the actual numbers of nonempty horizontal and vertical integer levels, not merely bounding-box counts.

A horizontal level cover or a vertical level cover gives

\[
\tau(S)\leq\min(R_y,R_x)\leq m+(m-1)/4<2m-2\qquad(m\geq4). \tag{10}
\]

Take any minimum line cover of \(S\). By the grid fact it contains either the full horizontal or the full vertical family of core lines. We analyze the horizontal case; interchanging the coordinates gives the vertical case.

Let the original exterior heights be \(T_-=b_-\) and \(T_+=b_+\). A side with \(T_i=0\) has no exterior levels. Initially the \(m\) horizontal core lines belong to the cover. Suppose we have identified some additional horizontal lines of the cover, starting at the innermost exterior levels of each side and proceeding outward, with no gaps on either side. Let \(h_i\) be the number of remaining exterior levels on side \(i\). They are the outermost \(h_i\) levels of that side. Write

\[
s=h_-+h_+,\qquad p=|\{i:h_i>0\}|.
\]

Thus \(0\leq p\leq2\) and \(h_i\leq T_i\). We have identified \(m+(T_-+T_+)-s=R_y-s\) distinct horizontal lines of the cover. Since its total cardinality is at most \(R_y\), its remaining line budget is at most \(s\).

For an active side \(i\), the innermost remaining exterior level lies at distance \(T_i-h_i+1\) from the core. Convexity from the core edge to an extreme lattice point on that side bounds its real horizontal chord length below by

\[
L_i=\frac{(m-1)(h_i-1)}{T_i}. \tag{11}
\]

This bound is zero when \(h_i=1\); it is used only for sides with \(T_i\geq h_i>0\). If some \(h_i\geq2\), then \(s\geq p+1\). Taking the weighted average of the bounds (11) over active sides, with positive weights \(T_i\), gives

\[
\max_{i:h_i>0} L_i
\ \geq\
\frac{(m-1)(s-p)}{\sum_{i:h_i>0}T_i}
\ \geq\ 4(s-p)
\ \geq\ s+1. \tag{12}
\]

The second inequality is (3); the last follows from \(p\leq2\) and \(s\geq p+1\), because \(4(s-p)-(s+1)=3s-4p-1\geq2-p\).

Choose an active side attaining a bound at least \(s+1\). It necessarily has \(h_i\geq2\), since \(L_i=0\) when \(h_i=1\). Its innermost remaining exterior level contains at least \(s+1\) lattice points by the closed-interval count. None is covered by the already identified horizontal lines. If its own horizontal line did not belong to the cover, each of the at most \(s\) remaining lines would cover at most one of its lattice points. That is impossible. Hence this horizontal line is forced. Decrease the chosen \(h_i\) by one and repeat.

The process terminates, since \(s\) decreases, with \(h_i\in\{0,1\}\). For an originally nonzero exterior height, \(h_i=1\) at termination: only nonextreme levels were forced at each step.

There are now at most two extreme levels left uncovered by the identified horizontal lines. Each is nonempty when present. One such level needs exactly one extra line. Two such levels can be covered by one line if and only if each contains exactly one lattice point: a horizontal line containing two different points of either level cannot meet the other level, whereas distinct singleton points can be joined by one line. Otherwise the two levels need two lines, and their own horizontal lines suffice.

It follows that every minimum cover containing the horizontal core family has at least \(R_y-\varepsilon_y\) lines. The explicit construction covering all levels horizontally, except joining the two extreme singleton points by one line when \(\varepsilon_y=1\), attains \(R_y-\varepsilon_y\) and uses at most two directions. The vertical analogue gives \(R_x-\varepsilon_x\). Since (10) and the grid fact require one of the two core families in any minimum cover, taking the smaller of the two numbers proves (4) and Theorem 2.

# 4. Two unbounded families where one direction is insufficient

## 4.1. An elongated quadrilateral

For an integer \(j\geq2\), take

\[
P_j=\operatorname{conv}\{(0,0),(-5j,j),(5j,j),(1,3j)\}.
\]

The vertical span is \(w=3j\), and the maximum horizontal chord length is \(L=10j\), at height \(j\). The horizontal chord lengths interpolate linearly from zero at height \(0\) to \(10j\) at height \(j\), and then linearly to zero at height \(3j\). Every intermediate integer level has length at least five and thus at least five lattice points. Both extreme levels are singletons.

Let \(S_j=P_j\cap\mathbb Z^2\). The \(w-1\) interior horizontal lines plus the line joining the two extreme points give a cover by \(w\) lines. To show optimality, suppose a minimum cover has \(n<w\) lines. As \(L\geq3w\), inequality (8) gives \(r\leq1\). If \(r=0\), the \(w+1\) nonempty levels cannot all be covered. If \(r=1\), at least \(w+1-h\geq r+2=3\) unselected levels would need to contain at most one point apiece, but only the two extreme levels do. Hence

\[
\tau(S_j)=w=3j.
\]

A horizontal parallel cover requires \(w+1\) lines, and a nonhorizontal parallel cover requires at least \(10j+1\) lines to cover the points of the central horizontal chord. Thus an optimum genuinely needs two directions here. No symmetry of the polygon has been assumed.

## 4.2. A square with four offset tips

For integers \(m\geq9\) and \(1\leq t\leq(m-1)/8\), define

\[
\begin{aligned}
P_{m,t}=\operatorname{conv}\bigl(&[0,m-1]^2\ \cup\\
&\{(1,m-1+t),(2,-t),(-t,1),(m-1+t,2)\}\bigr).
\end{aligned}
\]

Here each of the four exterior heights is \(t\). Conditions (2)--(3) hold, and all four extreme coordinate levels are singletons. Theorem 2 gives

\[
\tau(P_{m,t}\cap\mathbb Z^2)=m+2t-1. \tag{13}
\]

The horizontal and vertical covers using parallel lines alone each need \(m+2t\) lines. A cover using any other single direction needs at least \(2m-1\) lines just on the square core: a nonzero normal \((u,v)\) to the lines has both coordinates nonzero, and the projection values on that core are the sumset of the two sets

\[
\{ui:0\leq i<m\},\qquad \{vj:0\leq j<m\}.
\]

Two finite real subsets each of size \(m\) have a sumset of size at least \(2m-1\), by ordering their elements and adding along a path from the two minima to the two maxima with one index increasing at a time. Each fixed parallel line realizes just one projection value. As \(2m-1>m+2t-1\), no single direction suffices for an optimum. The horizontal extreme singleton points lie in different columns, so even their row supports are not nested in the displayed axes. The same is true for the two vertical extremes. This is not solely a nested-row construction. Taking \(t=\lfloor(m-1)/8\rfloor\) shows that the allowed margin grows linearly and the optimal cover number tends to infinity.

# 5. Verification, provenance, and limits

The accompanying standalone Python program uses exact integer and rational geometry. It checks convex hull lattice points, horizontal chord lengths, the exact covering numbers and bounded-direction witnesses in small instances by finite line-mask search, and the explicit witnesses and forcing bounds in larger examples. Every line containing two or more distinct lattice points of the finite set is determined by a pair of points, so the finite searches are exhaustive for the particular tested instances, with singleton horizontal lines also included. These tests do not replace the proofs for unbounded sizes.

We credit the complete rectangular-grid boundary and selected-row/column removal argument to the earlier sources [5--7], rather than treating the grid fact as a new theorem. The new application for Theorem 2 is the iterative convex-cap forcing estimate (12) and its exact optimum formula (4). Theorem 1 is the short-level count (7)--(8) for elongated lattice polygons. The prior continuous plank inequalities and lattice-diameter/width results do not by themselves provide these directional optimum statements.

A bounded normal GitHub-first and scholarly check found related but distinct work. In particular, the public source for Snellman's 2026 manuscript [8] discusses Corzatt's finite convex problem while studying coverings of the infinite integer plane with restrictions on intersections. The Brose--De Loera--Lopez-Campos--Torres lattice-diameter manuscript [9] concerns diameter segments and discrete Borsuk partitions, not minimum line covers. No matching result for (1) or (3)--(4) was found in this bounded check. This is not an absolute-priority determination. The proofs give only the two stated classes; they do not cover general planar convex lattice sets.

# References

[1] C. E. Corzatt, *Some extremal problems of number theory and geometry*, Ph.D. dissertation, University of Illinois at Urbana-Champaign, 1974; *Covering convex sets of lattice points with straight lines*, Congressus Numerantium 50 (1985), 129--135. Bibliographic attribution and conjecture as reproduced in [2--4]; original full texts were not accessible in our bounded check.

[2] P. Brass, W. Moser and J. Pach, *Research Problems in Discrete Geometry*, Springer, 2005, Section 10.2, p. 422, Conjecture 1. (The statement and examples concern minimum line covers, not the separate parallel-cover question.)

[3] I. Bárány and Z. Füredi, *On the lattice diameter of a convex polygon*, Discrete Mathematics 241 (2001), 41--50. DOI: <https://doi.org/10.1016/S0012-365X(01)00145-5>; author copy <https://www.renyi.hu/~barany/cikkek/84.pdf>, Section 2 and Theorems 2--3.

[4] W. Verreault, *Plank theorems and their applications: A survey*, Bulletin of the London Mathematical Society 58(1) (2026), e70230 (first published 9 November 2025), Section 4.4.1 and reference [39]. DOI: <https://doi.org/10.1112/blms.70230>.

[5] B. Keszegh, *Covering Paths and Trees for Planar Grids*, Geombinatorics Quarterly 24(1) (2014), 5--10. Author version <https://real.mtak.hu/15175/1/coveringpathgrid01.pdf>, Lemmas 2 and 3; <https://arxiv.org/abs/1311.0452>. The deletion of axis-aligned rows and columns and the boundary count of the non-unit residual grid are precisely the ingredients of the grid fact.

[6] joriki and E. Naslund, answers to *Not lifting your pen on the n x n grid*, Mathematics Stack Exchange, 24 and 26 February 2011, respectively. <https://math.stackexchange.com/questions/23193/not-lifting-your-pen-on-the-n-times-n-grid/23597> and <https://math.stackexchange.com/questions/23193/not-lifting-your-pen-on-the-n-times-n-grid/23884>. Earlier public versions of the grid-boundary/deletion argument used for a covering-path question.

[7] A. Bishnu, M. Francis and P. Majumder, *Curves, points, incidences and covering*, Discrete Mathematics & Theoretical Computer Science 28:3 (2026), no. 1, Remark 3, p. 4. DOI: <https://doi.org/10.46298/dmtcs.16899>; <https://arxiv.org/abs/2507.21758v4>. The square covered solely by skew lines is a prior special case of the grid-boundary bound.

[8] J. Snellman, *On the directions occurring in lattice-line coverings of the integer plane*, LiTH-MAT-R 2026:02 (2026), DOI: <https://doi.org/10.3384/LiTH-MAT-R-2026-02>. Public manuscript source read at fixed GitHub commit 3b9207c03d9dc146f393f68bcb683bbc4583979a, AlexenderSokolov/cross-theory-formal-database, editable-corpus/sources/208343/source0.tex. It explicitly distinguishes Corzatt's finite line-cover question from its infinite, crossing-avoidance setting.

[9] A. E. Brose, J. A. De Loera, G. Lopez-Campos and A. J. Torres, *On Lattice Diameter Segments and A Discrete Borsuk Partition Problem*, <https://arxiv.org/abs/2508.20009v1>. The public manuscript source was also read at the same fixed GitHub commit as [8], editable-corpus/sources/183995/source0.tex. See Brose's research page <https://sites.google.com/ucdavis.edu/anouk-brose/research> (open problem on Corzatt's covering).
