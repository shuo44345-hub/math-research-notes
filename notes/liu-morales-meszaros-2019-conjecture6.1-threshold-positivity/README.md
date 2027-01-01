# Positivity of weighted flow polynomials on two families of threshold graphs

*AI-assisted research note, 1 January 2027. Internal mathematical verification; not external peer review.*

## Abstract

We establish two infinite families in the \(q,t\)-positivity conjecture of Liu, Morales and Mészáros for threshold-graph flow polytopes with unit netflows. For complete split graphs \(K_k\vee\overline{K_m}\) with arbitrary positive \(k,m\), we identify their weighted flow polynomials with the Hilbert series \(\operatorname{Hilb}(\nabla\Delta_{e_1}^{m-1}e_k)\) by a reduction to Wilson's generalized Tesler matrices. Haiman's character theorem implies coefficientwise positivity. For arbitrary threshold graphs with a marked dominating core of at most three vertices, allowing independent vertices with different nested neighborhoods, we give a direct positive formula using a divided difference. Neither result proves the conjecture for all threshold graphs.

## 1. Definitions and results

Liu, Morales and Mészáros [1, Conjecture 6.1] conjecture that for every threshold graph \(G\) on \(n+1\) vertices the weighted flow polynomial
\[
 E_G(q,t)=\operatorname{Ehr}_{q,t}
       \bigl(\mathcal F_G(-n,1,\ldots,1)\bigr)
 \tag{1}
\]
belongs to \(\mathbb Z_{\geq0}[q,t]\).

Here vertices are labeled \(0,\ldots,n\) by nonincreasing degree, edges are directed from \(i\) to \(j\) if \(i>j\), and a flow has outgoing minus incoming flow equal to its specified netflow. If \(A=(a_{ij})\) is an integral nonnegative flow, its weight is
\[
 \operatorname{wt}(A)=(-M)^{\#\{a_{ij}>0\}-n}
       \prod_{a_{ij}>0} W(a_{ij}),\qquad
 M=(1-q)(1-t),\qquad
 W(s)=\frac{q^s-t^s}{q-t}\quad(s\geq1).
 \tag{2}
\]
The factor for a zero entry is one. The sum of these weights over integral flows is (1); (2) is the normalization in [1, Definition 2.1 and equation (2.1)]. All nonsink vertices have positive netflow, so at least \(n\) edges are used. These are polynomials, not just rational functions, even though negative coefficients can occur in individual terms.

We recall a useful description of threshold graphs from [1, Remark 2.5]. In a creation-word labeling, edges between \(j<i\) are present exactly when the earlier vertex \(j\) is marked as dominating. The last vertex is unmarked; for a connected graph the first vertex, the sink, is marked. The marked vertices form a clique, called the *marked core* here. Unmarked vertices form an independent set, and the neighbors of each unmarked vertex are the marked vertices preceding it. Thus their neighborhoods are initial prefixes of the ordered core. Relabeling by nonincreasing degree preserves the orientation of every edge (ties cause no problem), as explained in [1, Remark 2.5]. Since nonsink netflows are all one, the weighted sum does not change under this relabeling.

For \(k\geq1\), write the marked core as \(0,1,\ldots,k-1\) in its relative order. Write \(m_j\) for the number of unmarked vertices with neighbors exactly the first \(j\) core vertices, \(1\leq j\leq k\). This determines a connected threshold graph, up to the harmless choice of representation and labels. In particular a core of size three need not mean clique number three: an unmarked vertex adjacent to all three core vertices gives a clique of size four.

**Theorem 1.** For every \(k,m\geq1\), the complete split graph \(G=K_k\vee\overline{K_m}\) satisfies
\[
 E_G(q,t)=\operatorname{Hilb}
             \left(\nabla\Delta_{e_1}^{m-1}e_k\right)
         \in\mathbb Z_{\geq0}[q,t],
 \tag{3}
\]
where \(\operatorname{Hilb}(f)=\langle f,p_1^k\rangle\) for a symmetric function of degree \(k\), and \(\nabla,\Delta\) are the modified Macdonald eigenoperators defined in Section 2.

**Theorem 2.** Every connected threshold graph admitting a marked core of size at most three satisfies \(E_G(q,t)\in\mathbb Z_{\geq0}[q,t]\). The numbers \(m_j\) are arbitrary. In this statement the core size is the size of the marked clique, not the maximum clique size.

An unmarked vertex adjacent only to the sink has forced unit flow of weight one and no incoming flow. Adding or removing any number of such vertices leaves the polynomial unchanged. Thus Theorem 1 also applies after adding any number of these pendant vertices. A disconnected threshold graph has an empty unit-netflow polytope, so its polynomial is zero.

The complete graph case was already known from Haglund's formula [1, Theorem 1.2]. The specializations \(t=1,0,q^{-1}\) were established in [1, Theorems 3.8, 4.2, 5.2], including more general positive integral netflows at those specializations. The authors also checked Conjecture 6.1 up to \(n=9\). The present result concerns the unspecialized, coefficientwise two-variable statement for unbounded graph size. We do not assert any extension to other netflow vectors (see the negative example [1, Example 6.2]), the modified Gorsky--Negut weight (see [1, Example 6.7]), or the stronger difference conjectures [1, Conjectures 6.3 and 6.4].

## 2. Complete split graphs

We recall exactly the symmetric-function inputs used in the proof. For a partition \(\mu\vdash k\), in French notation set
\[
 B_\mu=\sum_{(i,j)\in\mu}q^{j-1}t^{i-1},\qquad
 T_\mu=\prod_{(i,j)\in\mu}q^{j-1}t^{i-1}.
 \tag{4}
\]
The coordinates \(i,j\) start at one, with \(i\) the row index and \(j\) the column index. Write \(\widetilde H_\mu\) for the modified Macdonald polynomial. The operators, defined diagonally on this basis, are
\[
 \nabla\widetilde H_\mu=T_\mu\widetilde H_\mu,\qquad
 \Delta_f\widetilde H_\mu=f[B_\mu]\widetilde H_\mu,\qquad
 \Delta'_f\widetilde H_\mu=f[B_\mu-1]\widetilde H_\mu.
 \tag{5}
\]
Brackets denote plethystic evaluation. In particular \(B_\mu-1\) is the alphabet obtained by removing the origin cell, and has \(k-1\) monomials.

For a positive integer hook-sum vector \(\gamma=(\gamma_1,\ldots,\gamma_k)\), let \(\operatorname{Tes}_\gamma\) denote Wilson's weighted sum over nonnegative upper-triangular \(k\)-by-\(k\) Tesler matrices \(U\) with
\[
 U_{ii}+\cdots+U_{ik}-U_{1i}-\cdots-U_{i-1,i}=\gamma_i.
 \tag{6}
\]
For positive hook sums, the weight is exactly (2) with \(n=k\) and with nonzero matrix entries in place of nonzero edges. In fact the flow--Tesler correspondence of [1, Remark 2.2] on a complete graph orders the nonsink vertices from largest to smallest. A diagonal entry records flow into the sink, and a strictly upper-triangular entry records flow to the later vertex in this order.

We use the following two established facts.

* Wilson [2, Corollary 4.1, arXiv v2] proves, for a positive partition \(\rho\) of length \(k-1\),
\[
 \sum_{\operatorname{sort}(\alpha)=\rho}
            \operatorname{Tes}_{(1,\alpha)}(q,t)
       =\operatorname{Hilb}(\Delta'_{m_\rho}e_k).
 \tag{7}
\]
Here \(\operatorname{sort}\) arranges the entries of \(\alpha\) in decreasing order, and the sum is over distinct rearrangements, with no extra multiplicities. This is the positive-hook-sum case of Wilson's generalized identity.

* Haiman [3, Corollary 3.19, equation (110)] proves that
\[
 \Delta_{s_\lambda}\nabla e_k
 \tag{8}
\]
is Schur positive over \(\mathbb Z_{\geq0}[q,t]\) for every partition \(\lambda\) (including the empty partition). This is a Frobenius characteristic of a bigraded space of global sections on the zero fiber of the Hilbert scheme of points in the plane. The positivity is an old geometric theorem, not an assumption here. In particular \(e_1^a\) is Schur positive by the Pieri rule, so \(\nabla\Delta_{e_1}^a e_k\) is Schur positive for every nonnegative integer \(a\), by linearity in the subscript and the diagonal definition of the operators. Taking \(\operatorname{Hilb}\) preserves nonnegative coefficients, since \(\langle s_\nu,p_1^k\rangle\) is the dimension of the irreducible symmetric-group module labeled by \(\nu\). We use Haiman's corrected vanishing proof, as recorded in the author's erratum [4].

**Proof of Theorem 1.** In the complete split graph, choose the sink in the \(k\)-vertex clique, and as above direct edges toward lower labels. The \(m\) independent vertices have no incoming flows and each has outgoing total one. Hence a nonnegative integral flow sends one unit from each of them to exactly one of the clique vertices.

Keep one fixed independent vertex, and remove the other \(m-1\). For each assignment of those removed vertices to clique destinations, transfer their net contributions to the destinations. The residual graph is the complete graph on \(k+1\) vertices. Its remaining distinguished independent vertex, first in the reversed nonsink order, has hook sum one. The other \(k-1\) nonsink vertices have positive hook sums \(1+j_i\), where \(j_i\) is the number of removed units assigned to vertex \(i\) in that reversed order. Removing an independent source removes one positive edge with \(W(1)=1\) and decreases the number of nonsink vertices by one. Thus it preserves the weight (2); assignments to the sink are allowed and do not change any nonsink hook sum. This is an exact decomposition of the original integral flows.

Use variables \(x_1,\ldots,x_{k-1}\) to mark the resulting hook sums in reversed clique order, and take the contribution for the sink to be one. The assignment multiplicities are exactly the coefficients of
\[
 P(x_1,\ldots,x_{k-1})
    =(x_1\cdots x_{k-1})(1+x_1+\cdots+x_{k-1})^{m-1}.
 \tag{9}
\]
This polynomial is symmetric, and every monomial has all exponents at least one. Group its monomials into monomial symmetric polynomials. Applying (7) by linearity, with each monomial replaced by the corresponding Tesler sum, gives
\[
 E_G(q,t)=
 \operatorname{Hilb}
 \left(\Delta'_{\,e_{k-1}(X)(1+e_1(X))^{m-1}}e_k\right).
 \tag{10}
\]
Indeed the symmetric function in the subscript specializes to (9) in \(k-1\) variables, with only positive exponent partitions of that length. Terms not occurring in (9) do not contribute to evaluation on the \(k-1\)-letter alphabet \(B_\mu-1\). In the case \(k=1\) the graph is a star with polynomial one and (3) has the same value, so we may use (10) for \(k\geq2\).

Evaluating the subscript on \(B_\mu-1\) gives
\[
 e_{k-1}[B_\mu-1]\,
       (1+e_1[B_\mu-1])^{m-1}
       =T_\mu B_\mu^{m-1}.
\]
The removed origin cell has weight one, so the elementary function is the product of all other cell weights. By (5), (10) equals the middle expression in (3). Its coefficientwise nonnegativity follows from (8) as above. \(\square\)

For \(m=1\), (3) reduces to the familiar diagonal harmonics formula on the complete graph. The new transfer is the case of arbitrarily many independent vertices, with no bound on \(k\). The count of spanning trees of these graphs (and their sandpile recurrent configurations) was already computed by Dukes [5]. Derycke--Dukes--Le Borgne [6] study \(q,t\)-polynomials of *sorted* recurrent configurations of the complete split graph using toppling statistics; D'Adderio et al. [7, Theorem 1.1] relate sorted configurations of clique-independent graphs to scalar products of \(\nabla e_n\). These are different weight/statistic constructions and not the weighted integral-flow identity (3).

## 3. Three marked core vertices

This section uses only elementary polynomial manipulations. In the graph with core \(0,1,2\), the \(m_1\) independent vertices going only to the sink contribute no factor. The \(m_2\) independent vertices have destinations \(0,1\); the \(m_3\) others have destinations \(0,1,2\). As in the proof of Theorem 1, each independently contributes one outgoing edge of weight one. After removing them, write \(a=1+j_2\) and \(b=1+j_1\) for the netflows at vertices 2 and 1, where \(j_i\) counts the assigned units.

The weight sum for the three-vertex core is
\[
 F(a,b)=W(a)\bigl(W(b)+W(b+a)\bigr)
       -M\sum_{s=1}^{a-1}W(s)W(a-s)W(b+s).
 \tag{11}
\]
To see this, let \(s\) be the amount routed from vertex 2 to vertex 1. Then \(a-s\) goes to the sink, and \(b+s\) goes from vertex 1 to the sink. When \(s=0\) or \(s=a\) only two edges are positive, and otherwise there are three, giving precisely the factor \(-M\) in the sum. The arguments \(a,b\) are at least one.

We compute (11) by introducing
\[
 U_a(z)=W(a)(1+z^a)-M\sum_{s=1}^{a-1}W(s)W(a-s)z^s.
\]
The definition of \(W\) gives
\[
 F(a,b)=\frac{q^bU_a(q)-t^bU_a(t)}{q-t}. \tag{12}
\]
Since \(\sum_{a\geq1}W(a)x^a=x/((1-qx)(1-tx))\), ordinary formal generating functions give
\[
 \sum_{a\geq1}U_a(z)x^a=
 \frac{x}{(1-qx)(1-tx)}+
 \frac{zx}{(1-qzx)(1-tzx)}
 -\frac{Mzx^2}{(1-qx)(1-tx)(1-qzx)(1-tzx)}.
 \tag{13}
\]
At \(z=q\), taking a common denominator gives the numerator
\[
 \begin{aligned}
 x\bigl((1-q^2x)(1-qtx)
        +q(1-qx)(1-tx)-Mqx\bigr)
 &=x(1+q)(1-qx)(1-qtx).
 \end{aligned}
\]
After cancellation, (13) becomes \((1+q)x/((1-tx)(1-q^2x))\). Writing \(h_j(u,v)=\sum_{i=0}^j u^i v^{j-i}\), we have
\[
 U_a(q)=(1+q)h_{a-1}(t,q^2),
 \qquad
 U_a(t)=(1+t)h_{a-1}(q,t^2). \tag{14}
\]

Summing (12) over all assignments of the \(m_2+m_3\) independent vertices, let \(A(q,t)\) denote the sum of its first numerator term \(q^bU_a(q)\). Formula (14) gives
\[
 \begin{aligned}
 E_G(q,t)&=\frac{A(q,t)-A(t,q)}{q-t},\\
 A(q,t)&=q(1+q)^{m_2+1}
        \sum_{j=0}^{m_3}\binom{m_3}{j}
        (1+q)^{m_3-j}h_j(t,q^2).
 \end{aligned} \tag{15}
\]
For example, \(j\) is the number of \(m_3\) vertices assigned to vertex 2; each of the remainder and each \(m_2\) vertex contributes \(1+q\) for its two possible destinations. The initial factor \(q\) accounts for the unit netflow at vertex 1.

We now regroup the numerator into a positive divided difference. Label the \(m=m_3\) independent vertices with three destinations by the ordered set \([m]\). In the sum in (15) choose a subset \(J\) of \(j\) positions. A term \(t^\ell(q^2)^{j-\ell}\) in \(h_j(t,q^2)\) is encoded by marking the first \(\ell\) positions of \(J\) by weight \(t\), and the remaining positions of \(J\) by weight \(q^2\). Outside \(J\) each position has weight either 1 or \(q\). There is no additional choice or multiplicity for \(\ell\).

Fix the subset \(L\) of positions of weight \(q^2\) (marked as that type, even if another weight evaluates to the same number). The positions of weight \(t\) must all precede the first position of \(L\). Set
\[
 \ell(L)=
 \begin{cases}
 m,&L=\varnothing,\\
 \min L-1,&L\ne\varnothing .
 \end{cases}
\]
Each of the \(\ell(L)\) initial positions may have weight \(1,q,t\), and each other position outside \(L\) may have weight \(1,q\). Conversely these choices determine exactly one term of the earlier expansion, since \(J\) consists of the \(t\) and \(q^2\) types. Therefore
\[
 A(q,t)=\sum_{L\subseteq[m]}
 q^{2|L|+1}(1+q)^{m_2+1+m-|L|-\ell(L)}
             (1+q+t)^{\ell(L)}. \tag{16}
\]
All exponents here are nonnegative, including the case of empty \(L\).

For a fixed \(L\) the last factor is symmetric in \(q,t\). The other factors form a univariate polynomial \(R_L(q)\) with nonnegative integer coefficients. Every such polynomial has
\[
 \frac{R_L(q)-R_L(t)}{q-t}\in\mathbb Z_{\geq0}[q,t],
\]
by applying \((q^d-t^d)/(q-t)=q^{d-1}+\cdots+t^{d-1}\) to each monomial of positive degree (a constant contributes zero). Combining (15) and (16) establishes coefficientwise nonnegativity for every choice of \(m_2,m_3\).

For a core with two vertices, after assigning the \(m_2\) independent vertices, the sole core edge carries \(1+j\), so the polynomial is simply
\[
 \sum_{j=0}^{m_2}\binom{m_2}{j}W(1+j).
\]
A core of size one gives a star and polynomial one. Forced sink-pendant vertices do not affect any of these formulas, proving Theorem 2. \(\square\)

## 4. Finite regressions and scope

The accompanying Python file uses exact integer polynomial arithmetic and enumerates integral flows directly by the outgoing compositions at each vertex in decreasing order. It checks the complete-split flow reduction against independent grouping by hook-sum multiplicities, using arbitrary small \(k,m\), and checks (11)--(16) against direct enumeration for small core netflows and for all the tested nested parameter choices. It also checks the known \(q=t=1\) complete-split tree count. None of these bounded checks substitutes for the proofs, including the symmetric-function theorems cited above.

The complete-split theorem covers arbitrary core sizes with all independent vertices sharing the full core neighborhood, while the elementary theorem allows genuinely different proper nested neighborhoods if the marked core has size at most three. The general threshold graph case with larger marked core and multiple nontrivial distinct nested neighborhoods remains unresolved by this note. We make no assertion of absolute priority or of external peer review.

## References

[1] R. I. Liu, A. H. Morales and K. Mészáros, Flow polytopes and the space of diagonal harmonics, *Canadian Journal of Mathematics* 71(6) (2019), 1495--1521, DOI: 10.4153/CJM-2018-007-3. arXiv:1610.08370v1 (the preprint orders the authors differently). Conjecture 6.1, Definition 2.1, equation (2.1), Remarks 2.2 and 2.5, Theorems 1.2, 3.8, 4.2 and 5.2, Examples 6.2 and 6.7.

[2] A. T. Wilson, A weighted sum over generalized Tesler matrices, *Journal of Algebraic Combinatorics* 45 (2017), 825--855, DOI: 10.1007/s10801-016-0726-2. arXiv:1510.02684v2, Corollary 4.1.

[3] M. Haiman, Vanishing theorems and character formulas for the Hilbert scheme of points in the plane, *Inventiones Mathematicae* 149(2) (2002), 371--407, DOI: 10.1007/s002220200219. arXiv:math/0201148v1, Theorem 2.2 and Corollary 3.19, equation (110).

[4] M. Haiman, Erratum to: Vanishing theorems and character formulas for the Hilbert scheme of points in the plane, 29 April 2011, author's correction to Lemma 5.1 and the proof of Theorem 2.1, https://math.berkeley.edu/~mhaiman/ftp/vanishing/erratum.pdf.

[5] M. Dukes, The sandpile model on the complete split graph, Motzkin words, and tiered parking functions, *Journal of Combinatorial Theory, Series A* 180 (2021), 105418, DOI: 10.1016/j.jcta.2021.105418. arXiv:2006.08006v2.

[6] H. Derycke, M. Dukes and Y. Le Borgne, The sandpile model on the complete split graph: \(q,t\)-Schröder polynomials, sawtooth polyominoes, and a cycle lemma, arXiv:2402.15372v3, 2025.

[7] M. D'Adderio, M. Dukes, A. Iraci, A. Lazar, Y. Le Borgne and A. Vanden Wyngaerd, Shuffle theorems and sandpiles, arXiv:2401.06488v2, 2024, Theorem 1.1.
