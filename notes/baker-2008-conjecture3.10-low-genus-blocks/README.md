---
title: "Baker's gonality bound for graphs with low-genus blocks"
date: "2027-01-01"
---

## Abstract

We prove the rank-one case of Baker's 2008 Brill–Noether existence conjecture for every finite connected loopless multigraph whose blocks have genus at most three, with no bound on the total genus or on subdivision lengths. Moreover, when the total genus is odd, the required positive-rank divisor can be chosen to have two chips at any prescribed vertex. The proof is a rooted recursion through the block-cut tree, reserving one chip for an even-genus branch and two for an odd-genus branch. The critical local input is a two-point lemma in genus two, obtained directly from graph Riemann–Roch. The same recursion gives a more general sufficient condition permitting blocks of arbitrarily large genus when they have enough odd-genus branches. These results do not resolve Baker's conjecture for all graphs.

## 1. The discrete gonality problem

Throughout, a graph \(G\) is finite, nonempty, connected, undirected, without loops, and may have parallel edges. Its genus is the cycle rank
\[
g(G)=|E(G)|-|V(G)|+1,
\]
where edges are counted with multiplicity. It is not the genus of a surface embedding.

A divisor is an integer vector on \(V(G)\), written \(D=\sum_v D(v)v\). Its degree is \(\deg D=\sum_v D(v)\), and it is effective when \(D(v)\ge0\) everywhere. Write \(\Delta_G\) for the integer graph Laplacian, with
\[
(\Delta_G f)(v)=\sum_{e=vw\in E(G)}(f(v)-f(w)).
\]
Divisors \(D,D'\) are linearly equivalent (written \(D\sim D'\)) if their difference is \(\Delta_G f\) for an integer-valued function \(f\) on the vertices. We write \(D\sim E\ge0\) when an effective representative \(E\) exists. The rank \(r_G(D)\) is \(-1\) when there is no effective representative, and otherwise is the greatest integer \(r\ge0\) such that \(D-F\) has an effective representative for each effective divisor \(F\) of degree \(r\). Thus \(r_G(D)\ge1\) means that \(D\) can be moved, by linear equivalence, to an effective divisor with at least one chip on any prescribed vertex. The minimum degree of a positive-rank divisor is the divisorial gonality \(\operatorname{gon}(G)\).

In his foundational paper on specialization [1, Conjecture 3.10(1), pp. 628–629], Baker conjectured
\[
\operatorname{gon}(G)\le b(g(G)),\qquad
b(g):=\left\lfloor\frac{g+3}{2}\right\rfloor.
\tag{1}
\]
This is the rank-one existence statement, not its sharpness statement in Conjecture 3.10(2). The distinction between the discrete and metric problems is important. The metric version is known from [1, Theorems 3.12 and 3.20], but the divisor may then have chips in edge interiors. Van Dobben de Bruyn, Smit and van der Wegen [2, Conjecture 1.1 and Theorems 1.3–1.4] showed that the discrete gonality of \(G\) can exceed that of a regular subdivision, thereby refuting the adjacent Conjecture 3.14 of [1]. That is not a counterexample to (1). Christ and Ma [3, Conjecture 1 and Theorem 1] bound the refinement needed in the general existence problem, but explicitly record the discrete problem as open, even in rank one. We use integer divisors on the given graph, without changing the graph to resolve a fractional chip location.

Atanasov and Ranganathan [4, Main Theorem] settled all genera through five. Their Lemma 4.1.2 treats a bridge decomposition conditional on the two smaller genera satisfying (1), provided at least one of the two genera is even. Section 6 gives further infinite families, including the stated complete multipartite homeomorphism classes, their ladder family, and a conditional kite insertion. Other established families include nontrivial Cartesian products [5, Theorem 1.2], cactus graphs [6], and banana trees [7, Theorem 1.3], that is, multigraphs whose underlying simple graph is a tree. The finite verification in [2, Section 6] for simple graphs of order at most 13 is not an arbitrary-subdivision result. These cases are not new here. The recent asymptotic rank results near the half-canonical degree in [8] also concern a different range from the exact rank-one bound (1).

Our proof treats arbitrary arrangements of low-genus blocks, including mixtures of odd-genus pieces across cut vertices or bridges. The total genus may be unbounded. We obtain a pointed strengthening that is central to the induction. We do not resolve all graphs of genus six, or all graphs of larger genus. In particular, we do not settle the unrestricted 2-connected case.

## 2. Statements of the results

We use vertex blocks: the maximal connected subgraphs with no cut vertex, including each bridge as a two-vertex block of genus zero. A block may consist of two vertices joined by several parallel edges. As usual distinct blocks meet in at most one vertex, and each edge belongs to just one block. In the case of a single isolated vertex we allow it as a genus-zero piece.

**Theorem 2.1.** Suppose every block of \(G\) has genus at most three. Then \(\operatorname{gon}(G)\le b(g(G))\). Furthermore, if \(g(G)\) is odd, then for every \(q\in V(G)\) there is an effective divisor \(D\) such that
\[
\deg D\le b(g(G)),\qquad r_G(D)\ge1,\qquad D(q)\ge2.
\tag{2}
\]

All edge lengths in the discrete model are ordinary unit edges; equivalently the theorem includes every graph obtained by arbitrary integral subdivisions of the edges of any graph in the stated family, since subdivisions preserve the genera of its cyclic blocks and only subdivide genus-zero bridges into genus-zero bridges. In particular, this goes beyond the single-block low-total-genus results.

There is a useful more general formulation. The block-cut incidence graph of a connected graph with edges is a tree, with block nodes and cut-vertex nodes, and an incidence when the cut vertex is in the block. Choose a root block, and orient this tree away from the root. A child branch of a block is the connected subgraph rooted at a subsequent child block (beyond its intervening cut-vertex node), including all its descendant blocks. It is attached to the parent block at just the intervening cut vertex. Several such branches may attach at the same cut vertex but have disjoint vertex sets away from that vertex. Each nonroot block has one distinguished attachment vertex in its parent branch.

For each block, let \(h\) be the genus of the block itself and \(o\) the number of its child branches of odd total genus. The following criterion is evaluated in the chosen rooted decomposition.

**Theorem 2.2.** Suppose there is a rooted block decomposition of \(G\) such that every block satisfies one of the following:
\[
\begin{array}{ll}
h\le3, & \text{with no restriction on }o;\\
h=4,\ o=0; &\\
h\ge4,\ o\ge h-1.&
\end{array}
\tag{3}
\]
Then \(\operatorname{gon}(G)\le b(g(G))\). If \(g(G)\) is odd, then (2) holds for every specified root vertex \(q\) belonging to the chosen root block.

The distinction involving the rooting is necessary for the scope of this second statement: the criteria can change when the decomposition is rooted elsewhere. In Theorem 2.1 they hold automatically for every rooting, which gives the unrestricted choice of \(q\). Theorem 2.2 allows arbitrarily complicated blocks if the branch parity counts are sufficient; it imposes no upper bound on their individual genus in its third case. It is a sufficient condition, not asserted to be necessary.

## 3. Local facts from graph Riemann–Roch

We recall the graph Riemann–Roch theorem [9, Theorem 1.12] in the form
\[
r_H(D)-r_H(K_H-D)=\deg D+1-h,\qquad
K_H=\sum_{v\in V(H)}(\deg_H(v)-2)v
\tag{4}
\]
for a connected graph \(H\) of genus \(h\). In particular,
\[
\deg K_H=2h-2,\quad r_H(K_H)=h-1,\quad
r_H(D)\ge\deg D-h.
\tag{5}
\]
For the canonical rank, use \(D=0\) in (4) and \(r_H(0)=0\). Another immediate consequence of the definition of rank is
\[
r_H(A-E)\ge r_H(A)-\deg E
\tag{6}
\]
when \(E\ge0\) and \(r_H(A)\ge\deg E\): every effective test divisor of degree \(r_H(A)-\deg E\) can be combined with \(E\) as a test for \(A\). We also freely choose an effective representative of any divisor of nonnegative rank.

A divisor of rank at least two reaches two chips at each specified vertex separately. This assertion means that for each vertex \(p\) there is an effective divisor equivalent to the given divisor and having at least two chips at \(p\). It does not demand that all the vertices carry two chips in the same representative.

### 3.1. A genus-two two-point lemma

**Lemma 3.1.** Let \(H\) have genus two and \(u,v\) be any two vertices (possibly equal). There is an effective divisor of degree three and rank at least one which reaches two chips at \(u\) and also reaches two chips at \(v\).

*Proof.* Every degree-zero divisor \(Z\) on \(H\) is equivalent to the difference of two single vertices. Indeed, \(K_H+Z\) has degree two, hence nonnegative rank by (5). Write an effective representative as \(a+c\), allowing \(a=c\). Since \(r_H(K_H)=1\), there is a vertex \(d\) with \(K_H-c\sim d\). Therefore
\[
Z\sim a+c-K_H\sim a-d.
\tag{7}
\]
Apply (7) with \(Z=2v-2u\). We obtain
\[
2u+a\sim2v+d.
\tag{8}
\]
These two effective divisors each have degree three, and every degree-three divisor on a genus-two graph has rank at least one by (5). Equation (8) proves the desired two-point property. \(\square\)

The lemma makes a single divisor class available at either of two prescribed attachment points. It is stronger than the assertion that for each attachment point separately there exists a (possibly different) rank-one class having two chips there.

### 3.2. A genus-three pointed lemma

**Lemma 3.2.** Let \(H\) have genus three, and let \(p\) be any vertex. There is an effective divisor of degree three and rank at least one containing \(2p\).

*Proof.* Apply (4) to \(2p\). We have \(r_H(2p)\ge0\), and since \(2+1-3=0\),
\[
r_H(K_H-2p)=r_H(2p)\ge0.
\]
Write \(K_H-2p\sim E\ge0\), necessarily with \(\deg E=2\). Choose any vertex \(w\) with \(E(w)>0\). Then
\[
K_H-w\sim 2p+E-w\ge2p.
\]
The canonical divisor has degree four and rank two. Subtracting \(w\) preserves rank at least one by (6), and leaves degree three. Thus the effective representative on the right has the required properties. \(\square\)

In genus one, \(2p\) already has rank at least one by (5). In genus zero every vertex divisor has positive rank and all single-vertex divisors are equivalent, again by (5) and degree considerations. We will also use the canonical divisor in genera two and three, which has rank one and two, respectively. These facts are consequences of the existing Riemann–Roch theorem; the new feature of the argument is how they are organized for arbitrary branching.

## 4. Gluing divisors along a block tree

We give the argument at the level of principal divisors. It generalizes the useful one-chip transfer in [4, Lemma 4.1.2], while also handling branches of odd genus.

Let \(H\) be a central connected graph, and let \(G_1,\ldots,G_t\) be connected graphs attached to it at single vertices \(p_i\in V(H)\), with each \(G_i\cap H=\{p_i\}\). Their edge sets are disjoint. Also \(G_i\) and \(G_j\) have disjoint vertices except possibly for their common attachment vertex if \(p_i=p_j\). The union of these graphs is \(G\). Write \(h=g(H)\) and \(g_i=g(G_i)\). Counting vertices and edges at the attachments gives
\[
g(G)=h+\sum_{i=1}^t g_i.
\tag{9}
\]
This includes the cases of bridges, represented as ordinary \(K_2\) central or child blocks, without contracting an edge or changing its length.

A principal-divisor move on any one piece lifts to a principal-divisor move on the union, with zero change at the vertices outside that piece. For example, extend an integer firing function on \(H\) constantly across \(G_i\), with value equal to its value at \(p_i\). Then every edge of \(G_i\) has potential difference zero, and the Laplacian on \(H\) is unchanged. The analogous assertion holds for a function on \(G_i\): extend it constantly over the remainder of \(G\) with value equal to its value at \(p_i\). This is well-defined because the intersection with the remainder is exactly that one vertex. It works also when many branches attach at a common vertex. Only the indicated piece contributes to the Laplacian there.

**Lemma 4.1 (branch dispatch).** Let \(c_1,\ldots,c_t\) be positive integers. Suppose there is a rank-at-least-one divisor \(A_i\) on \(G_i\) with an effective representative \(A_i\ge c_i p_i\). Suppose \(A_0\) is an effective rank-at-least-one divisor on \(H\), and for every \(i\), \(A_0-c_i p_i\) has an effective representative. Then
\[
A=A_0+\sum_{i=1}^t(A_i-c_i p_i)
\tag{10}
\]
is effective and has rank at least one on \(G\). Moreover, if \(A_0\) reaches two chips at a designated \(q\in V(H)\), then \(A\) has an effective representative with at least two chips at \(q\).

*Proof.* View each summand as a divisor on \(G\) by extension by zero outside its original vertex set, and add their coefficients at shared vertices. All \(A_i-c_i p_i\) and \(A_0\) are effective. For a target in \(H\), use an effective representative of \(A_0\) reaching the target and leave every other summand fixed; the move lifts by the preceding observation. This also proves the assertion for two chips at \(q\).

For a target \(z\in V(G_i)\), choose for \(A_0\) a representative \(A_0'\ge c_i p_i\). Lift this equivalence from \(H\) to \(G\). Now (10) is equivalent to
\[
(A_0'-c_i p_i)+A_i+
\sum_{j\ne i}(A_j-c_j p_j).
\tag{11}
\]
The displayed summands are all effective. Move \(A_i\) within its equivalence class on \(G_i\) to an effective divisor having at least one chip at \(z\), lifting that equivalence to \(G\) and leaving all other summands in (11) fixed. This succeeds for every target, and proves rank at least one by its definition. No single representative needs to reach all attachment quotas at once: the target \(z\) is fixed before the choice of \(A_0'\). \(\square\)

## 5. The rooted induction

We now prove Theorems 2.1 and 2.2 together. If \(G\) is a single vertex, a single chip has rank one and \(g(G)=0\), so the conclusion is immediate. Otherwise root the block-cut tree at the chosen block. When working below a block, its attachment to its parent is designated as its root vertex; for the overall root block choose the given \(q\) in that block. We work by induction on the number of blocks in a rooted subtree, with the following property: a connected union of blocks rooted as in (3) has a positive-rank effective divisor of degree at most \(b(g)\), and in odd genus such a divisor having at least two chips at its specified root vertex.

Let \(H\) be the first block of the subtree, with \(h=g(H)\), and let \(G_1,\ldots,G_t\) be its child branches. Each child branch has fewer blocks, with the rooted conditions inherited. We use the induction hypothesis, with the attachment vertex as the child's specified root. If \(g_i\) is even, choose \(c_i=1\), and choose a positive-rank effective representative \(A_i\) on \(G_i\) with \(A_i\ge p_i\). This is possible by the definition of rank one. Its degree is at most \(b(g_i)=g_i/2+1\). If \(g_i\) is odd, take \(c_i=2\); the strengthened induction hypothesis provides \(A_i\ge2p_i\) of degree at most \(b(g_i)=(g_i-1)/2+2\). In both cases
\[
\deg(A_i-c_i p_i)\le\left\lfloor\frac{g_i}{2}\right\rfloor.
\tag{12}
\]
Let \(o\) count the odd \(g_i\), including repetitions of the attachment vertex when several branches meet at it. By (9),
\[
b(g(G))-\sum_{i=1}^t\left\lfloor\frac{g_i}{2}\right\rfloor
=\left\lfloor\frac{h+o+3}{2}\right\rfloor=:B(h,o).
\tag{13}
\]
Also \(g(G)\) is odd exactly when \(h+o\) is odd.

It remains to find a suitable local \(A_0\) on \(H\) of degree at most \(B(h,o)\). It must have rank at least one, reach \(2p_i\) for each odd child branch, and, if \(h+o\) is odd, reach \(2q\) at the designated root vertex of this subtree. The even-child quota of one is automatic from rank one. In total we need to reach twice each of at most
\[
o+\mathbf 1_{\{h+o\text{ odd}\}}
\tag{14}
\]
specified vertices, individually. Repeated vertices need only be reached twice, not once per repetition. We verify the local budgets in all cases covered by (3).

* Genus \(h=0\). If \(o=0\), the total genus is even and \(B(0,0)=1\); a single chip on the tree suffices. If \(o\ge1\), the budget is at least two and a degree-two divisor on the tree can reach two chips at every vertex (by (5) it has rank at least two). This includes the bridge block.

* Genus \(h=1\). For \(o=0\) the budget is two and the only doubled requirement is the root \(q\); take \(2q\). For \(o=1\) the budget is also two and \(h+o\) is even, so the only doubled requirement is the odd child's attachment, say \(p\); take \(2p\). Both divisors have rank at least one by (5). For \(o\ge2\) the budget is at least three, and degree three has rank at least two by (5).

* Genus \(h=2\). For \(o=0\) the budget is two, \(h+o\) is even, and the canonical divisor of rank one suffices. For \(o=1\) or \(o=2\) the budget is three. In the first case (14) is two because the total genus is odd, and in the second it is two because the total genus is even. Lemma 3.1 gives one class of degree three and rank one reaching the demanded two chips at each of these at most two specified vertices. If they coincide, take the two points of Lemma 3.1 equal. For \(o\ge3\), the budget is at least four; any divisor of degree four has rank at least two by (5).

* Genus \(h=3\). For \(o=0\) or \(o=1\) the budget is three; the doubled requirement is just one vertex, respectively the designated root or the odd child's attachment. Use Lemma 3.2. For \(o\ge2\), the budget is at least four, and the canonical divisor of degree four and rank two reaches the required two chips at every vertex.

* Genus \(h=4,o=0\). Here \(B(4,0)=3\), there are no doubled requirements, and the known genus-four existence theorem [4, Main Theorem] supplies a positive-rank degree-at-most-three divisor on \(H\).

* Genus \(h\ge4,o\ge h-1\). The budget satisfies
\[
B(h,o)\ge\left\lfloor\frac{h+(h-1)+3}{2}\right\rfloor=h+1.
\]
Choose any effective divisor \(F\) of degree \(h-3\). The canonical residual \(K_H-F\) has degree \(2h-2-(h-3)=h+1\) and rank at least \(h-1-(h-3)=2\) by (5) and (6). It therefore reaches two chips at every vertex, including all the specified attachments and the designated root if needed.

In every case take a locally effective representative of the chosen \(A_0\). Its ability to reach at least two chips at specified points is a property of its class. Lemma 4.1 gives a rank-one-or-higher effective divisor of degree
\[
\deg A\le B(h,o)+\sum_{i=1}^t\left\lfloor\frac{g_i}{2}\right\rfloor
=b(g(G))
\tag{15}
\]
on the whole subtree. If \(g(G)\) is odd, that lemma also allows the choice of a representative containing \(2q\). This proves the strengthened property for the subtree.

When there are no children, the sum in (12) is empty, \(o=0\), and exactly the local argument gives the base case; this covers every permissible leaf. Induction therefore applies to the root of the chosen block-cut tree and proves Theorem 2.2. If all blocks have genus at most three, (3) holds for every possible rooting, so choose any block containing any specified vertex as root. This yields Theorem 2.1 including the arbitrary specified root in (2). \(\square\)

We stress two aspects of the degree accounting. The old one-chip rule pays for even subtrees because an even genus \(2a\) has budget \(a+1\). Odd subtrees of genus \(2a+1\) have budget \(a+2\); the additional two-chip property lets us reserve exactly \(a\) chips there as well. The ability of a genus-two block to reach double chips at either of two prescribed vertices, without changing its divisor class, handles precisely the two local borderline quotas. A rank-two divisor handles all larger local quotas. Thus this is not just an iteration of the old bridge lemma with one even side.

## 6. Scope, examples, and verification

The first theorem is a uniform discrete result for arbitrary rooted assemblies of genus-zero, one, two and three blocks, not just for finitely many cores. As a simple unbounded-genus example, take any number of copies of \(K_4\) (each of genus three), subdivide any edges by arbitrary positive integral lengths, and join them in any tree of one-vertex attachments and bridges. Varying the attachment vertices and lengths is allowed without any restriction. One may intersperse arbitrary other genus-one, two and three blocks and any finite trees. Such examples with several \(K_4\) blocks go outside the old cactus and banana-tree families; they are not the old highly connected ladder or complete multipartite subdivision families taken as a whole. The result is an infinite structural extension, although its overlaps with known cases are substantial and explicitly credited above.

For the more general criterion, start with an arbitrary connected loopless block \(H\) of genus \(h\ge4\). Attach \(h-1\) cycles individually at arbitrarily chosen vertices of \(H\) by one-vertex unions. Each new branch has genus one, and the root-block condition \(o=h-1\) is met. The resulting graph has genus \(2h-1\), and the proof supplies a divisor of degree at most \(h+1=b(2h-1)\) and positive rank, with two chips at any prescribed root vertex in \(H\). This example needs no gonality hypothesis on the high-genus block itself. Theorem 2.2 is more general than this example: arbitrary recursive mixtures satisfying (3) are allowed, and in particular a genus-four block with only even-genus child branches is allowed by the second case.

For an illustration of the small odd-genus gluing, two genus-three pieces joined at a vertex can each be given a degree-three rank-one divisor containing twice that vertex by Lemma 3.2. Sharing the two chips at the join gives degree four on the whole genus-six graph. This numerical bound is the desired one for genus six. The theorem is not a proof for arbitrary genus-six graphs, since many of them lie outside (3), including a single block of genus six. A genus-five block with one genus-one branch and nontrivial two-edge joins do not fall under the new induction merely by parity or by replacing a two-port join with a shared vertex.

The auxiliary verifier performs exact integer chip-firing checks on a finite collection of block trees. In each sample it builds the specified blocks (with parallel edges and nontrivial subdivisions among the samples), chooses actual local divisors meeting the degree budget and visit quotas, recurses with the even/odd reserve rule, and checks the resulting full rank-one divisors against every vertex. For odd total genus it also checks the prescribed doubled root condition. It exercises the local genus-two two-point lemma and each of the cases in (3), including large-genus root blocks. The verifier is not a test for all graphs nor a proof by enumeration: the proofs above are independent of the finite sample selection. We make no claim of an unrestricted proof, higher-rank Brill–Noether existence for these block families, absolute priority, or external peer review. This is an internally checked research note.

## References

[1] M. Baker, *Specialization of linear systems from curves to graphs*, Algebra & Number Theory **2** (6) (2008), 613–653. Conjectures 3.9, 3.10(1), 3.14 and Theorems 3.12, 3.20. [Publisher PDF](https://msp.org/ant/2008/2-6/ant-v2-n6-p01-p.pdf), [DOI: 10.2140/ant.2008.2.613](https://doi.org/10.2140/ant.2008.2.613).

[2] J. van Dobben de Bruyn, H. Smit and M. van der Wegen, *Discrete and metric divisorial gonality can be different*, Journal of Combinatorial Theory, Series A **189** (2022), 105619. Conjecture 1.1, Theorems 1.3–1.4 and Section 6. [DOI: 10.1016/j.jcta.2022.105619](https://doi.org/10.1016/j.jcta.2022.105619).

[3] K. Christ and Q. Ma, *Bounding the number of graph refinements for Brill–Noether existence*, European Journal of Mathematics **12** (2026), 11. Conjecture 1 and Theorem 1. [DOI: 10.1007/s40879-025-00881-2](https://doi.org/10.1007/s40879-025-00881-2), [arXiv:2304.07405v2](https://arxiv.org/abs/2304.07405v2).

[4] S. Atanasov and D. Ranganathan, *A note on Brill–Noether existence for graphs of low genus*, Michigan Mathematical Journal **67** (1) (2018), 175–198. Main Theorem, Lemma 4.1.2, Section 6 (including Proposition 6.1.1, Theorem 6.2.2, Proposition 6.3.1). [DOI: 10.1307/mmj/1519095622](https://doi.org/10.1307/mmj/1519095622), [version-pinned preprint](https://arxiv.org/abs/1609.02091v2).

[5] I. Aidun and R. Morrison, *On the gonality of Cartesian products of graphs*, Electronic Journal of Combinatorics **27** (4) (2020), P4.52. Theorem 1.2. [arXiv:1909.10421](https://arxiv.org/abs/1909.10421).

[6] P. T. H. Duong, *Brill–Noether Conjecture on Cactus Graphs*, Acta Mathematica Vietnamica **47** (2022), 833–845. [DOI: 10.1007/s40306-021-00475-6](https://doi.org/10.1007/s40306-021-00475-6), [author preprint](https://math.ac.vn/uploads/files/IMH20190901.pdf).

[7] M. Beougher, N. Cibu, K. Ding, S. DiSilvio, K. Heysse, S. Kononova, C. Lee, R. Morrison and K. Singal, *Chip-Firing Games on Banana Trees*, arXiv:2510.03499v1 (2025). Theorem 1.3. [Version-pinned preprint](https://arxiv.org/abs/2510.03499v1).

[8] M. Manjunath, *Asymptotic Brill-Noether Existence at the Half-Canonical Degree: Energy Pairing, Cheeger Inequality and Covering Radii*, arXiv:2607.15213v1 (2026). Introduction and Section 6. [Version-pinned preprint](https://arxiv.org/abs/2607.15213v1).

[9] M. Baker and S. Norine, *Riemann–Roch and Abel–Jacobi theory on a finite graph*, Advances in Mathematics **215** (2) (2007), 766–788. Theorem 1.12. [DOI: 10.1016/j.aim.2007.04.012](https://doi.org/10.1016/j.aim.2007.04.012), [arXiv:math/0608360v3](https://arxiv.org/abs/math/0608360v3).
