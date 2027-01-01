---
title: "Total positivity of order three for the second-order Stirling cycle and subset triangles"
author: "Independent mathematical research note"
date: "2 January 2027"
---

## Abstract

We prove the order-three cases of both unreversed second-order Stirling triangles in Deb and Sokal's Conjectures 1.3(a) and 1.4(a). Every minor of order at most three of either infinite triangle is nonnegative. After removing the isolated initial row and column, every such minor permitted by the lower-triangular support is strictly positive. The proof uses the location of the zeros of the shifted row polynomials, already established by Deb and Sokal, and a root-deletion and common-factor determinant expansion adapted from Mao's recent work on Eulerian triangles. The two recurrences here have a different differential term. We obtain a common determinant expansion with nonnegative local coefficients and pass from consecutive rows to arbitrary row indices. This is a partial result for the two conjectures, not total positivity of all orders or an assertion for all orders of Stirling numbers.

## 1. Statement and scope

For nonnegative integers \(n,k\) and positive integer \(r\), Deb and Sokal [1, equations (1.3)--(1.4)] define \(C^{(r)}(n,k)\) as the number of permutations of \(n+(r-1)k\) labels into \(k\) cycles, each of length at least \(r\). They define \(S^{(r)}(n,k)\) as the number of partitions of the same number of labels into \(k\) blocks, each of size at least \(r\). We use \(C^{(r)}\) and \(S^{(r)}\) also for the corresponding infinite lower-triangular matrices indexed starting at zero. Their Conjectures 1.3(a) and 1.4(a) assert total positivity (all finite minors nonnegative) of the two unreversed matrices for every \(r\geq1\).

Here TP\(_d\) means that all minors of orders \(1,\ldots,d\) are nonnegative, not necessarily strictly positive. In particular "second-order" in our title means the parameter \(r=2\), whereas "order three" refers to the sizes of minors.

**Theorem.** Both \(C^{(2)}\) and \(S^{(2)}\) are TP\(_3\). More precisely, let \(M\) denote either matrix, and put
\[
 A(n,k)=M(n+1,k+1)\qquad(n,k\geq0).
\]
For \(1\leq d\leq3\) and strictly increasing nonnegative index tuples \(i_1<\cdots<i_d\) and \(j_1<\cdots<j_d\),
\[
 \det\big(A(i_u,j_v)\big)_{u,v=1}^{d}>0
 \quad\Longleftrightarrow\quad
 j_u\leq i_u\ \text{for every }u.
 \tag{1}
\]
In all other cases the determinant is zero. We call the index condition in (1) admissibility for the shifted block.

The original matrix has the form \([1]\oplus A\): its zeroth row and zeroth column have their only nonzero entry at their intersection. Thus, in the original matrix any minor selecting both the zeroth row and zeroth column reduces to a minor of \(A\); if exactly one of these is selected it is zero, and if neither is selected it is a minor of \(A\). This distinction matters for the strictness assertion.

The ordinary Stirling case \(r=1\) is already known to be totally positive [1]. For \(r=2,\ldots,10\), Appendix C, Tables 1 and 2 of [1] report verification of the leading \(70\times70\) submatrices of the two unreversed triangles. These finite results are prior evidence, not our infinite theorem. A public problem-catalogue report dated 13 October 2026 [3] states that its two corresponding full-triangle targets remain unproved there, while recording an all-\(r\) TN\(_2\) result and an order-three minor formula. We credit those stated partial results rather than claim that every two-minor inequality or every individual three-minor inequality is new. We have not independently evaluated those external proofs.

The distinction from row sequence log-concavity, real-rootedness, the row-reversed matrices and Hankel total positivity is essential. For example, Chen and Wang's recent work [4] concerns row log-concavity and combinatorial interpretations. Deb and Sokal's Theorem 1.6 already proves the root interval needed here. Mao [2, Theorem 4.1 and Corollary 4.2] proves TP\(_3\) for a family of Eulerian-type triangles; the differential term there is \(\beta x(1-x)\frac{d}{dx}\), as opposed to our \(x(1+x)\frac{d}{dx}\). Our determinant method is adapted from that work. We make no claim of a complete proof of either original conjecture, nor of absolute priority.

## 2. Shifted row recurrence and Toeplitz factors

For one fixed choice of the shifted matrix \(A\), write
\[
 F_n(x)=\sum_{k=0}^{n}A(n,k)x^k .
\]
In both cases \(F_0=1\). The coefficients of \(F_n\) are positive in every index from zero to \(n\), and vanish outside that interval. Deb and Sokal's recurrences (1.15)--(1.16), or the shifted recurrences (6.3)--(6.4), give
\[
 F_{n+1}(x)=\big(a_n+(n+3)x\big)F_n(x)
                  + x(1+x)F_n'(x),\qquad
 a_n=\begin{cases}
 n+2 &\text{for the cycle triangle},\\
 1 &\text{for the subset triangle}.
 \end{cases}
 \tag{2}
\]
Indeed the coefficient of \(x^k\) on the right is
\((a_n+k)A(n,k)+(n+k+2)A(n,k-1)\), which is exactly the respective shifted recurrence.

By [1, Theorem 1.6], \(F_n\) has \(n\) simple zeros in \((-1,0)\). For completeness that interval also follows immediately from (2). If \(F_n\) has simple roots \(t_1<\cdots<t_n\) there, then \(F_{n+1}(t_i)=t_i(1+t_i)F_n'(t_i)\) has alternating signs, \(F_{n+1}(0)=a_n F_n(0)>0\), and \(F_{n+1}(-1)=(a_n-n-3)F_n(-1)\) has the opposite sign to \(F_n(-1)\). With positive leading coefficient, the intermediate value theorem gives one zero in each of the \(n+1\) intervening intervals. The induction starts with \(F_0=1\). This is the old root fact, not the new triangle-minor assertion.

Fix \(n\), divide \(F_n,F_{n+1},F_{n+2}\) by the same positive constant \(F_n(0)\), and denote the normalized first polynomial by \(f\). Then
\[
 f(x)=\prod_{i=1}^{n}(1+r_i x),\qquad
 r_i>1,\qquad z_i=r_i-1>0 .
 \tag{3}
\]
Empty products have value one. For a subset \(I\subseteq\{1,\ldots,n\}\), set
\[
 f_I(x)=\prod_{i\notin I}(1+r_i x),\qquad
 z_I=\prod_{i\in I}z_i,\qquad
 G_j(x)=\sum_{|I|=j}z_I f_I(x).
 \tag{4}
\]
In particular \(G_0=f\); sums with \(j>n\) vanish.

For a polynomial \(h(x)=\sum_{\ell\geq0}h_\ell x^\ell\) with \(h_\ell=0\) at negative indices, define its upper-triangular Toeplitz matrix \(T_h\) by
\[
 (T_h)_{s,t}=h_{t-s}\qquad(s,t\geq0).
\]
For \(h\) a product of factors \(1+r x\) with \(r>0\), this matrix is totally positive. In fact \(T_h\) is the product of the upper bidiagonal matrices \(I+rE\), where \(E_{s,t}=1\) if \(t=s+1\) and zero otherwise. Every minor of each bidiagonal matrix is nonnegative: in any nonzero determinant term, the columns assigned to strictly increasing row indices must be strictly increasing, so that the only possible term is the ordered matching. Cauchy--Binet now proves the assertion for the product. These arguments take place in finite truncations large enough to contain the row and column indices under consideration.

For ordered column tuple \(K=(k_0,\ldots,k_{d-1})\), let
\[
 D_K(h_0,\ldots,h_{d-1})
       =\det\big([x^{k_j}]h_i(x)\big)_{0\leq i,j<d}.
 \tag{5}
\]
For polynomials with a common factor \(h\), Cauchy--Binet gives
\[
 D_K(hp_0,\ldots,hp_{d-1})
 = \sum_L D_L(p_0,\ldots,p_{d-1})\det T_h(L,K),
 \tag{6}
\]
where \(L\) ranges over increasing \(d\)-tuples of nonnegative integers. Only finitely many terms are nonzero, since the \(p_i\) are polynomials.

We will use a strictness observation for the Toeplitz product of the \(n\) factors in (3). For increasing \(K=(k_0,\ldots,k_{d-1})\), suppose \(0\leq k_i-i\leq n\) for every \(i\). Then
\[
 \det T_f((0,\ldots,d-1),K)>0 .
 \tag{7}
\]
Indeed at the \(t\)-th factor of the product, \(0\leq t\leq n\), take the intermediate column indices
\[
 i+\min(t,k_i-i)\qquad(0\leq i<d).
\]
They are strictly increasing, since \(k_i-i\) is nondecreasing in \(i\). Each of these paths either stays at its current index or increases it by one at each step. Consequently each successive bidiagonal subdeterminant in this Cauchy--Binet term is positive. The resulting term is positive, while every other term is nonnegative. This also covers \(n=0\) by the identity matrix.

## 3. Root deletion and consecutive rows

Write \(\mathcal L=x(1+x)\frac{d}{dx}\). Each factor satisfies
\[
 x(1+x)r_i =x(1+r_i x)+xz_i .
\]
Applying this identity to the logarithmic differentiation of \(f_I\), and summing over \(I\), proves
\[
 \mathcal L G_j=(n-j)xG_j+(j+1)xG_{j+1}.
 \tag{8}
\]
The second summand has the factor \(j+1\) because each set of \(j+1\) deleted roots is obtained by adjoining one root to a set of \(j\) deleted roots in \(j+1\) ways.

Let \(a=a_n\), \(a'=a_{n+1}\) and \(b=2n+3\), and define
\[
 V=bf+G_1,\qquad
 Q=b(b+2)f+(2b+1)G_1+2G_2 .
 \tag{9}
\]
Use \(f^{[1]}\) and \(f^{[2]}\) for \(F_{n+1}/F_n(0)\) and \(F_{n+2}/F_n(0)\). Equations (2) and (8) give
\[
 f^{[1]}=af+xV,\qquad
 f^{[2]}=aa'f+(a+a'+1)xV+axf+x^2Q .
 \tag{10}
\]
To see the second identity explicitly, applying the next-row operator in (2) to \(f\) gives \(a'f+x(V+f)\). Applying it to \(xV\) gives \((a'+1)xV+x^2Q\), using (8) for \(G_0,G_1\) and the product rule. Adding these two contributions with their coefficients in \(f^{[1]}\) yields (10).

For two consecutive rows \(n,n+1\), subtract \(a f\) from the second normalized row. The determinant is
\[
 D_K(f,xV)=bD_K(f,xf)+\sum_i z_i D_K(f,xf_{\{i\}}).
 \tag{11}
\]
The first determinant on the right is the Toeplitz minor with rows \(0,1\). For each summand in the second term, factor out \(f_{\{i\}}\) from both polynomials using (6); the remaining polynomials are \(1+r_i x,x\), whose coefficient matrix has only one nonzero two-minor, namely 1 in columns \(0,1\). Thus (11) is nonnegative for every two-column tuple. It is strictly positive when \(K\) is admissible for rows \(n,n+1\), by (7) and \(b>0\). Any scaling by the initial constant in (3) preserves these signs.

For three consecutive rows \(n,n+1,n+2\), row operations on (10) give the determinant
\[
 \begin{aligned}
 D_K(f,xV,axf+x^2Q)
 &=aD_K(f,xG_1,xf)+D_K(f,xV,x^2Q).
 \end{aligned}
 \tag{12}
\]
The first term is nonnegative. Indeed, expanding \(G_1\), factoring \(f_{\{i\}}\) from the three polynomials in each summand and using (6) leaves
\[
 (1+r_i x,\ x,\ x(1+r_i x)).
\]
The local coefficient matrix has columns \(0,1,2\) and determinant \(r_i>0\); every other three-minor of that local matrix vanishes.

The second term of (12) is our central calculation.

## 4. The local union table

Set
\[
 u_0=b,\quad u_1=1,\qquad
 v_0=b(b+2),\quad v_1=2b+1,\quad v_2=2 .
\]
Then \(V=\sum_{|I|\leq1}u_{|I|}z_I f_I\) and \(Q=\sum_{|J|\leq2}v_{|J|}z_J f_J\). Expand the second determinant in (12) by multilinearity and group terms according to the union \(U=I\cup J\), which has size at most three. For a set \(W\subseteq U\), put \(g_W=\prod_{i\in W}(1+r_i x)\). Since \(f=f_U g_U\), \(f_I=f_U g_{U\setminus I}\), and \(f_J=f_U g_{U\setminus J}\), equation (6) yields
\[
 D_K(f,xV,x^2Q)
   =\sum_{|U|\leq3}\sum_L
        \Phi_U(L)\det T_{f_U}(L,K),
 \tag{13}
\]
where
\[
 \Phi_U(L)=
 \sum_{\substack{I\cup J=U\\|I|\leq1,\ |J|\leq2}}
   u_{|I|}v_{|J|}z_I z_J
   D_L(g_U,xg_{U\setminus I},x^2g_{U\setminus J}).
 \tag{14}
\]
Every one of the three polynomials inside the determinant in (14) has degree at most three: for the second and third this follows, respectively, from \(|U\setminus I|\leq |J|\leq2\) and \(|U\setminus J|\leq |I|\leq1\). Thus the only possibly nonzero local column tuples are \(012,013,023,123\), with the digits denoting the respective increasing tuples. The following table records the four coefficients in that order.

If \(U=\varnothing\), then
\[
 \big(\Phi_U(012),\Phi_U(013),\Phi_U(023),\Phi_U(123)\big)
       =\big(b^2(b+2),0,0,0\big).
 \tag{15}
\]

For \(U=\{i\}\), divide the coefficients by \(z_i\). They are
\[
 \begin{aligned}
 012:&\quad 3b^2+2b r_i+b+r_i-1,\\
 013:&\quad b r_i(b+2),\\
 023:&\quad 0,\qquad
 123:\quad 0.
 \end{aligned}
 \tag{16}
\]

For \(U=\{i,j\}\), divide the coefficients by \(z_i z_j\). They are
\[
 \begin{aligned}
 012:&\quad 2(3b+r_i+r_j-1),\\
 013:&\quad (2b+1)(r_i+r_j),\\
 023:&\quad 2r_i r_j(b+1),\\
 123:&\quad r_i r_j(r_i+r_j).
 \end{aligned}
 \tag{17}
\]

For \(U=\{i,j,\ell\}\), divide by \(z_i z_j z_\ell\). They are
\[
 \begin{aligned}
 012:&\quad 6,\\
 013:&\quad 2(r_i+r_j+r_\ell),\\
 023:&\quad 2(r_i r_j+r_i r_\ell+r_j r_\ell),\\
 123:&\quad 6r_i r_j r_\ell.
 \end{aligned}
 \tag{18}
\]

These formulas are finite polynomial expansions of (14), not conjectural inequalities. For example, for the potentially cancelling case \(U=\{i,j\}\), \(L=123\), the pairs \((I,J)\) are \((\varnothing,U)\), \((\{i\},\{j\})\), \((\{j\},\{i\})\), \((\{i\},U)\), \((\{j\},U)\). The last two local determinants are zero (their third column vanishes). The first determinant is \(-r_i r_j(r_i+r_j)\); the second is \(r_i r_j^2\) and the third is \(r_j r_i^2\). Their weights in units of \(z_i z_j\) are respectively \(2b,2b+1,2b+1\), yielding the last coefficient in (17). All the entries in (15)--(18) can be computed in the same way by enumerating the pairs in (14), multiplying the at most three linear factors and taking three-by-three determinants. The accompanying verifier performs all sixteen expansions as exact polynomial identities in \(b,z_i\) after substituting \(r_i=1+z_i\), without relying on approximate roots.

Every displayed coefficient is nonnegative because \(b=2n+3>0\) and \(r_i>1\). In particular the subtractions of 1 in (16)--(17) cause no negative sign. The factors \(z_I\) are positive. By total positivity of \(T_{f_U}\), equation (13) is nonnegative for every three-column tuple \(K\).

Moreover the \(U=\varnothing,\ L=012\) term is
\[
 b^2(b+2)\det T_f((0,1,2),K).
\]
If \(K=(k_0,k_1,k_2)\) is admissible for rows \(n,n+1,n+2\), then \(k_i\leq n+i\) and \(k_i\geq i\); (7) makes this term strictly positive. Every other term is nonnegative. Equations (12)--(18) therefore prove strict positivity of every admissible three-minor with consecutive rows, without any restriction that the columns be consecutive.

## 5. Arbitrary row indices and the zero staircase

We include an elementary passage to arbitrary rows to make explicit why the zero staircase causes no problem. A related general solid-minor criterion is given in Mao [2, Theorem 2.5].

One-minors of \(A\) have the asserted signs by their combinatorial meaning. If a minor of a lower-triangular matrix has sorted columns \(j_u\) and sorted rows \(i_u\) with \(j_u>i_u\) for some \(u\), the first \(u\) of its rows have nonzero entries in at most the first \(u-1\) selected columns. Every determinant term is zero. This proves vanishing of inadmissible minors in any order.

For any fixed \(j_0<j_1\), and for \(n\geq j_0\), put
\[
 x_n=\frac{A(n,j_1)}{A(n,j_0)}.
\]
The denominators are positive. Initially \(x_n=0\) for \(n<j_1\). At \(n=j_1\) it is positive, and it is strictly increasing from then onward by the consecutive two-row result (11). For arbitrary two rows, subtracting the earlier ratio from the later one after dividing the rows by their positive entries in column \(j_0\) proves signs as in (1); if the minor is admissible, the difference is strictly positive.

For fixed \(j_0<j_1<j_2\) and every \(n\geq j_0\), define as well
\[
 y_n=\frac{A(n,j_2)}{A(n,j_0)} .
\]
For \(j_0\leq n<j_1\) the points \((x_n,y_n)\) all equal \((0,0)\). From \(n=j_1-1\) onward, \(x_{n+1}-x_n>0\). For consecutive triples of such normalized rows, formula (12) proves
\[
 0\leq
 (x_{n+1}-x_n)(y_{n+2}-y_{n+1})
 -(x_{n+2}-x_{n+1})(y_{n+1}-y_n).
\]
Consequently the slopes of the successive line segments
\[
 \sigma_n=\frac{y_{n+1}-y_n}{x_{n+1}-x_n}
             \qquad(n\geq j_1-1)
\]
are nondecreasing. They strictly increase at \(\sigma_n<\sigma_{n+1}\) whenever the corresponding adjacent-row triple is admissible, by the strictness in Section 4.

Each slope of a chord between two points having different \(x\)-coordinates is a weighted average of the intervening consecutive slopes, with positive weights given by the \(x\)-increments. Thus for arbitrary rows \(p<q<t\) in the increasing portion, the chord from \(p\) to \(q\) has slope at most the chord from \(q\) to \(t\). This comparison is exactly nonnegativity of their three-column determinant after normalizing the first column to ones. Initial zero-plateau points can be replaced by the point at \(n=j_1-1\), or give two identical rows if both earlier points lie on the plateau. If \(p<j_0\), the first selected row is zero and there is nothing to check.

For strictness, take an admissible triple \(p<q<t\): then \(p\geq j_0,\ q\geq j_1,\ t\geq j_2\). We have \(x_q>x_p\) and \(x_t>x_q\). If \(q<j_2\), then \(y_p=y_q=0\) while \(y_t>0\), so the determinant is strictly positive. If \(q\geq j_2\), consider the consecutive triple \(q-1,q,q+1\), which is admissible for these columns. Hence \(\sigma_{q-1}<\sigma_q\), a strict break between the two chord averages; the three-row determinant is again strictly positive. This proves (1) for all three-row and three-column choices. The direct-sum description in Section 1 now completes the theorem for both original matrices.

## 6. Reproducible checks and remaining scope

The proof above is infinite and does not depend on any cutoff in the indices. The companion program `verify.py` uses only Python's standard library. It checks the following finite pieces independently of root approximations:

- all sixteen entries of the union table as exact multivariate polynomial identities, including coefficientwise nonnegativity after substituting \(r_i=1+z_i\);
- the shifted recurrences against the unshifted associated Stirling cycle and subset recurrences from [1, equations (1.1)--(1.2)] in a bounded range;
- every original-matrix minor of orders one through three, including zeros from the isolated index zero and from inadmissibility, on the leading \(13\times13\) matrices.

These last checks are regression tests, not improvements over the original authors' much larger finite experiments and not substitutes for the proof. The exact stdout is included as `verification.txt`.

What remains outside our result includes minors of order at least four of the second-order triangles, all unrestricted total-positivity assertions for those triangles, and the higher-order \(r\geq3\) part of either original conjecture. The present proof uses the specific root interval and affine recurrence at \(r=2\), and does not establish the analogous assertions in those other cases.

## References

[1] B. Deb and A. D. Sokal, *Higher-order Stirling cycle and subset triangles: Total positivity, continued fractions and real-rootedness*, SIAM Journal on Discrete Mathematics **40** (2026), 1994--2042. DOI: [10.1137/25M1782297](https://doi.org/10.1137/25M1782297). Author preprint [arXiv:2507.18959v1](https://arxiv.org/html/2507.18959v1). In particular (1.3)--(1.4), Lemma 1.1, Conjectures 1.3(a), 1.4(a), Theorem 1.6, Section 6 and Appendix C.

[2] J. Mao, *Eulerian triangle is totally positive of order 3*, [arXiv:2608.29224v1](https://arxiv.org/html/2608.29224v1) (2026). See Theorem 2.5, Section 3.2, Theorem 4.1, Corollary 4.2 and Appendix A for related contiguous-minor criteria and the root-deletion proof architecture.

[3] Public problem-catalogue status report, *Full triangle TN: five worked proof routes for Q1158 and Q1159*, 13 October 2026, introductory scope statement, lines 1--15 at [pinned revision ca8d4d44ba3db527f19f28928c240168f545ecfe](https://github.com/10m-u/open-problems-catalog/blob/ca8d4d44ba3db527f19f28928c240168f545ecfe/solutions/b3-all-targets-2026-10-13/stirling/TRIANGLE-ATTEMPTS.md#L1-L15). This is an external public claim cited to delimit previous reported results, not an independently verified or peer-reviewed theorem in this note.

[4] W. Y. C. Chen and E. L. Wang, *The Higher-order Stirling Triangles*, [arXiv:2610.09362v1](https://arxiv.org/abs/2610.09362) (2026), abstract, on the row log-concavity conjectures and combinatorial interpretations.
