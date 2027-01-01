---
title: "Rank-four cyclic basis orders at half-integer density: transversal matroids and pair-obstruction criteria"
date: "2027-01-01"
---

**Scope.** Two sufficient classes for the rank-four case of the 1988 Kajitani--Ueno--Miyano cyclic ordering conjecture are established when the number of elements is two modulo four. The first is the entire transversal class. The second is a pair-obstruction criterion on the hyperplanes of an arbitrary uniformly dense rank-four matroid. This does not settle the entire rank-four case or the unrestricted conjecture.

This is AI-assisted mathematical research with independent internal checks, not external peer review or a claim of absolute priority.

# 1. Statement and context

A finite rank-\(r\) matroid \(M\) on \(E\), \(n=|E|\), is *uniformly dense* when

\[
r|X|\leq n\,r_M(X)\qquad(X\subseteq E). \tag{1}
\]

For positive rank, this condition excludes loops. A cyclic basis ordering is a cyclic permutation of \(E\) in which each window of \(r\) consecutive elements forms a basis. Necessity of (1) follows by counting occurrences of \(X\) in all \(n\) such windows: these occurrences total \(r|X|\), whereas each window meets \(X\) in at most \(r_M(X)\) elements.

The conjecture of Kajitani, Ueno and Miyano [1] concerns cyclic orderability with windows of independent elements; its basis-window case asserts that (1) is sufficient. See also van den Heuvel and Thomassé [2, Conjecture 1.3] and McGuinness [3, Conjecture 1.1] for exact restatements of the basis-window version.

We use a graph on the ground set of a rank-four matroid. Call a rank-three flat *thick* when it has at least four elements; let \(\mathcal H\) be the set of such flats. Define

\[
D(M)=\sum_{H\in\mathcal H}\left\lfloor\frac{|H|-1}{3}\right\rfloor. \tag{2}
\]

The **heavy-pair graph** \(Q(M)\) has vertex set \(E\), and joins distinct \(x,y\) if \(\{x,y\}\) is independent and lies in at least two distinct members of \(\mathcal H\).

**Theorem 1.** Let \(M\) be a uniformly dense rank-four matroid on \(n=4k+2\) elements (\(k\geq1\)). Each of the following is sufficient for a cyclic basis ordering of \(M\).

(i) \(M\) is a transversal matroid.

(ii) \(D(M)<n\).

(iii) \(Q(M)\) has no perfect matching.

Conditions (ii) and (iii) are intrinsic to the matroid and do not require a transversal presentation. They arise from a single obstruction analysis, and neither is asserted to be necessary. For the transversal class, the remaining cardinality residues are covered either by the existing coprime theorem [2] (odd \(n\)) or by the direct assignment argument in Section 2 (divisibility by four). Our new target is the half-integer-density case \(n=4k+2\), especially \(n\geq10\); the small cardinality cases are not claimed as new.

**Prior scope.** Van den Heuvel and Thomassé [2, Theorems 1.4 and 1.5] establish the coprime case and the more general weighted circular placement theorem. McGuinness [3, Theorem 1.3] proves the conjecture for all paving matroids, extending earlier sparse-paving results. Bérczi, Jánosik and Mátravölgyi [4, Theorem 4] prove the stronger prescribed contiguous-basis problem for split matroids whose ground set partitions into bases. Their Conjecture 2 is the uniformly dense ordering conjecture, whereas Conjectures 1 and 3 concern prescribed disjoint bases. The rank-at-most-five and regular-matroid results reported there for the two-basis problem do not prove the uniformly dense ordering conjecture for arbitrary ground-set sizes. The rank-three uniformly dense case is also reported proved in Fletcher's 2026 manuscript and formalization [5]; it is not a new case here. Previously established graphic and other special classes are not claimed as new. Our examples below introduce genuinely nonpaving matroids; the second is nontransversal and both examples are nonsplit.

A particularly relevant old obstruction is [4, Theorem 14 and Example 15], which recast the circular placement theorem in terms of equal-sized blocks of size \(\gcd(n,r)\) and exhibit five pairs in a rank-four sparse paving matroid that cannot be ordered internally to form a cyclic basis ordering. (In the original preprint of [4], these are Theorem 11 and Example 12.) We use the old pair partition, and explicitly retain this obstruction, rather than assume all such partitions can be oriented.

# 2. Transversal matroids: a two-copy construction

A transversal presentation uses a bipartite graph with elements on the left and tasks on the right; a set is independent precisely when it admits a matching into distinct tasks. It is a standard fact that a rank-\(r\) transversal matroid has a presentation with exactly \(r\) tasks [6, Lemma 2.1]. For completeness, the following matching argument gives the fact in the form needed here. A minimum vertex cover consists of a set \(X\) of elements and a set \(Y\) of tasks with \(|X|+|Y|=r\), by König's theorem. Fix a matching of size \(r\). Each matching edge meets the cover exactly once and every cover vertex is met, since the cover has size \(r\). Keep the tasks \(Y\) and add one private task for each \(x\in X\), adjacent only to that element. Any original partial matching can be converted by assigning its elements in \(X\) to their private tasks; all elements outside \(X\) have neighbors only in \(Y\). Conversely, each private task can be translated back to the distinct task outside \(Y\) paired with \(x\) in the fixed maximum matching. Matchability is preserved both ways.

Use tasks \(1,2,3,4\). Let \(m=2k+1\), so \(2n=4m\), and give every element two copies and each task \(m\) distinguishable slots. Each copy may occupy any slot of any task adjacent to its element. For a set of copies with element support \(S\), its cardinality is at most \(2|S|\); by (1) and the definition of the rank in a transversal matroid,

\[
2|S|\leq m\,r_M(S)\leq m\,|N(S)|. \tag{3}
\]

Here \(N(S)\) is the set of tasks adjacent to at least one element of \(S\); the final expression counts the neighboring slots. Hall's theorem gives a matching of all copies to slots, necessarily filling every slot.

An element whose two copies go to the same task is called a *single-type* element of that task. An element whose copies go to distinct tasks \(i,j\) is called a *two-type* element of type \(ij\). These names refer only to the chosen assignments; the underlying matroid elements are all distinct and each is used only once in the final order.

Choose a feasible assignment minimizing the number of two-type elements. Form a multigraph on the four tasks by placing one edge \(ij\) for each two-type element of type \(ij\). This multigraph is a forest: if it has a cycle (including a two-edge cycle of parallel edges), direct that cycle consistently and reassign both copies of each of its elements to the head task. Every task on the cycle still receives two copies from these cycle elements, formerly one from each incident edge. All reassigned copies use allowed tasks; they can be placed in distinct available slots at those tasks. The number of two-type elements strictly decreases, a contradiction.

For task \(i\), writing \(a_i\) for its number of single-type elements and \(d_i\) for its degree in the forest, the filled-slot equation is

\[
2a_i+d_i=m=2k+1. \tag{4}
\]

Every degree is odd. The only forests on four vertices all of whose degrees are odd are two disjoint edges or a three-edge star. We give explicit cyclic orderings in each case.

## 2.1. Two disjoint edges

Relabel the tasks so that the edges are \(12\) and \(34\). There are \(k\) single-type elements of each task and one two-type element for each of the two edge types. In one cyclic stream write the \(2k+1\) elements with types

\[
1,2,1,2,\ldots,1,2,12
\]

and in the second write

\[
3,4,3,4,\ldots,3,4,34.
\]

Interleave these two streams alternately around a circle. Each window of four consecutive elements contains two cyclically consecutive elements of each stream. Every such two-element segment of the first stream can be matched to tasks 1 and 2, and every segment of the second to tasks 3 and 4. This includes segments involving the two-type elements at the wraparound. Hence the entire four-element window is independent and is a basis.

## 2.2. A star

Relabel the center as task 1. There is one two-type element of each of types \(12,13,14\), there are \(k-1\) single-type elements at task 1, and \(k\) at each of tasks 2, 3 and 4. Use the following cyclic word of types:

\[
(2,3,4)\,(1,2,3,4)^{k-1}\,(12,13,14). \tag{5}
\]

Choose a different element for each occurrence of a type. Every four-element window wholly inside the ordinary repeated pattern matches to the four tasks, one to each. The six windows meeting the two-type block, listed in cyclic succession (possibly with the first three ordinary entries belonging to the initial \(2,3,4\) when \(k=1\)), admit the following matchings:

| Types of the four elements | Distinct tasks in the same order |
|---|---|
| \(2,3,4,12\) | \(2,3,4,1\) |
| \(3,4,12,13\) | \(3,4,2,1\) |
| \(4,12,13,14\) | \(4,2,3,1\) |
| \(12,13,14,2\) | \(1,3,4,2\) |
| \(13,14,2,3\) | \(1,4,2,3\) |
| \(14,2,3,4\) | \(1,2,3,4\) |

When \(k=1\), these are exactly all six cyclic windows; for \(k>1\) the other windows are all-ordinary. This completes the proof of (i).

For comparison, if \(n=4k\), use only one copy of each element and \(k\) slots per task: the same Hall argument gives an assignment with \(k\) elements at each task, and the repetition of the types \(1,2,3,4\) is a cyclic basis ordering. For odd \(n\), the result is already contained in [2]. This gives the full rank-four transversal statement by combining elementary and old cases with the half-integer case just proved, not a result for every rank-four matroid.

# 3. Pair partitions and a rank-two obstruction

We now prove (ii) and (iii) for arbitrary matroids. Use the equal-block version of the van den Heuvel--Thomassé theorem, as stated in [4, Theorem 14]. By (1) and \(\gcd(n,4)=2\), there is a partition of \(E\) into \(m=n/2=2k+1\) cyclically indexed pairs \(P_0,\ldots,P_{m-1}\) such that

\[
P_i\cup P_{i+1}\text{ is a basis for every }i\pmod m. \tag{6}
\]

All these pairs are independent. We seek a choice of the first and second element within each pair. When the pairs in their given cyclic order are concatenated, the four-windows beginning at the first member of a pair are already bases by (6). The remaining window across a center \(P_i\) contains the second member of \(P_{i-1}\), all of \(P_i\), and the first member of \(P_{i+1}\).

**Local constraint.** In the rank-two contraction \(M/P_i\), the pairs \(P_{i-1}\) and \(P_{i+1}\) are both bases, by (6). Thus two nonloop members selected from these respective pairs fail to form a basis exactly when they are parallel in the contraction. No element of either pair can be parallel to both elements of the other pair, for that other pair is a basis. Precisely the choices of the second member of \(P_{i-1}\) and the first member of \(P_{i+1}\) that are forbidden therefore form a partial matching between the two choices on either side.

Fix arbitrary labels on each pair so that its orientation is an element of \(\{0,1\}\). The above constraint becomes a relation between the two orientation variables of \(P_{i-1}\) and \(P_{i+1}\). Its forbidden entries in the \(2\)-by-\(2\) table form a partial matching, of size zero, one, or two. In particular the allowed relation always contains a bijection from the two states on one side to the two on the other: the complement of a partial matching contains a perfect matching.

Call a center *rigid* if it has two forbidden entries. The constraint graph has an edge between \(i-1\) and \(i+1\) for each center \(i\); it is the step-two cycle on the \(m\) indices. Because \(m\) is odd and \(m\geq3\), this graph is a single cycle. (For \(m=3\) it is a triangle.)

**Lemma 2.** If at least one center is not rigid, the given pair partition admits orientations making a cyclic basis ordering.

**Proof.** Remove the edge for that center from the constraint cycle. On each edge of the resulting path, restrict the relation to an arbitrary allowed bijection. Propagating either value of the first variable along the path produces two assignments, whose endpoint pairs are distinct and differ at both ends. The removed edge has at most one forbidden entry, so at least one of these two assignments satisfies it. All constraints now hold. \(\square\)

If all centers are rigid, orientation may still be possible, but the composition of the bijections around the cycle need not fix a state. Example 15 of [4] has exactly this obstruction. The rest of the argument uses sufficient conditions making it impossible for all the centers of the old partition to be rigid.

## 3.1. Two distinct hyperplanes at a rigid center

Suppose \(i\) is rigid. The two parallel classes in \(M/P_i\) occupied by \(P_{i-1}\) coincide with the two occupied by \(P_{i+1}\), with one element of each neighboring pair in each class. Lifting a class to \(M\) gives the rank-three flat

\[
H=\operatorname{cl}_M(P_i\cup\{x\})
\]

where \(x\) is one of the two members of \(P_{i-1}\) (and the corresponding member of \(P_{i+1}\) belongs to \(H\)). The two rank-three flats associated with the distinct classes are distinct. Each contains the two center elements and one element from each neighboring pair, and hence is thick. Neither can contain both elements of either neighboring pair, because (6) would then put a basis into a proper flat.

Consequently each rigid \(P_i\) is an edge of \(Q(M)\). If all \(m\) centers are rigid, the \(m\) disjoint pairs make a perfect matching of \(Q(M)\). The contrapositive and Lemma 2 prove (iii).

## 3.2. A hyperplane count

For every \(H\in\mathcal H\), let \(I_H\) be the set of centers \(i\) at which \(H\) is one of the two lifted rank-three flats of a rigid transition. No two adjacent indices belong to \(I_H\), since their pairs together are a basis. Each index in \(I_H\) contributes two elements of \(H\), and each of its neighboring indices has at least one element of \(H\).

For a nonempty independent set \(I\) of indices of the odd cycle of length \(m\), its open neighbor set is \(N(I)=(I+1)\cup(I-1)\), disjoint from \(I\). Both shifted sets have cardinality \(|I|\), so \(|N(I)|\geq|I|\). Equality would force \(I+1=I-1\) and \(I+2=I\). Since step two generates the odd cyclic group, a nonempty \(I\) would then be the entire cycle, contrary to independence. We conclude that

\[
|N(I)|\geq |I|+1 \quad(I\ne\emptyset). \tag{7}
\]

The pairs form a partition, so all elements counted from distinct indices are distinct. For \(I_H\ne\emptyset\), this gives

\[
|H|\geq 2|I_H|+|N(I_H)|\geq3|I_H|+1.
\]

The consequence \(|I_H|\leq\lfloor(|H|-1)/3\rfloor\) also holds when \(I_H=\emptyset\). If all centers are rigid, each contributes exactly two incidences with distinct thick hyperplanes. Summing yields

\[
n=2m=\sum_{H\in\mathcal H}|I_H|
\leq \sum_{H\in\mathcal H}\left\lfloor\frac{|H|-1}{3}\right\rfloor=D(M). \tag{8}
\]

Thus \(D(M)<n\) ensures that some center is not rigid, and Lemma 2 applies. This proves (ii) and completes the proof of Theorem 1. \(\square\)

# 4. Infinite examples

We exhibit a simple transversal family and a nontransversal family. Neither is paving or split. In particular, the result for the heavy-pair graph is not merely a corollary of the result for transversal matroids.

## 4.1. A simple transversal family

For every \(n=4k+2\geq10\), take the following four-task presentation. The five distinguished elements are \(e,a,b,c,d\), with allowed tasks

\[
\begin{array}{c|ccccc}
\text{element}&e&a&b&c&d\\
\hline
\text{tasks}&\{1\}&\{1,2\}&\{1,2\}&\{1,3\}&\{1,3\}.
\end{array}
\]

Each of the remaining \(n-5\) distinct elements has all four tasks available. The distinguished five form a rank-three restriction; its two size-three dependent triples are \(L_1=\{e,a,b\}\) and \(L_2=\{e,c,d\}\). All pairs are independent, so the full matroid is simple. Any independent set of distinguished elements can take any additional all-task elements until the total size is four. Consequently the rank on a set \(S\) is the minimum of four and the sum of its distinguished-element rank and its number of all-task elements.

The largest sets of ranks one, two and three have cardinalities \(1,3,5\), respectively. For rank one or two this follows from the two dependent triples and the availability of all tasks to the remaining elements; for rank three, the five distinguished elements give size five, and a set containing one, two or three all-task elements has at most four, three or three elements respectively at rank three. Thus (1) holds for \(n\geq10\).

The matroid is connected. After one all-task element is added, any further all-task element together with any basis of the preceding matroid forms a five-element circuit: adding it to a proper independent subset of the basis gives an independent set. Every old element belongs to some basis, so this circuit property puts them all in a single component with the new element. Additional all-task elements preserve connectivity.

The restriction to either rank-two flat \(L_1\) or \(L_2\) is \(U_{2,3}\). The contraction by \(L_1\) is loopless of rank two, with \(c,d\) parallel and with at least two separate additional parallel classes from the all-task elements. Hence it is connected and nonuniform (a rank-two loopless matroid is connected when it has at least three parallel classes). The standard flacet criterion [7, Proposition 1(ii) and Lemma 6] makes \(L_1\) a split flacet of this connected matroid. By [7, Theorem 11], a connected split matroid has uniform restriction and contraction at every split flacet; here the contraction is not uniform. So this is not a split matroid. It is also not paving because it has three-element circuits at rank four. Theorem 1(i) applies.

## 4.2. A nontransversal free-extension family

Let \(N\) be the rank-four direct sum of the Fano matroid \(F_7\), with one element replaced by a parallel pair, and a coloop. The seed has nine elements; it has one nonsingleton parallel class \(P\) of size two, and maximum set sizes \(2,4,8\) at ranks one, two, three, respectively. For \(n=4k+2\geq22\), add a set \(G\) of \(n-9\) new elements by taking the rank-four truncation of \(N\) direct-summed with the free matroid on \(G\). This is equivalently repeated free extension in rank four. In particular the rank function of the resulting matroid \(M\) is

\[
r_M(S)=\min\{4,\ r_N(S\cap E(N))+|S\cap G|\}. \tag{9}
\]

The standard direct sum and truncation operations define a matroid with precisely this rank formula. For sets of rank less than four, (9) shows that the maximum sizes at ranks one, two and three remain \(2,4,8\), respectively. Thus (1) holds when \(n\geq22\). Every seed basis together with any new element is a five-element circuit, by (9), giving connectivity by the same component argument as above.

We claim that no pair of distinct elements of \(G\) belongs to two different thick rank-three flats. For a rank-three flat that contains two new elements, (9) leaves only the following possibilities. It contains three new elements and no seed elements, in which case it has size three. Or it contains exactly two new elements and a seed set of rank at most one. If such a flat is thick, that seed set contains at least two elements and must be \(P\), the unique nonsingleton parallel class. The rank-three flat is then precisely the union of these two new elements with \(P\). Hence at most one thick rank-three flat can contain this specified pair. The set \(G\) is independent in the graph \(Q(M)\) (not an assertion of matroid independence). Since \(|G|=n-9>n/2\), a matching covering every vertex of \(Q(M)\) is impossible. Theorem 1(iii) therefore applies to every member of the family.

The matroid is nontransversal: its restriction to the original seven Fano points is \(F_7\), which is not a transversal matroid. For example, apply the standard transversal-matroid inequality [6, Theorem 1.1] to the three Fano lines through a point: their common intersection has rank one, the ranks of the three lines are two and of each union of two or of all three are three, making the alternating union-rank sum \(6-9+3=0\). This violates the inequality. Restrictions of transversal matroids remain transversal [6, Lemma 2.2].

This example is again nonpaving (it has a parallel pair) and nonsplit. The eight-element rank-three flat \(F\) formed by the Fano points and the parallel duplicate has connected, nonuniform restriction; its contraction is loopless rank one, hence connected, because (9) makes \(F\) a flat. Since \(M\) is connected, \(F\) is a split flacet by [7, Proposition 1(ii), Lemma 6], whose restriction is nonuniform, contrary to the necessary condition in [7, Theorem 11] for a connected split matroid.

# 5. Verification, priority, and limits

The accompanying Python verifier is standalone and uses only exact combinatorial and integer operations. It checks all partial-matching constraint cycles at a few odd lengths, including the consistency of the all-rigid parity condition; the neighbor expansion (7) for finite odd cycles; the two-type word constructions at several sizes; the thick-flat and density facts for finite examples from Section 4; and the old five-pair obstruction of [4, Example 15]. The old example is included only as a regression against accidentally assuming every pair partition is orientable. No finite check is used in place of the proof for unbounded cardinality.

A bounded normal GitHub-first and scholarly search identified the existing rank-three and laminar prescribed-base-block results and the old pair obstruction, not a matching result for the above rank-four half-integer cases. One relevant GitHub result was the 8 October 2026 *Cyclic orderings of laminar matroids with prescribed basis intervals* manuscript (KnowledgeSense/math, fixed commit b95a52a54597e8b01c1a28486f2a9b29a3a54c58), whose principal hypothesis is a partition into full bases, hence divisibility by the rank. The rank-three result [5] likewise does not cover rank four. This bounded search is not an absolute-priority certificate. The prescribed-base-block and laminar cases are related, not claims of the results in this note. The full rank-four conjecture, the general higher-rank conjecture, and the repair of arbitrary rigid nonorientable pair partitions remain unproved here.

# References

[1] Y. Kajitani, S. Ueno and H. Miyano, *Ordering of the elements of a matroid such that its consecutive w elements are independent*, Discrete Mathematics 72 (1988), 187--194. DOI: <https://doi.org/10.1016/0012-365X(88)90209-9>.

[2] J. van den Heuvel and S. Thomassé, *Cyclic orderings and cyclic arboricity of matroids*, Journal of Combinatorial Theory, Series B 102 (2012), 638--646. DOI: <https://doi.org/10.1016/j.jctb.2011.08.004>; author version <https://arxiv.org/pdf/0912.2929v3>, Conjecture 1.3 and Theorems 1.4--1.5.

[3] S. McGuinness, *Cyclic Orderings of Paving Matroids*, Electronic Journal of Combinatorics 31(4) (2024), P4.9, Conjecture 1.1 and Theorem 1.3. <https://arxiv.org/html/2308.12239v1>.

[4] K. Bérczi, Á. Jánosik and B. Mátravölgyi, *Cyclic Ordering of Split Matroids*, Electronic Journal of Combinatorics 33(1) (2026), P1.20. DOI: <https://doi.org/10.37236/13537>; published PDF <https://www.combinatorics.org/ojs/index.php/eljc/article/download/v33i1p20/pdf/>, Conjectures 1--3, Theorems 4 and 14, Example 15. Preprint: <https://arxiv.org/abs/2411.01061>.

[5] A. Fletcher, *Cyclic basis orderings of uniformly dense rank-three matroids*, version 2, September 2026, DOI: <https://doi.org/10.5281/zenodo.22698709>. Accompanying public formalization: <https://github.com/afletcher22/Rank3KUM>. Cited as a reported rank-three resolution, not a result independently formalized by us.

[6] J. E. Bonin, J. P. S. Kung and A. de Mier, *Characterizations of Transversal and Fundamental Transversal Matroids*, Electronic Journal of Combinatorics 18(1) (2011), P106. DOI: <https://doi.org/10.37236/593>; published PDF <https://www.combinatorics.org/ojs/index.php/eljc/article/download/v18i1p106/pdf/>, Theorem 1.1, Lemmas 2.1--2.2.

[7] M. Joswig and B. Schröter, *Matroids from hypersimplex splits*, Journal of Combinatorial Theory, Series A 151 (2017), 254--284. DOI: <https://doi.org/10.1016/j.jcta.2017.05.001>; author version <https://arxiv.org/pdf/1607.06291v3>, Proposition 1, Lemma 6 and Theorem 11.
