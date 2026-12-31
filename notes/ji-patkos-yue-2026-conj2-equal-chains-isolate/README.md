# Constant induced saturation for $m$ equal chains and one isolated point

## Statement

Let $C_k$ denote the chain on $k$ elements, and let $mC_k+C_1$ denote the disjoint union of $m$ such chains and one additional isolated point. Elements belonging to different components are incomparable. An induced copy of a poset in the Boolean lattice $2^{[n]}$ preserves both comparability and incomparability. A family is induced $P$-saturated if it has no induced copy of $P$, while adjoining any set not already in the family creates such a copy. Write $\operatorname{sat}^*(n,P)$ for the minimum size of such a family.

**Theorem.** For all integers $m\ge 1$, $k\ge 2$, and $n\ge 1$, let
$$
q=\min\{s\ge0:\binom{s}{\lfloor s/2\rfloor}\ge m\}.
$$
Then
$$
\operatorname{sat}^*(n,mC_k+C_1)\le 2^{q+k}.
$$
In particular, for any fixed $m,k$ the saturation number is bounded independently of $n$.

Ji, Patkós and Yue (2026) conjectured that the induced saturation number of any disjoint union of chains of unequal lengths is bounded. They recorded the earlier result for a unique longest chain and proved it for $2C_k+C_1$; in Section 3 they singled out the general $mC_k+C_1$ case of Conjecture 2 as one they could not settle. The theorem above establishes that entire subfamily. It does not cover arbitrary unions of unequal-length chains.

## 1. Construction

If $n\le q+k$, an inclusion-maximal $P$-free family exists by finiteness and has at most $2^n\le 2^{q+k}$ sets. Thus assume $n\ge q+k+1$.

Partition the ground set into three disjoint blocks $L,W,R$, with
$$
|L|=q,\qquad |W|=k-1,\qquad |R|=n-q-k+1\ge2.
$$
Choose $m$ distinct subsets $A_1,\ldots,A_m$ of $L$, each of size $\lfloor q/2\rfloor$. This is possible by the definition of $q$; they form an antichain. For each $i$ define the family
$$
\mathcal F_i=\{A_i\cup U\cup E:U\subseteq W,\ E\in\{\varnothing,R\}\},
\qquad
\mathcal F=\bigcup_{i=1}^m\mathcal F_i.
$$
The lower part of $\mathcal F_i$ consists of the sets with $E=\varnothing$, and the upper part of those with $E=R$. Taking the whole nonempty block $R$ as one coordinate shows that each $\mathcal F_i$ is isomorphic to the $k$-dimensional Boolean lattice $B_k$. Any sets from different $\mathcal F_i$ are incomparable, because their intersections with $L$ are the distinct equicardinal tags $A_i$.

## 2. The starting family is $mC_k+C_1$-free

The original paper uses the endpoint observation in a related Boolean-lattice construction (Lemma 3(1)). Here, a chain on $k$ elements in $B_k$ must contain its least or its greatest element: if it contained neither, it could use only the $k-1$ intermediate ranks, at most one set per rank. The least and greatest elements are each comparable with every element of $B_k$. Consequently any $k$-chain in $\mathcal F_i$ has a member comparable with every set of its fiber $\mathcal F_i$.

Suppose an induced $mC_k+C_1$ occurred in $\mathcal F$. Each of its $k$-chains lies in one fiber (because $k\ge2$ and distinct fibers are incomparable). No two of those chains can use the same fiber by the preceding observation. Thus they use all $m$ fibers. The isolated set must belong to one of those fibers and is comparable to some member of its $k$-chain, a contradiction.

## 3. Any set splitting $R$ creates the required poset

Let $G\subseteq[n]$ satisfy
$$
\varnothing\ne G\cap R\ne R.
$$
Write $X=G\cap L$ and $Z=G\cap W$. Such a $G$ is not in $\mathcal F$.

### Case A: $X$ is not any chosen tag

For each $i$, if $A_i\subseteq X$, the containment is strict; use a full $k$-element chain of the upper part of $\mathcal F_i$. Every member contains $R$, so it is not a subset of $G$. Conversely, $G$ contains an element of $X\setminus A_i$, so $G$ is not a subset of any member of the chosen chain.

If $A_i\not\subseteq X$, use a full $k$-element chain of the lower part. Each member contains an element of $A_i\setminus X$, and therefore is not a subset of $G$. As $G$ has a nonempty intersection with $R$, it is not a subset of any lower-part member.

Both the lower and the upper parts contain $k$-chains, since each is a copy of $B_{k-1}$. The $m$ selected chains are mutually incomparable, and every one is incomparable to $G$. Hence these chains together with $G$ form the desired induced poset.

### Case B: $X=A_j$ for a chosen tag

Every set with this tag is incomparable with every member of each other fiber. We may therefore take an arbitrary $k$-chain in every $\mathcal F_i$ with $i\ne j$, and it remains only to construct $C_k+C_1$ in $\mathcal F_j\cup\{G\}$. In the following constructions suppress the common tag $A_j$, so $G=Z\cup R'$ where $\varnothing\subsetneq R'\subsetneq R$.

If $Z=\varnothing$, choose $v\in W$. Form the chain starting with $G=R'$, then $R$, and then successively add all $k-2$ elements of $W\setminus\{v\}$. These are $k$ distinct strictly increasing sets. The lower-part set $\{v\}$ is incomparable to each: it contains $v$, which none of them contains, and it omits the nonempty portion of $R$ in each.

If $Z=W$, choose $w\in W$. Form a full chain on the nonempty subsets of $W$ starting at $\{w\}$ and ending at $W$, and append $G=W\cup R'$. This gives $k-1$ lower-part sets followed by $G$, hence a $k$-chain. The upper-part set $R$ is incomparable to each: it lacks $w$, which they contain, and contains a member of $R\setminus R'$, which they all omit.

In the remaining case $\varnothing\subsetneq Z\subsetneq W$, choose $w\in Z$, $v\in W\setminus Z$. Form the chain consisting, in order, of:

- a lower-part chain from $\{w\}$ to $Z$, with $|Z|$ sets;
- the newly adjoined set $G=Z\cup R'$;
- an upper-part chain from $Z\cup R$ to $(W\setminus\{v\})\cup R$, with $k-1-|Z|$ sets.

The two joins are strict because $R'$ is nonempty and proper. The resulting chain has $|Z|+1+(k-1-|Z|)=k$ elements. The upper-part set $R\cup\{v\}$ is incomparable to every chain member: it has $v$ and lacks $w$, while all chain members have $w$ and lack $v$.

In all three cases restore the tag $A_j$. The resulting $C_k+C_1$, together with the $m-1$ other fiber chains, is an induced $mC_k+C_1$. This proves Case B and completes the argument for every set splitting $R$. In particular $k=2$ is covered by the first two subcases, since a one-element $W$ has no nonempty proper subset.

## 4. From the construction to saturation

It is not necessary that $\mathcal F$ already be saturated against all sets that contain either none or all of $R$. Let
$$
\mathcal H=\{S\subseteq[n]:S\cap R\in\{\varnothing,R\}\}.
$$
Every member of the starting family lies in $\mathcal H$. Choose an inclusion-maximal induced $P$-free family $\mathcal F'$ between $\mathcal F$ and $\mathcal H$. There is such a family by finiteness and the result of Section 2.

Adjoining a member of $\mathcal H\setminus\mathcal F'$ produces an induced $P$ by maximality. Adjoining a set outside $\mathcal H$ also produces an induced $P$, because its witness in $\mathcal F\cup\{G\}$ constructed in Section 3 remains present in $\mathcal F'\cup\{G\}$. Membership of additional sets never destroys an induced copy on its existing vertices.

Thus $\mathcal F'$ is induced $P$-saturated. There are $q+k-1$ unrestricted core coordinates and two choices for the entire block $R$, giving
$$
|\mathcal F'|\le|\mathcal H|=2^{q+k}.
$$
This proves the theorem. $\square$

## References, scope and verification

1. S. Ji, B. Patkós and E. Yue, [Poset Saturation of Unions of Chains](https://doi.org/10.1007/s11083-026-09731-6), *Order* 43 (2026), article 17. Conjecture 2 (p. 2), Theorems 1 and 3 (p. 3) and the discussion of the unresolved $mC_k+C_1$ case (pp. 11–12). The preprint [arXiv:2505.23128v2](https://arxiv.org/abs/2505.23128v2) numbers the conjecture 1.2.
2. B. Keszegh, N. Lemons, R. R. Martin, D. Pálvölgyi and B. Patkós, [Induced and non-induced poset saturation problems](https://doi.org/10.1016/j.jcta.2021.105497), *Journal of Combinatorial Theory, Series A* 184 (2021), 105497. Theorem 3.8, Proposition 3.18 (earlier bounded cases), and the coordinate-amplification principle around Proposition 3.4 and Corollary 3.5.

3. [JuryBu/swarm_math, note 635, fixed revision be783884f385053cc7d1f28a6d1d4a2477880467](https://github.com/JuryBu/swarm_math/blob/be783884f385053cc7d1f28a6d1d4a2477880467/results/635_ji_patkos_yue_2505_23128v2_poset_induced_saturation/proof.md). This online research draft uses a single expanded coordinate and gives nine specific bounded templates in Theorem 5, including $3C_2+C_1$ and $3C_3+C_1$, and it leaves the infinite family unresolved.

The bound is proved directly for all $m,k$, rather than inferred by checking finitely many parameter values. The cases $m=1,2$ and specific small instances have earlier proofs; the contribution presented here is the uniform construction for the unbounded parameter family, not those earlier cases.

Run **python3 verify.py** (Python 3.10 or later, standard library) to test the explicit witnesses on finite parameter ranges. The checker independently confirms membership, all strict chain relations, all cross-component incomparabilities and the boundary cases of the witness construction. It does not enumerate the greedy completion. It is auxiliary only; the all-parameter argument is the mathematical proof above.

This AI-assisted research note was prepared with internal independent AI mathematical review. It is not an externally refereed journal paper, a formal proof-assistant certification, or a claim of absolute priority.
