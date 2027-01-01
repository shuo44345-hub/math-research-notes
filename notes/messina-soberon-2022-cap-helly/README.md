---
title: "Infinite exact isometric-volume Helly numbers for cap-truncated balls"
date: "1 January 2027"
---

# Abstract

Let \(K_\alpha=\{x\in\mathbb R^d:\|x\|\leq1,\ x_1\leq\alpha\}\). For every fixed \(d\geq2\) and \(0<\alpha<1\), we prove that the family of scaled isometric copies of \(K_\alpha\) does not admit an exact Helly theorem for the volume. More precisely, for every positive integer \(n\), there is a finite family of halfspaces whose intersection contains no isometric copy of \(K_\alpha\), while the intersection of any at most \(n\) members contains such a copy. The halfspaces may also be made into compact convex bodies. The construction takes place in the plane: one strip restricts the possible orientations to two small arcs, and a fixed lower constraint paired with many variable upper constraints excludes small, individually essential orientation intervals. Reflection handles the second arc, and taking cylinders lifts the construction to every higher dimension. This answers negatively the circular-cap question of Messina--Soberón (2020 preprint, Problem 3.0.4; 2022 published web edition, Problem 3.0.7) for the previously unhandled small caps. The result does not address general affine copies or characterize all convex bodies with exact volumetric Helly numbers.

# 1. Background and statement

Given a convex body \(K\subset\mathbb R^d\), Messina--Soberón [1] define the family
\[
 \mathcal W_{\mathrm{iso}}(K)=
 \{a+\lambda A K:\ a\in\mathbb R^d,\ \lambda\in\mathbb R,\ A\in O(d)\}.
\]
It admits an exact Helly theorem for the volume if there exists a positive integer \(h\) such that, for every finite family \(\mathcal F\) of convex sets, if every subfamily of at most \(h\) members has an intersection containing a member of \(\mathcal W_{\mathrm{iso}}(K)\) of volume one, then the entire intersection contains such a member. See [1, Definition 1 (preprint numbering)]. In the alternative definition with volume at least one, the same property holds: a scaled copy of a convex body can be continuously contracted about one of its points to the specified smaller volume, staying inside the original copy. The witness property at any positive threshold is equivalent to the one at volume one by uniformly rescaling the ambient space.

Messina--Soberón [1, Theorem 1.0.1] already showed that no such finite \(h\) can exist if some closed hemisphere of the minimum enclosing sphere of \(K\) meets \(K\) in a set of spherical measure zero. They also obtained a lower bound from this method for the convex hull of a sphere with a circular cap removed: if the cap has normalized spherical measure greater than \(1/2-1/n\), then any exact-volume Helly number must be at least \(n+1\) ([1, preprint Example 3.0.3]). They asked whether this family of witnesses actually admits an exact volume Helly theorem ([1, preprint Problem 3.0.4, printed page 6]; in the publisher's online HTML, Example 3.0.6 and Problem 3.0.7). Their general questions concerning scaled isometric copies and affine copies are also listed in [2, Questions 5.1 and 5.2].

We retain the shape parameter fixed throughout. For a unit vector \(u\in\mathbb R^d\), define
\[
 K_\alpha(u)=\{x\in\mathbb R^d:\|x\|\leq1,\ \langle u,x\rangle\leq\alpha\},
 \qquad K_\alpha=K_\alpha(e_1).
\]
The convex hull of the unit sphere with the open circular cap \(\langle u,x\rangle>\alpha\) removed is exactly this body. For \(0<\alpha<1\) the minimum enclosing ball is the unit ball: the two antipodal points \(\pm e_2\) belong to \(K_\alpha\). Every closed hemisphere meets its spherical contact set in positive spherical measure, since the missing cap has strictly smaller measure than a hemisphere. Thus the criterion of Theorem 1.0.1 does not apply. In the plane the missing cap's normalized measure is \(\arccos(\alpha)/\pi\), so the cited lower bound applies only for \(n<\pi/\arcsin(\alpha)\) when \(\alpha\) is fixed in this range. Approximate volumetric results permitting a positive loss, such as [1, Theorem 1.0.3], also do not settle this exact question.

**Theorem 1.** For every integer \(d\geq2\), every fixed \(0<\alpha<1\), and every positive integer \(n\), there is a finite family of closed halfspaces in \(\mathbb R^d\) such that:

- the intersection of any at most \(n\) of the halfspaces contains a translate of \(K_\alpha(u)\) for some unit vector \(u\);
- the intersection of all the halfspaces contains no translate of \(K_\alpha(u)\) for any unit vector \(u\).

Consequently the exact volumetric Helly number of scaled isometric copies of \(K_\alpha\) is infinite. The halfspaces may be replaced by compact convex bodies with the same two properties.

# 2. Planar construction

Fix \(0<\alpha<1\). Throughout the planar proof put
\[
 \gamma=\arccos\alpha\in(0,\pi/2),\qquad
 \beta=\sqrt{1-\alpha^2}=\sin\gamma.
\]
Parameterize the truncating direction by \(u_\theta=(\cos\theta,\sin\theta)\). Every isometric copy of \(K_\alpha\) is \(c+K_\alpha(u_\theta)\) for some center \(c\in\mathbb R^2\) and angle \(\theta\) modulo \(2\pi\); reflection is included because the untruncated disk is invariant under the orthogonal group.

For a unit vector \(v\) making unsigned angle \(t\in[0,\pi]\) with \(u_\theta\), the support value of \(K_\alpha(u_\theta)\) in direction \(v\) is
\[
 h(t)=
 \begin{cases}
 \cos(\gamma-t)=\alpha\cos t+\beta\sin t,&0\leq t\leq\gamma,\\
 1,&\gamma\leq t\leq\pi.
 \end{cases} \tag{1}
\]
Indeed, when \(t\geq\gamma\) the unit vector \(v\) itself lies inside the body and attains support one. When \(0<t<\gamma\), the support point on the disk in direction \(v\) is excluded by the cut. A maximizing point lies on the cutting line \(\langle x,u_\theta\rangle=\alpha\). The endpoint of that chord toward \(v\) attains the value \(\alpha\cos t+\beta\sin t\). To justify the cutting-line claim, if a maximizer is strictly inside the cutting halfspace, either it lies strictly inside the disk (and can be moved a little in direction \(v\)), or it is a local maximum of the linear function on the disk boundary; the latter can only be the point \(v\) on that circle. Both alternatives are impossible here. The cases \(t=0\) and \(t=\gamma\) follow directly or by continuity. Notice that \(h\) is strictly increasing on \([0,\gamma]\) and that \(h(0)=\alpha\).

## 2.1. Restricting orientations with a strip

Choose a small angle \(\phi>0\) such that
\[
 0<\phi<\gamma,
 \qquad \cos\phi+\beta\sin\phi>1. \tag{2}
\]
Such a choice exists: the second strict inequality is equivalent to \(\tan(\phi/2)<\beta\), and \(\beta>0\).

Let \(\delta>0\), to be chosen sufficiently small later, with \(\delta<\gamma\). Include the two horizontal-coordinate halfspaces
\[
 x_1\geq-1,\qquad x_1\leq h(\delta). \tag{3}
\]
If a translate of \(K_\alpha(u_\theta)\) fits in this strip, its horizontal width is at most \(1+h(\delta)\). The two support angles for \(e_1\) and \(-e_1\) sum to \(\pi\); at most one can lie in \([0,\gamma)\) because \(\gamma<\pi/2\). If \(\Delta\in[0,\pi/2]\) is the angular distance from \(u_\theta\) to the closer of \(e_1,-e_1\), its horizontal width therefore equals \(1+h(\Delta)\). Since \(h(\delta)<1\) and (1) is strictly increasing before \(\gamma\), the strip forces \(\Delta\leq\delta\). Equivalently,
\[
 \theta\in[-\delta,\delta]\quad\hbox{or}\quad
 \theta\in[\pi-\delta,\pi+\delta]\pmod {2\pi}. \tag{4}
\]

On the first, or right, arc in (4), the support in direction \(-e_1\) is one, so the center \(c=(c_1,c_2)\) in the strip must satisfy \(c_1\geq0\). The translate with center changed to \((0,c_2)\) still fits in the strip, because \(h(|\theta|)\leq h(\delta)\). Further, this change can only relax a halfspace constraint whose outward normal has positive first coordinate.

## 2.2. A lower constraint and an adjustable upper constraint

Include the fixed halfspace
\[
 \langle v_-,x\rangle\leq b_-,
 \qquad v_-=(\cos\phi,-\sin\phi),\quad b_-=h(\phi).
 \tag{5}
\]
For a variable angle \(\psi\) sufficiently close to \(\phi\), use
\[
 v_\psi=(\cos\psi,\sin\psi),\qquad \langle v_\psi,x\rangle\leq b_\psi.
 \tag{6}
\]
Choose the neighborhood of \(\phi\) to be entirely within \((0,\gamma)\), and take \(\delta\) small enough that for any angle \(\psi\) in a smaller fixed neighborhood of \(\phi\) and any \(\theta\in I=[-\delta,\delta]\),
\[
 0<\phi+\theta<\gamma,\qquad
 0<\psi-\theta<\gamma. \tag{7}
\]
In particular all these normals have positive first coordinate, and both support values are on the first branch of (1).

For a candidate center \(c=(0,c_2)\), (5) requires
\[
 c_2\geq L(\theta):=\frac{h(\phi+\theta)-b_-}{\sin\phi}. \tag{8}
\]
Similarly (6) requires \(c_2\leq(b_\psi-h(\psi-\theta))/\sin\psi\). Thus a center with first coordinate zero can satisfy the pair if and only if
\[
 H_\psi(\theta):=
 \frac{h(\psi-\theta)}{\sin\psi}
 +\frac{h(\phi+\theta)}{\sin\phi}
 \leq \frac{b_\psi}{\sin\psi}+\frac{b_-}{\sin\phi}.
 \tag{9}
\]
Expanding (1) using (7) yields exactly
\[
 H_\psi(\theta)=A_\psi\cos\theta+B_\psi\sin\theta,\qquad
 A_\psi=\alpha(\cot\psi+\cot\phi)+2\beta>0,\quad
 B_\psi=\beta(\cot\phi-\cot\psi).
 \tag{10}
\]
Write \(R_\psi=\sqrt{A_\psi^2+B_\psi^2}\) and
\(\eta_\psi=\arctan(B_\psi/A_\psi)\in(-\pi/2,\pi/2)\). Equation (10) is
\[
 H_\psi(\theta)=R_\psi\cos(\theta-\eta_\psi).
 \tag{11}
\]
As \(\psi\) varies close to \(\phi\), the maximizing angle \(\eta_\psi\) sweeps a neighborhood of zero. In fact with \(q=\cot\psi\), \(p=\cot\phi\),
\[
 \frac{d}{dq}\frac{\beta(p-q)}{\alpha(p+q)+2\beta}
 =-\frac{2\beta(\alpha p+\beta)}{(\alpha(p+q)+2\beta)^2}<0.
 \tag{12}
\]
Because \(\cot\psi\) is strictly decreasing in \(\psi\), \(\eta_\psi\) is strictly increasing in \(\psi\); it is continuous and equals zero at \(\psi=\phi\). In a neighborhood of zero it therefore has a continuous inverse \(\psi=\psi(\eta)\) with \(\psi(0)=\phi\).

In particular all sufficiently small intervals \(I=[-\delta,\delta]\) are contained in the range of this inverse, with the corresponding angles satisfying (7). If the threshold \(b_\psi\) is chosen for some small radius \(r>0\) by
\[
 b_\psi=\sin\psi\left(R_\psi\cos r-\frac{b_-}{\sin\phi}\right),
 \tag{13}
\]
then the pair (5),(6) excludes precisely those \(\theta\in I\) with \(|\theta-\eta_\psi|<r\). This follows from (9) and (11), for \(\delta,r\) small enough that \(|\theta-\eta_\psi|\) and \(r\) lie below \(\pi\). The excluded interval can be arbitrarily short, and its center can be chosen arbitrarily in \(I\).

## 2.3. Covering the arc with individually essential exclusions

Let \(n\) be the desired Helly test size. Put \(N=\max\{n+1,2\}\). On the right arc \(I\), choose the \(N\) equally spaced points
\[
 \eta_i=-\delta+(i-1)\frac{2\delta}{N-1},
 \qquad 1\leq i\leq N,\qquad
 D=\frac{2\delta}{N-1}.
\]
Take the common radius
\[
 r=\frac{3D}{4},
\]
so that \(D/2<r<D\) and \(r\leq3\delta/2\). For each \(i\) take \(\psi_i=\psi(\eta_i)\) and include the halfspace \(V_i\) of (6) with \(\psi=\psi_i\) and \(b_{\psi_i}\) given by (13).

The open intervals \((\eta_i-r,\eta_i+r)\) cover the closed interval \(I\); every point lies at distance at most \(D/2\) from one of the centers. At the same time, each individual center \(\eta_i\) is in its own excluded interval and none of the other excluded intervals, since different centers have separation at least \(D>r\).

It follows that no translate of \(K_\alpha(u_\theta)\) with \(\theta\in I\) fits simultaneously in the strip, (5), and all \(V_i\). Indeed, if there were such a translate, its first center coordinate would be nonnegative. Lowering it to zero preserves the strip and all these right-facing halfspaces. The resulting center would have to satisfy all inequalities (9); however at least one of their excluded intervals contains \(\theta\).

On the other hand, for every \(i\) the translate
\[
 W_i=(0,L(\eta_i))+K_\alpha(u_{\eta_i})
 \tag{14}
\]
fits in the strip and the halfspace (5), and in every \(V_j\) with \(j\ne i\), but fails \(V_i\). The strip condition follows from (4) and \(c_1=0\); the lower constraint is tight by (8). For \(j\ne i\), \(|\eta_i-\eta_j|>r\), so (9) holds and the center chosen at the lower threshold (8) satisfies the upper constraint as well. For \(j=i\) inequality (9) fails strictly.

## 2.4. Reflection excludes the opposite arc without destroying the witnesses

Define the reflection
\[
 T(x_1,x_2)=(h(\delta)-1-x_1,x_2)
\]
in the vertical midline of the strip (3). It preserves that strip and exchanges the two arcs of (4). Let \(\mathcal F\) consist of the two strip halfspaces, the lower halfspace (5), all the upper halfspaces \(V_i\), and the reflected copies under \(T\) of the lower and all upper halfspaces.

The full family is reflection-invariant. Any hypothetical isometric copy in its intersection must have orientation in one of the two arcs of (4). A reflection takes a copy with orientation in the left arc to one with orientation in the right arc. We already ruled out the right arc from just the strip and the unreflected constraints. Thus the full intersection contains no isometric copy of \(K_\alpha\).

It remains to check that the witnesses \(W_i\) in (14) satisfy all the reflected constraints. This is the reason for the second inequality in (2). For any original tilted halfspace with unit normal \(v=(\cos\zeta,\sin\zeta)\), its reflection has outward normal \(v'=(-\cos\zeta,\sin\zeta)\) and right-hand side
\[
 b'=b+(1-h(\delta))\cos\zeta, \tag{15}
\]
where \(b\) is the original offset. This follows by substituting \(T(x)\) into the original inequality. For the fixed lower halfspace take \(\zeta=-\phi,\ b=b_-\); for each upper one take \(\zeta=\psi_j,\ b=b_{\psi_j}\).

For \(\theta\in I\), \(L(\theta)\) tends uniformly to zero as \(\delta\downarrow0\), by (8) and continuity. The angles \(\psi_j=\psi(\eta_j)\) tend uniformly to \(\phi\), since all \(\eta_j\in I\) and the inverse from (12) is continuous at zero. Also \(0<r\leq3\delta/2\). Equations (10) and (13) therefore give, uniformly over all the upper halfspaces (regardless of \(N\)),
\[
 b_{\psi_j}\longrightarrow
 \sin\phi\left(2(\alpha\cot\phi+\beta)
             -\frac{h(\phi)}{\sin\phi}\right)
 =h(\phi).
\]
The equality uses \(h(\phi)=\alpha\cos\phi+\beta\sin\phi\). The fixed lower offset already equals \(h(\phi)\). Since \(h(\delta)\to\alpha\), all the reflected offsets in (15) tend uniformly to
\[
 h(\phi)+(1-\alpha)\cos\phi
 =\cos\phi+\beta\sin\phi>1,
 \tag{16}
\]
the strict inequality in (2).

For the translate with center \(c=(0,L(\theta))\), the support of \(c+K_\alpha(u_\theta)\) in any such reflected direction \(v'\) is at most \(1+|L(\theta)|\), because \(K_\alpha(u_\theta)\) lies inside the unit disk. Equations (15),(16) and the uniform convergence to zero of \(L\) imply that for every sufficiently small positive \(\delta\), all translates (14) satisfy all reflected constraints, with strict slack. This choice of small \(\delta\) can be made once for the fixed \(\alpha,\phi\) and uniformly in \(N\), since only the bounds \(|\eta_j|,|\theta|\leq\delta\), \(r\leq3\delta/2\) were used. It can also satisfy the previously required conditions (7) and existence of the inverse angles.

Hence \(W_i\) satisfies every halfspace in \(\mathcal F\) except \(V_i\). The \(N\) halfspaces \(V_i\) are distinct, since their normals have distinct angles by (12). As \(N>n\), any subfamily of at most \(n\) members omits at least one \(V_i\); its intersection contains \(W_i\). This completes the planar construction for every \(n\), at the same fixed positive \(\alpha\).

# 3. The dimension lift and volume normalization

For \(d>2\), replace the planar family above by the cylinders \(H\times\mathbb R^{d-2}\), one for each planar halfspace \(H\), using the coordinate plane spanned by \(e_1,e_2\). Each such cylinder is a closed halfspace in \(\mathbb R^d\). For every planar witness (14), take the same center in that plane with remaining coordinates zero and the same truncating direction in that plane. The orthogonal projection of the resulting \(d\)-dimensional \(K_\alpha(u)\) onto the coordinate plane is exactly the planar \(K_\alpha(u)\), since the cutting normal is in the plane and projected points have length at most one, while every point of the planar body is itself a point of the higher dimensional body. Thus this higher-dimensional witness satisfies all the cylinders corresponding to the planar constraints that its planar witness satisfies.

Conversely, suppose a \(d\)-dimensional translate \(c+K_\alpha(u)\) were contained in the intersection of all cylinders, for a unit vector \(u\) in any direction. Let \(P\) be orthogonal projection onto the coordinate plane and \(p=Pu\). If \(p\ne0\), put \(v=p/\|p\|\), a planar unit vector; if \(p=0\), take any planar unit vector \(v\). For any planar point \(z\) of the planar \(K_\alpha(v)\), we have \(\|z\|\leq1\) and
\[
 \langle u,z\rangle=\langle p,z\rangle\leq\alpha.
\]
For \(p\ne0\), the last inequality follows from \(\langle p,z\rangle=\|p\|\langle v,z\rangle\), with \(\|p\|\leq1\) and \(\alpha>0\); for \(p=0\) the inner product is zero. Thus the planar \(K_\alpha(v)\) is contained in the (centered) planar slice of the \(d\)-dimensional body and hence also in its projection. Consequently the projected translate \(Pc+K_\alpha(v)\) would lie in every original planar halfspace. This contradicts the planar result.

For either construction, if compact convex members are desired, take a common sufficiently large closed Euclidean ball that contains all the finitely many witnesses strictly within its interior. Intersect every halfspace with this same ball. Every intended witness still fits and the full intersection, having only shrunk, still contains none. Each resulting member is a compact convex body: since \(N\geq2\), it contains some full-dimensional witness. This establishes the last assertion and finishes the geometric proof of Theorem 1.

Every isometric copy has the fixed positive volume \(|K_\alpha|\), and any member of \(\mathcal W_{\mathrm{iso}}(K_\alpha)\) of volume at least \(|K_\alpha|\) contains an isometric copy of \(K_\alpha\), by contracting about a point of the larger copy until the scale has absolute value one. Therefore the very same examples exclude larger-volume scaled copies from the full intersection. Uniformly rescale the example by the positive factor \(|K_\alpha|^{-1/d}\) to make the intended witnesses have volume one. They remain scaled isometric copies of \(K_\alpha\), and the full rescaled intersection contains none with volume one or greater. Since \(n\) was arbitrary, no finite exact volume Helly number can exist for this fixed body.

# 4. Scope and old endpoint cases

For completeness the non-small caps, corresponding to \(-1<\alpha\leq0\), were already covered by the hemisphere-measure criterion [1, Theorem 1.0.1]. To see its applicability when \(-1<\alpha<0\), the minimum enclosing ball has center \(\alpha e_1\) and radius \(\sqrt{1-\alpha^2}\). Indeed
\[
 \|x-\alpha e_1\|^2=\|x\|^2-2\alpha x_1+\alpha^2
 \leq1-\alpha^2
\]
for \(\|x\|\leq1\) and \(x_1\leq\alpha<0\), and a pair of opposite points of the chord cross-section at \(x_1=\alpha\) has distance \(2\sqrt{1-\alpha^2}\). Equality in the displayed bound requires both \(\|x\|=1\) and \(x_1=\alpha\), so the spherical contact set is of dimension \(d-2\) and has spherical measure zero. For \(\alpha=0\) the minimum enclosing ball is the unit ball, and the hemisphere with \(x_1\geq0\) meets the body only on the equator; it also has spherical measure zero. These cases are not new. The endpoint \(\alpha=1\) is the unit ball, whose center-feasibility sets under the fixed-radius witness condition are convex; ordinary Helly's theorem gives a finite number at most \(d+1\). The degenerate body at \(\alpha=-1\) is not of positive volume.

Together, the old criterion and Theorem 1 give a negative answer for every nondegenerate proper single circular-cap truncation of a ball in dimension \(d\geq2\), with the newly handled domain being \(0<\alpha<1\). This addresses the specific cap family of [1, preprint Problem 3.0.4] in all these dimensions. We make no claim about arbitrary affine copies of the truncated ball, the broader characterization of all bodies admitting exact Helly theorems, or absolute publication priority.

The accompanying `verify.py` is a finite auxiliary check in exact rational arithmetic. It tests the forward-support algebra, the interval covering and exclusive-center inequalities using a rational half-angle mesh, the intended witnesses, and the mirror-slack inequalities for multiple cap parameters and family sizes. It does not prove the all-parameter limiting choice of \(\delta\); that step and the arbitrary-size argument are the mathematical proof above. See `verification.txt` for its deterministic output.

# References

[1] J. A. Messina and P. Soberón, *Isometric and affine copies of a set in volumetric Helly results*, Computational Geometry 103 (2022), article 101855. DOI: [10.1016/j.comgeo.2021.101855](https://doi.org/10.1016/j.comgeo.2021.101855). [Author preprint arXiv:2010.04135v1](https://arxiv.org/abs/2010.04135v1), 8 October 2020: Definition 1, Theorem 1.0.1, Theorem 1.0.3, Example 3.0.3, Problem 3.0.4 (p. 6), Problems 5.0.1 and 5.0.2 (p. 9). The [publisher's online HTML](https://www.sciencedirect.com/science/article/pii/S0925772121001115) displays the cap example and problem as Example 3.0.6 and Problem 3.0.7, respectively.

[2] M. Naszódi, *Quantitative Helly-type problems*, Analysis Mathematica 51 (2025), 1421--1428. DOI: [10.1007/s10476-025-00127-z](https://doi.org/10.1007/s10476-025-00127-z); [publisher PDF](https://link.springer.com/content/pdf/10.1007/s10476-025-00127-z.pdf). Section 5, Questions 5.1 and 5.2, p. 1426.
