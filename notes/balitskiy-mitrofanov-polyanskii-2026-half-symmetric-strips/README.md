---
title: "Half-symmetric planar Viterbo bounds from three strip directions"
date: "2 January 2027"
---

# Abstract

We establish the half-symmetric planar Ekeland–Hofer–Zehnder volume–capacity inequality
$$
|K|\,|Q|\ge \frac{c_{\mathrm{EHZ}}(K\times Q)^2}{2}
$$
when $K$ is centrally symmetric and the sides of the convex polygon $Q$ use at most three directions, counting parallel sides as one direction. This includes general asymmetric hexagons formed by cutting two opposite corners of a parallelogram. In the language of Balitskiy, Mitrofanov and Polyanskii's Question 4.4 (2026), the proof treats all such norms, not only regular or affinely regular polygons. The argument uses the forced polar of the difference body, a translated triangle, a mixed-area constraint and an elementary polynomial inequality. We give a general weighted support certificate, a strict rational pentagon example with four undirected side directions, and a quantitative shared-support extension to convex bodies with arbitrarily many side directions. In our examples the difference-polar test alone falls strictly below the target, so the triangle contribution is essential to these certificates. This is a partial result on the half-symmetric question and not a claim for all convex bodies or all symplectic capacities.

# 1. Problem and conventions

For a convex body $Q\subset\mathbb R^2$, its support function is
$$
h_Q(u)=\max_{p\in Q}\langle u,p\rangle.
$$
Use $|\cdot|$ for planar area. By $c(K\times Q)$ we mean only the Ekeland–Hofer–Zehnder capacity of the Lagrangian product, with the position and momentum coordinates paired by the standard symplectic form. The capacity of this product equals the shortest generalized periodic Minkowski billiard length in $K$ for the norm given by $h_Q$; its normalization is as in [1, Definition 2.4 and Theorem 2.5] and [4, 5].

The planar volume–capacity inequality considered here is
$$
|K|\,|Q|\ge \frac{c(K\times Q)^2}{2}.
$$
Viterbo's original conjecture [2] in complete generality is false, by Haim-Kislev and Ostrover's four-dimensional counterexample [3]. Both planar factors in that regular-pentagon counterexample are nonsymmetric. Balitskiy, Mitrofanov and Polyanskii [1, §4.5, Question 4.4] isolate the still meaningful half-symmetric question, where $K$ is centrally symmetric and $Q$ is arbitrary.

The covering formulation of [1, Theorems 2.3 and 2.5] is especially useful: for arbitrary convex planar $Q$, the condition $c(K\times Q)\ge1$ is equivalent to the existence of a translate into $K$ for every closed curve of $Q$-length one. A closed polygonal curve with successive edges $u_i$ has length $\sum_i h_Q(u_i)$. Translating $Q$ does not change this sum, since $\sum_i u_i=0$. Thus it is harmless to translate $Q$ to contain the origin in its interior if needed. Moreover [1, Theorem 3.3] reduces the covering requirement for polygonal $Q$ to its finite collection of $Q$-normal triangles and degenerate segments, defined by outward normal directions and unit $Q$-perimeter in [1, Definition 3.2].

For a centrally symmetric translative cover the authors' Question 4.4 asks equivalently whether the convex hull of the specified origin-centered tight hexagons and segments has area at least
$$
\frac{1}{2|Q|}.
$$
The reciprocal in this normalization is important.

We will prove inequalities at the unit-cover scale, that is for centrally symmetric $K$ with $c(K\times Q)\ge1$. By translation we can assume $K=-K$. For fixed $Q$ the capacity scales linearly when $K$ is dilated, as follows from the billiard-length characterization, so for arbitrary $K$ we apply the unit-cover result to $K/c(K\times Q)$. The desired inequality follows if every centrally symmetric unit cover has area at least $1/(2|Q|)$. Likewise, replacing $Q$ by an invertible linear image $LQ$ and $K$ by the inverse-transpose image $L^{-T}K$ preserves the area product and all corresponding closed-loop lengths, since
$$
h_{LQ}(L^{-T}u)=h_Q(u).
$$
We will use affine coordinates and this conjugate change of variables.

**Theorem 1 (three directions).** If $Q$ is a full-dimensional convex planar polygon with sides parallel to at most three unoriented directions, and $K$ is any centrally symmetric planar convex body, then
$$
|K|\,|Q|\ge \frac{c(K\times Q)^2}{2}.
$$

The triangle and quadrilateral cases of this statement were already known for arbitrary $K$, as are all affinely regular hexagons [1, Theorem 1.2 and §4]. Both centrally symmetric factors are covered by the classical planar Mahler inequality and its symplectic interpretation [1, p. 18, footnote 4; 4]. The genuinely asymmetric six-sided portion of Theorem 1 is the principal new scope of the note. Public claims for affine images of regular odd polygons and for truncated squares are separately debited below.

# 2. Two general tools: a forced polar and mixed area

Let $Q$ be any planar convex body and $K=-K$ a unit cover. The polar of a body $D$ containing zero in its interior is denoted
$$
D^\circ=\{u:\ h_D(u)\le1\}.
$$
The difference body of $Q$ is $Q-Q$, a centrally symmetric convex body. Put
$$
P=\tfrac12(Q-Q)^\circ.
$$
Then $P\subseteq K$. Indeed, a closed curve that follows a segment with displacement $u$ and then returns has length
$$
h_Q(u)+h_Q(-u)=h_{Q-Q}(u).
$$
For each $u$ with $h_{Q-Q}(u)=1$, some translate of that segment lies in $K$. Taking the difference of its endpoints, and using $K-K=2K$, gives $u/2\in K$. Convexity and the points of equality in every direction give the whole inclusion. In particular, the segment-only test
$$
|Q|\,|P|\ge\tfrac12
$$
is sufficient for the half-symmetric inequality. It does not hold for all $Q$.

We also use the ordinary planar mixed-area inequality. If a polygon $P$ is contained in a convex body $K$, and the counterclockwise edge vectors of $P$ have outward normals $n_i$ obtained by rotating each edge vector by $90$ degrees clockwise (so $|n_i|$ equals the edge length), then
$$
|K|\ge V(P,K)=\tfrac12\sum_i h_K(n_i).
$$
Here $V$ is mixed area in the convention $V(P,P)=|P|$, with this inequality following by monotonicity in its first argument. This is also directly the cap-area method of [1, Lemma 7.1]: take one support point of $K$ for each edge of $P$ and form the triangles from those points to the edges. The caps outside $P$ have disjoint interiors and total area at least $\tfrac12\sum_i(h_K(n_i)-h_P(n_i))$. Adding $|P|=\tfrac12\sum_i h_P(n_i)$ yields the bound. For a nonpolygonal $K$, use the convex polygon inside $K$ formed by $P$ and the finitely many chosen supporting points; it has the same support values in these directions. Subdivision of a collinear side is harmless, because the rotated edge vectors along that supporting line are positive multiples of each other and their contributions add.

If $P=-P$ and $K=-K$, choose one $n_i$ from each opposite edge pair, with index $i$ now running over those pairs. The inequality becomes
$$
|K|\ge \sum_i h_K(n_i),\qquad
|P|=\sum_i h_P(n_i).
$$

# 3. Three strips: proof of Theorem 1

## 3.1. Coordinates and the forced hexagon

Suppose first that the polygon $Q$ has three distinct unoriented side directions. By an affine coordinate choice we may make these directions parallel to the axes and to the line of slope minus one: if two normal directions form a basis, the third has two nonzero coefficients in that basis, which can be absorbed into a rescaling of the axes. Take the coordinate minima to be zero, their maxima $A,B>0$, and the extrema of the sum of the two coordinates to be $s$ and $A+B-t$. The polygon is exactly the intersection of the three strips
$$
Q=\{(r_1,r_2):0\le r_1\le A,\quad 0\le r_2\le B,\quad
s\le r_1+r_2\le A+B-t\}.
$$
In fact all of its defining side halfplanes are among those six, and adding supporting halfplanes at any missing opposite direction does not change the polygon. Because the extrema of the individual coordinates are attained, the clipped-corner sizes satisfy
$$
0\le s,t\le\min(A,B).
$$
Full dimensionality gives $s+t<A+B$. Central inversion, followed by translation, interchanges the two clipped corners and preserves the half-symmetric problem, so assume $s\ge t$. This description also works for two directions (a parallelogram, with both extra cuts redundant), already an old case.

By a common positive dilation of $Q$ and the reciprocal dilation of $K$, normalize $A+B-s=1$. Set
$$
x=1-A,\qquad y=1-B,\qquad z=t,\qquad
q=1-x-y-z=s-t,\qquad C=1-z.
$$
Here $x,y,z,q\ge0$ with $x+y+z+q=1$, since $s\le A,B$, and $A,B,C>0$. The total width in the diagonal direction $(1,1)$ is
$$
A+B-s-t=1-t=C.
$$
The two corner removals have areas $s^2/2$ and $t^2/2$, even when one corner cut is degenerate. Thus
$$
|Q|=AB-\tfrac12(s^2+t^2)=\frac{1-x^2-y^2-z^2}{2}.
$$

The three back-and-forth segments of displacements $(1/A,0)$, $(0,1/B)$ and $(1/C,1/C)$ each have $Q$-length one, by the corresponding widths. Therefore the symmetric unit cover $K$ contains
$$
P=\operatorname{conv}\left\{
\pm\left(\frac{1}{2A},0\right),\
\pm\left(0,\frac{1}{2B}\right),\
\pm\left(\frac{1}{2C},\frac{1}{2C}\right)
\right\}.
$$
This uses only the segment implication in Section 2.

The widths satisfy the triangle inequalities $|C-A|\le B$, $|C-B|\le A$ and $|A-B|\le C$, also evident from their being directional widths of $Q$. Write the first-quadrant vertices of $P$ in boundary order as $(1/(2A),0)$, $(1/(2C),1/(2C))$ and $(0,1/(2B))$, followed by their negatives in the same order. The inequalities just stated ensure this really is a convex boundary, allowing collinear adjacent sides. The normals to its three successive segments, scaled to have support value $1/2$ at the specified segment, are
$$
v_1=(A,C-A),\qquad
v_2=(C-B,B),\qquad
v_3=(-A,B).
$$
For example $v_1$ has scalar product $1/2$ with the first two vertices and scalar product of absolute value at most $1/2$ with the third because $|C-A|\le B$. The other two are checked in exactly the same way. Hence $h_P(v_i)=1/2$ and
$$
|P|=\frac{A+B+C}{4ABC}.
$$

The rotated edge vectors themselves are $v_1/(2AC)$, $v_2/(2BC)$ and $v_3/(2AB)$, together with their negatives. This follows by subtracting adjacent vertices and rotating clockwise. Applying the mixed-area bound gives
$$
|K|\ge V(P,K)=
\frac{h_K(v_1)}{2AC}+
\frac{h_K(v_2)}{2BC}+
\frac{h_K(v_3)}{2AB}.
$$
If there are collinear segments, they may simply be merged or left subdivided as explained in Section 2. Thus the formula includes the boundary cases directly.

## 3.2. The triangle forces a support excess

In normalized coordinates the triangle with ordered vertices
$$
T=(0,0)\ \longrightarrow\ (1,0)\ \longrightarrow\ (1,1)\
\longrightarrow\ (0,0)
$$
has $Q$-perimeter
$$
h_Q(1,0)+h_Q(0,1)+h_Q(-1,-1)=A+B-s=1.
$$
In particular some translate $T+u$ is contained in $K$ by the all-closed-curves characterization in Section 1. We do not need to assume the corresponding sides of $Q$ are nondegenerate.

Because $K=-K$, it also contains $-T-u$. Using just the indicated vertices of these two triangles yields
$$
\begin{aligned}
h_K(v_1)&\ge -\langle v_1,u\rangle,\\
h_K(v_2)&\ge C+\langle v_2,u\rangle,\\
h_K(v_3)&\ge A-\langle v_3,u\rangle .
\end{aligned}
$$
Define the nonnegative coefficients
$$
\alpha=B(q+2y),\qquad
\beta=A(q+2x),\qquad
\gamma=C(q+2z).
$$
A direct two-coordinate calculation yields the balanced vector identity
$$
\alpha v_1-\beta v_2+\gamma v_3=0.
$$
For instance, the three coefficients can also be obtained by taking the corresponding signed determinants of pairs of the $v_i$. Multiplying the previous support inequalities by $\alpha,\beta,\gamma$ and summing cancels the translate, and so
$$
\alpha h_K(v_1)+\beta h_K(v_2)+\gamma h_K(v_3)
\ge \beta C+\gamma A=2ABC.
$$

Put $\delta_i=h_K(v_i)-1/2\ge0$, since $K$ contains $P$. Subtracting the baseline support values from the balanced constraint gives
$$
\alpha\delta_1+\beta\delta_2+\gamma\delta_3
\ge 2ABC-\tfrac12(\alpha+\beta+\gamma)
=\frac{q^2-4xyz}{2}.
$$
The last equality is a direct expansion using $q=1-x-y-z$. It remains valid even when the right hand side is negative.

Let $M=\max(x,y,z)$ and $L=q+2M>0$. Since
$$
\begin{aligned}
\alpha&\le \frac{2ABC L}{2AC},\\
\beta&\le \frac{2ABC L}{2BC},\\
\gamma&\le \frac{2ABC L}{2AB},
\end{aligned}
$$
and all $\delta_i$ are nonnegative, the mixed-area excess over $P$ is at least $(q^2-4xyz)/(4ABC L)$. Using the area of $P$ and $A+B+C=2+q$ we obtain the quantitative bound
$$
|K|\ge
\frac{2+q+(q^2-4xyz)/(q+2M)}{4ABC}.
$$

## 3.3. A polynomial inequality

We now prove that this lower bound is at least $1/(1-x^2-y^2-z^2)$, which is exactly $1/(2|Q|)$. All the denominators are positive for the full-dimensional polygon. Multiplying them out, it is enough to show
$$
F=(1-x^2-y^2-z^2)
\bigl((2+q)(q+2M)+q^2-4xyz\bigr)
-4(1-x)(1-y)(1-z)(q+2M)\ge0.
$$

The expression is symmetric in $x,y,z$, so assume $x=M$. Let $u=y+z$ and $v=yz$. Then $q=1-x-u$, $0\le v\le u^2/4$, and
$$
0\le u\le\min(2x,1-x)\le\tfrac23.
$$
Substitution and expansion of $F$ give the identity
$$
\begin{aligned}
F={}&2uq\bigl((1-u)^2+x^2\bigr)\\
&+4v\bigl((1-u)^2+x^3+x^2-x+xu^2-2xv\bigr).
\end{aligned}
$$
The first term is nonnegative. By $v\le u^2/4$, the expression in the second parentheses is at least
$$
f_x(u)=(1-u)^2+x^3+x^2-x+\tfrac{x}{2}u^2.
$$
For fixed $0\le x\le1$, the derivative of $f_x$ with respect to $u$ is $(2+x)u-2\le0$ on the indicated interval, using $u\le2/3$. Its minimum there occurs at the largest possible $u$.

If $0\le x\le1/3$, the maximum allowed $u$ is $2x$, and
$$
f_x(2x)=(3x-1)(x^2+2x-1)\ge0
$$
because both factors are nonpositive. If $1/3\le x\le1$, the maximum is $1-x$, and
$$
f_x(1-x)=\tfrac{x}{2}(3x-1)(x+1)\ge0.
$$
Thus the second term in the identity is also nonnegative, proving $F\ge0$. It follows that every centrally symmetric unit cover of $Q$ has area at least $1/(2|Q|)$. Undoing the normalization proves Theorem 1.

# 4. Strict asymmetric sixgon and outer-strip extension

Let the six-sided polygon in unnormalized coordinates be
$$
Q_0=[0,1]^2\cap\{9/10\le r_1+r_2\le19/10\}.
$$
Its area is
$$
|Q_0|=1-\tfrac12((9/10)^2+(1/10)^2)=59/100.
$$
Its three directional widths are all one. It is not centrally symmetric: the midlines of the horizontal and vertical support pairs would force a symmetry center $(1/2,1/2)$, whereas the midpoint of the diagonal support values is $7/5$, not one. It has two genuine, unequal clipped corners and is neither a quadrilateral nor a polygon with one cut corner.

The forced polar $P_0=\tfrac12(Q_0-Q_0)^\circ$ has vertices
$$
(1/2,0),\ (1/2,1/2),\ (0,1/2),\
(-1/2,0),\ (-1/2,-1/2),\ (0,-1/2).
$$
To verify the equality with the forced polar, note that Minkowski addition of the polygons $Q_0$ and $-Q_0$ preserves their collection of side directions, and the difference body has width-support bounds $|r_1|\le1$, $|r_2|\le1$, $|r_1+r_2|\le1$. These are its supporting halfplanes in all its side directions. Alternatively the equality follows by taking the convex hull of the 36 vertex differences and testing the polar constraints, as in the companion code. Therefore $|P_0|=3/4$. The segment-only area product is
$$
|Q_0|\,|P_0|=\frac{177}{400}<\tfrac12.
$$
The stronger bound in Section 3.2 evaluates as follows. Scaling the norm polygon by $10/11$ normalizes its larger-corner triangle. The normalized parameters are $x=y=z=1/11$ and $q=8/11$; the mixed bound gives normalized cover area at least $11/10$. Scaling the cover back by $10/11$ gives
$$
|K|\ge\frac{10}{11},
\qquad |Q_0|\,|K|\ge\frac{59}{110}>\tfrac12.
$$
This strict example exhibits the gain from the triangle.

There is also an extension beyond three side directions.

**Corollary 2 (shared six supports).** Suppose $Q\subseteq Q_0$ is any full-dimensional convex body meeting all six supporting lines of $Q_0$. If $|Q|\ge11/20$, then the half-symmetric planar Viterbo inequality holds for $K\times Q$ for every centrally symmetric $K$.

Indeed, the six specified support values of $Q$ and $Q_0$ agree exactly. Consequently the same three back-and-forth segments and the same (scaled) triangle used for $Q_0$ still have $Q$-length one. The all-closed-curves covering equivalence [1, Theorems 2.3 and 2.5] holds for arbitrary convex $Q$, not just polygons, and thus still implies that a symmetric unit cover contains those three centered segments and a translate of that triangle. The proof of Section 3.2 uses only these necessary containment conditions and the corresponding support values, and remains unchanged. It yields $|K|\ge10/11$ for a unit cover. Multiplication by $|Q|\ge11/20$ proves the result at that scale. Notice that this does not assume $Q-Q=Q_0-Q_0$, which would generally be false after adding side directions.

This corollary gives explicit asymmetric polygons of arbitrarily large numbers of side directions for which the segment-only test fails. Fix $\varepsilon=1/1000$ and any positive integer $N$. Replace the corner $(1,0)$ of $Q_0$ by the convex polygonal chain of vertices
$$
(1-\varepsilon t,\ \varepsilon(1-t)^2),
\qquad t=j/N,\quad j=0,\ldots,N,
$$
connecting $(1,\varepsilon)$ to $(1-\varepsilon,0)$, and keep all the other original vertices. Denote the resulting convex polygon by $Q_N$.

For verification of the geometry, in terms of $p=1-r_1$ the chain is the piecewise-linear interpolation of the convex decreasing quadratic $r_2=\varepsilon(1-p/\varepsilon)^2$, extended by the function zero for $p\ge\varepsilon$. The epigraph clipped to $Q_0$ is convex. Consecutive slopes along the quadratic interpolation are strictly increasing in the variable $p$, so all chain vertices are active and the polygon has exactly $6+N$ sides. Its original six support lines still contain segments. The added $N$ sides have distinct positive slopes in the original coordinates, whereas the original sides have slopes zero, infinity and minus one; thus the number of directions is unbounded. The removed region is contained in a corner square of area $\varepsilon^2$, and
$$
|Q_N|\ge \frac{59}{100}-\varepsilon^2>\frac{11}{20}.
$$
Sharing all six supports also excludes a center of symmetry for $Q_N$ by the preceding midline argument.

To check failure of the segment-only test uniformly, let $d=(3/4,3/4)$ and $\rho=249/250$. The homothetic copy $\rho Q_0+(1-\rho)d$ lies inside $Q_0$ and has first coordinate at most
$$
\rho+(1-\rho)\tfrac34=1-\varepsilon.
$$
It therefore lies wholly in the part left unmodified by the corner cuts, so it is contained in $Q_N$. Subtracting this body from itself shows
$$
Q_N-Q_N\supseteq\rho(Q_0-Q_0),
$$
and hence its forced polar $P_N=\tfrac12(Q_N-Q_N)^\circ$ lies in $\rho^{-1}P_0$. This gives the uniform exact comparison
$$
|Q_N|\,|P_N|
\le |Q_0|\,\rho^{-2}|P_0|
=\frac{177}{400}\left(\frac{250}{249}\right)^2
=\frac{36875}{82668}<\tfrac12.
$$
Thus every $Q_N$ fails the segment-only sufficient condition while satisfying the stronger mixed-area certificate. This is an analytic unbounded family; the code's small choices of $N$ are illustrative exact checks of the formulas.

# 5. A weighted support criterion and a strict pentagon

The preceding method has a simple general form. For a polygonal $Q$, its forced polar $P=\tfrac12(Q-Q)^\circ$ is a symmetric polygon. Use one outward rotated edge vector $n_i$ from each opposite edge pair of $P$. Take any finite collection of closed polygonal curves $T_j$ of $Q$-length one (we also use $T_j$ to denote their respective convex hulls). Suppose weights $\lambda_{ji\sigma}$, with $\sigma\in\{-1,1\}$, satisfy
$$
\begin{gathered}
\lambda_{ji\sigma}\ge0,\qquad
\sum_{j,\sigma}\lambda_{ji\sigma}\le1\quad\text{for every }i,\\
\sum_{i,\sigma}\lambda_{ji\sigma}\,\sigma n_i=0
\quad\text{for every }j .
\end{gathered}
$$

**Proposition 3 (weighted support certificate).** Every centrally symmetric unit $Q$-cover $K$ satisfies
$$
|K|\ge
|P|+\sum_{j,i,\sigma}\lambda_{ji\sigma}
\bigl(h_{T_j}(\sigma n_i)-h_P(n_i)\bigr).
$$
In particular weights and curves for which the right hand side is at least $1/(2|Q|)$ certify the half-symmetric inequality for that $Q$.

To prove the proposition, choose a translation $u_j$ placing each $T_j$ in $K$. Convexity and the closed-loop cover condition guarantee this. Because $K$ is centrally symmetric, $h_K(n_i)=h_K(\sigma n_i)$, and therefore
$$
h_K(n_i)\ge h_{T_j}(\sigma n_i)
+\langle \sigma n_i,u_j\rangle .
$$
After multiplication by the nonnegative weights, the sum of all translation terms for each fixed $j$ vanishes by its balanced vector condition. In each edge pair use the remaining fraction $1-\sum_{j,\sigma}\lambda_{ji\sigma}$ on the inequality $h_K(n_i)\ge h_P(n_i)$, which follows from $P\subseteq K$. Summation gives the asserted lower bound by the mixed-area formula of Section 2. Thus this is a sufficient certificate given by explicit balanced support weights, not a statement that the optimization of these weights is always exact.

Here is a strict example with more than three unoriented side directions. Let $Q$ have consecutive vertices
$$
(0,0),\ (2,0),\ (3,1),\ (2,3),\ (1,3).
$$
It is convex, has area $6$, and has exactly one pair of parallel sides (the two horizontal ones). In particular it is neither affinely regular, nor an affine image of a square truncated at a corner (which has two opposite parallel pairs), nor in the three-direction polygon class.

Its forced polar $P$ has the following vertices in counterclockwise order:
$$
\begin{gathered}
(-1/7,-1/14),\ (0,-1/6),\ (1/8,-1/8),\ (3/16,-1/16),\\
(1/7,1/14),\ (0,1/6),\ (-1/8,1/8),\ (-3/16,1/16).
\end{gathered}
$$
These coordinates follow from intersecting adjacent supporting constraints of the difference body $Q-Q$ at level $1/2$, and are verified exactly in the companion program. Taking the shoelace sum gives $|P|=37/448$. Hence the segment-only sufficient test fails strictly:
$$
|Q|\,|P|=\frac{111}{224}<\tfrac12.
$$

For the weighted certificate take just the triangle $T$ with consecutive vertices
$$
(0,0),\ (0,-5/21),\ (2/7,-2/21).
$$
Its edge vectors are $(0,-5/21)$, $(2/7,1/7)$ and $(-2/7,2/21)$. Their directions are outward normals of sides of $Q$, and their three support lengths with respect to $Q$ are $0,1,0$, respectively (using these coordinates of $Q$). Thus $T$ is a unit $Q$-normal triangle; translating the origin into $Q$ would leave its perimeter unchanged.

Select the signed rotated edge vectors of $P$
$$
u=(-2/21,-1/7),\qquad
v=(15/112,5/112),\qquad
w=(-1/24,1/8).
$$
They correspond to three distinct opposite edge pairs. Use respective weights $1,24/25,4/5$, all at most one. Direct arithmetic gives
$$
u+\tfrac{24}{25}v+\tfrac45w=0.
$$
The three weighted support differences in Proposition 3 are
$$
\begin{aligned}
h_T(u)-h_P(u)&=\frac1{98},\\
\tfrac{24}{25}(h_T(v)-h_P(v))&=\frac{11}{980},\\
\tfrac45(h_T(w)-h_P(w))&=-\frac1{60}.
\end{aligned}
$$
Their sum is $1/210$. Therefore every symmetric unit cover satisfies
$$
|K|\ge \frac{37}{448}+\frac1{210},
\qquad
2|Q|\,|K|\ge\frac{587}{560}>1.
$$
All the figures are rational and use the literal full polygon support values, so this is a strict certificate without numerical optimization.

# 6. Scope, method credit and verification

The original question was posed in [1, §4.5, Question 4.4] as a precise reciprocal-area condition for centered tight hexagons associated with triples of normal directions and the corresponding normalized segments. The exact equivalence and the all-closed-curves characterization, together with the classical polar and mixed-area tools, are the starting points; [1, Lemma 7.1] also supplies the disjoint-cap viewpoint on the area estimate. The existing proofs for triangles, quadrilaterals (any $K$), and affinely regular hexagons (any $K$) in [1] are not claimed as new. Rudolf's earlier results already treated triangles, parallelograms, and trapezoids [5]. The both-symmetric planar case follows from the old Mahler theory, as [1, p. 18, footnote 4] explains.

The recent work of Deng [6] gives rational-polyhedral feasibility and exact optimization formulations for fixed Minkowski-gauge covering problems. This is related computational context, not a result we reproduce. Proposition 3 is a sufficient lower bound using balanced support weights; it does not assert a new general exact optimizer. Tang and Zhang [7] study agreement of all normalized capacities on products of **two** centrally symmetric bodies. Chaidez and Tanny [8] treat a finite quaternion-group symmetry of four-dimensional bodies. Osayande, Pan and Riley [9] concern equality counterexamples in a distinct unrestricted setting. None of these are asserted here as new.

A bounded priority screen on 2 January 2027 included a single exact GitHub code search and pinned scope checks. The public manuscript [10] claims sharp half-symmetric solutions for regular odd norm polygons with at least five sides, with the corresponding affine images covered by covariance. We treat that entire class as prior-claimed work and neither establish nor re-derive its sharp result. The public scope in [11] claims the strict systolic part of the Meylender–Thalmaier truncated-square problem of [1, Conjecture 6.1] for every genuine truncated square with arbitrary cover, and refutes the proposed optimizer. That whole scope, including affine images, is likewise debited. In particular, a three-direction pentagon is an affine truncated-square shape; it should not be counted as a new positive case. The main contribution of Theorem 1 lies in general asymmetric polygons with six sides in the three unoriented directions. The sixgon in Section 4 and its arbitrary-direction corner-truncated descendants, together with the one-parallel-pair pentagon of Section 5, are explicit further nonold scopes.

Other recent public claims concerning centrally symmetric four-dimensional polytopes and parallelotopes, or products of a symmetric body with its polar, have different scope. Targeted scholarly and current public title/abstract searches did not identify the particular three-strip mixed-area proof, the shared-support threshold, or a resolution of the full half-symmetric question. These bounded checks are not an assertion of absolute priority or of independent verification of any public claim.

The companion program runs using only the Python standard library:

~~~
python3 -B verify.py
~~~

It verifies the polynomial identities in Sections 3.2 and 3.3 coefficient by coefficient as sparse rational polynomials, and checks 10,564 exact rational strip-parameter instances as illustrations. It independently computes the two explicit polygonal forced polars, all support weights and triangle length values, and five finite illustrations of the unbounded corner family. The saved output is [verification.txt](verification.txt). The main proof is analytical, not an inference from those finite checks.

No general answer to Question 4.4 for all asymmetric planar convex bodies is claimed. The result concerns the Ekeland–Hofer–Zehnder capacity and the stated centrally symmetric-cover sectors only; it does not claim that all capacities coincide, that every displayed lower bound is sharp, or that equality characterizes symplectic balls. The source and exact verifier have undergone internal mathematical and reproducibility review; this is not a claim of external peer review or formal journal publication.

# References

[1] A. Balitskiy, I. Mitrofanov and A. Polyanskii, *Triangle covering problems and the Viterbo inequality in the plane*, [arXiv:2603.12495v2](https://arxiv.org/abs/2603.12495v2), 19 August 2026. The precise sources are Theorem 1.2, Theorems 2.3 and 2.5 and Definition 2.4 (pp. 5–8), Definition 3.2 and Theorem 3.3 (pp. 9–10), Question 4.4 and its footnote (p. 18), Conjecture 6.1 (p. 25) and Lemma 7.1 (p. 26), in the [author PDF](https://arxiv.org/pdf/2603.12495v2).

[2] C. Viterbo, *Metric and isoperimetric problems in symplectic geometry*, Journal of the American Mathematical Society **13** (2000), 411–431. [DOI 10.1090/S0894-0347-00-00328-3](https://doi.org/10.1090/S0894-0347-00-00328-3). Original metadata and the restatement and attribution in [1]; the complete journal text was not needed for the present argument.

[3] P. Haim-Kislev and Y. Ostrover, *A counterexample to Viterbo's conjecture*, Annals of Mathematics **203** (2026), 603–622. [DOI 10.4007/annals.2026.203.2.5](https://doi.org/10.4007/annals.2026.203.2.5). [Publisher abstract](https://annals.math.princeton.edu/2026/203-2/p05); see also [1, §6.1] for the nonsymmetric regular-pentagon example.

[4] S. Artstein-Avidan, R. Karasev and Y. Ostrover, *From symplectic measurements to the Mahler conjecture*, Duke Mathematical Journal **163** (2014), 2003–2022. [DOI 10.1215/00127094-2794999](https://doi.org/10.1215/00127094-2794999); [arXiv:1303.4197](https://arxiv.org/abs/1303.4197).

[5] D. Rudolf, *Viterbo's conjecture for Lagrangian products in $\mathbb R^4$ and symplectomorphisms to the Euclidean ball*, [arXiv:2203.02294](https://arxiv.org/abs/2203.02294), 2022; author abstract treats triangles, parallelograms and trapezoids.

[6] Z. Deng, *Promotion and extension of general escape-covering duality relationship*, [arXiv:2611.00569v1](https://arxiv.org/abs/2611.00569v1), 31 October 2026; abstract scope of rational feasibility and optimization.

[7] X. Tang and C. Zhang, *Symmetric Lagrangian products and the Viterbo conjecture*, [arXiv:2612.18952v1](https://arxiv.org/abs/2612.18952v1), 11 December 2026; both factors centrally symmetric.

[8] J. Chaidez and S. Tanny, *The Pu inequality and the Viterbo conjecture with finite symmetry*, [arXiv:2610.31906v1](https://arxiv.org/abs/2610.31906v1), 22 October 2026.

[9] O. Osayande, Y. Pan and H. Riley, *Polytopal counterexamples to the equality case of Viterbo's conjecture*, [arXiv:2612.42572v1](https://arxiv.org/abs/2612.42572v1), 26 December 2026.

[10] B. Stone, *Sharp half-symmetric Viterbo covers for regular odd polygons*, [public scope README, pinned commit 6b7afd122ca62069615dbb927f13a5ed3fb0daf0](https://github.com/blakestone-x/math/blob/6b7afd122ca62069615dbb927f13a5ed3fb0daf0/Geometry/Balitskiy-Mitrofanov-Polyanskii-Regular-Odd-Half-Symmetric-Viterbo-Sharp-Covers-20261224/README.md), 24 December 2026; claimed regular odd scope only, not a verification of its proof.

[11] Public note, *Meylender–Thalmaier's truncated-square conjecture*, [scope and audit statement, pinned commit 350ac61b95bec051d0e2fbd7edfefd433c68f8cd](https://github.com/1337isnot1337/solved-conjectures/blob/350ac61b95bec051d0e2fbd7edfefd433c68f8cd/results/meylender-thalmaier-truncated-square/AUDIT.md); claimed strict bound and optimizer refutation as stated, without reconstructing its proof.
