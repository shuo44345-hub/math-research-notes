---
title: "Two broad classes for the double-zero parse-word conjecture"
subtitle: "Partial results on Cooper–Rowland–Zeilberger, Conjecture 22"
date: "2 January 2027"
---

## 1. Statement and scope

Cooper, Rowland and Zeilberger [1, p. 18, Conjecture 22, in the accessible v2] ask whether every pair of rooted ordered full binary path trees on $n\geq4$ leaves admits a common parse word with two consecutive identical letters. The grammar has letters $0,1,2$; at an internal vertex the parent and the two children use the three distinct letters. A path tree has at most two vertices at each level. The paper reports tests through $n=12$ and says explicitly that the conclusion does not extend to arbitrary binary tree pairs.

We work in the residual class: the bottom-leaf pairs are disjoint, and the pair is mutually crooked (no consecutive leaves have an uncle–nephew relationship in both trees). These exclusions matter. The old Proposition 9 gives words for pairs sharing a bottom leaf, with all but that leaf receiving one letter. Theorems 4–8 give particular comb, turn and crooked examples; Section 6.1 allows common-interval decomposition, and Theorem 18 handles triplication. The unrestricted common-word existence is the already established Four-Color Theorem in another formulation [1, Theorem 1; 2]. Separately, Ferudun [3] reports a proof of Conjecture 19, which prescribes equality at a shared consecutive uncle–nephew pair. We cite its public abstract and scope statement only, do not reproduce its proof or its non-mutually-crooked sector, and do not assert independent verification of that preprint. Madonia–Scollo [4] treat ordinary signed-reassociation solvability and reductions, not the additional equality required here.

**Main theorem.** Let $n\geq4$ and let a pair of $n$-leaf path trees belong to the residual class. There is a common parse word with consecutive identical letters if either

- one tree is completely crooked, with alternating left/right steps, and the other is arbitrary; or
- neither tree has a run of three identical left/right steps.

The results use the Four-Color Theorem. We also establish local criteria on the two path words, two graph-theoretic sufficient tests, and a palette/list-coloring test with a separate infinite family. They are partial, not a resolution of Conjecture 22 for general residual pairs. The auxiliary conditions allow arbitrary tree sizes; no computation is needed in the unbounded arguments.

## 2. Peel words, polygon colors, and residual pairs

For clarity our symbols $L,R$ indicate the side of the leaf peeled off a spine vertex (opposite to the side of the internal child in [1]). Each word $s\in\{L,R\}^{n-2}$ describes a unique path tree: initially its leaf interval is $[1,n]$; an $L$ removes the leftmost leaf and an $R$ the rightmost, leaving two bottom leaves at the end. Thus complete crookedness means the peel word alternates; the run-length condition is independent of this convention.

We associate a triangulation to $s$ on the cyclically ordered polygon vertices $0,1,\ldots,n$. The root interval has endpoints $(0,n)$. Start $(l,r)=(0,n)$, replace $l$ by $l+1$ at an $L$ and $r$ by $r-1$ at an $R$, and include the diagonal $(l,r)$ after every step. Its triangle at each peel has one boundary leaf edge, or, at the last triangle, two bottom leaf edges. These are $n-2$ distinct diagonals, giving a triangulation. Denote its diagonal set by $D_s$ and the graph of the union of two such triangulations together with the boundary cycle by $G(s,t)$. The two triangulations are embedded in opposite disks of the sphere; deleting parallel copies of a common diagonal leaves a finite simple planar graph.

We use the additive Klein group $V=\mathbb F_2^2$, with its three nonzero elements identified with the three grammar letters. A proper four-coloring $c_0,\ldots,c_n$ of $G(s,t)$ gives the leaf labels
$$
w_i=c_{i-1}+c_i,\qquad 1\leq i\leq n.
$$
For every interval $[l+1,r]$ occurring as a subtree, its label is the sum of its leaves, namely $c_l+c_r$. This is nonzero because $(l,r)$ is an edge; at a split of an interval the two child labels are nonzero and sum to the nonzero parent label. They are consequently all distinct. Conversely, a common parse word over $V\setminus\{0\}$ determines a proper coloring by taking $c_0=0$ and $c_i=w_1+\cdots+w_i$: it satisfies the inequality on every interval edge of both triangulations. In this correspondence the condition on consecutive leaves is exactly
$$
w_i=w_{i+1}\quad\Longleftrightarrow\quad c_{i-1}=c_{i+1},\qquad 1\leq i<n.
$$
An alphabet permutation sends the repeated nonzero element to the grammar symbol $0$. Notice that neither the root edge nor a cyclically adjacent pair involving it is counted here.

For a path tree, the bottom pair consists of leaves $l+1,l+2$ after its last peel; its bottom center is vertex $p=l+1$. The depth of the singleton peeled at the $j$th step is $j$ and both bottom depths are $n-1$. Thus the set of uncle–nephew gaps is
$$
U_s=\{i:1\leq i<n,\ |\operatorname{depth}(i)-\operatorname{depth}(i+1)|=1\}.
$$
For consecutive leaves these different depths are successive precisely when their parent vertices are successive on the spine. Conversely such a successive pair has an uncle–nephew relationship; this includes the terminal singleton next to a bottom leaf. In the polygon this is equivalently the set of interior boundary vertices $i$ incident to exactly one diagonal of $D_s$. Indeed the fan of triangles at $i$ consists of the intervening consecutive spine triangles between the triangles of leaf edges $(i-1,i)$ and $(i,i+1)$; its number of diagonals is their spine distance, equal to the difference in leaf depths (zero for siblings). In particular, the residual condition is $U_s\cap U_t=\varnothing$ and disjoint bottom pairs.

## 3. Common intervals and two local lemmas

**Lemma 1 (common-interval lifting).** If the peel words reach the same remaining interval after an equal number of steps, a repeated adjacent letter in a common word for the remaining pair persists in some common word for the original pair. A crop to this common interval retains the residual condition.

*Proof.* Give each removed leaf the same nonzero element $d$ different from the common inner root label $r$ (which is the sum of the inner word and is nonzero). At each ancestor, the spine label alternates between $r$ and $r+d$, both distinct from $d$ and nonzero. The order in which the removed leaves occur along either spine is immaterial. The remaining leaves are a contiguous interval, so their adjacent equality persists. Their absolute depths in both trees are shifted by the same number of removed steps, and their bottom pairs are unaltered, proving the inheritance assertion. This is an elementary specialization of the old decomposition idea [1, Section 6.1]. $\square$

We use the Four-Color Theorem in the usual form for finite simple planar graphs, also after deletion and contraction [2]. The elementary coloring reductions below concern only the residual sectors; in [3] a related contraction is reported for the different prescribed gap of Conjecture 19.

**Lemma 2 (a run of exactly two).** Suppose the residual pair has $s$ starting in $L$, not identically $L$, and $t$ starting in $RRL$. The last two leaves can be given an equal common parse letter.

*Proof.* Vertex $0$ in $G(s,t)$ has precisely the neighbors $1,n,n-1,n-2$. In the first triangulation the initial $L$ peels vertex $0$ off; in the second the first two $R$s insert the chords $(0,n-1),(0,n-2)$ and the next $L$ peels vertex $0$ off. Put $x=n-2$, $y=n$. They are not adjacent: the first triangulation could contain $(n-2,n)$ only if its $n-2$ peels were all $L$, while the second has removed vertex $n$ at its first peel. They are distinct and at linear boundary distance two.

Contract the path $x,0,y$ of the planar graph, and four-color the resulting simple minor. Give $x$ and $y$ the color of its contracted vertex, leaving vertex $0$ temporarily uncolored. Every other edge is respected, since $x,y$ were nonadjacent. The at most four neighbors of $0$ use at most three distinct colors, so $0$ can be restored. The last two leaf differences are equal by Section 2. Reflection and exchange of the two trees give the corresponding variants. $\square$

**Lemma 3 (an alternating local prefix).** Suppose $n\geq6$, the residual pair has $s$ starting in $LRLR$, and $t$ starting in $RR$. Then the first two leaves can receive equal common parse letters.

*Proof.* The first four chords of $s$ are $(1,n),(1,n-1),(2,n-1),(2,n-2)$. The first two of $t$ are $(0,n-1),(0,n-2)$. Hence the complete neighbor sets in the union are
$$
N(n)=\{0,1,n-1\},\qquad
N(n-1)=\{0,1,2,n-2,n\}.
$$
Indeed the remaining peels cannot return a removed endpoint. The vertices $0,2$ are nonadjacent unless $t$ consists entirely of $R$s: $s$ immediately removes $0$, and $(0,2)$ in $t$ requires all $n-2$ peels to be $R$. The comb exception is impossible for the residual pair. In fact, [1, p. 17] already notes that for $n\geq5$ no path tree is mutually crooked to a comb.

Delete vertex $n$, contract the path $0,n-1,2$ in the remaining planar graph, and four-color the minor. Restore $0$ and $2$ with the same color, without yet coloring $n-1$ or $n$. Vertex $n-1$ now has at most three distinct neighbor colors (the two endpoints have the same color), so restore it, then restore vertex $n$, which has degree three. This gives a four-coloring of the original union with $c_0=c_2$. The first two leaf labels agree. $\square$

## 4. Proof of the main theorem

Proceed by strong induction on the number of leaves. For $n=4$, disjoint bottom pairs require the two opposed combs, which share the middle uncle–nephew gap. For $n=5$, disjoint bottom pairs require at least one extreme bottom center, hence a comb, already excluded by [1, p. 17]. There are therefore no residual pairs for $n=4,5$; the larger previously verified range through $n=12$ [1, p. 18] is consistent with the proof but is not needed as an imported finite base. In the induction step $n\geq6$, we have at least four letters in both peel words for the following crops and local prefixes. The cropped pairs still have at least four leaves.

First suppose $s$ alternates. Reflect both trees if needed so that $s$ starts in $L$. If $t$ also starts in $L$, crop this common first leaf. The suffix of an alternating word still alternates, and Lemma 1 allows induction and lifting. If $t$ starts in $RL$, the first two peels of $s$ are $LR$. Both reach the same interval after removing the first and last leaves; apply Lemma 1 and induction to the suffix pair of size $n-2$. In the only remaining possibility $t$ starts in $RR$, while $s$ starts in $LRLR$; apply Lemma 3. This proves the first assertion, with no requirement on the run lengths of $t$.

For the second assertion assume both peel words have maximal runs of length at most two. If their first sides agree, crop the common first leaf. If the first sides disagree but both initial runs have length one, their first two letters are $LR$ and $RL$, which again give a common crop. The suffixes still satisfy the run-length bound, and the residual condition is inherited. If the first sides disagree and at least one initial run has length two, by exchange and possibly reflection it is the second word and starts in $RRL$; the first begins $L$ and cannot be all $L$ because of the run bound and $n\geq6$. Lemma 2 covers this case. Induction proves the second assertion. $\square$

By Lemma 1, one may also use either of the local prefix tests on a pair obtained by arbitrarily long common-interval crops, without any global run-length restriction on the original pair.

## 5. Two general certificates

We give two more sufficient conditions applicable to the residual pairs; these neither decide general four-colorability of a nonplanar graph nor imply that one of the tests must always succeed.

**Proposition 4 (neighborhood and peel certificates).** Let $G=G(s,t)$ and choose nonadjacent vertices $x=i-1,y=i+1$ with $1\leq i<n$. Either of the following is sufficient for a common parse word with equality at that gap:

1. $N(x)\subseteq N(y)$ or $N(y)\subseteq N(x)$.
2. Form the simple quotient graph $H$ identifying $x$ and $y$ with a single vertex $w$. Delete vertices of degree at most three, never deleting $w$, until no such vertex remains. Let $D$ denote the vertices deleted, identified with their original vertices of $G$. If $G[D\cup\{x,y\}]$ contains an $x$–$y$ path, the test succeeds.

*Proof.* In the first case four-color $G$ and recolor the vertex with the smaller neighborhood with the other's color; all its neighbors avoid that color. In the second case choose the indicated path, delete from $G$ the vertices of $D$ not on it, then contract the path. The resulting simple planar graph contains the terminal residual quotient $H-D$ as a spanning subgraph: the original edges between retained vertices and the edges from $x,y$ to retained vertices all survive, and contraction can only add other incidences to $w$. Four-color this planar minor, restrict to $H-D$, and restore the vertices of $D$ in reverse deletion order, each with at most three colored neighbors. This four-colors $H$. Pull back to $G$; the endpoints are the same color. Section 2 gives the result. $\square$

For example, a common neighbor of $x,y$ of degree at most four meets the second condition on its own, since its degree drops by one in the quotient. The common neighbor need not be the boundary vertex between $x$ and $y$; this distinction is essential in Lemma 2. The second test also permits arbitrarily long removable paths. The simple graph reductions are applications of the Four-Color Theorem, not an independent proof of it.

**Proposition 5 (a three-interval palette test).** For disjoint bottom pairs with centers $p<q$, put
$$
I_1=[0,p-1],\quad I_2=[p,q],\quad I_3=[q+1,n].
$$
These are intervals of integer vertices. Fix two of the three intervals, give them disjoint two-color palettes, and alternate their respective colors along each of the two intervals. Choose either starting phase for each. Assign to every vertex of the third interval its list of the four colors not used by its already colored neighbors. If the third interval has a proper coloring from these lists and one of the fixed intervals has at least three vertices, the pair satisfies Conjecture 22.

*Proof.* All chords of the first triangulation strictly straddle its bottom center $p$: its final remaining interval has endpoints $(p-1,p+1)$ and every earlier interval contains it. The corresponding assertion holds for the second triangulation about $q$. Each induced subgraph on $I_j$ therefore has only its consecutive boundary edges. (The root edge connects two different intervals.) Consequently it is a path, and the two fixed alternating colorings are proper, including all edges between them because their palettes are disjoint. List colorability of the remaining path is a finite test, for example by keeping the set of possible last colors and proceeding in order, excluding the color at the preceding vertex. A successful assignment is a proper coloring of $G$. On the fixed interval with three or more vertices, the first and third colors agree; this ensures equality of two adjacent leaf labels, not involving the root edge. $\square$

## 6. Explicit unbounded residual families

The main theorem is not confined to old named pairs. We record two families, one for each of the complementary local or palette mechanisms. Neither is made up of a comb, a turn tree (at most one turn), or a completely crooked pair. They are indecomposable in the sense of [1, Section 6.1]: a nontrivial common peel interval would give a common diagonal. We check mutual crookedness and disjoint bottoms explicitly.

**Even family.** For $m\geq5$, let $n=2m$ and use peel words
$$
s=L^mRL^{m-4}R,\qquad t=RR(LR)^{m-2}.
$$
Their diagonal sets are respectively
$$
\begin{aligned}
D_s&=\{(j,n):1\leq j\leq m\}\\
&\quad\cup\{(j,n-1):m\leq j\leq 2m-4\}
\cup\{(2m-4,n-2)\},\\
D_t&=\{(0,n-1),(0,n-2)\}\\
&\quad\cup\{(j,n-1-j),(j,n-2-j):1\leq j\leq m-2\}.
\end{aligned}
$$
Every sum of endpoints in $D_s$ is greater than $n$, and every sum in $D_t$ less than $n$. Thus there is no common diagonal. The bottom centers are $2m-3$ and $m-1$, so the bottom pairs are disjoint. The diagonal-degree-one sets at interior boundary vertices are, by the displayed lists,
$$
U_s=[1,m-1]\cup[m+1,2m-5]\cup\{2m-2\},
\qquad U_t=\{m,2m-1\},
$$
where an empty interval contributes nothing. They are disjoint. Lemma 2 applies, and the last two leaf labels can be made equal. The local lemma allows all remaining letters subject to its hypotheses, so this is only one explicit instance of its unbounded applicability.

**Odd family.** For $m\geq2$, let $n=2m+7$, $p=m+2$, $q=m+5$, and take
$$
s=RRR(LR)^mRL,\qquad t=\overline s,
$$
where the bar exchanges $L,R$ throughout the word, giving the mirror tree. Here
$$
\begin{aligned}
D_s={}&\{(0,n-j):1\leq j\leq3\}\\
&\cup\{(j,n-j-2),(j,n-j-3):1\leq j\leq m\}\\
&\cup\{(m,m+3),(m+1,m+3)\}.
\end{aligned}
$$
All sums of endpoints are less than $n$; the reflected set $D_t$ has all sums greater than $n$. The bottom centers are $p,q$ (their difference is three). The interior vertices of diagonal degree one are $\{m+1,m+4,n-2,n-1\}$ in $D_s$ and $\{m+6,m+3,2,1\}$ in $D_t$. These sets are disjoint. Thus each pair is mutually crooked, has disjoint bottom pairs and has no common diagonal.

Identify the four colors with integers $0,1,2,3$ (binary coordinates in $V$). The following coloring realizes Proposition 5:
$$
c_i=
\begin{cases}
(i-p)\bmod2,&0\leq i<p,\\
0,2,1,3\text{ respectively},&i=p,p+1,p+2,p+3=q,\\
2+((i-p)\bmod2),&q<i\leq n.
\end{cases}
$$
All boundary edges are proper (on the central block the four colors are distinct, and its immediate exterior neighbors have colors $1$ and $2$). The root edge is proper since its endpoints use disjoint palettes. Most diagonals in $D_s$ join $I_1$ to $I_3$, so their endpoint colors differ. The exceptions are exactly
$$
(m-1,m+5),\quad(m,m+5),\quad(m,m+4),\quad
(m,m+3),\quad(m+1,m+3),
$$
whose endpoint colors are respectively $(1,3),(0,3),(0,1),(0,2),(1,2)$. Since $p+q=n$ and $q-p=3$, the coloring satisfies $c_{n-i}=3-c_i$. Reflection preserves distinctness, proving propriety also for $D_t$. The vertices $0,1,2$ belong to $I_1$, whose colors alternate, so the first two leaf labels agree. The coloring is explicit, independent of the Four-Color Theorem.

These odd pairs illustrate a separate mechanism. In their union graph the only vertices of degree at most four are $p$ and $q$; indeed the two endpoint vertices each have three diagonals, and every interior vertex other than the two ears has at least one diagonal on each side and not exactly one on both. At either ear the other triangulation has precisely two diagonals, by the displayed lists (no diagonal is duplicated). Each is an ear in one triangulation, and the only pair of neighbors at linear distance two is its boundary-neighbor pair, which is joined by the diagonal of that ear. Thus a bare degree-at-most-four common-neighbor test cannot certify a new equality for these pairs. The palette criterion does. We do not assert that no more elaborate reduction could do so.

**An exponentially large variant.** Fix $k\geq1$, put $m=2k+4$, and use the same $n,p,q$ as in the odd family. In $s$, regard the $m$ middle copies of $LR$ as indexed from $1$ to $m$. For each $h=2,4,\ldots,m-4$ independently, either keep the two copies after the first $h$ copies unchanged or replace $(LR)^2$ by $LLRR$. The indicated blocks are disjoint. As before take $t=\overline s$.

Each modification replaces only one diagonal:
$$
(h+1,n-4-h)\ \longmapsto\ (h+2,n-3-h).
$$
Indeed before that block the remaining interval is $(h,n-3-h)$ and afterward it is $(h+2,n-5-h)$, regardless of the choice. All four endpoints in the replacement lie in the exterior intervals $I_1,I_3$ on their corresponding sides. The new diagonal has endpoint sum $n-1<n$; all other sums in $D_s$ still lie below $n$. Reflection gives the opposite strict inequality for $D_t$. The bottom centers and the explicit palette coloring remain unchanged.

For completeness, check the residual condition after any set of modifications. Originally the degree-one sets were the two sets displayed for the odd family. Every modification decreases the diagonal degrees at $h+1$ and $n-4-h$ from two to one, and increases them at $h+2$ and $n-3-h$ from two to three. The decreased vertices are odd, and the increased vertices even, because $h$ and $m$ are even and $n$ is odd. All the decreased vertices in the left interval lie in $[3,m-3]$, those in the right interval in $[m+7,n-6]$; the reflected decreased vertices are even and lie in $[6,m]$ and $[m+10,n-3]$. In particular no decreases collide with increases in the same triangulation, and none of the new degree-one vertices collide with the old degree-one vertices of the opposite triangulation. The new degree-one sets across the two triangulations are disjoint by parity. The block choices have distinct affected diagonal sets, and hence give $2^k$ distinct pairs at $n=4k+15$, all mutually crooked with disjoint bottoms and no common diagonal. The same palette word gives the repeated adjacent letter for every choice. No finite extrapolation is used.

## 7. Verification and boundary of the result

The companion `verify.py` uses exact integer operations only. It independently generates the peel intervals and leaf depths, computes the polygon edges, constructs colorings using the local-crop proofs or the stated graph/palette certificates, and checks the leaf words against the grammar by evaluating the spine from the bottom up. Every claimed certificate is checked on the original uncontracted graph and its actual parse word. It tests all 8,942 unordered residual pairs at $4\leq n\leq12$ (checking every main-theorem or test certificate that applies, with 8,704 pairs covered by their union), 3,975 larger residual instances with a fixed alternating partner, and the explicit even, odd and exponential families (36, 39 and 510 instances, respectively). The printed counts in `verification.txt` are finite diagnostics, not extrapolations to untested pairs. The unbounded proofs are those in Sections 2–6.

The new statements are the two residual domains in the main theorem, the local prefix constructions and the stated sufficient criteria and families. The unrestricted statement of Conjecture 22, and any genuinely new proof of the Four-Color Theorem, remain outside the result. We do not claim that the two criteria exhaust the residual pairs. The numbered statements of [1] and the distinct reported Conjecture 19 claim [3] were checked, together with exact title searches and later signed-reassociation literature; no absolute priority or external peer review is claimed.

## References

[1] B. Cooper, E. Rowland and D. Zeilberger, *Toward a language theoretic proof of the four color theorem*, Advances in Applied Mathematics 48 (2012), 414–431. DOI [10.1016/j.aam.2011.11.002](https://doi.org/10.1016/j.aam.2011.11.002). Accessible version [arXiv:1006.1324v2](https://arxiv.org/abs/1006.1324v2), especially pp. 5, 8, 15–18.

[2] K. Appel and W. Haken, *Every planar map is four colorable. I: Discharging*, Illinois Journal of Mathematics 21 (1977), 429–490; K. Appel, W. Haken and J. Koch, *Every planar map is four colorable. II: Reducibility*, ibid. 21 (1977), 491–567. The established Four-Color Theorem is imported, as it is in [1, Theorem 1].

[3] A. Ferudun, *A Four-Color-Theorem Proof of the Duplicate-Leaf Parse-Word Conjecture*, EulerSolve Research Papers OWR-4425-011 (24 October 2026), DOI [10.5281/zenodo.23626716](https://doi.org/10.5281/zenodo.23626716), [public abstract and scope statement](https://eulersolve.org/papers/owr-4425-011/). Unrefereed preprint; only its statement and scope, not its underlying proof, are used in the priority discussion.

[4] M. Madonia and G. Scollo, *Reducibility and Solvability of Some Classes of Kryuchkov Binary Tree Pairs*, Electronic Journal of Combinatorics 18(2) (2011/2012), P32. DOI [10.37236/2028](https://doi.org/10.37236/2028). Sections 2, 5–6 concern signed-reassociation reducibility and solvability, a different question from the repeated-letter condition.
