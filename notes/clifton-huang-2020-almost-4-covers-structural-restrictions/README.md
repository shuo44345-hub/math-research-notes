---
title: "Two structural restrictions on almost 4-covers of the Boolean cube"
author: "Mathematical research notes"
date: "2027-01-01"
---

## 1. Problem and results

Let \(Q_n=\{0,1\}^n\). An almost 4-cover is a multiset of real affine hyperplanes avoiding the origin and containing every other vertex of \(Q_n\) at least four times. Normalize each of its hyperplane equations as

\[
\sum_{i=1}^n a_{hi}x_i=1.
\]

This normalization is unique because the hyperplane avoids the origin. Repetitions of hyperplanes are counted by distinct row indices \(h\).

Clifton and Huang [1, Theorem 2.3] proved that for \(n\ge3\) the minimum size \(f(n,4)\) belongs to \(\{n+5,n+6\}\), with \(f(n,4)=n+5\) for \(3\le n\le5\). Their Conjecture 4.1 predicts \(f(n,k)=n+\binom{k}{2}\) for each fixed \(k\) and sufficiently large \(n\); immediately following it they specifically propose \(f(n,4)=n+6\) for \(n\ge6\).

We give two necessary conditions for any putative almost 4-cover with only \(n+5\) members. The first yields the conjectured eventual value within the nonnegative-coefficient family, and also constrains covers with arbitrary signs. The second is a quantitative extension of the restricted problem concerning covers containing the coordinate hyperplanes.

**Theorem 1 (Nonnegative columns).** Suppose an almost 4-cover has \(m=n+5\) members. Write \(a_i=(a_{1i},\ldots,a_{mi})\) for its \(i\)-th column, and let \(N_+\) be the number of columns whose entries are all nonnegative. Set

\[
B=10\cdot 6!\cdot10^6.
\]

If \(N_+>B\), there exist two row indices common to every nonnegative column, and every such column consists of exactly four entries equal to one, with all other entries zero: two of the ones are in the common rows, and the other two are in private rows disjoint from the private rows of every other nonnegative column. In particular,

\[
2N_++2\le m,
\qquad
N_+\le\left\lfloor\frac{n+3}{2}\right\rfloor.
\tag{1}
\]

Consequently, for \(n>2B+3\), any \((n+5)\)-member almost 4-cover has at least \(\lceil(n-3)/2\rceil\) columns containing a strictly negative coefficient. Moreover, if all normalized coefficients are nonnegative, then for every \(n>B\) the minimum size of an almost 4-cover in that family is exactly \(n+6\).

The threshold is intentionally crude. The mathematical assertion concerns columns of the full normalized matrix, not simply the presence of a nonnegative hyperplane. In particular, (1) applies even if some other columns have negative entries.

**Theorem 2 (Missing coordinate planes).** Suppose an almost 4-cover has \(m=n+5\) members and contains \(n-r\) distinct coordinate hyperplanes from \(\{x_i=1:1\le i\le n\}\). Then

\[
n-r<6\,[28(r+5)]^{r+5}.
\tag{2}
\]

Thus along any sequence of such covers with \(n\to\infty\), the number \(r\) of absent coordinate hyperplanes is \(\Omega(\log n/\log\log n)\). For every fixed \(r\), sufficiently large dimensions are excluded, even with completely arbitrary signs and real coefficients on the remaining planes.

For the exact upper bound within the nonnegative family, use all \(x_i=1\) once and use \(\sum_i x_i=t\) with multiplicity \(4-t\) for \(t=1,2,3\). Every vertex of weight \(t<4\) then has multiplicity four, and vertices of weight at least four are already covered by the coordinate planes. This is the old upper construction [1]. The old lower bound \(n+5\) for \(n\ge3\) combines with Theorem 1 to give the nonnegative-family conclusion. Since \(N_+=n>B\) would force \(2n+2\le n+5\), a cover of size \(n+5\) is impossible there.

These results do not establish the unrestricted \(n\ge6\) assertion, or even the unrestricted eventual assertion.

### Relationship with earlier work

The polynomial problem has a different answer: Sauermann and Wigderson [2, Theorem 1.3] proved the sharp degree bound \(n+2k-3\) for a polynomial not vanishing at zero and vanishing with multiplicity at least \(k\) at every other cube vertex, for \(k\ge2\) and \(n\ge2k-3\). In particular the sharp bound is \(n+5\) for \(k=4\) and \(n\ge5\). The argument below uses that the polynomial is a product of actual affine linear factors, not merely that it has the required zeros.

The case of covers containing all coordinate hyperplanes for sufficiently large \(n\) is old: the remark following Conjecture 4.2 in [1, author's version v2, pp. 13–14] gives Alon's proof using Ramsey theory. In addition, Clifton's 8 April 2025 lecture [3, slides 30–31] explicitly reports a theorem, credited there to Alon (2020) and Clifton (2024++), for the case of containing at least \(n-2\) coordinate hyperplanes. We credit this reported restricted result (the slides do not specify a dimensional threshold). Theorem 2 goes beyond a fixed allowance of two omissions, with a condition on an unbounded number of missing coordinate hyperplanes. The proof does not rely on the reported theorem.

The original conjecture is restated as Conjecture 16 of [4], where the stability methods concern mainly fixed dimension and large multiplicity. The extension to larger Cartesian grids in [5, Theorems 1.4 and 1.8] still gives \(n+5\) as the general lower bound in the present fixed-multiplicity problem on the Boolean cube. Neither the old lower bound nor the all-coordinate-plane case is claimed as new here.

## 2. Cubic coefficient identities

Assume now that the almost 4-cover has \(m=n+5\) members. Introduce its product polynomial

\[
P(x)=\prod_{h=1}^m\left(1-\sum_{i=1}^n a_{hi}x_i\right).
\]

It has total degree at most \(n+5\), \(P(0)=1\), and at every nonzero cube vertex its translated polynomial has no monomials of total degree less than four.

For a nonnegative integer \(r\) and a univariate polynomial \(F\), define the linear functional

\[
\Lambda_r(F)=
\operatorname{Res}_{z=0}\frac{F(z)}{z^{r+1}(z-1)^{r+1}}
+\operatorname{Res}_{z=1}\frac{F(z)}{z^{r+1}(z-1)^{r+1}}.
\]

Here a residue is the coefficient of the power \(-1\) in the local Laurent series. This functional is zero on polynomials of degree at most \(2r\): for such polynomials the displayed rational function is \(O(z^{-2})\) at infinity, and its two finite residues sum to zero (equivalently, compare the coefficient of \(z^{-1}\) in the partial-fraction expansion at infinity).

For every multi-index \(\alpha=(\alpha_1,\ldots,\alpha_n)\) of nonnegative integers with \(|\alpha|=3\), the tensor product of the functionals \(\Lambda_{\alpha_i}\) annihilates \(P\). Indeed, a monomial not annihilated would have degree at least \(\sum_i(2\alpha_i+1)=n+6\). Expanding the tensor product as a sum of iterated residues over cube vertices, every nonzero vertex contributes zero: after factoring off the local poles, the total required degree of a Taylor coefficient is three, whereas \(P\) vanishes to order at least four there. At the origin the nonzero constant sign from the denominators can be canceled. Hence

\[
[x^\alpha]P(x)\prod_{i=1}^n(1-x_i)^{-\alpha_i-1}=0
\qquad(|\alpha|=3).
\tag{3}
\]

The expansion here is a formal power series at zero; factors depending on a variable with zero exponent contribute only their constant term.

**Lemma 3.** Every nonnegative column \(a_i\) has at most six positive entries, and at most two positive entries unequal to one.

*Proof.* At the vertex \(e_i\) at least four rows have \(a_{hi}=1\). In (3), put \(\alpha=3e_i\) and set all other variables to zero. Cancel four factors \((1-x_i)\) from the product against the denominator. The coefficient of \(x_i^3\) is the negative of the third elementary symmetric polynomial of the remaining coefficients in column \(i\). If all these coefficients are nonnegative, the vanishing of this elementary symmetric polynomial implies that at most two of them are positive. This proves both assertions.

For every column \(i\), whether or not it is nonnegative, define

\[
s_i=\sum_h a_{hi},\qquad t_i=s_i-2,
\quad g_{ij}=\sum_h a_{hi}a_{hj},
\quad h_{ijk}=\sum_h a_{hi}a_{hj}a_{hk}.
\]

For three distinct column indices, equation (3) gives

\[
t_it_jt_k=t_i g_{jk}+t_j g_{ik}+t_k g_{ij}-2h_{ijk}.
\tag{4}
\]

For completeness, set all other variables to zero and compute the coefficient of \(x_ix_jx_k\) in
\(G=P\prod_{\ell\in\{i,j,k\}}(1-x_\ell)^{-2}\).
It is legitimate to work in the truncated formal ring where each of \(x_i^2,x_j^2,x_k^2\) is zero. The logarithm of \(G\) in this ring has square-free linear coefficients \(-t_\ell\), square-free quadratic coefficients \(-g_{uv}\), and cubic coefficient \(-2h_{ijk}\), by \(\log(1-u)=-u-u^2/2-u^3/3+\cdots\). Exponentiating, the cubic coefficient of \(G\) is

\[
-2h_{ijk}+t_i g_{jk}+t_j g_{ik}+t_k g_{ij}-t_it_jt_k.
\]

Its vanishing in (3) proves (4).

## 3. A sunflower of nonnegative columns

We give the finite combinatorial argument used in Theorem 1. A sunflower is a family of indexed sets whose pairwise intersections are all the same set \(C\), called the core. The sets obtained by deleting \(C\) (the petals) are pairwise disjoint. Identical sets with distinct indices may form a sunflower with empty petals.

We use the following elementary sunflower bound: a family of distinct \(d\)-element sets with more than \(d!(L-1)^d\) members contains a sunflower of \(L\) sets, for \(L\ge2\). To see this, use induction on \(d\). The claim is vacuous when \(d=0\). A maximal pairwise disjoint family either has at least \(L\) sets, giving the desired sunflower with empty core, or its union has at most \(d(L-1)\) elements and meets every member. Some element then belongs to more than \((d-1)!(L-1)^{d-1}\) members. Delete that element from those distinct sets, apply induction, and restore it to their common core.

Let \(S_i=\{h:a_{hi}>0\}\) for a nonnegative column. By Lemma 3, \(4\le |S_i|\le6\). If more than \(B=10\cdot6!\cdot10^6\) nonnegative columns exist, their indexed supports contain an 11-member sunflower: either 11 indexed supports coincide, or the number of distinct supports exceeds \(6!10^6\). In the latter case pad each distinct support of size less than six to size six using elements private to that support, apply the sunflower bound with \(d=6,L=11\), and remove the padding. Its core contains no padding elements, and the petals of the original supports remain disjoint. Choose one actual column index per support in this construction.

Write \(C\) for the common core and \(D_i=S_i\setminus C\) for the petal of a chosen sunflower column. Let \(p_i\) be the number of ones in its petal.

**Lemma 4.** At most two of the 11 sunflower columns have \(p_i\le1\).

*Proof.* Suppose three distinct sunflower columns have \(p_i\le1\). For a pair of them, the vertex consisting of just these two coordinates must be covered by at least four rows. A row outside the core contributes a hit only if it is a petal row with coefficient one in one of the two columns; altogether these contribute at most two hits. A core row has positive coefficients in both columns. It can hit the pair only if both coefficients are strictly between zero and one. By Lemma 3, there are at most two such rows for either column. Achieving four hits therefore forces equality in both bounds: each column has exactly one petal one and exactly two nonunit positive core entries, in the same pair of rows, whose coefficients sum to one across the two columns. Applying this to all three pairs forces the same two nonunit core rows for all three columns; in each of these rows the three positive coefficients must all equal \(1/2\). Every other core coefficient in these columns is one, because the two exceptional entries already account for all nonunit positive entries permitted by Lemma 3.

Now select the three coordinates. The two exceptional core rows have sum \(3/2\), and every other core row has sum three; none hits. There are only three unit petal entries. Rows outside the union of the supports have sum zero. Hence at most three rows hit, a contradiction.

It follows that at least nine of the sunflower columns have \(p_i\ge2\). Call these the anchors. For each anchor form a new nonnegative vector \(v_i\), indexed by the core rows together with distinct extra labels \(d_i\) (one private label for each anchor), as follows. Keep the original coefficients on the core, put mass

\[
v_i(d_i)=\sum_{h\in D_i}a_{hi}-2\ge0,
\]

and put zero in all other extra labels. The sum of the entries of \(v_i\) is \(t_i\). For any two distinct anchors their original positive supports outside the core are disjoint. Thus their pair product sum, and the triple product sum for any three distinct anchors, are unchanged upon replacing the columns by these vectors.

For distinct anchors \(i,j,k\), inclusion-exclusion on triples of labels now gives

\[
\begin{split}
\sum_{u,v,w\ \text{pairwise distinct}}
v_i(u)v_j(v)v_k(w)
&=t_it_jt_k-t_i g_{jk}-t_j g_{ik}-t_k g_{ij}+2h_{ijk}\\
&=0
\end{split}
\tag{5}
\]

by (4). The coefficient two in inclusion-exclusion arises because each pair-equality event contributes one diagonal term, their three pairwise intersections and their triple intersection are all the event that all labels agree. Every summand on the left is nonnegative, so no three anchors can choose three distinct labels with positive mass.

Each anchor has positive mass at every core label. If \(|C|\ge3\), three anchors can choose three distinct core labels, contradicting (5). If \(|C|\le1\), each anchor has at least four unit entries, hence at least three petal ones. Its private extra mass is positive; three anchors can choose their three distinct extra labels, again a contradiction. Therefore \(|C|=2\). Any anchor with positive mass on its extra label could choose that label while two other anchors choose the two core labels, which is impossible. Every extra mass is therefore zero, so every anchor's petal has total mass exactly two.

Each such column has at least four ones, at most two of them in the core. The two units of petal mass must consequently be precisely two ones, and the two core coefficients must be one. These are all the positive entries. Thus the nine or more anchors have the identical two core rows with coefficient one, and two unit petal rows apiece, all petals disjoint.

## 4. Completion of Theorem 1

Let \(j\) be any nonnegative column, possibly one of the anchors. Its support has at most six rows. Since the anchor petals are nonempty and pairwise disjoint, its support meets at most six of these petals. Choose two distinct anchor columns \(i,k\) whose petals avoid the support of \(j\); neither can be \(j\), since an anchor has a nonempty petal. Put

\[
c_j=\sum_{h\in C}a_{hj}.
\]

The two chosen anchors each have \(t_i=t_k=2\), and their pair product sum is two. Their pair product sums with column \(j\) each equal \(c_j\); their triple product sum with \(j\) also equals \(c_j\). Substituting into (4) gives

\[
4t_j=2t_j+2c_j+2c_j-2c_j,
\qquad t_j=c_j.
\]

It follows that the total mass of column \(j\) outside \(C\) is \(s_j-c_j=2\). Since \(j\) has at least four ones, and there are only two core rows, both core entries must be one and the outside mass must consist of exactly two further ones. Nonnegativity ensures that all other entries vanish.

This proves the asserted form for every nonnegative column, not just the sunflower. For a pair of distinct nonnegative columns the two core rows have sum two, and an outside row hits the pair vertex exactly when it belongs to just one of their two-element private supports. Four hits require these supports to be disjoint. All \(N_+\) nonnegative columns consequently require \(2N_+\) distinct private rows in addition to the two common rows. This proves (1).

To obtain the negative-column conclusion for \(n>2B+3\), if \(N_+>B\) apply (1); otherwise \(N_+\le B\le\lfloor(n+3)/2\rfloor\) directly. In both cases the number of remaining columns is at least \(\lceil(n-3)/2\rceil\), as claimed.

## 5. Quantitative removal of coordinate planes

Here no sign assumption is made. Let \(r\) denote the number of absent coordinate hyperplanes, and choose one indexed occurrence of each of the other \(n-r\) coordinate planes. Remove just these chosen occurrences. Even if there are repetitions, exactly

\[
M=r+5
\]

indexed hyperplanes remain. Permute coordinates to put the \(r\) absent coordinates in a vector \(y\) and call the other coordinates the available ones. Denote the coefficient vector of the absent coordinates in residual row \(h\) by \(b_h\), and the residual coefficient of available coordinate \(j\) by \(c_{hj}\).

Suppose, towards a contradiction, that there are at least \(6(28M)^M\) available coordinates. We will extract a subset of columns on which the remaining planes can be compressed into a variable for selecting up to three available coordinates. Set \(\delta=1/(28M)\). Start with the full set \(I\) of available coordinate indices. While a residual row is not constant on \(I\) and some value of its coefficients occurs at least \(\delta |I|\) times on \(I\), restrict \(I\) to the indices attaining that value. This makes that row constant. All previously constant rows remain constant. There are at most \(M\) such restrictions, each keeping at least a \(\delta\)-fraction of the indices; thus the final \(I\) has at least six elements. Every residual row on this final set is either constant, or each of its values occurs strictly fewer than \(\delta|I|\) times.

For each constant residual row let \(\gamma_h\) be its common coefficient on \(I\); for the other rows set \(\gamma_h=0\). Define the single polynomial, independently of any particular \(y\),

\[
F(y,T)=\prod_{h=1}^M (1-b_h\cdot y-\gamma_h T).
\tag{6}
\]

It has total degree at most \(r+5\) and \(F(0,0)=1\).

Fix any \(y\in\{0,1\}^r\). Choose three distinct indices of \(I\) uniformly at random, in order. We seek a choice on which no nonconstant residual row hits any vertex obtained by setting a nonempty subset of these three available coordinates to one, all other available coordinates to zero, and the absent coordinates to \(y\).

For any one nonconstant row and one of the seven nonempty subsets of the three indices, condition on the other two indices and expose one index belonging to the subset. Hitting that row imposes a single prescribed value for its coefficient at the exposed index. There are at most \(\delta|I|\) indices with that value, and the conditional distribution is uniform on the \(|I|-2\) remaining indices. Thus the probability is at most

\[
\frac{\delta|I|}{|I|-2}\le\frac32\delta.
\]

There are at most \(7M\) such events, with total probability at most \(7M(3/2)\delta=3/8<1\). Hence a triple avoiding all of them exists for this \(y\). The triple may differ for another \(y\); the constants \(\gamma_h\) in (6) are fixed throughout.

For every integer \(t\in\{1,2,3\}\), select exactly \(t\) of that triple. The \(n-r\) removed coordinate planes cover the resulting cube vertex exactly \(t\) times. Since the vertex is nonzero, at least \(4-t\) residual rows must hit. By the choice of triple every one of those hitting rows is constant on \(I\); its corresponding factor in (6) vanishes at \(T=t\). Therefore the univariate specialization \(F(y,T)\) vanishes at \(T=t\) with multiplicity at least \(4-t\), for every \(y\) and \(t=1,2,3\). At \(T=0\) and \(y\ne0\), at least four residual rows hit the cube vertex with all available coordinates zero; this does not depend on \(\gamma_h\), so \(F(y,T)\) has multiplicity at least four at zero. If a specialization is identically zero, these divisibility conditions still hold.

## 6. The polynomial remainder contradiction

Define the monic polynomial of degree ten

\[
R(T)=T^4(T-1)^3(T-2)^2(T-3).
\]

For every nonzero Boolean \(y\) it divides \(F(y,T)\). Divide (6) by \(R\) in \(\mathbb R[y][T]\) and write the remainder as

\[
Q(y,T)=\sum_{j=0}^{9}q_j(y)T^j.
\]

Specializing \(y\) commutes with this division because the divisor is monic and independent of \(y\). For each remainder coefficient we have the total-degree bound

\[
\deg_y q_j\le r+5-j
\tag{7}
\]

(with a negative bound meaning that the coefficient is zero). Indeed, reducing any power \(T^\ell\) of degree at least ten modulo \(R\) introduces only lower powers, with constant coefficients, so it cannot increase total degree in \((y,T)\). As a result, all \(q_j\) vanish at every nonzero Boolean \(y\).

For \(j\ge6\), inequality (7) implies \(\deg_y q_j<r\), which forces \(q_j(0)=0\). When \(r=0\) this is immediate from the negative-degree bound. When \(r\ge1\), the elementary identity

\[
\sum_{y\in\{0,1\}^r}(-1)^{|y|}q_j(y)=0
\]

holds because each monomial of total degree less than \(r\) misses at least one variable, and the summation over that variable cancels. Every term except the origin is already zero, giving the claimed vanishing.

Consequently \(Q(0,T)\) has degree at most five. At \(y=0\), the factors \((T-1)^3,(T-2)^2,T-3\) all divide \(F(0,T)\), by the three positive-weight conditions proved above. They also divide \(R\), so their product of degree six divides \(Q(0,T)\). Therefore \(Q(0,T)\) is identically zero. But \(R(0)=0\), giving

\[
Q(0,0)=F(0,0)=1,
\]

a contradiction. This establishes (2).

Finally, if \(r>n/2\), then \(r=\Omega(\log n/\log\log n)\) is immediate as \(n\to\infty\). Otherwise take logarithms in (2) and use \(n-r\ge n/2\):

\[
\log(n/12)<(r+5)\log(28(r+5)).
\]

If \(r\ge\log n\) the desired asymptotic bound again holds. In the remaining case the logarithm on the right is \(O(\log\log n)\), which yields the stated growth rate. The order notation is along any sequence of hypothesized \((n+5)\)-member covers in increasing dimensions, not a claim that such a sequence exists.

## 7. Scope and checks

The proof of the first result extracts a large finite sunflower only from columns that are nonnegative after normalization. The cubic identities hold also in the presence of signed columns, but the conversion to the nonnegative sums in (5) is not valid on signed columns. The second result makes no sign restriction but uses the indicated abundance of actual coordinate planes. Neither argument excludes covers that have many negative coefficients and few coordinate planes. The unrestricted case of Clifton–Huang Conjecture 4.1 remains unresolved by this note.

The accompanying standard-library Python script checks the residue-functional formulas, the cubic expansions and distinct-label identity on exact rational examples, the simplification using two anchors, the coordinate extraction on synthetic coefficient arrays, the degree behavior of the monic remainder calculation, and the known small and upper-bound constructions. These are finite regression checks supporting the algebra and boundary conventions, not an enumeration of all large-dimensional covers and not a substitute for the proofs above.

## References

[1] A. Clifton and H. Huang, *On almost k-covers of hypercubes*, Combinatorica 40 (2020), 511–526. DOI [10.1007/s00493-019-4221-y](https://doi.org/10.1007/s00493-019-4221-y). [Author version v2](https://arxiv.org/pdf/1904.12885v2), Theorem 2.3, Conjectures 4.1–4.2 and the added remark after Conjecture 4.2.

[2] L. Sauermann and Y. Wigderson, *Polynomials that vanish to high order on most of the hypercube*, Journal of the London Mathematical Society 106 (2022), 2379–2402. DOI [10.1112/jlms.12637](https://doi.org/10.1112/jlms.12637). [Author version v2](https://arxiv.org/pdf/2010.00077v2), Theorems 1.3–1.4 and Corollary 1.6.

[3] A. Clifton, *Covering Points with Affine Hyperplanes*, lecture slides, 8 April 2025, slides 30–31. [Author presentation hosted by Charles University](https://www.mff.cuni.cz/en/math/ka/events/seminars/algebra-colloquium/clifton.pdf).

[4] S. Das, V. Djaljapayan, Y.-c. R. Lin and W.-H. Yu, *Stability for hyperplane covers*, Electronic Journal of Combinatorics 33(4) (2026), P4.37. DOI [10.37236/12528](https://doi.org/10.37236/12528). [Published paper](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v33i4p37/pdf/), Conjecture 16.

[5] Z. Huang, M. Wang and S. Wang, *Covering the Hypercube mB^n*, [arXiv:2603.14262v3](https://arxiv.org/html/2603.14262v3), Theorems 1.4 and 1.8.
