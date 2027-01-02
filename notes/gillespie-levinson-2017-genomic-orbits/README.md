---
title: "Orbit-by-orbit genomic-tableau inequalities for isolated hooks and detached leading rows"
author: "AI-assisted mathematical research note"
date: "2027-01-02"
geometry: margin=1in
---

# 1. The problem and the results

Gillespie and Levinson [1] associate a permutation $\omega=\mathrm{sh}\circ\mathrm{esh}$ with a Schubert curve in an ordinary Grassmannian. For an orbit $\mathcal O$ of this permutation, let $K_1(\mathcal O)$ and $K_2(\mathcal O)$ be the genomic tableaux generated in the first and second phases of local evacuation-shuffling, respectively. Their Conjecture 6.1 (repeated as Conjecture 8.1, pp. 26 and 32 of the arXiv v2 manuscript) asks for

$$
|K_i(\mathcal O)|\ \ge\ |\mathcal O|-1,\qquad i=1,2.
\tag{1}
$$

We give two partial results. The first establishes (1) in both phases for hook content with both arms nontrivial on a skew diagram consisting of isolated single squares. The second gives an exact orbit reduction when the leading row of the diagram is detached and has length equal to the largest content part. This reduction works even when that part equals the next part, and it preserves the margins in (1) separately for the two phases.

Here and below, diagrams and reading orders have the conventions of [1]. Write $\beta=(\beta_1,\ldots,\beta_\ell)$ for the partition giving the content and $D=\gamma^c/\alpha$ for the skew diagram. Here $\gamma^c$ is the complementary partition in the fixed Grassmannian rectangle, and $|D|=|\beta|+1$, where $|\beta|=\sum_i\beta_i$. The state space consists of the elements of $\mathrm{LR}(\alpha,\square,\beta,\gamma)$, represented by an empty marked square at an inner corner and a ballot semistandard filling of the remaining squares. In English coordinates an inner corner can be removed from $D$ by enlarging $\alpha$ by one box; an outer corner can be removed by shrinking $\gamma^c$. In particular, the marked square of a state is an inner corner of $D$. The reading word is read bottom row to top row, from left to right within each row. Ballot means that every suffix of the word, ignoring the mark, has at least as many $i$'s as $i+1$'s for each $i$.

We use the algorithm of [1, Definition 3.2, Remark 3.3, Theorem 1.3]. Its first phase starts at value $i=1$. If an $i$ occurs before the mark in reading order, it interchanges the mark with the nearest such $i$ and increases $i$. If none occurs, it switches to Phase 2 at the current value of $i$. In Phase 2, as long as the suffix strictly after the mark contains more $i$'s than $i+1$'s, it interchanges the mark with the nearest following $i$. Once the counts agree, it increases $i$. It stops after all values have been processed. The mark then lies at an outer corner; $\mathrm{sh}$ slides it back to an inner corner by reverse jeu de taquin. All these operations are those of [1], not new definitions of $\omega$.

By [1, Theorem 5.6], the number of nonadjacent first-phase switches performed over $\mathcal O$ is precisely $|K_1(\mathcal O)|$, and the number of nonadjacent second-phase switches (using the step-by-step version of that phase) is precisely $|K_2(\mathcal O)|$. A vertical first-phase slide and a horizontal second-phase slide do not contribute. Thus counting these switches counts distinct genomic tableaux within the respective phase: no multiplicity of a tableau has to be removed after counting switches.

**Theorem 1 (isolated hooks).** If $D$ consists of $N=a+b+1$ squares in distinct rows and distinct columns, and $\beta=(a,1^b)$ with $a,b\ge 2$, then (1) holds in both phases on every $\omega$-orbit.

**Theorem 2 (detached-row reduction).** Let $\beta=(A,\beta')$ be a partition, where $\beta'$ is nonempty and $A\ge\beta'_1$. Suppose the top row of $D$ has length $A$ and is disjoint in columns from the diagram $D'$ of the remaining rows. Then there is an orbit bijection between the state spaces of $(D',\beta')$ and $(D,\beta)$. For an orbit $\mathcal O'$ downstairs, write $L=|\mathcal O'|$. There is an integer $c$ with $0\le c\le L$ such that its associated orbit $\mathcal O$ satisfies

$$
|\mathcal O|=L+c,\qquad
|K_i(\mathcal O)|=|K_i(\mathcal O')|+c\quad(i=1,2).
\tag{2}
$$

If $A>\beta'_1$, then $c=L$. If $A=\beta'_1$, then $c$ is the number of states of $\mathcal O'$ in which at least one $1$ lies strictly before the marker in reading order. In particular, removing successive detached top rows of lengths equal to successive leading parts preserves both margins individually, even for repeated content parts.

The proof is purely combinatorial. Theorems 1 and 2 do not resolve the conjecture for arbitrary content and arbitrary skew shape.

# 2. Detached leading rows

Put $b=\beta'_1$. Denote a lower state by $T$ and identify its marked square with a mark in the lower diagram $D'$. To avoid confusing the lower and upper states, write $L(T)$ for the full state with the mark still in $D'$, all lower entries increased by one, and all $A$ top entries equal to $1$. Write $U(T)$ for the full state with the mark at the left end of the top row, its other $A-1$ entries equal to $1$, the lower mark replaced by a $1$, and all remaining lower entries increased by one.

Every state of the full diagram is of one of these two forms. Indeed, ignoring the mark, all entries in the top row are $1$. If any such entry remains, the rightmost is the first nonmarked entry encountered in reverse reading order and has to be $1$ by ballotness, and the row is weakly increasing from left to right. If the mark lies downstairs, all $A$ copies of $1$ are accounted for in the top row. The lower entries, decreased by one, form a valid lower state. If the mark lies upstairs, it is at the left end of the top row and exactly one $1$ remains downstairs. This lower $1$ is at an inner corner: no lower cell can be to its left in its row (it is the only lower $1$), nor directly above it (the column increases strictly); in a skew diagram this is the condition for removing that cell by enlarging the inner partition. Replacing this $1$ by the mark and reducing all other lower entries by one gives a valid lower state. The lower ballot inequalities follow from the full ones for the pairs with indices at least $2$. Since the row is disjoint in columns from the lower diagram, no column condition couples the two parts.

Conversely, $L(T)$ is always valid. Its only new ballot inequalities are for the pair $(1,2)$, and a suffix starting downstairs contains $A$ top $1$'s and at most $b$ copies of $2$. For $U(T)$, the only additional condition is that the number of lower $2$'s strictly after the unique lower $1$ in reading order be at most $A-1$: all suffixes that include the lower $1$ have at least $A$ ones if they start downstairs, and ones-only suffixes starting in the top pose no restriction. The displayed condition is automatic if $A>b$. When $A=b$, it is equivalent to the presence of a $1$ strictly before the lower mark in $T$.

Call $T$ eligible when $U(T)$ is valid. We analyze the full local-esh and sh, using $\omega'$ for the permutation in the lower problem.

* Start at $L(T)$ with $T$ eligible. No $1$ lies before the mark. The initial Phase 2 suffix has strictly more $1$'s than $2$'s. To attain a tie it moves the mark through the entire top row: from the lower mark to the first $1$ of the top row, then by successive adjacent horizontal switches to the last $1$. This is one nonadjacent switch in Phase 2, and none in Phase 1. The subsequent suffix is empty. Reverse jeu de taquin moves the mark left along the detached top row, restores that row except for the mark at its leftmost square, and leaves the lower diagram unchanged after the initial interchange. The result is exactly $U(T)$.
* Start at $U(T)$. The first-phase switch at $i=1$ is with the unique lower $1$, and is nonadjacent. The top row is now restored to all $1$'s. Starting at $i=2$, the algorithm for the lower diagram is exactly the local-esh of $T$, with every entry index increased by one; the same statement follows for the suffix conditions of Phase 2. The final reverse slide is contained in the lower diagram, since the upper row is disjoint in columns and lies to its right. Thus the result is $L(\omega'T)$, and the costs in Phases 1 and 2 are the lower costs plus $(1,0)$.
* Start at $L(T)$ with $T$ ineligible. This entails $A=b$ and all lower $1$'s after the mark of $T$. The full first phase cannot start, and its initial $(1,2)$ suffix is already tied (it includes all $b$ twos). It advances to $i=2$ and performs exactly the lower algorithm starting in Phase 2, because the first phase of the lower problem also cannot start. The reverse slide stays downstairs, so the result is $L(\omega'T)$ with exactly the lower costs.

The top row has no seam through which an ordinary jeu de taquin slide can pass into $D'$: the top row lies strictly to its right, since the row intervals in a skew Young diagram have endpoints weakly decreasing from top to bottom. The same observation justifies the nonadjacency of either of the switches between the two diagrams.

Consequently the full permutation is obtained from the lower permutation by replacing its arrow $T\to\omega'T$ by two arrows $L(T)\to U(T)\to L(\omega'T)$ precisely at eligible states and by the single arrow $L(T)\to L(\omega'T)$ otherwise. This describes the full state space, including all states with the mark upstairs. It proves the orbit bijection and (2).

In particular, if the detached leading rows reproduce the successive leading content parts, the reduction can be iterated without any strictness condition. The known two-row theorem of [1, Theorem 6.7] for Phase 1 therefore proves Phase 1 for this family when the final lower content has at most two rows. For either phase, any base case where (1) holds gives a corresponding detached-row extension. For example, where the bottom content has at most two columns, the old two-column result for Phase 2 (the dual of Theorem 6.7 under [1, Corollary 4.20]) can be used. The isolated-hook theorem below provides an additional base family for both phases.

## 2.1. An explicit two-orbit example

The reduction is not merely a proof for single-orbit permutations. Let the lower diagram have four isolated diagonal squares and lower content $\beta'=(2,1)$. In this case write a state as its reading word, using $0$ for the marker. There are exactly eight states, and the cycles and their outgoing switch counts are:

| Word | Next word | Phase 1 | Phase 2 |
|:-----|:----------|--------:|--------:|
| 0211 | 1210 | 0 | 2 |
| 1210 | 1021 | 2 | 0 |
| 1021 | 2101 | 1 | 1 |
| 2101 | 0211 | 2 | 0 |
| 2011 | 2110 | 0 | 2 |
| 2110 | 0121 | 2 | 0 |
| 0121 | 1201 | 0 | 2 |
| 1201 | 2011 | 1 | 1 |

These entries follow immediately from the local switches, since ordinary sh is the identity when every square is isolated. Their totals are $(5,3)$ and $(3,5)$ on two orbits of length $4$. Thus adding $r$ detached rows with lengths $A_1>\cdots>A_r>2$ gives exactly two orbits, each of length $4\cdot2^r$. Their switch counts are respectively

$$
(4\cdot2^r+1,\ 4\cdot2^r-1),\qquad
(4\cdot2^r-1,\ 4\cdot2^r+1).
\tag{3}
$$

In particular the bound is attained on one orbit in each phase. For any such row lengths, valid partitions $\alpha,\gamma^c$ realizing the diagrams exist: take the isolated diagonal lower squares, then add each row strictly to the right of all columns below it. More generally for a list of lengths $r_1,\ldots,r_m$ from top to bottom one can use row intervals $(\sum_{j>i}r_j,\sum_{j\ge i}r_j]$ for row $i$. The left and right endpoints form partitions, and the diagram fits into a sufficiently large rectangle. This gives unbounded nontrivial multi-orbit instances, including arbitrarily many content parts.

# 3. Hook words on isolated squares

We now prove Theorem 1. As the squares are all isolated, every switch in either phase is nonadjacent and the ordinary reverse slide has nothing to do. Thus $\omega$ is just local-esh. We write words in *reverse* reading order throughout this section, so the relevant ballot tests are prefix tests. Put $N=a+b+1$. The ordinary (unmarked) ballot words of hook content consist of $a$ ones and the chain of the distinct letters $2,3,\ldots,b+1$ in this order; the first letter is $1$. For computations in the rest of this section replace those chain letters by a single symbol $X$ (their increasing order uniquely recovers their identities) and write $\bullet$ for the mark. All states are precisely these ordinary words with a mark inserted into one of the $N$ gaps. Consequently the number of states is

$$
N\binom{a+b-1}{b}.
\tag{4}
$$

The first phase of a local-esh in reverse reading order interchanges the mark successively with the nearest $i$ to its right, starting at $i=1$. The second phase interchanges with the nearest $i$ to its left while the prefix counts of $i$ and $i+1$ differ. We record three elementary cases. We use the names zero, regular and long for the moves only within this hook proof.

1. If no $1$ lies to the right of the mark, the first phase does nothing. The second phase moves the mark left past the ones until its prefix contains either exactly one $1$ and at least one $X$, or no $1$ and no $X$. In the former case it then interchanges the mark with the last $X$ before the mark; in the latter it has already finished. To see this, the first-phase failure occurs at $i=1$; the second-phase tie for $(1,2)$ means the number of preceding ones equals the indicator of whether the first $X$ precedes the mark. Once this tie is achieved, the only possible positive imbalance among pairs with $i\ge 2$ comes from the last preceding $X$. This is a *zero* move, with costs $(0,a)$: there are $a-1$ switches with ones and one with an $X$ in the former case, or $a$ switches with ones in the latter.
2. If the nearest $1$ to the right of the mark is preceded by an $X$, the first phase interchanges with that $1$ but fails at $i=2$, because the unique $2$ is now before the mark. The second phase then interchanges with the last $X$ before the mark by the same prefix-pair test as above. This is a *regular* move, with costs $(1,1)$.
3. Otherwise the nearest $1$ to the right is before the first $X$. The first phase interchanges with that $1$ and successively with all $b$ chain entries. There are no second-phase switches. This is a *long* move, with costs $(b+1,0)$.

In particular the ordinary hook order of the non-ones remains valid through the full moves. These rules are direct consequences of the two phases of [1]; they do not use the conjecture.

We analyze the first return to the set of states having the mark at the first position. There are two types according to whether the final letter is $X$ or $1$.

## 3.1. Type H: final letter $X$

A state of this type can uniquely be written

$$
\bullet\,1\,X^{g_1}1X^{g_2}1\cdots 1X^{g_a}X,
\qquad g_j\ge 0,\quad \sum_{j=1}^a g_j=b-1.
\tag{5}
$$

The powers denote runs of symbols, with exponent zero allowed. In particular, if $a=2$ there is just one intervening $1$ between the first and last indicated runs.

Let $U=X^{g_1}1\cdots 1X^{g_a}$. By the long move, $\bullet1UX$ becomes $1XU\bullet$, with no ones after the mark. Its first two ones are separated by $r=g_1+1$ copies of $X$. We describe one sweep while this number $r$ is positive.

At the beginning of a sweep, the word has form $1X^r1V\bullet X^t$, with $a-2$ additional ones in $V$ and no ones after the mark. A zero move moves the marker left to the second $1$, then to the last of the $r$ copies of $X$, giving

$$
1X^{r-1}\bullet XV1X^t.
$$

The next one to its right is separated from it by at least one $X$. Applying the regular rule on any such run gives

$$
\bullet X^j1\ \longmapsto\ 1X^{j-1}\bullet X,\qquad j\ge 1.
\tag{6}
$$

Each application moves the mark to a position with at least one $X$ directly to its right, so the same rule applies successively to the remaining $a-1$ ones to its right. When all these have been passed, the first run between the two initial ones has been shortened by one and the final run of $X$'s to the right of the mark has increased by one; each other run is unchanged, as follows by passing the extra $X$ along via (6). Thus one sweep consists of a zero and $a-1$ regular moves. The statement also covers $a=2$ with no intervening ones. The mark has not returned to the first position during the sweep: the first $1$ has remained fixed.

After $r=g_1+1$ sweeps the first two $1$'s are consecutive. Once again all ones precede the mark. The zero rule now moves the mark to the first position, since the tie for $(1,2)$ cannot occur with exactly one preceding $1$ and a preceding $X$. Keeping track of the runs gives precisely

$$
\bullet\,1\,X^{g_2}1\cdots 1X^{g_a}1X^{g_1}X .
\tag{7}
$$

This is the first return, since the initial long move and every preceding sweep kept the first position occupied by a $1$. The return map on $(g_1,\ldots,g_a)$ is the cyclic left rotation.

Its return length, number of zero moves, and number of long moves are, respectively,

$$
a(g_1+1)+2,\qquad g_1+2,\qquad 1 .
\tag{8}
$$

After $a$ successive returns, allowing the gap vector to repeat sooner if it is periodic, the total length is $aN$, the zero count is $2a+b-1$, and the long count is $a$.

## 3.2. Type L: final letter $1$

A state of this type has form

$$
\bullet\,1^v X1^{h_1}X1^{h_2}\cdots X1^{h_b},
\qquad v\ge1,\quad h_b=t\ge1,\quad
v+\sum_{j=1}^b h_j=a,
\tag{9}
$$

where the intermediate nonnegative runs may be empty. More generally in the following calculation allow $s$ ones before the mark, starting with $s=0$, while $h_b>0$. A long move gives

$$
1^{s+1}X1^{v-1}X1^{h_1}\cdots X1^{h_{b-1}}\bullet 1^{h_b}.
$$

The next $1$ is immediately to the right of the mark and an $X$ precedes it. A regular move has the effect

$$
X1^u\bullet 1^R\ \longmapsto\
\bullet1^{u+1}X1^{R-1},\qquad R\ge1.
\tag{10}
$$

This first interchanges with the next $1$ and then with the preceding $X$. Beginning with the final run $1^{h_b}$, apply (10) successively backwards across the $b$ copies of $X$. At each step there is at least one $1$ to the right of the marker for the next step: the previous interchange has placed one there, and the succeeding run has length $u+1\ge1$. The $b$ regular moves restore the intermediate blocks, yielding

$$
1^{s+1}\bullet\,1^v X1^{h_1}\cdots X1^{h_{b-1}}X1^{h_b-1}.
$$

This entire round of $b+1$ moves has increased $s$ by one and reduced the final run by one. After $t$ such rounds the final run is empty and $s=t$. A final long move places the mark at the very end; the initial run of ones has length $t+1\ge2$. The zero rule then takes the mark to the first position and the resulting word is

$$
\bullet\,1^t X1^{v-1}X1^{h_1}\cdots X1^{h_{b-1}+1}.
\tag{11}
$$

No intervening move has placed the mark in the first position, since $s\ge1$ after the first long move and all backwards regular moves stop at or to the right of the first $X$. Thus this is indeed the first return.

The vector

$$
(v-1,h_1,\ldots,h_{b-1},h_b-1)
$$

has $b+1$ entries, all nonnegative, of sum $a-2$. Equation (11) shows that the first return is right rotation of this vector. Its return length, zero count and long count are

$$
t(b+1)+2,\qquad 1,\qquad t+1.
\tag{12}
$$

After $b+1$ successive returns, with periodic repetitions again allowed, the total length is $(b+1)N$, the zero count is $b+1$, and the long count is $a+2b$.

## 3.3. Exhaustion and both inequalities

For Type H the period $d$ of the gap vector divides $a$; for Type L it divides $b+1$. Because the displayed transformations are actual first returns, the orbit segment accumulated over the full $a$ or $b+1$ returns consists of exactly $a/d$ or $(b+1)/d$ repetitions of the actual orbit. It follows in particular that an orbit with gap period $d$ has length $dN$ and contains exactly $d$ states with the marker first.

There cannot be an additional orbit with no marker-first state. In fact there are exactly $\binom{a+b-1}{b}$ marker-first states, and we have accounted for the full orbits through all of them: the Type H and Type L first-return maps preserve their own respective types and are permutations. For every such orbit there are $N$ times as many total states as marker-first states. Since $\omega$ is a permutation by [1], these disjoint orbits therefore contain altogether exactly (4) states, which is the entire state space.

On any full sequence of moves, let $Z,R,B$ be the numbers of zero, regular and long moves. By the three elementary cases, the two differences between switch count and length are

$$
\begin{aligned}
K_1-L&=(R+(b+1)B)-(Z+R+B)=bB-Z,\\
K_2-L&=(aZ+R)-(Z+R+B)=(a-1)Z-B.
\end{aligned}
\tag{13}
$$

Here $K_i$ denotes the corresponding numerical count (not the set). On the sequence of $a$ returns of Type H these differences are

$$
(a-1)(b-2)-1,\qquad
(a-1)(2a+b-1)-a.
\tag{14}
$$

Both are at least $-1$ for $a,b\ge2$. On the sequence of $b+1$ returns of Type L the differences are

$$
b(a+2b)-(b+1),\qquad b(a-3)-1.
\tag{15}
$$

The former is at least $-1$ for the indicated ranges. The latter is at least $-1$ for $a\ge3$. If $a=2$ the Type L vector consists entirely of zeros, so its period is $1$ and the full sequence repeats the actual orbit $b+1$ times. In this case its second difference $-b-1$ becomes exactly $-1$ on the actual orbit. In the other cases, dividing the full-sequence differences by the positive integer number of repetitions preserves the lower bound $-1$. Thus both phase counts satisfy (1) in every orbit, proving Theorem 1.

This argument provides explicit orbit lengths and counting formulas for this particular family, not just a bound obtained from the global inequality. Both first-return types occur for every $a,b\ge2$ (the weak compositions in (5) and (9) are nonempty). Therefore the examples have at least two orbits, each of size at least $N\ge5$. Such skew diagrams exist for every $N$, for instance $\gamma^c=(N,N-1,\ldots,1)$ and $\alpha=(N-1,N-2,\ldots,0)$ in the $N$ by $N$ rectangle. For $a\ge3,b\ge2$ these include both-phase instances outside the old two-row and two-column results, with ambient Grassmannian parameter $n=2N>10$.

# 4. Exact checks and relation to the literature

The companion standard-library Python verifier independently implements the literal local-esh switches in the reading order of [1], counts nonadjacent switches in both phases, and uses a reverse jeu de taquin slide to return to an inner corner. It checks the first-return formulas (7), (8), (11), (12), the phase counts, and the orbit inequalities for every hook marker-first word in $2\le a,b\le8$. This comprises 24,258 marker-first states whose return segments contain 369,143 states in 3,421 full orbits.

For the detached-row theorem it exhaustively generates ballot semistandard lower states with a mark in diagrams in a 4 by 4 rectangle and between 2 and 10 squares. It tests both $A=\beta'_1$ and $A=\beta'_1+1$ for each of these lower states, using a detached top row added strictly on the right. All 12,744 tests satisfy the exact two state transitions and cost statements, including 4,209 eligible equality cases and 2,163 ineligible equality cases. It also verifies both lower cycles in the table in Section 2.1. The tests illustrate rather than replace the unbounded proofs.

We credit the original paper for the local algorithm (and its correctness), the phase-specific bijections, the global inequality, the factorization into auxiliary permutation cycles (Theorem 5.10), and the already proved special cases: Pieri, fixed points, the Phase 1 theorem for two-row content and the Phase 2 dual for two-column content. Its Corollary 6.6 gives a weaker sum-of-phases inequality per orbit, and the global phase-specific count already proves (1) when there is only one orbit. It reports finite verification for ambient $n\le10$; the short conference version [2] also reports verification for orbits of length at most three. The paper's Proposition 7.6 on hook content concerns skew shapes containing a 2 by 2 square, for which all states are fixed; its nontrivial staircase-ribbon example in Proposition 7.2 is a single-orbit family. The isolated hooks here have no 2 by 2 square and have multiple nontrivial orbits. The detached-row operation applies to arbitrary bottom skew diagrams, not just the examples given in Section 2.1.

The later type B work of Gillespie, Levinson and Purbhoo [3, Section 7.1] restates the orbit-by-orbit type A conjecture and proposes the corresponding conjecture for shifted tableaux, whose proof is not addressed here. Brown and Moran [4] extend the local coswitching algorithm to pairs of arbitrary-size tableaux; we use only the original single-mark algorithm. Targeted title/abstract searches and a bounded GitHub screening did not identify a matching previous result on the particular first-return classification or detached-row reduction. This is a limited priority check, not a claim of absolute priority. The general type A inequality, the type B inequality, and the geometric questions in [1, Section 8] remain outside the scope of this note.

This is an AI-assisted independent research note with internal mathematical and reproducibility checks, not a claim of external peer review or formal journal acceptance.

# References

[1] M. M. Gillespie and J. Levinson, *Monodromy and K-theory of Schubert curves via generalized jeu de taquin*, Journal of Algebraic Combinatorics **45** (2017), 191–243. DOI: <https://doi.org/10.1007/s10801-016-0705-7>. Full author manuscript: <https://arxiv.org/abs/1602.02375v2>, in particular Definitions 3.2 and 3.6, Remark 3.3, Corollaries 4.19 and 4.20, Theorems 5.6 and 5.10, Conjectures 6.1 and 8.1, Theorem 6.7, Propositions 7.2 and 7.6. Numbered references in this note are to the arXiv v2 manuscript.

[2] M. M. Gillespie and J. Levinson, *Monodromy and K-theory of Schubert curves via generalized jeu de taquin*, FPSAC 2016 extended abstract, DMTCS Proceedings, 551–562, especially Section 6. DOI: <https://doi.org/10.46298/dmtcs.6381>. <https://dmtcs.episciences.org/6381/pdf>.

[3] M. Gillespie, J. Levinson and K. Purbhoo, *Schubert curves in the orthogonal Grassmannian*, Discrete & Computational Geometry **69** (2023), 981–1039, Section 7.1, p. 1037. DOI: <https://doi.org/10.1007/s00454-022-00440-6>. <https://par.nsf.gov/servlets/purl/10524842#page=57>, preprint <https://arxiv.org/abs/1903.01673>.

[4] K. M. Brown and D. Moran, *Local algorithms for coplactic switching and evacuation of Young tableaux*, arXiv:2503.11840v1 (2025), abstract. <https://arxiv.org/abs/2503.11840v1>.
