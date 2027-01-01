---
title: "The Bender–Knuth group of an even zigzag poset is symmetric"
date: "2027-01-02"
---

# 1. Statement and scope

Let \(Z_n\) denote the zigzag (fence) poset on vertices \(v_1,\ldots,v_n\), with cover relations
\[
v_1<v_2>v_3<v_4>\cdots.
\]
Write a linear extension as the ordered list of its vertices, and denote the finite set of extensions of a finite poset \(P\) by \(\mathcal L(P)\). For \(1\le i<|P|\), the Bender–Knuth involution \(t_i\) exchanges the entries in list positions \(i,i+1\) if they are incomparable in \(P\), and otherwise fixes the list. Set
\[
G(P)=\langle t_1,\ldots,t_{|P|-1}\rangle
       \le \operatorname{Sym}(\mathcal L(P)).
\]
These are the conventions of Chiang, Hoang, Kendall, Lynch, Nguyen, Przybocki and Xia [1, Definitions 2.4, 2.5 and 2.7]. Conjecture 4.17 in [1] asserts equality with the entire symmetric group for even zigzag posets. The authors report computational verification for even \(n\le10\), as well as failures at the odd sizes \(5,7,9\).

**Theorem.** For every positive even integer \(n\),
\[
G(Z_n)=\operatorname{Sym}(\mathcal L(Z_n)).
\]

We give an induction in which a single connected prefix fiber supplies an alternating group supported on that fiber alone. An orbit argument for pairs of adjacent extensions then spreads its three-cycles to the entire extension set. Finally, one generator is odd. Neither the induction nor its base requires a group-order computation.

Throughout, \(\operatorname{Alt}(X)\) denotes the alternating group of a finite set \(X\), also regarded, when \(X\subseteq Y\), as a subgroup of \(\operatorname{Sym}(Y)\) fixing \(Y\setminus X\) pointwise. We compose permutations right to left. We use the elementary simplicity of the alternating group on at least five letters.

# 2. A group-theoretic separation lemma

For a fixed finite nonabelian simple group \(A\), say that a finite group avoids \(A\) if no subgroup has a quotient isomorphic to \(A\).

**Lemma 1.** Groups that avoid \(A\) are closed under taking subgroups, finite direct products and extensions.

**Proof.** The subgroup assertion follows from the definition. For the extension assertion, suppose \(N\) is normal in \(K\) and both \(N\) and \(K/N\) avoid \(A\). If some subgroup \(H\le K\) admits an epimorphism \(f:H\to A\), then the image of the normal subgroup \(H\cap N\) is normal in \(A\). If that image is \(A\), then a subgroup of \(N\) has quotient \(A\). If the image is trivial, then \(f\) descends to an epimorphism from \(H/(H\cap N)\), a subgroup of \(K/N\), onto \(A\). Both alternatives contradict the hypotheses. A finite direct product follows by repeated application to the coordinate projections. \(\square\)

In particular, for an integer \(E\ge5\), every symmetric group on \(d<E\) letters avoids the simple group \(\operatorname{Alt}([E])\), since
\[
d!\le (E-1)!<E!/2=|\operatorname{Alt}([E])|.
\]
The point of Lemma 1 is that we can use this order comparison in an extension or a product even when the total order is very large.

**Lemma 2 (disconnected posets).** Let \(P\) be a disjoint union of nonempty components \(P_1,\ldots,P_h\), with \(m=\sum_j|P_j|\). Suppose \(m<E\) and \(|\mathcal L(P_j)|<E\) for all \(j\), where \(E\ge5\). Then \(G(P)\) avoids \(\operatorname{Alt}([E])\).

**Proof.** Encode a linear extension by its component word (a word of length \(m\) whose letter at a position is the component containing that vertex) and one internal extension for each component. These data are independent: every word with the prescribed multiplicities and every tuple of internal extensions yields an extension of \(P\). This is the same component-and-shuffle description used in [1, Section 3.2.1].

The induced action of \(t_i\) on component words is simply the position transposition \(i,i+1\). If the letters differ, the actual vertices are incomparable; if they agree, the component word is unchanged. Thus the induced permutation group of words is an image of a subgroup of \(\operatorname{Sym}([m])\) (in fact of the whole position-permutation group).

Let \(K\) be the kernel of this action. For a fixed initial component word, follow any expression in the \(t_i\). The successive component words depend only on the initial word and the expression. In a step that exchanges different component letters, no internal extension changes. In a step with equal component letters, the action on that component's internal extension is its own Bender–Knuth involution at the rank determined by the number of earlier letters of that component. This rank does not depend on the internal extensions. Consequently, an element of \(K\) acts on the fiber of each component word as a product of separate internal BK permutations. The restriction to all the word fibers is faithful on \(K\); hence \(K\) embeds in a finite direct product, over words and components, of groups \(G(P_j)\). Each \(G(P_j)\) is a subgroup of a symmetric group of degree less than \(E\). Both the kernel and the induced group of words therefore avoid \(\operatorname{Alt}([E])\). Lemma 1 proves the claim. \(\square\)

Let \(E_j=|\mathcal L(Z_j)|\), including \(E_0=1\). Reversing every order relation does not change the number of extensions, so an oppositely oriented fence of length \(j\) has the same count. For \(j\ge3\), delete the terminal vertex \(v_j\). It is comparable only to its neighbor \(v_{j-1}\), which in the residual fence is separated from the relevant extreme by its other neighbor \(v_{j-2}\): if \(v_j\) is maximal, \(v_{j-1}\) cannot be last, and if \(v_j\) is minimal, \(v_{j-1}\) cannot be first. Thus every extension of the remaining fence admits at least two distinct positions in which to insert \(v_j\). In particular,
\[
E_j\ge2E_{j-1}\qquad(j\ge3).
\]
We have \(E_1=E_2=1\), \(E_4=5\) (the list is given in Section 6). It follows that \(E_m>m\) for \(m\ge4\), and \(E_l<E_m\) for \(0\le l<m\) in this range.

# 3. Oddness of the second involution

**Lemma 3.** For every even \(n\ge4\), \(t_2\) is an odd permutation of \(\mathcal L(Z_n)\).

**Proof.** First, \(E_l\) is even for odd \(l\ge3\). Reflection of an odd fence reverses its physical vertex order while preserving its partial order, and gives a nonidentity automorphism of order two. A linear extension fixed by that automorphism would fix each vertex, which is impossible. Therefore extensions pair off.

Also \(E_l\) is odd for every even \(l\ge0\). For an even fence of positive length \(l\), its last vertex in a linear extension must be some maximal vertex \(v_j\), \(j\) even. Deleting it leaves two disjoint fences of lengths \(j-1\) and \(l-j\), up to orientation. Shuffling their internal extensions gives
\[
E_l=\sum_{\substack{2\le j\le l\\j\ \mathrm{even}}}
\binom{l-1}{j-1} E_{j-1}E_{l-j}.
\]
All terms with \(j\ge4\) are even by the preceding observation. The \(j=2\) term has parity \(E_{l-2}\), since \(l-1\) is odd and \(E_1=1\). Induction from \(E_0=1\) proves the assertion.

We count the transpositions in the disjoint-cycle decomposition of \(t_2\). Each is specified by a first vertex \(p\), an unordered pair \(\{q,r\}\) of distinct minimal vertices of \(Z_n\setminus\{p\}\), and an extension of the remaining poset \(Z_n\setminus\{p,q,r\}\). Indeed \(p\) must be minimal in \(Z_n\); the two positions exchanged by \(t_2\) must be incomparable and both eligible after \(p\); and either order of \(q,r\) gives exactly the same transposition. Conversely, every choice described gives such a transposition.

The physical indices of the original minimal vertices are odd. If \(p,q,r\) all have odd index, write the three removed indices as \(a<b<c\). The component lengths after removal are
\[
a-1,\quad b-a-1,\quad c-b-1,\quad n-c.
\]
The final three lengths are positive odd integers, with zero allowed only for the initial length. The number of available suffix extensions is the product of the component counts times the multinomial shuffle coefficient. This multinomial coefficient is even: in characteristic two, the expansion of a power \((x_1+\cdots+x_k)^N\) as a product of factors \(x_1^{2^j}+\cdots+x_k^{2^j}\) over the binary digits of \(N\) has no monomial with two or more odd exponents. Thus each of these triples contributes an even number.

If one of \(q,r\) has even physical index, the only possibility is \(v_n\), because every other maximal vertex of the even fence has two lower neighbors and cannot become minimal after just one removal. In this case \(p=v_{n-1}\), and the other member of the pair has an odd index \(a\le n-3\). The remaining components have lengths \(a-1\) and \(n-2-a\), the latter positive odd. If \(a<n-3\), that odd length is at least three, so the count of extensions is even. Only \(a=n-3\) remains. Its two component lengths are \(n-4\) and \(1\), giving
\[
\binom{n-3}{1}E_{n-4}E_1=(n-3)E_{n-4},
\]
an odd integer. This also applies at \(n=4\), with \(E_0=1\). Exactly one contribution to the transposition count is odd. Therefore \(t_2\) is odd. \(\square\)

# 4. All adjacent extension pairs lie in one orbit

The linear-extension graph of a poset has vertex set \(\mathcal L(P)\), with an edge between distinct extensions differing by one adjacent incomparable swap. This graph is connected. One elementary proof is to transform any extension into a prescribed one by aligning the entries from left to right: move the next desired vertex left by successive adjacent switches. Every intervening vertex is incomparable to it, since the initial and target extensions give the opposite relative orders. This standard connectivity result, and consequently transitivity of the BK group, was already recorded in [1, Proposition 2.9] with reference to [2, Proposition 4.1].

**Lemma 4.** For \(n\ge4\) the group \(G(Z_n)\), acting on the unordered two-element subsets of \(\mathcal L(Z_n)\), has an orbit containing every edge of the linear-extension graph.

The assertion is about belonging to one orbit; it does not require each BK permutation to preserve the edge set.

**Proof.** First fix an incomparable pair of physical vertices \(a,b\) in a poset. Identify these two vertices to a single block \(x\) in the directed comparison graph and take its transitive closure to get a quotient poset. The quotient is acyclic: a directed cycle would have to use the block, and the part of the cycle outside the block would give an original directed path from one of \(a,b\) to one of \(a,b\), contrary either to acyclicity or to their incomparability. A loop internal to the block is also impossible. Every quotient extension expands into two extensions of the original poset, using \(a,b\) or \(b,a\) consecutively in place of \(x\). These give an unordered adjacent extension pair, and every adjacent pair interchanging \(a,b\) arises this way.

Consider an adjacent swap in the quotient extension graph. If it exchanges two outside vertices, the same original generator swaps them in both expanded extensions. If it exchanges the block with an outside vertex \(c\), then \(c\) is incomparable to both \(a,b\) in the original poset. Moving \(c\) across the block in both extensions is achieved by two original generators. Explicitly, with the three positions numbered \(i,i+1,i+2\), the orders \(abc,bac\) become \(cab,cba\) by applying \(t_{i+1}\) and then \(t_i\). The reverse move uses the inverse word. All other entries remain fixed. By connectedness of the quotient's extension graph, all adjacent extension pairs interchanging the same physical pair \(a,b\) lie in one orbit.

Next, in the fence consider three distinct physical vertices \(a,b,c\) with \(a,c\) comparable and \(b\) incomparable to both. Suppose first that \(a<c\). The only internal comparison is \(a<c\). These three vertices can occupy three consecutive list positions: first list all their strict predecessors outside the triple, then the triple in any compatible order, then extend the resulting ideal to an extension. The outside predecessors are minimal vertices because the fence has height two. Thus they can all be listed before the triple, and after the triple the chosen prefix is an ideal. There are exactly three legal local orders,
\[
acb,\qquad abc,\qquad bac.
\]
With the surrounding entries fixed, \(t_i\) exchanges \(abc\) and \(bac\) and fixes \(acb\); \(t_{i+1}\) exchanges \(acb\) and \(abc\) and fixes \(bac\). Here \(i\) is the first position of the triple. These two transpositions generate the full symmetric group on the three local orders, mapping the adjacent extension pair that swaps \(a,b\) to the adjacent extension pair that swaps \(b,c\). If \(c<a\), interchange the roles of \(a,c\). Therefore such a replacement of one member of an incomparable physical pair does not change its adjacent-pair orbit.

Finally the incomparable physical pairs of the fence are precisely \(\{v_i,v_j\}\) with \(j-i\ge2\). The graph of these pairs in which one may change either index by one while retaining the gap at least two is connected: decrease the first index to \(1\) and increase the second to \(n\). Each step replaces one vertex by its comparable neighbor while the other remains incomparable to both. The preceding triple argument connects the adjacent-pair orbits along all such steps. Together with the fixed-pair argument this proves the lemma. \(\square\)

# 5. Three-cycles and connected supports

We will use the following elementary fact about permutation groups.

**Lemma 5.** Let \(\mathcal C\) be a family of three-cycles on a finite set \(Y\). Suppose their supports form a connected hypergraph covering \(Y\), meaning that the graph joining any two vertices appearing together in one of these supports is connected. Then \(\langle\mathcal C\rangle=\operatorname{Alt}(Y)\).

**Proof.** A three-cycle generates the alternating group on its three-element support. Suppose we already have the alternating group on a set \(U\) of at least three letters, with all its permutations fixing the complement. If a three-cycle has two letters of \(U\) and one new letter \(z\), conjugation by \(\operatorname{Alt}(U)\), and taking inverses, gives the three-cycles on every pair of distinct letters of \(U\) together with \(z\). This uses transitivity of \(\operatorname{Alt}(U)\) on unordered pairs, valid already when \(|U|=3\). Together with the three-cycles on \(U\), these generate \(\operatorname{Alt}(U\cup\{z\})\), since the alternating group is generated by three-cycles.

If a three-cycle meets \(U\) at just \(a\), choose its orientation as \(\tau=(a\,b\,c)\) with \(b,c\notin U\). Take distinct \(u,v\in U\setminus\{a\}\), and set \(\sigma=(a\,u\,v)\). Their commutator \(\sigma\tau\sigma^{-1}\tau^{-1}\) is \((a\,u\,b)\), as one can check on its three moved letters. The preceding case first adds \(b\) to \(U\); the original cycle then adds \(c\). Thus adjoining a support meeting the accumulated set always produces the alternating group on the union. Connectedness allows us to start with any support and repeat until the union is \(Y\). All generators are even, which proves equality. \(\square\)

Combining Lemmas 4 and 5, if \(G(Z_n)\) contains one three-cycle whose support contains an edge of the extension graph, then it contains \(\operatorname{Alt}(\mathcal L(Z_n))\): all conjugates of that cycle are three-cycles, and Lemma 4 implies that their supports together cover every edge of the connected graph. In particular the support hypergraph covers the whole vertex set and is connected. A similar observation for a single transposition lying on an edge gives the full symmetric group, because the transpositions along the edges of any connected graph generate the entire symmetric group of its vertices.

# 6. Induction: isolating a connected prefix fiber

For \(n=2\), there is a single extension and the claim is trivial. For \(n=4\), taking physical indices as names for the vertices, the five extensions are
\[
1324,\quad1342,\quad3124,\quad3142,\quad3412.
\]
The involution \(t_2\) exchanges just \(3142\) and \(3412\). This is an edge transposition, so Lemma 4 and connectedness imply the full symmetric group on the five extensions.

Let \(n\ge6\) be even and put \(m=n-2\). Assume the theorem for \(m\), and set \(E=E_m\). We saw in Section 2 that \(E>m\) and \(E\ge5\).

Let
\[
H=\langle t_1,\ldots,t_{n-3}\rangle\le G(Z_n).
\]
The generators preserve the ordered pair of last two entries of any extension. The extension set therefore splits into invariant fibers indexed by the feasible ordered suffixes \((p,q)\). The set of those two vertices is an order filter, and on any such fiber the remaining \(m\) entries form an arbitrary extension of the residual induced poset. Its restriction of \(H\) is exactly the BK group of that residual poset, since the available generators act on all adjacent positions within the prefix.

Exactly one fiber has connected residual poset. To leave a connected subpath of \(n-2\) vertices when deleting two vertices from the fence path, the deleted index set must be \(\{1,2\}\), \(\{1,n\}\) or \(\{n-1,n\}\). The set \(\{1,n\}\) is not a filter because \(v_1<v_2\) with \(v_2\) outside it. The set \(\{n-1,n\}\) is not a filter because \(v_{n-1}<v_{n-2}\) with \(v_{n-2}\) outside it. The set \(\{1,2\}\) is a filter, whose only compatible suffix ordering is \((v_1,v_2)\). The residual fence on \(v_3,\ldots,v_n\) is \(Z_m\), after relabeling by subtracting two.

Call that exceptional fiber \(X\). By induction the restriction map
\[
\rho:H\longrightarrow\operatorname{Sym}(X)
\]
is onto. Each of the other fibers has disconnected residual poset. Its components are shorter fences, possibly of opposite orientation, with lengths \(l<m\) and extension counts \(E_l<E\). Lemma 2, using \(m<E\), shows that every other-fiber restriction group avoids the simple group \(\operatorname{Alt}([E])\).

We claim that \(H\) contains \(\operatorname{Alt}(X)\) supported on \(X\) alone. Let \(H'=\rho^{-1}(\operatorname{Alt}(X))\), and let \(K\) be the kernel of the combined action of \(H'\) on all the other fibers. Then \(K\) is normal in \(H'\), so its image under \(\rho\) is normal in \(\operatorname{Alt}(X)\). Since \(|X|=E\ge5\), simplicity makes this image either trivial or all of \(\operatorname{Alt}(X)\). If it were trivial, the surjection \(\rho|_{H'}\) onto \(\operatorname{Alt}(X)\) would descend to a quotient of \(H'/K\). But \(H'/K\) embeds in the product of the other-fiber restriction groups. That product and every subgroup of it avoid \(\operatorname{Alt}([E])\), by Lemma 1, a contradiction. Hence \(\rho(K)=\operatorname{Alt}(X)\). By definition \(K\) acts trivially off \(X\), giving the claimed supported alternating group.

There are at least five extensions in \(X\). The extension graph of its \(Z_m\) prefix is connected, so it contains an edge. The endpoints remain adjacent extensions of \(Z_n\), by the same prefix swap. Pick any third, distinct element of \(X\). The three-cycle on these letters is in the supported alternating group just obtained. Sections 4 and 5 now show that \(G(Z_n)\) contains \(\operatorname{Alt}(\mathcal L(Z_n))\). By Lemma 3 it also contains the odd permutation \(t_2\), and therefore it is the full symmetric group. This completes the induction and proves the theorem. \(\square\)

# 7. Relation to prior work and exact checks

The precise conclusion is the entire positive-even-size claim of Conjecture 4.17 in [1]; sizes through ten were already computationally checked there. The proof here does not assume that an arbitrary connected poset is LE-symmetric, and does not address the other conjectures in [1]. In particular the results on disconnected and series-parallel posets and the special connected classes in [1, Theorem 4.10, Corollary 4.11 and Propositions 4.13–4.15] are not new. Ordinary BK transitivity, on which the connected extension graph argument rests, is also old [1,2]. The shuffle encoding in the proof has the antecedent in [1, Section 3.2.1]; the new use is to exclude a particular simple section in the other invariant fibers.

Earlier work on related finite permutation groups includes the diamond-graph construction of Vershik and Tsilevich [3], whose results and computations concern in particular Young tableaux. More recently Liao and Rybnikov [4] prove the symmetric-or-alternating conclusion in their two-transitive cases for the cactus action on standard Young tableaux of straight shapes. This is distinct from arbitrary posets and the zigzag family considered here. Nguyen [5] studies the cactus relations themselves for ordinal sums of disjoint unions of chains, and Barkley, Defant, Hodges, Kravitz and Lee [6] study a Coxeter-group extension of BK toggles and associated dynamics. These do not supply the inductive symmetric-group conclusion for the even fences in [1]. Our bounded public-source checks did not locate a matching all-even-size result; this is not a claim of exhaustive priority or independent peer review.

The companion script \(\texttt{verify.py}\) uses exact integer enumeration for illustration and regression. It checks the five-extension base, including the group order on those five letters, and verifies the adjacent-pair orbit mechanism for the small fences by joining pairs with common one- or two-generator moves. It also checks the uniquely connected suffix fiber, the parity recurrence for extension counts, and the parity of transposition counts for finite sizes beyond the base using exact ideal recursion. The output is \(\texttt{verification.txt}\). These are finite checks of the proof's ingredients, not an inference of the theorem from computation.

# References

[1] J. H.-H. Chiang, A. T. N. Hoang, M. Kendall, R. Lynch, S. Nguyen, B. Przybocki and J. Xia, *Bender–Knuth involutions on linear extensions of posets*, Discrete Mathematics 347(9) (2024), 114068. DOI: [10.1016/j.disc.2024.114068](https://doi.org/10.1016/j.disc.2024.114068). Author version [arXiv:2302.12425v2](https://arxiv.org/abs/2302.12425v2), especially Sections 2.2, 3.2.1 and 4.3.1, Conjecture 4.17 (p. 23).

[2] A. Ayyer, S. Klee and A. Schilling, *Combinatorial Markov chains on linear extensions*, Journal of Algebraic Combinatorics 39 (2014), 853–881. Author version [arXiv:1205.7074](https://arxiv.org/abs/1205.7074), Proposition 4.1.

[3] A. M. Vershik and N. V. Tsilevich, *Groups generated by involutions of diamond-shaped graphs, and deformations of Young's orthogonal form*, Zapiski Nauchnykh Seminarov POMI 481 (2019), 29–38. Author version [arXiv:1911.08195v1](https://arxiv.org/abs/1911.08195v1).

[4] S. Liao and L. Rybnikov, *Maximal transitivity of the cactus group on standard Young tableaux*, [arXiv:2506.16561v2](https://arxiv.org/abs/2506.16561v2), revision of 6 January 2026.

[5] S. Nguyen, *The cactus group property for ordinal sums of disjoint unions of chains*, [arXiv:2308.07240](https://arxiv.org/abs/2308.07240), 2023.

[6] G. Barkley, C. Defant, E. Hodges, N. Kravitz and M. Lee, *Bender–Knuth billiards in Coxeter groups*, Forum of Mathematics, Sigma 13 (2025), e7. DOI: [10.1017/fms.2024.159](https://doi.org/10.1017/fms.2024.159). Author version [arXiv:2401.17360v3](https://arxiv.org/abs/2401.17360v3).
