---
title: "The unimodular-entry and paired-modulus cases of the four-dimensional complex Spencer conjecture"
author: "Independent mathematical research note"
date: "2 January 2027"
---

## Abstract

We prove Kobos and Varivoda's sharp complex Spencer bound in dimension four for all matrices with unimodular entries, without an orthogonality assumption. More generally, it holds when one common partition of the four columns into two pairs makes the two moduli in each pair equal within every row. The proof cancels one pair in each of two different rows, and uses the circular orders of the four phase differences to find a common phase for the remaining two rows. When these circular orders differ, a quantitative version gives the bound for a full-dimensional open family with unequal entry moduli. A complementary sufficient condition, based on selecting distinct edges in a graph of four columns, covers additional arbitrary-modulus cases, including the stated sparse-support families. This does not settle the conjecture for all four-by-four matrices.

## 1. Problem and results

Write
\[
 \mathbb T=\{z\in\mathbb C:|z|=1\}.
\]
For a matrix \(A=(a_{rj})\in\mathbb C^{4\times4}\), the four-dimensional instance of Kobos and Varivoda's Conjecture 1.2 [1] is that if \(|a_{rj}|\leq1\) for every row \(r\) and column \(j\), then there exists \(x\in\mathbb T^4\) such that
\[
 \|Ax\|_\infty=\max_{1\leq r\leq4}
       \left|\sum_{j=1}^4 a_{rj}x_j\right|\leq2.
 \tag{1}
\]
This row-sum formulation is equivalent to their inner-product formulation by conjugating the coefficients of the given vectors. The original conjecture is posed for every dimension \(n\geq1\) with bound \(\sqrt n\).

Kobos and Varivoda prove the cases \(n=2,3\) in [1, Theorem 1.5]. In the concluding discussion of Section 4 (p. 26 of the author preprint), they identify even the restriction to unimodular row vectors for \(n\geq4\) as a difficult open case. The separate Conjectures 1.3 and 1.4 concern complex Banach--Mazur distances; we do not treat them as equivalent to the phase-balancing statement. The known real bounds and the authors' real four-dimensional cube/cross-polytope distance result [2] do not establish (1) for arbitrary complex rows.

There is also important older work on unitary matrices. Idel and Wolf [3, Theorem 2] show that a unitary matrix can be scaled by diagonal unitaries to have row and column sums one. In particular, for every \(U\in U(n)\) there exists \(x\in\mathbb T^n\) with \(Ux\in\mathbb T^n\). This biunimodular-vector existence theorem is discussed by Führ and Rzeszotnik [4]. It gives the required balancing for normalized complex Hadamard matrices and their scalar multiples satisfying the entry bounds, in all dimensions. For a complex Hadamard matrix \(H\) of order four, \(H^*H=4I\), so every \(x\in\mathbb T^4\) obeys
\[
 \sum_{r=1}^4|(Hx)_r|^2=4\|x\|_2^2=16.
\]
Hence \(2\) is the sharp bound for any class containing such matrices. Our result goes beyond the unitary case: a unimodular-entry matrix below need not have orthogonal rows or columns, or even be invertible.

**Theorem 1 (common paired moduli).** Suppose \(|a_{rj}|\leq1\) and there is a partition of the four columns into two pairs so that, within every row, the two entries of either pair have equal modulus. Then (1) holds. In particular, it holds for every unimodular-entry matrix of order four.

For clarity, after a column permutation the paired-modulus hypothesis reads
\[
 |a_{r1}|=|a_{r2}|=r_r,\qquad
 |a_{r3}|=|a_{r4}|=s_r
       \qquad(1\leq r\leq4),
 \tag{2}
\]
where \(r_r,s_r\in[0,1]\) may be chosen arbitrarily and independently for the four rows. We prove this result first on the full unit-entry boundary, and then extend to the amplitudes in (2).

**Theorem 2 (crossing-order robustness).** Suppose a matrix \(A\) has no zero entry, and let \(U=(u_{rj})\) be its matrix of entry phases, \(u_{rj}=a_{rj}/|a_{rj}|\). After a common permutation of columns, define the two phase differences
\[
 \alpha_r=\arg(u_{r2}/u_{r1}),\qquad
 \beta_r=\arg(u_{r4}/u_{r3}) \quad\text{in }\mathbb R/(2\pi\mathbb Z).
 \tag{3}
\]
Assume that each list consists of four distinct points on the circle, and that their circular orders of the row indices differ even after allowing reversal. Suppose that for some \(\delta>0\), the shorter circular distances between any two points of each list are at most \(\pi-\delta\). Put \(c=\cos(\delta/2)\). If
\[
  \frac{1+c}{2}\leq |a_{rj}|\leq1
                         \qquad\text{for all }r,j,
 \tag{4}
\]
then (1) holds. This condition does not require equality of any two entry moduli.

**Theorem 3 (distinct safe-pair criterion).** Assume \(|a_{rj}|\leq1\), and call a row active if its sum of entry moduli exceeds \(2\). For each active row \(r\), suppose one can select an unordered pair \(e_r=\{j,k\}\) of different columns such that the sum of the two remaining entry moduli is at most \(1\). Suppose these selected pairs are all distinct. Then (1) holds.

In particular, if every row has at most three nonzero entries, (1) holds whenever at most three rows have support of size three, or whenever all four have support of size three but their supports are not all the same. The criterion also gives dense examples with no restrictions on the phases, as shown in Section 7.

Theorem 1 establishes the full unit-entry subcase of the four-dimensional conjecture. Theorem 2 and Theorem 3 cover additional continuous amplitude families. These results are not a claim of (1) for every matrix subject only to the entrywise bound.

## 2. Pair cancellation and a two-arc observation

First suppose \(U=(u_{rj})\) has unimodular entries. Multiplying each row by a unimodular factor preserves the absolute values of its scalar products. We may therefore write its \(r\)-th row as
\[
 (1,e^{i\alpha_r},e^{i\gamma_r},e^{i(\gamma_r+\beta_r)}).
 \tag{5}
\]
The same \(\alpha_r,\beta_r\) as in (3) appear. For the moment assume the \(\alpha_r\)'s are distinct and the \(\beta_r\)'s are distinct modulo \(2\pi\).

For distinct row indices \(i,j\), choose
\[
 x=(1,-e^{-i\alpha_i},z,-z e^{-i\beta_j}),\qquad z\in\mathbb T.
 \tag{6}
\]
The scalar product in row \(r\) is now \(P_r+zQ_r\), where
\[
 \begin{split}
 P_r&=1-e^{i(\alpha_r-\alpha_i)},\\
 Q_r&=e^{i\gamma_r}(1-e^{i(\beta_r-\beta_j)}).
 \end{split}
 \tag{7}
\]
The first pair is cancelled in row \(i\) and the second in row \(j\). Thus their respective absolute values are at most \(2\) for every \(z\); we need to meet the bounds in the two remaining rows \(k,l\).

For either remaining row, both \(P_r,Q_r\) are nonzero. Put \(u=|P_r|/2\), \(v=|Q_r|/2\), so \(0<u,v\leq1\). Let \(C_r\) be the point of \(\mathbb T\) with argument \(\arg(-P_r/Q_r)\). For an angular displacement \(\phi\in[-\pi,\pi]\) from \(C_r\) to \(z\),
\[
 \frac{|P_r+zQ_r|^2}{4}=u^2+v^2-2uv\cos\phi .
\]
The good choices of \(z\) (those giving the bound \(2\)) form the closed arc with center \(C_r\) and half-width
\[
 W_r=\arccos(-q'_r),\qquad
 q_r=\frac{1-u^2-v^2}{2uv},\quad
 q'_r=\min(q_r,1).
 \tag{8}
\]
When \(q_r\geq1\) the entire circle is good. The quadratic \(u^2+v^2-uv\) is convex on the square \([0,1]^2\): its Hessian is positive definite, and the maximum over the square is at most the maximum of its four corner values, namely \(1\). Hence \(q_r\geq-1/2\) and
\[
 W_r\geq\pi/3.
 \tag{9}
\]
Two closed arcs with centers separated by shorter circular distance at most the sum of their half-widths always meet. This follows by taking a point on a shortest circular path between the centers at distances no greater than the two respective half-widths. We shall use (8)--(9) in two distinct ways.

## 3. Different circular orders

For a circular ordering of four labelled points, exactly one of the three partitions of the labels into two pairs is alternating: the points of the two pairs are encountered alternately during a circuit of the circle. This is the partition by the two pairs of opposite points in the circular order. A circular order up to cyclic rotation and reversal is determined by this unique alternating partition.

Suppose that the circular orders of \((\alpha_r)\) and \((\beta_r)\), considered up to reversal, differ. Their alternating partitions are different. We can select a partition \(\{i,j\}\,|\,\{k,l\}\) which is alternating for exactly one list. Consider the two choices of (6) obtained by taking cancelling rows \(i,j\) or \(j,i\). We show that the relative good-arc center angle between the two remaining rows \(k,l\) changes by \(\pi\) when passing from one choice to the other.

To check the claim, choose real representatives of all angles in \([0,2\pi)\). In (7) use
\[
 1-e^{it}=-2i e^{it/2}\sin(t/2).
\]
For distinct rows the sine is nonzero. The center \(C_r\) thus has argument
\[
 \frac{\alpha_r-\beta_r}{2}-\gamma_r
      +\frac{\beta_j-\alpha_i}{2}
      \pmod\pi ,
 \tag{10}
\]
with the choice of lift from modulo \(\pi\) to modulo \(2\pi\) determined by the signs of the two sine factors in (7) and the common minus sign in \(-P_r/Q_r\).

More explicitly, in the quotient of the two centers \(C_k/C_l\), the factor
\[
 \exp\left(i\left[
    \frac{\alpha_k-\alpha_l-\beta_k+\beta_l}{2}
                      -\gamma_k+\gamma_l\right]\right)
\]
is independent of the selected cancellation assignment. Up to this factor, the quotient is the sign product
\[
 \begin{split}
 \Sigma_{ij}={}&
 \operatorname{sgn}\left(
        \sin\frac{\alpha_k-\alpha_i}{2}
        \sin\frac{\alpha_l-\alpha_i}{2}\right)\\
 &{}\cdot
 \operatorname{sgn}\left(
        \sin\frac{\beta_k-\beta_j}{2}
        \sin\frac{\beta_l-\beta_j}{2}\right).
 \end{split}
 \tag{11}
\]
Indeed inverses of nonzero real signs equal themselves, so the phase quotient has precisely this sign, regardless of the positive magnitudes.

For the \(\alpha\)-list, the first sign in (11) is negative exactly when \(\alpha_i\) lies between \(\alpha_k,\alpha_l\) in the chosen linear representatives. Replacing \(i\) by \(j\) changes this sign exactly when one and only one of \(\alpha_i,\alpha_j\) lies in that interval. This is the alternating property of the partition on the circle, independent of the chosen starting point. The same statement holds for the \(\beta\)-list with \(j\) replaced by \(i\). By our choice of partition, exactly one of the two signs changes. Hence the relative center factor in (11) is multiplied by \(-1\), proving the claim.

Given two angles differing by \(\pi\), at least one has shorter circular distance from \(0\) at most \(\pi/2\). It follows that for one of the two cancellation assignments, the centers for rows \(k,l\) have distance at most \(\pi/2\). By (9), the sum of the half-widths of their good arcs is at least \(2\pi/3>\pi/2\). The arcs meet, and the corresponding \(z\) in (6) gives \(\|Ux\|_\infty\leq2\).

## 4. Equal circular orders

The remaining possibility for the distinct phase differences is that the two circular orders agree up to reversal. If necessary, interchange columns 3 and 4, which reverses the \(\beta\)-list and does not change the existence problem. Relabel rows so that the circular order of both lists is \(1,2,3,4\).

Write the positive half-gaps in the \(\alpha\)-list as \(a_1,a_2,a_3,a_4\) in this order; \(a_r\) is half the counterclockwise angular distance from point \(r\) to point \(r+1\), with indices cyclic. Define \(b_1,b_2,b_3,b_4\) in the same way for the \(\beta\)-list. Thus
\[
 a_1+a_2+a_3+a_4=b_1+b_2+b_3+b_4=\pi .
 \tag{12}
\]
Each half-gap belongs to \((0,\pi)\). Consider the choice of cancellation rows \(i=1,j=3\) and its swap \(i=3,j=1\). Their remaining rows are \(2,4\) in both cases. By (7), the normalized magnitudes \(u,v\) for these rows are the sines of the half-gaps in the following array:
\[
 \begin{array}{c|cc}
 \text{cancelling rows }(i,j)
         &\text{row }2:\ (u,v)&\text{row }4:\ (u,v)\\ \hline
 (1,3)&(\sin a_1,\sin b_2)&(\sin a_4,\sin b_3)\\
 (3,1)&(\sin a_2,\sin b_1)&(\sin a_3,\sin b_4)
 \end{array}
 \tag{13}
\]
Here the sine is unchanged on replacing a half-gap \(a\) by \(\pi-a\), which accounts for a gap crossing the chosen cut on the circle. The total of all eight half-gaps appearing in (13) is \(2\pi\), by (12). Therefore at least one assignment has the sum of its four half-gaps at most \(\pi\). Fix this assignment and denote the half-gaps used for the two remaining rows by \((\theta,\varphi)\) and \((\theta',\varphi')\). Put
\[
 s_1=\theta+\varphi,\qquad s_2=\theta'+\varphi',
 \qquad s_1+s_2\leq\pi.
\]
Both \(s_1,s_2\) are positive.

For \(u=\sin\theta\) and \(v=\sin\varphi\), a trigonometric identity gives
\[
 \begin{split}
 q&=\frac{1-\sin^2\theta-\sin^2\varphi}
                 {2\sin\theta\sin\varphi}\\
  &=\cos(\theta+\varphi)
     +\frac{\cos^2(\theta+\varphi)}
                   {2\sin\theta\sin\varphi}
   \ \geq\ \cos(\theta+\varphi).
 \end{split}
 \tag{14}
\]
For the identity, the numerator is
\(\cos(\theta+\varphi)\cos(\theta-\varphi)\), and
\(2\sin\theta\sin\varphi=\cos(\theta-\varphi)-\cos(\theta+\varphi)\).
The denominators are positive. Clipping \(q\) above at \(1\) does not invalidate the lower bound in (14), since a cosine is at most one.

Apply (14) to the two rows. The sum of their clipped \(q\)'s is at least
\[
 \cos s_1+\cos s_2
       =2\cos\frac{s_1+s_2}{2}\cos\frac{s_1-s_2}{2}\geq0.
\]
Both cosine factors are nonnegative because \(s_1,s_2\geq0\) and \(s_1+s_2\leq\pi\). If \(q'_k+q'_l\geq0\) for two numbers in \([-1,1]\), then
\(\arccos(-q'_k)+\arccos(-q'_l)\geq\pi\), by monotonicity of the inverse cosine and \(\arccos(-t)=\pi-\arccos(t)\). Thus the half-widths in (8) sum to at least \(\pi\). The two good arcs meet irrespective of the center positions, since any shorter circular distance is at most \(\pi\).

This proves (1) for every unit-entry matrix for which the two lists of phase differences are distinct within each list. That condition is dense in the space of unit-entry matrices: one can perturb independently the phases of the second and fourth columns to remove all ties. For an arbitrary unit-entry matrix, take a sequence of such perturbations converging to it and for each perturbed matrix choose the phase vector just proved to exist. Compactness of \(\mathbb T^4\) gives a converging subsequence of the phase vectors. The continuity of each row sum shows that its limit satisfies the same closed bounds. All degenerate cases, including equal phase differences or coincident rows, are thus covered.

## 5. From unimodular to common paired moduli

Now suppose (2) holds, allowing zero moduli. Let \(U\) have the same phases as the nonzero entries of \(A\), and fill arbitrarily the positions of the zero entries with unit complex numbers. Then the first two entries of row \(r\) of \(A\) are \(r_r\) times those of \(U\) and the last two are \(s_r\) times those of \(U\). The unit-entry theorem just proved gives a single \(x\in\mathbb T^4\) with \(\|Ux\|_\infty\leq2\).

In a fixed row let \(P\) be its sum over the first two entries of \(U\) and \(Q\) the sum over the last two entries, already including the common choice of \(x\). Both \(|P|\leq2\) and \(|Q|\leq2\) by the triangle inequality, and \(|P+Q|\leq2\). For \(r=r_r\), \(s=s_r\),
\[
 rP+sQ
   =(1-r)(1-s)\cdot0+r(1-s)P+(1-r)sQ+rs(P+Q).
\]
The coefficients are nonnegative and sum to one. Thus \(rP+sQ\) is in the closed disk of radius two, by convexity of the disk and membership of all four displayed points. This works simultaneously in every row, since the phase vector has not changed. Theorem 1 follows, with no positivity assumption on \(r_r,s_r\).

## 6. Quantitative robustness for crossing circular orders

Under the hypotheses of Theorem 2, apply the construction in Section 3 to the phase matrix \(U\), after row normalization as in (5). Each nonzero angular difference used in (7) has shorter circular distance at most \(\pi-\delta\). The absolute value of its half-sine is at most
\(\sin((\pi-\delta)/2)=\cos(\delta/2)=c\). Therefore all the normalized pair magnitudes \(u,v\) in (8) are at most \(c\).

Use the cancellation assignment found in Section 3 with the two remaining centers separated by distance at most \(\pi/2\), and choose \(z\) to be the midpoint of a shortest circular path between them. Its displacement from each center is at most \(\pi/4\). In either of the two remaining rows the exact row norm satisfies
\[
 \frac{|P_r+zQ_r|^2}{4}
 \leq u^2+v^2-\sqrt2\,uv
 \leq c^2 .
 \tag{15}
\]
For the last inequality, the quadratic \(u^2+v^2-\sqrt2\,uv\) has positive definite Hessian, so on \([0,c]^2\) it is bounded by the maximum of its corner values \(0,c^2,c^2,(2-\sqrt2)c^2\), which is \(c^2\). In the two cancellation rows, the uncancelled pair has magnitude at most \(2c\). Thus the same \(x\) satisfies \(\|Ux\|_\infty\leq2c\).

For any \(A\) satisfying (4), the same phase vector gives, in every row,
\[
 |(Ax)_r|\leq |(Ux)_r|+\sum_{j=1}^4|a_{rj}-u_{rj}|
          = |(Ux)_r|+\sum_{j=1}^4(1-|a_{rj}|)
          \leq2c+2(1-c)=2.
\]
The equality uses the common entry phases. This proves Theorem 2.

The class has nonempty interior in the full real space of complex four-by-four matrices satisfying the entry bounds. For instance, take a phase matrix with \(\alpha\)-list
\((0,\pi/12,\pi/6,\pi/4)\) and \(\beta\)-list
\((0,\pi/6,\pi/12,\pi/4)\), and any third-column phases as in (5). The orders differ even up to reversal, and all the circular distances are less than \(\pi/2\), so the condition holds with \(\delta=\pi/2\) and \(c=1/\sqrt2\). These phase conditions are strict and persist in an open neighborhood. Independently choose every modulus strictly between \((1+1/\sqrt2)/2\) and \(1\). They need not agree within any pairs. The resulting conditions define a nonempty open family in amplitude and phase coordinates, hence also in the usual topology of the matrix space. In particular, this result does not merely rescale the common paired-modulus case.

## 7. A distinct safe-pair argument and sparse supports

We prove Theorem 3 by a different, elementary argument. For an active row \(r\), choose its designated pair \(e_r=\{j,k\}\) as in the statement. Write the two entries as \(a_{rj}=R e^{i\eta}\) and \(a_{rk}=S e^{i\xi}\) with \(0\leq R,S\leq1\); choose arbitrary phases at zeros. If the relative phase of the two terms \(a_{rj}x_j,a_{rk}x_k\) is in the closed interval of angles
\[
 [2\pi/3,4\pi/3]\pmod{2\pi},
 \tag{16}
\]
then their sum has squared modulus at most \(R^2+S^2-RS\leq1\), again by the convex corner bound used in Section 2. The other two terms of this row have moduli summing to at most \(1\). Hence (16) guarantees the desired row bound by the triangle inequality. The constraint remains sufficient if one or both of the chosen entries are zero.

The selected pairs form a simple graph on the four column indices, with at most four edges, because they are distinct. Every connected component of this graph is a tree or a unicyclic graph (an isolated vertex is allowed). In fact a component with at most three vertices has at most as many edges as vertices, and a component with four vertices has at most four edges. A connected simple graph with at most as many edges as vertices has at most one cycle.

Write \(x_j=e^{i\theta_j}\). On an oriented edge \(j\to k\) the requirement (16) is that \(\theta_k-\theta_j\) belongs to a specific translated closed circular arc of length \(2\pi/3\). Reversing the orientation reflects the arc and preserves its length. Such edge requirements are always simultaneously satisfiable on a tree: choose a reference phase at a root vertex, and extend along each edge by choosing a permissible phase difference.

If the component is unicyclic, orient its cycle consistently. Choose real closed interval lifts of the arc constraints on the cycle edges. The sum of these intervals is a closed interval whose length is the sum of their lengths, since the Minkowski sum of two real closed intervals adds their endpoints, and the assertion follows iteratively. A simple cycle has length at least three, so the resulting interval has length at least \(2\pi\). It contains a multiple of \(2\pi\). We may choose one value from each lifted arc with that multiple as their sum. Integrating the chosen differences around the cycle defines consistent vertex phases modulo \(2\pi\). Extend to the attached trees as above, and perform this construction for each graph component. The resulting single phase vector satisfies every active row's constraint. Nonactive rows obey (1) by the triangle inequality for every unimodular vector. This proves Theorem 3.

To see the sparse-support consequence, each active row has support size three, since a row with at most two entries of modulus at most one has sum of moduli at most two. Any pair of the three support columns is safe: the remaining two entries consist of one possibly nonzero entry and a zero. Its three candidate pairs are the edges of a triangle on the column graph. For any collection of \(m\leq3\) active rows, the union of their candidate pairs has size at least \(3\geq m\). If all four rows are active, and their supports are not all the same triple, the union of the candidate pairs of all four contains the edges from two distinct triangles on four vertices; these triangles have exactly one edge in common and so their union has five edges. Hall's marriage theorem supplies distinct representatives in both situations. Thus Theorem 3 applies.

There are also simple full-support unequal-amplitude examples of this criterion. Suppose in each row, three entries have modulus in \((2/3,3/4)\) and the other entry has modulus in \((1/8,1/5)\), where the supports of the three larger entries are not all the same across the four rows. Every sum of row moduli is greater than \(2\), and all entries can be nonzero. Any pair chosen from its three larger entries is safe, since the remaining magnitudes sum to less than \(3/4+1/5<1\). The same candidate-triangle and Hall argument gives four distinct safe pairs. Thus (1) holds for every choice of phases in this explicitly described open amplitude family, even if the moduli within each row's pairs are different.

## 8. Reproducible checks and scope

The proof uses closed arcs, compactness, and elementary identities over continuous spaces. It is not a finite sampling argument on the space of possible matrices. The companion standard-library Python program uses exact integer and rational arithmetic to check the angular sign combinatorics and gap exchanges, the rational versions of the trigonometric and corner-bound identities, the sparse Hall conditions, and illustrative exact complex matrix witnesses for the three results. It includes discrete examples of choosing consistent cycle differences; these examples are not the justification for the continuous interval proof. The exact recorded output is in the companion verification file.

We have not inferred the arbitrary-modulus case from the unimodular-entry case: reducing a single coefficient can increase the absolute value of a row sum through loss of cancellation. The proofs in Sections 5 and 6 require their respective paired-modulus and quantitative amplitude hypotheses; the graph condition in Section 7 is an alternative sufficient condition. Matrices outside these classes remain unaddressed by this note. Nor do we assert a new result for general \(n\geq5\), an equality classification, or any new general Banach--Mazur distance theorem.

Our bounded priority searches found no matching result for the unit-entry four-dimensional problem in the sources examined. In particular, the public formalization status summary [5] of the original paper reports unconditional complex Spencer proofs only in dimensions two and three, using explicit conjecture hypotheses for the general-dimensional implications; its higher-dimensional counterexample concerns the different determinant inequality in the original Remark 3.2, rather than Conjecture 1.2. We do not claim absolute priority or external peer review.

## References

[1] T. Kobos and M. Varivoda, *A Complex Analogue of Spencer's Six Standard Deviations Theorem and the Complex Banach--Mazur Distance*, [arXiv:2602.12868v1](https://arxiv.org/html/2602.12868v1) (2026). See Conjectures 1.2--1.4, Theorem 1.5, Section 4 and its concluding discussion (p. 26).

[2] T. Kobos and M. Varivoda, *On the Banach--Mazur Distance in Small Dimensions*, Discrete & Computational Geometry **74** (2025), 399--427. Real normed-space results, not the complex phase-balancing bound.

[3] M. Idel and M. M. Wolf, *Sinkhorn normal form for unitary matrices*, Linear Algebra and its Applications **471** (2015), 76--84, DOI: [10.1016/j.laa.2014.12.031](https://doi.org/10.1016/j.laa.2014.12.031); [arXiv:1408.5728v3](https://arxiv.org/abs/1408.5728v3), Theorem 2.

[4] H. Führ and Z. Rzeszotnik, *On biunimodular vectors for unitary matrices*, Linear Algebra and its Applications **484** (2015), 86--129, DOI: [10.1016/j.laa.2015.06.019](https://doi.org/10.1016/j.laa.2015.06.019); [arXiv:1506.06738v1](https://arxiv.org/abs/1506.06738v1).

[5] Public AI-assisted formalization status summary for [1], [pinned revision 1159bbbade0a6fc16bc8f303f95ff344090e204b](https://github.com/google-deepmind/formal-papers-2026/blob/1159bbbade0a6fc16bc8f303f95ff344090e204b/arxiv/2602.12868/README.md), Scope & Verification Status and Mathematical Overview. Cited for its stated scope, not an independent claim of verification of an extension.
