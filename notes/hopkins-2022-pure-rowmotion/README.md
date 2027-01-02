# Piecewise-linear rowmotion under autonomous reversal of pure posets

## Abstract

We prove the comparability-invariance conjecture of Sam Hopkins for piecewise-linear rowmotion on every finite poset whose comparability-graph components are pure (all inclusion-maximal chains in a component have the same cardinality). More generally, reversing a pure autonomous subset of an arbitrary finite poset preserves the rowmotion orbit lengths and the orbit sums of the down-degree contributions at each individual vertex. A chain-polytope decomposition into rank minima and normalized labels gives a conjugacy even when the surrounding poset is not pure. We also give an explicit conjugacy for arbitrary permutations of the layers of an autonomous ordinal sum of antichains. These statements hold at every positive integral height. The general conjecture for arbitrary nonpure comparability-isomorphic posets remains open here.

## 1. Problem and prior results

In Conjecture 4.38 of [1, arXiv version 3, p. 42], Hopkins asks whether finite posets $P,Q$ with isomorphic comparability graphs have a bijection between their piecewise-linear rowmotion orbits on height-$\ell$ $P$-partitions and $Q$-partitions, for every integer $\ell\geq 1$, preserving the length and the sum of the down-degree statistic of each orbit.

The piecewise-linear rowmotion construction originates in Einstein and Propp [10]. A $P$-partition of height $\ell$ is a weakly order-preserving function $f:P\longrightarrow\{0,1,\ldots,\ell\}$. We adjoin formal bottom and top elements with labels $0$ and $\ell$. For each $p\in P$, define its contribution to the down-degree by

$$d_p^P(f)=\min_{q>p} f(q)-f(p),\qquad d^P(f)=\sum_{p\in P}d_p^P(f),$$

where a minimum over no ordinary upper elements is $\ell$. The minimum can equivalently be taken over upper covers in the augmented poset. This is exactly the multiplicity of $p$ as a maximal element of the ideals $\{q:f(q)\leq i\}$ for $0\leq i<\ell$, summed over $i$, and hence is the statistic in [1].

The conjecture at $\ell=1$ is [1, Proposition 4.10], whose proof in fact preserves the separate vertex contributions. For all heights, the dual-poset case is [4, Theorem 2.2.1], and the broom/diamond family is [3, Proposition 2.2.3]. Hopkins checked all connected posets on at most eight vertices for heights $2,3,4$; that finite verification is not new here. Chen's [4, Conjecture 2.2.4 and Theorem 2.2.6] concerns a proposed reflection of labels within an autonomous interval and a conditional implication for orbits. We do not assume that conjecture or use that reflection. The global down-degree distribution is already a comparability invariant by [1, Proposition 3.15]; the question here is a finer orbit invariant. The adjacent comparability-invariance results for $K$-promotion and ordinary rowmotion on order ideals of a product with a chain in [5, Theorem 5.1 and Corollary 5.2] concern different dynamics. In particular [1, Remark 4.20] distinguishes piecewise-linear rowmotion on $P$-partitions from ordinary rowmotion on order ideals of $P\times[\ell]$.

A nonempty subset $A\subseteq P$ is autonomous if each element outside $A$ is below all of $A$, above all of $A$, or incomparable with every element of $A$. Dualizing $A$ reverses exactly the relations internal to $A$; all other relations are unchanged. The resulting order has the same labeled comparability graph. A poset is called pure here if all its inclusion-maximal chains have the same cardinality, rather than merely requiring a locally consistent rank function. A pure poset with maximal chains of cardinality $r$ has ranks $A_1,\ldots,A_r$ which are antichains, and every maximal chain meets each rank once: the length of a maximal chain below any element is uniquely determined by completing it with a fixed maximal chain above that element.

**Theorem 1 (local reversal).** Let $A$ be a nonempty pure autonomous subset of a finite poset $P$, and let $Q$ be obtained by dualizing $A$. For every positive integer $\ell$ there is a bijection, indeed an equivariant bijection of the underlying finite rowmotion state spaces, taking every orbit $O$ to an orbit $O'$ such that

$$|O|=|O'|,\qquad \sum_{f\in O} d_p^P(f)=\sum_{g\in O'}d_p^Q(g)\quad(p\in P).$$

The equality is asserted for sums, not for the order or multiset of individual values along the orbit.

**Theorem 2 (componentwise pure comparability graphs).** If every connected component of the comparability graph of $P$ induces a pure poset, then for every $Q$ with isomorphic comparability graph, and every positive integer $\ell$, the conclusion of Hopkins's Conjecture 4.38 holds. In fact for any fixed graph isomorphism $\iota:P\longrightarrow Q$, the individual vertex sums are preserved with $p$ matched to $\iota(p)$.

**Theorem 3 (layer reordering).** In Theorem 1, if $A$ is an ordinal sum of nonempty antichains, one may instead reorder those antichain layers by any permutation. The same equivariant bijection and labeled vertex-sum conclusion hold.

All three results will follow from a decomposition of the integer points of a chain polytope. No assertion is made for an unrestricted nonpure autonomous reversal.

## 2. Transfer to chain coordinates

For a finite poset $P$, use the chain-label space

$$C_\ell(P)=\{c:P\longrightarrow\mathbb Z_{\geq0}:\ \sum_{p\in K}c_p\leq\ell\text{ for every chain }K\}.$$

The constraints may be restricted to maximal chains. Chains in a poset are exactly the cliques of its comparability graph; thus the space depends only on the labeled graph. The upper transfer map $c_p=d_p^P(f)$ is a bijection from height-$\ell$ partitions onto $C_\ell(P)$, with inverse

$$ f(p)=\ell-\max_{K\text{ a chain starting at }p}\sum_{q\in K}c_q. $$

Indeed, if $M(p)$ is that maximum, then $M(p)=c_p+\max_{q>p}M(q)$ (empty maximum zero), and the formula follows recursively from the upper-gap definition. Also $0\leq M(p)\leq\ell$, and $M$ is weakly decreasing in the order, so the formula produces a valid partition. This is Stanley's order-to-chain transfer [6], in the upper convention of [1, Section 2.1]. In particular $d_p^P(f)=c_p$ pointwise.

For each vertex $p$, define the chain toggle $T_p$ by leaving other coordinates fixed and replacing

$$c_p\longmapsto \ell-c_p-\max_{K\ni p}\sum_{q\in K\setminus\{p\}}c_q.\qquad (1)$$

The right side is nonnegative and its addition to any chain through $p$ respects the bound. Thus $T_p$ is a well-defined involution, and incomparable vertices have commuting toggles. These chain toggles and their relation to rowmotion are classical [2, Proposition 3.6 and Theorem 3.21]; we give the exact conventions and an elementary verification below.

Let $f'$ be order-polytope rowmotion, applying the usual order toggles from top to bottom: the updated label at $p$ is the maximum lower label plus the minimum upper label minus the old label. As the upper labels have already been updated while lower labels have not, the resulting upper transfer is

$$d_p^P(f')=f(p)-\max_{q<p} f(q).\qquad (2)$$

Here and below an empty lower maximum is zero. In the chain-label space, apply the chain toggles from bottom to top in any linear extension. By induction at the moment of toggling $p$, the lower labels already have the form $f(q)-\max_{v<q}f(v)$, whose largest total on a chain strictly below $p$ is $\max_{q<p}f(q)$: this is the lower version of the transfer recurrence. The original upper labels are still $d_q^P(f)$, whose largest total on a chain strictly above $p$ is $\ell-\min_{q>p}f(q)$. A lower chain and an upper chain can be joined through $p$. Substituting these maxima and the original $d_p^P(f)$ in (1) produces (2). Induction proves that this bottom-to-top chain toggle word is conjugate to the top-to-bottom order rowmotion by the upper transfer. In particular its orbit sums of $c_p$ are exactly the claimed vertex sums of $d_p^P$.

## 3. Autonomous subsets and an effective capacity

Fix an autonomous subset $A$. It can be made a consecutive block in a linear extension: contract $A$ to one element of the quotient order, choose a linear extension there, and expand the new element by any linear extension of $A$. In the dualized order the same outside sequence is possible, but the internal extension is reversed. An outside chain toggle acts on the common chain-label space (1).

For a label $c$ write

$$W_A(c)=\max_{K\subseteq A\text{ a chain}}\sum_{p\in K}c_p.$$

Because $A$ is autonomous, a chain containing any element of $A$ and any specified outside elements can include any chain in $A$ while keeping those outside elements. Hence, for fixed outside labels, the constraints on the internal labels are exactly the chain constraints of $A$ with capacity

$$M=\ell-\max_{D}\sum_{p\in D}c_p,\qquad (3)$$

where $D$ ranges over outside chains all of whose elements are comparable to $A$ (the empty chain is included). Such chains may combine elements below and above $A$, since any such elements are mutually comparable across $A$. Every chain internal to $A$ can be combined with $D$. Also, any outside constraints not using $A$ are independent of internal labels. In particular $M\geq W_A(c)$ for a feasible state. During the consecutive $A$ block, the capacity is fixed, and its toggles are exactly the chain toggles of $A$ with bound $M$.

Conversely, for a toggle at an outside vertex $p$, the maximum in (1) either uses only outside labels or uses an outside chain through $p$ compatible with $A$ and the maximum internal weight $W_A(c)$. This second case is possible only when $p$ is comparable to $A$. Therefore a change of internal labels which preserves $W_A$ and fixes outside labels commutes with every outside toggle, provided the change itself is independent of the outside labels. It preserves global feasibility for the same reason. These arguments include the cases $A=P$, or $A$ incomparable to every outside vertex.

## 4. Rank minima and shape dynamics

Now assume $A$ is pure with ranks $A_1,\ldots,A_r$. For each $i$ put

$$a_i=\min_{p\in A_i} c_p,\qquad u_p=c_p-a_i\quad (p\in A_i),\qquad H=\max_{K\subseteq A\text{ a maximal chain}}\sum_{p\in K}u_p.$$

The normalized shape $u$ has minimum zero on every rank. Since every maximal chain meets each rank exactly once, the weight separates as

$$W_A(c)=H+\sum_{i=1}^r a_i.$$

Define the slack $s=M-W_A(c)\geq0$. For each rank $i$ and $p\in A_i$ let

$$B_p(u)=\max_{K\ni p}\sum_{q\in K\setminus\{p\}}u_q,$$

where $K$ ranges over maximal chains of $A$. Such a chain exists, and $B_p$ depends only on labels in other ranks. If all vertices in rank $i$ are toggled at capacity $M$, their toggles commute, and (1) gives, for $p\in A_i$,

$$c'_p=M-(a_i+u_p)-\sum_{j\ne i}a_j-B_p=s+H-u_p-B_p.$$

The vector $u'_p=H-u_p-B_p$ on this rank and $u'_p=u_p$ off it is nonnegative. Its minimum on rank $i$ is zero because a chain attaining $H$ has some $p$ in that rank and then $u_p+B_p=H$. Its maximum chain sum still equals $H$: for any maximal chain through a rank-$i$ element $p$, the new sum is at most $H-u_p\leq H$, and for a vertex $p$ with old $u_p=0$, take a maximal chain realizing $B_p$ to attain equality. Thus toggling rank $i$ acts by

$$ (a_i,s)\longmapsto(s,a_i),\qquad u\longmapsto\phi_i(u),\qquad (4)$$

where $\phi_i$ is the just-defined update of the shape. Since $H$ and other ranks are unchanged, $B_p$ is unchanged, so $\phi_i$ is itself an involution. Crucially, the shape map is independent of $M$ and all minima $a_i$. The updated slack is indeed the old $a_i$ by the formula for $W_A$.

For a fixed integer $H\geq0$, the set of normalized nonnegative integer shapes of maximum chain sum $H$ is finite, since every vertex belongs to a maximal chain and each $u_p\leq H$. It is preserved by all the maps $\phi_i$. Let

$$\Phi=\phi_r\circ\cdots\circ\phi_1.$$

The consecutive $A$ block in $P$, taken in bottom-to-top rank order, sends the minima and slack as

$$(a_1,a_2,\ldots,a_r,s)\longmapsto(s,a_1,\ldots,a_{r-1},a_r),\qquad u\longmapsto\Phi(u).\qquad (5)$$

In $Q$ the ranks are traversed in the opposite order, so the same update is inverted, retaining the original labels of vertices and ranks. Equations (4) and (5) hold at each fixed capacity, however that capacity was produced by the surrounding labels.

On the finite shape space of each $H$, choose a reflection $J_H$ of each $\Phi$-cycle: choose one representative $u_0$ (for example lexicographically least after fixing a vertex order), and send $\Phi^j(u_0)$ to $\Phi^{-j}(u_0)$. This defines an involution satisfying

$$J_H\Phi=\Phi^{-1}J_H.$$

It keeps each labeled shape orbit setwise. On the rank minima use the reversal $a_i\mapsto a_{r+1-i}$, leaving slack unchanged. This conjugates the cyclic rotation in (5) to its inverse. The internal map $J$ on chain labels combines that reversal of the rank minima with the shape reflection $J_H$:

$$J(c)_p=a_{r+1-i}+(J_H(u))_p\quad(p\in A_i).\qquad (6)$$

Outside $A$ leave all labels unchanged. The map (6) is an involution: minima and normalized shapes can be recovered uniquely, and $H$ is preserved. It preserves $W_A$, hence global feasibility and all outside toggles by Section 3. The construction is independent of the outside labels, and it conjugates the $A$ block to the reversed block at every effective capacity $M$. Therefore it conjugates the entire chain-toggle word for $P$ to that for $Q$. This proves the equivariance and equal orbit lengths in Theorem 1.

## 5. Labeled vertex orbit sums

Let $O$ be a full chain-rowmotion orbit in $P$ of length $L$. Record the minima and shape of the module at the start of each complete sweep, indexing times cyclically by $t\in\mathbb Z/L\mathbb Z$. Outside toggles do not change those coordinates; the internal block advances the shape by one application of $\Phi$, and (5) implies

$$a_i(t+1)=a_{i-1}(t)\qquad(2\leq i\leq r).$$

Consequently all $r$ rank-minimum sums $\sum_t a_i(t)$ agree. The shape sequence repeats one $\Phi$-cycle an integral number of times because the full state returns after $L$ sweeps. Reflecting that shape cycle preserves its multiset of labeled shapes, including the number of repetitions. It follows that for every individual $p\in A_i$,

$$\sum_{t=0}^{L-1}J(c(t))_p
=\sum_{t=0}^{L-1}a_{r+1-i}(t)+\sum_{t=0}^{L-1}(J_H(u(t)))_p
=\sum_{t=0}^{L-1}c(t)_p.$$

For outside vertices the coordinates are unchanged at each matched state. Using the transfer of Section 2, this proves every equality of Theorem 1. This is an orbit-sum equality, not an assertion that the numerical contributions appear in the same sequence.

## 6. Pure comparability graphs

Use the standard elementary-reversal theorem for transitive orientations of a comparability graph, stated in [1, Lemma 2.4] and used in [1, Proposition 4.10]. After identifying vertices by any prescribed graph isomorphism, any two posets with that fixed labeled comparability graph are joined by a sequence of autonomous dualizations. Hopkins attributes the first published proofs of this result to Dreesen, Poguntke and Winkler [7] and Kelly [8]; see also [9, Theorem 3], explicitly stated on a fixed vertex set.

Suppose first that $P$ is pure. Every intermediate order is pure because its maximal chains are the inclusion-maximal cliques of the fixed graph. Every autonomous nonempty subset $A$ in a pure order is itself pure: choose any maximal chain through the contracted vertex in the quotient by $A$. Replacing that vertex by any maximal chain of $A$ gives a maximal chain of the entire order, since a new outside vertex would extend the quotient chain, and a new inside vertex would extend the chosen chain in $A$. The fixed quotient chain contributes a fixed number of vertices. Equality of all resulting ambient maximal-chain cardinalities therefore forces equality of the cardinalities inside $A$. Thus each elementary reversal is covered by Theorem 1. Composing the resulting equivariant bijections preserves each labeled vertex sum.

If purity holds separately in every connected comparability component, apply this reasoning in each component under the prescribed graph isomorphism. Rowmotion on the whole poset is the product of the component rowmotions, as toggles in different components are independent. The componentwise equivariant bijections give a whole equivariant bijection. Explicitly, when component orbits have lengths $L_1,\ldots,L_m$, each product orbit has length $L=\operatorname{lcm}(L_1,\ldots,L_m)$; its contribution at a vertex in component $i$ is $L/L_i$ times the corresponding component-orbit sum. Thus the preserved sums remain preserved. The empty poset has a single trivial state and is vacuous. Theorem 2 follows.

## 7. Permuting complete antichain layers

Suppose instead that the autonomous module $A=A_1\oplus\cdots\oplus A_r$ is an ordinal sum of antichains. Its maximal chains consist of an arbitrary choice of one vertex per layer. With the rank minima and shapes as before, set $D_i=\max_{p\in A_i}u_p$. Then $H=\sum_i D_i$, and the rank-$i$ shape map from Section 4 simply sends $u_p$ to $D_i-u_p$ for $p\in A_i$. It leaves all other ranks unchanged and preserves $D_i$. These reflections commute, so their full composition is independent of layer order.

Let the new order of the same layers be $A_{\sigma(1)},\ldots,A_{\sigma(r)}$. Match states by retaining every $u_p$ and outside coordinate, and assigning the old minimum $a_i$ to the layer occupying position $i$ in the new order, namely $A_{\sigma(i)}$. This bijection preserves $W_A$ (and is independent of outside labels); its inverse uses the inverse layer permutation. It intertwines the cyclic rotation of minima and slack in (5) in the two orders, and also intertwines the same commuting shape reflections. Exterior toggles commute with the map by Section 3, proving the equivariance. The minimum orbit sums at all positions agree by Section 5, and labeled shapes have not changed under this map. Hence every vertex sum is preserved. This proves Theorem 3, which permits more than just reversal of layers.

## 8. A genuinely nonpure ambient example

For every integer $m\geq3$, form a height-two poset $A$ on labels $a_0,\ldots,a_{2m}$: each even-indexed vertex is below its neighboring odd-indexed vertices, and there are no other strict relations in $A$. Its comparability graph is a path, its maximal chains all have two vertices, and it has $m+1$ minimal and $m$ maximal elements.

Add two vertices $u,x$ with $a_i<u$ for every $i$ and $x<u$, but with $x$ incomparable to all of $A$. The resulting $P$ is connected and nonpure: it has maximal chains of cardinalities two and three. The subset $A$ is proper and autonomous. Reversing $A$ gives $Q$, whose comparability graph is unchanged and which is also nonpure. The two orders are not isomorphic, as $P$ has $m+2$ minimal elements whereas $Q$ has $m+1$; both have exactly one maximal element, so they are not global duals either. Their order sizes $2m+3$ are unbounded and exceed eight. Theorem 1 proves the required orbit correspondence for every height, even though the surrounding orders are nonpure and the flipped module is not an ordinal sum of antichains. This family is distinct from the earlier broom/diamond family.

## 9. Scope and verification

The proofs above are independent of computer enumeration. The accompanying Python program checks the order of the chain toggle word against direct order rowmotion and the transfer, the explicit conjugacies in (6) and Section 7, and every individual vertex orbit sum in several finite examples. It includes the nonpure alternating-path example and a pure module with three ranks. The tests illustrate the formulas; they are not a finite cutoff used to establish the unbounded theorems. The conclusions cover all integral heights and arbitrary exterior posets under the stated local purity or layer hypotheses. We make no claim here about irrational real labels, birational rowmotion, arbitrary nonpure modules or the unrestricted Conjecture 4.38. The known cases cited in Section 1 are credited as prior results. Targeted title and statement searches did not locate a prior proof of the pure-component orbit result or this rank-minimum decomposition; this is not a claim of absolute priority or external peer review.

## References

[1] S. Hopkins, Minuscule doppelgängers, the coincidental down-degree expectations property, and rowmotion, *Experimental Mathematics* 31(3) (2022), 946–974. DOI: [10.1080/10586458.2020.1731881](https://doi.org/10.1080/10586458.2020.1731881); [arXiv:1902.07301v3](https://arxiv.org/abs/1902.07301v3).

[2] M. Joseph, Antichain toggling and rowmotion, *Electronic Journal of Combinatorics* 26(1) (2019), #P1.29. DOI: [10.37236/7454](https://doi.org/10.37236/7454); [arXiv:1709.09331v3](https://arxiv.org/abs/1709.09331v3).

[3] K. J. Hepp, *Rowmotion on Doppelgänger Pairs*, Reed College thesis, December 2020. [Author thesis PDF](https://people.reed.edu/~davidp/homepage/students/hepp.pdf).

[4] X. Chen, *Rowmotion over P-partitions*, Reed College thesis, September 2021. [Author thesis PDF](https://people.reed.edu/~davidp/homepage/students/chen.pdf).

[5] O. Pechenik, Minuscule analogues of the plane partition periodicity conjecture of Cameron and Fon-Der-Flaass, *Combinatorial Theory* 2(1) (2022), #15. [Journal article](https://escholarship.org/uc/item/6ws3v6xn).

[6] R. P. Stanley, Two poset polytopes, *Discrete & Computational Geometry* 1 (1986), 9–23. DOI: [10.1007/BF02187680](https://doi.org/10.1007/BF02187680).

[7] B. Dreesen, W. Poguntke and P. Winkler, Comparability invariance of the fixed point property, *Order* 2(3) (1985), 269–274.

[8] D. Kelly, Invariants of finite comparability graphs, *Order* 3(2) (1986), 155–158.

[9] K. P. Bogart, J. D. Laison, G. Isaak and A. N. Trenk, Comparability invariance results for tolerance orders, *Order* 18 (2001), 281–294, Theorem 3. [Author-hosted published PDF](https://people.willamette.edu/~jlaison/comparability_invariance.pdf).

[10] D. Einstein and J. Propp, Piecewise-linear and birational toggling, *FPSAC 2014*, DMTCS Proceedings AT (2014), 513–524. [arXiv:1404.3455](https://arxiv.org/abs/1404.3455).
