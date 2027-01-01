---
title: "Internal partitions from finite-group phases, and seven-regular abelian Cayley graphs"
author: "Mathematical research note"
date: "1 January 2027"
---

# Abstract

Ban and Linial's finite-exception conjecture for internal partitions asks whether, at each fixed degree, every sufficiently large regular graph has a nontrivial partition in which each vertex has at least half its neighbors on its own side. We give explicit sufficient conditions for graphs with group symmetries. A Cayley graph of valency \(r\) has an internal partition whenever its group's abelianization has order greater than \(2^r\). For an \(r\)-regular graph admitting a semiregular action by a finite group \(\Gamma\) with \(b\) vertex orbits, the sufficient bound is \(|\Gamma/[\Gamma,\Gamma]|>(4r)^{rb}\). An explicit derived-series recursion follows. We also give a smaller threshold for Cayley graphs of generalized dihedral groups, and a sharper result in degree seven: **every seven-regular Cayley graph of an abelian group on at least twenty-eight vertices has an internal partition.** These are partial results on the original problem; in particular, the general seven-regular case is not established here. We explicitly distinguish the quantitative estimates from earlier nonexpansion results for solvable groups.

# 1. Problem, scope and prior work

All graphs are finite, undirected and simple. For a graph \(G\), a nontrivial partition \(V(G)=U\mathbin{\dot\cup}W\) is internal if
\[
d_U(v)\ge d_W(v)\quad(v\in U), \qquad
d_W(v)\ge d_U(v)\quad(v\in W).
\]
In an \(r\)-regular graph this is equivalent to
\(\delta(G[U]),\delta(G[W])\ge \lceil r/2\rceil\).
A \(p\)-cohesive set is a nonempty vertex set inducing minimum degree at least \(p\).

The question appears as Ban--Linial [1], Conjecture 5(i) in the accessible 2013 preprint (p. 13, with \(q=1/2\)), and as DeVos's question [2], quoted as Problem 1.1 in Lin--Zeng [3, p. 2]. For every fixed positive integer \(r\), are there only finitely many \(r\)-regular graphs without an internal partition? Ban and Linial proved the case \(r=6\), in addition to the previously known degrees \(3,4\) (degrees \(1,2\) are elementary); Lin and Zeng [3, Theorem 1.2] obtain degrees \(5,8\) for order at least \(10^7\). The order threshold in [1] in degree six differs between the early preprint (Theorem 1, order at least fourteen) and the revised published result (order at least twelve, as reported in [3] and [4, Theorem 1]). We use only the earlier directly accessible bound of fourteen.

The degree-seven case stands between these results. In [1], the suggested eventual threshold of twenty-six was numerical, not a proof. Shapko--Yurov--Iarochkin--Mamleev--Solganik [5, Proposition 6.7(2), p. 57] exhibit connected seven-regular counterexamples with connected complements on each of the orders \(24,26,28,30\). Their displayed numbers are counts of examples found, not an exhaustive classification. Their later open-problem discussion (p. 64) explicitly asks whether counterexamples of order greater than thirty exist. Our degree-seven theorem is restricted to abelian Cayley graphs, and neither excludes these previously found counterexamples in arbitrary graphs nor settles the question for all orders or groups.

Several general degree-splitting results are relevant but do not settle degree seven without structural assumptions. The older results of Diwan for girth at least five and Ma--Yang for \(C_4\)-free graphs are summarized in [4, Section 1]; they already apply to seven-regular graphs in those respective classes. The present statements do not depend on excluding triangles or four-cycles. We do not assert a general result for bipartite graphs or triangle-free seven-regular graphs. We also do not address the separate conjecture about \(q\)-internal partitions for \(q=2/7\), or the proposed bound on the order of nonpartitionable even-degree graphs.

Bärnkopf--Nagy--Paulovics [4] studied cohesive sets, cut-width criteria, and Cayley graphs. Their Section 4 gives a full classification of the five-regular abelian Cayley exceptions, including cyclic and elementary abelian cases. Those five-regular and preceding degree cases are not new here. Our explicit character arguments in arbitrary valency and our degree-seven abelian theorem are the intended contribution. We also use a standard low-cut criterion, which we prove below rather than claim as a new result.

There is an important independent relation to expansion. Lubotzky and Weiss [6] treated restrictions on expanding groups, including the nonexpansion of families of finite solvable groups of bounded derived length. Sabatini [7] recounts the abelian-section bound for expanding sequences in Theorem 2.2, the bounded-abelianization-growth implication in Lemma 2.3 and Corollary 2.4, and broadens nonexpansion to Schreier actions in Theorem 1.4. Indeed, in a regular graph an edge boundary smaller than the smaller side implies an internal partition by the elementary argument in Section 3. Thus the qualitative eventual assertion for Cayley graphs of bounded-derived-length solvable groups already follows from classical nonexpansion; we do not advertise that assertion as new. Our arguments specialize to the internal-partition condition with explicit finite bounds, give a direct phase partition in the Cayley and generalized dihedral cases, and allow a bounded number of free vertex orbits in the more general action result.

The priority check for this note was bounded: one normal GitHub code search for the words "internal partition" and "7-regular" with the exact phrases returned no matching files, and targeted scholarly searches and the above sources were examined. Neither this nor an internal proof audit establishes absolute priority, and the work is not externally refereed.

# 2. Results and a phase lemma

We use multiplicative notation for an arbitrary finite group \(\Gamma\), and additive notation when the group is abelian. The abelianization is denoted by
\(\Gamma_{\mathrm{ab}}=\Gamma/[\Gamma,\Gamma]\).
Our convention for a (right-generator) Cayley graph is
\[
V(\operatorname{Cay}(\Gamma,S))=\Gamma,\qquad
g\sim gs \quad(s\in S),
\]
where \(1\notin S\), \(S=S^{-1}\), and \(|S|=r\). We do not require connectedness; if \(S\) fails to generate the group and the graph is disconnected, taking components gives an internal partition. A group action on vertices is **semiregular** if no nonidentity element fixes any vertex; each orbit then has size \(|\Gamma|\). The action is by graph automorphisms throughout.

**Theorem 1 (Cayley abelianization criterion).** If \(r\ge1\) and
\[
|\Gamma_{\mathrm{ab}}|>2^r,
\]
then every \(r\)-regular Cayley graph on \(\Gamma\) has an internal partition.

**Theorem 2 (free automorphism action).** Let \(r,b\ge1\). If an \(r\)-regular graph admits a semiregular action of a finite group \(\Gamma\) with exactly \(b\) vertex orbits, and
\[
|\Gamma_{\mathrm{ab}}|>(4r)^{rb},
\]
then the graph has an internal partition.

**Corollary 2.1 (explicit derived-series bound).** Fix \(r,b\ge1\), and a derived-length bound \(\ell\ge0\). Define integers
\[
M_0=1,\qquad M_{i+1}=M_i(4r)^{rbM_i}
\quad(0\le i<\ell).
\]
An \(r\)-regular graph admitting a semiregular action, with at most \(b\) vertex orbits, of a finite solvable group of derived length at most \(\ell\) has an internal partition if \(|\Gamma|>M_\ell\).
In particular, order greater than \(bM_\ell\) suffices within this symmetry class. This is an explicit quantitative consequence of Theorem 2, with no claim of novel qualitative nonexpansion.

**Theorem 3 (generalized dihedral criterion).** Write
\(\Gamma=\operatorname{Dih}(A)=A\rtimes C_2\), where \(A\) is a finite abelian group and the nontrivial factor acts by inversion. Suppose a symmetric Cayley generating set consists of \(k\) inverse pairs of noninvolutory rotations, \(u\) involutory rotations, and \(t\) reflections, so
\(r=2k+u+t\).
For \(t\ge1\), the graph has an internal partition if
\[
|A|>4^{\,k+t-1}2^u.
\]
For \(t=0\) the two rotation cosets themselves are an internal partition. This gives a direct bound even if \(\Gamma_{\mathrm{ab}}\) stays bounded.

**Theorem 4 (degree seven, abelian case).** Every seven-regular Cayley graph on a finite abelian group of order at least \(28\) has an internal partition.

Here is the common elementary construction. We identify phases with the circle group \(\mathbb R/\mathbb Z\); a character means an additive homomorphism into this group. The usual structure theorem for finite abelian groups implies that a finite group \(H\) has exactly \(|H_{\mathrm{ab}}|\) distinct characters: all factor through its finite abelianization, and for each cyclic factor of order \(d\) there are \(d\) choices for the phase of a generator.

**Lemma 2.2 (pigeonhole characters).** Let \(x_1,\dots,x_a\) be specified elements of a finite group \(H\) and \(e_1,\dots,e_u\) specified involutions. For an integer \(B\ge1\), if
\[
|H_{\mathrm{ab}}|>B^a2^u,
\]
then there is a nontrivial character whose phase at each \(x_i\) has a representative in the open interval \((-1/B,1/B)\) and whose value at each \(e_j\) is zero.

*Proof.* Represent each character value by a number in \([0,1)\). Record, for each \(x_i\), the one of the \(B\) half-open intervals
\([j/B,(j+1)/B)\) containing it, and, for each involution \(e_j\), record its exact value (zero or one-half). At most \(B^a2^u\) records are possible. Two different characters have the same record and their difference is a nontrivial character with the asserted properties. The strict bound is a consequence of membership in the same half-open interval. \(\square\)

Any nontrivial character of a finite group has a cyclic image. We can and will identify this image with \(\mathbb Z_m\), \(m\ge2\), by representing the phase \(j/m\) as \(j\) modulo \(m\). Let
\[
L=\lfloor m/2\rfloor,\qquad I=\{0,\dots,L-1\},\qquad
J=\{L,\dots,m-1\}.
\]
The two arcs have positive lengths, and \(L\ge m/3\) for every integer \(m\ge2\).

**Lemma 2.3 (two opposite steps in an arc).** Take any consecutive arc \(D\subset\mathbb Z_m\) of length \(d_0\), with \(1\le d_0<m\). If nonnegative integers \(a,b\) satisfy \(a+b\le d_0\), then for every \(z\in D\), at least one of \(z-a,z+b\) belongs to \(D\).

*Proof.* Translate \(D\) to \(\{0,\dots,d_0-1\}\) and write \(z\) in that interval. If \(z-a\ge0\), the first conclusion holds with no modular wraparound. Otherwise \(z<a\), and hence \(z+b\le a-1+b\le d_0-1\). The second conclusion holds. This proof gives a sufficient condition, even if a step could also stay in the arc by wrapping modulo \(m\). \(\square\)

In particular, if \(d\) is a nonnegative integer less than \(m/4\), then \(2d<m/2\) and hence \(2d\le L\). Each residue in \(I\), or in \(J\), has at least one of its two \(d\)-step neighbors in the same arc. A zero step keeps both neighbors in the arc if these correspond to two distinct generators in the original graph.

# 3. The two standard core observations

Set \(p=\lceil r/2\rceil\) in this section. We recall the disjoint-cohesive-set formulation of the problem, as in [4, Proposition 2 and the subsequent discussion], and [3, Lemma 2.1].

**Lemma 3.1.** If an \(r\)-regular graph has two disjoint \(p\)-cohesive sets \(C,D\), it has an internal partition.

*Proof.* Start with \(C\). Repeatedly insert into it any vertex outside \(C\cup D\) having at least \(p\) neighbors in the current first set. The first set stays \(p\)-cohesive. The process terminates. Put all remaining vertices on the second side, including the untouched \(D\). A vertex not in \(D\) which remains outside the first set has at most \(p-1\) neighbors in the first set, hence at least
\(r-p+1\ge p\) on its own side. Vertices of \(D\) already have at least \(p\) neighbors in \(D\). Both sides are nonempty and internal. \(\square\)

**Lemma 3.2 (low-cut criterion).** If \(X,Y\) are nonempty complementary sets in an \(r\)-regular graph and
\[
e_G(X,Y)<\min\{|X|,|Y|\},
\]
then the graph has an internal partition.

*Proof.* A graph without a nonempty \(p\)-cohesive set is \((p-1)\)-degenerate, since one can repeatedly remove a vertex whose degree in the remaining induced subgraph is at most \(p-1\). It therefore has at most \((p-1)\) times its vertex count many edges. If \(G[X]\) had no \(p\)-cohesive set, regularity would give
\[
e_G(X,Y)=r|X|-2e(G[X])
 \ge (r-2(p-1))|X|\ge |X|.
\]
This contradicts the cut hypothesis. The argument with \(Y\) in place of \(X\) gives a disjoint \(p\)-cohesive set on the other side, and Lemma 3.1 applies. \(\square\)

This simple sufficient inequality is appropriate for the character cut in Theorem 2; it does not improve the more refined older bisection criteria in [4]. Notice that the two sides need not have the same order.

# 4. Proof of Theorem 1

Decompose the symmetric generating set \(S\) into inverse pairs
\(\{s_i,s_i^{-1}\}\), \(1\le i\le k\), with \(s_i\ne s_i^{-1}\), and \(u\) involutions. Then \(r=2k+u\). Apply Lemma 2.2 with the \(k\) representatives \(s_i\), the \(u\) involutions, and \(B=4\). The hypothesis holds since
\[
4^k2^u=2^r.
\]
Obtain a nontrivial phase homomorphism \(\chi:\Gamma\to\mathbb Z_m\), writing \(d_i\) for the absolute value of the representative of \(\chi(s_i)\) in \((-m/4,m/4)\). Each \(d_i\) is an integer; all involutions map to zero. Color a vertex by the arc \(I\) or \(J\) containing its image. Both colors are nonempty by surjectivity onto the image. If \(g\) lies in either arc, the vertices \(gs_i\) and \(gs_i^{-1}\) have images \(\chi(g)\pm d_i\) in some order. By Lemma 2.3 at least one belongs to the same arc. Each involution gives a neighbor of the same color. Distinct generators yield distinct neighbors in the simple Cayley graph, so every vertex has at least
\[
k+u\ \ge\ k+\lceil u/2\rceil
= \left\lceil \frac{2k+u}{2}\right\rceil
\]
neighbors on its own side. This proves Theorem 1. It does not need the low-cut lemma or a minimization of the cut.

For an abelian Cayley group the hypothesis is just \(|\Gamma|>2^r\). For a nonabelian group with large abelianization the corresponding character still acts on actual vertices of the original graph; no assumption of simplicity of a quotient Cayley graph is needed for this argument.

# 5. Proof of Theorem 2 and Corollary 2.1

Choose representatives \(v_1,\dots,v_b\) of the vertex orbits. By semiregularity, each vertex is uniquely \(g v_i\) for some \(g\in\Gamma\) and \(1\le i\le b\). Consequently the order of \(G\) is \(n=b|\Gamma|\).

For every orbit of undirected edges under \(\Gamma\), choose one edge representative and, if necessary, translate it so that its first endpoint is a chosen vertex representative. Such an edge takes the form
\[
\{v_i,hv_j\}
\]
with an element \(h\in\Gamma\). The entire orbit consists of edges
\(\{g v_i,gh v_j\}\) as \(g\) ranges over \(\Gamma\). Call \(h\) its label.

There are two possible types of edge orbit. Vertices have trivial stabilizers, so a stabilizer of an undirected edge is either trivial or has order two, the nonidentity element interchanging its endpoints. If the orbit stabilizer is nontrivial, its endpoints must belong to the same vertex orbit, so \(i=j\); in the chosen representation, the element interchanging the endpoints must be \(h\), and \(h^2=1\) with \(h\ne1\). We call such an orbit reversing. Its cardinality is \(|\Gamma|/2\). The cardinality of every other edge orbit is \(|\Gamma|\). Because
\[
|E(G)|=\frac{rb|\Gamma|}{2},
\]
the total number of edge orbits is at most \(rb\), and the number of nonreversing orbits is at most \(rb/2\). These conclusions include edges between different vertex orbits and edges within one orbit.

Use Lemma 2.2 with all chosen labels as the \(x_i\) (no additional exact-sign records) and \(B=4r\). The stated size hypothesis yields a nontrivial character with cyclic image \(\mathbb Z_m\). For each label \(h\) let \(d_h\) be the absolute value of its representative phase. Thus
\[
0\le d_h< m/(4r).
\]
Every label of a reversing orbit is an involution and has phase zero, since its only possible phases are zero and \(m/2\), and the latter is not in this open interval.

Color \(g v_i\) by the arc \(I\) or \(J\) of \(\chi(g)\), using the same arcs in every orbit. Denote the two sides by \(X,Y\). Each residue has exactly \(|\ker\chi|\) preimages in each vertex orbit. Consequently
\[
|X|=bL|\ker\chi|,\quad |Y|=b(m-L)|\ker\chi|,
\quad \min(|X|,|Y|)\ge n/3.
\]

We count crossing edges explicitly. For any fixed shift \(z\mapsto z+c\) of \(\mathbb Z_m\), of circular distance \(d=\min(c,m-c)\) from zero for \(0\le c<m\), the number of residues whose arc changes is at most \(2d\). Indeed for the positive step \(d\), an arc change means that traversing the \(d\) successive unit steps from \(z\) crosses one of the two boundary transitions of \(I,J\); each boundary transition occurs for exactly \(d\) starting residues. The negative step has the same count on reversing paths. This works for both odd and even \(m\), including \(d=0\).

In a nonreversing edge orbit \(\{g v_i,g h v_j\}\), the parameter \(g\) runs bijectively through the \(|\Gamma|\) edges. Their endpoint phases are \(\chi(g)\) and \(\chi(g)+\chi(h)\). Hence this orbit contributes at most \(2d_h|\ker\chi|\) crossing edges, less than \(m|\ker\chi|/(2r)=|\Gamma|/(2r)\). Every reversing orbit has shift zero, so contributes none, independently of the double representation of its undirected edges. Summing over at most \(rb/2\) nonreversing orbits gives
\[
e_G(X,Y)< n/4.
\]
If there are no nonreversing orbits the cut is zero and the same strict bound holds since \(n>0\). Since \(n/4<n/3\le\min(|X|,|Y|)\), Lemma 3.2 gives an internal partition. This proves Theorem 2.

For the derived-series corollary, suppose to the contrary that such a graph has no internal partition. Write \(H_i=\Gamma^{(i)}\) for the \(i\)-th term of the derived series, so \(H_0=\Gamma\), \(H_{i+1}=[H_i,H_i]\), and \(H_\ell=\{1\}\). Put \(Q_i=[\Gamma:H_i]\). Any subgroup inherits a semiregular action on the vertices. If the original action has exactly \(b_0\le b\) orbits, then \(H_i\) has \(b_0Q_i\) orbits, because each original free orbit divides into \(Q_i\) orbits of size \(|H_i|\). Applying the contrapositive of Theorem 2 to \(H_i\), we obtain
\[
[H_i:H_{i+1}] \le (4r)^{rb_0Q_i}\le (4r)^{rbQ_i}.
\]
Therefore \(Q_{i+1}\le Q_i(4r)^{rbQ_i}\). The right-hand side is increasing in the nonnegative integer \(Q_i\); induction from \(Q_0=1\) gives \(Q_i\le M_i\). At \(i=\ell\) this says \(|\Gamma|\le M_\ell\), establishing the result. The case \(\ell=0\) has \(H_0=\{1\}\) and the bound is automatic. If the order of the graph exceeds \(bM_\ell\), its free action with at most \(b\) orbits necessarily has \(|\Gamma|>M_\ell\). This proves the stated order form.

In particular the semiregular-action method includes a Cayley graph having a sufficiently large abelian subgroup of bounded index, by taking the left action of that subgroup. The explicit bound above is coarse. Similar to the older BAb argument for nonexpansion in [6,7], it bounds the indices of the derived terms recursively. The purpose here is an explicit elementary sufficient test on a fixed finite graph; we do not attribute the general qualitative no-expansion principle to this note.

# 6. Proof of Theorem 3

Represent the group \(\operatorname{Dih}(A)\) by pairs \((a,\epsilon)\) with \(a\in A\), \(\epsilon\in\{0,1\}\), and multiplication
\[
(a,\epsilon)(b,\eta)=(a+(-1)^\epsilon b,\epsilon+\eta\bmod 2).
\]
Choose rotation representatives \(s_1,\dots,s_k\in A\) (and their negatives), involutory rotations \(e_1,\dots,e_u\), and reflections \((d_j,1)\) for \(0\le j<t\). If \(t=0\), the two cosets \(\epsilon=0,1\) have no edges between them and give the conclusion. Assume \(t\ge1\).

We may select the origin for the second coset so that the first reflection has additive coordinate zero. More precisely, we keep the coordinate \(a\) of \((a,0)\) and use \(a-d_0\) for \((a,1)\). In these coordinates, a reflection labeled \(d_j\) changes the first coordinate by \(d_j-d_0\) when going from the first coset to the second, and by its negative when going from the second coset to the first. The signs of ordinary rotation steps are reversed in the second coset, a change immaterial for inverse pairs. The involutory rotations remain order-two translations.

Apply Lemma 2.2 to the abelian group \(A\), with the \(k\) rotation representatives, the \(t-1\) differences \(d_j-d_0\) for \(1\le j<t\), \(B=4\), and the \(u\) involutions of the rotating subgroup. The counting requirement is
\(|A|>4^{k+t-1}2^u\).
We obtain a nontrivial character \(\chi:A\to\mathbb Z_m\), in which the rotation representatives and all reflection differences have integer phase representatives in \((-m/4,m/4)\), the zero difference having representative zero. All involutory rotations have phase zero. Write the reflection representatives, in increasing order, as
\[
z_1\le z_2\le\cdots\le z_t.
\]
Repeated phases are permitted because distinct group generators need not have distinct character values.

Choose a median \(c\) of the list as an integer: for odd \(t\) choose the middle entry; for even \(t\) choose one of the two middle entries. Rephase the second coset by subtracting \(c\) modulo \(m\) from its character coordinate. Then the phase changes along reflection edges from first to second coset are \(z_j-c\); in the reverse direction they are \(c-z_j\). Rotation steps continue to be paired in inverse directions on each coset.

Pair each lower entry with the corresponding upper entry, namely \(z_j,z_{t+1-j}\) for \(1\le j\le\lfloor t/2\rfloor\). Their shifted phases are
\[
-(c-z_j),\quad z_{t+1-j}-c
\]
with both step magnitudes nonnegative. The sum of these magnitudes is \(z_{t+1-j}-z_j<m/2\), and as an integer it is at most \(L=\lfloor m/2\rfloor\). The pair inverts its two shifts when viewed from the other coset. Lemma 2.3 applies in either situation, so each paired pair of reflection generators contributes at least one neighbor in the same arc for every vertex, regardless of which coset or arc the vertex belongs to. When \(t\) is odd, the unpaired median reflection has phase zero, giving one further neighbor of the same color. Importantly, the reflections counted here are distinct generators even if their phase coordinates coincide.

The usual rotation inverse pairs contribute at least \(k\) same-arc neighbors by \(2|\chi(s_i)|\le L\) with the chosen representatives; all \(u\) involutory rotations preserve the phase. Every vertex therefore has at least
\[
k+u+\lceil t/2\rceil
\ \ge\ \left\lceil (2k+u+t)/2\right\rceil
\]
neighbors on its own side. The inequality follows from
\(u+\lceil t/2\rceil\ge\lceil (u+t)/2\rceil\), since \(u\) is a nonnegative integer. The two arc classes are nonempty: the first coset alone meets every phase. This completes the direct proof of Theorem 3. In a generalized dihedral group, its abelianization can be small even when the rotating subgroup is large; the median construction directly exploits the latter subgroup.

# 7. Proof of Theorem 4

Let \(G=\operatorname{Cay}(A,S)\), where \(A\) is abelian of order \(n\ge28\), \(S=-S\), \(0\notin S\), and \(|S|=7\). If the generators do not generate \(A\), the graph is disconnected, so a nonempty proper union of components is an internal side and we are done. Hence assume the generators generate \(A\). Decompose \(S\) into inverse pairs and \(t\) involutions, where \(t\in\{1,3,5,7\}\). We find an internal partition for each case.

## 7.1 Seven involutions

If \(t=7\), the group generated by \(S\) is an elementary abelian two-group, a vector space over \(\mathbb F_2\). Its order is a power of two, and connectedness and \(n\ge28\) give vector-space dimension at least five. Choose any four of the seven generators. Their linear span is a proper subgroup \(H<A\), of dimension at most four. Every coset of \(H\) is \(4\)-cohesive: translations by the four chosen generators stay in that coset and give distinct neighbors. Separating one coset from all the other cosets gives an internal partition, since every vertex on either side retains these four neighbors.

## 7.2 Five involutions

If \(t=5\), the subgroup \(H\) generated by the five involutions is an elementary abelian two-group. It is proper because \(S\) also contains a pair of elements that are not involutions and hence cannot lie in a group of exponent two. Each coset of \(H\) retains all five involutory neighbors. Again a coset and its complement give an internal partition.

## 7.3 Three involutions

If \(t=3\), let \(H\) be the subgroup generated by the three involutions, so \(|H|\le8\). The quotient \(Q=A/H\) has at least four elements since \(n\ge28>3\cdot8\). At least one of the two remaining inverse pairs of noninvolutory generators has nonzero image \(q\in Q\): otherwise all generators lie in \(H\), contrary to connectedness.

The translation \(x\mapsto x+q\) on \(Q\) has cycles of common length \(m=\operatorname{ord}(q)\ge2\). If \(m\ge4\), one cycle contains two disjoint edges between consecutive points, for instance the edges with endpoint positions \(0,1\) and \(2,3\). If \(m=2\) or \(3\), there must be at least two cycles because \(|Q|\ge4\) is a multiple of \(m\); choose one edge from each of two cycles. Thus there exist two disjoint two-element subsets of \(Q\), each of the form \(\{x,x+q\}\).

Take the full preimage in \(A\) of each of these two sets. The preimages are disjoint. Every vertex of either preimage has its three involutory neighbors inside its own \(H\)-coset, and additionally has at least one neighbor from the inverse pair projecting to \(\pm q\) in the other coset of the preimage. The latter is a distinct generator from any of the involutions, so each preimage is \(4\)-cohesive. Lemma 3.1 extends these disjoint sets to an internal partition.

## 7.4 One involution

If \(t=1\), denote the involution by \(e\ne0\). Consider the quotient \(Q=A/\langle e\rangle\), of order \(n/2\ge14\). The six noninvolutory generators give a symmetric multiset \(T\) of six steps in \(Q\). None is zero, because the only elements of \(\langle e\rangle\) are \(0,e\), neither among the six. Each nonzero residue has multiplicity at most two, because its preimage under the quotient map has size two and the six actual generators are distinct. This multiplicity bound applies also to a step of order two in the quotient.

If the six images are all distinct, the corresponding quotient Cayley graph is a simple six-regular graph on at least fourteen vertices. Invoke Ban--Linial [1, the directly accessible preprint Theorem 1, p. 5] to get an internal partition of this quotient graph, with at least three neighbors in the same part at each vertex. Pull the parts back to \(A\). The corresponding three noninvolutory generator neighbors of an original vertex remain on the same side. Its involutory neighbor by \(e\) also stays in the same fiber; thus the lifted partition is internal in the seven-regular graph. This use of the old degree-six result is essential in this distinct-image case; we do not reprove or strengthen it.

Otherwise choose a step \(q\in Q\) of multiplicity two in \(T\). Since \(T\) is symmetric, \(-q\) also has multiplicity two if it is different from \(q\). Choose a step \(w\in T\) outside \(\{q,-q\}\). Such a step exists because the multiset has six elements and \(\{q,-q\}\) can account for at most four. We have \(q,w\ne0\) and \(w\ne \pm q\). The four quotient points
\[
C=\{0,q,w,q+w\}
\]
are distinct. At each of them there is a step of type \(q\) or \(-q\) staying in \(C\), and one of type \(w\) or \(-w\) staying in \(C\). This is just the rectangle of points obtained by taking the two independent choices \(0,q\) and \(0,w\); no assertion of linear independence is required. From any original vertex above \(C\), the first step yields two neighbors, because it has multiplicity two in \(T\) from two distinct generators, and the second step yields at least one. They are distinct (in particular \(w\notin\{q,-q\}\)). With the involutory neighbor in the fiber, the full preimage of \(C\) is \(4\)-cohesive.

Furthermore
\[
C-C\ \subseteq\ \{a q+b w:\ a,b\in\{-1,0,1\}\},
\]
so \(|C-C|\le9<|Q|\). Choose \(z\in Q\setminus(C-C)\). Then \(C\cap(z+C)=\varnothing\), and the translate \(z+C\) has the identical weighted adjacency property. Full preimages of \(C,z+C\) are disjoint \(4\)-cohesive sets in the original graph; Lemma 3.1 gives an internal partition.

This exhausts the four values of \(t\) and proves Theorem 4. The proof covers, for example, even-order abelian groups of unbounded order and 7-regular cyclic graphs with generators whose short cycles may overlap, with no girth condition. Neither the general seven-regular DeVos problem nor the complete small-order abelian exception list is asserted to be solved here. We use the conservative threshold \(28\) consistently, relying on the earlier accessible degree-six Theorem 1 of [1].

# 8. Verification and precise limitations

The attached file \(\texttt{verify.py}\) uses only Python's standard library and integer arithmetic. It has the following regression checks.

- The cyclic-arc step inequality and transition-count bound are checked at both arc lengths for a finite range of small moduli.
- Pairing reflection shifts with a median, including repeated values, odd and even list lengths, and both coset orientations, is checked on a finite collection of integer phase lists.
- A direct finite character-pigeonhole example in a nonabelian Cayley graph is constructed, and the resulting vertex degrees on the two phase sides are counted. A generalized dihedral Cayley example exercises the median reflection argument; a separate nonabelian action with two vertex orbits checks the voltage-edge cut and disjoint-core extension.
- The seven-regular abelian construction is exercised in each involution-count branch, with separate collision and selfinverse-image cases for the quotient rectangle. The distinct-image quotient example uses a direct explicit quotient partition, so the script does not pretend to verify the general older degree-six theorem.

The finite tests illustrate arithmetic, edge counting and exceptional cases. The theorems are the unbounded mathematical arguments in Sections 4--7, not inferences from enumeration. The verification output is in \(\texttt{verification.txt}\).

DeVos and Ban--Linial's question, in full generality and even in general valency seven, remains unproved here. The proofs for large abelianization and for a bounded number of free group-action orbits do not cover all Cayley or all vertex-transitive graphs; for example an arbitrary nonabelian group with small abelianization need not satisfy these hypotheses. The derived-series bound is explicit but is not claimed sharp. The generalized dihedral criterion and the threshold in Theorem 4 are independent of that coarse recursive bound. This note records partial progress with internally reproducible checks, not independent external peer review or a claim of first discovery.

# References

[1] Amir Ban and Nati Linial, *Internal Partitions of Regular Graphs*, Journal of Graph Theory 83(1) (2016), 5--18. DOI: [10.1002/jgt.21909](https://doi.org/10.1002/jgt.21909). Accessible early preprint [arXiv:1307.5246v1](https://arxiv.org/pdf/1307.5246v1), Theorem 1 (p. 5, order at least fourteen in degree six) and Conjecture 5 (p. 13). The published revision's threshold of twelve is also stated in [3,4].

[2] Matt DeVos, *Friendly partitions*, Open Problem Garden (2009), as cited in [3, Reference 5] and [4, Problem 1]. Historical problem page: [openproblemgarden.org/op/friendly_partitions](http://www.openproblemgarden.org/op/friendly_partitions). We use the explicit restatement in the accessible numbered conjecture [1] and numbered problem [3], rather than depending on availability of the older website.

[3] Siwei Lin and Qinghou Zeng, *Internal partitions of 5-regular and 8-regular graphs*, [arXiv:2610.19014v1](https://arxiv.org/pdf/2610.19014v1), 13 October 2026. Problem 1.1 and Theorems 1.2--1.3 (p. 2); Lemma 2.1 (p. 3). The authors' declaration on the use of AI is on p. 8.

[4] Pál Bärnkopf, Zoltán Lóránt Nagy and Zoltán Paulovics, *A Note on Internal Partitions: The 5-Regular Case and Beyond*, Graphs and Combinatorics 40 (2024), article 36. DOI: [10.1007/s00373-024-02774-9](https://doi.org/10.1007/s00373-024-02774-9). Published open-access [full text](https://link.springer.com/article/10.1007/s00373-024-02774-9); older [arXiv:2109.14421v1](https://arxiv.org/pdf/2109.14421v1). Section 1, cohesive-set discussion and the Cayley results in Section 4.

[5] Daniil Shapko, Egor Yurov, Dmitrii Iarochkin, Aleksandr Mamleev and Artem Solganik, *Regular Graphs without Internal Partitions or External Bisections*, [arXiv:2612.27709v1](https://arxiv.org/pdf/2612.27709v1), 17 December 2026. Proposition 6.7(2) and discussion (p. 57), degree-seven question (p. 64).

[6] Alexander Lubotzky and Benjamin Weiss, *Groups and expanders*, DIMACS Series in Discrete Mathematics and Theoretical Computer Science 10 (1993), 95--109. Corollary 3.3 and Theorem 3.6, as explicitly identified and restated in [7]. The no-expansion implications are cited via that accessible restatement, not claimed as new.

[7] Luca Sabatini, *Groups that produce expander graphs*, [arXiv:2511.16479v1](https://arxiv.org/pdf/2511.16479v1), 20 November 2025 (arXiv record). Theorem 1.4 (p. 3), Theorem 2.2 (p. 4), Lemma 2.3 and Corollary 2.4 (p. 5), and the bibliographic reference to [6] on p. 11.
