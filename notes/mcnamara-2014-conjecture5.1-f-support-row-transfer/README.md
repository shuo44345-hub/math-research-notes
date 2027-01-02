---
title: "Descent-preserving row transfers in skew Young diagrams"
---

# Abstract

Peter McNamara's Conjecture 5.1 (2014) predicts that containment of the fundamental-quasisymmetric support of two skew Schur functions of equal degree is equivalent to weak dominance of every row-overlap partition. The necessity is known; the general converse is open. We prove a local transfer rule applying to arbitrary skew diagrams, not only ribbons or diagrams with unit overlaps outside the affected rows. If two consecutive nonempty rows have lengths $a,b$ from top to bottom and the lower row overlaps the following row in $s$ columns (zero at the bottom), then transferring any $m$ cells from the lower row to the upper row while keeping all adjacent overlaps fixed preserves every previously attainable descent set, provided $1\le m\le b-a-s$. The proof uses an invariant count of transitions in a binary subword; it permits transfers beyond the balancing point. The resulting diagram has weakly smaller row-overlap partitions. An explicit infinite family of connected four-row diagrams has strict support inclusion and both exterior overlaps arbitrarily large. This establishes a family of comparisons in the conjectured direction, without resolving the unrestricted conjecture or asserting a failure of stronger Schur-support or positivity properties.

# 1. The conjecture and the local result

We use English notation, with rows numbered from top to bottom. In [1, Definition 2.1], the order $\eta\preceq\theta$ between partitions means that each initial partial sum for $\eta$ is at most the corresponding sum for $\theta$, padding by zeros. In particular their total sizes need not agree. For a skew Young diagram $D$, let $\operatorname{rows}_k(D)$ be the decreasing rearrangement of the numbers of columns common to each consecutive interval of $k$ rows, omitting zeros. This is the row-overlap partition of [1, Definition 3.2]. For $k=1$ it is the partition of row lengths.

Let $\operatorname{SYT}(D)$ denote the set of standard Young tableaux, with distinct labels $1,\ldots,|D|$ increasing along rows and down columns. The descent set of $T$ is

$$
\operatorname{Des}(T)=
\{j: \text{the row of }j+1\text{ is below the row of }j\}.
$$

By the Gessel--Stanley expansion [1, Theorem 2.4], if $F_{\operatorname{comp}(S)}$ denotes the fundamental quasisymmetric function indexed by the composition corresponding to a descent set $S$, then

$$
s_D=\sum_{T\in\operatorname{SYT}(D)}
 F_{\operatorname{comp}(\operatorname{Des}(T))}.
$$

Thus the fundamental support $\operatorname{supp}_F(D)$ is equivalently the set of attainable descent sets, or the corresponding compositions. We freely use the descent-set formulation. It does not count their multiplicities.

For equal-size diagrams $A,B$, McNamara [1, Conjecture 5.1, p. 13 of the arXiv version] conjectures

$$
\operatorname{supp}_F(A)\supseteq\operatorname{supp}_F(B)
\quad\Longleftrightarrow\quad
\operatorname{rows}_k(A)\preceq\operatorname{rows}_k(B)
\quad\text{for every }k\ge1.
\tag{1}
$$

The forward implication is [1, Theorem 4.1]. The equivalent column-overlap and rectangle-count conditions are given in [1, Proposition 3.6]. We address a sufficient local transformation within the reverse direction, not Schur-support containment or positivity.

**Theorem 1 (multi-cell transfer).** Let $B$ be a skew diagram, with two consecutive nonempty rows numbered $i,i+1$ and of lengths $a,b$. Write $t$ for their common-column count, and $s$ for the common-column count of row $i+1$ with row $i+2$ (zero if absent). Suppose

$$
1\le m\le b-a-s.
\tag{2}
$$

Let $A$ be formed by lengthening row $i$ by $m$ cells to its left and shortening row $i+1$ by $m$ cells from its right. All other rows are unchanged. Then $A$ is a skew diagram; the adjacent overlap counts are unchanged, and

$$
\operatorname{supp}_F(A)\supseteq\operatorname{supp}_F(B),
\qquad
\operatorname{rows}_k(A)\preceq\operatorname{rows}_k(B)
\quad(k\ge1).
\tag{3}
$$

The transfer can take place in any larger skew diagram; in particular the other rows can have arbitrary overlaps. If $m<b-a$, the support inclusion is strict. The same rule holds after a $180^\circ$ rotation, transferring cells in the mirror direction with the controlling exterior overlap on the donor side.

When $b-a-s$ exceeds $(b-a)/2$, the theorem permits going beyond the point of most equal row lengths. At a bottom row or an adjacent zero-overlap gap it allows the complete interchange of the two row lengths, by setting $s=0$ and $m=b-a$. We do not assert support equality in the latter case: longer overlap partitions can decrease.

The theorem supplies comparisons for any finite chain of such transfers (and their rotated versions), by transitivity.

# 2. Shape and overlap calculations

Write the nonempty row intervals as $[L_j,R_j]$ in column coordinates, with integer endpoints. The left and right endpoints are weakly decreasing from top to bottom, as follows from the defining partitions of a skew diagram. Empty rows outside the selected pair may be left unchanged; an empty row has zero overlap with its neighbors. Equivalently one may compress empty rows while retaining zero-overlap gaps. In what follows the selected pair is consecutive and nonempty.

If the adjacent overlap $t>0$, then

$$
L_i=R_{i+1}-t+1.
\tag{4}
$$

If $t=0$, the intervals are disjoint with $L_i>R_{i+1}$. The transfer in Theorem 1 replaces $L_i$ by $L_i-m$ and $R_{i+1}$ by $R_{i+1}-m$. Hence the selected overlap remains $t$, in either case. The exterior overlap above row $i$ depends on its right endpoint, which is unchanged; the exterior overlap below the donor depends on its left endpoint, which is unchanged. To justify these statements and the validity of the skew geometry, we check the endpoint inequalities.

By (2) we have

$$
b-m\ge a+s\ge t+s.
\tag{5}
$$

If $t>0$, (4) and (5) imply that the new left endpoint of row $i$ is at least the left endpoint of row $i+1$. For $t=0$ the same conclusion follows from the disjointness and the positive new donor length. If $s>0$, the new right endpoint of the donor is at least the right endpoint of the next row, since $b-m\ge s$. If $s=0$, that inequality is automatic from the initial disjointness. The other required endpoint inequalities either improve or stay the same. All selected rows remain nonempty. The endpoint sequences of the new diagram are therefore still those of two partitions (inserting a common horizontal translation if necessary). These arguments apply also at every intermediate unit transfer.

For $k=1$, the replacement of the pair $(a,b)$ by $(a+m,b-m)$ gives a weakly less dominant two-part partition because $0\le m\le b-a$. Adding the unchanged lengths and reordering preserves dominance: the sum of the largest $q$ entries is the maximum over all subsets of $q$ entries, and may be computed by maximizing over how many entries are used from the selected pair.

For $k=2$, the overlaps are identical. For $k\ge3$, the overlap of a consecutive interval of nonempty rows $p,\ldots,q$ is

$$
\max(0,R_q-L_p+1).
\tag{6}
$$

Intervals containing empty rows have zero overlap in both diagrams. If the last row is the donor and the first row is above the recipient, the overlap cannot increase. The only way a longer overlap could increase is if the first row is the recipient and the last row is strictly below the donor. But every such interval contains rows $i,i+1,i+2$; the new triple overlap is zero, since

$$
\max(0,t+s-(b-m))=0.
\tag{7}
$$

The formula in (7) follows from (4) and its analogue for the next pair when both adjacent overlaps are positive, and is immediately zero if either overlap is zero. All other overlaps in (6) are unchanged. Thus each longer overlap is weakly smaller, and sorting preserves the weak dominance inequalities. This proves the second conclusion of (3) directly.

# 3. The binary subword argument

Fix an arbitrary $T\in\operatorname{SYT}(B)$. Read its labels in increasing numerical order, discard labels outside the pair, and replace each remaining label by $U$ for the upper row or $D$ for the lower row. This gives a binary word $w$ with $a$ letters $U$ and $b$ letters $D$. The actual labels remain attached to the positions of this word; changing a letter will move that label to the other row.

For a prefix ending at position $h$ let

$$
\Delta(h)=
\#\{D\text{ in the prefix}\}-\#\{U\text{ in the prefix}\}.
$$

Suppose the current donor length is $c$ and the selected overlap is $t$. With the row entries listed in increasing order, the overlap pairs the $j$th upper entry with the $(c-t+j)$th lower entry, for $1\le j\le t$. Such column entries are strictly increasing if and only if

$$
\Delta(h)\le c-t
\quad\text{for every prefix }h.
\tag{8}
$$

Indeed, at the occurrence of the $(c-t+j)$th $D$, at least $j$ upper entries must already have appeared. Conversely, the only prefixes that could violate the bound end at a $D$, and once the number of $D$'s exceeds $c-t$ the stated column inequalities give exactly the required number of earlier upper entries. The case $t=0$ is automatic.

A **run of $D$'s** is a maximal consecutive string of the letter $D$ in the binary word. Let $d$ be the number of occurrences of the pattern $UD$ in the word, including a run starting after an initial string of $U$'s. Initially $d\le a$. In a unit transfer we will change a single letter $D$ to $U$, preserving the positions of all occurrences of $UD$.

Call a $D$-run's last letter eligible if:

- it is not one of the first $s$ donor labels in increasing order;
- it is not the first letter of a run preceded by $U$.

The second condition means that a singleton run preceded by $U$ is ineligible. A run at the start of the word may be a singleton without this restriction.

**Lemma 2 (one step).** Suppose there are $c$ letters $D$, the prefix bound (8) holds, and

$$
c>d+s,\qquad c-t>s.
\tag{9}
$$

Changing the last letter of the earliest eligible run to $U$ preserves every occurrence of $UD$, preserves the first $s$ donor labels in order, and yields

$$
\Delta_{\mathrm{new}}(h)\le c-1-t
\quad\text{for every prefix }h.
\tag{10}
$$

**Proof.** If no eligible run exists, all runs ending in the first $s$ donor labels together account for at most $s$ letters. Every other run must be a singleton preceded by $U$. There are at most $d$ such runs, contradicting $c>d+s$. Thus there is an eligible run.

The conversion at its last position leaves the pattern $UD$ unchanged at every position: the letter's predecessor is either a $D$ or absent, and its successor is either a $U$ or absent. It also does not remove any of the first $s$ donor labels, exactly as required.

Any completed run strictly before the selected run either ends among the first $s$ donor labels, in which case its peak value of $\Delta$ is at most $s$, or is a singleton preceded by at least one $U$. A sequence of these singleton runs cannot raise the earlier peak. Consequently every prefix before the selected run has $\Delta(h)\le s$ (including the initial empty prefix). Within the selected run and strictly before its last letter, the old prefix sum is at most $c-t-1$, since it rises by one at that final $D$ and the old bound (8) holds. These two estimates cover every prefix before the changed position because $s<c-t$. Starting at the changed position all prefix sums decrease by two, and the old bound (8) then implies (10). This proves the lemma. $\square$

Now perform $m$ unit transfers. At stage $j$ before the next move, $0\le j<m$, the donor length is $c=b-j$. The count $d$ has never changed, and $d\le a$ for the initial recipient length $a$. Condition (2) implies

$$
c>a+s\ge d+s,\qquad
c-t>s
\tag{11}
$$

because $a\ge t$. Thus Lemma 2 applies at every step, regardless of whether the recipient has become longer than the donor.

After reassigning the selected label, sort the entries of each of the two affected rows in increasing order. The inequalities between those rows follow from (10) and the equivalence (8). For the overlap with the row above the recipient, the entries of the recipient involved are its rightmost entries, and each is weakly increased by inserting another label. Therefore those column inequalities are preserved. For the overlap with the row below the donor, the entries involved are the first $s$ sorted donor labels, which were explicitly protected. All other column inequalities are unchanged. Together with the geometry of Section 2, the result is a standard tableau on the new diagram. This also applies when an exterior row is absent or an overlap is zero.

We verify the global descent set exactly, not just its cardinality. If two consecutive integer labels are both in the selected pair, they occupy consecutive positions of the binary word (the converse need not hold). Their descent relation is precisely whether that pair of letters is $UD$, and Lemma 2 preserves it. If exactly one of the two labels lies in the selected rows, the other lies strictly above or strictly below both rows since the selected rows are consecutive. Moving a label within the pair cannot change their descent relation. A pair outside the selected rows is unchanged. Hence each unit transfer preserves the descent set of the full tableau. Iterating yields a tableau of $A$ with exactly the descent set of the arbitrary original $T$ of $B$.

The first conclusion of (3) now follows from the fundamental expansion. This is a support construction, not a claim that the tableau transformation is injective or that individual fundamental coefficients increase.

For $m<b-a$ the two-part multiset strictly changes, so $\operatorname{rows}_1(A)\ne\operatorname{rows}_1(B)$ and $\operatorname{rows}_1(A)\prec\operatorname{rows}_1(B)$. Equality of the two fundamental supports would force equality of all overlap partitions by applying [1, Theorem 4.1] in both directions. Therefore support inclusion is strict in this case. Rotation of the diagram by $180^\circ$ and replacing every label $j$ by $|B|+1-j$ gives a standard tableau and transforms each descent $j$ to $|B|-j$. It preserves every overlap partition. Applying the proved result after rotation gives the mirror rule, completing Theorem 1.

# 4. An explicit non-ribbon family

For an integer $h\ge3$, use the following skew partitions:

$$
B_h=(3h,3h,3h,h)/(2h,2h),\qquad
A_h=(3h,3h,2h,h)/(2h,h).
\tag{12}
$$

Their ordered row lengths and adjacent overlap counts are respectively

$$
\begin{array}{c|c|c}
 &\text{row lengths}&\text{adjacent overlaps}\\
 B_h &(h,h,3h,h)&(h,h,h)\\
 A_h &(h,2h,2h,h)&(h,h,h).
\end{array}
$$

The transfer is from row 3 to row 2, with initial $a=h$, $b=3h$, exterior overlap $s=h$, and $m=h=b-a-s$. Both diagrams have $6h$ cells. Their two exterior overlaps are both $h$, and neither diagram is a horizontal strip or ribbon. Direct calculation gives

$$
\begin{aligned}
\operatorname{rows}_1(B_h)&=(3h,h,h,h),&
\operatorname{rows}_1(A_h)&=(2h,2h,h,h),\\
\operatorname{rows}_2(B_h)&=(h,h,h),&
\operatorname{rows}_2(A_h)&=(h,h,h),\\
\operatorname{rows}_3(B_h)&=(h),&
\operatorname{rows}_3(A_h)&=\varnothing .
\end{aligned}
$$

All higher overlap partitions are empty. Theorem 1 proves

$$
\operatorname{supp}_F(A_h)\supsetneq
\operatorname{supp}_F(B_h)
\qquad(h\ge3).
\tag{13}
$$

These pairs have unbounded size and include triple-row overlaps in the original diagram, showing that the theorem is not restricted to diagrams whose columns have height at most two. Both exterior overlaps exceed one; the earlier local Schur-positivity results with unit exterior overlaps discussed below do not directly cover this family. In addition neither diagram belongs to the classified fundamental-multiplicity-free shapes of [1, Theorem 6.1] (which are, up to transpose and antipodal rotation, a few two-row shapes, hooks, or a disjoint column and row). This family is outside the finite range of the original computational checks.

# 5. Scope and existing results

The original paper [1] proves the necessary implication in (1), and the converse for pairs of horizontal strips in Section 5.2, elongated ribbons in Theorem 5.3, and pairs of fundamental-multiplicity-free shapes in Corollary 6.4. Its computational evidence covers at most 12 cells, extended to 13 cells in McNamara's 2015 BIRS slides [2, slide 10, PDF p. 32]. We make no claim of progress on the separate Schur-positivity converse (which is false, as explained in [1, Section 5.1]), the related Schur support conjectures, or the scaling question [1, Question 5.4] in general. Olson-Harris [5, Remark 5.1.12, p. 80] mentions the equality converse for fundamental support as conjectural in 2024.

The original proof of [1, Theorem 5.3] already moves entries between adjacent elongated ribbon rows while controlling descent sets, and its concluding discussion explicitly suggests further freedom in such moves. This is important prior mathematical context for our construction. Moreover, King, Welsh and van Willigenburg [3, Hypothesis 2.1 and Corollary 2.8] prove a local Schur-positive difference for two rows of suitable lengths with an arbitrary central overlap under the condition that the two immediately exterior overlaps (when present) equal one. Their Corollaries 2.7 and 2.10 address related row swaps, under the same exterior hypothesis. Thus merely taking a central overlap of size greater than one would not establish a new domain beyond their work. Theorem 1 dispenses with the exterior unit conditions, using instead the explicit donor-side capacity in (2), and gives a support statement. The 2012 maximal-support results of McNamara and van Willigenburg [4, Propositions 3.3 and 3.5] include overlap-reducing slides and equitable-ribbon balancing via the stronger Schur-positive inequalities. They are not claimed as new here.

The new conclusion is the stated arbitrary-exterior local sufficient rule and its consequences, including (13); it is not a characterization of all comparisons satisfying the right side of (1). No claim is made that (13), or the local rule more generally, fails to hold for stronger Schur-support or positivity reasons. Targeted checks of relevant academic titles and public claim metadata did not identify a prior statement of this exact arbitrary-exterior transfer criterion; this is a limited priority check, not an absolute originality claim. The included program tests the binary transformation and independent finite standard-tableau support computations. The proof above, not those finite checks, establishes the unbounded statement.

# References

[1] P. R. W. McNamara, Comparing skew Schur functions: a quasisymmetric perspective, *Journal of Combinatorics* 5 (2014), 51--85. DOI [10.4310/joc.2014.v5.n1.a3](https://doi.org/10.4310/joc.2014.v5.n1.a3). [arXiv:1307.6233v2](https://arxiv.org/abs/1307.6233v2), [author PDF](https://www.linux.bucknell.edu/~pm040/Papers/F_support_nec_conditions.pdf).

[2] P. R. W. McNamara, *Conjectures concerning the difference of two skew Schur functions*, BIRS, 2015, [author slides](https://www.linux.bucknell.edu/~pm040/MySlides/birs15.pdf).

[3] R. C. King, T. A. Welsh and S. J. van Willigenburg, Schur positivity of skew Schur function differences and applications to ribbons and Schubert classes, *Journal of Algebraic Combinatorics* 28 (2008), 139--167. DOI [10.1007/s10801-007-0113-0](https://doi.org/10.1007/s10801-007-0113-0). [arXiv:0706.3253v2](https://arxiv.org/abs/0706.3253v2), [author PDF](https://personal.math.ubc.ca/~steph/papers/tribbonJACfinalB.pdf).

[4] P. R. W. McNamara and S. van Willigenburg, Maximal supports and Schur-positivity among connected skew shapes, *European Journal of Combinatorics* 33 (2012), 1190--1206. DOI [10.1016/j.ejc.2012.02.001](https://doi.org/10.1016/j.ejc.2012.02.001), [author PDF](https://personal.math.ubc.ca/~steph/papers/maxsupportEuJC.pdf).

[5] N. Olson-Harris, *Some Applications of Combinatorial Hopf Algebras to Integro-Differential Equations and Symmetric Function Identities*, PhD thesis, University of Waterloo, 2024, [institutional PDF](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/7e89d53b-4e80-4519-9b82-feb9e1eaf065/content).
