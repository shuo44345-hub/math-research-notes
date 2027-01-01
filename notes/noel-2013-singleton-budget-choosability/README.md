---
title: "Singleton-budget criteria for Noel's fourfold-order choosability conjecture"
date: "2027-01-02"
---

## 1. Scope and background

All graphs in this note are finite and simple. The choice number $\operatorname{ch}(G)$ is the least integer $l$ such that every assignment of a list of $l$ colors to each vertex admits a proper coloring from those lists. The notation $K_{a_1,\ldots,a_k}$ denotes a complete $k$-partite graph with positive part sizes $a_1,\ldots,a_k$; repeated part sizes are indicated by exponents within the subscript.

Noel's 2013 thesis, Conjecture 5.6 [1], asks whether every $k$-chromatic graph of order at most $mk$ has choice number at most that of $K_{m^k}$. Noel, West, Wu and Zhu subsequently formulated a refined conjecture (Conjecture 1.6 of [2]) for every order $n\ge k\ge2$: some complete $k$-partite graph with maximum part size $\lceil n/k\rceil$ attains the maximum choice number among $k$-chromatic graphs of order $n$. For $m=4$, the original multiplicative-order question is exactly the $n=4k$ instance of the refined conjecture: at that order the only complete $k$-partite graph of maximum part size at most four is $K_{4^k}$. Conversely, any $k$-chromatic graph on at most $4k$ vertices embeds in a complete $k$-partite graph of order exactly $4k$ by completing an optimal coloring to a multipartite graph and adding vertices to its parts. Choice number is monotone under taking subgraphs, since a list assignment on a subgraph can be extended arbitrarily to the other vertices.

Kierstead, Salmon and Wang [3, Theorem 7] proved

$$
\operatorname{ch}(K_{4^k})=\left\lceil\frac{3k-1}{2}\right\rceil
=\left\lfloor\frac{3k}{2}\right\rfloor =:\ell(k).
$$

Therefore the target for $m=4$ is $\operatorname{ch}(G)\le\ell(k)$ whenever $|V(G)|\le4k$ and $\chi(G)=k$. The balanced result already implies this inequality whenever a proper $k$-coloring of $G$ has all classes of size at most four. Moreover, [2, Theorem 1.3] proves

$$
\operatorname{ch}(G)\le\max\left\{k,\left\lceil\frac{n+k-1}{3}\right\rceil\right\},
$$

which settles the desired inequality whenever $n\le3\ell(k)-k+1$. In particular the multiplicative-order problem for $m\le3$ is not the new issue here. The question is still stated in the recent survey [4, Section 7.1, Conjecture 7.3].

An independently posted public claim, in the pinned verdict at [5], reports an additive $O(\log k)$ bound for the fourfold-order problem and an exact bound when the number of part sizes unequal to four is at least $C\log(k+2)$ for a constant $C$. An associated pinned prompt [6] also records a claimed sufficient condition involving total shortfall of smaller parts, oversized parts and a logarithmic threshold. These are credited as public reports, not treated as verified theorems or used as premises. In particular we do not claim novelty for the parameter ranges covered by those reports. The proof here takes an elementary route: prioritizing singleton parts, and paying explicitly for shrinking oversized parts before applying [3]. Its definite residual application is to fixed exceptional part profiles with arbitrarily large $k$, outside logarithmic lower thresholds on imbalance. Targeted searches did not identify a prior exact result for the fixed profiles given below; this is not an assertion of absolute priority.

The note gives sufficient conditions for the $m=4$ upper bound, not the full conjecture, and not an exact choice number for each unbalanced graph.

## 2. Ordered singleton-budget theorem

Suppose $k\ge2$ and $G$ is a complete $k$-partite graph of order $n\le4k$. Assume that $G$ has $t\ge1$ singleton parts, and $a\ge1$ parts of sizes $s_1,\ldots,s_a\ge5$; the other parts have sizes between two and four. In particular $t+a\le k$. If there are no oversized parts the balanced theorem already applies.

Put $\ell=\ell(k)$, $M=4k-1$, and

$$
b=\ell(k)-\ell(k-t)-t
=\left\lfloor\frac{t}{2}\right\rfloor+
\mathbf{1}_{\{k\ \text{even},\ t\ \text{odd}\}}.
$$

Here the indicator is one when the stated condition holds and zero otherwise. Observe that $k-t\ge1$ and $\ell-b=t+\ell(k-t)\ge k$. For integers $0\le h\le b$ and $q\ge0$, define

$$
F_h(q)=\left\lfloor\frac{q(M-\ell)}{M-h}\right\rfloor.
$$

The denominator is positive, the coefficient is nonnegative and strictly less than one, and $F_h(q)$ is nondecreasing in each of $h,q$. Write $F_h^j$ for $j$ successive applications, including the identity for $j=0$, and define

$$
g_h(s)=\min\{j\ge0:F_h^j(s)\le4\}.
$$

This minimum exists, since $F_h(q)<q$ for every positive integer $q$.

**Theorem 1 (ordered criterion).** Choose any ordering $s_1,\ldots,s_a$ of the oversized parts. Starting from $H_0=0$, carry out the recursion

$$
H_i=H_{i-1}+g_{H_{i-1}}(s_i),\qquad 1\le i\le a.
$$

Stop with failure if any $H_i>b$. If the recursion completes with $H_a\le b$, then $\operatorname{ch}(G)\le\ell(k)$.

The theorem also applies to any $k$-chromatic graph on at most $4k$ vertices admitting an optimal proper coloring with these class sizes, by adding all cross-class edges. If an ordering fails, the theorem gives no negative conclusion about choosability.

### Proof

We use the Small Pot Lemma (in precisely the form of [3, Lemma 8]): if $G$ is not $l$-choosable, it has a bad assignment of lists of size $l$ whose union contains fewer than $|V(G)|$ colors. Assume for contradiction that $G$ is not $\ell$-choosable, and take such a list assignment $L$. Its palette $C$ satisfies $|C|\le n-1\le M$.

We first partially color the oversized parts, one at a time in the prescribed order, always using a color in at most one part. Suppose that $h$ distinct colors have been used on earlier oversized parts. The induction invariant at the beginning of part $i$ is $h\le H_{i-1}$. Delete these $h$ colors from the lists of the current part. Each resulting list has size at least $\ell-h$ and all its colors belong to a palette of size $|C|-h\le M-h$.

For the current part, choose a color of maximum frequency among the currently uncolored vertices, and assign it to every uncolored vertex of this part whose list contains it. This is proper, because the part is independent. Such a chosen color no longer occurs at any uncolored vertex of this part. Consequently, after any number of such steps, the lists of the still uncolored vertices, with the $h$ earlier-part colors removed, are unchanged by the choices within the current part. They still have size at least $\ell-h$. For $q$ such vertices, count their list incidences in the palette with only the $h$ earlier-part colors excluded; previously chosen colors in the current part have frequency zero. Some color has frequency at least

$$
\left\lceil\frac{q(\ell-h)}{M-h}\right\rceil.
$$

For positive $q$ this color is fresh. Coloring all its occurrences decreases the number of uncolored vertices to at most

$$
q-\left\lceil\frac{q(\ell-h)}{M-h}\right\rceil
=F_h(q).
$$

Since $F_h$ is nondecreasing in both arguments and $h\le H_{i-1}$, after at most $g_{H_{i-1}}(s_i)$ such choices the current part has at most four uncolored vertices. Stop immediately when that number is at most four. The number of distinct colors now used on the first $i$ oversized parts is at most $H_i$. This proves the invariant and establishes that at most $b$ colors suffice for the entire shrinking process.

Next color the $t$ singleton vertices, using a separate fresh color at each and avoiding every color already used. This is possible greedily: each singleton has $\ell$ colors and even at the last choice at most $b+t-1$ are forbidden, whereas $\ell-b\ge k\ge t$. Delete all the colored vertices and remove all used colors from every remaining list. At most $b+t$ colors were used. The remaining lists have size at least

$$
\ell-(b+t)=\ell(k-t).
$$

There are now at most $k-t$ nonempty parts, each of size at most four. The remaining induced graph embeds in $K_{4^{k-t}}$. By [3, Theorem 7] it admits a proper coloring from these reduced lists, truncating them to the stated common size if necessary. If $k-t=1$, the remaining graph is independent and the same conclusion follows directly from $\ell(1)=1$. Combining this coloring with the previously chosen colors produces a proper $L$-coloring of $G$, a contradiction. This completes the proof.

## 3. Static and fixed-profile criteria

The dynamic recursion gives several more easily stated sufficient conditions.

**Corollary 2 (uniform budget).** If an integer $B$ satisfies $0\le B\le b$ and

$$
\sum_{i=1}^a g_B(s_i)\le B,
$$

then $\operatorname{ch}(G)\le\ell(k)$.

Indeed, inductively the cumulative dynamic budget before each part is at most the sum of the corresponding previous $g_B(s_i)$, hence at most $B$. Monotonicity in $h$ gives $g_{H_{i-1}}(s_i)\le g_B(s_i)$. The recursion of Theorem 1 therefore succeeds, in any order.

For a nonnegative integer $q$ put $u(q)=\lfloor3q/4\rfloor$ and let $g_u(s)$ be its number of iterations to reach at most four. Since $\ell-B\ge k$ and $M-B\le4k-1<4k$,

$$
\frac{M-\ell}{M-B}=1-\frac{\ell-B}{M-B}<\frac34.
$$

In particular, the simple $k$-independent sufficient condition

$$
\sum_i g_u(s_i)\le b
$$

implies Corollary 2 by choosing $B=\sum_i g_u(s_i)$. This gives arbitrarily many oversized parts of arbitrary prescribed finite sizes provided there is enough singleton compensation.

A sharper condition works for any fixed profile and sufficiently large $k$. Define $v(q)=\lfloor5q/8\rfloor$, $g_v(s)=\min\{j:v^j(s)\le4\}$, $s_{\max}=\max_i s_i$, and $B=\sum_i g_v(s_i)$.

**Corollary 3 (fixed profile).** Suppose $B\le b$ and

$$
s_{\max}(1+5B)<4k-1-B.
$$

Then $\operatorname{ch}(G)\le\ell(k)$.

To prove this, write $\varepsilon=k\bmod2$. The exact identity

$$
8(M-\ell)-5(M-B)=-3+4\varepsilon+5B
$$

gives, for $0\le q\le s_{\max}$,

$$
\frac{q(M-\ell)}{M-B}
<\frac{5q}{8}+\frac18.
$$

Indeed the correction term after subtraction of $5q/8$ is $q(-3+4\varepsilon+5B)/(8(M-B))$. Its numerator before the factor eight is at most $s_{\max}(1+5B)<M-B$. The fractional part of $5q/8$ is a multiple of $1/8$, so the strict inequality implies $F_B(q)\le v(q)$. Iteration yields $g_B(s_i)\le g_v(s_i)$ for each $i$; Corollary 2 applies.

In particular, fix $t,s_1,\ldots,s_a$ with $\sum_i g_v(s_i)\le\lfloor t/2\rfloor$. For every

$$
k\ge\max\left\{t+a,\left\lceil\frac{s_{\max}(1+5B)+B+2}{4}\right\rceil\right\}
$$

the upper bound follows whenever the remaining parts have sizes two to four and the order is at most $4k$. The displayed threshold gives the strict inequality in Corollary 3 because all quantities before the division by four are integers. No numerical limiting argument is required.

For a small arithmetic illustration of the ordered criterion, take $k=12,t=9$ and oversized sizes $(5,30)$, with the remaining part of size four. The order is $48$. The budget is five. In that order the dynamic recursion uses one step for size five, followed by four steps for size thirty; no single static budget $B\le5$ passes Corollary 2 for these two sizes. This is an illustration checked by the companion program, not a separate coloring assumption.

## 4. One oversized part: explicit all-order families

Suppose $a=1$ with oversized size $s\le n-(k-1)\le3k+1$. In this case the dynamic criterion simply asks whether $g_0(s)\le b$.

If $k$ is even, then $(M-\ell)/M<5/8$. If $k$ is odd (necessarily $k\ge3$), then

$$
\frac{M-\ell}{M}=\frac58+\frac1{8M},
$$

and $s\le3k+1<M$. For all positive integers $q\le s$, the excess over $5q/8$ in the odd case is strictly less than $1/8$. By the same eighth-grid argument as above, in both parities $F_0(q)\le v(q)$. In the even case there is additionally $F_0(8)\le4$.

**Corollary 4.** If $a=1$ and $s\le3t+4$, then $\operatorname{ch}(G)\le\ell(k)$ in each of the following cases:

* every $t\ge8$ and either parity of $k$;
* even $k$ and $t\in\{1,3,5,6,7\}$.

For $t\ge8$, let $j=\lfloor t/2\rfloor$. We have

$$
(3t+4)(5/8)^j<5.
$$

For $t=8$ this is $28\cdot625<5\cdot4096$, and for $t=9$ it is $31\cdot625<5\cdot4096$. Increasing $t$ by two multiplies the left side by $(5/8)(3t+10)/(3t+4)<1$ for $t\ge8$. This proves the bound for every such $t$. Because $v^j(s)\le s(5/8)^j<5$ and is integer, it is at most four. Since $b\ge j$, the theorem applies.

For even $k$, $b=\lceil t/2\rceil$. At the maximal sizes $3t+4$ the following upper trajectories, using $F_0(q)\le v(q)$ and the stricter $F_0(8)\le4$, finish within budget:

* $t=1$: $7\to4$;
* $t=3$: $13\to8\to4$;
* $t=5$: $19\to11\to6\to3$;
* $t=6$: $22\to13\to8\to4$;
* $t=7$: $25\to15\to9\to5\to3$.

Monotonicity gives the same conclusion for smaller $s$. This completes the proof.

For example, for any fixed $t\ge8$ and every $k\ge t+1$, this applies to the full-order profile

$$
K_{3t+4,1^t,4^{k-t-1}},
$$

whose order is exactly $4k$. An exponent zero means that the corresponding repeated parts are absent. There are only $t+1$ parts unequal to four, independent of $k$. The analogous full-order examples for the five listed small $t$ hold for every even $k\ge t+1$. These are upper bounds, not assertions that the choice number of each graph equals $\ell(k)$. The case $k=2$ is already covered by [2].

## 5. Multiple oversized parts: explicit full-order residual

The sufficient condition is not limited to one oversized part. Let $t\ge20$ be even and fix two oversized parts each of size $s=3t/2+4$. Include $t$ singleton parts and let every remaining part have size four. The order is

$$
2s+t+4(k-t-2)=4k.
$$

Set $j=\lfloor t/4\rfloor$. For $t=20$ and $t=22$, respectively, $s=34,37$ and $j=5$, and $s(5/8)^5<5$ in each case. Increasing $t$ by four increases $s$ by six and $j$ by one; this multiplies $s(5/8)^j$ by $(5/8)(s+6)/s<1$. Hence $g_v(s)\le j$ for every even $t\ge20$ and $B=2g_v(s)\le2j\le t/2=b$. Corollary 3 proves

$$
\operatorname{ch}(K_{s,s,1^t,4^{k-t-2}})\le\ell(k)
$$

for all

$$
k\ge\max\left\{t+2,\left\lceil\frac{s(1+5B)+B+2}{4}\right\rceil\right\}.
$$

In particular at $t=20$, $s=34$, one has $g_v(34)=5$, $B=10$ and $k\ge437$ suffices. For any such fixed $t$ the order is exactly $4k$, the independence number exceeds four, and the number $t+2$ of parts unequal to four is fixed as $k$ grows. Thus the balanced theorem does not cover these graphs, and neither does the general bound of [2] at order $4k$. The public partial reports in [5,6] with logarithmic imbalance thresholds do not subsume this fixed-profile residual as $k$ tends to infinity. We take no credit here for overlap at smaller $k$ or for profiles where the imbalance grows sufficiently fast.

These examples illustrate a parameterized sufficient criterion, not a classification of all permissible exceptional profiles. In particular the general fourfold-order case remains outside the result of this note.

## 6. Reproduction and checks

The proof above is analytic and applies to unbounded orders. The accompanying Python 3 program uses only integer arithmetic and the standard library; it checks finite ranges of the stated budget identities, floor inequalities, monotonicity and explicit examples, as well as static-to-dynamic domination for finite tuples of oversized sizes. It does not enumerate list assignments, and those finite tests do not serve as the proof of the unbounded theorem. They are independent regression checks on the arithmetic and definitions used in the proof.

Run

~~~
python3 -B verify.py
~~~

to reproduce the accompanying verification log. The TeX file is a standalone-form Pandoc rendering of this Markdown source. These materials document an internally reviewed mathematical argument; they have not undergone external peer review.

## References

[1] J. A. Noel, *Choosability of Graphs with Bounded Order: Ohba's Conjecture and Beyond*, M.Sc. thesis, McGill University (2013), Conjectures 5.6 and 5.8. [Author preprint, arXiv:1309.0225v1](https://arxiv.org/pdf/1309.0225v1).

[2] J. A. Noel, D. B. West, H. Wu and X. Zhu, Beyond Ohba's conjecture: a bound on the choice number of $k$-chromatic graphs with $n$ vertices, European Journal of Combinatorics 43 (2015), 295--305, Conjecture 1.6 and Theorem 1.3. [DOI](https://doi.org/10.1016/j.ejc.2014.08.032); [author preprint, arXiv:1308.6739v3](https://arxiv.org/pdf/1308.6739v3).

[3] H. A. Kierstead, A. Salmon and R. Wang, On the choice number of complete multipartite graphs with part size four, European Journal of Combinatorics 58 (2016), 1--16, Theorem 7 and Lemma 8 (the Small Pot Lemma, with credit there to Kierstead and Reed--Sudakov). [DOI](https://doi.org/10.1016/j.ejc.2016.05.001); [author preprint, arXiv:1407.3817v1](https://arxiv.org/pdf/1407.3817v1).

[4] N. K. Vasudevan, K. Somasundaram and N. Narayanan, *List-Coloring and Chromatic-Choosability -- A Dynamic Survey* (2026), Section 7.1, Conjecture 7.3. [arXiv:2606.31702v1](https://arxiv.org/pdf/2606.31702v1).

[5] Graph-Theory-LLM-Proofs, public verdict for the choice number of $k$-chromatic graphs of bounded order, pinned commit 346c3b2a7166fac13e12bda4bea4f7588f4ec9f7 (partial claim, November 2026; not relied on). [Pinned verdict](https://github.com/graph-theory-AI/Graph-Theory-LLM-Proofs/blob/346c3b2a7166fac13e12bda4bea4f7588f4ec9f7/attacks_landmark/choice_number_of_k_chromatic_graphs_of_bounded_order/verdict.json).

[6] Same public record, associated pinned prompt recounting prior partial claims; cited only for reported scope. [Pinned prompt](https://github.com/graph-theory-AI/Graph-Theory-LLM-Proofs/tree/346c3b2a7166fac13e12bda4bea4f7588f4ec9f7/attacks_landmark/choice_number_of_k_chromatic_graphs_of_bounded_order).
