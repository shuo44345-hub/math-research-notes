---
title: "Restrictions on nonbinary minimizers in Minc's line-sum-three problem"
date: "1 January 2027"
---

**Abstract.** Minc's 1983 conjecture, numbered 24 in Cheon and Wanless's survey, asks whether a minimum permanent among nonnegative integer matrices with prescribed equal line sums is attained by a binary matrix. For line sum three we give structural restrictions on a potential nonbinary minimizer. Every minimizer of order at least three is connected, has no triple entry and has no four-cycle containing a double edge. One can choose a minimizer with no six-cycle containing a double edge either. Moreover the number of double entries of any minimizer is at most \(\log n/(2\log(3/2^{4/3}))-\omega(1)\). The local restrictions follow from an exact permanent-difference identity for a two-edge switch. The quantitative restriction combines the known Schrijver--Gurvits (Bethe) inequality with a fixed-short-cycle first moment; the latter estimate is also a consequence of earlier small-subgraph-conditioning work in the random-lift model. Neither the full line-sum-three problem nor the general conjecture is settled here.

# 1. Statement and scope

Write \(\mathcal I_n\) and \(\mathcal B_n\) for the sets of \(n\times n\) nonnegative integer and binary matrices, respectively, with every row and column sum equal to three. Set
\[
m_I(n)=\min_{A\in\mathcal I_n}\operatorname{per} A,\qquad
m_B(n)=\min_{A\in\mathcal B_n}\operatorname{per} A.
\]
Throughout \(n\ge3\), so both sets are finite and nonempty (in particular a sum of three disjoint cyclic permutation matrices belongs to \(\mathcal B_n\)). We use the graph of \(A\): its two labeled vertex classes are the rows and columns and \(A_{ij}\) distinct edges join row \(i\) to column \(j\). Its perfect matchings, with parallel edges distinguished, are counted by the permanent. By a four- or six-cycle we mean a cycle on four or six *distinct vertices* in the underlying simple graph. An edge of such a cycle is called double if its multiplicity in the multigraph is two.

The exact conjecture asks \(m_I(n)=m_B(n)\) in this case. It asks for existence of a binary minimizer, not necessarily that every minimizer is binary. The full statement has arbitrary integral line sum \(1\le k\le n\), and is reproduced as Conjecture 24, equation (22), on p. 328 of [2]; the integrality requirement is essential, as also explained in [3]. The original attribution is to [1]. The original 1983 text was not accessible in our screening; we use the later precise restatement. The cases of line sum one, two or \(n\) were known, as were the exponential base from Schrijver's bound [4] and the binary asymptotic rate [5]. The author's status page [3] reports verification of all orders at most seven and of \((n,k)=(8,3)\). Recent claimed proofs for \(k=n-1\) [9] and for \(k\ge n^{3/4+\epsilon}\) at sufficiently large \(n\) [10] do not establish the arbitrary-order fixed-line-sum-three case. The binary circulant/translation comparison in [11] is a different problem.

Define \(\beta=4/3\), \(\rho=3/2^{4/3}>1\) and \(d(A)=|\{(i,j):A_{ij}=2\}|\).

**Theorem 1.** The following hold.

1. Every minimizer in \(\mathcal I_n\) has a connected graph, has entries at most two, and no double edge belongs to a four-cycle.
2. Among the minimizers, every one having the least possible \(d(A)\) also has no double edge belonging to a six-cycle.
3. For every \(A\in\mathcal I_n\) with \(\operatorname{per} A\le m_B(n)\),
\[
d(A)\log\rho+t(A)\log(9/4)
 \ \le\ \tfrac12\log n-\omega(1), \tag{1}
\]
where \(t(A)=|\{(i,j):A_{ij}=3\}|\). More precisely there exists a real function \(w(n)\to+\infty\) for which the right side is \(\tfrac12\log n-w(n)\), simultaneously for all such \(A\). Hence every minimizer satisfies
\[
d(A)\le \frac{\log n}{2\log(3/2^{4/3})}-\omega(1). \tag{2}
\]
The coefficient of \(\log n\) in (2) is approximately \(2.867\).

The assertions do not exclude all double edges: an example not ruled out by these restrictions would have a sparse set of double edges on no underlying four- or six-cycle. The logarithmic estimate is asymptotic, not an explicit finite-order cutoff. The basic connectivity argument and the analytic inequalities and probabilistic method used below are not put forward as new results. The structural application and the explicit local switch restriction are the contribution of this note.

# 2. Connectivity and local switching

Every regular bipartite multigraph of positive degree has a perfect matching: Hall's condition follows by counting incident edges with multiplicity. Repeated removal gives a decomposition of a cubic bipartite multigraph into three perfect matchings. In particular each individual edge is used by some perfect matching and omitted by another.

Suppose the graph of \(A\) has two distinct components \(G_1,G_2\). Each component is cubic and balanced. Select a labeled edge \(e\) of \(G_1\) and a labeled edge \(f\) of \(G_2\), delete them, and add the two edges between their opposite-side endpoints across the components. If \(p,q\) are their respective inclusion probabilities under uniform perfect matchings of the separate components, then \(0<p,q<1\). In the new graph either both new cross edges are present in a perfect matching or neither is, by balance of a component. The two possibilities correspond, respectively, to old matchings including both deleted edges and old matchings omitting both deleted edges. The new permanent divided by the old one is
\[
pq+(1-p)(1-q)<1.
\]
Other components are unchanged. Consequently every minimizer is connected. A triple edge would constitute a whole component on two vertices, so none exists for \(n\ge3\).

We now give the switch identity. Let \(A\in\mathcal I_n\) contain a double edge between row \(u\) and column \(v\). Let \(a\ne u\) denote the row of the remaining edge incident with column \(v\), and \(b\ne v\) the column of the remaining edge at row \(u\). Thus \(A_{uv}=2\), \(A_{av}=A_{ub}=1\). Put
\[
H=A_{\widehat u,\widehat v},\quad
K=H_{\widehat a,\widehat b},\quad
P=\operatorname{per}H,\quad Q=\operatorname{per}K .
\]
Here deletion is by the original row and column labels. Let \(c=H_{ab}\). For rows \(i\) and columns \(j\) of \(K\), write \(r_i=H_{ib}\), \(s_j=H_{aj}\) and \(D_{ij}=\operatorname{per}K_{\widehat i,\widehat j}\). The permanent of an empty square matrix is one. The row of \(a\) and column of \(b\) in \(H\) each sum to two; all others sum to three. Expanding with respect to those two lines gives
\[
P=cQ+\sum_{i,j}r_i s_j D_{ij},\qquad
\operatorname{per}A=2P+Q . \tag{3}
\]
Also \(Q>0\): adding one labeled edge at \(ab\) in \(H\) restores cubic regularity, and a perfect matching containing that added edge yields a matching of \(K\).

Choose any \(x,y\) among the rows and columns of \(K\) with \(A_{xy}\ge1\). The switch subtracts one from \(A_{uv},A_{xy}\) and adds one to \(A_{uy},A_{xv}\). The latter two entries were zero, since \(x\ne u,a\) and \(y\ne v,b\). Let \(A'\) be the new integer matrix, with the same line sums. In the connected, triple-free case considered for minimizers, \(A_{xy}\) is at most two. Its number of double entries is then strictly smaller than \(d(A)\): the entry \(uv\) loses its double multiplicity, the entry \(xy\) decreases, and no added entry becomes double.

To calculate its permanent, put \(H'=H-E_{xy}\), where \(E_{xy}\) has a single one in cell \(xy\). In a perfect matching of \(A'\), row \(u\) can select \(v\), \(b\) or \(y\), and column \(v\), if not paired with \(u\), can be paired with \(a\) or \(x\). Thus
\[
\begin{split}
\operatorname{per}A'={}&(P-\operatorname{per}H_{\widehat x,\widehat y})\\
&+(Q-D_{xy})+\sum_j s_jD_{xj}+\sum_i r_iD_{iy}
 +\operatorname{per}H_{\widehat x,\widehat y}.
\end{split}
\]
The two terms involving the minor of \(H\) cancel. In particular (3) gives the identity
\[
\operatorname{per}A-\operatorname{per}A'
=cQ+\sum_{i,j}(r_i-\mathbf1_{i=x})(s_j-\mathbf1_{j=y})D_{ij}. \tag{4}
\]
All the permanent minors in (4) are nonnegative.

If the double edge \(uv\) belongs to a four-cycle, then \(c\ge1\). The case \(c=2\) gives a component on \(u,a,v,b\), which is impossible in a connected graph of order \(n\ge3\). Hence \(c=1\). Exactly one row \(x_0\) of \(K\) has \(r_{x_0}=1\), and all other \(r_i\) vanish. There exists a column \(y\) of \(K\) with \(H_{x_0y}\ge1\) because row \(x_0\) has total degree three but only one edge to \(b\) and none to \(v\). Choose \(x=x_0\) and that \(y\) in (4). It gives
\[
\operatorname{per}A-\operatorname{per}A'=Q>0,
\]
contradicting minimality. This proves the four-cycle assertion for *all* minimizers.

If instead \(uv\) belongs to a six-cycle, the other edges in the cycle give a path \(u,b,x,y,a,v\) on distinct vertices. In particular \(r_x,s_y\ge1\) and \(A_{xy}\ge1\). Every factor in the sum on the right of (4) is then nonnegative. The switch does not increase the permanent and strictly reduces the number of double entries. A minimizer chosen to minimize that number cannot have such a six-cycle. This proves the first two parts of Theorem 1.

# 3. The defect penalty

The classical Schrijver--Gurvits inequality, in the form of [6, Theorem 2.2, equation (9)] with its two matrix arguments equal, gives for a doubly stochastic matrix \(X\)
\[
\operatorname{per}X\ge\prod_{i,j}(1-X_{ij})^{1-X_{ij}},
\]
with \(0^0=1\). Applying this to \(A/3\), the contribution of a row after including the factor 3 from scaling the permanent is \(4/3\) for a row of type \((1,1,1)\), \(2^{2/3}\) for a row of type \((2,1)\), and 3 for a row of type \((3)\) (zeros are omitted from the type). Each nonbinary row contains exactly one entry of multiplicity greater than one. Consequently
\[
\operatorname{per}A
 \ge \beta^n\rho^{d(A)}(9/4)^{t(A)}. \tag{5}
\]

We need a simple cubic bipartite competitor with permanent \(o(\sqrt n)\beta^n\). The ordinary simple random graph first moment \((1+o(1))e^{-1/2}3^{2n}/\binom{3n}{n}\) is already known from Bollobás--McKay [7, p. 81 and Theorem 6], who credit O'Neil [12]. Wanless's argument [5] also suffices for an \(O(\sqrt n)\beta^n\) upper estimate for the minimum. The stronger little-oh upper estimate follows by a fixed-girth conditioning argument. The mechanism is not new: [8, Theorem 3.6(ii), Lemmas 5.1--5.2 and Example 5.6] gives the corresponding first and mixed factorial moment estimates for random lifts of the two-vertex graph with three parallel edges. In that model the ordinary cycle mean at length \(2\ell\) is \((4^\ell+2)/(2\ell)\), and its matching-size-biased mean is \(1+4^{-\ell}\) times larger. The probability ratio for the event of absence of all cycles up to fixed length \(2g\) therefore tends to at most \(\exp(-\sum_{\ell=1}^g 1/(2\ell))\), while the expectation before conditioning has order \(\sqrt n\beta^n\). The graph is simple on this event. This already implies the little-oh conclusion, and [8, Corollary 5.8] is a related stronger distributional result. We provide the direct cubic configuration calculation below, which has slightly different cycle means; neither the upper estimate nor the conditioning method itself is claimed as a new theorem.

## 3.1. A direct fixed-girth first moment

Give each of the \(n\) left and \(n\) right vertices three labeled stubs, and choose a uniform bijection between the \(3n\) left stubs and the \(3n\) right stubs. Let \(Y\) be the number of perfect matchings using the resulting labeled edges. To mark a possible perfect matching, choose a vertex bijection and one stub at each vertex. The probability that all its \(n\) specified stub pairs occur is \(1/(3n)_n\), where \((z)_j=z(z-1)\cdots(z-j+1)\). Thus
\[
\mathbb E Y=\frac{n!3^{2n}}{(3n)_n}
 =\frac{3^{2n}}{\binom{3n}{n}}
 \sim \sqrt{\frac{4\pi n}{3}}\,\beta^n. \tag{6}
\]
The last step is Stirling's formula.

Let \(C_{2\ell}\) count unoriented cycles of length \(2\ell\). For \(\ell=1\), this counts unordered pairs of parallel labeled edges, not a repeated traversal of a single edge. For \(\ell\ge2\) the vertices of a cycle are distinct. Define another probability measure, the matching-size-biased measure, by \(d\mathbb P^*/d\mathbb P=Y/\mathbb E Y\). It is equivalently the marginal on configurations of the uniform distribution on pairs (configuration, marked perfect matching). For every event \(E\) of the configuration, 
\[
\mathbb E[Y\mid E]=\mathbb E Y\,\frac{\mathbb P^*(E)}{\mathbb P(E)}
\quad\text{if }\mathbb P(E)>0. \tag{7}
\]
By relabeling stubs and vertices, for invariant cycle-count events we may hold the marked matching fixed at the identity vertex bijection, with one specified stub at each vertex. We call these edges red. Conditional on this fixed marked matching, the remaining \(2n\) stubs on each side are paired by an independent uniform bijection.

For a fixed integer \(\ell\ge1\), put \(L=2\ell\). Root a cycle at a left vertex and order its traversal, giving exactly \(L\) representations per unoriented cycle; for \(L=2\), the two traversals use the two distinct parallel edges in opposite orders. Under the original measure, count \((n)_\ell^2\) choices of vertices, \(6^L\) choices of ordered distinct stubs, and probability \(1/(3n)_L\) of the specified pairs. Hence its mean tends to
\[
\lambda_\ell=2^L/L=4^\ell/(2\ell).
\]

Under the marked law, red positions constitute an independent set of positions around the cyclic word of \(L\) edges, since no two can share a vertex. For a fixed choice of \(r\) red positions, there are \((n)_\ell(n-r)_{\ell-r}\) assignments of vertices: after assigning the left labels, red edges force \(r\) distinct right labels and the remaining right labels must be distinct and avoid them. The number of choices of residual stubs is \(2^L\); at each vertex there are two choices whether it has one residual edge or two ordered residual edges. The probability of the \(L-r\) specified residual pairs is \(1/(2n)_{L-r}\). Thus this pattern contributes asymptotically \(2^r/L\) to the mean. The total weight of the red patterns is
\[
\sum_{S\ \mathrm{independent}}2^{|S|}
=\operatorname{tr}\left(\begin{pmatrix}1&2\\1&0\end{pmatrix}^{L}\right)
=2^L+(-1)^L=2^L+1.
\]
The trace expression records consecutive positions (adjacent selected positions are forbidden), and the eigenvalues of the matrix are \(2,-1\). The formula also holds for \(L=2\), where the allowed patterns are the empty choice and each of the two singleton choices. Therefore the mean under \(\mathbb P^*\) tends to
\[
\lambda_\ell^*=(4^\ell+1)/(2\ell). \tag{8}
\]

For clarity, the same enumeration gives all fixed joint factorial moments. For a fixed tuple of cycles with prescribed lengths, the vertex-disjoint tuples give the product of the respective limiting means: choices and pairing probabilities use falling factorials on totals, and for fixed totals replacing each by the corresponding power incurs a relative \(1+O(1/n)\) factor. Under the marked law this uses the same counting of disjoint red vertex pairs; coincidences of opposite-side labels at unmarked positions are allowed and do not identify vertices. A tuple with an overlap has a connected component in its union graph containing at least two distinct cycles. Since falling factorial moments count distinct cycles of any given length, such a component has more edges than vertices (counting parallel edges separately); other components have at least as many edges as vertices. For a union with \(v_0\) vertices and \(e_0\) edges, the unmarked embedding count is \(O(n^{v_0})\) and pairing probability \(O(n^{-e_0})\). In the marked measure any compatible assignment of \(r_0\) distinct red edges in the union has them pairwise vertex-disjoint. Vertex labels have \(r_0\) identity constraints, giving at most \(O(n^{v_0-r_0})\) choices, and the probability of remaining prescribed stub pairs is \(O(n^{-(e_0-r_0)})\). The stub and pattern choices are bounded when the tuple lengths are fixed. Incompatible patterns contribute zero. Thus overlapping tuples contribute \(O(1/n)\) to any such fixed moment in both laws. This proves convergence of the joint factorial moments to products of Poisson moments, with (8) or \(\lambda_\ell\) as appropriate.

In particular, for a fixed \(g\ge1\), let \(E_g=\{C_2=C_4=\cdots=C_{2g}=0\}\). The probability of \(E_g\) tends to the probability of zero counts for the limiting independent Poisson variables. This conclusion also follows directly by applying the alternating Bonferroni bounds to the sum of the counts and letting the fixed truncation order tend to infinity: its \(j\)-th falling factorial moment tends to the \(j\)-th power of the sum of the limiting means, so the bounds converge to the exponential series. Thus
\[
\mathbb P(E_g)\longrightarrow \exp\left(-\sum_{\ell=1}^g\lambda_\ell\right)>0,\qquad
\mathbb P^*(E_g)\longrightarrow \exp\left(-\sum_{\ell=1}^g\lambda_\ell^*\right).
\]
The event \(E_g\) implies simplicity. From (6)--(8) its conditional mean is
\[
\mathbb E[Y\mid E_g]
 \sim \sqrt{\frac{4\pi n}{3}}\,\beta^n
       \exp\left(-\sum_{\ell=1}^g\frac1{2\ell}\right). \tag{9}
\]
For each fixed \(g\), some simple graph in \(E_g\) has no more perfect matchings than its conditional mean. Therefore
\[
\limsup_{n\to\infty}\frac{m_B(n)}{\sqrt n\,\beta^n}
 \le \sqrt{\frac{4\pi}{3}}\exp\left(-\tfrac12\sum_{\ell=1}^g\frac1\ell\right).
\]
Since this holds for every fixed \(g\), it gives
\[
m_B(n)=o(\sqrt n\,\beta^n). \tag{10}
\]
No growing-girth uniform approximation is used, nor is any finite numerical threshold inferred from these limits.

## 3.2. Consequence for defects

For \(A\) as in Theorem 1(3), combine (5) and (10):
\[
\rho^{d(A)}(9/4)^{t(A)}
 \le \frac{m_B(n)}{\beta^n}=\sqrt n\,\eta_n,\qquad
\eta_n=\frac{m_B(n)}{\sqrt n\,\beta^n}\longrightarrow0 .
\]
Taking logarithms proves (1) with \(w(n)=-\log\eta_n\). For a minimizer \(t(A)=0\) by connectivity, and it satisfies \(\operatorname{per}A=m_I(n)\le m_B(n)\). Dividing by the positive number \(\log\rho\) proves (2). In particular one may restrict the search for a counterexample at line sum three to connected triple-free multigraphs with at most this asymptotic number of double entries and, among minimally defective minimizers, no double entry on a cycle of length four or six. This structural reduction does not settle the existence of a binary minimizer.

# 4. Reproducibility and prior-work boundaries

The accompanying `check.py` implements exact integer permanent minors, enumerates all integer line-sum-three matrices at orders three and four to validate (3)--(4) and the local switch signs, and compares exact cycle-count first moments with direct small stub-bijection enumerations in both configuration laws. It also checks the cyclic independent-set trace formula at finitely many lengths. Its output is in `check.log`. These are finite regression checks, not the proof of any asymptotic assertion or a new finite-order verification of the conjecture.

The bounded academic search and one scoped GitHub search did not locate the explicit short-cycle double-edge switch restrictions or the defect bound (1) in the fixed-line-sum-three integer minimum problem. This is not a claim of exhaustive priority review. The three relevant fixed GitHub reads were: mxym/math at commit `35572e50bde8f1eac1114a14e903a09dd6015f76`, `research/written-breadth-20261014/FULL_MINC_SIXTH_ATTEMPT.md` (the distinct normalized-minimum monotonicity question); cosecantai/minc-24 at `d13dab8d24cd59c2b99587f9cdd5f76efeb91b9b`, `structural-proof/paper/minc24_structural.tex` (line sum \(n-1\)); and qkwang98/Arxivs at `a4c6d4f0685ecd0cc1cb2777774e7f6e603f5d55`, `2612.45275_source/Extremal-Permanents-Final.tex` (binary circulant/translation comparison). The recent dense claims and old analytic bounds are credited above; this note claims neither them nor a resolution of the full conjecture.

AI-assisted research note; checked internally by independent AI reviewers. No external peer review, journal publication, formal proof-assistant certification or absolute priority is asserted.

# References

[1] H. Minc, Theory of permanents 1978--1981, Linear and Multilinear Algebra 12 (1983), 227--263. [DOI: 10.1080/03081088308817488](https://doi.org/10.1080/03081088308817488). Original attribution, bibliographic record.

[2] G.-S. Cheon and I. M. Wanless, An update on Minc's survey of open problems involving permanents, Linear Algebra and its Applications 403 (2005), 314--342, p. 328, Conjecture 24, Eq. (22). [DOI: 10.1016/j.laa.2005.02.030](https://doi.org/10.1016/j.laa.2005.02.030). [Author copy](https://users.monash.edu.au/~iwanless/papers/permsurveyLAA.pdf).

[3] Y. Lavi, [Minc's Conjecture 24: Integrality of the minimum permanent](https://yair-lavi.com/mincs-list/conjecture-24/), author's status page, accessed 1 January 2027.

[4] A. Schrijver, Counting 1-factors in regular bipartite graphs, Journal of Combinatorial Theory, Series B 72 (1998), 122--135. [DOI: 10.1006/jctb.1997.1798](https://doi.org/10.1006/jctb.1997.1798).

[5] I. M. Wanless, Addendum to Schrijver's work on minimum permanents, Combinatorica 26 (2006), 743--745. [DOI: 10.1007/s00493-006-0040-z](https://doi.org/10.1007/s00493-006-0040-z).

[6] L. Gurvits, Unleashing the power of Schrijver's permanental inequality with the help of the Bethe Approximation, [arXiv:1106.2844v11](https://arxiv.org/abs/1106.2844v11), Theorem 2.2, Eq. (9); also ECCC TR11-169.

[7] B. Bollobás and B. D. McKay, The number of matchings in random regular graphs and bipartite graphs, Journal of Combinatorial Theory, Series B 41 (1986), 80--91. [DOI: 10.1016/0095-8956(86)90029-8](https://doi.org/10.1016/0095-8956(86)90029-8). [Author copy](https://users.cecs.anu.edu.au/~bdm/papers/BollobasMcKayMatchings.pdf).

[8] C. Greenhill, S. Janson and A. Ruciński, On the number of perfect matchings in random lifts, Combinatorics, Probability and Computing 19 (2010), 791--817. [DOI: 10.1017/S0963548309990654](https://doi.org/10.1017/S0963548309990654), [arXiv:0907.0958v3](https://arxiv.org/abs/0907.0958v3).

[9] S. Mani and P. Mittal, The line-sum \(n-1\) case of Minc's Conjecture 24, [Hexagon 2612.02252v1](https://hexagonmath.org/pdf/2612.02252v1), Theorem 1.1, 2026.

[10] M. Sheng, Minimum permanents of regular matrices at vanishing density: progress on three conjectures of Minc and Ryser, [Hexagon 2612.04782v1](https://hexagonmath.org/pdf/2612.04782v1), 2026, theorem in Part I, section 1.

[11] M. F. Anwar, Extremal permanents of regular matrices, symmetric designs and girth, [arXiv:2612.45275](https://arxiv.org/abs/2612.45275), 2026, section on circulants and maximum permanents (fixed source read described above).

[12] P. E. O'Neil, Asymptotics and random matrices with row-sum and column-sum restrictions, Bulletin of the American Mathematical Society 75 (1969), 1276--1282 (as cited in [7]).
