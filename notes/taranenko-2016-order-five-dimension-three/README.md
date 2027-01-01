---
title: "Positive permanents of three-dimensional polystochastic arrays of order five"
date: "2 January 2027"
---

## Abstract

We prove that every nonnegative real $5\times5\times5$ array whose entries sum to one on every axis-parallel line has a positive permanent. This establishes the order-five, dimension-three case of Taranenko's odd-order positivity conjecture for all real entries, beyond the previously solved binary case. The proof is computer-assisted: the Birkhoff theorem, an overlap minimization, and elementary support constraints reduce a hypothetical counterexample to a finite search on five permutations of five letters. An exact integer-only certificate eliminates all the remaining supports. The provided offline program generates the finite cases itself, with no floating-point feasibility judgments or external datasets. Higher-dimensional order-five arrays are not covered.

## 1. Statement and context

A $d$-dimensional array of order $n$ is a collection of entries indexed by $[n]^d$, where we use $[n]=\{0,\ldots,n-1\}$. It is called polystochastic if all entries are nonnegative and the sum along every line obtained by varying exactly one coordinate is one. Its permanent is the sum, over all diagonals of length $n$, of the products of their entries. Here a diagonal is a set of $n$ positions in which each of the $d$ coordinates takes every value exactly once.

In her 2016 survey [1, Section 5.2, Conjectures 2 and 3], Anna A. Taranenko posed positivity conjectures for respectively even dimension and odd order. In the unified formulation of Perezhogin, Potapov, Taranenko and Vladimirov [2, Conjecture 2], for every polystochastic array of odd order $n$ or even dimension $d$ (with $d\geq2$), its permanent should be positive. The statement is also given in [3, Conjecture 1]. The order here is the common size of every coordinate, not the number of coordinates.

The ordinary doubly stochastic case $d=2$ is classical. Orders up to four in the conjectured parity range are known [1,2]; the complete zero-permanent classification at order four is [2]. The binary order-five case is also prior: Perezhogin, Potapov and Vladimirov [4, Theorem 2] prove existence of transversals in Latin hypercubes of order five, equivalently positivity for the corresponding multidimensional polystochastic $(0,1)$ arrays (with the known small-dimensional cases). Taranenko's later work [3] enumerates the vertices of the polystochastic polytopes for three-dimensional order four and four-dimensional order three, rather than order-five three-dimensional arrays. Her preprint [5] gives the extrema at order three and exact identities for partial diagonals of lengths two and three in arbitrary order. Those results do not give the present positivity statement at order five.

**Theorem.** Every polystochastic real array $A=(a_{ijk})_{i,j,k\in[5]}$ has a positive permanent. Explicitly, there exist permutations $p,q$ of $[5]$ such that
$$
\prod_{i=0}^{4} a_{i,p(i),q(i)}>0.
$$

Thus the odd-order conjecture at $(n,d)=(5,3)$ is established for arbitrary nonnegative real entries. This statement is about positivity, not the minimum positive value or the uniform-minimum inequality. It does not assume that the array is a convex combination of binary three-dimensional polystochastic arrays.

The proof uses exact finite computation as an essential step, specified in Sections 4--7 and supplied in its entirety in `verify.py`. The reduction to that finite computation is mathematical and holds without discretization of the real entries.

## 2. Optimal collections of slice permutations

Write $I=[5]$ and $S_5$ for the permutations of $I$. For a nonnegative polystochastic array $A$ as in the theorem, the plane
$$
A_i=(a_{ijk})_{j,k\in I}
$$
obtained by fixing its first coordinate is a doubly stochastic $5\times5$ matrix. So are all the other two-dimensional coordinate planes. Call a permutation of a plane *supported* if all its five entries are positive in the corresponding plane. The Birkhoff theorem gives a decomposition of each plane into a convex combination of permutation matrices. In particular, there exists a supported permutation, and each positive entry of the plane lies in at least one supported permutation: the entry must occur in a positive-coefficient term of the decomposition.

Suppose for contradiction that $A$ has no positive length-five diagonal. Let $P=(p_0,p_1,p_2,p_3,p_4)$ be a collection of supported permutations, one in each plane $A_i$. A cell of this collection is a position $(i,j,p_i(j))$. In the two-dimensional index set $I^2$ define
$$
E(p)=\{(j,p(j)):j\in I\},\qquad
m_{jk}=|\{i:p_i(j)=k\}|.
$$
The overlap cost of the collection, which counts pairwise repetitions of column-symbol pairs between planes, is
$$
C(P)=\sum_{j,k\in I}\binom{m_{jk}}{2}
=\sum_{0\leq i<i'<5}|E(p_i)\cap E(p_{i'})|.
$$
Choose $P$ to minimize $C$ among all collections of supported permutations of $A$. The minimization is over a nonempty finite set.

**Lemma 1.** Such a minimum-cost collection satisfies $C(P)\leq9$.

*Proof.* Independently sample a permutation in each plane $A_i$ according to a Birkhoff decomposition of that plane. The probability of a sampled permutation using $(j,k)$ is $a_{ijk}$, and the samples from distinct planes are independent. Hence
$$
\begin{aligned}
\mathbb E C
  &=\sum_{j,k}\sum_{i<i'}a_{ijk}a_{i'jk}\\
  &=\frac12\sum_{j,k}\left(\left(\sum_i a_{ijk}\right)^2-\sum_i a_{ijk}^2\right)\\
  &=\frac12\left(25-\sum_{i,j,k}a_{ijk}^2\right).
\end{aligned}
$$
For each of the 25 first-coordinate lines, its five entries have squared sum at least $1/5$ by Cauchy--Schwarz, with equality precisely in the uniform line. Thus $\sum a_{ijk}^2\geq5$, and equality occurs only for the entirely uniform array. That uniform array has positive diagonals and cannot be our counterexample. Therefore $\mathbb E C<10$, and some collection has integral cost at most nine. The minimum-cost collection has cost at most nine as claimed. $\square$

All the chosen cells of a minimum-cost collection are positive in $A$. In what follows these cells form a mandatory subset of the unknown support of $A$. We do not need to know their positive magnitudes.

## 3. Forbidden completions and a support upper bound

For an ordered collection $Q=(q_0,q_1,q_2,q_3)$ of four permutations, define its completion set $F(Q)\subseteq I^2$ as follows. For every choice of distinct column indices $j_0,j_1,j_2,j_3\in I$ for which $q_0(j_0),\ldots,q_3(j_3)$ are also distinct, include the pair $(u,v)$ specified by
$$
\{u\}=I\setminus\{j_0,j_1,j_2,j_3\},
\qquad
\{v\}=I\setminus\{q_0(j_0),\ldots,q_3(j_3)\}.
$$
In other words, the four permutations give a four-entry diagonal in their four distinct planes, and $(u,v)$ specifies the unique column-symbol pair needed in the fifth plane. The order of the four permutations is immaterial for this set. It can be computed by enumerating the injective assignments of four column indices, then retaining those assignments with four distinct symbol indices.

Write $P_{-i}$ for the collection after deleting $p_i$. If a cell $(i,u,v)$ with $(u,v)\in F(P_{-i})$ were in the support of $A$, it would complete a positive length-five diagonal together with four cells of the chosen collection. Therefore such cells are forbidden in the support of the counterexample.

There is a further necessary restriction from the optimal cost. Put
$$
c_i(P)=\sum_{r\ne i}|E(p_i)\cap E(p_r)|,
$$
and define the permitted replacement permutations in the $i$-th plane by
$$
\begin{aligned}
\mathcal Q_i(P)=\{\,q\in S_5:\ &E(q)\cap F(P_{-i})=\varnothing,\\
&\sum_{r\ne i}|E(q)\cap E(p_r)|\geq c_i(P)\,\}.
\end{aligned}
$$
Every permutation supported by $A_i$ is in $\mathcal Q_i(P)$. Indeed, it cannot use a forbidden completion, and replacing only $p_i$ by that supported permutation cannot reduce the minimum total overlap cost. Terms in the overlap cost which do not involve plane $i$ stay unchanged.

Since every positive cell of $A_i$ belongs to some supported permutation, the support of $A$ must lie between the two explicit masks
$$
L(P)=\{(i,j,p_i(j)):i,j\in I\},
$$
$$
U(P)=\{(i,j,k):i\in I,\ (j,k)\in\bigcup_{q\in\mathcal Q_i(P)}E(q)\}.
$$
The lower mask $L(P)$ has 25 cells and is contained in the actual support. The upper mask $U(P)$ contains the actual support. A necessary condition is that for every pair $(j,k)$ some $(i,j,k)$ belongs to $U(P)$, because each first-coordinate line sums to one. The verifier immediately rejects any collection failing that condition.

Nothing in this reasoning requires the entire three-dimensional array to admit a permutation-matrix decomposition. The Birkhoff theorem is invoked only for ordinary two-dimensional planes.

## 4. Finite exhaustive set of normalized collections

We explain why the initial search is complete. First-coordinate relabelling permutes the five chosen planes; independent relabellings of $j$ and $k$ transform the permutations in every plane in the same way. These relabellings are symmetries of the polystochastic conditions, existence of positive diagonals, and the cost $C$. Interchanging $j$ and $k$ replaces each plane permutation by its inverse, also preserving those properties.

Take one chosen permutation, relabel its plane as plane zero, and relabel symbols via its inverse. We now have $p_0=\operatorname{id}$. Simultaneously relabelling the two remaining index sets by $h\in S_5$ conjugates all five permutations by $h$, leaving the identity unchanged. We can consequently arrange that $p_1$ is a fixed representative of one of the seven cycle types in $S_5$ (repetitions of the identity are allowed). Permuting the other three planes makes $p_2,p_3,p_4$ nondecreasing in lexicographic order. This yields the exhaustive seed domain
$$
p_0=\operatorname{id},\qquad
p_1\in\mathcal R,\qquad
p_2\leq_{\mathrm{lex}}p_3\leq_{\mathrm{lex}}p_4,
$$
where $\mathcal R$ is the set of lexicographically first permutations of each cycle type. There are 120 permutations of $I$, generated by Python's standard library in lexicographic order. Numbering from zero, the seven representatives have indices
$$
(0,1,3,7,9,27,33).
$$

If there is a complete length-five diagonal among the chosen cells, the collection cannot occur in our counterexample. Equivalently $E(p_4)$ must be disjoint from $F((p_0,p_1,p_2,p_3))$. The enumeration retains precisely the normalized seeds satisfying this disjointness and $C(P)\leq9$. Since the summands of $C$ are nonnegative, rejecting a first-four collection with cost already greater than nine is also safe.

For efficiency we discard equivalent seeds. For a tuple $T$ of permutation indices, the actual orbit operation in the verifier considers both $T$ and the tuple of their inverses. For either choice it takes every distinct entry $r$ occurring in the tuple, normalizes by replacing each permutation $p$ by $r^{-1}\circ p$, then simultaneously conjugates every entry by each $h\in S_5$. The entries of the resulting tuple are sorted, corresponding to a relabelling of the first-coordinate planes. Every generated tuple is genuinely equivalent to the input by the symmetries just described. Thus we may mark the generated tuples as examined, and study only their lexicographically least representative. A subsequent normalized seed whose sorted tuple has been marked is equivalent to a previously retained representative. No assumption about inequivalent unmarked collections is used to discard them.

The program generates all raw and canonical seeds directly, without an external catalogue. Here are the exact counts of the raw seeds that pass the overlap and no-diagonal tests.

| Index of $p_1$ | Retained raw seeds |
|:---|---:|
| 0 | 3984 |
| 1 | 940 |
| 3 | 1194 |
| 7 | 1728 |
| 9 | 1708 |
| 27 | 2828 |
| 33 | 3267 |
| Total | 15649 |

There are 101 retained canonical representatives. The initial upper mask test from Section 3 eliminates 57 of them; the remaining 44 proceed to the exact propagation rule below.

## 5. Propagating ordinary plane support constraints

Let $S$ be the hypothetical support of the counterexample and fix the mandatory lower mask $L=L(P)$. At every stage of the search the current upper mask $V$ satisfies $L\subseteq V$, and represents all potential target supports with
$$
L\subseteq S\subseteq V.
$$

For each of the 15 two-dimensional coordinate planes $G$ (three choices of fixed coordinate and five values), let $\mathcal M_G$ be its family of 120 permutation masks. Given an upper mask $V$, form
$$
W_G(V)=\bigcup_{\substack{M\in\mathcal M_G\\M\subseteq V}}M.
$$
By the two-dimensional Birkhoff theorem, every target support in this plane must be contained in $W_G(V)$. We replace
$$
V\longleftarrow (V\setminus G)\cup W_G(V).
$$
If $W_G(V)$ is empty, no target plane is doubly stochastic. If this replacement loses any mandatory cell of $L\cap G$, no target support with the selected collection can exist. Such instances can be rejected. Otherwise we visit all the planes and repeat until no cell is removed. Each strict change deletes cells from a finite mask, so the rule terminates. It never removes a positive cell from an admissible target support, by the fact proved in Section 2 that every such cell belongs to some supported permutation of its plane.

Applying this propagation rule to the 44 upper masks eliminates 43. Precisely one survives. Its lexicographic permutation tuple is
$$
(0,0,33,64,90),
$$
whose five permutations are the shifts on the cyclic group $\mathbb Z/5\mathbb Z$ of amounts $0,0,1,2,3$, in the displayed order. Its overlap cost is five. There are 100 allowed cells after propagation, of which 25 are mandatory. The proof does not assume that the actual support of a counterexample would itself be cyclic or invariant under shifts: this description concerns only the remaining seed.

For this last upper mask, the following exhaustive branching step eliminates all admissible supports.

## 6. Exact diagonal-deletion branching

There are $(5!)^2=14400$ different length-five diagonals of the whole array: choosing two permutations $p,q\in S_5$ yields the diagonal
$$
D_{p,q}=\{(i,p(i),q(i)):i\in I\}.
$$
All these diagonals are enumerated in lexicographic order of the pair $(p,q)$. For the fixed lower mask, stably sort this list by the number of its cells outside $L$, with the original ordering breaking ties.

At a search node with current upper mask $V$, perform the propagation in Section 5. If it rejects, this node is excluded. If the resulting mask was already examined during the search for this fixed lower mask, it can be skipped. Otherwise mark it and look for the first diagonal $D$ in the sorted list which is entirely contained in $V$.

If such a diagonal exists, any target support must omit at least one of its cells: otherwise the permanent of the target array would be positive. No mandatory cell may be omitted. Therefore all target supports compatible with this node are covered by the children
$$
V\setminus\{b\},\qquad b\in D\setminus L .
$$
If $D\subseteq L$, this node is impossible. Otherwise recurse over all the listed cells in a fixed order. Each child is a strict subset of its current upper mask, so the finite recursive search terminates. If the propagated mask contains no full diagonal at all, this would instead be an unresolved possible support; the algorithm must report that case as a failure to prove the desired exclusion, not as a rejection.

The memoization uses the exact propagated upper mask as its key; the mandatory lower mask is fixed throughout one search. Since each descent strictly deletes at least one cell, an active ancestor cannot have the same upper mask. In this sequential depth-first search, a repeated mask has therefore already been completely handled elsewhere, or the algorithm would already have terminated on detecting an unresolved support. Skipping repeats is logically sound. Starting from an upper mask that contains all target supports and applying these complete branching lists cannot lose any possible counterexample.

The actual finite computation gives the following result for the single seed surviving Section 5.

| Quantity | Exact value |
|:---|---:|
| Recursive calls (including initial call) | 20129 |
| Calls rejected by plane propagation | 8528 |
| Repeated propagated masks | 1537 |
| Distinct propagated masks examined | 10064 |
| Nodes with a mandatory full diagonal | 0 |
| Unresolved nodes with no contained diagonal | 0 |

The three numbers partitioning the calls satisfy $8528+1537+10064=20129$. All branches are excluded, and no unresolved diagonal-free support is reached. Thus the last starting upper mask contains no admissible target support. All other canonical representatives were already excluded.

By the exhaustive normalization and minimum-cost reduction, a polystochastic counterexample would have given some canonical seed and a support that survives these exclusions. It cannot exist. This proves the theorem. $\square$

## 7. Reproducing the finite certificate

The computation in the proof is essential; this is not a theorem established only by examples or a claim of a purely symbolic proof. The accompanying complete program `verify.py` uses only integer arithmetic, integer bit masks, the Python standard library, elementary finite loops, and depth-first branching. It has no numerical solver, rounding threshold, machine-learning classifier, externally supplied list, or required positive lower bound on the nonzero entries of a counterexample.

The bit convention is that the pair $(j,k)$ has index $5j+k$ and the triple $(i,j,k)$ has index $25i+5j+k$. A set is represented by the nonnegative integer with ones at these positions. The implementation uses composition, inversion and conjugation tables derived directly from the 120 permutations; the composition $a\circ b$ is the function $j\mapsto a(b(j))$. The seven representatives are computed by cycle type. The length-four completion set is computed by explicitly testing both distinctness conditions of its defining assignments; all 120 permutations of each of the 15 planes are constructed directly; and all 14400 full diagonals are constructed directly. A failed assertion or an unresolved mask is not a proof of the theorem. The assertions include the exact counts given above.

Run the program with ordinary Python 3, for example:

```
python3 -B verify.py
```

The file `verification.txt` is its actual deterministic output. The computation establishes the exact exclusion within the proven support search; it is not an enumeration of all vertices of the three-dimensional polystochastic polytope. In particular no result about its fractional vertices or a general stochastic-array decomposition is assumed.

## 8. Prior scope and limitations

The classical Birkhoff theorem, the multidimensional permanent definition, and the positivity conjecture are not new, and the order-five binary result of [4] is explicitly credited. The finite search addresses arbitrary real fractional entries in three dimensions, not all higher dimensions even at order five. A bounded public-code priority query and targeted current academic searches did not identify an identical previously settled general fractional order-five, dimension-three assertion. Relevant earlier or recent public claims include Emma Vine's diffuse-mass result [6], which is for fixed dimension and sufficiently large order, and the public order-four maximum studies [7]. These are distinct from positivity for all arrays of order five. The separate uniform-minimum assertion, recently treated in [8], is an extremal comparison and not the positivity question. The checked public formalization [9] defines the conjecture and supplies base cases, without claiming the present case.

The conclusion here is limited to $(n,d)=(5,3)$. We do not claim an exact minimum, existence for all $d$, any new binary hypercube result, absolute priority, formal proof-assistant verification, or external peer review.

## References

[1] A. A. Taranenko, Permanents of multidimensional matrices: properties and applications, *Diskretn. Anal. Issled. Oper.* **23**(4) (2016), 35--101, Section 5.2, p. 70, Conjectures 2--3 (Russian original); English translation, *J. Appl. Ind. Math.* **10**(4) (2016), 567--604. [Original journal record, DOI 10.17377/daio.2016.23.517](https://doi.org/10.17377/daio.2016.23.517); [English DOI 10.1134/S1990478916040141](https://doi.org/10.1134/S1990478916040141). The original conjectures were also explicitly restated in the later author publications [2,3].

[2] A. L. Perezhogin, V. N. Potapov, A. A. Taranenko and S. Yu. Vladimirov, Characterization of polystochastic matrices of order 4 with zero permanent, *J. Combin. Theory Ser. A* **215** (2025), 106060, Conjecture 2 and order-four theorem. [DOI 10.1016/j.jcta.2025.106060](https://doi.org/10.1016/j.jcta.2025.106060); [author version arXiv:2410.09546v1](https://arxiv.org/abs/2410.09546v1).

[3] A. A. Taranenko, Enumeration and constructions of vertices of the polytope of polystochastic matrices, [arXiv:2502.09149v1](https://arxiv.org/abs/2502.09149v1), 2025, especially Conjecture 1 and Section 2.

[4] A. L. Perezhogin, V. N. Potapov and S. Yu. Vladimirov, Every latin hypercube of order 5 has transversals, *J. Combin. Des.* **32** (2024), 679--699. [DOI 10.1002/jcd.21954](https://doi.org/10.1002/jcd.21954); [author version arXiv:2311.14997v1](https://arxiv.org/abs/2311.14997v1), especially Theorem 2. This is the already-known binary order-five result.

[5] A. A. Taranenko, Minimum and maximum of the permanent of polystochastic matrices of order 3, [arXiv:2612.38702v1](https://arxiv.org/abs/2612.38702v1), 23 December 2026. The order-three extremal results and Propositions 1--2 on partial diagonals of lengths two and three concern different cases.

[6] E. Vine, Positive permanents of polystochastic arrays with diffuse mass, public preprint [Hexagon:2612.12582v1](https://hexagonmath.org/2612.12582v1), 30 December 2026; exact [fixed repository introduction](https://github.com/emmavine/asymptotic-combinatorics/blob/68f76df0b3e0153b13ffcb7e8151050f384ab6fd/positive-permanents/article/source/introduction.tex). Scope checked from the indexed abstract (the direct preprint link was not available in the checking environment) and the full fixed introduction: quantitative positivity at sufficiently large order and fixed dimension under a diffuse-mass assumption. We do not independently attest to its proof-assistant checks.

[7] Public claims on *maximum* order-four polystochastic permanents: [Blake Stone, fixed manuscript](https://github.com/blakestone-x/math/blob/320aa2e6652da23bedb3679f0ebc8e3325dd7ea4/Combinatorics/Taranenko-Order4-Polystochastic-Even-Maximum-20261224/paper.tex), 24 December 2026; [alvinhhh/solved-conjectures, fixed priority-corrected README](https://github.com/alvinhhh/solved-conjectures/blob/bc9ff66a63dd5c6d44aa01a31bca65ab04110444/results/order-four-permanent/README.md). Different extrema and order.

[8] Z. Wang, The uniform-minimum inequality for line-stochastic arrays: a counterexample at every remaining order, 1 January 2027, [fixed public manuscript](https://github.com/Yichenyu19/math/blob/ce33b7e0478de9d22c04cc89df0a4e4b035ec837/preprints/2027-01-01/CHILDWANLESS/paper.tex). This reported result distinguishes uniform-minimum comparison from positivity.

[9] Public formalization of the polystochastic permanent conjecture as a predicate and classical base cases: [google-deepmind/formal-papers, fixed file](https://github.com/google-deepmind/formal-papers/blob/8391c739c56881e15eedc60678b787bd7d558f9f/PaperLib/LinearAlgebra/Permanent/Polystochastic.lean), section `ConjectureAndCases`.
