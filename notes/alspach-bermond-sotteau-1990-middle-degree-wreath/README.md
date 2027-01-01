---
title: "A two-symbol construction for directed wreath-product Hamilton decompositions"
date: "2 January 2027"
---

## Abstract

Alspach, Bermond and Sotteau's directed lexicographic-product question (1987 workshop, 1990 proceedings) was refined by Lacaze-Masmonteil, *Discrete Mathematics* 349 (2026), 115012, Conjecture 1.1. For strict digraphs, her Theorem 4.2 leaves open the case of an even directed outer cycle and an even-order inner digraph decomposable into an odd number of directed Hamilton cycles between \(3\) and \(m-3\). We settle this entire middle-degree case by giving a single construction of a \(c\)-twined directed 2-factorization for every \(m\geq4\) and \(2\leq c\leq m-2\), with no parity restriction. The construction prescribes the cells of two symbols in a Latin square, completes them by bipartite matching, and interchanges these symbols on one cycle of the prescribed matchings. The subsequent implication to Hamilton decompositions is the established twined-factor method of Lacaze-Masmonteil and Ng. The distinct case of an inner directed cycle (\(c=1\)), in particular the pair of outer order \(2\) and even inner order \(m\geq6\), is outside this result.

## 1. Problem and precise scope

A strict digraph has no loops or repeated arcs; opposite directed arcs are allowed. A directed Hamilton decomposition divides all arcs into spanning directed cycles. We use \(\vec C_n\) for the directed cycle of order \(n\geq2\) (including the digon at \(n=2\)), and \(\overline K_m\) for the edgeless digraph on \(m\) vertices. In the wreath or lexicographic product \(G\wr H\), the vertices are pairs \((g,x)\); an arc goes from \((g,x)\) to \((h,y)\) if \(g\to h\) is an arc of \(G\), or if \(g=h\) and \(x\to y\) is an arc of \(H\).

The original directed-product question occurs in [1, p. 16]. Its unrestricted form has small counterexamples. The published version of [2, Conjecture 1.1] uses the corrected assumption \(|V(H)|\geq4\).

For clarity, the published [2, Theorem 1.5 and Theorem 4.2] specify the exceptional parity of the inner order as **even**; the abstract's reference to odd inner order is inconsistent with those theorem statements and with Section 5. Ng [3] proves the odd outer-order case for inner order at least three; his reduction from a general Hamilton-decomposable outer digraph to a directed cycle is restated in [2, Lemma 3.1]. In [2], Proposition 4.1 handles even \(m,c\), Theorem 4.2 handles even \(m\) except possibly the single outer cycle when \(c\) is odd, and Theorem 5.7 handles odd \(m\). The degree extremes \(c=m-1\) and \(c=1\) are treated separately in [2, Theorems 1.3 and 1.4] and [4, Theorems 1.5 and 1.6]. In particular, the latter directed-cycle theorem does not list \(n=2\) with even \(m\geq6\).

Our new target within the middle range is

\[
 n\geq2\ \text{even},\qquad m\geq6\ \text{even},\qquad
 3\leq c\leq m-3\ \text{odd},\qquad G=\vec C_n.
\]

Here \(H\) may be any strict \(m\)-vertex digraph whose arcs partition into \(c\) directed Hamilton cycles. We will establish the relevant factorization throughout the middle range, recovering the previously settled parity cases by the same argument.

**Theorem 1.** For integers \(m\geq4\) and \(2\leq c\leq m-2\), the digraph \(\vec C_2\wr\overline K_m\) has a \(c\)-twined directed 2-factorization in the sense of [2, Definition 3.7].

**Theorem 2.** Let \(G,H\) be strict Hamilton-decomposable digraphs of orders \(n\geq2\) and \(m\geq4\), with a nonempty Hamilton decomposition of \(G\). Suppose \(H\) decomposes into \(c\) directed Hamilton cycles, where \(2\leq c\leq m-2\). Then \(G\wr H\) is Hamilton-decomposable.

The genuinely additional case of Theorem 2 is the displayed even-even, odd-\(c\) range. The result does not assert the whole of the historical or corrected conjecture.

## 2. The permutation representation

Let \(X=\{0,1,\ldots,m-1\}\) and set \(a=m-1\). Write permutations on the right, so that \(x^{\sigma\mu}=(x^\sigma)^\mu\). The identity permutation is \(\mathrm{id}\).

For two layers of \(\vec C_2\wr\overline K_m\), a pair \((\sigma,\mu)\) of permutations of \(X\) describes a directed 2-factor: layer \(0\) sends \(x\) to \(x^\sigma\) in layer \(1\), and layer \(1\) sends \(y\) to \(y^\mu\) in layer \(0\). Its directed cycles correspond to the cycles of \(\sigma\mu\) on \(X\), by taking two steps at a time from layer \(0\).

A collection of \(m\) permutations \(\{\rho_i:i\in X\}\) is regular if for every fixed \(x\in X\) the values \(x^{\rho_i}\) as \(i\) runs over \(X\) exhaust \(X\) exactly once. In a Latin square, the permutations given by the rows have this property. Conversely, a regular collection of \(m\) permutations gives a Latin square. For pairs \((\sigma_i,\mu_i)\), if each of the two collections is regular then all cross-layer arcs belong to exactly one of the corresponding 2-factors.

For a permutation \(\rho\) moving \(a\), define its truncation by

\[
 \widehat\rho=\rho(a,a^\rho),
\]

where \((a,a^\rho)\) is the transposition of these points. This fixes \(a\). In [2, Definitions 3.3, 3.5 and 3.7], a Hamilton pair has product an \(m\)-cycle; a truncated Hamilton pair has neither member fixing \(a\), and its truncated product is a single cycle on \(X\setminus\{a\}\) together with the fixed point \(a\). A \(c\)-twined 2-factorization partitions the \(m\) pairs of a directed 2-factorization into \(c\) truncated Hamilton pairs and \(m-c\) Hamilton pairs. The same definitions apply to tuples describing any number of layers, with the product of all permutations taking the role of the product of two.

## 3. Prescribing two symbol matchings

We now prove Theorem 1.

Put \(d=m-c\). By assumption \(c,d\geq2\). Partition both row and column index sets \(X\) into the same two sets \(I,J\), with

\[
 |I|=d,\qquad |J|=c,\qquad a\in I.
\]

Choose a permutation \(\theta\) of \(X\) consisting of a \(d\)-cycle on \(I\) and a \(c\)-cycle on \(J\). It has no fixed points. Fix any symbol \(b\in X\setminus\{a\}\).

Prescribe the entries of a Latin square \(L\) at the following cells:

\[
 L(i,i)=a,\qquad L(i,i^\theta)=b
 \qquad(i\in X). \tag{1}
\]

Each prescribed symbol occupies one cell of every row and column, and their sets of cells do not intersect because \(\theta\) has no fixed points.

To complete the square, consider the bipartite graph with the rows on one side, columns on the other, and unused cells as edges. It is \((m-2)\)-regular. In a finite positive \(k\)-regular bipartite graph with equal part sizes, the \(k|U|\) edges from any subset \(U\) of one part end in its neighborhood, which can receive at most \(k|N(U)|\) edges. Thus Hall's condition holds, and a perfect matching exists. Removing it reduces every degree by one. Iterating gives a partition of the remaining cells into \(m-2\) perfect matchings. Assign one unused symbol to each matching. This standard matching argument completes (1) to a Latin square.

For each row \(i\), write \(x^{\rho_i}=L(i,x)\). The row permutations \(\rho_i\) are regular. In particular,

\[
 i^{\rho_i}=a,\qquad
 (i^\theta)^{\rho_i}=b,\qquad
 a^{\rho_i}=a\ \Longleftrightarrow\ i=a. \tag{2}
\]

Let \(C\) be any permutation with two disjoint cycles, the singleton \(a\) and one \((m-1)\)-cycle on \(X\setminus\{a\}\). Put \(t=(a,b)\). Form the two collections

\[
 \sigma_i=C\rho_i^{-1},\qquad
 \mu_i=
 \begin{cases}
 \rho_i t,&i\in I,\\
 \rho_i,&i\in J.
 \end{cases} \tag{3}
\]

We check regularity before examining their paired products.

The inverses \(\rho_i^{-1}\) are regular: for any two values \(x,y\), the equation \(y^{\rho_i}=x\) holds for exactly one \(i\), which is the same as \(x^{\rho_i^{-1}}=y\). Applying the common \(C\) on the left merely changes the fixed input under consideration, so the \(\sigma_i\) are regular as well.

The \(\mu_i\) are obtained from the rows of \(L\) by interchanging the two symbols \(a,b\) in the rows indexed by \(I\). Each row still contains every symbol. In a fixed column \(x\), the symbol \(a\) occurs in row \(x\) and \(b\) in row \(x^{\theta^{-1}}\). These two rows both belong to \(I\) if \(x\in I\), and both belong to \(J\) otherwise. Consequently the two occurrences in the column are either interchanged together or left alone. No other symbol is changed. This verifies regularity of the \(\mu_i\).

It follows from Section 2 that all \((\sigma_i,\mu_i)\), \(i\in X\), form a directed 2-factorization of \(\vec C_2\wr\overline K_m\).

### 3.1. The \(d\) Hamilton pairs

For \(i\in I\), equation (3) gives

\[
 \sigma_i\mu_i=C\rho_i^{-1}\rho_i t=Ct.
\]

Multiplying \(C\) on the right by \((a,b)\) joins the cycle containing \(b\) to the fixed point \(a\). Indeed, the predecessor of \(b\) in \(C\) now maps to \(a\), and \(a\) maps to \(b\); all other arrows in the long cycle remain unchanged. Thus \(Ct\) is an \(m\)-cycle, and every one of these \(d\) pairs is Hamilton.

### 3.2. The \(c\) truncated Hamilton pairs

Take \(i\in J\). Here \(\mu_i=\rho_i\), so \(\sigma_i\mu_i=C\). Since \(a\in I\), we have \(i\ne a\). By (2),

\[
 a^{\sigma_i}=a^{C\rho_i^{-1}}
             =a^{\rho_i^{-1}}=i\ne a,
 \qquad a^{\mu_i}\ne a.
\]

In particular both truncations exist. Set \(u=a^{\sigma_i}\) and \(v=a^{\mu_i}\). We have \(u^{\mu_i}=a^{C}=a\). Right-action conjugation of a transposition gives

\[
 \begin{aligned}
 (a,u)\mu_i
 &=\mu_i(a^{\mu_i},u^{\mu_i})\\
 &=\mu_i(v,a).
 \end{aligned}
\]

Therefore

\[
 \begin{aligned}
 \widehat{\sigma_i}\widehat{\mu_i}
 &=\sigma_i(a,u)\mu_i(a,v)\\
 &=\sigma_i\mu_i(v,a)(a,v)\\
 &=C.
 \end{aligned} \tag{4}
\]

By construction of \(C\), the truncated product has exactly two cycles, one fixed point \(a\) and one cycle on the other \(m-1\) points. These \(c\) pairs are truncated Hamilton pairs. They are not Hamilton pairs because their untruncated product is also \(C\). Together with the \(d=m-c\) Hamilton pairs in Section 3.1, they give the required \(c\)-twined 2-factorization. This proves Theorem 1.

Notice that the proof makes no parity assumption on \(m,c,d\). The role of the two lower bounds \(c,d\geq2\) is essential to this construction: the prescribed permutation \(\theta\) must move every row index. We make no extension of it to \(c=1\).

## 4. From twined factors to the wreath product

This step is established in [2, Lemma 3.9, Proposition 3.8 and Corollary 3.10]. We include a short explanation, to specify exactly why the constructions above yield the directed decompositions and why no restriction on the internal Hamilton cycles is needed.

First let \(n\geq2\) be even. Order the \(m\) pairs of Theorem 1 with the \(c\) truncated pairs first, and index them by \(j=0,\ldots,m-1\). Denote these reordered pairs by \((p_j,q_j)\). For the cyclic shift \(\pi_s\) on \(X\) given by \(x^{\pi_s}=x+s\bmod m\), extend the \(j\)-th pair to the \(n\)-tuple

\[
 (\underbrace{\pi_{j+1},\pi_{-j-1},\ldots,
              \pi_{j+1},\pi_{-j-1}}_{(n-2)\ \text{entries}},
              p_j,q_j).
\]

Each of the two shift collections is regular, and each adjacent product cancels. For \(j<c\), the shift \(\pi_{j+1}\) is nonidentity because \(1\leq j+1\leq c\leq m-2\). It and its inverse move \(a\), and for any permutation \(\eta\) moving \(a\) one has

\[
 \widehat{\eta}\widehat{\eta^{-1}}=\mathrm{id}.
\]

This follows by the same two-transposition cancellation as (4), now with product \(\mathrm{id}\). Thus any number of these inverse pairs also cancels after truncation. The \(m\) tuples give a \(c\)-twined 2-factorization on \(n\) layers, including the base \(n=2\).

Let \(H\) have a fixed directed Hamilton decomposition into \(c\) cycles \(Z_0,\ldots,Z_{c-1}\). In each fiber, choose a common base vertex of \(H\); its successors in these cycles are \(c\) distinct vertices, since the arcs are disjoint. For each fiber, label that vertex by \(a\), and label its successor in \(Z_j\) by the image of \(a\) under the incoming permutation of the \(j\)-th truncated tuple. This image is not \(a\), and the \(c\) incoming images are distinct by regularity. Complete the fiber labeling arbitrarily. The relabelings can be chosen independently, because all cross arcs between adjacent fibers are present.

For a truncated tuple \((\eta_0,\ldots,\eta_{n-1})\), take its cross-layer 2-factor together with \(Z_j\) in all fibers. In fiber \(r+1\), the arc from \(a\) to \(a^{\eta_r}\) is present in the chosen \(Z_j\). One Hamilton cycle uses the cross arc from \(a\) in fiber \(r\) to \(a^{\eta_r}\) in fiber \(r+1\), and then follows the spanning path along the internal cycle from that point to \(a\) in fiber \(r+1\). Repeating across all fibers visits every vertex once. The unused arcs, coming from the same 2-factor and internal cycles, form a second spanning 2-factor. To see that it is one cycle, consider the non-\(a\) vertices of each fiber. Where a cross arc would land on \(a\), its continuation uses the unused horizontal arc from \(a\) to \(a^{\eta_r}\) in that target fiber. Suppressing these inserted \(a\)-vertices gives exactly the action of \(\widehat{\eta_r}\) on the non-\(a\) vertices. The product of those truncated permutations is a single \((m-1)\)-cycle. Consequently the 2-factor on these vertices is a single directed \(n(m-1)\)-cycle, and inserting the \(n\) vertices \(a\) makes it a Hamilton cycle on all \(nm\) vertices.

Each truncated tuple uses its own internal cycle and its own cross-layer arcs. All other tuples are already Hamilton cycles. We have thus partitioned all arcs of \(\vec C_n\wr H\) into

\[
 2c+(m-c)=m+c
\]

Hamilton cycles. This is the twined-factor implication of [2, Corollary 3.10], with the proof mechanism of [2, Lemma 3.6 and Proposition 3.8] recalled above.

For general \(G\) of even order, apply the old outer-cycle reduction [2, Lemma 3.1], credited there to Ng [3]. Alternatively, if \(G\) has at least one Hamilton cycle in an arc decomposition, use the just-proved product for one of them together with \(H\), and the old decompositions of \(\vec C_n\wr\overline K_m\) ([2, Lemma 3.2]) for the other outer cycles. These subdigraphs partition the arcs of \(G\wr H\). If an edgeless digraph is included by allowing an empty Hamilton decomposition, the intended Hamilton-decomposable outer digraph in Theorem 2 is assumed to have a nonempty decomposition; as usual, we do not assert a decomposition of disjoint copies of \(H\). For odd \(n\), Ng's [3] theorem, as restated in [2, Theorem 1.2], applies. This proves Theorem 2 for Hamilton-decomposable outer digraphs with at least one cycle.

## 5. Exact finite regression checks and limits

The companion Python file implements the constructive bipartite matching proof with an augmenting-path routine, rather than searching for a list of pairs by brute force. On each finite test case it checks every row and column of both regular collections, the untruncated and truncated products, and the numbers of the two types. It also checks the extension to larger even \(n\), and builds explicit arc decompositions for sample inner digraphs with given arc-disjoint Hamilton cycles. These sample graphs include the odd-\(c\), even-\(m\) regime; the program checks spanning cycles and equality of the full arc sets. All these computations are finite regressions, not the proof of the universal theorem, which appears in Sections 3 and 4.

The new mathematical step is the choice of two symbol-position matchings in (1) and the switch in just one block, in conjunction with the inverse pairs in (3). Completing a regular bipartite graph by perfect matchings, ordinary Latin symbol switches, permutation truncation, and the implication of twined 2-factorizations to directed Hamilton decompositions are standard or prior ingredients; we do not claim them individually as new.

The scope comparison uses the published [2] statement, rather than the conflicting parity phrase in its abstract, and the older directed-cycle exceptions in [3,4]. Targeted searches for later twined-factor constructions, Latin square trades, and the directed wreath-product problem did not locate the construction for this middle range. This is a documented search result, not a claim of absolute priority. The note is an internally checked research result, not an external peer review or journal publication. No result here resolves the case \(\vec C_2\wr\vec C_m\) with even \(m\geq6\), proves the unrestricted historical conjecture, or addresses Cartesian or tensor products.

## References

[1] B. Alspach, J.-C. Bermond and D. Sotteau, *Decomposition into cycles I: Hamilton decompositions*, in *Cycles and Rays*, NATO Advanced Science Institutes Series C 301 (1990), 9–18, Workshop on Cycles and Rays, Montreal, 1987. Author-hosted scan, printed p. 16: <https://www-sop.inria.fr/members/Jean-Claude.Bermond/PUBLIS/ABS90.pdf>.

[2] A. Lacaze-Masmonteil, *Hamiltonian decompositions of the wreath product of hamiltonian decomposable digraphs*, Discrete Mathematics 349(6) (2026), article 115012. DOI: <https://doi.org/10.1016/j.disc.2026.115012>. Published full text: <https://www.sciencedirect.com/science/article/pii/S0012365X26000361>. Conjecture 1.1, Theorems 1.2–1.5, Definitions 3.3, 3.5, 3.7, Lemmas 3.1, 3.2, 3.6, 3.9, Proposition 3.8, Corollary 3.10, Proposition 4.1, Theorems 4.2 and 5.7. Author preprint: <https://arxiv.org/html/2412.13392v1>; the corrected \(|V(H)|\geq4\) condition is taken from the published version.

[3] L. Ng, *Hamiltonian decomposition of lexicographic products of digraphs*, Journal of Combinatorial Theory, Series B 73(2) (1998), 119–129. DOI: <https://doi.org/10.1006/jctb.1998.1816>. The odd-order theorem and cycle reduction are used in their explicit restatement in [2, Theorem 1.2 and Lemma 3.1].

[4] A. Lacaze-Masmonteil, *Decompositions of the wreath product of certain directed graphs into directed hamiltonian cycles*, arXiv:2410.02109v1, Theorems 1.5–1.6. <https://arxiv.org/html/2410.02109v1>. The complete symmetric and single-cycle cases are summarized in [2, Theorems 1.3–1.4].
