---
title: "A divisor obstruction for asymmetric odd circulant digraphs"
date: "2 January 2027"
---

# Abstract

Conjectures 1.3 and 1.4 of Aaronson, Groenland and Johnston (2021) concern pairs of cyclic covering checks over the binary field and the equivalent parity property of Cayley digraphs on odd cyclic groups of order not divisible by seven. Write $D=|A\setminus(-A)|$ for the number of asymmetric outgoing generators of a loopless Cayley digraph with connection set $A$. We prove that any nonsymmetric digraph satisfying the parity property descends to a divisor $m$ of the original order with an oriented connection set of $a$ unit generators, an even directed girth $g$, and
$$
10\le a\le D,\qquad 4\le g\le a,\qquad
(g-1)a+g-2\le m<ga,\qquad m>43;
$$
both $a$ and $g$ are even. If $m$ is prime, the previously known prime-order reduction restricts $g$ to $4$ or $6$. In particular, the conjectures hold when $D\le8$, with no restriction on the number of bidirectional generators, and when the least prime divisor of the original order is at least $6D$. The latter is an unbounded composite-order family allowing an unbounded asymmetry count. The proof combines odd-fibre parity quotients, Gallai's three-colour decomposition, an extension of the original shortest-cycle argument, an additive isoperimetric theorem, and exact certificates for two small residual cases. This is a partial result on the stated conjectures, not a general determination of the maximum codimension of a cyclically covering subspace.

# 1. Problem and result

Let $C_n=\mathbb Z/n\mathbb Z$, written additively. For a subset $A\subseteq C_n\setminus\{0\}$ let $G(C_n,A)$ be the digraph having the arc $u\to v$ precisely when $v-u\in A$. Both opposite arcs may occur, but loops are excluded. Call $A$ **symmetric** when $A=-A$, and call it **oriented** when $A\cap(-A)=\varnothing$. Thus a symmetric connection set gives a bidirected ordinary graph.

A subset $X\subseteq C_n$ is a bad set if its cardinality is odd and every vertex in the induced digraph on $X$ has odd outdegree within $X$. Say that $A$ is good if no bad set exists. The handshaking lemma implies that every symmetric $A$ is good.

In their paper [1, Conjecture 1.4], Aaronson, Groenland and Johnston conjecture the converse for odd $n$ with $7\nmid n$. This is equivalent to their Conjecture 1.3: for $e=(0,1,\ldots,1)\in\mathbb F_2^n$, if for every binary vector $x$ some cyclic shift of $x$ has scalar product zero with both $e$ and $v$, then $v_i=v_{-i}$ for every $i$. Testing a unit coordinate vector shows $v_0=0$, and [1, Proposition 4.1] gives the equivalence using $A=\{i:v_i=1\}$. The conjectures themselves do not assert a bound on the outdegree.

Define
$$
D(A)=|A\setminus(-A)|.
$$
This counts exactly one generator from each unordered opposite pair for which only one of the two directions occurs. Bidirectional pairs do not contribute. A good connection set has even cardinality: otherwise the entire odd-order digraph is bad. Consequently $D(A)$ is also even for a good connection set.

**Theorem 1 (divisor obstruction).** Suppose $n$ is odd, $7\nmid n$, and $A$ is good but nonsymmetric. There exist a divisor $m$ of $n$, a good oriented set $B\subseteq C_m\setminus\{0\}$ consisting entirely of units modulo $m$, its cardinality $a=|B|$, and the directed girth $g$ of $G(C_m,B)$, with all of the following properties:
$$
\begin{gathered}
m>43,\qquad 10\le a\le D(A),\qquad a\equiv g\equiv0\pmod 2,\\
4\le g\le a,\qquad (g-1)a+g-2\le m<ga\le a^2.
\end{gathered}
$$
In particular $m<a^2$. If $m$ is prime, then $g\in\{4,6\}$.

**Corollary 2 (bounded asymmetry).** For every odd $n$ with $7\nmid n$, every connection set with $D(A)\le8$ is good if and only if it is symmetric.

**Corollary 3 (rough orders).** For $n>1$ odd with $7\nmid n$, let $p_{\min}(n)$ denote the least prime divisor of $n$. If $p_{\min}(n)\ge6D(A)$, then $A$ is good if and only if it is symmetric.

Theorem 1 also gives a direct finite-divisor test for any fixed $D$: if no divisor $m>43$ of $n$ belongs to one of the intervals
$$
[(g-1)a+g-2,\;ga-1]
$$
for even $10\le a\le D$ and even $4\le g\le a$, restricting $g$ to $4$ or $6$ for prime $m$, then every good $A$ on $C_n$ with $D(A)\le D$ is symmetric.

This is not a bound on the total number of arcs. For example, take $n=p^2$ as $p$ ranges over primes at least $61$, and choose any even number $D\le p/6$ of opposite generator pairs to be one-way, with arbitrary choices of bidirectional or absent arcs on all other pairs. Corollary 3 applies regardless of their number. Thus the composite orders and the possible number of asymmetric pairs are unbounded.

# 2. Odd parity quotients and restriction to units

There are three operations on a good set.

First, the complement $A^c=(C_n\setminus\{0\})\setminus A$ is good and $D(A^c)=D(A)$. Indeed, on a set of odd cardinality $s$, the complement changes each outdegree $r$ to $s-1-r$, leaving its parity unchanged.

Second, for every subgroup $H$ of $C_n$, the induced Cayley digraph on $H$ has connection set $A\cap H$. It is good, and its asymmetry count is at most $D(A)$. If an asymmetric difference $u$ is not a unit modulo $n$, the subgroup generated by $u$ is proper and its restriction is nonsymmetric.

Third, there is a quotient that preserves parity, even when $A$ is not a union of cosets. For a subgroup $H$, let $\pi:C_n\to C_n/H$ be the quotient map, and set
$$
Q_H(A)=\{q\in C_n/H:\ |A\cap\pi^{-1}(q)|\equiv1\pmod2\}.
$$
The zero coset is absent from $Q_H(A)$: the induced graph on $H$ is good, its order is odd, and its outdegree $|A\cap H|$ must therefore be even. The quotient is loopless.

Suppose a subset $T$ of $C_n/H$ is bad in the quotient. The set $X=\pi^{-1}(T)$ has cardinality $|T||H|$, which is odd. For any $x\in X$ with $\pi(x)=s$, its number of outgoing neighbours in $X$ is
$$
\sum_{t\in T}|A\cap\pi^{-1}(t-s)|.
$$
This is odd by the quotient assumption. Therefore $X$ is bad in the original. It follows that $Q_H(A)$ is good whenever $A$ is good.

Furthermore,
$$
D(Q_H(A))\le D(A).
$$
For an asymmetric quotient pair $\{q,-q\}$ the two coset counts have unequal parity. Were every original pair $\{u,-u\}$ lying over this quotient pair bidirectional or absent, the two counts would be equal. Thus at least one original opposite pair over it is asymmetric. Different quotient pairs use disjoint original pairs, proving the inequality.

Consider all good nonsymmetric connection sets reachable from a fixed good nonsymmetric $A$ by a finite sequence of these three operations, keeping only good nonsymmetric sets at each stage, and identifying subgroups and quotients with their cyclic groups. The original set is among them. Choose one of minimum order $m$. Every order encountered divides $n$, no operation increases the asymmetry count, and $m$ is odd with $7\nmid m$. In particular, every asymmetric generator of a minimum-order set is a unit. We next show that, after a possible complement of this chosen set, it is oriented.

# 3. Elimination of mixed bidirectional and absent types

Colour each unordered pair of distinct vertices of the complete graph on $C_m$ by its type in the digraph: bidirectional, absent, or asymmetric.

There is no triangle with all three types. Indeed, suppose one pair is bidirectional, a second absent, and the remaining pair asymmetric. The asymmetric pair joins one end of the bidirectional pair to the third vertex. Depending on its direction, all three vertices have odd outdegree or all three have odd indegree in the induced digraph. In the latter case negate all three labels: for any arc $u\to v$ the arc $-v\to -u$ exists, so negation exchanges indegrees and outdegrees. In either case there would be a bad set. This uses the same forbidden triangle as the original prime-order reduction [1, Lemma 4.3].

If all three colours occur, use the classical Gallai fact that some colour spans a disconnected graph in a complete edge-colouring without rainbow triangles using at least three colours [2, Lemma A]. Fix such a colour. The connected components of its colour graph are exactly the cosets of the subgroup $H$ generated by its symmetric set of differences. The subgroup is nontrivial because that colour occurs, and proper because the colour graph is disconnected.

The cross types between any two different cosets of $H$ are uniform. To see this, fix a vertex in one coset and follow a path of the disconnected colour inside the other coset. Both edges from the fixed vertex to the endpoints of any path edge have types different from that path colour; if these two types were different, the triangle would be rainbow. Thus they are equal along the path. Repeating in the first coset proves uniformity for the whole pair of cosets.

If an asymmetric difference belongs to $H$, the restriction to $H$ is good and nonsymmetric, contradicting minimal order. Otherwise some cross-coset type is asymmetric, since the considered set is nonsymmetric. Let its pair of quotient cosets have difference $q$ and $-q$. Every one of the $|H|$ differences in the fibre over $q$ has exactly one of its two orientations present. Therefore
$$
|A\cap\pi^{-1}(q)|+|A\cap\pi^{-1}(-q)|=|H|
$$
for the connection set under consideration. (Uniformity is of the type, not of the orientation.) The right hand side is odd; the two parities differ, so $Q_H(A)$ is a smaller good nonsymmetric set, a contradiction.

It follows that the minimum-order digraph cannot use all three types. Since it is nonsymmetric, the asymmetric type occurs. If the bidirectional type is absent the connection set is already oriented; if the absent type is missing the complement is oriented. The complement is again a reachable minimum-order good nonsymmetric set. From now on denote this oriented set by $B\subseteq C_m$. All members of $B$ are units, as proved in Section 2, and
$$
a=|B|=D(B)\le D(A).
$$
Here $a$ is even and at least two.

There is a further exclusion. The set $B$ cannot be periodic under a nonzero subgroup $H$: that would mean $B+H=B$. Such a subgroup is proper, as $B$ is neither empty nor the whole group. The set $B$ is a union of full cosets, none the zero coset because every element of $B$ is a unit and $H$ is proper. Since $|H|$ is odd, the parity quotient exactly corresponds to the occupied cosets. It is a nonempty oriented connection set (opposite occupied cosets would violate orientation) and is therefore nonsymmetric. This again contradicts minimum order.

# 4. The shortest directed cycle and additive growth

Let $g$ be the shortest directed cycle length of the oriented Cayley digraph on $C_m$ with connection set $B$. A directed cycle exists since any member of $B$ is a unit and generates a directed closed walk. A shortest directed cycle is induced, since any additional directed arc between two nonconsecutive vertices or any reverse arc would create a shorter cycle. It has odd outdegree one at each vertex. So goodness and orientation imply that $g$ is even and $g\ge4$.

Put $S=B\cup\{0\}$. Throughout, $tS$ denotes the sumset consisting of sums of $t$ elements of $S$, repetition allowed. A nonempty sum of at most $g-1$ members of $B$ cannot vanish, because it would describe a closed walk containing a directed cycle of length at most $g-1$. In particular, the following bound will be used as (1):
$$
(g-2)S\ \cap\ (-B)=\varnothing,
\qquad |(g-2)S|\le m-a.
$$

## 4.1. Every shortest cycle sees every vertex

We give the needed extension of [1, Lemma 4.6] from prime order to the unit-generator case at arbitrary odd order.

Fix the vertex set $C$ of a shortest directed cycle. For a vertex $x$ outside $C$, exactly one incidence with $C$ is impossible. If it is an arc from $x$ to the cycle, $C\cup\{x\}$ has odd cardinality and all outdegrees are odd; the opposite orientation yields odd indegrees everywhere and negation gives a bad set.

Suppose $x$ has no incidences with $C$. Write the consecutive differences of the cycle as $b_1,\ldots,b_g$ in $B$; they sum to zero. Every ordering of these $g$ differences gives a shortest directed cycle, since any repeat of a proper partial sum would yield a shorter directed closed walk. Interchanging two adjacent differences changes at most one cycle vertex. If $x$ were the changed-in vertex, it would be adjacent to one of the unchanged endpoints of the two-step path, contradicting its zero incidence with the old cycle. Otherwise the incidence count with $x$ can increase by at most one, since the digraph is oriented and only one vertex changes. It cannot become exactly one, by the previous paragraph. Therefore zero incidence persists under each adjacent interchange.

Move the first difference $b_1$ to the last position by consecutive interchanges, keeping the starting vertex fixed. The resulting vertex set is $C-b_1$: its vertices are the partial sums of $b_2,\ldots,b_g,b_1$, with the same initial vertex, and the sum of all differences is zero. Start the translated cycle at the translate of the original first vertex, so the first difference is again $b_1$, and repeat the operation. Zero incidence persists for all translates $C-kb_1$. But $b_1$ is a unit, and these translates cover $C_m$. The vertex $x$ must eventually belong to such a cycle, which was shown impossible. This contradiction proves that every outside vertex has at least two incidences with $C$.

The vertices of $C$ themselves have exactly two incidences within $C$. Each cycle vertex has $a$ outgoing and $a$ incoming arcs in the full graph, all to distinct other vertices for the two directions. Count incidences of arbitrary vertices with $C$ in these two ways:
$$
2m\le 2ga.
$$
Because $m$ is odd and $g$ is even, equality is impossible, hence we have (2):
$$
m<ga.
$$

## 4.2. Arithmetic progressions are impossible at the minimum order

Suppose $S$ is an arithmetic progression. Its difference generates the entire group since $S$ contains zero and a unit. Zero must be an endpoint: otherwise the two opposite nonzero differences adjacent to zero in the progression would both belong to $B$, violating orientation. After a multiplication by a unit we can write
$$
B=\{1,2,\ldots,a\}\pmod m.
$$
Here $a$ is positive and even, and this scaling is a digraph isomorphism. In this graph the shortest cycle length is
$$
g=\left\lceil\frac{m}{a}\right\rceil.
$$
Indeed, a positive integer sum of $k$ steps, each at most $a$, cannot reach a positive multiple of $m$ if $ka<m$, whereas $m$ is a sum of exactly $\lceil m/a\rceil$ steps between one and $a$. The resulting closed walk gives the reverse bound. Goodness implies that $g$ is even.

Let $\ell=g+1$, an odd number. Take $\ell$ cyclic gaps initially alternating $a/2+1,a/2,a/2+1,\ldots,a/2+1$. All adjacent gap sums are greater than $a$, including the pair across the wrap. Their total is
$$
L=\frac{(a+1)\ell+1}{2}.
$$
For $a\ge4$ and $g\ge4$, or for $a=2$ and $g\ge6$, one has $g(a-1)\ge3a$. This gives
$$
L\le a(g-1)+1\le m\le a\ell.
$$
The only remaining case $a=2,g=4$ would force $m=7$ since $m$ is odd; it is excluded by hypothesis.

Increase individual gaps, not exceeding $a$ each, until the total is exactly $m$. This is possible because their initial total is at most $m$ and the maximum total is $a\ell$. Moreover, all adjacent gap sums remain greater than $a$. The successive partial sums before the final return now give $\ell$ distinct vertices of $C_m$, with an arc from each to its successor. Every other forward cyclic distance between these vertices is a sum of at least two consecutive gaps and is greater than $a$. In particular there are no additional arcs, including reverse arcs. This is an odd induced directed cycle, contradicting goodness.

Thus $S$ is not an arithmetic progression.

## 4.3. Isoperimetric growth

For a generating set $S$ containing zero in a finite group, define its second isoperimetric number when there exists a set $Y$ with $|Y|\ge2$ and $|Y+S|\le m-2$:
$$
\kappa_2(S)=
\min_{\substack{|Y|\ge2\\|Y+S|\le m-2}}\bigl(|Y+S|-|Y|\bigr).
$$
The existence condition is called 2-separability. We use the following established theorem of Hamidoune, Serra and Zémor [3, Theorem 14 in the cited arXiv version]: for a generating 2-separable set $S$ containing zero in a finite abelian group, if every nonzero element of $S$ has order at least $|S|$ and $\kappa_2(S)\le |S|-1$, then $S$ is an arithmetic progression or $S\setminus\{0\}$ is periodic under a nontrivial subgroup.

Our $S$ is generating, all its nonzero elements have order $m\ge |S|$, and it is 2-separable: take $Y=S$ since $g-2\ge2$ and (1) gives $|2S|\le m-a\le m-2$. The two possible conclusions of the cited theorem were excluded in Sections 3 and 4.2. Therefore
$$
\kappa_2(S)\ge a+1.
$$
For every integer $t$ with $1\le t\le g-3$, the set $tS$ contains $S$, and its sum with $S$, namely $(t+1)S$, lies in $(g-2)S$. Thus its size is at least two and its sum with $S$ misses at least $a\ge2$ vertices by (1). By the definition of $\kappa_2$,
$$
|(t+1)S|-|tS|\ge a+1.
$$
Summing these $g-3$ inequalities, starting with $|S|=a+1$, yields
$$
m-a\ \ge\ |(g-2)S|\ \ge\ (g-2)(a+1).
$$
Consequently the next bound is (3):
$$
m\ge(g-1)a+g-2.
$$
Combining (2) and (3) gives $g-2<a$. Since both $g$ and $a$ are even, this implies $g\le a$, and (2) gives $m<a^2$, as asserted.

If $m$ is prime, the stronger previously known condition $g\in\{4,6\}$ is exactly [1, Proposition 4.7], since $B$ is a nonzero oriented good set on a prime cyclic group. We do not re-prove or extend that prime-order girth proposition here. Likewise the computation reported in [1, Section 7] already verifies the conjecture for all odd orders at most $43$ not divisible by seven. Therefore $m>43$.

# 5. The remaining cases for at most eight asymmetric pairs

The preceding proof is entirely mathematical and already implies that no minimal example can have $a\le6$, since $m<a^2\le36$ would contradict $m>43$.

If $a=8$, then $g\in\{4,6,8\}$. For $g=4$, (2) forces $m<32$, impossible. For $g=8$, (2) and (3) give $62\le m<64$, whose only odd integer is $63$, divisible by seven. For $g=6$ the inequalities give $44\le m<48$, so $m$ is $45$ or $47$. We eliminate these two cases by an exact finite certificate.

All elements of $B$ must be units and $a=8$. Multiply by the inverse of any member of $B$ to assume $1\in B$. No nonempty sum of at most five elements of $B$, with repetitions allowed, may be zero, since such a sum would give a directed cycle of length at most five. It is sufficient to enumerate every unit set of cardinality eight containing one with that restriction and find a bad set for each.

The companion program implements two independent exact enumerators. For the first, at a partial chosen set $P$, store masks for each of
$$
U_j=j(P\cup\{0\}),\qquad j=0,1,\ldots,5.
$$
In particular $U_0=\{0\}$. To append an unused unit $b$ in increasing numerical order, reject it if
$$
-jb\in U_{5-j}\quad\text{for some }1\le j\le5.
$$
A newly introduced zero sum of length at most five contains some positive number $j$ of copies of $b$, so this criterion is necessary and sufficient given validity of the previous set. Otherwise update by
$$
U'_0=\{0\},\qquad U'_t=U_t\cup(b+U'_{t-1}),\quad 1\le t\le5.
$$
This recurrence partitions all choices according to whether the new element occurs zero or at least one time. Starting from $P=\{1\}$, descending through the increasing list of remaining units generates every valid set containing one exactly once, apart from prefixes with too few unused units remaining to reach size eight, which cannot be completed. Cyclic bit rotation implements each sum translation exactly.

The second enumerator recomputes the sets of all nonempty sums with exactly $t$ terms for $t=1,2,\ldots,5$ from scratch at each branch, using ordinary finite sets, and rejects as soon as one contains zero. Those enumerators independently yield the same partial-set counts.

| Order | Depth counts (sizes 1 through 8) | Full sets |
|:--|:--|--:|
| 45 | 1, 15, 74, 95, 20, 3, 0, 0 | 0 |
| 47 | 1, 34, 350, 1024, 1040, 690, 301, 80 | 80 |

Thus order 45 is eliminated even by the short zero-sum condition. For order 47, an isomorphism by a unit fixes the condition and the existence of bad sets. Every scaling class of supports containing one has a unique lexicographically least tuple among
$$
\{\operatorname{sort}(b^{-1}B):b\in B\},
$$
because exactly these unit scalings put a chosen support element at one. The 80 supports give ten such representatives, listed below with explicit odd directed cycles. The last arc of each cycle returns to zero.

| Representative support | Ordered cycle vertices |
|:--|:--|
| 1,2,3,4,5,6,7,8 | 0,1,9,10,18,19,27,31,39 |
| 1,2,3,4,5,6,7,9 | 0,1,8,11,16,19,24,27,32,35,40 |
| 1,2,3,4,5,6,8,9 | 0,1,7,11,14,18,21,25,28,32,38 |
| 1,2,3,4,5,6,8,10 | 0,1,7,12,14,19,21,26,28,33,37 |
| 1,2,3,4,5,7,8,9 | 0,1,6,11,12,17,22,23,28,33,38 |
| 1,2,3,4,6,7,8,9 | 0,1,5,11,15,16,25,29,38 |
| 1,2,3,4,24,26,27,28 | 0,1,5,6,10,11,15,42,23 |
| 1,2,3,4,25,26,27,28 | 0,1,5,6,10,38,19 |
| 1,2,3,5,6,7,8,9 | 0,1,4,11,14,15,24,25,28,35,38 |
| 1,2,3,16,17,18,33,34 | 0,1,4,5,8,9,12,28,44 |

Each row is a literal certificate: the vertices of its cycle are distinct and odd in number; computing all ordered differences between them modulo 47, the ones in the corresponding support are exactly those of the perimeter arcs. The program checks equality of these full directed arc sets for every row, not merely existence of the perimeter. Thus each class has an odd induced directed cycle and its support is not good.

The last two cases for $a\le8$ are eliminated, establishing $a\ge10$ and completing Theorem 1. Corollary 2 follows immediately, since $a\le D(A)$.

The finite step depends on exact small computations, not numerical heuristics. Both enumerators, the arithmetic reduction to orders 45 and 47, the ten explicit certificates, and the checks of every directed arc are reproduced with Python's standard library:

~~~
python3 -B verify.py
~~~

The saved output is in [verification.txt](verification.txt). The final AP tests in the program are finite illustrations of Section 4.2; the proof of that section is analytic, not an extrapolation from the tests.

# 6. The unbounded rough-order consequence

To prove Corollary 3, assume instead there were a good nonsymmetric support on $C_n$ with $p_{\min}(n)\ge6D(A)$. Apply Theorem 1.

If the divisor $m$ is prime, then $m\ge p_{\min}(n)$, whereas $g\in\{4,6\}$ by the old prime-order proposition. Thus
$$
m<ga\le 6a\le6D(A)\le p_{\min}(n),
$$
a contradiction.

If $m$ is composite, its prime factors all divide $n$ and consequently
$$
m\ge p_{\min}(n)^2\ge36D(A)^2\ge a^2.
$$
This contradicts $m<a^2$. Both possibilities are excluded, proving the corollary. The order-one case, to which a least prime factor does not apply, is trivially symmetric.

# 7. Scope and prior work

The original source [1] contains the conjectures and their graph reformulation, the equivalence under negation of bad indegree and outdegree sets, the forbidden three-vertex configuration, the prime-order reduction to proper digraphs by complementation (Lemma 4.3), the shortest-cycle swapping idea (Lemma 4.6), the prime-order girth restriction (Proposition 4.7), and the reported finite verification through order 43 in Section 7. The original authors also give the order-seven nonsymmetric example (Observation 3.10); we retain the restriction $7\nmid n$ throughout. The prime-order conclusion about the maximum codimension for primes with 2 a primitive root, Theorem 1.2 of [1], is already known and is not asserted as new.

The Gallai fact [2] and the additive critical-pair theorem [3] are classical results used as inputs. Our argument applies the three-type construction and odd-coset quotients to descend even at composite order, then obtains the quantitative divisor obstruction through the additive growth bound. The finite calculation at orders 45 and 47 is only an ancillary step in the theorem on all orders with at most eight asymmetric pairs. The unbounded rough-order corollary uses the original prime-order girth restriction, not a new proof of that restriction.

The authors' conjecture also appears explicitly in Groenland's account [4]. The recent literature [5]–[8] deals with cyclic codes, trace criteria for cyclically covering subspaces, codimension bounds, and special exact values of their maximum codimensions. A bounded current literature and public-index screen on 2 January 2027 did not identify the particular divisor obstruction or the asymmetry-count criteria just proved. In a separate bounded GitHub code search, three related pinned manuscript scopes were identified: maximum codimension at lengths three times a power of two, selection of fixed rotations with erasures at those lengths, and first positive lengths over odd fields [9]–[11]. These are different questions, and no result on them is claimed here. This search is not an assertion of exhaustive priority or independent external endorsement of any public manuscript.

The present note does **not** settle the full conjectures for arbitrary asymmetry counts and cyclic orders. There remain possible divisor intervals not ruled out by the displayed obstruction. The four source files and exact computation have undergone internal mathematical review and reproducibility checks; the note is not a claim of independent peer review or formal journal publication.

# References

[1] J. Aaronson, C. Groenland and T. Johnston, *Cyclically covering subspaces in $\mathbb F_2^n$*, Journal of Combinatorial Theory, Series A **181** (2021), 105436, DOI [10.1016/j.jcta.2021.105436](https://doi.org/10.1016/j.jcta.2021.105436). [Authors' manuscript](https://tomjohnston.co.uk/papers/cyclically-covering-subspaces.pdf), also [arXiv:1903.10613v3](https://arxiv.org/abs/1903.10613v3). Conjectures 1.3–1.4, Proposition 4.1, Lemmas 4.2–4.3 and 4.6, Proposition 4.7, and Section 7, in the authors' manuscript pp. 3, 12–16, 34.

[2] A. Gyárfás and G. Simonyi, *Edge colorings of complete graphs without tricolored triangles*, Journal of Graph Theory **46** (2004), 211–216, DOI [10.1002/jgt.20001](https://doi.org/10.1002/jgt.20001). [Journal text, Lemma A, printed p. 213](https://www.math.u-szeged.hu/~hajnal/seminars/kombszem/cikkek/szemi_gallai_color.pdf#page=3), crediting Gallai's structural result.

[3] Y. O. Hamidoune, O. Serra and G. Zémor, *On the critical pair theory in abelian groups: Beyond Chowla's theorem*, Combinatorica **28** (2008), 441–467, DOI [10.1007/s00493-008-2262-8](https://doi.org/10.1007/s00493-008-2262-8). The 2-separability and isoperimetric definitions and the weak Chowla critical-pair theorem are [arXiv:math/0603478v2, Section 2 and Theorem 14 on PDF p. 7](https://arxiv.org/pdf/math/0603478v2#page=7).

[4] C. Groenland, [Cyclically covering subspaces](https://cgroenland.wordpress.com/2020/04/15/cyclically-covering-subspaces/), 15 April 2020 (updated 23 November 2020), including the precise Cayley digraph conjecture.

[5] Y. Li, P. Yuan, S. Li and Y. Zeng, *On cyclically covering subspaces of $\mathbb F_q^n$*, [arXiv:2602.04558v2](https://arxiv.org/abs/2602.04558v2), 18 November 2026.

[6] Y. Li and P. Yuan, *Discrete Fourier transform approach to cyclically covering subspaces of $\mathbb F_q^n$*, [arXiv:2606.13307v2](https://arxiv.org/abs/2606.13307v2), 31 July 2026.

[7] Y. Li and P. Yuan, *Cyclic codes and cyclically covering subspaces over finite fields*, [arXiv:2607.02239v1](https://arxiv.org/abs/2607.02239v1), 2 July 2026.

[8] Y. Li and P. Yuan, *Cyclically covering subspaces and additive perfect codes*, [arXiv:2611.13044v1](https://arxiv.org/abs/2611.13044v1), 9 November 2026.

[9] T. Valiyaparampil, *Three checks for cyclically covering binary subspaces*, [public manuscript metadata and abstract, pinned 73347fd84f18bee9d767202c4976553a290d4334](https://github.com/troytsv/project-lemma/blob/73347fd84f18bee9d767202c4976553a290d4334/problems/048-cyclic-rotations/paper/paper.tex), 1 January 2027; scope check only.

[10] T. Valiyaparampil, *Selecting rotations of a binary subspace*, [public manuscript metadata and abstract, pinned 73347fd84f18bee9d767202c4976553a290d4334](https://github.com/troytsv/project-lemma/blob/73347fd84f18bee9d767202c4976553a290d4334/problems/051-selecting-rotations/paper/paper.tex), 1 January 2027; scope check only.

[11] B. Stone, *First positive lengths of cyclically covering subspaces: prime and square fields*, [public manuscript metadata and abstract, pinned 2d5e320981cea7a233320d1b56a6443b7aceac37](https://github.com/blakestone-x/math/blob/2d5e320981cea7a233320d1b56a6443b7aceac37/Combinatorics/LiYuan-CyclicallyCoveringSubspaces-SharpFirstPositiveLengths-PrimeAndSquareFields-CyclicCarryObstruction-20261230/manuscript.tex), 30 December 2026; scope check only.
