# Almost diameter-Ramsey triangles at the critical angle

## Scope and status

The original question motivating this note is Question 6.4 of Frankl, Pach, Reiher and Rödl [1]: does the almost diameter-Ramsey property imply the diameter-Ramsey property? We obtain a classification for the **almost** property on nondegenerate triangles, and a quantitative restriction on any exact witness at the critical angle.

**Theorem 1.** A nondegenerate Euclidean triangle is almost diameter-Ramsey if and only if its largest angle is at most \(135^\circ\).

The new part in the classification is the equality angle. The strictly smaller angles follow from Mao [2, Theorem 1.2]. The strictly greater angles are excluded from the almost property by the dimension-independent ball-coloring obstruction of Corsten and Frankl [3, Theorem 1.5], with a fixed positive radius margin.

**Theorem 2.** Let \(T=ABC\) be a nondegenerate triangle with largest angle \(\angle ACB=135^\circ\), and put \(D=|A-B|\), \(a=|A-C|\), \(b=|B-C|\). Define
\[
 p=1-\frac{a^2}{D^2},\qquad q=1-\frac{b^2}{D^2},\qquad s=p+q.
\]
Then \(p,q>0\), \(p^2+q^2=1\), and \(s>1\). For every integer \(r\ge 2\), if a finite \(R\subset\mathbb R^d\) of diameter \(D\) arrows \(T\) in \(r\) colors, then
\[
                     d+1>s^r.
\]
In particular, \(|R|>s^r\). For an isosceles \(135^\circ\) triangle the base of this exponential is \(\sqrt2\).

This is a **conditional lower bound** on the dimension and cardinality of same-diameter witnesses. It neither exhibits such a witness nor rules out witnesses in arbitrarily high dimension. The exact diameter-Ramsey status of the \(135^\circ\) triangles, and hence the implication in Question 6.4, remain unresolved in this note.

**Theorem 3.** In every fixed number of vertices, within the normalized squared-distance arrays of nondegenerate labeled Euclidean simplices, the class of almost diameter-Ramsey simplices is relatively closed. In particular a nondegenerate normalized limit of same-diameter Ramsey simplices has the almost property. This is not a statement that the exact class itself is closed.

The arguments below are mathematical proofs; the companion verifier supplies exact-arithmetic regression checks of their identities and strict inequalities. The verifier is not the justification of these infinite-parameter theorems. The note has undergone internal independent review, not external peer review. No priority claim is made.

## 1. Definitions and established inputs

For nonempty finite Euclidean sets \(R,P\) and a positive integer \(r\), write \(R\longrightarrow(P)_r\) if every map from \(R\) to a palette of \(r\) colors contains a monochromatic subset isometric to \(P\). The ambient dimension of a witness may depend on \(r\). A diameter-Ramsey configuration \(P\) has a finite witness of diameter exactly \(\operatorname{diam}(P)\) for each \(r\). Following [1, Definitions 6.2 and 6.3], almost diameter-Ramsey means that for every \(r\) and every \(\varepsilon>0\), a finite witness can be found of diameter at most \((1+\varepsilon)\operatorname{diam}(P)\). In both definitions the copy of \(P\) must be exactly isometric, not approximate in its shape. Since any witness contains a copy of \(P\), its diameter cannot be smaller.

We use three established results.

* Every nondegenerate triangle is Ramsey in the ordinary Euclidean sense [4]. In particular a finite ordinary witness exists for each fixed palette. To obtain the finite form from the whole-space theorem, apply compactness of the product of copies of the finite palette: if every finite subset admitted an avoiding coloring, the finitely many constraints corresponding to each finite collection of copies would be simultaneously satisfiable, hence an avoiding coloring of the whole space would exist. Alternatively, the construction in [4] supplies finite patterns.
* Mao [2, Theorem 1.2] proves the same-diameter property for every nondegenerate triangle of largest angle strictly less than \(135^\circ\). The critical equality case is explicitly left out in [2, Remark 5.3].
* For a finite spherical set \(P\), write \(\operatorname{cr}(P)\) for the least radius of a sphere containing the entire set on its surface (not necessarily the least radius of a containing ball). Corsten and Frankl [3, Theorem 1.5] show that, for every fixed \(0<\rho<\operatorname{cr}(P)\), there is a finite number of colors, independent of the dimension, that suffice to color the ball of radius \(\rho\) without a monochromatic isometric copy of \(P\). Their Theorem 2.2 states Jung's inequality: a finite set of diameter \(M\) in \(\mathbb R^d\) lies in a ball of radius at most \(M\sqrt{d/(2d+2)}\).

The ordinary Ramsey theorem only requires a finite witness of some diameter; it does not provide the diameter needed by the strengthened property. Also the Matoušek--Rödl sphere theorem cited in [1, Section 6, Corollary 6.5] supplies diameter-boundedness for simplices. Applying that theorem to a triangle of circumradius \(D/\sqrt2\) does not itself give arbitrarily close-to-\(D\) diameters: a sphere of that radius has diameter \(\sqrt2D\). The following argument instead combines a fixed ordinary witness with a genuinely same-diameter witness of another triangle.

## 2. Proof of the classification

### 2.1 The angular parameter and the strict negative range

For a nondegenerate triangle with sides \(a,b,D\), \(D\) largest, use the normalized parameters \(p=1-a^2/D^2\) and \(q=1-b^2/D^2\). Both are nonnegative. If \(\gamma\) denotes the angle opposite \(D\), the cosine rule gives
\[
 \cos\gamma=\frac{1-p-q}{2\sqrt{(1-p)(1-q)}}.
\]
If \(p+q\le1\), the angle is at most \(90^\circ\) and \(p^2+q^2<1\) for positive side lengths. If \(p+q>1\), comparing the negative cosine with \(-1/\sqrt2\) is equivalent to comparing
\[
 (p+q-1)^2\quad\hbox{and}\quad 2(1-p)(1-q).
\]
Their difference is \(p^2+q^2-1\). Therefore \(\gamma<135^\circ\), \(\gamma=135^\circ\), and \(\gamma>135^\circ\) correspond, respectively, to \(p^2+q^2<1\), \(p^2+q^2=1\), and \(p^2+q^2>1\). This is the same angular criterion as [2, Lemma 3.1], with normalization and possibly interchange of the two leg labels.

If \(\gamma>135^\circ\), the circumradius of the triangle equals \(D/(2\sin\gamma)>D/\sqrt2\). Fix a real \(\rho\) strictly between \(D/\sqrt2\) and this circumradius. Choose a positive \(\varepsilon\) small enough that \((1+\varepsilon)D/\sqrt2<\rho\). For every \(d\), Jung's inequality puts any finite \(R\subset\mathbb R^d\) with \(\operatorname{diam}(R)\le(1+\varepsilon)D\) into a ball of radius at most
\[
 (1+\varepsilon)D\sqrt{\frac{d}{2d+2}}\ <\ \rho.
\]
The number of colors supplied by [3, Theorem 1.5] depends only on \(T,\rho\), not on \(d\) or \(R\). Transporting that avoiding coloring to \(R\) rules out a witness for this fixed palette and this \(\varepsilon\). If necessary, enlarge the palette to at least two colors. Thus these triangles are not almost diameter-Ramsey. This argument uses the positive radius margin, not merely the statement of the exact-diameter obstruction.

For \(\gamma<135^\circ\), [2, Theorem 1.2] gives the exact, and therefore almost, property.

### 2.2 A product with a fixed ordinary witness

The elementary product-coloring argument used below is classical; see [1, Lemma 4.2 and its proof], and [4, p. 777]. We record the palette order because the order is crucial to the limiting diameter.

Suppose \(Y\longrightarrow(Q)_r\), with \(Y\) fixed and finite. Suppose \(X\longrightarrow(P)_{r^{|Y|}}\). For an arbitrary \(r\)-coloring \(\chi\) of the Cartesian product \(X\times Y\), label each \(x\in X\) by the entire function \(y\mapsto\chi(x,y)\) on \(Y\). There are at most \(r^{|Y|}\) such functions. Hence there is an isometric copy \(P'\subset X\) on which this function is constant, say equal to \(\phi\). The arrow property of \(Y\) yields a copy \(Q'\subset Y\) on which \(\phi\) is constant. Consequently \(P'\times Q'\) is monochromatic in \(X\times Y\).

We use orthogonal Cartesian products, so for any two nonempty finite Euclidean sets,
\[
 \operatorname{diam}(X\times Y)^2
       =\operatorname{diam}(X)^2+\operatorname{diam}(Y)^2.
\]
Indeed squared distances add and, independently in each factor, the diameter is attained by some pair.

### 2.3 The critical positive range

Now fix a nondegenerate triangle \(T\) of largest angle exactly \(135^\circ\). Write its sides and parameters as in Theorem 2; the angular criterion above gives \(p^2+q^2=1\), and \(0<p,q<1\). Fix a small \(\eta>0\) such that the three squared side lengths
\[
     a_0^2=D^2(1-(1+\eta)p),\quad
     b_0^2=D^2(1-(1+\eta)q),\quad D^2
\]
are positive and define a nondegenerate triangle \(V\). Such a choice exists: at \(\eta=0\) the side lengths are those of \(T\), and the strict triangle inequalities and positivity are open conditions. The largest side is still \(D\). The two normalized parameters of \(V\) are \((1+\eta)p,(1+\eta)q\), so its largest angle is strictly greater than \(135^\circ\).

Fix the number of colors \(r\) and the diameter tolerance \(\varepsilon>0\). By the ordinary triangle Ramsey theorem, take a finite \(Y\longrightarrow(V)_r\), and put \(M=\operatorname{diam}(Y)\). In particular \(M\ge D\). **This set \(Y\) is chosen once**, before the small parameter below, and does not depend on the subsequent choice of a same-diameter witness.

Choose \(t>0\) sufficiently small, with \(t<1/(1+\eta)\), and form the squared side lengths
\[
       a_t^2=a^2-t a_0^2,\qquad
       b_t^2=b^2-t b_0^2,\qquad
       D_t^2=(1-t)D^2.
\]
At \(t=0\) these describe the original nondegenerate triangle. By continuity, for all sufficiently small \(t\) they are positive and define a nondegenerate triangle \(T_t\). Directly,
\[
 1-\frac{a_t^2}{D_t^2}
       =\frac{1-(1+\eta)t}{1-t}p,\qquad
 1-\frac{b_t^2}{D_t^2}
       =\frac{1-(1+\eta)t}{1-t}q.
\]
The scalar factor is strictly between zero and one. Thus \(D_t\) is the largest side and the sum of squares of the normalized parameters is strictly below one. In view of Section 2.1, \(T_t\) has largest angle less than \(135^\circ\).

We further choose \(t\) small enough that
\[
 (1-t)D^2+tM^2\le(1+\varepsilon)^2D^2.
\]
This is possible since \(M\) has already been fixed and the left side tends to \(D^2\) as \(t\downarrow0\). The inequality is automatic if \(M=D\).

Apply [2, Theorem 1.2] to \(T_t\) with \(r^{|Y|}\) colors to obtain a finite witness \(X\) of diameter \(D_t\). Set
\[
                           R=X\times \sqrt t\,Y .
\]
Scaling is a bijection between \(Y\) and \(\sqrt t\,Y\), and transfers its arrow property to \(\sqrt t\,V\); the palettes in Section 2.2 are therefore unchanged. Every \(r\)-coloring of \(R\) contains a monochromatic product of an isometric copy of \(T_t\) and an isometric copy of \(\sqrt t\,V\).

Label the two triangles in that product so their pairs of vertices correspond to the lengths \(a_t,b_t,D_t\) and \(\sqrt t\,a_0,\sqrt t\,b_0,\sqrt t\,D\), respectively. Take the three vertices of the product matched along these labels. Their squared pairwise distances are
\[
     a_t^2+t a_0^2=a^2,\qquad
     b_t^2+t b_0^2=b^2,\qquad
     D_t^2+tD^2=D^2.
\]
They are exactly an isometric copy of \(T\). The host has diameter satisfying
\[
 \operatorname{diam}(R)^2=(1-t)D^2+t M^2\le(1+\varepsilon)^2D^2.
\]
Neither the target shape nor its scale was approximated. Since \(r\) and \(\varepsilon\) were arbitrary, \(T\) is almost diameter-Ramsey.

Together with the two strict ranges, this proves Theorem 1. The dimension and cardinality of \(X\) may depend on \(t\). There is no asserted finite sublimit as \(t\) decreases to zero; the construction deliberately gives the almost property and does not produce a same-diameter witness at equality.

## 3. Proof of the dimension and cardinality obstruction at equality

By scaling all points, assume without loss of generality \(D=\sqrt2\). The circumradius of the critical triangle is then \(D/(2\sin135^\circ)=1\). Let \(R\subset\mathbb R^d\) be any finite set of diameter \(\sqrt2\). We may suppose \(d\ge2\), since no copy of the nondegenerate triangle lies in lower dimension. Translate the center of a Jung enclosing ball to the origin. Then each \(x\in R\) satisfies
\[
  \|x\|^2\le\frac{d}{d+1}.
\]
Define the radial squared-norm deficit
\[
                         \Delta(x)=1-\|x\|^2.
\]
In particular,
\[
                       \frac{1}{d+1}\le\Delta(x)\le1.                 \tag{1}
\]

Consider any isometric copy \(A,B,C\) of the triangle in \(R\), with longest side \(AB\), and let \(o\) be its circumcenter in its affine plane, expressed relative to the enclosing-ball center. Write \(u=A-o\), \(v=B-o\), \(w=C-o\). These are unit vectors, and the chord \(AB\) has squared length two, so \(\langle u,v\rangle=0\). The vectors \(u,v\) span the two-dimensional direction space of the triangle. By the prescribed sides, \(\langle u,w\rangle=1-a^2/D^2=p\) and \(\langle v,w\rangle=1-b^2/D^2=q\). Consequently
\[
                          w=p u+q v .
\]
In particular \(p^2+q^2=1\), \(p,q>0\), so \(s=p+q>1\).

Expanding the three squared norms about \(o\), using \(\|u\|=\|v\|=\|w\|=1\), yields
\[
\begin{split}
 \Delta(A)&=-\|o\|^2-2\langle o,u\rangle,\\
 \Delta(B)&=-\|o\|^2-2\langle o,v\rangle,\\
 \Delta(C)&=-\|o\|^2-2\langle o,pu+qv\rangle\\
          &=p\Delta(A)+q\Delta(B)+(p+q-1)\|o\|^2.
\end{split}                                                        \tag{2}
\]
The circumcenter \(o\) cannot equal the enclosing-ball center: otherwise each triangle vertex would have norm one, whereas its enclosing Jung ball has radius strictly less than one. Thus \(\|o\|^2>0\). The coefficients \(p,q\) are positive, so (2) gives the strict inequality
\[
                    \Delta(C)>s\min\{\Delta(A),\Delta(B)\}.           \tag{3}
\]
In particular the ratio of the largest to the smallest deficits among the three vertices is strictly greater than \(s\).

If \(d+1\le s^r\), put \(h=1/(d+1)\). Cover the range in (1) using the \(r\) multiplicative bins
\[
 [h s^j,h s^{j+1})\quad(0\le j<r-1),\qquad
 [h s^{r-1},h s^r].
\]
Intersect these bins with \([h,1]\). They partition the range after empty bins are discarded, since \(h s^r\ge1\). Each bin has a ratio of largest to smallest possible positive values at most \(s\). The last bin is closed at its upper endpoint, so even the case \(d+1=s^r\) is covered. Color each point according to the bin containing its deficit. A monochromatic triangle would contradict (3). This proves that \(R\not\longrightarrow(T)_r\) whenever \(d+1\le s^r\).

Taking the contrapositive proves the asserted strict dimension bound. To obtain the cardinality bound, apply the same result in the affine span of the witness, after an isometric identification with a Euclidean space of that affine dimension. If \(N=|R|\), then the affine dimension is at most \(N-1\), and hence \(N>s^r\). In the isosceles case \(p=q=1/\sqrt2\), yielding \(s=\sqrt2\).

The strictness in (2)--(3) and the endpoint convention for the bins matter. No fixed lower bound on \(\|o\|\), independent of \(d\), is needed for this argument. The number of colors it uses grows with \(d\); in particular it is not a uniform finite coloring of all finite sets of diameter \(D\). This is why Theorem 2 does not settle the exact endpoint.

## 4. Closedness of the almost property for simplices

**Theorem 3.** Fix \(m\ge2\). In the space of squared-distance arrays of nondegenerate, labeled Euclidean simplices on \(m\) vertices, normalized to diameter one, the almost diameter-Ramsey class is relatively closed.

In other words, let \(w_n\) be the normalized squared-distance arrays of almost diameter-Ramsey \(m\)-vertex simplices, and suppose \(w_n\to w\) coordinatewise, where \(w\) is the normalized squared-distance array of a nondegenerate \(m\)-vertex simplex. Then the simplex of array \(w\) is almost diameter-Ramsey. In particular a nondegenerate normalized limit of exact diameter-Ramsey simplices has the almost property. This assertion is about the almost class and is not a closedness statement for the exact class.

Here is a proof using the same principle as Section 2. The earlier proof by Frankl and Rödl that all nondegenerate simplices are super-Ramsey already combines squared-distance corrections with orthogonal products [6, Section 5]. For the present closedness statement we arrange the correction witnesses to have *uniformly bounded diameter and cardinality*, for each fixed palette, before their coefficients are specified.

Let \(N=\binom m2\) and regard the array \(w\) as a vector in \(\mathbb R^N\). Set \(w_{ii}=0\) and \(w_{ji}=w_{ij}\). The \((m-1)\)-square matrix with entries
\[
                    G(w)_{ij}=\frac{w_{im}+w_{jm}-w_{ij}}2
                    \qquad(1\le i,j<m)
\]
is the Gram matrix with the final vertex placed at the origin. Such an array describes a nondegenerate simplex exactly when this matrix is positive definite: the necessity follows from affine independence, and the converse follows by realizing the matrix as the Gram matrix of \(m-1\) linearly independent vectors and adjoining the origin. Positive definiteness is an open condition. Hence, writing \(e_\ell\) for the coordinate unit vectors in \(\mathbb R^N\), choose a fixed \(b>0\) sufficiently small that each of the \(2N\) arrays
\[
                              w\pm b e_\ell,\qquad 1\le\ell\le N,
\]
describes a nondegenerate simplex. Label these arrays \(u_1,\ldots,u_{2N}\) and fix their labeled simplices \(U_1,\ldots,U_{2N}\). Their convex hull contains the whole \(\ell^1\)-ball of radius \(b\) centered at \(w\): one can distribute mass \(|z_\ell-w_\ell|/b\) to the vertex of the appropriate sign in coordinate \(\ell\), and distribute the remaining mass equally between any opposite pair. The sum of these nonnegative weights is one and their weighted array is \(z\).

Fix \(r\ge2\). By the ordinary simplex Ramsey theorem [6, Theorem 5.1], each \(U_j\) has a finite ordinary witness for every finite palette. Choose finite witnesses \(Y_1,\ldots,Y_{2N}\), working backwards through this list: choose the final one for \(r\) colors, then each previous one for \(r^{K_j}\) colors, where \(K_j\) is the product of the cardinalities of all witnesses already chosen after it. Iterating Section 2.2 shows that their product arrows the product of the labeled simplices in \(r\) colors. All these sets are fixed independently of any convex combination coefficients. Put
\[
              K=\prod_{j=1}^{2N}|Y_j|,\qquad
              C=\max_{1\le j\le2N}\operatorname{diam}(Y_j).
\]

For every vector \(z\) in their convex hull, choose nonnegative coefficients \(\lambda_j\) with sum one and \(z=\sum_j\lambda_j u_j\). Consider the finite host
\[
                          Y(z)=\prod_{j=1}^{2N}\sqrt{\lambda_j}\,Y_j.
\]
For a positive coefficient the corresponding witness is scaled isometrically up to that factor; a zero coefficient collapses it to a singleton, which trivially arrows the singleton target. Alternatively pull any coloring of the scaled product back to the fixed unscaled product, apply its arrow property, and take the scaled image. Either description shows that the scaled product contains a monochromatic product of the scaled simplex copies. Selecting the matched labels \(1,\ldots,m\) produces an isometric copy of the simplex of array \(z\), since squared distances add to \(\sum_j\lambda_j u_j=z\). All these copies have distinct selected points, because \(z\) is a simplex array with positive off-diagonal distances (indeed its Gram matrix is a convex combination of positive definite matrices). Moreover,
\[
                      |Y(z)|\le K,\qquad
 \operatorname{diam}(Y(z))^2=\sum_j\lambda_j\operatorname{diam}(Y_j)^2\le C^2. \tag{4}
\]

If some \(w_n=w\) the conclusion holds already. Otherwise, take \(t_n=\sqrt{\|w_n-w\|_1}\), where \(\|\,\cdot\,\|_1\) denotes the sum of absolute coordinates. For all sufficiently large \(n\), \(0<t_n<1\). The auxiliary array
\[
                       z_n=\frac{w-(1-t_n)w_n}{t_n}
\]
tends to \(w\), because \(\|z_n-w\|_1=(1-t_n)\|w-w_n\|_1/t_n=(1-t_n)t_n\). Hence for all sufficiently large \(n\) it belongs to the fixed convex hull above. Let \(Y(z_n)\) be the witness just constructed, which arrows its correction simplex in \(r\) colors with the uniform bounds (4).

Choose any positive sequence \(\epsilon_n\to0\). Since the array \(w_n\) is that of an almost diameter-Ramsey simplex of diameter one, select a finite witness \(X_n\) for that simplex in \(r^K\) colors with \(\operatorname{diam}(X_n)\le1+\epsilon_n\). The witness
\[
                   R_n=\sqrt{1-t_n}\,X_n\times\sqrt{t_n}\,Y(z_n)
\]
arrows the desired array \(w\) in \(r\) colors: use Section 2.2 with \(|Y(z_n)|\le K\), then match labels along the two monochromatic factors, whose squared-distance arrays sum to \((1-t_n)w_n+t_n z_n=w\). Its diameter satisfies
\[
            \operatorname{diam}(R_n)^2
                \le (1-t_n)(1+\epsilon_n)^2+t_n C^2\longrightarrow1.
\]
Each \(R_n\) must have diameter at least one because it contains the target. This produces arbitrarily close-to-one witnesses for each fixed palette. It proves Theorem 3 without taking a limit of point sets or changing the target shape.

This relative closedness also gives an alternative proof of the positive critical-angle assertion in Theorem 1: a nondegenerate triangle of largest angle \(135^\circ\) is the limit of diameter-normalized triangles of angle strictly below \(135^\circ\). Section 2 gives the direct three-vertex construction with just one fixed auxiliary triangle. The nondegeneracy assumption in Theorem 3 is essential to the proof, which requires an open neighborhood of realizable simplex arrays; nothing is claimed here about general affinely dependent configurations or degenerate limits.

## 5. Relationship to previous results and limits

Question 6.4 of [1] distinguishes the two properties by attainment of the infimum in the definition of the least Ramsey diameter. Theorem 1 identifies exactly which nondegenerate triangles lie in the almost class. It follows that, among triangles, any counterexample to that question must have largest angle \(135^\circ\), and that settling the exact status of *all* those triangles would settle the implication for triangles. This note does not settle that status or the implication for general configurations.

The strict positive and negative angular ranges were established by [2] and [3]. The strict negative result for the almost property above is the direct fixed-margin consequence of [3, Theorem 1.5] and Jung, not an improvement on their geometric radius obstruction. The product step is standard, credited to earlier work; the new use here is the compensating squared-side deformation with a fixed ordinary witness at the critical equality angle. The general relative closedness result uses the same earlier product/deformation idea as [6, Section 5] but requires a different uniformity: the finitely many ordinary correction witnesses are chosen independently of the deformation coefficients. The multiplicative deficit inequality gives the stated quantitative bound without requiring any improvement of Jung's inequality. It differs from the additive norm-spread coloring in [3, Claim 2.1 and Theorem 1.5], where the ball radius is fixed strictly below the circumradius.

A bounded literature check located the original question, the 2018 radius obstruction, and the April 2026 strict angular result including its explicit endpoint remark. A targeted search for closure of the almost property on nondegenerate simplex arrays located no matching theorem; the earlier squared-distance deformation for ordinary Ramsey simplices in [6, Section 5] is credited explicitly. A bounded public code search using the angle and diameter-Ramsey terminology also located [5], a repository entry for the strict-angle paper. The listed endpoint geometry statement there is not a proof of the diameter-Ramsey property at equality. The present note does not claim to have checked that entry's formal artifacts. The search is not an exhaustive priority determination.

### Reproducibility

Run:

    python3 -B verify.py

The deterministic script uses only the Python standard library and exact rational arithmetic. It checks rational unit-circle parameter samples, the compensating positive/negative deformations including squared-distance recovery and strict triangle inequalities, the translated circumcenter identity and its strict deficit inequality in several dimensions, the multiplicative bin endpoint arithmetic, and representative simplex correction arrays and convex-combination identities from Section 4. It does not construct large finite Ramsey witnesses, verify the cited theorems, or assert an exhaustive computation over real triangles or simplices.

The proof source in LaTeX is generated from this Markdown source by Pandoc using the command recorded below.

    pandoc -s --wrap=none -f markdown+tex_math_dollars+tex_math_single_backslash -t latex README.md

## References

[1] Peter Frankl, János Pach, Christian Reiher and Vojtěch Rödl, *Borsuk and Ramsey Type Questions in Euclidean Space*, in Connections in Discrete Mathematics: A Celebration of the Work of Ron Graham, Cambridge University Press (2018), pp. 259--277, DOI [10.1017/9781316650295.016](https://doi.org/10.1017/9781316650295.016); author preprint [arXiv:1702.03707v2](https://arxiv.org/pdf/1702.03707v2), Definition 2 on p. 2, Lemma 4.2 on pp. 9--10, Definitions 6.2 and 6.3, Question 6.4 and Corollary 6.5 on p. 16 (preprint page numbering).

[2] Yaping Mao, *Diameter-Ramsey triangles below the \(135^\circ\) threshold*, [arXiv:2604.22090v1](https://arxiv.org/pdf/2604.22090v1) (23 April 2026), Theorem 1.2, Lemmas 2.1--2.2, Lemma 3.1 and Remark 5.3. Public version examined; no assumption of journal publication.

[3] Jan Corsten and Nóra Frankl, *A note on diameter-Ramsey sets*, European Journal of Combinatorics 71 (2018), 51--54, DOI [10.1016/j.ejc.2018.02.036](https://doi.org/10.1016/j.ejc.2018.02.036); author preprint [arXiv:1708.07373v2](https://arxiv.org/pdf/1708.07373v2), Theorems 1.2 and 1.5, Corollary 1.3, Claim 2.1 and Theorem 2.2.

[4] Peter Frankl and Vojtěch Rödl, *All triangles are Ramsey*, Transactions of the American Mathematical Society 297(2) (1986), 777--779; [author's copy](https://www.renyi.hu/~pfrankl/1986-3.pdf), DOI [10.1090/S0002-9947-1986-0854099-6](https://doi.org/10.1090/S0002-9947-1986-0854099-6).

[5] Google DeepMind, formal-papers-2026 repository, pinned entry [arxiv/2604.22090/README.md at f9d1bd914e884d4f49573abc7aa3f2ba82fec413](https://github.com/google-deepmind/formal-papers-2026/blob/f9d1bd914e884d4f49573abc7aa3f2ba82fec413/arxiv/2604.22090/README.md), inspected as public prior-result context only; no dependency of the proofs.

[6] Peter Frankl and Vojtěch Rödl, *A partition property of simplices in Euclidean space*, Journal of the American Mathematical Society 3(1) (1990), 1--7, DOI [10.1090/S0894-0347-1990-1020148-2](https://doi.org/10.1090/S0894-0347-1990-1020148-2); [author's copy](https://www.renyi.hu/~pfrankl/1990-3.pdf), Section 5, Theorem 5.1, pp. 5--6.
