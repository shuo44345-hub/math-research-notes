---
title: "Uniform stabilization and weight obstructions for polytope skeleta"
date: "2027-01-02"
---

## 1. Problem and results

The weighted skeleton question of Blagojević, Frick and Ziegler [1, Problem 3] and Frick [2, Problem 2.50] asks which prescribed dimensions of faces and convex-combination coefficients work universally in polytopes. We study the homogeneous-dimensional specialization \(\Lambda(n,k)\) of Dobbins and Frick [3, Section 3]. For positive integers \(n,k\), let \(P^{(k)}\) denote the union of the faces of a polytope \(P\) of dimension at most \(k\). Write \(\lambda=(\lambda_1,\ldots,\lambda_n)\) for positive real weights with sum one. Membership in \(\Lambda(n,k)\) means that, for every \(nk\)-dimensional polytope \(P\) and every \(y\in P\), there are \(x_i\in P^{(k)}\) with

\[
y=\sum_{i=1}^n\lambda_i x_i.
\]

This is equivalent, by translation, to the origin formulation in [3]. We may freely permute the weights; for prefix inequalities we will specify the order.

The uniform vector belongs to \(\Lambda(n,k)\) by the theorem of Dobbins [4]. Dobbins and Frick proved the homogeneous weighted results \(\Lambda(2,k)=\{(1/2,1/2)\}\), certain unequal positive vectors for \(k=1\) (Theorem 3.1), and the necessary bound \(\max_i\lambda_i\le (k+1)/(nk+1)\) (Theorem 3.3). Their Corollary 3.4 excludes each fixed unequal vector for all sufficiently large \(k\), with \(n\) fixed. Their equal-weight results with different prescribed dimensions are separate from the question here. We prove:

* The uniform vector is the only member of \(\Lambda(n,k)\) whenever \(k\ge n-1\). In particular this is a uniform cutoff independent of the candidate weights, not simply a limiting assertion for fixed weights.
* The maximum weight bound improves to \(1/(\lfloor nk/(k+1)\rfloor+1)\). We determine exactly the power of the single-row obstruction from products of simplices at their centroids.
* For a fixed parallelotope of dimension \(nk\), the weighted skeleton representation works for every target if and only if the ascending weights \(w_1\le\cdots\le w_n\) satisfy \(w_j\le\sum_{\ell<j}w_\ell\) for each \(j\ge2\). Consequently any member of \(\Lambda(n,k)\) satisfies these conditions, including equality of the two smallest weights if \(n\ge2\).
* Two further prefix inequalities, derived respectively from products of simplices and a single simplex, constrain several largest weights simultaneously. Examples show that these tests contain information beyond the preceding tests.
* As an elementary positive corollary of the established barycenter theorem and the weighted examples of [3], equal-size blocks can be composed to give further admissible vectors, including three-level examples.

The proof below concerns positive coefficients and the case where all \(n\) face-dimension caps equal \(k\) in ambient dimension \(nk\). It does not resolve the entire broader problem [1,2], nor the complete region \(\Lambda(n,k)\) when \(k<n-1\).

## 2. Products of simplices and exact uniform stabilization

For a nonnegative integer \(d\), let \(\Delta_d\) be the standard \(d\)-simplex in barycentric coordinates (with \(d+1\) nonnegative coordinates summing to one). The minimal face containing a point with \(r\) strictly positive coordinates has dimension \(r-1\). In a Cartesian product of polytopes the minimal face containing a point is the product of the minimal faces containing its projections, and its dimension is the sum of their dimensions. Indeed, a supporting linear functional on the product decomposes into linear functionals on the factors, and maximizing it gives the product of the individual maximizing faces. Conversely every such product face is exposed by a sum of supporting functionals.

**Lemma 1 (one coefficient at a centroid).** Suppose a point of weight \(w>0\) occurs in a convex combination with nonnegative coefficients summing to one whose target in \(\Delta_d\) is its centroid. Its projection to that factor has minimal face dimension at least

\[
m_d(w)=\lceil(d+1)w\rceil-1.
\]

This bound is exact as a constraint on that row alone, without requiring that any other rows meet skeleton bounds.

**Proof.** Each barycentric coordinate of the row contributes at most \(1/(d+1)\) to the weighted sum, hence is at most \(1/((d+1)w)\) before multiplication by \(w\). The coordinates sum to one, so at least \(\lceil(d+1)w\rceil\) must be nonzero. Conversely, distribute the row uniformly across exactly that number of coordinates. Each contribution is at most \(1/(d+1)\), so the remaining centroid mass is nonnegative coordinatewise. \(\square\)

**Theorem 2 (rounded cap and stabilization).** For every \(\lambda\in\Lambda(n,k)\),

\[
\boxed{\displaystyle
\max_i\lambda_i\le
\frac{1}{\lfloor nk/(k+1)\rfloor+1}.}
\]

For \(k\ge n-1\), this implies

\[
\Lambda(n,k)=\{(1/n,\ldots,1/n)\}.
\]

**Proof.** Set \(r=\lfloor nk/(k+1)\rfloor\). If a coefficient \(w>1/(r+1)\) exists, use the \(nk\)-dimensional polytope

\[
P=(\Delta_r)^{k+1}\times\Delta_{nk-(k+1)r}
\]

and the product of the factor centroids as the target. The last factor may be a point. The row carrying \(w\) cannot project to a vertex in any of the first \(k+1\) factors, either by Lemma 1 or simply because the vertex coordinate \(w\) would overshoot the target coordinate \(1/(r+1)\). Thus that row lies in a minimal face of dimension at least \(k+1\), contradicting the required membership in \(P^{(k)}\).

If \(k\ge n-1\), then \(nk/(k+1)=n-n/(k+1)\) has floor \(n-1\). Hence every coefficient is at most \(1/n\), and their sum forces all of them to equal \(1/n\). The converse is the theorem of Dobbins [4]. This also includes \(n=1\), where the assertion is immediate. \(\square\)

The rounded bound is no larger than the bound in [3, Theorem 3.3], since if \(nk=(k+1)r+t\), with \(0\le t\le k\), then

\[
r+1\ge \frac{nk+1}{k+1}.
\]

Equality occurs for \(t=k\), but there is a strict improvement for every \(t<k\). A second proof of uniform stabilization alone is to use \(k+1\) copies of \(\Delta_{n-1}\), which fit in dimension \(nk\) precisely when \(k\ge n-1\), together with a simplex filler.

**Proposition 3 (optimality of the one-row centroid method).** Fix \(0<w\le1\). Among all finite products of simplices with the product of their centroids as target, the least total dimension that forces the row of weight \(w\) to have minimal face dimension at least \(k+1\), using the coordinate bounds of Lemma 1 alone, equals

\[
(k+1)\lfloor 1/w\rfloor.
\]

**Proof.** If a simplex factor of dimension \(d\) forces lower bound \(m=m_d(w)\ge1\), then \((d+1)w>m\). Since \(d\) is integral, \(d\ge\lfloor m/w\rfloor\ge m\lfloor1/w\rfloor\). The latter inequality is also true for \(m=0\). Therefore any sum of forced dimensions at least \(k+1\) requires at least \((k+1)\lfloor1/w\rfloor\) ambient dimensions. Conversely, putting \(d=\lfloor1/w\rfloor\) gives \((d+1)w>1\), so \(k+1\) copies of \(\Delta_d\) force the required dimension. Lemma 1 is exact coordinatewise, so there is no stronger one-row constraint from a particular centroid product when the sum of the displayed lower bounds is at most \(k\). With a filler factor this argument gives a contradiction in dimension \(nk\) precisely when \(\lfloor1/w\rfloor\le\lfloor nk/(k+1)\rfloor\), equivalently when \(w>1/(\lfloor nk/(k+1)\rfloor+1)\). \(\square\)

This optimality concerns only the specified one-row centroid method. It does not claim that the rounded cap alone suffices for \(\Lambda(n,k)\).

## 3. An exact weighted skeleton theorem for the cube

We first characterize the representation property for \(C=[0,1]^{nk}\). By affine invariance the same result holds for every parallelotope of this dimension.

**Theorem 4 (cube characterization).** Order the positive weights increasingly as \(w_1\le\cdots\le w_n\), with sum one. Then

\[
C=\left\{\sum_{i=1}^n w_i x_i:x_i\in C^{(k)}\right\}
\]

if and only if

\[
\boxed{\displaystyle
w_j\le\sum_{\ell<j}w_\ell\quad(2\le j\le n).}
\]

In particular these inequalities are necessary for membership in \(\Lambda(n,k)\). For \(n\ge2\) they imply \(w_1=w_2\).

**Proof.** A point of the cube lies in \(C^{(k)}\) exactly when at most \(k\) coordinates are strictly between zero and one. Let \(t\in(0,1)\) avoid the finite set of all subset sums of the weights, and consider the diagonal target \((t,\ldots,t)\). In any representation each coordinate column needs at least one interior entry among the \(n\) rows, since a column of only zeroes and ones yields a subset sum. The total number of interior entries is at most \(nk\) and there are \(nk\) columns, so there is exactly one interior entry in each column and exactly \(k\) in each row.

In particular each row \(i\) is the unique interior entry in at least one column (as \(k\ge1\)). The possible coordinate values from that column are contained in

\[
I_i=\bigcup_{S\subseteq\{1,\ldots,n\}\setminus\{i\}}
\left[\sum_{\ell\in S}w_\ell,\ \sum_{\ell\in S}w_\ell+w_i\right].
\]

If every target is representable, every non-subset-sum \(t\) lies in every \(I_i\). Since each \(I_i\) is closed, all of them equal \([0,1]\).

Take \(i=1\). If for some \(j\ge2\) one has \(w_j>\sum_{\ell<j}w_\ell\), then any interval in \(I_1\) either starts at least at \(w_j\) (its subset includes an index at least \(j\)), or ends at most at \(\sum_{\ell<j}w_\ell\) (the subset uses only indices less than \(j\)). Thus the interval union has a gap. This proves necessity.

For sufficiency, fix any pivot row \(i\). Start with the interval \([0,w_i]\) and process the other weights in increasing index order, at each step taking the union of the current set and its translate by the new weight. After processing an initial list, if the current union is an interval \([0,L]\), adjoining weight \(w_j\) preserves the interval property whenever \(w_j\le L\). For \(j<i\) this follows from \(w_j\le w_i\). For \(j>i\), all weights with index less than \(j\) are already included in \(L\), including \(w_i\), so it follows from the assumed prefix inequality. The final union equals \(I_i=[0,1]\).

Now take an arbitrary target \(y\in C\), not necessarily diagonal. Assign its \(nk\) coordinates arbitrarily to pivot rows with exactly \(k\) assigned to each row. For a coordinate \(y_c\) assigned to \(i\), use \(y_c\in I_i\): choose a subset \(S\) of the other indices with starting sum at most \(y_c\) and ending sum at least \(y_c\). Set the entries in those other rows to one for indices in \(S\) and zero otherwise; set the entry in row \(i\) to \((y_c-\sum_{\ell\in S}w_\ell)/w_i\in[0,1]\). The weighted sum in that coordinate is exactly \(y_c\), and only the pivot row can acquire an interior entry. Each row consequently has at most \(k\) such entries. All constructed rows lie in the skeleton, proving the theorem. \(\square\)

The theorem also shows that testing all diagonal cube targets suffices to test all cube targets. For comparison, in the universal problem \(\Lambda(3,1)\) must consist of vectors \((a,b,b)\) up to reordering, where \(b>0,\ b\le a\le2b,\ a+2b=1\). The endpoints \(a=b\) and \(a=2b\) belong by [4] and [3, Theorem 3.1], respectively. The cube theorem does not decide whether any interior values work for every three-dimensional polytope.

## 4. Collective prefix restrictions

In this section order \(\lambda_1\ge\cdots\ge\lambda_n\), and put \(S_t=\sum_{i=1}^t\lambda_i\).

**Theorem 5 (product prefixes).** For every \(\lambda\in\Lambda(n,k)\), every integer \(q\) with \(2\le q\le n\), and every \(t\) with \(1\le t\le n\) and \(\lambda_t>1/q\), one has

\[
\boxed{\displaystyle
S_t+k(n-q+1)\lambda_t\le1.}
\]

For each \(t\) with \(\lambda_t>1/n\), it suffices to test the smallest eligible \(q=\lfloor1/\lambda_t\rfloor+1\), since the left side decreases as \(q\) grows. For \(\lambda_t\le1/n\) there is no eligible \(q\).

**Proof.** Put \(m=k(n-q+1)\). Consider the polytope

\[
P=(\Delta_{q-1})^k\times\Delta_m.
\]

It has total dimension \(nk\). Take the centroid in each of its first \(k\) factors. Choose the final factor target later. Every row whose weight exceeds \(1/q\) must project into a face of dimension at least one in each of the first \(k\) factors. Hence each such row has already used all its \(k\) dimensions, and must project to a vertex of \(\Delta_m\). Its whole weight is assigned to a single coordinate of the final target.

Let \(h=\lambda_t>1/q\). If \(mh\ge1\), the uniform final target has every coordinate \(1/(m+1)<h\). Even one of the first \(t\) weights cannot be assigned to any coordinate, so membership in \(\Lambda(n,k)\) is impossible. Otherwise choose the final target with \(m\) coordinates equal to \(h-\varepsilon\) and its last coordinate \(1-m(h-\varepsilon)>0\), for \(0<\varepsilon<h\). Each of the first \(t\) rows has weight at least \(h\) and is forced to the last vertex. Their total contribution \(S_t\) cannot exceed the last coordinate. Letting \(\varepsilon\) decrease to zero gives the claimed inequality. \(\square\)

The inequalities have an exact interpretation for the resulting separate packing problem. Let \(h_1\ge\cdots\ge h_r>0\) be a list of indivisible masses, with total at most one, and let \(m+1\) nonnegative capacities sum to one. The masses fit into the capacities for *every* capacity vector if and only if \(\sum_{i=1}^t h_i+mh_t\le1\) for every \(1\le t\le r\). Here fitting means assignment of each entire mass to one capacity, without exceeding any capacity. Necessity was exactly the last part of the proof of Theorem 5, including the case \(mh_t\ge1\). For sufficiency, assign the masses in descending order. Before placing \(h_t\), the remaining capacity total is \(1-\sum_{i<t}h_i\ge(m+1)h_t\), so at least one capacity has remaining room at least \(h_t\). Place the mass there and continue. Applied to the list of all weights exceeding \(1/q\), this gives exact universal packing of the forced vertex rows. It is not a sufficiency theorem for their simultaneous representation in the other factors or for the original polytope question.

For example, when \(q=n\) and the vector is unequal, let \(r\) count the weights exceeding \(1/n\). Then \(r\ge1\), and Theorem 5 gives \(1\ge S_r+k\lambda_r>(r+k)/n\). Thus \(r+k<n\). In the next range \(k=n-2\), for \(n\ge3\), an unequal admissible vector can have only one weight above \(1/n\); the rounded cap further bounds that weight by \(1/(n-1)\). These statements are necessary, not a full classification in that range.

**Theorem 6 (simplex prefixes).** For every \(\lambda\in\Lambda(n,k)\) and \(1\le t\le n\),

\[
\boxed{\displaystyle
S_t+\frac{k(n-t)}{k+1}\lambda_t\le1.}
\]

**Proof.** Take the standard simplex of dimension \(d=nk\). Its \(k\)-skeleton consists of points with at most \(k+1\) positive barycentric coordinates. By considering its centroid, any one weight is at most \((k+1)/(d+1)\), as in [3, Theorem 3.3]; if a row with at most \(k+1\) coordinates had a larger weight than this, its total contribution could not fit into those coordinates. In particular \(d\lambda_t/(k+1)<1\).

Set \(h=\lambda_t\). For \(c<h/(k+1)\) sufficiently close to that value and \(c>0\), use the target with \(d\) coordinates equal to \(c\) and last coordinate equal to \(1-dc>0\). Each of the first \(t\) rows has weight at least \(h>(k+1)c\), so cannot assign all its weight to at most \(k+1\) of the small coordinates. Its last coordinate must be positive. Such a row has at most \(k\) other positive coordinates, each contributing at most \(c\). Thus it contributes at least \(\lambda_i-kc\) to the last coordinate. The first \(t\) rows together give \(S_t-ktc\le1-dc\). Let \(c\) increase to \(h/(k+1)\). \(\square\)

At \(t=1\), Theorem 6 reduces exactly to the earlier individual cap from [3, Theorem 3.3]. The later prefixes can impose restrictions not detected by that cap, its rounded improvement, or the cube and product tests.

## 5. Nonredundancy examples

The following examples show that these necessary tests are not simply repetitions of the same bound.

**Product restriction beyond the rounded cap and cube.** Take \(n=5,\ k=2\), and weights

\[
(h,h,h,\ell,\ell),\qquad
\ell=\frac{1-3h}{2},\qquad \frac15<h\le\frac14.
\]

Here \(0<\ell<h\) and \(h\le2\ell\). Hence the ascending cube conditions hold, and the rounded cap \(1/4\) holds. In Theorem 5 with \(q=5,t=3\), however, the left side is \(5h>1\). These weights do not belong to \(\Lambda(5,2)\). In fact, restricting to \(h\le3/13\) makes every simplex prefix inequality hold as well: for \(t=1,2,3\) their left sides are respectively \(11h/3,4h,13h/3\); for \(t=4\) it is \(5/6+h/2\), and for \(t=5\) it is one.

**Simplex restriction beyond the rounded cap, cube and product.** Take \(n=7,\ k=1\) and descending weights

\[
\lambda=\frac1{30}(7,6,5,5,3,2,2).
\]

The maximum weight is at most the rounded cap \(1/4\). The ascending cube conditions hold. To check every product test, the indices \(q=2,3,4\) have no eligible weight; for \(q=5,6,7\), the largest value of \(30(S_t+(8-q)\lambda_t)\) over eligible \(t\) equals \(28,25,28\), respectively. All product tests hold. Yet the simplex condition for \(t=4\) is violated, since

\[
S_4+\frac32\lambda_4
=\frac{23}{30}+\frac{3}{2}\frac5{30}
=\frac{61}{60}>1.
\]

Thus this is another inadmissible vector. The accompanying exact-arithmetic program verifies these examples and finite instances of the general tests; the exclusion proofs themselves are not computational.

## 6. A positive equal-block composition corollary

For completeness, the standard barycenter theorem also transfers weighted positive examples to new lengths by composition. We use the previous results, not an additional universal classification.

**Proposition 7.** Let \(m,r,k\) be positive integers. If each \(\lambda^{(j)}\in\Lambda(r,k)\) for \(1\le j\le m\), then the concatenation

\[
\frac1m\big(\lambda^{(1)},\ldots,\lambda^{(m)}\big)
\]

belongs to \(\Lambda(mr,k)\), up to ordering.

**Proof.** Take an \(mrk\)-polytope \(P\) and target \(y\in P\). By [4] find \(m\) points \(z_j\in P^{(rk)}\) with average \(y\). Let \(F_j\) be a minimal face containing \(z_j\); its dimension \(d_j\) is at most \(rk\). The property defining \(\Lambda(r,k)\) applies also to polytopes of dimension at most \(rk\): for dimension \(d_j<rk\), apply the property to \(F_j\times\Delta_{rk-d_j}\) at the point \((z_j,v)\), where \(v\) is a vertex of the second factor. Strict positivity of the coefficients forces all second-factor projections to equal \(v\), and the first-factor projections then have minimal face dimension at most \(k\). This gives the claimed lower-dimensional version (the full-dimensional case is the definition). Decompose each \(z_j\) using weights \(\lambda^{(j)}\) in \(F_j^{(k)}\). A face of a face is a face of \(P\), so these points are all in \(P^{(k)}\). The average over \(j\) is the desired weighted sum. \(\square\)

Using the old positive vector \((1/2,1/4,1/4)\in\Lambda(3,1)\) from [3, Theorem 3.1], along with \((1/3,1/3,1/3)\), produces explicit three-level vectors in \(\Lambda(3m,1)\) for every \(m\ge2\): choose \(s\) blocks of the first kind and \(m-s\) of the second, with \(1\le s<m\), then divide all coefficients by \(m\). They consist of \(s\) weights \(1/(2m)\), \(2s\) weights \(1/(4m)\), and \(3(m-s)\) weights \(1/(3m)\). This is a consequence of the old composition ingredients; it is not an assertion that all admissible vectors arise by composition.

## 7. Scope, provenance and references

The uniform-stabilization result supplies a complete classification for \(k\ge n-1\), including all \(k\ge2\) for \(n=3\). The other results establish necessary conditions for the broader homogeneous weighted problem, and characterize the parallelotope test exactly. We do not claim sufficiency of their conjunction. In particular, the interior weights \((a,b,b)\) with \(b<a<2b\), \(a+2b=1\), in the universal \(\Lambda(3,1)\) question are not decided here. Dobbins [4, arXiv version, p. 2] reports an unequal-weight triangular-prism obstruction; that remark does not specify the sign or range of its perturbation, and we do not use it to claim exclusion of these interior ratios.

The statements of [1,2] and [3] specify the source problem. Earlier positive results, the individual simplex cap and the fixed-vector exclusion are explicitly credited above. Targeted searches of scholarly titles and abstracts and a bounded public code-repository search found no matching claim for the stated uniform cutoff and the cube and prefix package at the time of this note. This is a research note, not an assertion of exhaustive priority or external peer review. Its general mathematical conclusions are proved above; the companion verifier is an exact finite illustration and arithmetic cross-check.

[1] P. V. M. Blagojević, F. Frick and G. M. Ziegler, *Barycenters of points that are constrained to a polytope skeleton*, 2014 preprint, arXiv:1411.4417v1, Problem 3. <https://arxiv.org/abs/1411.4417v1>

[2] F. Frick, *Combinatorial restrictions on cell complexes*, Ph.D. dissertation, Technische Universität Berlin, 2015, Problem 2.50 (PDF p. 40). <https://d-nb.info/1076082246/34>

[3] M. G. Dobbins and F. Frick, *Barycenters of points in polytope skeleta*, Contemporary Mathematics 764 (2021), 83–88, DOI: 10.1090/conm/764/15330; arXiv:1809.01613v1, Section 3, Theorems 3.1, 3.3 and Corollary 3.4. <https://arxiv.org/abs/1809.01613v1>

[4] M. G. Dobbins, *A point in a nd-polytope is the barycenter of n points in its d-faces*, Inventiones Mathematicae 199 (2015), 287–292, DOI: 10.1007/s00222-014-0523-2; arXiv:1312.4411v3. <https://arxiv.org/abs/1312.4411v3>
