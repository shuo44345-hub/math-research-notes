---
title: "A parity-component obstruction to chordless longest cycles"
author: "AI-assisted research note"
date: "January 2027"
---

## Abstract

Thomassen's 1976 conjecture asks whether every longest cycle of a
3-connected graph has a chord. Using the prescribed-edge parity theorem
of Cameron and Thomassen, we obtain a structural restriction, without
a connectivity or regularity assumption: if a longest cycle \(C\) is
chordless, then at least two components of \(G-E(C)\) meet \(V(C)\) in an
odd number of vertices. If there are exactly two such components, no
edge of \(C\) joins them. In particular, every longest cycle in a
bipartite graph all of whose positive vertex degrees are divisible by
four has a chord. These are applications of the existing parity theorem,
not a new parity theorem or a resolution of the unrestricted conjecture.

## 1. Context

All graphs below are finite and simple. A cycle is identified with its
edge set; its length is its number of vertices. A chord of a cycle is
an edge between two of its vertices that is not an edge of the cycle.

Thomassen posed his chord conjecture in 1976; it was subsequently
published as Conjecture 8.1 in Alspach and Godsil's 1985 *Cycles in graphs* and as
Conjecture 6 of Thomassen [1], as the author explains in [2, 5].
The case of 2-connected cubic graphs is known [2, Theorem 3].
Another known case is 3-connected graphs without a \(K_{3,3}\) minor
[6, Theorem 2]. In 2026, Thomassen proved that **some** longest cycle
in every 3-connected graph has a chord [5, Theorem 4]. This leaves
the requirement concerning every longest cycle open.

Wu and Zhang proved the latter requirement under a large-circumference
assumption: a graph of order \(n\) and minimum degree at least three
has this property if its circumference is at least
\(n-(1+\sqrt{4n-3})/2\) [7, Theorem 1.7].
A later public repository report [8] claims a component-count bound
of order \(4/3\), implying a circumference-deficit criterion of order
\(n^{3/4}\). We have not independently verified that reported proof.
Our argument concerns a different structural restriction, rather
than an improvement of that exponent.

## 2. The parity-component obstruction

Given a cycle \(C\) in a graph \(G\), let \(Q=G-E(C)\) denote the
spanning subgraph obtained by deleting only its cycle edges.
A component \(D\) of \(Q\) is called odd relative to \(C\) if
\(|V(D)\cap V(C)|\) is odd. Write \(b(C)\) for the number of
such components. In particular,
\[
 b(C)\equiv |V(C)|\pmod{2}.
\]

**Theorem 1.** Let \(C\) be a chordless longest cycle in any finite
simple graph \(G\). Then \(b(C)\ge 2\). Moreover, if \(b(C)=2\),
no edge of \(C\) has one endpoint in each of the two odd components
of \(Q\).

We use two known facts. The first is the elementary parity-subgraph
lemma, also stated as [5, Lemma 1].

**Parity-subgraph lemma.** If \(D\) is a connected graph and
\(T\subseteq V(D)\) has even cardinality, there is a spanning subgraph
of \(D\) whose odd-degree vertices are precisely \(T\).

For completeness, root a spanning tree of \(D\). Keep the edge from
a nonroot vertex to its parent precisely when the subtree below
that vertex contains an odd number of vertices of \(T\).
The parity of the selected degree at each nonroot vertex is its
membership indicator in \(T\); the root has the required parity
because \(|T|\) is even.

The second fact is the prescribed-edge theorem of Cameron and
Thomassen [3, Theorem 1.3]. For a graph \(H\) and an edge \(e\) of
\(H\), the number of cycles that contain both \(e\) and all odd-degree
vertices of \(H\) is odd if and only if all degrees of \(H\) are
even. In particular, if \(H\) has an odd-degree vertex and one such
cycle, it has another. This application is explicitly used in
[3, proof of Theorem 2.2].

*Proof of Theorem 1.* Suppose first that \(b(C)=0\) or \(b(C)=1\),
or that \(b(C)=2\) and an edge of \(C\) joins the two odd components
of \(Q\). In each of these three cases define a subset \(S\) of
\(V(C)\) and choose an edge \(e\) of \(C\) as follows:

- If \(b(C)=0\), take \(S=\varnothing\) and any cycle edge \(e\).
- If \(b(C)=1\), choose \(v\) on \(C\) from the unique odd component,
  take \(S=\{v\}\), and choose a cycle edge \(e\) incident with \(v\).
- In the third case, let \(e=vw\) be an edge of \(C\) joining
  the two odd components, and take \(S=\{v,w\}\).

In every case \(S\) is contained in the endpoint set of \(e\).
Let \(T=V(C)\setminus S\). By construction every component \(D\)
of \(Q\) has an even number of vertices of \(T\). Since a simple
cycle has length at least three, \(T\) is nonempty:
in the third case the congruence above gives \(|C|\ge 4\).
Also \(|T|\) is even.

Apply the parity-subgraph lemma in each component of \(Q\), with
target \(T\cap V(D)\), and take the union of the selected spanning
subgraphs. Adding \(E(C)\) produces a graph \(H\subseteq G\).
These added edges are disjoint from all selected edges and contribute
degree two at every vertex of \(C\). Thus the odd-degree vertex set
of \(H\) is exactly \(T\).

The cycle \(C\) contains \(e\) and all of \(T\). By [3, Theorem 1.3],
the number of such cycles of \(H\) is even, because \(T\ne\varnothing\).
There is consequently another cycle \(C'\) in \(H\) containing \(e\)
and all of \(T\). Containment of \(e\) ensures that it also contains
every vertex of \(S\). Hence \(V(C)\subseteq V(C')\).
Since \(C\) is chordless in \(G\), the induced subgraph \(G[V(C)]\)
consists precisely of the cycle edges. Its only cycle is \(C\).
As \(C'\ne C\), it must contain a vertex outside \(V(C)\), and is
strictly longer than \(C\). This contradicts the choice of \(C\)
and proves the theorem. \(\square\)

**Corollary 2.** Let \(C\) be a longest cycle of a finite simple
graph \(G\). If \(G-E(C)\) is connected, then \(C\) has a chord.

Indeed, in that case \(b(C)\le 1\). More generally the same implication
holds if at most one component of \(G-E(C)\) meets \(C\) oddly.

**Corollary 3.** Let \(G\) be a finite simple bipartite graph in
which every positive vertex degree is divisible by four. Every
longest cycle of \(G\) has a chord. In particular the conclusion
holds for every bipartite \(4r\)-regular graph, for every integer
\(r\ge 1\), without requiring 3-connectivity.

*Proof.* Suppose \(C\) were a chordless longest cycle, and again
write \(Q=G-E(C)\). Fix a bipartition \(A,B\) of \(G\).
For every component \(D\) of \(Q\), the sum of the \(Q\)-degrees
in \(A\cap V(D)\) equals the sum in \(B\cap V(D)\), since every edge
in \(D\) is counted once on each side.

Every vertex outside \(C\) retains its original degree, which is
divisible by four (including degree zero). Every vertex on \(C\)
has \(Q\)-degree equal to its \(G\)-degree minus two, which is
congruent to two modulo four. Reduction of the degree-sum equality
modulo four therefore gives
\[
 2|A\cap V(D)\cap V(C)|
 \equiv 2|B\cap V(D)\cap V(C)|\pmod 4.
\]
The two cardinalities on the left and right have the same parity.
Thus \(|V(D)\cap V(C)|\) is even. This holds for every component,
so \(b(C)=0\), contradicting Theorem 1. \(\square\)

## 3. Scope and provenance

The case \(b(C)=0\) is already an immediate consequence of the
parity-subgraph lemma and the earlier parity-cycle argument
[5, Lemma 1 and Corollary 2]. The prescribed-edge feature of
[3, Theorem 1.3] makes the proofs for one odd component and for
two adjacent odd components direct as well. We credit these
existing results in full. The prescribed-edge theorem and the
parity-subgraph lemma also appear in Wu and Zhang [9, Theorem 2.1
and Lemma 4.2], whose general minimum-degree-four conclusion
concerns **some** longest cycle through a specified edge
([9, Theorem 1.9]). The contribution here is their explicit
application to the stated structural conditions and the bipartite
degree congruence.

An analogous necessary condition was proved by Zamfirescu for
cubic graphs with a *unique* longest cycle [4, Theorem 5].
Our condition concerns a *chordless* longest cycle in an arbitrary
simple graph; it also excludes adjacent representatives when
there are exactly two odd components. We do not assert that a
longest cycle with a chord is unique, or vice versa.

The bipartite conclusion does not apply to arbitrary 4-regular
graphs: its degree-sum proof requires a bipartition. We have not
settled the full 3-connected conjecture, the full 4-regular case,
or an improved general circumference threshold. Nor do we claim
absolute priority for these short consequences of existing theorems.

The companion verifier checks finite instances of the construction,
not the general Cameron--Thomassen theorem or a proof by enumeration.
It enumerates small simple graphs and cycles, independently constructs
the parity subgraph, and counts cycles through the prescribed edge
and containing its odd vertices. It also checks the degree-congruence
application on explicit bipartite 4-regular examples. The proofs
above do not depend on these finite checks.

## References

[1] C. Thomassen. Configurations in graphs of large minimum degree,
connectivity, or chromatic number. *Annals of the New York Academy of
Sciences* 555 (1989), 402--412.
[DOI: 10.1111/j.1749-6632.1989.tb22479.x](https://doi.org/10.1111/j.1749-6632.1989.tb22479.x).
Conjecture 6, as identified by the author in [2, 5].

[2] C. Thomassen. Chords in longest cycles. *Journal of Combinatorial
Theory, Series B* 129 (2018), 148--157.
[DOI: 10.1016/j.jctb.2017.09.008](https://doi.org/10.1016/j.jctb.2017.09.008).
Introduction and Theorem 3.

[3] K. Cameron and C. Thomassen. Cycles containing all the odd-degree
vertices. *Journal of Combinatorial Theory, Series B* 143 (2020),
219--225.
[DOI: 10.1016/j.jctb.2019.12.003](https://doi.org/10.1016/j.jctb.2019.12.003).
Theorems 1.3 and 2.2.

[4] C. T. Zamfirescu. Regular graphs with few longest cycles.
*SIAM Journal on Discrete Mathematics* 36(1) (2022), 755--776.
[DOI: 10.1137/21M1414048](https://doi.org/10.1137/21M1414048);
[arXiv:2104.10020v2](https://arxiv.org/abs/2104.10020v2).
Section 6, Theorem 5.

[5] C. Thomassen. Chords in longest cycles in 3-connected graphs.
*Journal of Combinatorial Theory, Series B* 179 (2026), 90--117.
[DOI: 10.1016/j.jctb.2026.03.001](https://doi.org/10.1016/j.jctb.2026.03.001).
Introduction, Lemma 1, Corollary 2, and Theorem 4.

[6] E. Birmelé. Every longest circuit of a 3-connected,
\(K_{3,3}\)-minor free graph has a chord.
*Journal of Graph Theory* 58(4) (2008), 293--298.
[DOI: 10.1002/jgt.20312](https://doi.org/10.1002/jgt.20312);
[arXiv:0711.2360v2](https://arxiv.org/abs/0711.2360v2).

[7] H. Wu and S. Zhang. Chords of longest cycles in graphs with large
circumferences. *Discrete Applied Mathematics* 394 (2026), 193--199.
[DOI: 10.1016/j.dam.2026.07.025](https://doi.org/10.1016/j.dam.2026.07.025).
Published Theorem 1.7 (Theorem 1.5 of
[arXiv:2511.03422v1](https://arxiv.org/abs/2511.03422v1)).

[8] Graph-Theory-LLM-Proofs repository, public report on the
Thomassen conjecture, November 30, 2026.
[Fixed repository version](https://github.com/graph-theory-AI/Graph-Theory-LLM-Proofs/blob/346c3b2a7166fac13e12bda4bea4f7588f4ec9f7/attacks_landmark/chords_of_longest_cycles/output.md).
This is a reported partial result, not an independently verified
proof in this note.

[9] H. Wu and S. Zhang. Chords of longest cycles passing through a
specified small set. *Discrete Applied Mathematics* 385 (2026),
237--246.
[DOI: 10.1016/j.dam.2026.02.021](https://doi.org/10.1016/j.dam.2026.02.021).
Published Theorems 1.9 and 2.1 and Lemma 4.2.
