# Two classes satisfying Mani's incident-edge rank-bijection conjecture

## Abstract

Mani's Conjecture 46 asks for a rank-dominating bijection between two distributions on complementary edge sets of a graphic matroid, whenever the two distinguished edges share a vertex. We prove the conjecture whenever deleting the common vertex leaves a cactus forest, by a transfer-matrix argument on a cycle followed by an exact two-terminal gluing argument. We also prove it for every graph of cyclomatic number at most six, using a mathematical reduction to finitely many small simple graphs and two independently implemented exhaustive checks. Both results allow arbitrary graph order and all subsets of the other edges. The general conjecture remains unresolved here.

## 1. Statement and prior work

For a finite undirected graph H (parallel edges and loops are permitted), write r(F) for its graphic rank, namely |V(H)| minus the number of components of its spanning edge subgraph F. Let e,f be distinct edges incident with a common vertex v and let R be a subset of the other edges. Put

\[
 L(C)=r(C\cup\{e,f\})+r(R\setminus C),\qquad
 U(C)=r(C\cup\{e\})+r((R\setminus C)\cup\{f\})\quad(C\subseteq R).
\]

The assertion S(H;e,f;R) is that some bijection \(\pi:2^R\to2^R\) satisfies \(L(C)\le U(\pi(C))\) for all C. This is the exact assertion of Conjecture 46 in [Mani11, p. 25], using the definition on p. 1. We prove:

**Theorem 1 (cactus after deletion).** If the underlying simple graph of H−v is a cactus forest (each edge lies in at most one simple cycle), then S(H;e,f;R) holds for every R.

**Theorem 2 (small cyclomatic number).** If \(|E(H)|-r(E(H))\le 6\), then S(H;e,f;R) holds for every pair of incident edges and every R. The proof of this theorem is computer-assisted, using an exhaustive finite-core certificate; Theorem 1 is a mathematical proof without a computation requirement.

It is enough throughout to keep just the edge set \(R\cup\{e,f\}\), by rank invariance under deletion of other edges. Both graph classes in the theorems are closed under such deletion. Hence we write R=E(H)−{e,f} when proving the assertions.

We use the following elementary equivalence: the bijection exists if and only if

\[
 \#\{C:U(C)\ge k\}\ \ge\ \#\{C:L(C)\ge k\} \quad\text{for every integer }k.\tag{1}
\]

Necessity follows by applying the bijection; sufficiency follows by sorting both lists of 2^{|R|} integer values in increasing order and pairing equal indices. Thus we need not find a canonical bijection on the actual subsets.

The rank sums count red and blue ranks in an edge two-coloring. In the L distribution both e and f are red; in the U distribution e is red and f blue. Global color complementation gives equal distributions for both-blue and blue-red, respectively.

Mani already proves the cases |R|≤3 (Proposition 7), rank or corank at most two (Corollary 29), and series-parallel graphic matroids (Corollary 30). We use the parallel/series reductions of Lemmas 16–17 and the circuit/triad reduction of Lemma 40, all in [Mani11]. In particular, if an unmarked g is in a three-element circuit or cocircuit with e,f and the matroid is simple and cosimple, Lemma 40 applies when g is included in R. These cases are not claimed as new.

The ordinary incident-edge negative-correlation inequality is substantially weaker than (1). Bencs, Borbényi and Csikvári [BBC26, Theorems 1.3, 4.3, 4.7] establish incident-edge negative correlation for the random-cluster model below one; their argument concerns numerical inequalities and a vertex-variable expansion, not the rank-tail dominance (1). Purbhoo [P26, Theorem 1.2] proves the analogous weighted spanning-forest incident-edge inequality. Zhao and Zhou [ZZ26] resolve the different rank-three Z-Rayleigh conjecture (Mani's Conjecture 47). The explicit negative-correlation counterexamples in [RC26, Theorem 1.1] have vertex-disjoint marked edges. None of those statements is our strong rank-tail assertion. Focused searches for Conjecture 46, R-submodularity on wheels/cacti and corresponding code did not locate a prior proof of either of the classes stated above. This is a scoped literature check, not a claim of exhaustive priority.

## 2. Partial wheels: the cycle transfer lemma

Suppose H−v is a simple cycle of length at least three, with arbitrary spokes from v to a subset of rim vertices. The two marked edges are distinct spokes. For the moment all edges of H other than the two marks are colored freely.

For a coloring, let \(\nu=|E(H)|-r(\text{red edges})-r(\text{blue edges})\). Thus ν is the sum of the two nullities. Let S(x) sum x^ν over all colorings in which the two marks have the same color (both possible colors), and T(x) sum over all colorings in which they differ. In view of fixed total |E(H)| and global color complement, (1) is equivalent to

\[
 \frac{S(x)-T(x)}{x-1}\in\mathbb Z_{\ge0}[x].\tag{2}
\]

Indeed, the negative cumulative sums of the coefficients of S−T are the coefficients of the quotient; they count the excess of split colorings at each upper rank threshold, multiplied by two. The numerator vanishes at x=1 because the two coloring counts agree.

### 2.1. Four states and a correction

Scan the oriented rim, including the choice of color for each outgoing rim edge. The state is (c,a), where c is the incoming rim-edge color (red or blue) and a is 0 or 1 according as the current monochromatic rim run has not yet or has already encountered a spoke of color c. At a rim vertex let s be the spoke color, or absent. Add a factor x exactly if s=c and a=1. If the outgoing rim color d equals c, the next flag is \(a\lor[s=c]\); otherwise the next flag is \([s=d]\). This counts all cycle-nullity contributions on a rim with both colors: each monochromatic rim path with h spokes of its color contributes max(h−1,0), and isolated vertices do not contribute cycles. It counts outgoing edges once. A path's flag is determined uniquely once a color change occurs.

In the state order (red 0, red 1, blue 0, blue 1), with rows indexing old states and columns new states, an absent spoke has matrix

\[
 E_0=\begin{pmatrix}1&0&1&0\\0&1&1&0\\1&0&1&0\\1&0&0&1\end{pmatrix};
 \quad M_R=\begin{pmatrix}0&1&1&0\\0&x&x&0\\0&1&1&0\\0&1&0&1\end{pmatrix}
\]

is the matrix of a specified red spoke. The blue matrix M_B is obtained by interchanging red and blue state pairs. An unmarked present spoke has matrix P=M_R+M_B. A product around the rim, traced, sums weights over closed flag trajectories.

There is precisely one kind of overcount to correct. If all rim edges have one color c and at least one spoke has color c, the closed flag must always be 1, giving the correct x^h when there are h≥1 such spokes. If no spoke has color c, either flag is constant, and the trace gives 2 instead of the correct x (the isolated rim cycle). For S, there are exactly two such complete colorings, one in which all spokes are red and all rim edges blue and its complement. There are none for T. Consequently, if A,B are the products of P and E_0 along the two rim intervals strictly between the marked vertices (either may be empty), then

\[
 S-T=\operatorname{tr}((M_R-M_B)A(M_R-M_B)B)+2(x-2).\tag{3}
\]

### 2.2. Trace calculation

Use the basis of symmetric and antisymmetric state pairs, via the invertible change (p,m)↦(p+m,p−m) for two-vectors p,m. In this basis the color-symmetric P and E_0 have diagonal blocks

\[
 P_+=\begin{pmatrix}2&2\\x&x+2\end{pmatrix},\quad
 E_{0,+}=\begin{pmatrix}2&0\\1&1\end{pmatrix},\quad
 P_-=xJ,\quad E_{0,-}=J,\quad
 J=\begin{pmatrix}0&0\\-1&1\end{pmatrix}.
\]

The difference D=M_R−M_B has diagonal blocks zero; its plus-to-minus block is

\[
 C=\begin{pmatrix}0&0\\x&x-2\end{pmatrix}
\]

and minus-to-plus block is

\[
 F=\begin{pmatrix}-2&2\\-x&x\end{pmatrix}.
\]

Direct multiplication gives J^2=J, JC=C, \(FJ=F\) and \(FC=u\,w\) with column \(u=(2,x)^t\) and row \(w=(x,x-2)\). Let a,b be the number of unmarked present spokes in A,B respectively. Because the minus block of either segment is x^a J or x^b J (with I for an empty segment), the trace in (3) is

\[
 x^a w B_+u+x^b w A_+u.\tag{4}
\]

Here all the factors of A_+,B_+ have nonnegative polynomial entries. The identities

\[
 wP_+-w=(x-1)(x,x+2),\qquad wE_{0,+}-w=(x-1)(2,0)
\]

show by induction on the number of factors that, for any such product Q, \(wQ=w+(x-1)v_Q\) where v_Q is a row of nonnegative polynomials (empty product gives zero row). Indeed, multiplying by a next factor K adds the nonnegative row (wK−w)/(x−1) to v_QK. Also wu=x^2. Substitution in (3)–(4) gives

\[
 S-T=(x^{a+2}+x-2)+(x^{b+2}+x-2)
 +(x-1)(x^a v_{B_+}u+x^b v_{A_+}u).
\]

For every integer a≥0, \((x^{a+2}+x-2)/(x-1)=1+\sum_{j=0}^{a+1}x^j\) has nonnegative coefficients. The same holds for b. This proves (2), hence (1), for every such partial wheel. No restriction on the spacing of spokes or marked vertices was used.

## 3. Two-terminal gluing

Suppose graphs H_1,H_2 have disjoint edge sets and share exactly the two vertices v,x, where x differs from v. For each color c let d_{i,c} indicate that v and x are connected in that color in H_i. Writing b_i for the sum of ranks of both colors in H_i, the rank sum in the union is exactly

\[
 b_1+b_2-d_{1,R}d_{2,R}-d_{1,B}d_{2,B}.\tag{5}
\]

For each color, identifying the two pairs of shared vertices reduces the sum of ranks by one precisely when the two terminals are already connected in both pieces. This proves (5), also if there are isolated vertices or loops. Let g be a fresh edge vx. Adding g to any color in H_i increases that color's rank by one minus its indicator d_{i,c}.

### 3.1. One distinguished edge per side

Assume the marks e,f lie in H_1,H_2 respectively and are incident with v. Assume S(H_i+g; own mark,g; all other edges) for both i. Consider the colorings of H_i with its own mark red. For each b define N_{i,R}(b) as the number with b_i=b and terminals connected only by red, and N_{i,B}(b) analogously only by blue. The auxiliary-edge inequality (1), with upper rank threshold b+1, gives

\[
 N_{i,R}(b)-N_{i,B}(b)\ge0.\tag{6}
\]

To see this exactly, compare g red versus g blue on the *same* coloring of H_i. Only the two single-connection states have different rank increases, namely (0,1) for red-only and (1,0) for blue-only. At threshold b+1 these differences come precisely from original rank sum b, and no other local rank sum. The two other states cancel.

In the union, compare both marks red to e red, f blue by complementing all colors of H_2. This preserves b_2 and exchanges its two flags. The overlap count in (5) changes only when both pieces have exactly one connected color. For fixed b_1,b_2, the two resulting rank sums in that case are b_1+b_2 or b_1+b_2−1. The difference of upper tails (split minus same) at the only affected threshold b_1+b_2 is exactly

\[
 (N_{1,R}(b_1)-N_{1,B}(b_1))
 (N_{2,R}(b_2)-N_{2,B}(b_2)).\tag{7}
\]

This is nonnegative by (6). All other states contribute equal tails. Summing over b_1,b_2 proves (1) for the union.

### 3.2. Both distinguished edges on one side

Suppose the two marks are in H_1 and H_2 contains no marks. Assume the strong assertion for the marked pair in H_1, H_1+g and (H_1+g)/g. Fix b_2 and partition all colorings of H_2 by the two terminal flags. If neither flag is one, the union rank sum equals b_2+b_1, so the H_1 assertion suffices. If both are one, (5) is b_2 plus the rank sum in (H_1+g)/g: in each color the contraction rank equals its original rank minus its flag. Thus the contracted assertion suffices, including any loops produced.

For the remaining two states, at each fixed b_2 their numbers are equal by color complementation of H_2. Pair their contributions. Giving the unmarked g to the corresponding connected color in H_1+g increases the H_1 rank sum by 1 minus that color's flag, so the combined union distribution is exactly the distribution for H_1+g with g freely colored, translated by b_2−1 and multiplied by the common state count. This has the required upper-tail dominance. Summation proves (1). The operation is valid even when g is parallel to an existing edge.

If two pieces meet just at v rather than v,x, the rank sums simply add. For marks on different sides, flipping all colors of one side makes the rank distributions equal; for both marks in one side, dominance in that side suffices.

## 4. Proof of Theorem 1

We induct lexicographically on (number of vertices, number of edges), within the graph class of the theorem, allowing multigraphs and keeping the common vertex v distinguished. A marked loop gives equality of the two rank distributions (use identity if f is a loop, complement if e is a loop). Parallel marked nonloops give pointwise L(C)≤U(C) because adding both on the same side gains no more rank than adding one. An unmarked loop can be removed since it does not affect ranks and both coloring counts are doubled. If there is an unmarked edge parallel to a mark, use Mani's Lemma 16; if there is a parallel pair of unmarked edges, use Lemma 17. Their hypotheses in the deletion and contraction minors of an unmarked edge follow by induction. The underlying simple cactus class is preserved by these operations: contracting a rim/core edge preserves the cactus after simplification; contracting an edge incident to v deletes its other endpoint from the core. The two marked edges remain distinct and incident with the image of v, possibly as loops. Thus we may work with a simple loopless graph.

If H−v has multiple components, divide the graph into pieces meeting only at v, with the edges incident to v allocated by their other endpoints. The one-vertex argument at the end of Section 3 and induction settle this case. If H−v is connected and has a cut vertex x, split into two induced vertex sides sharing x and having at least one further core vertex each. Adjoin v to each side and distribute edges incident to v by their other endpoint, allocating vx (if present) to either side. Each piece has strictly fewer vertices than H. The graphs needed in Section 3, including the pieces with the auxiliary vx edge added and that edge contracted, are all in the same rooted class: adding it changes no core edge, and contracting it removes x from the core. All requisite strong assertions follow by induction, including if an added edge is parallel to a mark or a contraction produces a marked loop. Sections 3.1 and 3.2 then cover every location of the two marks.

Finally a connected simple cactus with no cut vertex is a single vertex, a single edge, or one cycle (the empty core case has no nonloop marks). In the first two cases there is no difficulty by rank at most two, as in Mani's Corollary 29; the cycle case is exactly Section 2. This completes the induction and Theorem 1.

## 5. Proof of Theorem 2: finite-core certificate

For this section the cyclomatic number means \(\beta(H)=|E(H)|-r(E(H))\), including disconnected graphs. Deletion and contraction of an unmarked edge do not increase β: for contraction of a nonloop both edge count and whole rank decrease by one; deletion of a bridge likewise decreases both, and the remaining reductions cannot increase β. In particular all such minors remain in the class, with the marked edges still incident at the image of v even if loops or parallel edges arise.

Suppose there is a counterexample and choose one with the fewest edges, after deleting all edges outside R and the marks. Ignore isolated vertices. If a marked edge is a loop, bridge or coloop, the asserted distributions agree by identity or complement (for a bridge the rank contribution of that edge is always one). If the marks are parallel, use the pointwise argument of Section 4; if they form a series pair, use duality [Mani11, Proposition 11] and the parallel case in the dual. In the dual step the complete ground set is exactly R together with the marks, as required. If an unmarked edge is a loop or bridge, both distributions are just twice those of the deletion, translated by zero or one, respectively. Thus none of these cases can occur in a smallest counterexample.

If an unmarked h is parallel to a mark, use Lemma 16 of [Mani11], since h belongs to the closure of that singleton. If h forms a two-edge cocircuit with a marked edge e, the complement of that cocircuit is a hyperplane, so h is outside the closure of \(\{f\}\cup(R\setminus\{h\})\); apply the other clause of Lemma 16. The deletion and contraction hypotheses again follow from minimality, which is applicable since only h is removed, the marks remain incident, and β does not increase. Pairs of unmarked series or parallel edges are eliminated by Lemma 17. Consequently the minimal matroid is simple and cosimple.

For a graph split into independent edge blocks meeting in at most one vertex, ranks add over the pieces. If the marks belong to different pieces, complementing one side gives identical rank distributions. If they belong to the same piece, a violation in the whole graph would require a violation in that piece, since ranks of the other pieces have the same distribution on both sides and add independently. Hence the minimal graph is connected without a cut vertex or bridge. It is simple, so its minimum degree is at least three (a degree-two vertex would have an incident two-element cocircuit, in this connected bridgeless graph with no cut vertex). If deg(v)=3, the three edges at v form a cocircuit because H−v is connected, and include the marks. Lemma 40 of [Mani11] applies, since the matroid is simple and cosimple and the third edge is unmarked and present in R. If the other endpoints of e,f are adjacent, the three edges similarly form a triangle, again eliminated by Lemma 40. Therefore a minimal counterexample with n vertices and m edges would have

\[
 \delta(H)\ge3,\qquad \deg(v)\ge4,\qquad 2m\ge3n+1,
 \qquad m\le n+5.
\]

It follows that 5≤n≤9; the lower bound uses the simple graph and hub degree. Relabel v=0, the two other marked endpoints as 1,2 and all remaining neighbors of v so that the hub neighbor set is {1,…,d} where d=deg(v). The edge 12 is absent. It is enough to enumerate all simple graphs on n=5,…,9 with these conditions and m≤n+5, including some graphs not satisfying all the minimality properties. The exact verification is not an assumption about a fixed numerical threshold for the original graph: by the reductions just proved, this finite list covers a counterexample of arbitrarily large initial order if one exists under β≤6.

Two source checkers in the companion archive enumerate this finite superfamily independently. The first `verify/b_core_check.cpp` processes one upper-triangular adjacency row at a time, fixing all zero-row edges, skipping 12 and pruning only on the necessary degree/edge budget. Its rank oracle builds the connectivity partition for each subset of R from a smaller subset by merging component labels. For ranks common to the two cases it then counts distinct components joined by the marked edges. It tests all suffix sums in (1), and also conducts direct independent disjoint-set rank checks on selected colorings. The second `verify/a_core_check.cpp` enumerates all upper-triangular remaining edge subsets of each possible total cardinality (without the row pruning); it tests the degree bound and independently computes four component counts with bitset flood fills for every coloring, comparing lower component-count tails, equivalent to upper rank tails. Both implementations use exact bounded integer operations: at n≤9, m≤14 and |R|≤12; component labels and masks fit the chosen types, and histogram counts per graph are at most 4096. The two enumerations agree exactly as follows.

| n | d | graphs | two-colorings |
|---:|---:|---:|---:|
|5|4|2|192|
|6|4|40|16384|
|6|5|40|18944|
|7|4|443|434176|
|7|5|183|187392|
|7|6|42|43008|
|8|4|2285|4679680|
|8|5|337|690176|
|9|4|4831|19787776|
|Total||8203|25857728|

Every inequality passed. The first checker made 147328 independent disjoint-set queries; the second made 103430912 independent component flood fills. The archived sources and actual run logs give the full finite check. This contradiction proves Theorem 2.

## 6. Scope

The two theorems give complementary infinite families. A wheel with rim length at least seven and marked spokes to nonconsecutive rim vertices belongs to Theorem 1, has cyclomatic number equal to its rim length, and contains a K4 minor. The complete bipartite graph K_{3,4}, with common marked vertex in the three-vertex part, belongs to Theorem 2 (β=6), but deleting the common vertex leaves K_{2,4}, not a cactus. This graph contains a K4 minor, and its two marked edges are neither in a common triangle nor in a three-edge bond (a three-edge bond is a star at a degree-three vertex). These are concrete examples beyond the basic old series-parallel and triangle/triad hypotheses. Neither theorem settles arbitrary graphs of large cyclomatic number and noncactus core. We do not claim a full resolution of Conjecture 46, nor a new proof of the already established ordinary incident-edge negative-correlation result.

## References

[Mani11] Arun P. Mani, *An extension of matroid rank submodularity and the Z-Rayleigh property*, Electronic Journal of Combinatorics 18(1) (2011), P113. DOI 10.37236/600. Original full text: https://www.combinatorics.org/ojs/index.php/eljc/article/download/v18i1p113/pdf/.

[BBC26] Ferenc Bencs, Márton Borbényi and Péter Csikvári, *Random cluster model on locally tree-like graphs for all non-negative q,w*, arXiv:2612.19358v1 (2026). https://arxiv.org/pdf/2612.19358v1.

[P26] Kevin Purbhoo, *Negative correlation for spanning forests*, arXiv:2612.21051v1 (2026). https://arxiv.org/pdf/2612.21051v1.

[ZZ26] Qinghong Zhao and Xiangqian Zhou, *Every rank-three matroid is Z-Rayleigh*, arXiv:2611.15512v1 (2026). https://arxiv.org/abs/2611.15512.

[RC26] *Counterexamples to negative correlation in the random-cluster model for 0≤q<1*, Hexagon 2611.01368v1 (2026), Theorem 1.1. https://hexagonmath.org/pdf/2611.01368v1.
