---
title: "A near-degree directed-girth bound for directed linear arboricity"
subtitle: "Ordered labels and rainbow matchings in the split graph"
---

# Abstract

We prove that there is an absolute constant \(\kappa>0\) such that, for all sufficiently large integers \(d\), every finite loopless directed graph without parallel arcs, maximum semidegree at most \(d\), and directed girth at least \(\lceil d+d^{1-\kappa}\rceil\) has an arc partition into at most \(d+1\) directed linear forests. In particular, every fixed girth ratio \(1+\varepsilon\), with \(\varepsilon>0\), suffices for large \(d\). The argument breaks the monochromatic cycles of a standard initial \(d\)-coloring by finding a rainbow matching in a split bipartite graph. Random ordered labels ensure both sufficient candidates for each cycle and acyclicity of the selected arcs, allowing the sparse rainbow-matching theorem of Delcourt and Postle to be applied. We also give an explicit \(3d\) girth bound for \(d\ge10^6\) without using their asymptotic theorem. The earlier explicit \(4d\) bound and the already-recorded asymptotic \((2+o(1))d\) bound are credited. This is a high-girth case of the corrected Nakayama--Péroche conjecture, not a resolution of the unrestricted conjecture.

# 1. Problem and scope

A digraph here is finite and has no loops or parallel arcs with the same ordered endpoints. Antiparallel arcs are permitted. Write
\[
d(D)=\max_{v\in V(D)}\max\{d_D^+(v),d_D^-(v)\}.
\]
For an empty digraph we take the maximum to be zero. The directed girth \(g(D)\) is the minimum length of a directed cycle, with \(g(D)=+\infty\) for an acyclic digraph. A directed cycle has no repeated vertices except for its starting and ending vertex. In particular, antiparallel arcs give a directed cycle of length two.

A directed linear forest is a vertex-disjoint union of directed simple paths, including isolated vertices. The directed linear arboricity \(\operatorname{la}(D)\) is the minimum number of such forests whose arc sets partition \(A(D)\). Thus every arc has exactly one color in a linear-forest coloring, and in each color every vertex has in- and outdegree at most one and the color contains no directed cycle.

Nakayama and Péroche [1] formulated the Directed Linear Arboricity Conjecture. The \(d\)-regular version asks for \(\operatorname{la}(D)=d+1\) when every vertex has indegree and outdegree \(d>0\). He, Li, Bai and Sun [2] exhibited the exceptions given by the complete symmetric digraphs on three and five vertices, and proposed the corrected conjecture with those exceptions. For precise scope we use the connected \(d\)-regular version of their correction, as also recalled in Shi and Hu [5, Section 1]. A disconnected union containing an exceptional component cannot be treated as a new exception-free connected example. The version for general maximum semidegree, with exceptions, is recorded in Wdowinski [3, Conjecture 11 in arXiv:2301.09933v1]. Our results below do not need connectedness or regularity, but they always require the stated high directed girth and sufficiently large degree bound, which exclude the small exceptions.

**Previous girth bounds.** The large-girth method of Alon decomposes a regular digraph first into directed 1-factors and then removes a matching meeting each of their cycles. The history and a generalized nonregular version are given in [3, Section 4.1]. In particular [3, Theorem 17 in the cited arXiv version], using an independent-transversal theorem for line graphs, proves \(\operatorname{la}(D)\le d+1\) for maximum semidegree at most \(d\) and \(g(D)\ge4d\) (the case \(f=2\) of that theorem). This supersedes the older larger linear thresholds. More importantly for comparison, Wdowinski's 2024 thesis [4, p. 55, just before Section 3.3.2] explicitly notes that the rainbow-matching result of Delcourt and Postle implies the asymptotic sufficient condition \(g(D)\ge(2+o(1))d\) by the earlier approach. We do not claim this factor-two asymptotic bound as new. The strong asymptotic list result of Shi and Hu [5] concerns the number of colors on arbitrary digraphs, with a nonzero additive error in the number of colors, rather than the exact \(d+1\) conclusion under the directed-girth condition considered here.

The new ingredient is to select cycle-breaking arcs in a *split* bipartite graph rather than to require them to form an undirected matching on the original vertices. In general a split matching need not yield a linear directed forest, since it can create a directed cycle. Our ordered random labels repair precisely this issue.

# 2. Results

**Theorem 1 (asymptotic directed-girth threshold).** For every fixed \(\varepsilon>0\) there exists an integer \(d_0(\varepsilon)\) such that the following holds for every integer \(d\ge d_0(\varepsilon)\). If \(D\) is a finite loopless digraph with no parallel arcs, \(d(D)\le d\), and
\[
g(D)\ge\lceil(1+\varepsilon)d\rceil ,
\]
then
\[
\operatorname{la}(D)\le d+1 .
\]

In fact the proof gives a power saving in the excess of the sufficient girth over the degree bound.

**Corollary 2 (power-error threshold).** There exist absolute constants \(0<\kappa<1/4\) and \(d_1\) such that for every integer \(d\ge d_1\), every such digraph \(D\) with \(d(D)\le d\) satisfies
\[
g(D)\ge \lceil d+d^{1-\kappa}\rceil
\quad\Longrightarrow\quad
\operatorname{la}(D)\le d+1 .
\]
The exponent \(\kappa\) is existential, through a constant from the published sparse rainbow-matching theorem used in the proof.

For comparison with the older *explicit* \(4d\) condition, we give a version avoiding that asymptotic rainbow-matching theorem.

**Proposition 3 (explicit bound).** If \(d\ge10^6\) is an integer, \(d(D)\le d\), and \(g(D)\ge3d\), then \(\operatorname{la}(D)\le d+1\).

The last result is an explicit alternative using the Aharoni--Alon--Berger line-graph theorem instead of the Delcourt--Postle asymptotic result. It should not be read as an improvement over the previously recorded *asymptotic* \((2+o(1))d\) bound.

For a nonempty \(d\)-regular digraph with \(d>0\), the conclusion in each case is the exact equality \(\operatorname{la}(D)=d+1\). Indeed it has \(d|V(D)|\) arcs and a directed linear forest has at most \(|V(D)|-1\) arcs. The results are sufficient high-girth conditions for the corrected conjecture. They do not resolve the general three-regular case or the conjecture without a girth condition.

# 3. Standard tools

We will use the following particular forms of existing results.

* **König's bipartite edge-coloring theorem:** a bipartite graph of maximum degree at most \(d\) has a proper edge-coloring with \(d\) colors. This is the classical case \(f=1\) of the bipartite edge-coloring tool in [3, Theorem 15 in the arXiv version].
* **Sparse full rainbow matching (Delcourt--Postle [6, Theorem 2.11]).** Fix an integer \(r\ge2\) and a real \(\beta>0\). There are constants \(D_\beta\) and \(\alpha>0\) such that, for every integer \(a\ge D_\beta\), an edge-colored \(r\)-bounded multihypergraph with maximum degree at most \(a\), at least \((1+a^{-\alpha})a\) edges of each color, pair codegrees at most \(a^{1-\beta}\), and at most \(a^{1-\beta}\) edges of each color incident with any one vertex, has a matching containing exactly one edge of every color. Their theorem in fact gives many disjoint full rainbow matchings; we use only one. The number of colors is unrestricted by \(a\), an essential point here. For our application the graph is simple and bipartite, \(r=2\), \(\beta=1/2\), and each color class is a matching.
* **Line-graph independent transversal (Aharoni--Alon--Berger [7], Section 3, following Theorem 3.2).** If the vertex set of the line graph \(Q\) of a simple graph is partitioned into classes of size at least \(\Delta(Q)+2\), there exists an independent set containing exactly one vertex from each class. This is also stated explicitly in [3, Theorem 16 in the arXiv version]. In particular, if a simple graph has maximum degree at most \(a\) and its edges are partitioned into classes of size at least \(2a\), it has a full rainbow matching by applying this result to its line graph. We use this particular exact bound in Proposition 3.
* **Concentration and the Lovász local lemma.** If \(Z\) is a function of independent variables and changing variable \(i\) alone changes its value by at most \(c_i\), the one-sided bounded-differences inequality of McDiarmid [8] gives
  \[
  \Pr(Z-\mathbb EZ\ge t),\ \Pr(Z-\mathbb EZ\le-t)\le \exp\left(-\frac{2t^2}{\sum_i c_i^2}\right)\qquad(t>0).
  \]
  For a sum of \(n\) independent Bernoulli variables, this gives the usual Hoeffding bound \(\exp(-2t^2/n)\) [9]. The symmetric local lemma, in the standard finite independent-variable setting, says that if each bad event has probability at most \(p\), and its support intersects the supports of at most \(R-1\) other bad events, then \(\mathrm e p R\le1\) is sufficient for a simultaneous avoidance. This is the symmetric consequence of the general statement and variable-overlap dependency graph recalled in [10, Theorem 1.1 and pp. 1--2].

The first three are imported combinatorial results. For the stated one-sided concentration constant, reveal the independent variables successively in the Doob martingale of \(Z\). Conditional on the revealed variables, each successive mean-zero martingale difference has range of length at most \(c_i\), by averaging over the same future variables. For a mean-zero variable supported in an interval of length \(c\), the logarithm of its exponential moment at \(s\) is at most \(s^2c^2/8\): its second derivative is the variance under exponential tilting, at most \(c^2/4\), and its value and derivative at zero vanish. Iterating the conditional bound, applying Markov's inequality, and optimizing in \(s>0\) gives the displayed estimate; apply it to \(-Z\) for the other tail. In particular we do not replace a joint estimate by an independence assumption on adjacent cycle arcs.

# 4. Ordered eligible cycle edges

Let \(d\ge1\), \(d(D)\le d\). For each vertex \(v\) form two copies \(v_{\mathrm{out}},v_{\mathrm{in}}\) and, for each arc \(uv\), join \(u_{\mathrm{out}}\) to \(v_{\mathrm{in}}\) by one edge. This *split graph* is simple bipartite, since there are no parallel arcs. Its maximum degree is at most \(d\). Apply König's theorem to color its edges with \(d\) colors and transfer the colors back to the arcs of \(D\).

The arcs in each resulting class have indegree and outdegree at most one at every vertex. Each class is therefore a union of directed paths and directed cycles, with vertex-disjoint components within the class. In particular the entire collection of monochromatic directed cycles is arc-disjoint, and any vertex belongs to at most one such cycle of each color. This initial coloring and cycle-breaking setup are standard parts of earlier large-girth proofs, e.g. [3, Theorem 17].

Suppose that \(g(D)\ge\ell\) for an integer \(\ell\ge1\). In each of these monochromatic directed cycles choose any \(\ell\) consecutive arcs, calling them its block. A block contains at most \(\ell+1\) distinct vertices; if the cycle has exactly \(\ell\) arcs, the block is the whole cycle and contains \(\ell\) vertices. The number of blocks is not bounded in terms of \(d\). The important bound is that each vertex belongs to at most \(d\) blocks.

To prevent the selected arcs from creating a cycle while permitting one incoming and one outgoing selected arc at the same original vertex, we independently assign to each vertex \(v\) a uniform label \(h(v)\in\{1,\ldots,m\}\), for an integer \(m\ge2\). An arc \(uv\) is **eligible** if
\[
h(v)=h(u)+1.
\]
This is an ordinary equality of integer labels, **not** a congruence modulo \(m\).

We use the following quantitative lemma to choose all the labels at once.

**Lemma 4 (eligible block counts).** Let \(d,\ell,m\) be as above. Let \(A\) and \(B\) be real thresholds with
\[
A>d/m,\qquad
0<B<\mu:=\ell(m-1)/m^2.
\]
Write \(a=\lfloor A\rfloor\), and put
\[
\begin{aligned}
p&=\max\left\{
\exp\left(-\frac{2(A-d/m)^2}{d}\right),
\exp\left(-\frac{(\mu-B)^2}{2(\ell+1)}\right)
\right\},\\
R&=\max\{d+1,\ell+1\}(3d+2).
\end{aligned}
\]
If \(\mathrm e p R\le1\), there exists an assignment of labels for which every vertex has at most \(a\) eligible incoming arcs and at most \(a\) eligible outgoing arcs (among all original arcs), and every block has at least \(B\) eligible arcs.

**Proof.** For each vertex and each of the two arc directions, declare a bad event if the number \(Z\) of eligible arcs in that direction at the vertex exceeds \(a\). By integrality this is the same as \(Z>A\). Conditional on the label at that vertex, the labels of its different neighbors in the chosen direction are independent. For each such neighbor the probability of eligibility is either \(1/m\) or zero, depending on the fixed label. Thus the conditional mean is at most \(d/m\), and there are at most \(d\) independent Bernoulli trials. If there are no trials the event is impossible; otherwise Hoeffding gives a conditional bound
\[
\Pr(Z>a\mid h(v))\le
   \exp\left(-2(A-d/m)^2/d\right).
\]
The same bound holds after averaging over \(h(v)\).

For a block \(C\), declare another bad event when its number \(Y_C\) of eligible arcs is less than \(B\). For any arc, its two endpoint labels are independent since loops are excluded. Among the \(m^2\) ordered pairs of labels exactly \(m-1\) are consecutive increasing pairs. Hence
\[
\mathbb EY_C=\ell(m-1)/m^2=\mu .
\]
The arc indicators in a block need not be independent. However \(Y_C\) depends on at most \(\ell+1\) independent vertex labels, and changing any one affects at most two indicators. The bounded-differences inequality therefore gives
\[
\Pr(Y_C<B)\le
  \exp\left(-\frac{2(\mu-B)^2}{4(\ell+1)}\right).
\]
Both types of event have probability at most the displayed \(p\).

Join two bad events in a dependency graph whenever their supports of vertex-label variables intersect. Each degree event uses at most \(d+1\) labels. Each block event uses at most \(\ell+1\). A fixed label \(h(v)\) can occur in at most \(d+1\) outgoing-degree events (its own, and those at in-neighbors), and at most \(d+1\) incoming-degree events. It also occurs in at most \(d\) block events because the monochromatic cycles of one color are vertex-disjoint. Thus each label occurs in at most \(3d+2\) events in total. An event has support intersecting at most \(R\) events including itself. A whole collection of non-neighbors of an event depends only on variables outside its support, so the independence condition of the local lemma holds.

The assumed inequality \(\mathrm e pR\le1\) now gives an assignment avoiding all events. This proves the lemma.

Random labels have been employed before in the asymptotic linear-arboricity method (see [3, Lemma 18], and [4, Lemma 3.11]); those proofs use modular classes to decompose the entire digraph into many high-girth parts. Here we use increasing consecutive labels to construct just one extra color meeting the given monochromatic cycles, with a simultaneous concentration condition on their eligible blocks.

# 5. From the labels to a directed linear-forest coloring

Suppose such an assignment has been obtained. Let \(F\) be the simple bipartite graph whose edges are those of the split graph corresponding only to eligible arcs in the chosen blocks. Its maximum degree is at most \(a\). Partition its edges into the separate blocks, retaining only eligible arcs in each; give each of these parts a distinct new color, regardless of any old color. As the original monochromatic cycles are arc-disjoint, this is a partition into color classes. Every part has size at least \(B>0\). Moreover each part itself is a matching in the split graph: even a full directed cycle has distinct tails and distinct heads for its distinct arcs. Thus the block coloring is proper. It can have arbitrarily many colors.

If \(F\) has a full rainbow matching \(M\) for these block colors, interpret it as a set of arcs of \(D\). The split matching property ensures that at any original vertex at most one such arc enters and at most one leaves; these two arcs may share that vertex. If there were a directed cycle of selected arcs, labels would increase by one around the entire cycle and would have to return to their initial value, which is impossible. Therefore the selected arcs form a directed linear forest. They meet each original monochromatic directed cycle in exactly one arc since each such cycle has exactly one block. Deleting these arcs from each of the initial \(d\) color classes removes all of their directed cycles while retaining the degree bounds. Each remaining class is consequently a directed linear forest as well.

The selected arcs form one additional forest, and together the forests partition the original arc set into at most \(d+1\) classes. If the initial coloring has no monochromatic directed cycles, it already gives the required partition without a matching. This verifies the reduction also when no blocks need to be chosen.

In earlier high-girth proofs one can instead require the selected arcs to be pairwise disjoint even on original vertices, i.e. an undirected matching. The standard proper block coloring of our split graph, the small maximum semidegree among eligible arcs, and the increasing-label condition allow us to avoid that more restrictive matching requirement.

# 6. The asymptotic theorem and power-error corollary

We prove Theorem 1 first for \(0<\varepsilon\le1\); larger \(\varepsilon\) follow by taking \(\varepsilon=1\). We in fact derive inequalities for any such \(\varepsilon\), including choices that may depend on \(d\).

Take
\[
m=\lceil4/\varepsilon\rceil,\qquad
\ell=\lceil(1+\varepsilon)d\rceil,\qquad
A=(1+\varepsilon/8)d/m,\qquad
a=\lfloor A\rfloor ,
\]
and require at least
\[
B=(1+\varepsilon/8)a
\]
eligible arcs in each block. We take \(d\) large enough that \(a\ge1\). The girth hypothesis permits the chosen blocks. Since \(\varepsilon\le1\), \(\ell\le2d\), including the rounding.

The exponent in the degree-event upper bound of Lemma 4 is
\[
\frac{2(A-d/m)^2}{d}
    =\frac{\varepsilon^2d}{32m^2}.
\]
For the cycle-block events, use \(m\ge4/\varepsilon\) and \(1+\varepsilon\le2\) to get
\[
\begin{aligned}
\mu=\ell(m-1)/m^2
&\ge (1+\varepsilon)(1-1/m)d/m\\
&\ge (1+\varepsilon/2)d/m .
\end{aligned}
\]
On the other hand,
\[
B\le (1+\varepsilon/8)^2d/m
 \le (1+17\varepsilon/64)d/m
\]
because \(\varepsilon^2\le\varepsilon\). Consequently
\[
\mu-B\ge (15\varepsilon/64)d/m
      \ge \varepsilon d/(8m)>0 .
\]
Since \(\ell+1\le2d+1\le3d\), the exponent in the block-event bound is at least
\[
\frac{(\mu-B)^2}{2(\ell+1)}
   \ge\frac{\varepsilon^2d}{384m^2}.
\]
It suffices to use the common, slightly weaker bound
\[
p\le \exp\left(-\frac{\varepsilon^2d}{512m^2}\right).
\]
The support-product bound of the lemma satisfies
\[
R=\max\{d+1,\ell+1\}(3d+2)
 \le(2d+1)(3d+2)\le20d^2 .
\]
Thus whenever
\[
20\mathrm e\,d^2\exp\left(-\frac{\varepsilon^2d}{512m^2}\right)<1,
\qquad\text{(1)}
\]
Lemma 4 gives the required labeling.

Use the Delcourt--Postle theorem [6, Theorem 2.11] with \(r=2\), \(\beta=1/2\), and integer degree parameter \(a\). Denote the constants given for these fixed parameters by \(D_*\) and \(\alpha>0\). In addition to (1), require
\[
a\ge\max\{D_*,1\},\qquad a^{-\alpha}\le\varepsilon/8 .
\qquad\text{(2)}
\]
These are eventually true for each fixed \(\varepsilon>0\), since \(m\) is fixed and \(a\) grows linearly in \(d\). Condition (1) is also eventually true, because its exponential decay dominates \(d^2\).

Now the split graph \(F\) of Section 5 has maximum degree at most \(a\), pair codegree at most one by simplicity, and maximal incidence of any single block color at any vertex at most one. Both quantities are at most \(a^{1-\beta}=\sqrt a\). Each color class has size at least
\[
B=(1+\varepsilon/8)a\ge(1+a^{-\alpha})a .
\]
These are exactly the hypotheses of the sparse full rainbow matching theorem; in particular we have not assumed a bound on the number of blocks in terms of \(a\). It supplies a full rainbow matching in \(F\). By Section 5, the original arc set has a partition into at most \(d+1\) directed linear forests. This proves Theorem 1.

All the preceding estimates were written for each \(d\) and \(\varepsilon\) subject to (1)--(2); no step of the concentration or dependency argument requires \(m\) or \(\varepsilon\) to be fixed as \(d\) changes. This allows a stronger conclusion.

**Proof of Corollary 2.** Fix the positive \(\alpha\) from [6, Theorem 2.11] for \(r=2,\ \beta=1/2\), and choose
\[
\kappa=\min\left\{\frac18,\frac{\alpha}{2(1+\alpha)}\right\}.
\]
This is an absolute positive constant strictly smaller than \(1/4\). Put \(\varepsilon=d^{-\kappa}\) for each \(d\ge1\). Then \(0<\varepsilon\le1\) and
\[
m=\lceil4d^\kappa\rceil\le5d^\kappa.
\]
In (1) the positive exponent being subtracted is at least
\[
\frac{\varepsilon^2d}{512m^2}
  \ge\frac{d^{1-4\kappa}}{12800}.
\]
Because \(1-4\kappa>0\), this eventually exceeds \(\log(20\mathrm e\,d^2)\). Also
\[
a=\left\lfloor(1+\varepsilon/8)d/m\right\rfloor
  \ge d^{1-\kappa}/5-1
  \ge d^{1-\kappa}/10
\]
for sufficiently large \(d\). It tends to infinity, and
\[
\frac{a^{-\alpha}}{\varepsilon}
\le 10^\alpha d^{-\alpha(1-\kappa)+\kappa}
\longrightarrow0
\]
since \(\alpha(1-\kappa)-\kappa=\alpha-(1+\alpha)\kappa\ge\alpha/2>0\). Thus (2) is also eventually true. We may apply exactly the preceding argument with the varying choices of parameters, provided
\[
g(D)\ge\ell=\lceil (1+\varepsilon)d\rceil
=\lceil d+d^{1-\kappa}\rceil.
\]
This proves Corollary 2.

**Comparison with earlier asymptotic methods.** If instead one applies [6] directly to the older cycle-edge rainbow matching construction on the *unsplit* original vertices, its underlying graph at directed girth at least three is simple, has maximum degree at most \(2d\), and each color class, being a directed cycle regarded as undirected, has maximum degree two. Thus [6] already yields a sufficient condition of \((2+o(1))d\); this observation is explicitly recorded in [4, p. 55]. The novelty addressed here is the further improvement to near \(d\) through the eligible directed split graph and its acyclic extra class. We do not assert novelty for the factor-two asymptotic result, the rainbow-matching theorem, or the initial degree-splitting construction.

# 7. The explicit bound without the asymptotic matching theorem

Assume \(d\ge10^6\) and \(g(D)\ge3d\). Use Lemma 4 with
\[
m=4,\quad \ell=3d,\quad A=17d/64,\quad
a=\lfloor17d/64\rfloor,\quad B=2a.
\]
Then
\[
A-d/m=d/64,\qquad
\mu=9d/16,\qquad
B\le17d/32,\qquad
\mu-B\ge d/32.
\]
The degree-event exponent is \(2(d/64)^2/d=d/2048\). The block-event exponent is at least
\[
\frac{(d/32)^2}{2(3d+1)}
  =\frac{d^2}{2048(3d+1)}
  \ge d/8192
\]
because \(3d+1\le4d\). Also
\[
R\le(3d+1)(3d+2)\le20d^2.
\]
For \(d\ge10^6\) we have
\[
20\mathrm e\,d^2\exp(-d/8192)<1 .
\]
For example the function \(d/8192-\log(20\mathrm e)-2\log d\) is increasing for real \(d\ge10^6\); at \(10^6\) it is positive using \(\log(20\mathrm e)<5\), \(\log 10<3\), and \(10^6/8192>100\).

Therefore we obtain the labeling and the simple split graph \(F\) with maximum degree at most \(a\) and each block color of size at least \(2a\). Its line graph has maximum degree at most \(2(a-1)\), since for an edge of \(F\) the number of other edges incident to its two endpoints is at most \(2(a-1)\). Each block class in that line graph thus has size at least the maximum degree plus two. The Aharoni--Alon--Berger theorem [7] (also [3, Theorem 16]) guarantees an independent transversal, or equivalently a full rainbow matching of \(F\). The argument in Section 5 again gives at most \(d+1\) directed linear forests. This proves Proposition 3 without using [6].

# 8. Finite checks and scope of the note

The companion Python code checks the arithmetic margins by exact rational arithmetic for finite sets of parameters, exhaustively counts eligible arcs in small paths and cycles over finite label alphabets to verify the mean and bounded-difference rule, and checks the dependency-support and split-matching construction on small illustrative colored digraphs. In particular it tests the situation where chosen arcs share an original vertex as an entering and a leaving arc, yet form a matching in the split graph and a directed path in the extra color. It also verifies the elementary explicit local-lemma constant at the endpoint using exact rational inequalities sufficient for the exponent estimate.

These are finite regression checks, not substitutes for the unbounded estimates or for the cited full rainbow-matching theorems. The proof of the power error is an existence argument using an existential constant \(\alpha\); we do not produce a numerical value of \(d_1\) or an implementation of that deep matching theorem. We do not claim a result on lists of \(d+1\) colors, the underlying undirected girth as a different parameter, or the general corrected conjecture without the directed-girth condition.

This is an AI-assisted research note subjected to internal independent mathematical and reproducibility review. It has not undergone external peer review. Bounded current searches of the scholarly literature and public repositories found the earlier large-girth and full rainbow-matching results credited above, including the previous \((2+o(1))d\) consequence. No matching near-degree threshold was located in those checks; this is not a claim of absolute bibliographic priority.

# References

[1] A. Nakayama and B. Péroche, *Linear arboricity of digraphs*, Networks **17** (1987), 39--53. DOI: [10.1002/net.3230170104](https://doi.org/10.1002/net.3230170104). Publisher abstract/metadata; the conjecture is explicitly restated in [3] and [5].

[2] W. H. He, H. Li, Y. D. Bai and Q. Sun, *Linear arboricity of regular digraphs*, Acta Mathematica Sinica, English Series **33** (2017), 501--508. DOI: [10.1007/s10114-016-5071-9](https://doi.org/10.1007/s10114-016-5071-9). Publisher abstract/metadata; the two exceptions and corrected conjecture are explicitly described in [3, Conjecture 11] and [5, Section 1]. We do not use an uninspected passage from the original paywalled text.

[3] R. Wdowinski, *On an \(f\)-coloring generalization of linear arboricity of multigraphs*, Discrete Mathematics **347** (2024), article 113777. DOI: [10.1016/j.disc.2023.113777](https://doi.org/10.1016/j.disc.2023.113777). Author manuscript [arXiv:2301.09933v1](https://arxiv.org/pdf/2301.09933v1), especially printed pp. 9--12: Conjecture 11, Theorems 15--17 and Lemma 18. The exact numbering used here refers to this arXiv version.

[4] R. Wdowinski, *Arboricity and transversal problems on bounded degree graphs*, PhD thesis, University of Waterloo, 2024. [Institutional PDF](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/81fac9a0-70fc-4a33-9a1b-bd3e504b5fa3/content), printed p. 55 immediately preceding Section 3.3.2 (the explicit \((2+o(1))d\) girth observation from Delcourt--Postle), and Section 3.3.2, Lemma 3.11 (the earlier modular labeling approach).

[5] Y. Shi and P. Hu, *The List Linear Arboricity of Digraphs*, [arXiv:2512.20195v1](https://arxiv.org/pdf/2512.20195v1), December 2025. Section 1 for the corrected conjecture and main asymptotic list bound.

[6] M. Delcourt and L. Postle, *Finding an almost perfect matching in a hypergraph avoiding forbidden submatchings*, Journal of the London Mathematical Society **114** (2026), e70660. DOI: [10.1112/jlms.70660](https://doi.org/10.1112/jlms.70660); [published text](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/jlms.70660), Section 2.4, Theorem 2.11. This is the sparse full rainbow-matching theorem, with arbitrary number of classes and a bounded-codegree hypothesis. Also [arXiv:2204.08981](https://arxiv.org/abs/2204.08981).

[7] R. Aharoni, N. Alon and E. Berger, *Eigenvalues of \(K_{1,k}\)-free graphs and the connectivity of their independence complexes*, Journal of Graph Theory **83** (2016), 384--391. DOI: [10.1002/jgt.22004](https://doi.org/10.1002/jgt.22004). [Author-hosted manuscript](https://web.math.princeton.edu/~nalon/PDFS/k1kfree11.pdf), pp. 4--5, Theorem 2.9 and Section 3, particularly the line-graph application of the \(r\)-uniform linear hypergraph bound; also stated as [3, Theorem 16].

[8] C. McDiarmid, *On the method of bounded differences*, in *Surveys in Combinatorics, 1989*, ed. J. Siemons, Cambridge University Press, pp. 148--188. DOI: [10.1017/CBO9781107359949.008](https://doi.org/10.1017/CBO9781107359949.008).

[9] W. Hoeffding, *Probability inequalities for sums of bounded random variables*, Journal of the American Statistical Association **58** (1963), 13--30. DOI: [10.1080/01621459.1963.10500830](https://doi.org/10.1080/01621459.1963.10500830).

[10] R. A. Moser and G. Tardos, *A constructive proof of the general Lovász local lemma*, Journal of the ACM **57** (2010), article 11. DOI: [10.1145/1667053.1667060](https://doi.org/10.1145/1667053.1667060); [arXiv:0903.0544v3](https://arxiv.org/pdf/0903.0544v3), Theorem 1.1 and pp. 1--2. We use the ordinary existence version, not a claim about a running time for the entire proof.
