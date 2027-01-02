---
title: "Universal cycles for all sufficiently large admissible multiset alphabets"
author: "Math research notes"
date: "2 January 2027"
---

## Abstract

We prove the intended asymptotic form of Conjecture 1 of Hurlbert, Johnson and Zahl (2009): for every fixed positive integer $t$, an ordinary universal cycle for the $t$-multisets of an $n$-element alphabet exists, for all sufficiently large $n$, if and only if $n$ divides $\binom{n+t-1}{t}$. The symbols in the cycle are the original alphabet elements, and the windows record their actual multisets, including repetitions. We first place the repeated-element multisets exactly once in a disjoint family of short paths with distinct endpoints. A stopped random greedy construction bounds the loads of their auxiliary windows. We then join these paths using a sparse collection of distinct-element windows. The uncovered simple hypergraph has divisible degrees and is typical, so the tight Euler tour theorem of Glock, Joos, Kühn and Osthus completes the cycle. Our result gives existence at every sufficiently large admissible alphabet size for each fixed window length; it does not assert a finite explicit threshold or solve an optimization problem at inadmissible sizes.

## 1. The conjecture

Write $[n]=\{1,\ldots,n\}$ and $\mathcal M_t(n)$ for the collection of its multisets of cardinality $t$, with arbitrary multiplicities. Its size is

$$N=\left|\mathcal M_t(n)\right|=\binom{n+t-1}{t}.$$

An ordinary multiset universal cycle is a cyclic word $z_1,\ldots,z_N$ over $[n]$ in which the unordered multiset of each consecutive $t$-letter window, with cyclic wraparound, occurs exactly once among the members of $\mathcal M_t(n)$. Thus, for example, the multiset $\{a,a,b\}$ is recorded by three ordinary symbols, not by a frequency vector or a different encoding.

Hurlbert, Johnson and Zahl [1, Conjecture 1] conjectured that the necessary divisibility condition is sufficient asymptotically. The wording in the numbered preprint statement reverses the roles of the two parameters; the abstract of both the preprint and the published article makes the intended quantifiers clear: $t$ is fixed and $n$ is sufficiently large in terms of $t$. We prove this intended statement.

**Theorem.** For every fixed positive integer $t$, there exists $n_0(t)$ such that for all $n\geq n_0(t)$ an ordinary universal cycle for $\mathcal M_t(n)$ exists if and only if

$$n\mid\binom{n+t-1}{t}. \tag{1}$$

For necessity, let $D_x$ denote the total number of occurrences of $x\in[n]$ in all the multisets, counting multiplicity. By alphabet symmetry,

$$D_x=\frac{t}{n}\binom{n+t-1}{t}
=\binom{n+t-1}{t-1}. \tag{2}$$

In a cyclic word with $c_x$ occurrences of the symbol $x$, the sum of its multiplicities across all $t$-windows is $tc_x$, because each position belongs to $t$ windows, counting positions cyclically. Hence a universal cycle must have $c_x=N/n$, giving (1).

The cases $t=1$ and $t=2$ are elementary and known. In the first, list the alphabet once; in the second, an Euler tour of the complete graph with a loop at each vertex gives the result for odd $n$, precisely the admissible sizes. We assume $t\geq3$ below.

The earlier theorem of Hurlbert, Johnson and Zahl [1, Theorem 2] proves the cases $t=3,4,6$ under the hypothesis $\gcd(n,t)=1$ for $n\geq4,5,11$, respectively. This settles $t=3$ asymptotically, but not all admissible even sizes for $t=4$, and does not cover $t=5$. The case $t=4$ has admissible sizes exactly the odd integers and the integers $n\equiv6\pmod8$: indeed, (1) reduces to $24\mid(n+1)(n+2)(n+3)$. The factor 3 always occurs, while for even $n$ all the factors of 2 must be in $n+2$. For $t=5$, (1) is equivalent to $5\nmid n$, since $24$ divides the product of four consecutive integers and that product contains a multiple of 5 exactly when $5\nmid n$. The theorem covers both these residual cases, as well as every other fixed $t$.

The later work of Chen, Wong, Lo and Wong [2, section III-B, Conjecture 1, Theorem 1 and Remark 2] again discusses this conjecture and the old $3,4,6$ result. Their displayed divisibility condition has a typography error (they use $m$ for the window length and $k$ for the alphabet size); the prime-window divisibility discussion in section III-C confirms that the intended divisor is the alphabet size $k$. Their partial packing results at inadmissible sizes are distinct. Other representations of multisets, including the graph windows of [3, Theorem 2.6], frequency and difference windows of [4], and the restricted frequency setting of [5], solve different encoding problems. We do not replace ordinary windows by any of these representations.

The one external existence theorem used here is the tight Euler tour theorem for typical simple uniform hypergraphs [6]. It already resolves the ordinary universal-cycle conjecture for *subsets* of Chung, Diaconis and Graham, not the multiset conjecture. The reduction from the full multiset collection to its simple remainder is the new step.

## 2. Window paths and a probabilistic estimate

For fixed $t\geq3$, a word $w_0,\ldots,w_{\ell+t-2}$ defines a path of $\ell$ directed windows. The starting state is $(w_0,\ldots,w_{t-2})$, the ending state $(w_\ell,\ldots,w_{\ell+t-2})$, and the $i$-th edge records the unordered multiset of the $t$ consecutive letters starting at $i$, for $0\leq i<\ell$. The states are ordered $(t-1)$-tuples; an edge joins its first state to its last state, shifting by one position. This is the usual overlap description. A path can have repeated states, but we will require that its multiset edge labels are distinct. Paths can be concatenated whenever the ending and starting states agree as *ordered* tuples, retaining the common state only once.

We say that a multiset is simple when it has no repeated symbol, and repeated otherwise. Its support is the set of its distinct symbols. We likewise call a state distinct if its entries are pairwise different. We use big-O notation with subscript $t$ to allow constants depending on $t$ only, and let $n$ tend to infinity with $t$ fixed. We need two elementary counting facts:

* The number of cardinality-$t$ multisets of support size $s$ containing a prescribed set of $j$ distinct symbols is $O_t(n^{s-j})$ when $j\leq s$, and zero otherwise. Choose the other $s-j$ support symbols and then their positive multiplicities, whose sum is $t$.
* An ordered sample of at most $2t$ distinct uniform symbols from an alphabet with $n-O_t(1)$ available symbols contains a prescribed set of $q$ distinct symbols in any designated subcollection of its positions with probability $O_t(n^{-q})$ (or zero if some are unavailable). Assign the prescribed labels to distinct positions in at most $(2t)^q$ ways, and use the inverse falling factorial of the available alphabet size for each assignment.

The following elementary tail estimate will be used twice. Let a finite random process with a predetermined list of steps have indicators $I_i\in\{0,1\}$, and let $p_i$ be nonnegative deterministic numbers such that

$$\Pr(I_i=1\mid\mathcal F_{i-1})\leq 2p_i,\qquad \sum_i p_i\leq C,$$

where $\mathcal F_{i-1}$ records the whole past. We can include aborted or skipped steps by putting their indicators equal to zero. The conditional inequality

$$\mathbb E[e^{I_i}\mid\mathcal F_{i-1}]
=1+(e-1)\Pr(I_i=1\mid\mathcal F_{i-1})
\leq \exp(2(e-1)p_i)$$

and induction using conditional expectation give

$$\Pr\left(\sum_i I_i\geq u\right)
\leq \exp\bigl(2(e-1)C-u\bigr). \tag{3}$$

This is Markov's inequality applied to the exponential. We will obtain the factor 2 by sampling from a set of legal candidates whose proportion among all nominal candidates is at least $1/2$.

## 3. Covering all repeated multisets without using simple ones

**Lemma 1.** For each fixed $t\geq3$ and all sufficiently large $n$, there is a family of window paths over $[n]$ with the following properties.

1. Every edge label is a repeated $t$-multiset, and every such multiset appears exactly once in the family.
2. Each path has at least one and at most $2t-1$ edges, and both endpoint states are distinct.
3. For any fixed $(t-1)$-set $T$, the total number of endpoint states with underlying set $T$, counting the two ends of each path separately, is at most $2(t-1)$.

**Proof.** Fix a deterministic order of all repeated $t$-multisets according to nondecreasing support size, with any fixed ordering for ties. There are $O_t(n^{t-1})$ in total. We call these multisets the potential *centers*. Process them in this order, skipping any center that is already used as an edge of a previously constructed path.

For a new center $M$ of support size $s<t$, choose an ordering $w$ of its $t$ letters with the first and last letters the same repeated symbol of $M$ (which has at least two copies). Make this choice deterministically. Select two ordered $(t-1)$-letter words $P,Q$ with all their $2t-2$ letters distinct from each other and from the support of $M$. For sufficiently large $n$ this is possible. Initially regard $(P,Q)$ as a uniform ordered sample without replacement from the unused alphabet. The padded word is

$$P\,w\,Q. \tag{4}$$

It has $3t-2$ letters and $2t-1$ windows. With positions starting at zero, the central window $w$ has start $j=t-1$. Moving either one step to the left or one step to the right replaces an occurrence of the repeated endpoint symbol by a fresh symbol. The support size therefore increases from $s$ to $s+1$. As one continues moving away on that side, each shift removes one original letter and inserts another fresh letter, so support size cannot decrease. Every noncentral window has support strictly larger than $s$.

The windows within (4) are all different as multisets: the central one contains no padding symbol; on either side, the sets of padding symbols in successive windows have strictly increasing sizes as one moves away from the center, and the two sides use disjoint padding alphabets.

**Trimming.** A state starts at an index where there are at least $t-1$ letters remaining. Let $L$ be the largest start index of a distinct state no later than $j$, and $R$ the smallest start index of a distinct state at least $j+1$. Both exist because $P,Q$ themselves are distinct states at the two ends. Retain just the path from these states, namely the windows starting at $L,L+1,\ldots,R-1$; in particular the central window is retained. There are no simple windows in the retained path. Indeed, any simple window has distinct states at both ends. If it started before $j$, its last state would be a distinct state strictly closer to $j$ than $L$; if it started after $j$, its first state would be a distinct state strictly closer to $j+1$ than $R$. The center itself is repeated. The resulting path has exactly the required kind of endpoints and uses only repeated windows. Its retained noncentral windows are called *side windows*. Trimming indices depend just on the repetition pattern of $w$, because all padding letters are fresh and distinct; they do not depend on their actual labels.

For example, when $t=4$ and $w=aaab$, we would first reorder the central word so that its endpoints are both $a$, such as $abaa$. The first shift on either side then replaces one copy of $a$ by a fresh symbol, which is the property used above. In the proof, no particular ordering of the internal letters is otherwise needed.

We now establish that all these paths can be chosen without a collision. For each $h\in\{2,\ldots,t-1\}$ and each $(h-1)$-set $T\subseteq[n]$, maintain the load

$$\lambda_h(T)=\#\{\text{previously used side windows of support size }h
\text{ whose support contains }T\}.$$

Only side windows, not centers, are counted. Put $B=\lceil\sqrt n\rceil$. Abort the construction if any of these loads reaches or exceeds $B$ after an accepted path; before aborting, they are all less than $B$.

Suppose we have not aborted and the current center $M$ has not been used. Every retained side window of a nominal padding has support size $h>s$. Since centers were processed in nondecreasing support size, an already used multiset of support size $h>s$ can only have been a side window. Fix a retained side-window position in (4) and condition on all but one of its fresh letters, including the other padding positions. Its support now contains exactly $h-1$ determined distinct symbols, forming some set $T$. The remaining letter is uniform on at least $n-3t$ possibilities (for large $n$). Each previously used side multiset of support size $h$ containing $T$ restricts at most one choice of this missing symbol: the symbol must be its unique support element outside $T$. Thus the conditional probability of a collision at this position is at most

$$\frac{\lambda_h(T)}{n-3t}\leq \frac{B}{n-3t}.$$

There are at most $2t-2$ side-window positions. A union bound shows that, conditional on the past, the nominal padding is legal with probability at least

$$1-\frac{(2t-2)B}{n-3t}\geq\frac12$$

for all sufficiently large $n$. Here legal means that none of the retained side-window labels has been used before. The center was checked separately, and all windows within the path are distinct. We select the padding *uniformly among the legal paddings* and add the retained path. This makes the procedure well defined at every unskipped step before an abort.

It remains to show that for some sequence of choices the abort never occurs. Fix $h,T$ as above. For each potential center $M$, let $p_M(h,T)$ be the probability that an unconditioned nominal padding of $M$ has at least one retained side window of support size $h$ containing $T$ in its support. This probability is defined for every center in the fixed list, whether or not the actual procedure will skip it.

We claim that

$$\sum_M p_M(h,T)=O_t(1), \tag{5}$$

uniformly over $h$ and $T$. To see this, use a union bound over the at most $2t-2$ possible side positions, and fix one of them. If the center has support size $s$ and the window has support size $h$, then $s<h$. Its support is the disjoint union of a deterministic subset of the original support (the surviving original letters) and the fresh labels occurring in this window. The support size $h$ at this position is fixed by the central repetition pattern. If exactly $q$ of the prescribed elements of $T$ belong to the surviving original support, choose these $q$ elements of $T$ in at most $2^{t-1}$ ways. The number of possible centers of support size $s$ containing these elements is $O_t(n^{s-q})$. For each such center, whenever $q$ is the indicated intersection size, the other $h-1-q$ elements of $T$ must all occur among the fresh letters in this window. By the elementary sampling estimate, this has probability $O_t(n^{-(h-1-q)})$. Their product is

$$O_t(n^{s-q})\,O_t(n^{-(h-1-q)})
=O_t(n^{s-h+1})=O_t(1),$$

since $s\leq h-1$. Cases with an impossible intersection or unavailable padding label have probability zero. Summing over the finitely many support sizes, intersection sizes and side positions proves (5).

For the actual greedy procedure, let $I_M(h,T)$ indicate that the chosen path at center $M$ uses at least one side window counted by $\lambda_h(T)$; put it equal to zero if that center is skipped or the procedure already aborted. Before aborting, the conditional probability of this event is at most $2p_M(h,T)$, because conditioning the nominal padding on legality costs a factor no more than 2. Therefore (3) and (5) apply. If an abort is caused by $\lambda_h(T)$, then the sum of the indicators is at least $B/(2t-2)$, since each accepted path has at most $2t-2$ side windows. The probability of this is at most

$$\exp\left(O_t(1)-\frac{B}{2t-2}\right).$$

There are only $\sum_{h=2}^{t-1}\binom{n}{h-1}=O_t(n^{t-2})$ possible pairs $(h,T)$. Their union bound tends to zero. In particular, some execution finishes without aborting.

Every repeated multiset either is used as a center or was already used when its turn was reached; collisions have been prohibited, so all repeated labels occur exactly once. All paths have distinct endpoints and use repeated edges only. To check the final endpoint bound, fix a $(t-1)$-set $T$. Any endpoint with underlying set $T$ is incident, along its own path, to a repeated $t$-window extending its distinct state by one letter. The extra letter must belong to $T$, and hence there are precisely $t-1$ possible multisets for this incident window. Each was used at most once, and its occurrence can be incident to at most two endpoints (for example if it is the only edge of its path). Consequently there are at most $2(t-1)$ endpoints with underlying set $T$. This proves Lemma 1. $\square$

## 4. Connecting the paths with sparse simple windows

For a collection of simple $t$-sets $\mathcal H$ on $[n]$, let its maximum $(t-1)$-codegree be

$$\Delta_{t-1}(\mathcal H)=\max_{|T|=t-1}
\#\{e\in\mathcal H:T\subseteq e\}.$$

**Lemma 2.** For every fixed $t\geq3$ and for all sufficiently large $n$, the paths from Lemma 1 can be joined to form a single closed window walk in which every repeated $t$-multiset occurs exactly once, no simple $t$-set occurs more than once, and the collection $\mathcal H$ of used simple $t$-sets has

$$\Delta_{t-1}(\mathcal H)\leq\lceil\sqrt n\rceil. \tag{6}$$

**Proof.** Fix the path family from Lemma 1. Put its paths in any cyclic order, numbered $1,\ldots,m$. Write $E_i$ for the distinct ending state of path $i$ and $F_i$ for the distinct starting state of the next path, with the last linked back to the first. We will use one connector per pair $E_i,F_i$; the list is deterministic once the path family has been fixed. There are $m=O_t(n^{t-1})$ connectors since each path uses at least one repeated multiset. Every endpoint appears in precisely one of these connector pairs, with multiplicities as in Lemma 1.

The connector between two such tuples $E,F$ is the word

$$E\,X\,F,\tag{7}$$

where $X$ consists of $t$ distinct fresh symbols outside the union of their underlying sets. Its $2t-1$ windows are simple. In fact, each window meets at most one of the endpoint tuples, and every window contains at least one fresh letter. All its windows are distinct as sets: before the central window $X$, the subsets of fresh letters involved are prefixes of the distinct word $X$ of sizes $1,\ldots,t-1$; afterwards they are suffixes of sizes $t-1,\ldots,1$. No proper nonempty prefix set equals a proper suffix set of the same size, since the first letter belongs to the former but not the latter. Different sizes cannot give equality either.

There are initially no used simple windows from Lemma 1. As before, use the threshold $B=\lceil\sqrt n\rceil$ and abort if the maximum codegree of the used simple windows reaches or exceeds $B$ after a connector. At an unaborted step, regard $X$ nominally as a uniform ordered sample of $t$ distinct letters outside $E\cup F$. Condition on all but a fresh letter in one window of (7). All other letters form a known $(t-1)$-set; at most $B$ choices would complete it to an already used simple set. There are at least $n-3t$ available choices, so the probability of a collision at any of the $2t-1$ positions is at most $(2t-1)B/(n-3t)$ by a union bound. Thus for large $n$ the nominal connector is legal with probability at least $1/2$. Choose uniformly among legal connectors, which do not repeat previously used simple windows.

For a fixed $(t-1)$-set $T$, write $p_i(T)$ for the unconditional probability that the nominal connector for pair $i$ has a window containing $T$. We claim

$$\sum_{i=1}^m p_i(T)=O_t(1).\tag{8}$$

Use a union bound over the $2t-1$ possible positions. For the middle window $X$, the probability is $O_t(n^{-(t-1)})$, and there are $O_t(n^{t-1})$ pair indices. For a noncentral window, the set of letters it uses from one endpoint tuple is predetermined. Let $q$ of the elements of $T$ belong to this fixed endpoint part, and fix the identity of those $q$ elements (at most $2^{t-1}$ possibilities). Among all endpoints, the number whose underlying $(t-1)$-set contains these $q$ elements is at most

$$2(t-1)\binom{n-q}{t-1-q}$$

by Lemma 1. This bounds the number of connector positions of the indicated kind. For each such connector whose fixed endpoint part has that exact intersection with $T$, the remaining $t-1-q$ prescribed elements must occur in the fresh word $X$, an event of probability $O_t(n^{-(t-1-q)})$. As before, unavailable letters give probability zero. Their product is $O_t(1)$, and summing the finitely many cases proves (8).

Define $I_i(T)$ to indicate that the actual $i$-th connector uses any simple window containing $T$, setting it to zero if the procedure previously aborted. The conditional probability at each step is at most $2p_i(T)$. Consequently (3) and (8) show that the chance that an abort occurs on account of this $T$ is at most

$$\exp\left(O_t(1)-\frac{B}{2t-1}\right),$$

because each connector contributes at most $2t-1$ windows containing $T$. A union bound over $\binom{n}{t-1}=O_t(n^{t-1})$ sets again tends to zero. Thus there is a choice of all the connectors without aborting, with (6).

Finally concatenate the window paths and their connectors by the identical ordered states at each interface, including the last-to-first interface. In the overlap digraph this gives a closed walk. Equivalently it is a cyclic word with its cyclic windows precisely the concatenated edge labels. All edges from the paths are repeated, all connector edges are simple, and each category was constructed without collisions. No boundary creates an extra window: a sequence of overlapping states defines one shift per edge, and the overlaps are identified, not appended as new letters. This proves Lemma 2. $\square$

## 5. Completing the multiset cycle with the tight Euler tour theorem

Assume (1) from now on. Take the closed walk $W$ from Lemma 2 and let $\mathcal H$ be its used simple $t$-sets. The remaining multisets are precisely the simple edges of the $t$-uniform hypergraph

$$G=K_n^{(t)}\setminus\mathcal H,$$

where $K_n^{(t)}$ is the complete simple $t$-uniform hypergraph on $[n]$.

We check both hypotheses of the tight Euler tour theorem in the exact form needed.

**Vertex divisibility.** Count all appearances of a symbol $x$ with multiplicity in the multisets of $\mathcal M_t(n)$; this count is $D_x$ of (2). The number of appearances of $x$ in the windows of the closed word $W$ is a multiple of $t$, since each occurrence of a letter in the word contributes to exactly $t$ windows. The word $W$ used every repeated multiset once and the simple edges in $\mathcal H$ once. The remaining count of $x$ is thus the ordinary vertex degree $d_G(x)$ and is divisible by $t$, because $D_x=tN/n$ is divisible by $t$ under (1). There is no additional edge-count congruence to impose for a tight Euler tour.

**Typicality.** For a $(t-1)$-set $S$, write $N_G(S)$ for the vertices $x$ such that $S\cup\{x\}$ is a $t$-edge of $G$. The $(c,h,p)$-typicality condition of [6] means that for every family $\mathcal A$ of at most $h$ different $(t-1)$-sets, the size of their common neighborhood lies between $(1-c)p^{|\mathcal A|}n$ and $(1+c)p^{|\mathcal A|}n$. For every fixed $h$, (6) implies

$$n-h(t-1)-h\lceil\sqrt n\rceil
\leq\left|\bigcap_{S\in\mathcal A}N_G(S)\right|\leq n \tag{9}$$

whenever $|\mathcal A|\leq h$; we subtract the vertices of the prescribed sets and the at most $\lceil\sqrt n\rceil$ missing completions for each set. The empty family has common neighborhood all of $[n]$. It follows that for any fixed $c>0,h$ and sufficiently large $n$ the simple remainder is $(c,h,1)$-typical.

We now invoke the following version of the theorem of Glock, Joos, Kühn and Osthus [6, Theorem 2]. For fixed $t\geq2$ and $p\in(0,1]$, suitable constants $c>0,h,n_1$ exist so that a $(c,h,p)$-typical simple $t$-uniform hypergraph on $n\geq n_1$ vertices whose vertex degrees are divisible by $t$ has a tight Euler tour. Moreover the proof in [6, section 2.1, Lemma 5 and section 2.3] supplies a tour whose cyclic word contains *every ordered tuple of $t-1$ distinct vertices* consecutively: the authors first build such a spanning walk, close it while preserving that property, and append the remaining tight cycles at matching ordered tuples, keeping it spanning. This extra property follows from their actual proof and is used here.

Taking $p=1$, we obtain a tight Euler tour $V$ of $G$ with this spanning property. Every window of $V$ is simple, and it uses precisely the simple $t$-sets that were not covered by $W$. Choose any distinct endpoint tuple of a Lemma 1 path, which is a state of the closed word $W$. Such a path exists, for instance because the collection includes constant multisets. The same ordered tuple is a state of $V$ by its spanning property. In the overlap digraph, two closed walks sharing a vertex can be spliced into one closed walk by going once around each of them from that common state. Splice $W$ and $V$ in this manner. Their unordered edge-label collections are disjoint, and their union is $\mathcal M_t(n)$.

Consequently the resulting cyclic word has $N=\binom{n+t-1}{t}$ positions and contains every $t$-multiset once as an actual consecutive window. This proves sufficiency of (1), for every fixed $t$ and all sufficiently large $n$, and completes the theorem. $\square$

## 6. Verification and scope

The supplied standard-library Python program builds and checks the local trimmed gadgets for all repeated multiplicity partitions through $t=12$. It also checks a complete repeated-only path cover for $t=4,n=30$ (an admissible even alphabet), and a complete repeated-plus-simple closed backbone for $t=3,n=50$, using finite deterministic seeded sampling. The first 40 of the $t=4$ paths are joined to check the connector mechanics, and the divisibility tests for $t=4,5$ are also checked for $1\leq n\leq128$. That small subfamily is not a full cover. All checks use ordinary symbol windows and exact multiset equality. The finite samples do not enforce the asymptotic load threshold and do not check or assert a complete universal cycle at the displayed finite sizes. In the $t=3$ closed-backbone example the remaining simple degrees are verified to be divisible by 3. The final large-$n$ existence argument is the mathematical theorem above, not a finite extrapolation or a claim that the code implements the typical-hypergraph Euler tour theorem.

This resolves the intended large-alphabet, fixed-window Hurlbert–Johnson–Zahl conjecture. The old necessity, old $t=1,2,3$ and coprime $t=4,6$ cases, alternative graph/frequency/difference encodings, and the entire simple-hypergraph Euler tour theorem are explicitly credited. We neither claim a sharp alphabet threshold nor treat the related packing problems for inadmissible alphabet sizes. The proof is an existence proof using probability and the cited Euler tour theorem.

## References

[1] G. Hurlbert, T. Johnson, J. Zahl, On universal cycles for multisets, *Discrete Mathematics* **309**(17) (2009), 5321–5327. [doi:10.1016/j.disc.2008.04.050](https://doi.org/10.1016/j.disc.2008.04.050). [arXiv:math/0701488v2](https://arxiv.org/abs/math/0701488v2). Abstract, Conjecture 1 and Theorem 2; the fixed-$t$, sufficiently large $n$ quantifiers are clear from the abstract.

[2] C. S. Chen, W. S. Wong, Y.-H. Lo, T.-L. Wong, Multiset combinatorial Gray codes with application to proximity sensor networks, *IEEE Transactions on Information Theory* **72**(2) (2026), 1378–1392. [doi:10.1109/TIT.2025.3646470](https://doi.org/10.1109/TIT.2025.3646470). We refer to the accessible [arXiv:2410.15428v2](https://arxiv.org/abs/2410.15428v2), section III-B, Conjecture 1 and Remark 2, and section III-C, prime-window divisibility discussion.

[3] A. Cantwell, J. Geraci, A. Godbole, C. Padilla, Graph universal cycles of combinatorial objects, *Advances in Applied Mathematics* **127** (2021), 102166. [arXiv:1911.07905](https://arxiv.org/abs/1911.07905). In that preprint, Theorem 2.6 treats graph-window representations of multisets using multigraphs on a labeled cycle, not ordinary alphabet words.

[4] C. Campbell, L. Janik-Jones, J. Sawada, Universal cycle constructions for k-subsets and k-multisets, *Discrete Mathematics* **349**(12) (2026), 115294. [doi:10.1016/j.disc.2026.115294](https://doi.org/10.1016/j.disc.2026.115294). [arXiv:2603.11954](https://arxiv.org/abs/2603.11954). Section 1 and section 4 explicitly distinguish the standard representation from shorthand frequency and difference representations.

[5] A. Blanca, A. P. Godbole, On universal cycles for new classes of combinatorial structures, *SIAM Journal on Discrete Mathematics* **25**(4) (2011), 1832–1842. [doi:10.1137/100805674](https://doi.org/10.1137/100805674). [arXiv:1008.2251](https://arxiv.org/abs/1008.2251). The preprint's section 3 treats restricted multisets and frequency-type encodings.

[6] S. Glock, F. Joos, D. Kühn, D. Osthus, Euler tours in hypergraphs, *Combinatorica* **40**(5) (2020), 679–690. [doi:10.1007/s00493-020-4046-8](https://doi.org/10.1007/s00493-020-4046-8). [arXiv:1808.07720v2](https://arxiv.org/abs/1808.07720v2). Theorem 2 gives the simple typical-hypergraph tight Euler tour theorem; section 2.1, Lemma 5 and section 2.3 establish the ordered-tuple spanning property used in Section 5 above. Their Conjecture 1 is the original subset universal-cycle conjecture of Chung, Diaconis and Graham.
