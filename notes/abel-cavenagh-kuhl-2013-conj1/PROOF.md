# Good pair partitions of sufficiently large Latin squares

## Abstract

A conjecture of Abel, Cavenagh and Kuhl asks whether every even-order Latin square, apart from certain squares of order six, admits a pairing of its rows and a pairing of its columns such that every resulting \(2\times2\) subsquare has four distinct symbols. We prove this uniformly for all even orders \(n\ge10^6\). In fact, for every such square, a uniformly random pairing of the rows can be extended to a good pair of pairings with probability at least \(1-4n\exp(-n/50176)\). The argument uses an elementary switching estimate and matrix martingale concentration for a graph of compatible pairs of columns, followed by an augmenting-path argument. We also give direct proofs for group tables and Latin squares containing a subsquare of half their order. The finite range from ten to \(999998\) is not resolved in general by this note.

## 1. The question and a compatibility graph

Write \(L(x,a)\) for the entry in row \(x\) and column \(a\) of a Latin square of even order \(n\). The row, column and symbol sets each have \(n\) elements. A row pairing and a column pairing are perfect matchings on the corresponding sets of labels. They form a good pair if for every matched row pair \(\{x,y\}\) and matched column pair \(\{a,b\}\), the entries \(L(x,a),L(x,b),L(y,a),L(y,b)\) are all distinct.

Abel, Cavenagh and Kuhl [1, Conjecture 1, p. 2] proposed that a good pair exists for every Latin square of even order at least four, with five specified transposition-class exceptions of order six. They proved the conjecture up to order eight (Theorem 2), gave examples in which a prescribed row pairing cannot extend (Theorem 3), and proved a bound on the number of repeated-symbol discrepancies (Theorem 9). We address the previously unproved large-order range without fixing the row pairing in advance.

For each unordered row pair \(e=\{x,y\}\), define the graph \(F_e\) on the columns whose edges are the unordered pairs \(\{a,b\}\) such that

\[
 L(x,a)=L(y,b)\quad\text{or}\quad L(x,b)=L(y,a).
\]

No other equality can occur in a \(2\times2\) block, by the Latin property. For a fixed column \(a\), the two equalities each determine at most one other column \(b\), different from \(a\). Thus \(F_e\) is a simple graph of maximum degree at most two. Similarly, for each column pair \(f=\{a,b\}\), let \(H_f\) be the graph on rows consisting of the pairs \(e\) for which \(f\in E(F_e)\). By interchanging rows and columns, \(H_f\) also has maximum degree at most two and hence at most \(n\) edges.

For a row perfect matching \(M\), define the compatibility graph \(G(M)\) on columns by

\[
 E(G(M))=\binom{[n]}2\setminus\bigcup_{e\in M}E(F_e),
\tag{1}
\]

where the column labels are identified with \([n]\). A perfect matching in \(G(M)\) is exactly a column pairing that forms a good pair with \(M\).

## 2. A lower bound for individual allowed edges

**Lemma 1.** Let \(H\) be a simple graph of maximum degree at most two on the \(n\) vertices of a complete graph, where \(n\ge100\) is even. If \(M\) is a uniformly random perfect matching then

\[
 \mathbb P(M\cap E(H)=\varnothing)>1/3.
\tag{2}
\]

**Proof.** Order the edges of \(H\). Suppose \(F\) is the set already required to be avoided and \(e=\{u,v\}\) is the next edge. Consider all complete-graph perfect matchings avoiding \(F\). Of these let \(N_1\) count the ones containing \(e\) and \(N_0\) the ones not containing it. Each matching counted in \(N_1\) offers \(n-2\) oriented choices \((x,y)\) of another matching edge. Replace \(uv,xy\) by \(ux,vy\). At most four choices insert an edge of \(F\): each forbidden neighbor of \(u\) or \(v\) excludes at most one oriented choice, and each has at most two forbidden neighbors. Thus at least \(n-6\) choices produce a matching counted in \(N_0\). From any produced matching the original matching and the oriented choice are unique, because \(x\) and \(y\) are the new partners of \(u\) and \(v\), respectively. Consequently \(N_0\ge(n-6)N_1\).

Starting with no excluded edges, this shows inductively that the conditional avoidance event has positive probability at each step, and that the conditional probability of selecting the next forbidden edge is at most \(1/(n-5)\). As \(|E(H)|\le n\),

\[
 \mathbb P(M\cap E(H)=\varnothing)
 \ge \left(1-\frac1{n-5}\right)^n
 \ge \exp\left(-\frac n{n-6}\right)
 \ge \exp(-50/47)>1/3.
\]

The second inequality follows from \(\log(1-x)\ge-x/(1-x)\) for \(0<x<1\). For the last one, \(\log 3=2\int_0^{1/2}(1-t^2)^{-1}\,dt>2(1/2+1/24)=13/12>50/47\). This proves (2). \(\square\)

Let \(A\) be the adjacency matrix of the compatibility graph \(G(M)\) for uniformly random \(M\), and put \(P=\mathbb E A\). By Lemma 1 with \(H=H_f\),

\[
 P_{ab}\ge1/3\quad(a\ne b),\qquad P_{aa}=0.
\tag{3}
\]

We require no independence of the entries of \(A\).

## 3. Uniform concentration under random pairing

For a real symmetric matrix \(B\), use \(\|B\|\) for its operator norm on Euclidean space. If the sum of the absolute entries in each row of \(B\) is at most \(b\), then \(\|B\|\le b\) by symmetry (or the eigenvector coordinate of maximal absolute value).

The random row matching can be exposed by always taking the first unmatched row in a fixed order and choosing its partner uniformly among the other unmatched rows. There are \(m=n/2\) steps; denote the information exposed after step \(k\) by \(\mathcal F_k\). Given any history and two possible choices \(a,b\) at the next step, the completions under these choices are in a measure-preserving bijection by the transposition of the unexposed labels \(a,b\), keeping every previously exposed edge unchanged. The two matchings in this coupling differ by two removed and two inserted edges (if the choices differ).

Each one of those four row pairs has a forbidden column graph of maximum degree at most two. By (1), a change in any adjacency entry must belong to one of the four forbidden graphs. Therefore, for two coupled adjacency matrices, the sum of absolute changes in every row is at most eight. The operator norm of their difference is at most eight, and the absolute change in every column vertex's degree is also at most eight.

For the Doob martingale \(Y_k=\mathbb E[A\mid\mathcal F_k]\), this coupling shows that, given any preceding history, the conditional mean matrices for distinct next-partner choices have pairwise norm differences at most eight: take the expectation in the coupling and use the triangle inequality for the norm. The preceding mean \(Y_{k-1}\) is their convex combination, so

\[
 \|Y_k-Y_{k-1}\|\le8\quad\text{almost surely}.
\tag{4}
\]

The same argument for each scalar degree \(d_a(G(M))\) shows that its Doob martingale increments have absolute value at most eight. The filtration need not comprise independent choices.

We use the matrix Azuma inequality in Tropp [2, Theorem 7.1, Eq. (7.2)]: if self-adjoint martingale differences \(X_k\) are conditionally centered and have deterministic semidefinite bounds \(X_k^2\preceq B_k^2\), then the upper tail of the maximum eigenvalue of their sum is at most \(d\exp(-t^2/(8\sigma^2))\), with matrix dimension \(d\) and \(\sigma^2=\|\sum_k B_k^2\|\). Applying this inequality also to the negatives gives the corresponding two-sided norm bound. For (4), take \(B_k=8I\) and \(m=n/2\), so \(\sigma^2=32n\). Since \(Y_m=A,Y_0=P\), it follows that

\[
 \mathbb P(\|A-P\|\ge t)\le2n\exp(-t^2/(256n)).
\tag{5}
\]

The dimension-one case of the same bound applies to the scalar degree martingales. Taking a union bound over the \(n\) columns, and then with (5), gives

\[
 \mathbb P\big(
 \|A-P\|\ge t\ \text{or some }a\text{ has }
 |d_a(G(M))-\mathbb E d_a(G(M))|\ge t
 \big)\le4n\exp(-t^2/(256n)).
\tag{6}
\]

Set \(t=n/14\) for \(n\ge10^6\). The right side of (6) is \(4n\exp(-n/50176)<1\). Indeed the function decreases for \(n>50176\); at \(n=10^6\), its negative exponent in absolute value exceeds 18, while \(e^{18}>7^9>4\cdot10^6\) (using the exponential series to see \(e^2>7\)). On the event that both deviations are at most \(t\), (3) gives minimum degree

\[
 \delta(G(M))\ge(n-1)/3-n/14\ge n/4.
\tag{7}
\]

Also, for any two vertex sets \(X,Y\), possibly overlapping, with \(|X|,|Y|\ge n/4\), write \(p=|X||Y|\). By (3), (5)'s norm condition, and \(|X\cap Y|\le\sqrt p\),

\[
\begin{aligned}
 \mathbf1_X^\mathsf{T} A\mathbf1_Y
 &\ge (|X||Y|-|X\cap Y|)/3-t\sqrt p\\
 &\ge\sqrt p\left((\sqrt p-1)/3-n/14\right)>0.
\end{aligned}
\tag{8}
\]

The final bracket is positive since \(\sqrt p\ge n/4\) and \(n>28\). Hence an edge exists between every two such sets.

## 4. The large-order theorem

**Lemma 2.** If a finite simple graph on even \(n\) vertices has minimum degree at least \(n/4\), and any two (not necessarily disjoint) sets of at least \(n/4\) vertices have an edge between them, then the graph has a perfect matching.

**Proof.** Take a maximum matching \(Q\) and suppose it leaves two vertices \(u,v\) unmatched. Every neighbor of either one is matched, or a single edge could enlarge \(Q\). Let \(X\) consist of the matching partners of \(N(u)\) and let \(Y\) consist of those of \(N(v)\). Both sets have size at least \(n/4\) since the partner map is injective. No matching edge joins \(N(u)\) to \(N(v)\), for otherwise there is an augmenting path with three edges. In particular \(X\cap N(v)=Y\cap N(u)=\varnothing\).

Choose an edge \(xy\) with \(x\in X,y\in Y\); put \(a=Q(x)\in N(u)\), \(b=Q(y)\in N(v)\). The vertices of \(u,a,x,y,b,v\) are distinct. In detail, the four inner vertices are matched while \(u,v\) are unmatched; \(x\ne y\) by simplicity, so \(a\ne b\) by injectivity; \(x\ne a\) and \(y\ne b\) as matching edges have distinct ends; \(x\ne b\) and \(y\ne a\) by the absence of a three-edge augmentation. The edge \(xy\) is not a matching edge, since otherwise \(x=b\). Thus \(u,a,x,y,b,v\) is an augmenting path with five edges, contradicting maximal cardinality of \(Q\). Since the order is even, there can be no unmatched vertex. \(\square\)

**Theorem 3.** For every Latin square of even order \(n\ge10^6\), if its rows are paired uniformly at random, then a completing column pairing exists with probability at least

\[
 1-4n\exp(-n/50176).
\tag{9}
\]

In particular every such square has a good pair of pairings.

**Proof.** Equations (6)–(8) show that the hypotheses of Lemma 2 hold in the compatibility graph with at least the probability in (9). Its perfect matching is the desired column pairing by (1). The bound is positive for the stated orders. \(\square\)

The probability bound is uniform over the Latin square; letting \(n\) grow, it tends to one. We do not claim that every row pairing extends. This matches the distinction made by [1, Theorem 3].

## 5. Two exact structural subclasses at smaller orders

**Proposition 4.** Suppose a Latin square of even order \(n\ge4\) has fixed-point-free involutions \(\rho\) on rows and \(\kappa\) on columns such that \(L(\rho x,\kappa a)=L(x,a)\) for all \(x,a\). Then it has a good pair. In particular this holds for the group table of any finite group of even order at least four, and for its isotopes and transposes.

**Proof.** Pair each row \(x\) with \(\rho x\). For any such row pair the forbidden column edges are exactly the involution pairs \(\{a,\kappa a\}\): each equality in the definition of \(F_e\) determines this partner by the displayed identity. These edges form a single perfect matching on the columns, independent of the row pair. Its complement contains a perfect matching: label its forbidden pairs \(\{a_i,b_i\}\), \(1\le i\le m=n/2\), and take \(\{a_i,b_{i+1}\}\) with indices cyclic modulo \(m\). These edges are allowed since \(m\ge2\). By Cauchy's theorem, a group of even order has an element \(s\) of order two. In its multiplication table take \(\rho(x)=xs,\ \kappa(a)=sa\). Then \((xs)(sa)=xa\), and both maps are fixed-point-free involutions. Isotopy merely relabels rows, columns and symbols, while transposition exchanges the row and column pairings; both preserve their goodness. \(\square\)

**Proposition 5.** A Latin square of order \(2m\) containing a Latin subsquare of order \(m\) has a good pair if \(m\) is even and at least two, or if \(m\) is odd and at least five.

**Proof.** After independent relabeling, partition rows and columns into their subsquare labels \(R_1,C_1\) and complements \(R_2,C_2\), each of size \(m\); partition symbols into the subsquare symbols \(S_1\) and the others \(S_2\). The two diagonal blocks use only \(S_1\), and the two off-diagonal blocks use only \(S_2\). Indeed the subsquare already uses all \(S_1\) symbols in each of its rows and columns, forcing the off-diagonal blocks to contain \(S_2\); then each remaining row has all \(S_2\) on its \(C_1\) side, forcing its \(C_2\) side to contain \(S_1\). Each block is itself a Latin square on its symbol set.

All row pairs will cross the two row halves. Any column pair within one column half is then automatically good against any such row pair, because the two rows have disjoint symbol sets on that half. For even \(m\), take arbitrary pairings within the two column halves and any crossing row pairing.

If \(m\) is odd and at least five, choose one column \(a\in C_1\) and one \(b\in C_2\) to pair across the halves, and pair the remaining columns within halves. For this unique crossing column pair, the forbidden crossing row pairs \(x\in R_1,y\in R_2\) occur exactly when \(L(x,a)=L(y,b)\) or \(L(x,b)=L(y,a)\). Each equality determines a perfect matching between \(R_1,R_2\), since the respective columns of the relevant blocks contain exactly their entire symbol set. The allowed crossing row graph is the complete bipartite graph with parts of size \(m\), minus the union of at most two perfect matchings. Its minimum degree is at least \(m-2\ge m/2\). Hall's condition follows: a nonempty left set of size at most \(m/2\) has at least \(m/2\) neighbors, while a larger set has every right vertex as a neighbor (a missed vertex would have degree less than \(m/2\)). A perfect crossing row matching exists and completes the good pair. \(\square\)

## 6. Scope and verification

The main result is the uniform large-order conclusion of Theorem 3 and its quantitative random-extension statement. It is a partial resolution of [1, Conjecture 1], not a proof at every even order. In light of [1, Theorem 2], the remaining general range is the even orders \(10\le n<10^6\). The structural propositions cover some of this range but not every Latin square. Their short arguments use familiar elementary group and matching tools. The matrix concentration theorem is due to Tropp; no new concentration inequality is asserted.

Targeted literature and public-code searches did not locate this large-order theorem or the stated structural cases applied to the exact conjecture. This is not an exhaustive claim of priority. The accompanying deterministic exact finite regression checks the compatibility formulation, switching inequality and coupling bounds on examples and illustrates the structural constructions. It is not a proof dependency. All order ranges in the theorems follow from the mathematical proofs.

## References

[1] R. J. R. Abel, N. J. Cavenagh and J. Kuhl, Induced subarrays of Latin squares without repeated symbols, Electronic Journal of Combinatorics 20(1) (2013), P44, DOI 10.37236/2372. https://www.combinatorics.org/ojs/index.php/eljc/article/download/v20i1p44/pdf/

[2] J. A. Tropp, User-friendly tail bounds for sums of random matrices, Foundations of Computational Mathematics 12 (2012), 389–434, DOI 10.1007/s10208-011-9099-z. Author preprint arXiv:1004.4389v7, Section 7.2, Theorem 7.1. https://arxiv.org/pdf/1004.4389v7
