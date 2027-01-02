---
title: "Diagonal total chain intersection: an exact extremal formula"
date: "2 January 2027"
---

## Abstract

For a family of subsets of an $n$-element set, total $(p,q)$-chain intersection means that the bottom sets of every pair of chains of lengths $p$ and $q$ intersect. This problem was introduced by Bernáth and Gerbner in 2007. In 2025 Gerbner conjectured an upper bound, with a proposed construction whose displayed formula appears to contain one full level too many. We prove the literal conjectured inequality on the entire diagonal $p=q$, independently of the recent work on Chvátal's conjecture, by combining Harris's inequality and a weighted maximal-chain argument. This proof also gives an explicit bound whose excess over half the Boolean cube is exponentially small relative to the cube for fixed chain length. We then determine the actual diagonal extremal value, using a common-element reduction supplied by the recently proved downset-star theorem of Chang, Liu and Liu, also established in the 2026 preprint of Ellis, Filmus and Friedgut. A weighted pair of chains gives the sharp bound once the bottom sets have a common element. The true maximum is obtained by the corrected construction with one fewer full level. We do not settle the general off-diagonal sharp problem.

## 1. The two formulations

Write $[n]=\{1,\ldots,n\}$, $n\geq1$, and let $\binom{n}{j}=0$ outside $0\leq j\leq n$. A chain of length $r$ has $r$ distinct sets, in strictly increasing inclusion order. A family $\mathcal F\subseteq2^{[n]}$ is totally $(p,q)$-chain intersecting if whenever

$$
 A_1\subsetneq\cdots\subsetneq A_p,\qquad
 B_1\subsetneq\cdots\subsetneq B_q
$$

are chains in $\mathcal F$, then $A_1\cap B_1\ne\varnothing$. The chains need not be vertex-disjoint or distinct. In particular, for equal lengths the collection of bottom sets is an intersecting family, including the requirement that a bottom set is nonempty. The original definition is [1, Definition 7, section 5]; the last paragraph poses the extremal question. It is different from both the weak (top-top) and strong (top-bottom) chain-intersection conditions.

Gerbner [2, Conjecture 6, p. 3] proposes, for $p\ge q$,

$$
 |\mathcal F|\leq \max\left\{\max_{1\leq i\leq n}|\mathcal P_q(i)|,\ |\mathcal R_{p-1}|\right\},
\qquad (1)
$$

where $\mathcal R_{p-1}$ consists of the $p-1$ middle levels, and the printed family is

$$
 \mathcal P_q(i)=\{A:1\in A,\ |A|\leq i-q\}
 \ \cup\ \{A:i-q+1\leq |A|\leq i\}.
\qquad (2)
$$

All sets are subsets of $[n]$. We write $\mathcal P$ instead of the paper's $\mathcal F_q$ to emphasize that (2) is the literal printed expression.

The sentence preceding Conjecture 6 claims that every $q$-chain in (2) has a member of size at most $i-q$. But the $q$ full levels in (2) alone allow a $q$-chain. For instance $n=q=i=3$ gives both chains
$\{1\}\subsetneq\{1,2\}\subsetneq[3]$ and
$\{2\}\subsetneq\{2,3\}\subsetneq[3]$, with disjoint bottoms. Thus (2) is not in general feasible. This does not disprove the upper-bound assertion (1).

The natural one-level correction is

$$
 \mathcal G_r(i)=\{A:1\in A,\ |A|\leq i-r+1\}
 \ \cup\ \{A:i-r+2\leq |A|\leq i\}.
\qquad (3)
$$

Indeed there are only $r-1$ full levels, so every $r$-chain has a bottom set containing $1$. This also yields a feasible total $(p,r)$-chain-intersecting family for $p\ge r$, since the first $r$ members of a $p$-chain form an $r$-chain.

The $(2,2)$ extremal value $2^{n-1}$ is already [2, Theorem 5]. The $(1,1)$ problem is ordinary intersection and has the same value by complement pairing. The sentence immediately before Theorem 5 saying that total $(1,q)$ always has bound $2^{n-1}$ should not be taken as a general boundary theorem: for example, for $n=q=4$ the three middle levels have 14 sets and no $4$-chain. Here we treat $r=1$ only as the classical diagonal case.

Define

$$
 M(n,r)=\max_{1\leq i\leq n}|\mathcal G_r(i)|
 =\max_{1\leq i\leq n}\left(
 \sum_{j=i-r+2}^{i}\binom{n}{j}
 +\sum_{j=0}^{i-r+1}\binom{n-1}{j-1}\right),
\qquad (4)
$$

with empty sums zero.

**Theorem 1 (exact diagonal).** For every $n\ge1$ and positive integer $r$, the maximum size of a totally $(r,r)$-chain-intersecting family equals $M(n,r)$. The argument for general families uses the 2026 downset-star theorem [3, 4], explicitly cited below. For families whose $r$-chain bottoms have a common element, the proof is elementary and independent of [3, 4].

For $r=1$, (4) is $2^{n-1}$ by the classical bound. If $r=n+1$, the only possible chain of length $r$ is a full maximal chain beginning at $\varnothing$. The full cube fails total intersection, whereas deleting $\varnothing$ suffices. Thus $M(n,n+1)=2^n-1$. If $r>n+1$ there is no such chain, and $M(n,r)=2^n$. These values are supplied by (3) with $i=n$. Below we concentrate on $2\le r\le n$, the natural original range.

We will also prove (1) for all $p=q=r$ without [3, 4] and give a useful quantitative upper bound for all $p\ge q$.

## 2. An elementary upper bound from positive correlation

Put $b_j=\binom{n}{j}$ and $T(t)=\sum_{j=t}^{n}b_j$. For $m\ge0$, let $L_m(t)$ be the sum of the $m$ largest terms among $b_t,\ldots,b_n$, using all available terms if fewer than $m$ remain. Write

$$
 H(n,r)=2^{n-1}+
 \max\left\{0,\max_{0\le t\le n}
 \bigl(L_{r-1}(t)-\tfrac12 T(t)\bigr)\right\}.
\qquad (5)
$$

**Theorem 2.** If $2\le r\le n$ and $\mathcal F$ is totally $(r,r)$-chain intersecting, then $|\mathcal F|\le H(n,r)$. In particular the same upper bound with $r=p$ applies to a totally $(p,q)$-chain-intersecting family with $p\ge q$ and $2\le p\le n$.

Proof. Let $\mathcal B$ consist of the members of $\mathcal F$ that are bottoms of $r$-chains, and let $\mathcal E=\mathcal F\setminus\mathcal B$. Then $\mathcal B$ is intersecting; $\mathcal E$ contains no $r$-chain; and no member of $\mathcal E$ is a subset of a member of $\mathcal B$. For the last fact, a strict inclusion into an $r$-chain bottom would make the smaller member a bottom as well, and equality is excluded by the partition.

For a family $\mathcal A$, use $\uparrow\mathcal A=\{X:\exists A\in\mathcal A,\ A\subseteq X\}$. Set

$$
 \mathcal U=\uparrow\mathcal B,\qquad
 \mathcal W=\uparrow\mathcal E,\qquad
 \mathcal D=2^{[n]}\setminus\mathcal W.
$$

The first two families are increasing, the last is decreasing, and $\mathcal B\subseteq\mathcal U\cap\mathcal D$. Since $\mathcal U$ is intersecting, complement pairing gives $|\mathcal U|\le2^{n-1}$. Positive correlation of two increasing families under the uniform cube measure (the Harris--Kleitman inequality [5]) gives nonpositive correlation of an increasing and a decreasing family. Consequently

$$
 |\mathcal B|\le|\mathcal U\cap\mathcal D|
 \le\frac{|\mathcal U||\mathcal D|}{2^n}
 \le\frac{|\mathcal D|}{2}.
$$

For completeness, positive correlation follows by induction on the number of coordinates. Condition on the last coordinate, apply the induction hypothesis in each of its two fibers, and use the fact that the two conditional means of each increasing indicator are nondecreasing in that coordinate. The covariance of these conditional means is nonnegative. The decreasing case follows by taking the complement of one indicator.

It follows that

$$
 |\mathcal F|\le 2^{n-1}+|\mathcal E|-\tfrac12|\mathcal W|.
\qquad (6)
$$

Choose a uniformly random maximal chain in the cube. Its rank-$j$ set is uniform in that rank, so the expected sum of weights $b_j$ of the chain's members in any fixed family is the cardinality of that family. The intersection with $\mathcal W$, when nonempty, consists of a terminal segment beginning at some rank $t$. Every member of $\mathcal E$ lies in $\mathcal W$ and there are at most $r-1$ on the chain. Hence the weight of the chain's $\mathcal E$-members less half the weight of its $\mathcal W$-members is at most $L_{r-1}(t)-T(t)/2$, or zero if there is no $\mathcal W$-member. Taking expectations in (6) proves (5). Finally total $(p,q)$ with $p\ge q$ implies total $(p,p)$ by keeping the first $q$ members of the second $p$-chain. $\square$

### 2.1. The literal diagonal conjecture

Let $m=r-1$ and $a_j=\binom{n-1}{j}$, zero outside its usual range. For a consecutive block $t,\ldots,t+m-1$ of ranks, write

$$
 B(t)=\sum_{j=t}^{t+m-1}b_j-\tfrac12 T(t).
$$

Choose the rightmost consecutive block of $m$ largest terms of the full unimodal binomial sequence, starting at rank $t_0$. Since $1\le m\le n-1$, one has $t_0\ge1$. For $t<t_0$ the largest-$m$ sum on the suffix is unchanged and the subtracted tail is no smaller. For $t\ge t_0$, the largest suffix terms are consecutive starting at $t$, truncated at $n$ if necessary. This follows directly by comparing the lowest weight in the rightmost central block with each weight beyond it, then moving the block to the right. Thus the maximum in (5) may be taken over $t\ge t_0$ and zero, with score $B(t)$.

Suppose first $i=t+m-1\le n$. The printed $r$ full levels of $\mathcal P_r(i)$ begin at $t-1$. Relative to the full star of size $2^{n-1}$, the printed family removes its star tail of ranks at least $t-1$ and inserts those $r$ full levels. With Pascal's identity,

$$
\begin{aligned}
 |\mathcal P_r(i)|-2^{n-1}
 &=\sum_{j=t-1}^{i}b_j-\sum_{j=t-2}^{n-1}a_j,\\
 \tfrac12 T(t)&=\sum_{j=t-1}^{n-1}a_j-\tfrac12 a_{t-1}.
\end{aligned}
$$

Consequently

$$
 |\mathcal P_r(i)|-2^{n-1}-B(t)=\tfrac12 a_{t-1}>0.
\qquad (7)
$$

If $t+m-1>n$, then $B(t)=T(t)/2$. The choice $i=n$ has the whole star plus all sets not containing $1$ of ranks at least $n-r+1$. In this case $t-1>n-r+1$, so

$$
 B(t)\le\sum_{j=t-1}^{n-1}a_j
 <\sum_{j=n-r+1}^{n-1}a_j
 =|\mathcal P_r(n)|-2^{n-1}.
$$

Zero also has smaller score than this last positive excess. Thus

$$
 H(n,r)<\max_i|\mathcal P_r(i)| \qquad(2\le r\le n).
\qquad (8)
$$

In particular (1) is true on the whole diagonal, by an elementary proof. The trivial edge cases outside this range were given in section 1; for $r\ge n+1$ the printed choice $i=n$ contains the whole cube. At $r=1$ it contains a largest star for $i=n$; the classical bound suffices.

### 2.2. Fixed-length asymptotic improvement

For each fixed $m=r-1\ge1$, put

$$
 \alpha_m=\frac1{1+2^{-1/m}},
 \qquad h(x)=-x\log_2x-(1-x)\log_2(1-x).
$$

For $t\ge t_0$ the successive difference of the score is

$$
 B(t+1)-B(t)=b_{t+m}-\tfrac12 b_t,
$$

where terms outside the cube are zero. When $t+m\le n$,

$$
 \frac{b_{t+m}}{b_t}
 =\prod_{j=0}^{m-1}\frac{n-t-j}{t+j+1},
$$

which decreases as $t$ increases. For large $n$ the transition through $1/2$ lies at $t=\alpha_m n+O_m(1)$: this follows by bounding all the factors between $(n-t-m+1)/(t+m)$ and $(n-t)/(t+1)$. Since $\alpha_m>1/2$, this is to the right of the central region for all sufficiently large $n$. The maximum score is therefore at such a transition, or zero. At the maximizing rank $B(t)\le m b_t$. The elementary binomial bound $\binom{n}{t}\le 2^{nh(t/n)}$ and bounded derivative of $h$ near $\alpha_m$ give

$$
 |\mathcal F|\le 2^{n-1}+O_r\bigl(2^{n h(\alpha_{r-1})}\bigr)
 \qquad(n\to\infty,\ r\ \text{fixed}).
\qquad (9)
$$

Here $h(\alpha_{r-1})<1$. This holds for all fixed total $(p,q)$ with $p\ge q$ by substituting $r=p$. For comparison, the old strong-chain upper bound for $p\ge q$ in [1, Theorem 8] and [2, Proposition 3] has the cardinality of the upper $(n+p)/2$ levels, where half levels have the convention explained in [2]; for fixed $p\ge2$ its excess over half the cube is of order $2^n/\sqrt n$. Equation (9) is exponentially smaller than that excess. It does not replace the already sharp special cases such as $(2,2)$.

## 3. Sharp diagonal bound with a common bottom element

Assume every $r$-chain bottom contains a fixed element, taken as $1$. In particular no set omitting $1$ can belong anywhere to an $r$-chain. We prove $|\mathcal F|\le M(n,r)$ for $2\le r\le n$; the lower bound is (3).

Let $N=n-1$, $m=r-1$, $w_j=\binom Nj$, $0\le j\le N$, and take a uniformly random maximal chain $C_0\subsetneq\cdots\subsetneq C_N$ on $[n]\setminus\{1\}$, with $|C_j|=j$. Consider its two copies in the cube,

$$
 L_j=C_j,\qquad U_j=C_j\cup\{1\}.
$$

Give each $L_j$ and $U_j$ weight $w_j$, not weight $\binom{n}{j}$. The expected total weight of the selected members is $|\mathcal F|$, because each set in either copy of the Boolean cube on $N$ elements has the inverse-binomial probability of appearing on its chain.

If there are no selected lower-chain members, the weight is at most $2^N$, achieved by (3) with $i=n$ or exceeded by that family. Otherwise let $s$ be the first selected lower index. There are at most $m$ selected lower members, since an $r$-chain of lower members is forbidden. Moreover there are at most $m-1$ selected upper members with index at least $s$, since $L_s$ followed by $m$ such upper members would form an $r$-chain with bottom omitting $1$. All upper members of index less than $s$ have total weight at most $\sum_{j<s}w_j$.

Write $Q_k(s)$ for the sum of the $k$ largest terms of $w_s,\ldots,w_N$, truncated if fewer than $k$ are present. The ladder weight is thus bounded by

$$
 D(s)=\sum_{j<s}w_j+Q_m(s)+Q_{m-1}(s).
\qquad (10)
$$

We maximize this simple relaxation exactly. Let $a$ be the starting index of the rightmost central block of $m$ largest $w_j$'s. Its first $m-1$ terms are a collection of $m-1$ largest terms of the whole sequence, since with this rightmost choice its last term is no larger than its first. If $s<a$, both $Q$-terms are bounded by their global maxima attained at $a$, and the prefix sum is no larger than at $a$. Thus it suffices to consider $s\ge a$. By unimodality the two suffix maxima are the weights of the consecutive initial blocks of their respective sizes. To check this, all terms after the chosen central block are no larger than either end weight, and moving the suffix start one step to the right replaces an end term by one no larger than the new ends. Truncate at $N$. Hence

$$
 D(s)=\sum_{j<s}w_j+
       \sum_{j=s}^{s+m-1}w_j+
       \sum_{j=s}^{s+m-2}w_j,
\qquad (11)
$$

with $w_j=0$ outside its range.

If $i=s+m-1\le N$ and $i\ge1$, equation (11) counts precisely the following feasible family: all upper members of the cube of other coordinates having index at most $i-1$, and all lower members whose index is between $s$ and $i$. In original ranks this is (3), with $m$ full ranks $s,\ldots,i$ and star members below. Thus $D(s)=|\mathcal G_r(i)|\le M(n,r)$. If $i=0$ this can only occur for $m=1,s=0$, and (11) equals $1$, which is at most $M(n,2)$.

If $s+m-1>N$, both sums in (11) exhaust the suffix (because $s+m-2\ge N$). The bound becomes $2^N+\sum_{j=s}^N w_j$. Since $s\ge N-m+2=n-m+1$, the feasible family (3) with $i=n$ contains the entire star and all of these lower ranks, and its size is at least this bound. Combining all cases and taking the expectation proves the desired inequality. This also covers $m=1$: the second-largest-sum term $Q_0$ is zero, and (3) with $r=2$ and $i=n$ is the full star. $\square$

## 4. General diagonal reduction using the downset-star theorem

The external ingredient is the following statement, originally Chvátal's conjecture: for a finite decreasing family $\mathcal D\subseteq2^{[n]}$ and an intersecting subfamily $\mathcal B\subseteq\mathcal D$, there exists a coordinate $x\in[n]$ with

$$
 |\mathcal B|\le|\{D\in\mathcal D:x\in D\}|.
\qquad (12)
$$

Chang, Liu and Liu prove this as [3, Theorem 1.1]. Ellis, Filmus and Friedgut give another direct proof as [4, Theorem 1, section 2], also in the latest v3. These are scholarly preprints from September--October 2026; we use their theorem with explicit attribution and do not claim the downset-star theorem as our own result, a journal publication, or external peer review of this note.

Now start with arbitrary totally $(r,r)$-chain-intersecting $\mathcal F$. Use the same bottom family $\mathcal B$, its complement within $\mathcal F$ denoted $\mathcal E$, and decreasing family $\mathcal D=2^{[n]}\setminus\uparrow\mathcal E$ from section 2. The structural facts proved there give $\mathcal B\subseteq\mathcal D$, $\mathcal B$ intersecting, $\mathcal E\cap\mathcal D=\varnothing$, and $\mathcal E$ has no $r$-chain.

Choose $\mathcal B'=\{D\in\mathcal D:x\in D\}$ by (12), and let $\mathcal F'=\mathcal B'\cup\mathcal E$. This family has size at least $|\mathcal F|$, since the union is disjoint. No member of $\mathcal E$ can be a subset of a member of $\mathcal B'$, by the definition of $\mathcal D$. Thus an $r$-chain of $\mathcal F'$ starting in $\mathcal E$ would stay entirely in $\mathcal E$, which is impossible. Every $r$-chain bottom of $\mathcal F'$ therefore contains $x$. After relabeling coordinates, section 3 applies and yields

$$
 |\mathcal F|\le|\mathcal F'|\le M(n,r).
$$

Together with the feasible construction (3) and the endpoint cases this proves Theorem 1. This use of (12) is only an application of the recent downset-star result. In particular the separate proof of the literal diagonal inequality in section 2 does not depend on it.

## 5. Consequences for the printed conjecture

For $2\le r\le n$, the middle $r-1$ levels themselves contain no $r$-chain, so their size is at most the exact maximum (4). Equations (5) and (8) already show the printed upper bound (1) is strictly larger than the true maximum on the whole nontrivial diagonal. This can also be seen directly from the exact formula: for a maximizing corrected index $i$ one may assume $i\ge m=r-1$. Indeed if $i<m$, the corrected family consists of all ranks at most $i$, and increasing $i$ to $m-1$ only adds sets. The move from $m-1$ to $m$ removes only the empty set and adds all $\binom{n}{m}>1$ sets of rank $m$. At a maximizing $i\ge m$, the printed family contains the corrected family and in addition contains precisely the nonstar sets of rank $i-m$, numbering $\binom{n-1}{i-m}>0$. Thus the printed expression is a valid but nonsharp upper bound, not a false upper inequality.

The off-diagonal case $p>q$ remains outside the exact answer here. Theorem 2 gives (5) and (9) with $r=p$, but does not prove (1) with $q$ in (2). The proof of Theorem 1 replaces an intersecting collection of equal-length bottoms in a decreasing family; it does not replace arbitrary nested cross-intersecting collections arising from different chain lengths. No global off-diagonal conclusion is implicit.

## References and priority

[1] A. Bernáth and D. Gerbner, *Chain intersecting families*, Graphs and Combinatorics **23** (2007), 353--366, [doi:10.1007/s00373-007-0743-y](https://doi.org/10.1007/s00373-007-0743-y). Author manuscript [PDF](https://www.renyi.hu/~gerbner/papers/gerbnerbernath.pdf#page=11), Definition 7 and section 5. The (top-top) weak problem, the original strong case and complementing-chain-pair machinery are prior work.

[2] D. Gerbner, *A note on strongly and totally chain intersecting families*, Graphs and Combinatorics **41** (2025), article 123, [doi:10.1007/s00373-025-02989-4](https://doi.org/10.1007/s00373-025-02989-4). Published open-access [PDF, p. 3](https://real.mtak.hu/233367/1/s00373-025-02989-4.pdf#page=3), Theorem 5 and Conjecture 6. The earlier author's version is [arXiv:2302.05514v1](https://arxiv.org/abs/2302.05514v1). We use the literal final version for the distinction (2)--(3).

[3] F. Chang, H. Liu and M. Liu, *A proof of Chvátal's conjecture via a sharp correlation inequality*, [arXiv:2609.19123v1](https://arxiv.org/abs/2609.19123v1), 16 September 2026, [Theorem 1.1](https://arxiv.org/pdf/2609.19123v1#page=1). The result (12) is theirs.

[4] D. Ellis, Y. Filmus and E. Friedgut, *Chvátal's conjecture: a proof from The Book*, [arXiv:2609.28404v3](https://arxiv.org/abs/2609.28404v3), 22 October 2026, [Theorem 1 and section 2](https://arxiv.org/pdf/2609.28404v3#page=2). This is a second proof of (12); its authors explicitly acknowledge the use of AI. We cite the theorem, not reproduce its proof.

[5] T. E. Harris, *A lower bound for the critical probability in a certain percolation process*, Mathematical Proceedings of the Cambridge Philosophical Society **56** (1960), 13--20, [doi:10.1017/S0305004100034241](https://doi.org/10.1017/S0305004100034241). The product-measure correlation inequality used here is classical; its short elementary specialization is included in section 2.

A bounded search of actual prior titles and abstracts, including the 2025 paper and recent literature discussing the downset-star theorem, and a bounded GitHub search for the original chain-intersection problem found no earlier stated exact diagonal formula or the specific reduction above. This is not a claim of absolute priority. The chain weighting, positive correlation, and external star theorem are credited as classical or recent established ingredients, not novel machinery. This note was developed with AI assistance and independently reviewed internally; no external peer review is claimed.

## Reproducibility

The following standard-library Python program enumerates every family of subsets for $1\le n\le4$, checks the corrected constructions against the exact bottom definition, exhibits a failure of feasibility of the printed construction, and compares the exact binomial formulas and the elementary upper bound on a wider finite parameter range. These are illustrations and arithmetic cross-checks, not a computational proof of the general assertions. The output is preserved in the accompanying verification log.

~~~
from math import comb
from fractions import Fraction


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def construction(n, r, i, printed=False):
    m = r if printed else r - 1
    return {a for a in range(1 << n)
            if i - m + 1 <= a.bit_count() <= i
            or (a & 1 and a.bit_count() <= i - m)}


def count_construction(n, r, i, printed=False):
    m = r if printed else r - 1
    return (sum(choose(n, j) for j in range(i-m+1, i+1))
            + sum(choose(n-1, j-1) for j in range(i-m+1)))


def heights(f, n):
    h = [0]*(1 << n)
    for a in sorted(f, key=int.bit_count, reverse=True):
        h[a] = 1 + max((h[b] for b in f if a != b and a & b == a), default=0)
    return h


def diagonal(f, n, r):
    h = heights(f, n)
    b = [a for a in f if h[a] >= r]
    return all(a & c for a in b for c in b)


def exact_exhaustive(n):
    rmax = n+2
    best = [0]*(rmax+1)
    for mask in range(1 << (1 << n)):
        f = {a for a in range(1 << n) if mask >> a & 1}
        h = heights(f, n)
        for r in range(1, rmax+1):
            if len(f) <= best[r]:
                continue
            b = [a for a in f if h[a] >= r]
            if all(a & c for a in b for c in b):
                best[r] = len(f)
    return best[1:]


def top(w, t, k):
    return sum(sorted(w[t:], reverse=True)[:k])


def harris(n, r):
    w = [choose(n, j) for j in range(n+1)]
    return max(Fraction(0), *(top(w, t, r-1)-Fraction(sum(w[t:]), 2)
                              for t in range(n+1))) + (1 << (n-1))


def ladder(n, r):
    w = [choose(n-1, j) for j in range(n)]
    return max(1 << (n-1), *(sum(w[:i])+top(w, i, r-1)+top(w, i, r-2)
                              for i in range(n)))


for n in range(1, 5):
    exact = exact_exhaustive(n)
    predicted = [max(count_construction(n, r, i) for i in range(1, n+1))
                 for r in range(1, n+3)]
    assert exact == predicted, (n, exact, predicted)
    for r in range(1, n+3):
        for i in range(1, n+1):
            f = construction(n, r, i)
            assert len(f) == count_construction(n, r, i)
            assert diagonal(f, n, r)
    print("n", n, "all families", 1 << (1 << n), "maxima r=1..n+2", exact)

# The published candidate need not be totally (3,3)-chain intersecting.
f = construction(3, 3, 3, printed=True)
assert all(a in f for a in (1, 3, 7, 2, 6))
assert not diagonal(f, 3, 3)
print("Printed construction: n=r=i=3, two 3-chains with disjoint bottoms")

cases = 0
for n in range(2, 101):
    for r in range(2, n+1):
        corrected = max(count_construction(n, r, i) for i in range(1, n+1))
        printed = max(count_construction(n, r, i, printed=True) for i in range(1, n+1))
        assert corrected == ladder(n, r)
        assert corrected <= harris(n, r) < printed
        cases += 1
print("Exact binomial and ladder comparisons:", cases, "pairs 2<=r<=n<=100")
for n in (8, 16, 32, 64, 100):
    r = 3
    corrected = max(count_construction(n, r, i) for i in range(1, n+1))
    printed = max(count_construction(n, r, i, printed=True) for i in range(1, n+1))
    half = 1 << (n-1)
    print("r=3 n=", n, "excesses exact/Harris/printed",
          corrected-half, harris(n, r)-half, printed-half)
print("PASS; examples and arithmetic only, not a computational proof.")
~~~
