# Structural obstructions to all-even point sets in three dimensions

## Scope and results

Juan Benigno Seoane-Sepúlveda asked whether every finite nonempty set of points in \(\mathbb R^3\) has a one-dimensional projection with an odd number of distinct images. The question was presented by Francisco Santos at the 2026 Combinatorics and Geometry conference in Mytilene and is Question 1.1 (equivalently Conjecture 1.2) in Kalmanovich and Nivasch [1].

We establish several infinite classes in which the answer is affirmative, and a restriction on the facets of the convex hull of a potential counterexample. **The unrestricted question remains open.** In particular, we do not establish the conjecture for arbitrary sets on four or six parallel planes.

* A finite nonempty subset of the union of two affine planes in \(\mathbb R^3\), including two nonparallel planes, has an odd projection. The coplanar and two-parallel-plane cases are already known [1, Proposition 7.3 and the introduction]; we prove the nonparallel case.
* Consider a supporting plane of the convex hull of a spanning finite set \(S\), with the points \(A\) of \(S\) in that plane noncollinear, and \(k\) points outside the plane. If \(S\) is line-all-even (a condition implied by all-evenness), the exterior points must affinely span three dimensions and the polygon \(\operatorname{conv} A\) has at most \(\binom{k}{2}\) vertices. We prove a more precise slope-polygon constraint. In particular it is not possible for a supporting facet to have only three exterior points, or to have all its exterior points in any affine plane.
* Cartesian products \(A\times B\), with finite nonempty \(A\subset\mathbb R^2\) and \(B\subset\mathbb R\), have an odd projection under several explicit conditions on their collinear triples or on distance multiplicities. In particular every such product for which \(A\) is in convex position has an odd projection, with no restriction on the number of layers \(|B|\) or their spacing. These conditions also apply to planar factors with collinear triples.
* For the homothetic-layer construction
  \[
  S=\{(ka,k):a\in A,\ k\in K\},\qquad
  \varnothing\ne K\subset\mathbb R\setminus\{0\}\ \text{ finite},
  \]
  the answer is affirmative if \(|K|\) is odd, or if \(A\) has a point \(a_0\) that lies on no line containing three distinct points of \(A\). The latter condition is useful also for even \(|K|\). In the December 2026 lifting construction [2, Lemma 2.2] the lifting set has odd cardinality, so this particular weak-conjecture obstruction is already immediate there from the vertical projection. We do not re-count their line-all-even construction as a new result.

The proofs are finite and uniform in the set sizes. The accompanying exact-arithmetic program illustrates the mechanisms but does not establish the infinite assertions by a size-limited search. This is a collaboratively developed, internally reviewed research note, not an externally peer-reviewed paper or a representation of absolute priority.

## 1. Definitions and elementary facts

For a finite nonempty set \(S\subset\mathbb R^d\) and a nonzero vector \(u\in\mathbb R^d\), put
\[
 m_S(u)=|\{u\cdot p:p\in S\}|.
\]
The set is **all-even** if this integer is even for every \(u\ne0\). For a nonzero vector \(w\in\mathbb R^d\), let
\[
 n_S(w)=|\{p+\mathbb R w:p\in S\}|.
\]
The set is **line-all-even** if every \(n_S(w)\) is even. Both notions are affine invariant: translation changes none of the counts, and an invertible linear map induces bijections on the directions of lines and (contragrediently) on the directions of linear functionals.

A generic \(u\) avoids the finitely many hyperplanes perpendicular to nonzero differences \(p-q\); thus \(m_S(u)=|S|\). In particular any odd-cardinality set already has an odd projection. A set in a proper affine subspace also has an odd projection, with just one value.

We will use two further elementary facts, recorded explicitly in [1].

First, if \(S\subset\mathbb R^3\) and \(w\ne0\), one can choose \(u\in w^\perp\setminus\{0\}\) such that \(m_S(u)=n_S(w)\). Indeed choose \(u\) avoiding orthogonality to every difference \(p-q\) that is not parallel to \(w\). Within the two-dimensional space \(w^\perp\), each of these is a proper line to be avoided. Points then have equal \(u\)-values if and only if they belong to the same affine line parallel to \(w\). Consequently an all-even set is line-all-even [1, Proposition 2.2]. In particular a direction determined by exactly one unordered pair of distinct points gives \(n_S(w)=|S|-1\) and, when \(|S|\) is even, an odd projection [1, Lemma 7.1].

Second, if \(\pi:\mathbb R^3\to\mathbb R^2\) is any surjective linear map and \(S\) is all-even, then \(\pi(S)\) is all-even in the plane: any nonzero linear functional on the image composes to a nonzero functional on the domain. This fact requires no injectivity of \(\pi\). In contrast, the parallelism-preserving generic projection used in [1, Lemmas 3.1--3.2] and Theorem 8.1 needs a kernel avoiding the spans of every two nonparallel secants. It cannot in general be required to lie in the direction plane of a prescribed layer of \(S\). The old six-parallel-line theorem accordingly does not by itself exclude a set supported on six parallel *planes*.

Here is one elementary symmetry observation for context, not counted as a main new contribution. If \(S\subset\mathbb R^d\) is a union of \(r\) nonempty centrally symmetric finite sets with centres \(c_1,\ldots,c_r\), then for \(r\le d-1\) there is an odd projection. Choose any point \(p\) in one constituent; choose a nonzero \(u\) annihilating all \(r-1\) vectors \(c_i-c_1\) and also \(p-c_1\). Such \(u\) exists since there are at most \(d-1\) vectors. All constituents project to sets symmetric around the same scalar \(u\cdot c_1\), and the union contains that value. The union therefore has odd size. If a centre of a constituent itself belongs to that constituent, the last constraint is unnecessary and \(r\le d\) suffices. Centrally symmetric sets and exact half-turn obstructions are already discussed respectively in [1] and [3]. We will not use this simple symmetry observation in the new geometric proofs below.

## 2. Two intersecting planes

**Theorem 1.** If \(S\) is a finite nonempty subset of the union of two affine planes in \(\mathbb R^3\), then some \(m_S(u)\) is odd.

*Proof.* The cases of a single containing plane or two parallel planes are established in [1, introduction and Proposition 7.3]. For completeness, the parallel case follows as follows. In affine coordinates write the two occupied layers at heights \(0,1\) as \(A_1,A_2\subset\mathbb R^2\). Choose a horizontal linear functional \(v\) injective on each layer, and write \(X=v(A_1)\), \(Y=v(A_2)\). If \(|S|\) is even, shift \(Y\) by \(t=\max X-\min Y\). Then \(X\cap(Y+t)\) consists precisely of \(\max X\), so
\[
 |X\cup(Y+t)|=|S|-1
\]
is odd. This is the projection by \((v,t)\). If \(|S|\) is odd, use a generic direction.

Now suppose the planes are distinct and nonparallel. Quotient by their one-dimensional common direction (after translating their intersection to pass through the origin). The image is a finite nonempty set in two intersecting affine lines in a two-dimensional space. If it is collinear, a nonzero normal in that plane gives one value, hence also an odd projection of \(S\). It remains to show that no nonempty noncollinear planar all-even set can be supported on two intersecting lines.

Apply an affine change of coordinates taking the lines to the two coordinate axes. Let \(X,Y\subset\mathbb R\setminus\{0\}\) be the sets of nonzero coordinates of the occupied points on the first and second axes respectively, and denote by \(\epsilon\in\{0,1\}\) whether the intersection point belongs to the set. Both \(X\) and \(Y\) are nonempty. If every projection is even, projection onto the first coordinate has \(1+|X|\) values (the other axis supplies zero), and projection onto the second has \(1+|Y|\) values. Hence \(|X|\) and \(|Y|\) must both be odd. A generic projection has \(|X|+|Y|+\epsilon\) values, so \(\epsilon=0\).

For every nonzero real \(\lambda\), the functional \((x,y)\mapsto x+\lambda y\) has value set \(X\cup\lambda Y\). Since both sets have odd cardinality, its cardinality is even only if \(|X\cap\lambda Y|\) is even. Yet, summing over the finitely many possible ratios \(\lambda=x/y\), one obtains
\[
 \sum_{\lambda\in\{x/y:x\in X,\ y\in Y\}}|X\cap\lambda Y|
       =|X|\,|Y|,
\]
an odd integer. This contradiction gives an odd planar projection and, by composition with the quotient, an odd projection of \(S\). \(\square\)

The ratio count proves the nonparallel case, regardless of the multiplicities collapsed by quotienting along the intersection. It is distinct from the old argument for two parallel occupied layers. It does not assert that arbitrary unions of three or more planes have odd projections.

## 3. Supporting facets and exterior slope polygons

Here a supporting plane \(P\) of \(\operatorname{conv} S\) means a plane for which \(S\) lies in one of its closed halfspaces and \(S\cap P\ne\varnothing\). We consider supporting facets, so \(S\cap P\) is noncollinear. If \(\operatorname{conv} S\) has dimension three there are exterior points.

**Theorem 2.** Let \(S\subset\mathbb R^3\) be finite, affinely spanning and line-all-even. Let \(P\) be a supporting plane with \(A=S\cap P\) noncollinear, and write the other \(k\) points in affine coordinates as
\[
 p_i=(b_i,z_i),\qquad b_i\in\mathbb R^2,\quad z_i>0
 \quad(1\le i\le k),
\]
where \(P=\mathbb R^2\times\{0\}\) and hereafter identify \(A\) with its planar coordinates. Define the following finite slope sets:
\[
 W_i=\{(b_i-a)/z_i:a\in A\},\qquad
 W_*=\{(b_i-b_j)/(z_i-z_j):1\le i<j\le k,\ z_i\ne z_j\}.
\]
Set \(H=\operatorname{conv}(\bigcup_i W_i)\). Then every vertex of \(H\) belongs to \(W_*\), and there is a surjection from the vertices of \(H\) to the vertices of \(\operatorname{conv} A\).

In particular,
\[
       |\operatorname{vert}(\operatorname{conv} A)|
              \le |W_*| \le \binom{k}{2}.
\]
Moreover the exterior set \(\{p_1,\ldots,p_k\}\) must affinely span \(\mathbb R^3\), and hence \(k\ge4\).

*Proof.* All the \(W_i\) are images of \(A\) under nonzero scalings and translations, so \(H\) is two-dimensional. Fix a vertex \(w\) of \(H\). Choose a vector \(v\in\mathbb R^2\) for which \(w\) uniquely maximizes the linear form \(v\cdot x\) on \(H\), also requiring that no two points of \(A\) have the same \(v\)-value. The vectors uniquely exposing a given polygon vertex contain a nonempty open cone, so one may avoid the finite collection of lines determined by differences of points of \(A\).

Since \(H\) is the convex hull of a finite union, \(w\in W_i\) for at least one \(i\). Any representation
\[
                    w=(b_i-a_i)/z_i,\qquad a_i\in A
\]
must use the unique minimizer \(a_i=a\) of \(v\cdot x\) on \(A\). Indeed \(z_i>0\), and the maximum of \(v\cdot y\) over \(W_i\) is attained at the image of that minimizer. Thus if two different indices \(i,j\) represent \(w\), the same \(a\) occurs for each; subtracting gives
\[
             b_i-b_j=(z_i-z_j)w.
\]
The two heights cannot be equal, since equal heights would force \(b_i=b_j\), contrary to the distinctness of the points \(p_i,p_j\). It follows that \(w\in W_*\) whenever it is represented by at least two indices.

Suppose instead that \(w\notin W_*\). It has exactly one representation \((b_i-a)/z_i\), hence the nonhorizontal direction spanned by \((w,1)\) is determined by exactly one exterior-to-base pair. It cannot be determined by any pair of base points, since those have zero vertical difference. Nor can two exterior points determine this direction, by the definition of \(W_*\). So the direction is singly determined by \(S\), which is impossible for a line-all-even set. This proves that every vertex of \(H\) belongs to \(W_*\).

Next, associate to each vertex \(w\) of \(H\) the base vertex \(a(w)\) occurring in a representation \(w=(b_i-a(w))/z_i\). The preceding unique-minimizer argument shows that every representation uses the same \(a(w)\); in particular the association does not depend on the index or the exposing vector. This is a vertex of \(\operatorname{conv} A\), since it uniquely minimizes a linear form. Conversely, given any vertex \(a\) of \(\operatorname{conv} A\), choose \(v\) uniquely minimizing \(v\cdot x\) there, while also making the maximum on \(H\) unique. The open normal cone for \(-v\) at \(a\) permits avoiding the finitely many exceptional lines for \(H\). Then the maximizing vertex \(w\) of \(H\) has \(a(w)=a\), proving the surjection and the displayed bound.

Finally, suppose the linear span \(E=\operatorname{span}\{p_i-p_j\}\) had dimension at most two (this includes all exterior sets lying in any affine plane, not necessarily parallel to \(P\)). For any \(w\in W_*\) the vector \((w,1)\) belongs to \(E\). Thus \(W_*\) is contained, after identifying the plane \(z=1\) with \(\mathbb R^2\), in an affine set of dimension at most one, or is empty if \(E\) has no vector with nonzero last coordinate. Since all vertices of the two-dimensional polygon \(H\) lie in \(W_*\), this is impossible. The exterior points consequently span three dimensions. \(\square\)

The positivity of all heights is essential to the exposing argument: if the specified plane cuts through the point set, representations with heights of opposite signs can use opposite extrema of \(A\). The theorem is stated only for supporting facets. For example, it has the additional consequence that a spanning all-even set cannot have a supporting facet with more than \(\binom{k}{2}\) extreme vertices if only \(k\) points are off that facet. No bound is claimed here on the number of points in the relative interior of the facet or on an arbitrary nonsupporting plane. The bound on the number of *vertices* uses the surjection, not just a count of representations, so no extra factor \(k\) is needed.

A separate earlier claim [5] excludes a spanning line-all-even set with only one or two points outside any plane. Our exterior-spanning conclusion applies to the supporting-facet case and excludes, there, any coplanar exterior set with arbitrarily many points. It is not a claim to improve the bound for all nonsupporting planes.

By Section 1 all of these supporting-facet obstructions hold also for a hypothetical all-even set in Seoane-Sepúlveda's question.

## 4. Cartesian products

We give two elementary parity mechanisms for products. The first counts coincidences between one-dimensional sets, and the second specifies a three-dimensional line direction so that unwanted projected coincidences are avoided.

For a finite real set \(X\) of size at least two, put
\[
 \mu_X(r)=|\{\{x,x'\}\subset X:|x-x'|=r\}|\qquad(r>0).
\]
All counts are for unordered pairs of distinct points. Its finite positive-distance support with odd coefficients,
\[
 D_X=\{r>0:\mu_X(r)\text{ is odd}\},
\]
is nonempty: the diameter \(\max X-\min X\) is realized by just one pair.

**Lemma 3.** If \(X,Y\subset\mathbb R\) are finite, each of size at least two, there exists \(t>0\) for which the number of unordered pairs of distinct points of \(X\times Y\) taking equal values under \(x+ty\) is odd. Namely one may choose
\[
 t=\frac{\max D_X}{\min D_Y}.
\]
If at that \(t\) every fiber of the functional contains at most two points, and \(|X||Y|\) is even, then \(|X+tY|\) is odd.

*Proof.* A collision requires distinct \(x,x'\) and distinct \(y,y'\), with differences of magnitudes \(tr\) and \(r\), and opposite signs. For each unordered pair from \(X\) and each from \(Y\) having these magnitudes, exactly one unordered pair of product points collides: the larger \(x\) is matched to the smaller \(y\). There is consequently no double count, and the number of collisions is
\[
                        \sum_{r>0}\mu_X(tr)\mu_Y(r).
\]
For a summand to be odd, \(r\ge\min D_Y\) and \(tr\le\max D_X=t\min D_Y\), hence \(r=\min D_Y\). That summand is odd. If fibers have size at most two, each colliding pair reduces the number of distinct images by one, which proves the final assertion. \(\square\)

The bound on fiber size cannot simply be omitted: a triple fiber gives three colliding pairs but a reduction of two in the image size.

**Theorem 4.** Let \(A\subset\mathbb R^2\) and \(B\subset\mathbb R\) be finite nonempty sets. Then \(S=A\times B\subset\mathbb R^3\) has an odd projection if at least one of the following hypotheses holds.

(a) There do not exist ordered triples of distinct elements \(a_1,a_2,a_3\in A\) and \(b_1,b_2,b_3\in B\) such that
\[
       a_3-a_1=\frac{b_3-b_1}{b_2-b_1}(a_2-a_1).
\]
That is, no collinear triple of \(A\) has the same affine shape as a triple of \(B\), with arbitrary ordering allowed.

(b) There is a nonzero direction vector \(d\in\mathbb R^2\) such that every affine line parallel to \(d\) contains at most two points of \(A\), and for some \(r>0\) the number of pairs \((a,a')\in A^2\) satisfying \(a-a'=rd\) is odd.

(c) \(|B|\ge2\) and the smallest positive gap of \(B\) has odd pair multiplicity.

(d) There is a nonzero \(d\in\mathbb R^2\) determining at least one pair of points of \(A\), such that the smallest positive scalar \(r\) with \(a-a'=rd\) has odd multiplicity.

In particular the conclusion holds for arbitrary \(B\) if no three distinct points of \(A\) are collinear. These statements and their affine images concern products of arbitrary sizes; they do not require boundedly many layers.

*Proof.* If one factor is a singleton, \(S\) is in a proper affine subspace and we are done. If \(|S|\) is odd we take a generic projection. In the rest of the proof both factors have size at least two and \(|S|\) is even.

**Case (a).** Choose a linear functional \(v\) on \(\mathbb R^2\) such that it takes distinct values on \(A\), and avoids orthogonality to every vector
\[
 (a_3-a_1)-\frac{b_3-b_1}{b_2-b_1}(a_2-a_1)
\]
for ordered distinct triples in the two factors. Every such vector is nonzero by hypothesis, so all exclusions are finitely many proper lines. With \(X=\{v\cdot a:a\in A\}\), the choice guarantees that no ordered triple of distinct values of \(X\) has the same affine ratio as a triple of \(B\).

For any \(t>0\), three distinct product points with equal value \(x_i+tb_i\) would have all \(x_i\) distinct and all \(b_i\) distinct: equality of one coordinate would force equality of the other. The equations then imply \(x_3-x_1=(b_3-b_1)(x_2-x_1)/(b_2-b_1)\), contradicting the choice of \(v\). Thus every fiber has size at most two. Apply Lemma 3 to \(X,B\) to obtain an odd projection by \((v,t)\), since \(|X||B|=|S|\).

**Case (b).** Let
\[
 M_A(r)=|\{(a,a')\in A^2:a-a'=rd\}|\quad(r>0),
 \qquad
 D_A'=\{r>0:M_A(r)\text{ odd}\}.
\]
By assumption \(D_A'\ne\varnothing\). Set \(s=\max D_A'/\min D_B\), which is positive. Choose \(v\in\mathbb R^2\) so that \(v\cdot d\ne0\) and \(v\) is not perpendicular to any nonzero vector in the finite set
\[
          \{a-a'-s(b-b')d:a,a'\in A,\ b,b'\in B\}.
\]
Then the nonzero functional on the product with vector
\[
                        u=(v,-s(v\cdot d))
\]
has equal values on two points \((a,b),(a',b')\) precisely when
\[
                         a-a'=s(b-b')d.
\]
Thus a fiber is contained on a line whose planar component is parallel to \(d\). Distinct product points in that fiber have distinct planar components: if \(a=a'\) the displayed equation forces \(b=b'\). Therefore a fiber contains at most two points.

For counting an unordered colliding pair, order its two points uniquely by \(b>b'\). With \(r=b-b'>0\), the number of possibilities for the \(A\)-pair is \(M_A(sr)\) and the number of choices of the oriented \(B\)-pair is \(\mu_B(r)\). As in Lemma 3 the total collision count
\[
                       \sum_{r>0}M_A(sr)\mu_B(r)
\]
has exactly one odd summand, at \(r=\min D_B\). Hence the image size is \(|S|\) minus an odd integer, and is odd.

**Case (c).** Take any \(v\) injective on \(A\) and set \(X=v(A)\). If \(\delta>0\) is the smallest positive gap of \(B\), choose \(t=\operatorname{diam}(X)/\delta\). A collision requires \(|x-x'|=t|b-b'|\), which is possible only at \(|x-x'|=\operatorname{diam}(X)\) and \(|b-b'|=\delta\). The first pair is unique and the second has odd multiplicity. Three distinct product points in a fiber would have three distinct \(b\)-values with spread at least \(2\delta\), which would force \(X\) to have spread at least \(2t\delta>\operatorname{diam}(X)\). Thus all fibers have size at most two, and the odd collision count gives an odd projection by \((v,t)\).

**Case (d).** Take a nonzero \(v_0\) perpendicular to \(d\). For sufficiently small perturbations of \(v_0\) with \(v\cdot d\ne0\), every nonparallel difference of points of \(A\) has a projection whose absolute value is bounded below by a positive constant, whereas all the \(d\)-parallel differences have arbitrarily small projected magnitudes. Because the planar space has dimension two and there are finitely many nonparallel differences, the lower bound follows from nonorthogonality at \(v_0\) and continuity. If there are no nonparallel differences, only the second observation is needed. We can take \(v\) so that \(X=v(A)\) is injective and its smallest positive gap \(\eta\) is exactly the magnitude of the projection of the smallest positive \(d\)-parallel difference. Its pair multiplicity is odd by hypothesis. Choose \(t=\eta/\operatorname{diam}(B)\). Now a collision requires the smallest gap of \(X\) paired with the unique extreme pair of \(B\). Again the collision count is odd. Three distinct \(x\)-values would have spread at least \(2\eta>t\operatorname{diam}(B)\), so every fiber has size at most two. This gives an odd projection.

These four arguments prove the theorem. The no-three-collinear corollary follows immediately from (a). In particular a finite set in convex position (each point is a vertex of its convex hull) has no three distinct collinear points, so this includes such planar factors. The cases (b)--(d) make no global no-collinearity assumption on \(A\). \(\square\)

The conditions above are sufficient, not claimed necessary. In particular the odd-distance lemma alone need not settle a product that has larger fibers at the selected scale. We do not claim that all Cartesian products have an odd projection or that the unrestricted conjecture follows from this class.

## 5. Homothetic layers

**Theorem 5.** Let \(A\subset\mathbb R^2\) and \(K\subset\mathbb R\setminus\{0\}\) be finite nonempty sets. For
\[
                         S=\{(ka,k):a\in A,\ k\in K\}
\]
there is an odd projection if \(|K|\) is odd, or if \(A\) contains a point \(a_0\) such that no line through \(a_0\) contains two other distinct points of \(A\).

*Proof.* If \(|K|\) is odd the vertical projection has exactly \(|K|\) values. This case includes the odd lifting sets in [2]. Assume \(|K|\) even and \(a_0\) satisfies the condition.

Put \(T=\{k(a-a_0):a\in A,\ k\in K\}\subset\mathbb R^2\). The value zero occurs exactly from the \(a=a_0\) points. All nonzero elements of this display are distinct as the ordered pair \((a,k)\), \(a\ne a_0\), varies: if
\[
                     k(a-a_0)=k'(a'-a_0),
\]
then \(a-a_0\) and \(a'-a_0\) are parallel, since \(k,k'\ne0\). The hypothesis excludes \(a\ne a'\) when both differ from \(a_0\), and for \(a=a'\) the nonzero vector forces \(k=k'\). Thus
\[
                         |T|=1+(|A|-1)|K|
\]
is odd. Take \(v\ne0\) a planar functional injective on the finite set \(T\) (avoid the finitely many perpendiculars). The vector \(u=(v,-v\cdot a_0)\) yields exactly the values \(v\cdot T\) on \(S\), hence the same odd cardinality. \(\square\)

Unlike equal translated layers, these layers have different scalings and can have both positive and negative heights. We require nonzero scalings throughout. The hypothesis on \(a_0\) holds in particular if \(A\) has no three collinear points, but can hold when other points of \(A\) are collinear. No assertion is made for even \(|K|\) when this condition fails. This is not a disproof of the stronger line-all-even conjecture, which was already disproved in [2].

## 6. Relation to prior work and reproducibility

The parent question is [1, Question 1.1, printed p. 2], also stated there as Conjecture 1.2. The strong conjecture (Conjecture 2.1) instead concerned line-all-even sets spanning \(\mathbb R^3\). The equivalence with the planar height-rigidity question in [1, Theorem 3.3] belongs to that stronger assertion. Kalmanovich and Nivasch subsequently constructed a spanning line-all-even set on 40 points in three dimensions, more generally on \(8\cdot 5^{d-2}\) points in dimension \(d\ge3\) [2, Theorem 1.1]. They explicitly leave Question 1.1 open [2, p. 2]. We do not conflate occupied lines with occupied hyperplanes, nor count the existing construction or the six-parallel-line result [1, Theorem 8.1] as a new case of the weak problem.

We credit [1] for the generic parity, affine-coplanarity and two-parallel-plane obstructions, and for the singly-determined-direction test. A supporting-plane argument here concerns the full finite exterior and reaches a different structural conclusion from the earlier plane-concentration bound described in [5]. The product arguments use parity of actual pair multiplicities in selected directions, together with fiber checks; they do not rely on formal incidence reductions or small grid searches.

A bounded public code search with the authors' names and the all-even terminology located [3--5], small integer-grid computations and formalizations of existing definitions and results, and other work on the separate strong conjecture and the planar contagion conjecture. In particular [3] reports a half-turn and a two-functional reversal obstruction with Lean artifacts, a symmetry-group restriction, bounded SAT exclusions (including boxes through \(6\times5\times5\)), and the finite direction test. [4] gives a finite incidence reduction with unsolved hypotheses, including parity constraints on projective direction and generated two-dimensional spans. [5] gives a lower bound of three points exterior to any plane for a spanning line-all-even set. None of these bounded records supplied the structural proofs above. The reported computations and Lean artifacts of third parties were not independently rebuilt for this note. Targeted searches of the mathematical literature for the same product, supporting-facet and intersecting-plane assertions found the original October and December papers and neighboring material, but no matching general statement in the indicated domains. This was a bounded prior-work check, not an exhaustive priority determination.

The file \(\texttt{verify.py}\) uses only the standard library and exact integers or rational numbers. It checks finite examples for the ratio argument on two intersecting planes; the slope sets, convex hulls and unique secants in the facet argument; the two distinct collision-count mechanisms and both gap mechanisms for products; and the homothetic-layer count with even scalings. In particular it checks that the examples chosen under the no-common-triple hypothesis satisfy that hypothesis. These computations illustrate the proofs and include exact equalities of fiber multiplicity and projected cardinality. They are not a search with a bound on the sizes of \(S\), nor evidence asserted in place of the uniform proofs.

Run the check as

    python3 -B verify.py

The resulting log is placed in \(\texttt{verification.txt}\). The LaTeX source is generated from this Markdown using

    pandoc -s --wrap=none -f markdown+tex_math_dollars+tex_math_single_backslash -t latex README.md

## References

[1] Daniel Kalmanovich and Gabriel Nivasch, *All-even sets in \(\mathbb R^2\) and \(\mathbb R^3\)*, [arXiv:2610.38864v1](https://arxiv.org/pdf/2610.38864v1), 28 October 2026. Question 1.1 and Conjecture 1.2, p. 2; Proposition 2.2, p. 4; Lemmas 3.1--3.2 and Theorem 3.3, pp. 5--6; Lemmas 7.1--7.2, p. 19; Proposition 7.3 and Theorem 8.1, p. 20. The acknowledgements on p. 27 describe the authors' use of an LLM in exploration and editorial work; the original question is attributed to Seoane-Sepúlveda in the introduction.

[2] Daniel Kalmanovich and Gabriel Nivasch, *Line-all-even sets in all dimensions*, [arXiv:2612.11566v1](https://arxiv.org/pdf/2612.11566v1), 7 December 2026. Theorem 1.1 and statement that Question 1.1 from [1] remains open, p. 2; Lemma 2.2 and lifting example, pp. 3--4; Proposition 5.5, p. 9.

[3] BhavJain07/open-problems-results, [all-even attempt report](https://github.com/BhavJain07/open-problems-results/blob/f43c20a22a654d3e85a3ccdf5ce332f817278532/results/all-even/WRITEUP.md) and [audit](https://github.com/BhavJain07/open-problems-results/blob/f43c20a22a654d3e85a3ccdf5ce332f817278532/results/all-even/AUDIT.md), report dated 30 November and audit dated 12 December 2026. Fixed public source for the claimed symmetry obstructions, projection reformulation and bounded computational results. These are credited as reported results, not as our own replay or external peer review.

[4] lefttosolve2/open-math-agents, [reduction R1](https://github.com/lefttosolve2/open-math-agents/blob/fdfcd37de33381a3dc3dd48b39d7cbf0ae3ecaa4/reductions/all-even-point-sets-in-r3.R1.lean), fixed public Lean source concerning a finite projective incidence criterion and its reduction to further hypotheses. It is not a complete proof of Question 1.1.

[5] Infinilux/xiaoti-kuangzuo, [plane-concentration obstruction](https://github.com/Infinilux/xiaoti-kuangzuo/blob/e9cec9a2bab6e9b4a3d1b1bdf747656acc62b17d/adjacent-math/line-all-even/paper/PlaneConcentrationObstruction.md), fixed public note on [2, Problem 5.1], proving that at least three points lie outside every plane of a spanning line-all-even set. The result concerns arbitrary planes, rather than the supporting-facet exterior-spanning condition proved here.
