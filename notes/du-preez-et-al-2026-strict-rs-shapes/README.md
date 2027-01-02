---
title: "Two-row, two-column and near-boundary Robinson--Schensted shapes for strict cycle types"
date: "2027-01-02"
---

# Abstract

Du Preez et al. conjectured that, for a cycle type with distinct parts, every partition in an explicit bounding rectangle is a Robinson--Schensted shape of some permutation of that type, with one stated exception (Conjecture 6.1 of [1]). We establish the complete two-row and two-column sectors of this conjecture. We also give a general sufficient criterion for realizing every shape with a prescribed first row or first column, by splitting the cycle lengths into globally distinct segment lengths. This includes every allowable shape on either maximal boundary and, quantitatively, several layers behind the boundary. The constructions use ordered circular words and Greene's theorem. We include an auxiliary all-hook construction in the classical framework of work on unimodal permutations. The general strict-cycle conjecture is not claimed.

# 1. The precise question and results

For a permutation $\pi$ of $[n]=\{1,\ldots,n\}$, let $\operatorname{sh}(\pi)$ be its Robinson--Schensted shape (the partition of $n$ giving the row lengths of its insertion tableau). For a partition $\alpha$ of $n$, let $\mathcal S_\alpha$ be the shapes realized by permutations whose disjoint-cycle lengths are $\alpha$. We work with strict cycle types
\[
 \alpha_1>\alpha_2>\cdots>\alpha_r,\qquad r\geq3,
 \qquad \sum_i\alpha_i=n.
\]
Let $e$ be $1$ if a part of $\alpha$ equals $2$, and $0$ otherwise; let $f$ be $1$ if a part equals $1$, and $0$ otherwise. Put $s=r-f$ and $m=r-e-f$, the respective numbers of parts at least $2$ and at least $3$. In particular $n\geq6$ and $m\geq1$.

The bounding rectangle of [1, Eq. (1.3), Theorem 2.2] in this notation gives the known containment
\[
 \mathcal S_\alpha\subseteq\mathcal B_\alpha
 :=\{\lambda\vdash n:\lambda_1\leq n-s,\quad
                         \lambda'_1\leq n-m\},
\]
where $\lambda'$ denotes the conjugate partition. Conjecture 6.1 of [1, arXiv v1 p. 25] proposes equality if $f=0$ or if $n$ is odd; if $f=1$ and $n$ is even, it proposes precisely the omission of $(n/2,n/2)$. We consider only this conjecture about shapes, not the separate conjectures on tableau colorings or adding fixed points.

The following results specify our scope.

**Theorem 1 (two-row sector).** For every strict type $\alpha$ as above, the possible shapes with at most two rows are exactly
\[
 (n-k,k),\qquad s\leq k\leq\lfloor(n-f)/2\rfloor.
\]
This is the entire conjectured two-row sector.

**Theorem 2 (two-column sector).** The possible shapes with at most two columns are exactly
\[
 (2^k,1^{\,n-2k}),\qquad m\leq k\leq\lfloor n/2\rfloor.
\]
Here exponents signify repeated parts. This is the entire conjectured two-column sector. We prove it constructively for $n\geq16$; the range $n\leq15$ was already verified by the authors of [1], and the companion code checks explicit witnesses for that sector as well.

**Theorem 3 (segment criterion).** The following are sufficient conditions.

- Split every part of $\alpha$ at least $2$ into one or more integer segment lengths, each at least $2$, with all these segment lengths globally distinct, including within each part. Let their total number be $t$. Then every partition $\lambda$ of $n$ with $\lambda_1=n-t$ belongs to $\mathcal S_\alpha$.
- Split every part of $\alpha$ at least $3$ into one or more integer segment lengths, each at least $3$, again with all these lengths globally distinct. Let their total number be $t$. Then every partition $\lambda$ of $n$ with $\lambda'_1=n-t$ belongs to $\mathcal S_\alpha$.

In particular the unsplit lengths satisfy each criterion, giving all partitions on the respective maximal first-row and first-column boundaries of $\mathcal B_\alpha$.

**Corollary 4 (explicit layers).** In the first (respectively second) criterion, use $g=2$ (respectively $g=3$), let $q$ be the number of respective eligible parts (so $q=s$ or $q=m$), and let $a$ be their largest part. If $d\geq1$ and
\[
 a>(d+1)(g+d+2q-3),
\]
then the respective criterion holds with $t=q+d$. For $d=1$, the weaker sufficient condition $a\geq2q+2g-1$ also suffices. Thus the conclusions extend behind the extremal boundary by an explicit number of layers growing with the largest part, for any fixed number of eligible parts.

We also record an explicit construction for the entire allowable hook interval, with the classical prior work on unimodal permutations credited in Section 5.

# 2. The short two-row proof

We use Greene's theorem [3]: the sum of the first $j$ rows of the RS shape is the maximum size of a union of $j$ disjoint increasing subsequences; the corresponding sum of the first $j$ columns is the maximum for decreasing subsequences. Empty subsequences are permitted.

For permutations on ordered disjoint consecutive intervals, their direct sum has the RS shape obtained by adding the component partitions row by row (padding with zeros). Indeed, restricting increasing subsequences to the separate intervals gives the upper bound for all partial row sums in Greene's theorem, and concatenating $j$ chosen optimal increasing subsequences from each interval gives the matching lower bound. The direct sum also has the union of the individual cycle types, since each interval is invariant.

It is known that a single cycle of length $a\geq2$ realizes each two-row shape $(a-j,j)$ for $1\leq j\leq\lfloor a/2\rfloor$ (the cyclic case of [2] or [1, Corollary 3.6]). Also, two distinct odd parts $a,b\geq3$ realize every two-row shape with second-row length in $[2,(a+b)/2]$, by [1, Theorem 1.1]. Its exceptional shape for $(5,3)$ has four rows, so it does not affect this statement. These are entirely prior results.

Pair the odd nontrivial parts arbitrarily, leaving at most one unpaired; form singleton blocks from the even parts and the possible remaining odd part. For each block choose an allowed two-row shape from the preceding intervals. Their lower endpoints add to $s$, and their upper endpoints add to $\lfloor(n-f)/2\rfloor$, since all paired odd lengths have even sum and at most one odd remains. Sums of integer intervals form the whole interval between the endpoint sums. Taking the direct sums accordingly realizes every specified $k$. If $f=1$, append the singleton fixed point as a final interval, adding a box only to the first row.

The old bounding rectangle forces $k\geq s$. Furthermore Goel and Rubinstein-Salzedo [2, Lemma 5.5 of the arXiv version] proved for arbitrary cycle types that a two-row shape of a permutation with $f$ fixed points satisfies $\lambda_1\geq\lambda_2+f$. Hence $k\leq\lfloor(n-f)/2\rfloor$. This proves Theorem 1, in particular crediting the already known obstruction for a single fixed point and a balanced two-row shape.

# 3. Ordered circular words

The device used below is the classical ordering of rotations of circular words, in the framework of Gessel--Reutenauer's necklace correspondence [4] and Steinhardt's signed extension for ascending and descending blocks [5, Theorem 2.3]; see also Archer and Elizalde's signed shifts [6]. We give the needed elementary special case to specify the rank and comparison conventions.

Start with a collection of circular words of prescribed lengths. Each site of a word has an infinite periodic sequence obtained by reading forward from that site. Fix a finite ordered alphabet containing $0$ as its least symbol, and assign a sign $+$ or $-$ to each symbol. Compare two distinct periodic sequences at their first differing symbol, using the usual order if the product of the signs on their common prefix is $+$, and its reverse otherwise. This is a total order on distinct sequences: if the alphabet is represented by $0,1,\ldots,M$, transform each symbol $x$ to $x$ or $M-x$ according as the product of the signs of earlier symbols is positive or negative, then use ordinary lexicographic order on the transformed sequence. At a first difference the prefix signs are the same for both sequences.

Give the sites ranks $1,\ldots,n$ in this order. Let the permutation on ranks map the rank of each site to the rank of its successor around that same circular word. Its cycle type is precisely the circular-word lengths. All sites with a common initial symbol form a consecutive block of positions in its one-line notation. Their successor images increase or decrease within that block according as the symbol has sign $+$ or $-$: deleting the common initial symbol removes its sign from the comparison.

All words used below either contain a unique tag or have the form $0^z1^o$ with $z,o>0$. The latter is primitive because it has just one circular transition from $0$ to $1$, and words of distinct lengths of this form cannot be cyclic rotations of one another. In these cases their infinite rotations are distinct (equality of periodic sequences would give the same least period and identical circular word). When several words contain tags we will take each tag unique globally; each such site sequence has least period its own circular-word length, and two different rotations cannot agree. The only explicitly non-distinct rotations we introduce are of an optional constant word of length two and an optional constant word of length one, on a symbol with negative sign. For ties, rank the first and second sites of the length-two word at the extremes of that constant-sequence block, with the singleton between them if the singleton has the same symbol. The successor map reverses this tied block. Its comparison to external sites is governed by the first-difference rule as before. If just the singleton is present no tie arises. This convention preserves the declared monotonicity within a constant-symbol block.

We use three choices of signs: ordinary order (all positive), order with only $0$ negative, and alternating-position order (every symbol negative). The last two are not the same comparison; in the alternating-position order the first-difference comparison is reversed after an odd number of common symbols, regardless of what those symbols are.

# 4. The full two-column sector

By the rectangle bound, a shape with at most two columns must have the form $(2^k,1^{n-2k})$ with $k\geq m$ and $k\leq\lfloor n/2\rfloor$. For $r\geq3$ one has $n\geq6$ and $n-s\geq2$, so width two presents no further bounding constraint. The conjecture's exceptional balanced two-row partition has width at least three, not two.

We prove all these shapes realizable when $n\geq16$. Write $N=n-2e-f$ for the sum of the $m$ distinct parts at least three, and call these parts the long parts. For each long part $a_i$ choose a primitive circular word
\[
 0^{z_i}1^{o_i},\qquad z_i+o_i=a_i,\quad z_i\geq1,\quad o_i\geq2 .
\]
Use a constant word $11$ for the possible part two and a constant word $1$ for the possible part one. We make one explicit exception to the constant-word choice later. Apply the alternating-position rank construction of Section 3 (both symbols have negative signs).

## 4.1. A rank matching calculation

Let $A$ be the set of images of the zero-start positions, of cardinality $L$, and $B$ the set of images of the one-start positions, of cardinality $H=n-L$. The entire one-line permutation consists of the members of $A$ in decreasing order followed by the members of $B$ in decreasing order. Therefore its increasing subsequences have length at most two; the increasing pairs consist exactly of a member of $A$ followed by a larger member of $B$.

In increasing rank order of the image values $1,\ldots,n$, mark an $A$ value as an opening and a $B$ value as a closing. For $0\leq j\leq n$ put
\[
 D(j)=\#(A\cap[ j])-\#(B\cap[ j]),
\]
with $D(0)=0$. Scan the list in order, matching a closing to a still-unmatched earlier opening when one exists. The number of unmatched closings after a prefix equals the negative of the minimum of $D$ over that prefix (including the empty prefix): a new unmatched closing occurs precisely when no unmatched opening is available, and then the running minimum decreases by one. This also follows immediately by induction on the scanned length. Any matching must leave at least this many closings unmatched, by counting the two symbols in a prefix at which the minimum occurs. Hence the maximum number of disjoint increasing pairs is
\[
 K=H+\min_{0\leq j\leq n}D(j).
\]
Every decreasing subsequence misses at least one member of each of $K$ disjoint increasing pairs, so its length is at most $n-K$. Conversely, at a minimizing threshold $j$, the members of $A$ larger than $j$ followed by the members of $B$ at most $j$ form a decreasing subsequence of length $L-D(j)=n-K$. Each block is decreasing internally and every retained first-block value exceeds every retained second-block value. The longest decreasing subsequence thus has length $n-K$. Since the shape has width at most two, its first-column height $n-K$ identifies it as $(2^K,1^{n-2K})$.

For a given rank value, membership in $A$ or $B$ is precisely the predecessor symbol in its circular word. We now bound the prefix imbalance in the sorted list of rotations.

Consider the zero-start rotations of one long cycle. Index them by their length $j$ of initial zeros ($1\leq j\leq z_i$). Alternating-position comparison orders these run lengths by odd lengths increasing, followed by even lengths decreasing: when two lengths differ, the shorter encounters a $1$ against a $0$ and the comparison is reversed exactly when the shorter length is odd. The only member of this cycle's zero-start rotations whose predecessor is $1$ is the maximal run length $j=z_i$. If $z_i\geq2$ there is a preceding member of run length one with predecessor $0$, so every prefix of these rotations has nonnegative excess of openings over closings. If $z_i=1$ its contribution to a prefix is at least $-1$. Interleaving the separate cycles does not invalidate these per-cycle bounds. With $u=\#\{i:z_i=1\}$ we obtain $D(j)\geq-u$ throughout the initial zero-start block. The optional constant-one sites never occur in that block.

For the one-start rotations of a long cycle, the initial one run lengths instead order by even lengths increasing, followed by odd lengths decreasing: at the first difference the shorter encounters $0$ against $1$. The only rotation of these whose predecessor is $0$ has run length $j=o_i$. Since $o_i\geq2$, the run length one occurs later and has predecessor $1$. Thus every suffix of this cycle's one-start rotations has at least as many closings as openings. Constant-one sites add only closings. By interleaving, every suffix within the one-start block of all rotations has that property. Since $D(n)=L-H$, this means $D(j)\geq L-H$ throughout the one-start block.

It follows that when
\[
 L\leq H\qquad\text{and}\qquad H-L\geq u,
\]
all prefixes have $D(j)\geq L-H$, with equality at the end, so $K=L$. We shall prescribe $L=k$ using this criterion, with a refinement for the balanced case.

## 4.2. Allocating the number of zeros

We have $n\geq4m$: for $m\geq3$ the distinct long parts give
\[
 N\geq 3+4+\cdots+(m+2)=m(m+5)/2\geq4m;
\]
for $m\leq2$ this follows from $n\geq16$. Let $\delta_3$ equal one if a part equals $3$, zero otherwise. For
\[
 m\leq k\leq2m-\delta_3
\]
choose $z_i$ in $\{1,2\}$, with the part three (if present) forced to $z_i=1$, so that their sum is $k$. All integer sums in the displayed interval occur. Then $u=2m-k$, while $H-L=n-2k\geq2u$, and the preceding matching criterion applies.

For the higher range choose $2\leq z_i\leq a_i-2$ for all long parts except the possible part three, which still uses $z_i=1$. The available sums form the interval
\[
 [2m-\delta_3,\ N-2m].
\]
Here $u=\delta_3$. For any available sum $k$ with $2k<n$, the condition $n-2k\geq u$ follows. It also follows at $2k=n$ if $\delta_3=0$.

The upper endpoint $N-2m$ is at least $\lfloor n/2\rfloor$ except in one case. To see this, the exact inequality is equivalent to
\[
 N-4m\ \geq\ 2e+f-(n\bmod 2).
\]
For $m\geq4$ the minimum sum bound gives $N-4m\geq m(m-3)/2\geq2$. If $2e+f=3$ and $n$ is even, then $N-4m$ is odd and hence is at least three, which covers the only case when the right side exceeds two. For $m\leq2$, we have $N\geq n-3\geq13$, so the inequality holds. For $m=3$, the same $N\geq13$ implies the inequality unless $N=13$, $e=f=1$, in which case $n=16$ and the long parts must be $6,4,3$. In that exceptional case the higher range still covers through $k=7$.

The remaining general case is $2k=n$ with $\delta_3=1$ (outside the just-noted exception). In this case $n\geq4m+2$: if $m\geq4$ the distinct-long-parts bound gives it, and if $m\leq3$ it follows from $n\geq16$. The largest long part $a_*$ is at least six, since otherwise the sum of all distinct parts is at most $1+2+3+4+5=15$. Use the higher-range allocation, but require $z_*\geq4$. This is possible because the lower endpoint for the sum rises to $2m+1\leq n/2$, while the upper endpoint is unchanged (the largest has $a_*-2\geq4$). All intermediate integer sums are available.

We claim now that every zero-block prefix has nonnegative imbalance even with the part three. Its sole zero-start rotation begins $011011\cdots$ and has predecessor $1$. The designated largest cycle's zero-start rotation of run length one, with predecessor $0$, is earlier than this rotation: if $o_*>2$ compare after the common $011$ (odd prefix, so the larger next symbol comes earlier); if $o_*=2$, compare after the common $0110$ (even prefix, so the designated larger zero run comes earlier). Also the designated cycle's zero-start rotation of run length three, with predecessor $0$, precedes its own unique predecessor-$1$ rotation of run length $z_*\geq4$, by the odd-run ordering. Thus we may pair the part-three closing with the designated run-one opening and the designated closing with its run-three opening. All other long cycles have $z_i\geq2$, and each of their unique zero-start closings can be paired with its own run-one opening. These are distinct earlier openings, so no zero-block prefix has negative imbalance. The suffix argument for one-start rotations is unchanged. Since $L=H$, we have $\min D=0$ and $K=L=k$ in this balanced case.

Finally let $\alpha=(6,4,3,2,1)$, $n=16$, and $k=8$. Use words $0^21^4$, $0^21^2$, $01^2$ for the respective long parts, but the constant **zero** words $00$ and $0$ for the parts two and one. We have $L=H=8$, with three additional zero-start openings. The run-one rotations with predecessor zero from parts six and four are both earlier than the part-three predecessor-one rotation (the same respective comparisons $011$ and $0110$ as before); the constant-zero rotations lie after the finite odd run lengths but before the finite even run lengths. In particular these three additional openings precede the two predecessor-one rotations with run length two. Hence the zero-block prefix imbalance stays nonnegative. The same one-block suffix argument still applies, since all its sites come from the long words with $o_i\geq2$. The tied constant-zero block is ordered as in Section 3. We again obtain $K=8$.

This proves existence for every required $k$, for all strict $\alpha$ of size at least sixteen. The smaller sizes are within the original verification of [1, immediately preceding Conjecture 6.1]. For completeness, the companion verifier obtains explicit two-column witnesses in every strict type in those sizes as well by a finite rotation search, with the single additional explicit witness
\[
 [4,2,6,5,1,3]\quad\text{of type }(3,2,1)\text{ and shape }(2,2,2).
\]
The original bounding rectangle supplies the converse. This completes Theorem 2.

# 5. Auxiliary hook construction

The hook interval in the box, with $\lambda=(n-b,1^b)$, is
\[
 s\leq b\leq n-m-1.
\]
We describe an explicit realization within the classical theory of unimodal permutations, not a new general enumeration result. Gannon [7] studied their cycle structures, and Thibon [8, especially §4.1, Theorem 4.1] already gives the generating polynomial for unimodal permutations by cycle type and position of the maximum. A decreasing-then-increasing permutation (a valley, used here) is conjugate by the reversal permutation to an increasing-then-decreasing one (a peak), with the same cycle type and the same hook shape. Thus the prior result applies directly to this setting. The following explicit choices also illustrate the signed rotation device.

First omit the optional part one, let $N_0=n-f$, and let the $s$ nontrivial parts be $a_1>\cdots>a_s\geq2$. We have $s\geq2$. Use circular words $0^{z_i}1^{a_i-z_i}$ with $1\leq z_i<a_i$, comparing rotations with only the symbol zero negative. Put $L=\sum_i z_i$. The permutation decreases on its zero-start positions and increases on its one-start positions. The least rotation begins with $01$, since every other rotation beginning $00$ is later (the common initial zero reverses the next comparison). Among such rotations the longest initial sequence of ones after the zero takes priority, because the comparison remains reversed while these ones agree. The rotation is the final zero of its cycle's zero run. Its predecessor symbol is $1$ if that cycle's $z_i=1$, and $0$ otherwise.

Consequently the entry of rank one is at position $L+1$ in the first case (the first of the increasing block), or at position $L$ in the second (the last of the decreasing block). The permutation is therefore a valley strictly decreasing up to its minimum and strictly increasing after it. If the minimum is at position $b+1$, its longest increasing and decreasing subsequences have lengths $n-b$ and $b+1$ (using the current total size for $n$). These first-row and first-column statistics already exhaust all boxes of a hook, so its RS shape is $(n-b,1^b)$. In the construction with size $N_0$, we have $b=L$ if the least rotation's predecessor is $1$, and $b=L-1$ otherwise.

We realize the whole required interval as follows.

* Take $z_1=1$ for the strictly largest part, and allow $1\leq z_i\leq a_i-1$ for all others. The longest one run belongs uniquely to the largest part; the predecessor is $1$. Hence $b=L$ runs through every integer in $[s,N_0-a_1-s+2]$.
* If there is no part two, allow $2\leq z_i\leq a_i-1$ for all parts. The predecessor of the least rotation is $0$, so $b=L-1$ runs through $[2s-1,N_0-s-1]$. If there is a part two, give it $z_i=1$ and allow $2\leq z_i\leq a_i-1$ for every other part. A non-two part provides the least rotation even if the maximum one-run length is one: against the part-two rotation, a non-two part with a one-run of length one has a longer zero run; after the common prefix $010$ the count of zeros is even, so the longer zero run comes earlier. Thus the predecessor is again $0$, giving $[2s-2,N_0-s-1]$.
* The intervals meet or are adjacent. Without a part two, $N_0-a_1\geq3(s-1)$ implies $N_0-a_1-s+2\geq2s-1$. With a part two, $N_0-a_1\geq2+3(s-2)$ implies $N_0-a_1-s+2\geq2s-2$.
* If there is a part two, the additional extreme $b=N_0-s$ is supplied by choosing the word $00$ for that part and $z_i=a_i-1$ for all other parts. The constant-zero pair is ranked with reversal of its ties. The least rotation still begins with $01$ on a non-two part, with predecessor zero. The zero count is $N_0-s+1$, giving the claimed extreme.

This realizes $b$ from $s$ through $N_0-s+e-1$ without the fixed point. To add the optional fixed singleton, either take the constant word $1$, which adds a site to the end of the one-start block without changing $b$, or take the constant word $0$, which adds a site to the zero-start block and increases $b$ by one. The least rotation is unchanged, since it begins $01$, and its predecessor symbol is unchanged. If the fixed-zero site ties the two constant-zero sites, place it between them as specified in Section 3, and reversal is preserved. The resulting interval is precisely $[s,n-m-1]$. This is the desired auxiliary hook realization.

# 6. Globally distinct segments and Greene layers

We first record why one large monotone block can leave an arbitrary shape on a small remaining set. In a permutation word on $n_0$ letters, suppose there is a prefix of $G=n_0-t$ letters (the good block) that is increasing, followed by a suffix of $t$ letters (the bad block) of relative-order permutation $\beta$. Suppose at least $t$ distinct good entries exceed every bad entry. Then for every $j\geq1$, the maximum size of a union of $j$ disjoint increasing subsequences is
\[
 G+\sum_{i=1}^{j-1}\operatorname{sh}(\beta)_i.
\]
The lower bound is given by the good block itself and optimal disjoint increasing subsequences of the bad block. For the upper bound, if at least one of the $j$ subsequences is wholly good (including empty), at most $j-1$ of them contain bad entries, so the bound follows by restricting to the bad block and applying Greene. If all of them contain bad entries, none can contain any of the specified $t$ large good entries, which precede every bad entry but exceed them. The union then has size at most $n_0-t=G$. By Greene's theorem the full RS shape is therefore
\[
 (G,\operatorname{sh}(\beta)).
\]
We also have the exact decreasing variant: if the good block is decreasing and at least $t$ of its entries are smaller than every bad entry, then the conjugate shape is $(G,\operatorname{sh}(\beta)')$. The identical argument uses decreasing subsequences.

## 6.1. Row layers

Take a splitting as in the first part of Theorem 3. Omit the optional fixed point for the moment. For each nontrivial part, choose an arbitrary cyclic ordering of the assigned segment lengths. Replace each segment of length $\ell$ by the word consisting of $\ell-1$ zeros followed by a positive tag. Use globally distinct tags $1,\ldots,t$ in an order to be specified; concatenate the segments in their declared cyclic order to form the circular word of that part. Apply ordinary lexicographic rank ordering (all signs positive). Each circular word containing unique tags is primitive and all rotations are distinct, as in Section 3.

The good positions (zero-start sites) form an increasing prefix of length $G=n-f-t$, and the bad positions (tag-start sites) are the remaining $t$ positions. All tag rotations are images of the good sites immediately preceding their tags, and they are larger in rank than every bad image: the successor of each tag begins with a zero, since every segment has length at least two. These are the required $t$ protected good entries.

The successor of a tag-start site is the initial zero of the next segment on its circular word. Different next segments have different initial zero-run lengths $\ell-1$, by global distinctness. Their relative order in ordinary lexicographic comparison is therefore independent of the tag labels (the longer initial zero run comes earlier). The next-segment map from tag sites to segments is a bijection. Thus there is a fixed relative rank among all bad images, independent of the assignment of numerical labels to the tags. Choosing the order of the tags, which is precisely the order of the bad positions, allows any prescribed relative-order permutation $\beta$ of the bad images. For any partition $\mu$ of $t$, pick a permutation $\beta$ of shape $\mu$; for example, the direct sum of decreasing blocks whose lengths are the columns of $\mu$ has shape $\mu$, by the row-sum property in Section 2.

The preceding Greene argument gives shape $(n-f-t,\mu)$, and the cycles are exactly the original nontrivial parts. If $f=1$ append a fixed singleton, increasing only the first row by one. This produces every partition $(n-t,\mu)$ as asserted. The condition that segments have length at least two guarantees $n-f-t\geq t$, so the displayed first row is no shorter than the tail.

## 6.2. Column layers

Now split the parts at least three as in the second criterion. Use the same words of zeros followed by unique positive tags, but use signed ordering with zero negative and each tag positive. Add the possible transposition as a constant word $00$ and the possible fixed point as $0$, reversing their tied block as specified. There are $t$ bad tag-start positions, and all other positions form the good prefix. In this case the good block is decreasing, with length $G=n-t$.

Each bad image begins with the next segment's run of at least two zeros. The rotations of different such images have distinct initial zero-run lengths, so their rank ordering is independent of the tag assignment: at the first difference the shorter run has a positive symbol versus zero, and the order is reversed precisely when the shorter zero-run length is odd. The bad positions again can be ordered arbitrarily by assigning the tags. For each segment, its rotation beginning with exactly one zero followed by its tag is an image of the preceding zero-start site (this preceding site exists because the segment has length at least three). That rotation is smaller than all bad images, since the common first zero reverses the comparison of the positive tag with the second zero of each bad image. These give the $t$ protected good entries, all before the bad block. The decreasing version of the Greene argument now yields conjugate shape $(n-t,\operatorname{sh}(\beta)')$. Choosing the relative order $\beta$ as desired realizes every conjugate partition with first part $n-t$. This proves the second criterion and completes Theorem 3.

For the special case of unsplit lengths, strictness of the original type gives the required distinctness without any further condition.

# 7. A quantitative arithmetic sufficient condition

Fix $g$ equal to two or three, the corresponding number $q$ of eligible parts, and their largest part $a$. The eligible parts are distinct. To realize $t=q+d$ under either criterion it suffices to split the largest part into $d+1$ distinct lengths at least $g$, avoiding all of the other $q-1$ eligible lengths; keep the other lengths unsplit.

Let $B=g+d+2q-3$ and suppose $a>(d+1)B$. The integer interval $[g,B]$ has $d+2q-2$ elements. First choose any $d-1$ distinct members of it avoiding the other $q-1$ eligible lengths; enough elements remain. For the last small member $x$ we must avoid the already chosen $d-1$ lengths, the other $q-1$ eligible lengths themselves, and the at most $q-1$ values for which $a-x$ minus the sum of the already chosen lengths is one of those other eligible lengths. These are at most $d+2q-3$ prohibited values in total, so an admissible $x$ exists. The final remainder, $a$ minus the sum of all $d$ small lengths, exceeds $B$ by the assumed inequality. It is therefore distinct from them and avoids the other original eligible lengths by the choice of $x$. This gives the stated globally distinct split.

For $d=1$ we sharpen this test directly. Choose $x$ in the integer interval $[g,a-g]$, which has $a-2g+1$ members. At most $2(q-1)$ choices make either $x$ or $a-x$ equal another eligible part, and at most one choice makes them equal one another. If $a\geq2q+2g-1$, the interval contains at least $2q$ choices, strictly more than the number excluded. Such a split exists. These arithmetic constructions, together with Theorem 3, prove Corollary 4.

# 8. Scope, literature and exact checks

The direct-sum argument in Section 2 draws on the previously solved one-cycle and two-cycle cases. In particular the exclusion of a balanced two-row shape when there is exactly one fixed point is already a special case of [2, Lemma 5.5], not a new negative result. The two-column proof supplies the positive realizations throughout the remaining unbounded strict-type sector; the small range $n\leq15$ is due to the original authors' verification. The ordered circular words are classical constructions [4--6]. The matching calculation, choices of zero counts, and segment rank assignment combined with Greene's theorem address the prescribed RS shapes rather than only descent sets or block monotonicity. The hook construction is deliberately auxiliary in view of the prior cycle enumerators of unimodal permutations [7, 8]; in particular [8, §4.1] already enumerates those permutations by cycle type and maximum position.

A targeted current literature and public research-title search did not locate an exact earlier statement of the new constructive shape sectors of Theorems 2--3 or the layer criterion. A public formal-paper collection includes a definition of the strict-type conjecture, not a claimed solution. These checks do not establish absolute priority. We make no claim on the full strict conjecture, on non-strict types in general, or on Conjectures 6.2, 6.5 and other problems of [1].

The companion standard-library Python verifier computes actual cycle types and the insertion shape by row insertion. It checks the two-row endpoint-sum arithmetic for all strict types with at least three parts through $n=28$ (using the prior small-cycle shape theorems as in Section 2). For two columns it checks actual witnesses for each eligible pair of type and shape through $n=28$, separating the old finite range $n\leq15$ and the new constructive range $n\geq16$. It checks the auxiliary hook construction through $n=24$, and both segment-layer constructions through $n=22$ for every unsplit or single-split eligible collection of globally distinct lengths and every tail partition, as well as examples of the general arithmetic strip splitting. The exact finite computations are illustrations and implementation checks, not a replacement for the unbounded arguments. This is an AI-assisted research note with independent internal mathematical review, not an externally refereed publication.

# References

[1] M. Du Preez, W. Q. Erickson, J. Feigert, M. Hunziker, J. Meddaugh, M. Minyard, K. Rosengartner and M. R. Sepanski, *Robinson--Schensted shapes arising from cycle decompositions*, Journal of Combinatorial Theory, Series A **222**, 106180 (2026). [DOI](https://doi.org/10.1016/j.jcta.2026.106180); [arXiv:2412.18058v1](https://arxiv.org/abs/2412.18058v1), Theorem 1.1, Theorem 2.2, Corollary 3.6, Conjecture 6.1. The arXiv version lists the last two authors in the opposite order.

[2] A. Goel and S. Rubinstein-Salzedo, *RS-complete cycle types*, Australasian Journal of Combinatorics **89**, 215--233 (2024). [arXiv:2301.07216](https://arxiv.org/abs/2301.07216), especially Lemma 5.5 in the arXiv version.

[3] C. Greene, *An extension of Schensted's theorem*, Advances in Mathematics **14**, 254--265 (1974). [DOI](https://doi.org/10.1016/0001-8708(74)90031-0).

[4] I. M. Gessel and C. Reutenauer, *Counting permutations with given cycle structure and descent set*, Journal of Combinatorial Theory, Series A **64** (2), 189--215 (1993). [DOI](https://doi.org/10.1016/0097-3165(93)90095-P).

[5] J. Steinhardt, *Permutations with ascending and descending blocks*, Electronic Journal of Combinatorics **17** (1), Research Paper R14 (2010). [DOI](https://doi.org/10.37236/286), [arXiv:0908.4347v2](https://arxiv.org/abs/0908.4347v2), Theorem 2.3.

[6] K. Archer and S. Elizalde, *Cyclic permutations realized by signed shifts*, Journal of Combinatorics **5** (1), 1--30 (2014). [DOI](https://doi.org/10.4310/joc.2014.v5.n1.a1), [arXiv:1304.7790](https://arxiv.org/abs/1304.7790).

[7] T. Gannon, *The cyclic structure of unimodal permutations*, Discrete Mathematics **237**, 149--161 (2001). [DOI](https://doi.org/10.1016/S0012-365X(00)00368-X), [arXiv:math/9906207](https://arxiv.org/abs/math/9906207).

[8] J.-Y. Thibon, *The cycle enumerator of unimodal permutations*, Annals of Combinatorics **5**, 493--500 (2001). [DOI](https://doi.org/10.1007/s00026-001-8024-6), [arXiv:math/0102051](https://arxiv.org/abs/math/0102051), §4.1 and Theorem 4.1.
