---
title: "Forbidden out-degrees in all simple 7-regular graphs"
date: "2027-01-01"
---

# Abstract

Let a common forbidden list \(F\) have at most three elements. We prove that every finite simple 7-regular graph admits an orientation in which no vertex has out-degree in \(F\). This settles the degree-seven, common-list case of Akbari–Dalirrooyfard–Ehsani–Ozeki–Sherkati's 2020 Conjecture 1 (also Conjecture 1 of Henderschedt–McDonald, 2026, in its regular specialization). The proof combines the known bipartite list-avoidance theorem and other elementary cases with three structured families for general odd regular degrees. The last degree-seven list, up to reversal, is handled by a parity-orientation construction on the components obtained by deleting bridges; a small-cut argument provides a vertex at which to correct the required parity. No perfect-matching or edge-connectivity hypothesis is imposed on the 7-regular graph. The vertex-dependent conjecture, general regular degree, and an extension of the complete degree-seven result to multigraphs are not claimed.

**Status.** This is an AI-assisted mathematical research note, with independent internal mathematical and reproducibility review by AI agents, not external peer review. The literature comparisons identify specific earlier results and public claims; they do not assert absolute priority. The accompanying finite checks are illustrative regressions, not the proof.

## 1. Problem, result, and earlier work

All graphs in this note are finite and simple. An orientation \(D\) chooses one direction for each edge. Write \(d(v)\) for the undirected degree, and \(d_D^+(v),d_D^-(v)\) for the out-degree and in-degree, respectively. For a common set \(F\) of integers, an orientation is \(F\)-avoiding if \(d_D^+(v)\notin F\) for every vertex \(v\).

Akbari, Dalirrooyfard, Ehsani, Ozeki and Sherkati [1, Section 5, Conjecture 1] proposed that arbitrary vertex-dependent lists \(F(v)\) of nonnegative integers can be avoided whenever \(|F(v)|\le (d(v)-1)/2\). For \(d\)-regular graphs and a single common list \(F\), Henderschedt and McDonald [2, Conjecture 1] state the specialization with \(|F|<d/2\). They established the common-list case for all \(d\le 6\), and their Theorem 2 covers \(|F|\le 2\) for every regular \(d\ge 5\).

**Theorem 1.** Every finite simple 7-regular graph is \(F\)-avoiding for every common forbidden set \(F\subseteq \{0,1,\ldots,7\}\) with \(|F|\le 3\).

We also prove the following three families, stated by their allowed sets. In each, let \(d=2k+1\) with integer \(k\ge 1\), and let \(G\) be \(d\)-regular. A displayed set \(L\) of allowed degrees has cardinality exactly \(k+2\), so its complement in \(\{0,\ldots,d\}\) is a critical forbidden set of cardinality \(k\). Integer intervals below are inclusive.

**Theorem 2.** Each of the following is an allowed set for some orientation of \(G\).

1. If \(a+b=k\), \(a\ge 1\) and \(b\ge (k+1)/2\), where \(a,b\) are integers, then

   \[
   L=\{0,2,\ldots,2a\}\ \cup\ [d-b,d].
   \qquad\text{(A)}
   \]

2. If \(a+b=k\), \(a\ge 0\) and \(b\ge 1\), where \(a,b\) are integers, then

   \[
   L=[0,a]\ \cup\ \{d-j:j\in\{0,1,3,\ldots,2b-1\}\}.
   \qquad\text{(B)}
   \]

3. If \(1\le r\le k-1\) is an integer, then

   \[
   L=([0,k]\setminus\{r\})\ \cup\ \{d-1,d\}.
   \qquad\text{(C)}
   \]

Empty parameter ranges impose no assertion. Reversing every edge gives the reflected set \(d-L\) as well.

We use results and tools that predate this note. In particular:

- Theorem 9 and Lemma 10 of [1] give bipartite list avoidance at \(|F(v)|\le d(v)/2\) and balanced orientations. The proof of their Theorem 16 already uses a large spanning bipartite subgraph followed by a list translation. Section 5 also treats common lists on complete graphs. The stronger vertex-dependent complete-graph result follows from the Alon–Tarsi argument in [5]. We claim no new theorem for cliques or bipartite graphs.
- Ma and Lu [3] give results on lists without consecutive forbidden integers, including the case under the conjectured size bound. Their density/partial-parity methods are closely related to the elementary parity step used below. Henderschedt and McDonald [2, Theorems 6–8] treat separated holes of size at most two with suitable end intervals, lists supported in the end intervals, and the forbidden interval \(\{1,\ldots,k\}\) in degree \(2k+1\). The balanced case is immediate, and the other contiguous critical intervals follow directly from the classical Lovász partition lemma [8]. We include these cases for the degree-seven reduction, not as independent novelty claims.
- The exact integer parity-orientation criterion of Ma and Lu [4, Theorem 2 in the cited preprint] is an essential prior theorem, used for the last list in Theorem 1. The criterion itself, the usual spanning-tree construction of a parity orientation, the Lovász partition lemma, and Hall's marriage theorem [9] are not new here.
- Bradshaw, Chen, Ma, Mohar and Wu [5] established stronger general quantitative bounds than the original \(d(v)/4\) bound, including an asymptotic bound pertinent to regular graphs. More recently Deng and Zhu [6, Corollaries 4–5] proved the earlier conjecture based on an orientation with at least \(|F(v)|+1\) outgoing edges at each vertex, and showed that \(|F(v)|\le\max\{0,d(v)/2-1\}\) suffices. The latter includes the sharp bound at even degrees and the nonsaturated odd lists. It does not give the saturated common lists of size three at degree seven: \(3>7/2-1\).
- A separate public AI-assisted research project [7] reports sharp vertex-dependent list bounds when there are at most five saturated odd vertices per component, and cases with six or more under additional structural conditions, including specified cuts. Those are prior public claims in their stated domains, not results attributable to this note. We have not independently certified that project's proofs. Its public description is not a uniform theorem for the degree-seven common-list case.

The three families in Theorem 2 use these established tools in the specific ways proved below. They have overlap with older cases. For example, (B) with \(a=0\) has no consecutive forbidden integers, and (B) with \(b=1\) is a contiguous interval case. The proofs are useful also for parameters beyond such direct cases. In (A), the central forbidden interval has length \(b\), preceded by isolated forbidden odd values; there are choices with both central balanced out-degrees forbidden. For (B) with \(a\ge 1,b\ge 2\), the initial forbidden interval \([a+1,2a+1]\) coexists with separated forbidden values higher up. In (C), there is a single lower hole and a higher interval of length \(k-1\). We do not claim that every parameter of these families is new.

## 2. Elementary orientation and partition tools

For a graph \(J\), write \(e_J(X)\) for the number of edges with both endpoints in \(X\), \(e_J(X,Y)\) for the number between disjoint sets \(X,Y\), and \(\delta_J(X)=e_J(X,V(J)\setminus X)\) for an edge-cut size. Use \(\Delta(J)\) for maximum degree.

We use four facts.

**Balanced orientations.** Every graph admits an orientation in which the out-degree and in-degree at each vertex are the two nearest integers to half its degree. Add an auxiliary vertex adjacent to every odd-degree vertex, orient the resulting Eulerian graph with balanced degrees by directing Euler circuits, and remove the auxiliary edges. This also covers a graph with isolated vertices.

**Parity orientations without bounds.** On a connected graph \(J\), given prescribed parities \(p(v)\in\{0,1\}\) for out-degrees, an orientation with those parities exists if and only if

\[
\sum_{v\in V(J)}p(v)\equiv |E(J)|\pmod 2.
\]

For sufficiency, root a spanning tree, orient all non-tree edges arbitrarily, then orient the tree edges from the leaves upward so the nonroot vertices have the prescribed parities. The root parity follows from the sum. Reversal or the same algorithm gives the corresponding statement for in-degrees. If the directions of all edges incident with a designated noncut vertex \(v\) have been fixed, apply this fact to \(J-v\), after accounting for their contribution, provided the total parity condition holds. In the single-vertex case there are no edges.

**Lovász partition lemma.** If \(s,t\) are nonnegative integers and \(\Delta(J)\le s+t+1\), there is a vertex partition \(A,B\) with \(\Delta(J[A])\le s\) and \(\Delta(J[B])\le t\) [8]. For completeness, choose a partition minimizing

\[
e_J(A)+e_J(B)+(t-s)|A|.
\]

If a vertex in \(A\) has more than \(s\) neighbors there, it has at most \(t\) in \(B\), and moving it to \(B\) changes the potential by at most \(t-(s+1)-(t-s)=-1\). Symmetrically, a vertex in \(B\) with more than \(t\) neighbors there can be moved to \(A\) to decrease the potential. This proves the lemma, allowing empty parts.

**Hall's marriage theorem with slots.** For each vertex \(b\) of a set \(B\), give it \(m\) distinct slots; each token in a finite set is eligible for all \(m\) slots at each vertex in its prescribed nonempty set of candidates. A simultaneous assignment of distinct slots exists if, for every \(S\subseteq B\), the number of tokens whose entire candidate set is contained in \(S\) is at most \(m|S|\). Indeed, for any collection of tokens, take \(S\) to be the union of their candidate sets and apply this inequality; Hall's theorem [9] gives the matching. The case \(m=1\) is ordinary Hall.

If the entire list is a contiguous critical interval \([\ell,\ell+k-1]\) in degree \(2k+1\), where \(1\le\ell\le k+1\), partition into \(A,B\) with

\[
\Delta(G[A])\le 2(k+1-\ell),\qquad
\Delta(G[B])\le 2(\ell-1).
\]

The two bounds sum to \(2k=d-1\), so the partition lemma applies. Balance the orientations inside the two parts and direct every crossing edge from \(A\) to \(B\). In \(A\), the in-degree is at most \(k+1-\ell\), giving out-degree at least \(k+\ell\). In \(B\), the out-degree is at most \(\ell-1\). The interval is avoided. We only use this direct application with \(\ell=1,2,3,4\) when \(k=3\).

## 3. Three critical odd-degree families

Throughout this section \(G\) is \((2k+1)\)-regular.

### 3.1 The partition/parity/Hall family (A)

Let \(a+b=k\), \(a\ge 1\), \(b\ge(k+1)/2\). Use the partition lemma to find \(A,B\) with

\[
\Delta(G[A])\le 2a+1,\qquad \Delta(G[B])\le 2b-1.
\]

These bounds are nonnegative and again sum to \(d-1\). Consequently every vertex of \(A\) has at least \(2b\) neighbors in \(B\); initially plan to direct the crossing edges from \(B\) to \(A\).

For each connected component \(C\) of \(G[A]\) with an even number of edges, orient its internal edges so every out-degree is even, using the parity construction. The maximum possible even out-degree is \(2a\).

If \(C\) has an odd number of edges, it has at least two vertices, and there are at least two distinct noncut vertices (take two leaves of a spanning tree). We may choose any noncut vertex \(x\) of \(C\), orient exactly one edge incident with \(x\) out of it inside \(C\) and the other incident edges into it, and complete a parity orientation on \(C-x\) so all other internal out-degrees in \(C\) are even. This is possible: the target sum of out-degree parities inside \(C\) is odd, equal to \(|E(C)|\) modulo two; after the fixed incident edges are accounted for, the residual sum on the connected graph \(C-x\) is the parity of its edge count. When \(C-x\) has one vertex the same calculation is valid. At \(x\) the internal out-degree is one. Repair it by directing one crossing edge \(x b'\) from \(x\) to a neighbor \(b'\) in \(B\). The out-degree of \(x\) becomes two, at most \(2a\).

We must choose these repair edges, and orient the edges inside \(B\), so that every vertex in \(B\) has in-degree at most \(b\). This can be arranged jointly using slots of capacity \(b\) at each vertex of \(B\).

For every internal edge of \(G[B]\), create a token with its two endpoints as candidates. Assigning a slot at an endpoint means directing the edge into that endpoint. For every odd-edge-count component \(C\) of \(G[A]\), create a token whose candidate set is all vertices of \(B\) adjacent to at least one noncut vertex of \(C\). A chosen candidate determines a noncut root and a repair edge. The candidates are nonempty; distinct components use disjoint repair edges.

For \(S\subseteq B\), put \(e=e_G(S)\) and let \(q(S)\) denote the number of these components whose entire candidate set lies in \(S\). The tokens whose candidates lie in \(S\) number \(e+q(S)\). For each such component, two distinct noncut vertices give at least \(4b\) distinct edges into \(S\), because every vertex of \(A\) has at least \(2b\) neighbors in \(B\). The edges counted from different components are disjoint. Thus

\[
4bq(S)\le d|S|-2e.
\]

The right side bounds all edges from \(S\) to the complement of \(S\). Moreover \(e\le(2b-1)|S|/2\). Combining these inequalities gives

\[
\begin{aligned}
e+q(S)&\le \left(1-\frac{1}{2b}\right)e+\frac{d}{4b}|S|\\
&\le \frac{(2b-1)^2+d}{4b}|S|\\
&\le b|S|.
\end{aligned}
\]

The last inequality is \(d\le 4b-1\), exactly the hypothesis \(b\ge (k+1)/2\). By Hall's theorem the tokens can be assigned distinct slots simultaneously.

Now orient the chosen crossing repairs and the internal edges of \(B\) as specified, and orient all remaining crossing edges from \(B\) to \(A\). Use the even or repaired root orientations of \(C\) described above. Every vertex of \(A\) has out-degree in \(\{0,2,\ldots,2a\}\). Every vertex of \(B\) has in-degree at most \(b\), so its out-degree belongs to \([d-b,d]\). These are exactly the required allowed sets. Their two portions are disjoint since \(d-b=2a+b+1>2a\), and their cardinalities are \(a+1\) and \(b+1\), respectively.

### 3.2 Balanced low degrees and odd high in-degrees (B)

Let \(a+b=k\), \(a\ge0\), \(b\ge1\). Partition \(A,B\) so that

\[
\Delta(G[A])\le 2a,\qquad \Delta(G[B])\le 2b.
\]

Balance the orientation inside \(G[A]\), and direct the crossing edges from \(B\) into \(A\). Then all vertices of \(A\) have out-degree at most \(a\).

For each connected component \(C\) of \(G[B]\), we construct an internal orientation with in-degrees in \(\{0,1,3,\ldots,2b-1\}\). An isolated vertex gets zero. Otherwise, if \(|E(C)|\equiv |V(C)|\pmod2\), orient with every in-degree odd. If the parities differ, choose a noncut vertex \(x\), direct all its incident edges out of \(x\), and give every other vertex odd in-degree. To see the latter completion exists, subtract the fixed contributions from \(x\) from the desired in-degree parities on \(C-x\); their sum has parity \(|V(C)|-1-d_C(x)\), which equals \(|E(C)|-d_C(x)=|E(C-x)|\) modulo two. Apply the parity construction on \(C-x\). Because the internal degree is at most \(2b\), each odd in-degree lies in \(\{1,3,\ldots,2b-1\}\).

No crossing edge contributes to the in-degrees of vertices of \(B\). Their total out-degrees are therefore of the desired form \(d-j\). The two allowed portions have sizes \(a+1\) and \(b+1\), and the smallest degree in the second portion is \(d-(2b-1)=2a+2>a\). This proves (B). The parity step is elementary and consistent with the older dense-list orientation methods of [3].

### 3.3 One lower hole and a higher interval (C)

Let \(1\le r\le k-1\). Choose a maximum independent vertex set \(B\), and let \(A=V(G)\setminus B\). Every vertex of \(A\) has a neighbor in \(B\), since otherwise \(B\) could be enlarged. In particular, \(\Delta(G[A])\le d-1=2k\). Choose an internal orientation of \(G[A]\) with all out-degrees at most \(k\), minimizing the number of vertices of out-degree \(r\). Such an orientation exists by balancing.

Let \(W\subseteq A\) be this set of vertices of out-degree \(r\). It is independent. Indeed, reversing an edge between two vertices in \(W\) changes their out-degrees to \(r-1,r+1\); both are in \([0,k]\) and differ from \(r\). This contradicts minimality.

For every \(W'\subseteq W\), the set

\[
(B\setminus N_G(W'))\cup W'
\]

is independent, where \(N_G(W')\) is the set of vertices adjacent to some vertex in \(W'\). By maximal cardinality of \(B\),

\[
|N_G(W')\cap B|\ge |W'|.
\]

Hall gives a matching from \(W\) into \(B\). Initially direct every crossing edge from \(B\) toward \(A\), then reverse the matching edges. In \(A\), exactly the vertices of \(W\) have their out-degrees increased by one, from \(r\) to \(r+1\le k\). Thus every out-degree in \(A\) belongs to \([0,k]\setminus\{r\}\). In \(B\), which is independent, the in-degree is at most one; its out-degrees are \(d-1\) or \(d\). This proves (C), with exactly \(k+2\) allowed degrees. The use of maximum independent sets for degree partitions has prior precedent in [2, Theorem 8]; the matching of the bad-degree set is the additional step here.

## 4. The last list in degree seven

The remaining nontrivial list in the degree-seven reduction is \(\{1,2,4\}\), or its reflection. We prove a sufficient, more specific property of an orientation: every out-degree belongs to \(\{3,5,6,7\}\). This automatically avoids \(\{1,2,4\}\). The proof does not use a perfect matching.

### 4.1 Exact parity criterion

We invoke the following known theorem of Ma and Lu [4, Theorem 2 in arXiv:2404.04797v1]. Let \(H\) have no isolated vertices. Let integer-valued functions \(g,f\) on \(V(H)\) satisfy \(g(v)\le f(v)\) and \(g(v)\equiv f(v)\pmod2\) for every vertex. There is an orientation of \(H\) with

\[
g(v)\le d^+(v)\le f(v),\qquad d^+(v)\equiv f(v)\pmod2
\]

if and only if, for every pair of disjoint vertex sets \(S,T\),

\[
\eta(S,T)= f(S)-e_H(S)+
\sum_{v\in T}d_H(v)-e_H(T)-g(T)-q(S,T)\ge0,
\qquad\text{(1)}
\]

where \(f(X)=\sum_{v\in X}f(v)\), \(g(X)=\sum_{v\in X}g(v)\), and \(q(S,T)\) counts the connected components \(C\) of \(H-(S\cup T)\) for which

\[
f(V(C))+e_H(V(C))+e_H(S,V(C))\equiv1\pmod2.
\qquad\text{(2)}
\]

The integer version allows negative lower limits and upper limits greater than a vertex degree; the actual out-degree is, of course, always between zero and the degree. We use precisely the stated criterion rather than a claim that simply prescribing parities provides all the degree bounds.

### 4.2 Components after deleting bridges

Work in a connected 7-regular graph \(G\); for a disconnected graph, orient its components independently. Delete all bridges. The resulting components have no bridges internally. Contract these components: the deleted edges form a tree, possibly with one vertex, because contracting cannot introduce a cycle of bridges. Root this tree and direct each bridge away from its root, as an edge of \(G\).

Let \(H\) be a component after the deletion of bridges. If \(H\) has one vertex, all its incident edges are bridges. At most one enters it, so its total out-degree is six or seven as required.

Assume now that \(H\) has at least two vertices. It is connected, bridgeless, and simple; write \(h(v)=d_H(v)\), so \(2\le h(v)\le 7\). There is at most one incoming bridge to the component. Put \(\varepsilon(v)=1\) if such a bridge enters vertex \(v\), and put \(\varepsilon(v)=0\) otherwise. We call the vertex with \(\varepsilon(v)=1\), when it exists, the attachment vertex. The already oriented outgoing bridges contribute \(7-h(v)-\varepsilon(v)\) to the total out-degree at \(v\). In particular \(h(v)+\varepsilon(v)\le 7\).

Initially take the bounds

\[
f_0(v)=h(v)+\varepsilon(v),\qquad
g_0(v)=h(v)+\varepsilon(v)-4.
\qquad\text{(3)}
\]

The allowed internal out-degrees are those between \(g_0(v)\) and \(f_0(v)\) with their common parity. Adding the outgoing bridge contribution makes each of them one of \(3,5,7\). Intersecting implicitly with the degree constraint does not introduce any other possible total.

If

\[
f_0(V(H))\equiv |E(H)|\pmod 2,
\qquad\text{(4)}
\]

use \(g=g_0\), \(f=f_0\). Otherwise choose one exceptional vertex \(z\) of \(H\), to be determined below, and set

\[
g(z)=f(z)=h(z)+\varepsilon(z)-1,
\qquad\text{(5)}
\]

leaving the other bounds as in (3). The exceptional total out-degree is exactly six. The modification decreases \(f(V(H))\) by one, so in every case

\[
f(V(H))\equiv |E(H)|\pmod2.
\qquad\text{(6)}
\]

The bounds always satisfy \(g\le f\) and the parity hypothesis of (1). We prove that the criterion holds using a suitable choice of \(z\) when (5) is needed.

For disjoint \(S,T\), set \(U=V(H)\setminus(S\cup T)\). The quantity \(\eta(S,T)\) of (1) is always even. In fact, (2) implies

\[
q(S,T)\equiv f(U)+e_H(U)+e_H(S,U)\pmod2.
\]

Using \(g(T)\equiv f(T)\) and
\(\sum_{v\in T}h(v)\equiv e_H(S,T)+e_H(T,U)\pmod2\) in (1), we obtain \(\eta(S,T)\equiv f(V(H))+|E(H)|\equiv0\pmod2\).

When \(S=T=\varnothing\), equation (6) and connectedness give \(q=0\), hence \(\eta=0\). When \(S\cup T\ne\varnothing\), each nonempty component of \(H[U]\) is a proper subset of the connected bridgeless \(H\), so its cut has at least two edges. Thus

\[
q(S,T)\le\frac{\delta_H(S)+\delta_H(T)-2e_H(S,T)}{2}
\le\frac{\delta_H(S)+\delta_H(T)}{2}.
\qquad\text{(7)}
\]

This holds also when \(U\) is empty. Using \(e_H(X)=(\sum_{v\in X}h(v)-\delta_H(X))/2\) in (1) gives the exact expression

\[
\begin{aligned}
\eta(S,T)={}&\frac{\delta_H(S)+\delta_H(T)}2-q(S,T)\\
&+\sum_{v\in S}\left(\frac{h(v)}2+\varepsilon(v)\right)\\
&+\sum_{v\in T}\left(4-\frac{h(v)}2-\varepsilon(v)\right)\\
&-\mathbf1_{\{z\in S\}}-3\mathbf1_{\{z\in T\}},
\end{aligned}
\qquad\text{(8)}
\]

where the last two terms are omitted in the unmodified case. They reflect the decrease of \(f(z)\) by one and increase of \(g(z)\) by three. All unmodified vertex coefficients in (8) are nonnegative: those for \(S\) are at least one; those for \(T\) are at least \(1/2\) if \(\varepsilon=0\), and at least zero for the attachment vertex. By (7), if no modification was needed, we have proved all the inequalities (1).

For the modified case, when choosing a nonattachment vertex with \(h(z)\le5\) is possible, do so. Its modified coefficient in the sum over \(S\) is \(h(z)/2-1\ge0\); in the sum over \(T\) it is \(1-h(z)/2\ge-3/2\). If instead the attachment vertex has \(h(z)\le3\), it too is a suitable choice, with modified \(S\)-coefficient \(h(z)/2\ge1\) and modified \(T\)-coefficient \(-h(z)/2\ge-3/2\). Equation (8), (7), and the other nonnegative coefficients show \(\eta>-2\). Its evenness proves \(\eta\ge0\).

It remains only the situation in which every nonattachment vertex has \(h\ge6\), and the attachment vertex, if any, has \(h\ge4\).

### 4.3 A protected vertex in the remaining situation

We show that there is a nonattachment vertex \(z\) such that every nonempty proper subset \(C\) of \(V(H)\) not containing \(z\), but containing a neighbor of \(z\), satisfies \(\delta_H(C)\ge4\).

If every nonempty proper cut has size at least four, choose any nonattachment vertex. Otherwise choose an inclusion-minimal nonempty proper shore \(P\) with \(\delta_H(P)\le3\). Any proper nonempty subset of \(P\) has cut size at least four. The internal-degree estimates and simplicity give

\[
\delta_H(P)
=\sum_{v\in P}h(v)-2e_H(P)
\ge 6|P|-2-|P|(|P|-1)
= |P|(7-|P|)-2.
\qquad\text{(9)}
\]

Here the possible attachment vertex costs at most two in the lower bound on the degree sum. If \(1\le |P|\le6\), the final expression is at least four. Consequently \(|P|\ge7\).

No cut of size at most three can split \(P\). To prove this, suppose \(X\) is a shore of such a cut and the parts

\[
P_1=P\cap X,\qquad P_2=P\setminus X
\]

are both nonempty. Each has cut size at least four by the minimality of \(P\). Hence

\[
8\le \delta_H(P_1)+\delta_H(P_2)
=\delta_H(P)+2e_H(P_1,P_2).
\]

Since \(\delta_H(P)\le3\), it follows that \(e_H(P_1,P_2)\ge3\). All these edges cross the cut of \(X\), which has size at most three. Thus there are exactly three of them, and no other edges cross that cut. Put \(R=X\setminus P\) and \(Q=V(H)\setminus(P\cup X)\). If both \(R,Q\) are nonempty, the lack of any other edges across the cut of \(X\) implies there are no edges between \(R,Q\), and

\[
\delta_H(R)+\delta_H(Q)=\delta_H(P)\le3.
\]

This contradicts that \(H\) is connected and bridgeless, so the two cuts each have size at least two. If \(R\) is empty then \(X\) is a proper nonempty subset of \(P\) with cut size at most three, also a contradiction. If \(Q\) is empty the same contradiction applies to the complement of \(X\), a proper nonempty subset of \(P\). This proves the assertion.

At most three vertices of \(P\) are incident with an edge leaving \(P\). Since \(|P|\ge7\), we can choose \(z\in P\) that is not such a boundary vertex and is not the attachment vertex. Any cut of size at most three with a shore \(C\) not containing \(z\) must have \(C\cap P=\varnothing\), because it cannot split \(P\). But \(z\) has no neighbor outside \(P\). Thus such a \(C\) contains no neighbor of \(z\), as required.

In either choice, the protected vertex \(z\) is nonattachment and \(6\le h(z)\le7\). Also \(H-z\) is connected. Otherwise each of at least two components of \(H-z\) would have an edge to \(z\), and the protection property would force at least four edges from each to \(z\), giving \(h(z)\ge8\), impossible.

### 4.4 Verifying the inequalities at the protected vertex

Use this \(z\) in (5). Its modified coefficient for \(S\) is nonnegative, and the modified coefficient for \(T\) is

\[
1-h(z)/2\ge -5/2.
\qquad\text{(10)}
\]

When \(z\notin T\), the sums in (8) are nonnegative. When \(z\in T\) and \(S\ne\varnothing\), each \(S\)-coefficient is at least two in the situation of Section 4.3. Together with (10) and (7) this gives \(\eta\ge -1/2>-2\). When \(S=\varnothing\), \(z\in T\), and \(|T|\ge4\), at most one vertex of \(T\setminus\{z\}\) can be the attachment vertex. All others contribute at least \(1/2\) each. In this case

\[
\eta\ge -5/2+(|T|-2)/2\ge -3/2>-2.
\]

As before, all these inequalities imply \(\eta\ge0\) by evenness.

Consider \(S=\varnothing\), \(T=\{z\}\). By the connectedness of \(H-z\), there is at most one counted component in (2). Since the exceptional lower bound is \(g(z)=h(z)-1\), expression (1) gives directly \(\eta=1-q\ge0\).

The only cases left have \(S=\varnothing\), \(z\in T\), and \(|T|\in\{2,3\}\). Let \(\mathcal C\) consist of the connected components of \(H-T\) containing a neighbor of \(z\). For each \(C\in\mathcal C\) put \(m_C=e_H(\{z\},V(C))\ge1\). The protection property gives \(\delta_H(V(C))\ge4\). Since \(H-z\) is connected and \(T\setminus\{z\}\ne\varnothing\), the component \(C\) must also have an edge to \(T\setminus\{z\}\). Therefore \(\delta_H(V(C))\ge m_C+1\). These two inequalities give

\[
\delta_H(V(C))-2\ \ge\ \frac23m_C:
\qquad\text{(11)}
\]

for \(m_C\le3\) use the bound four; for \(m_C\ge3\) use \(m_C+1\). Every other component of \(H-T\) has cut size at least two. The number \(q=q(\varnothing,T)\) is at most the total number of these components, so summing (11) shows

\[
\begin{aligned}
\delta_H(T)-2q
&\ge \sum_{C\in\mathcal C}(\delta_H(V(C))-2)\\
&\ge \frac23\sum_{C\in\mathcal C}m_C\\
&\ge \frac23\bigl(h(z)-(|T|-1)\bigr)
\ge \frac83.
\end{aligned}
\qquad\text{(12)}
\]

In the penultimate step simplicity bounds the number of edges from \(z\) to \(T\setminus\{z\}\) by \(|T|-1\). Combining (12), (10), and (8), with the other coefficients nonnegative, gives

\[
\eta\ge \frac43-\frac52=-\frac76>-2.
\]

This final case also has \(\eta\ge0\) by evenness.

We have checked every pair of disjoint \(S,T\) in (1). Apply the known parity-orientation criterion to orient \(H\) with the bounds \(g,f\). Section 4.2 shows that its total vertex out-degrees, after restoring the fixed bridge directions, belong to \(\{3,5,6,7\}\). Together with the singleton components, this proves the assertion for the entire graph \(G\), and hence avoidance of the list \(\{1,2,4\}\).

## 5. Completion of the degree-seven result

Let \(G\) be 7-regular. It suffices to handle lists of exactly three elements of \(\{0,1,\ldots,7\}\): a smaller list is contained in such a list, and forbidden values outside this range have no effect. There are \(\binom83=56\) three-element lists. Reversing every edge interchanges avoidance of \(F\) and avoidance of \(7-F=\{7-i:i\in F\}\).

First suppose \(0\in F\) or \(7\in F\). Take a maximum cut \(A,B\). Every vertex has at least four crossing edges: otherwise moving it to the other side would enlarge the cut. Let \(i\le3\) be a vertex's internal degree and \(c=7-i\) its crossing degree. Balance the internal orientation on both induced sides, letting \(u\) be the vertex's internal out-degree. The forbidden list for its crossing out-degree becomes

\[
F'(v)=\{j-u:j\in F,\ u\le j\le u+c\}.
\]

If \(i=0\) or \(1\), then \(c\ge6\) and \(|F'(v)|\le3\le c/2\). If \(i=2\) or \(3\), then \(1\le u\le i-1\); the attainable interval \([u,u+c]\subseteq[1,6]\) contains neither zero nor seven. At least one forbidden value is therefore absent, giving \(|F'(v)|\le2\le c/2\). The spanning subgraph of crossing edges is bipartite. Applying [1, Theorem 9] to these translated, possibly different lists at its vertices produces the desired orientation when combined with the internal orientations. This covers the 36 lists containing an endpoint. It is an application of the known bipartite theorem and the earlier max-cut/list-translation method, with a balanced internal orientation used to remove an endpoint restriction.

There remain the 20 three-element lists in \(\{1,\ldots,6\}\). The following table is an exhaustive partition of the 56 lists, in which earlier rows take precedence over later rows. An orbit listed by a representative contains that list and its reflection under \(7-F\).

| List condition | Number of lists | Reason |
| --- | ---: | --- |
| Contains zero or seven | 36 | Bipartite crossing-edge construction above |
| Remaining list contains neither three nor four | 4 | Balanced orientation |
| Remaining list has no consecutive integers | 4 | Ma–Lu [3] |
| Remaining list is contiguous | 4 | HM [2, Theorem 8] for the endmost pair of these intervals; direct Lovász partition in Section 2 for the others |
| Representative \(\{1,3,4\}\) | 2 | Family (A) with \(a=1,b=2\) |
| Representative \(\{2,3,5\}\) | 2 | Family (B) with \(a=1,b=2\) |
| Representative \(\{1,4,5\}\) | 2 | Family (C) with \(k=3,r=1\) |
| Representative \(\{1,2,4\}\) | 2 | Bridge and parity-orientation proof in Section 4 |

For example, the reflected latter list is \(\{3,5,6\}\). The four nontrivial representative pairs in the last four rows are exactly the interior cases not already handled by the first four rows. The finite classification is also checked explicitly by the attached Python program. The count 56 is a count of proved list cases, not a count of new individual results. Applying the arguments to all rows completes Theorem 1.

## 6. Illustrative exact checks and scope

The proof is independent of finite enumeration. The companion program, using only the Python standard library, checks the list-case classification, integer inequalities for bounded samples of the parameters of Theorem 2, and finite instances of the cut/parity calculation. The latter include small bridgeless blocks with the two types of small-degree exceptional vertex, and a block obtained by joining a \(K_8\) and a \(K_{10}\) minus a cycle by a two-edge switch; this has a two-edge cut, degree seven, and an odd edge count that necessitates the exceptional parity adjustment. The program checks the protected vertex properties in that example and the small-\(T\) estimates as well as all choices \(S=\varnothing\) there.

There are simple 7-regular graphs to which a proof assuming a perfect matching would not apply. For instance, start with a vertex \(v\) and seven disjoint copies of the following nine-vertex graph. From \(K_9\) delete the two edges of a length-two path with central vertex \(w\), and delete a matching of size three on the six vertices outside that path. The vertex \(w\) has degree six and every other vertex has degree seven. Join \(v\) to the seven corresponding vertices \(w\). The result is simple, 7-regular, and connected; removing \(v\) leaves seven odd-order components. A perfect matching would have to cover at least one vertex of every such odd component by an edge to \(v\), which is impossible. The bridge construction handles this and all other connected simple 7-regular graphs. This explicit example is not used to prove Theorem 1.

The result does not settle arbitrary vertex-dependent lists at degree seven, nor the common-list conjecture for all odd degrees. The three odd-degree families are separate structured list results; they do not extend Theorem 1 to all larger regular degrees. The proof of the protected vertex in Section 4 uses simplicity, particularly (9) and (12). We make no claim of Theorem 1 for multigraphs.

## References

[1] S. Akbari, M. Dalirrooyfard, K. Ehsani, K. Ozeki and R. Sherkati, "Orientations of graphs avoiding given lists on out-degrees", *Journal of Graph Theory* 93(4) (2020), 483–502. DOI [10.1002/jgt.22498](https://doi.org/10.1002/jgt.22498). First published online 2019. [Author version](https://tgt.ynu.ac.jp/ozeki/2016ADEOS.pdf), Section 5 Conjecture 1, Section 3 Theorem 9 and Lemma 10, Section 5 Theorem 16 and Theorem 20.

[2] O. Henderschedt and J. McDonald, "On orientations with forbidden out-degrees", *Discrete Applied Mathematics* 387 (2026), 116–123. DOI [10.1016/j.dam.2026.02.048](https://doi.org/10.1016/j.dam.2026.02.048). [arXiv:2406.05095v1](https://arxiv.org/abs/2406.05095v1), Conjecture 1, Theorems 2, 6, 7 and 8. The published introduction, unlike the earlier preprint's description, notes the intervening result for vertex-dependent lists on cliques. See also O. Henderschedt, [*Orientations with forbidden out-degree and total-coloring extensions*](https://auetd.auburn.edu/handle/10415/10482), Auburn University dissertation (2026).

[3] X. Ma and H. Lu, "A characterization on orientations of graphs avoiding given lists on out-degrees", [arXiv:2310.15650v1](https://arxiv.org/abs/2310.15650v1) (2023). The no-consecutive-forbidden-values result and the treatment of dense lists by parity traces.

[4] X. Ma and H. Lu, "A characterization on (g,f)-parity orientations", *Discrete Mathematics* 348(6) (2025), 114440. DOI [10.1016/j.disc.2025.114440](https://doi.org/10.1016/j.disc.2025.114440). The explicit statement used here is Theorem 2, printed page 2 of [arXiv:2404.04797v1](https://arxiv.org/pdf/2404.04797v1), whose title page orders the authors H. Lu and X. Ma.

[5] P. Bradshaw, Y. Chen, H. Ma, B. Mohar and H. Wu, "List-avoiding orientations", *Combinatorica* 44 (2024), 1091–1113. DOI [10.1007/s00493-024-00109-z](https://doi.org/10.1007/s00493-024-00109-z), [arXiv:2209.09107v2](https://arxiv.org/abs/2209.09107v2). In particular the improved general bounds and the complete-graph result using the Alon–Tarsi number of a complete graph minus a maximum matching.

[6] C. Deng and X. Zhu, "List-avoiding orientation of graphs and spanning Alon–Tarsi subdigraphs", [arXiv:2611.40501v1](https://arxiv.org/abs/2611.40501v1) (30 November 2026), Corollaries 4–5.

[7] Toolbloxindex, "Sharp list-avoiding orientations with at most five saturated odd vertices per component and for specified cuts, with a computer-assisted small-shore case", [public project description, pinned commit 1f43f2f56d7e04782698f1c5e02177b4b6489d57](https://github.com/Toolbloxindex/solved-problems/blob/1f43f2f56d7e04782698f1c5e02177b4b6489d57/research/list-avoiding-orientations-conj2/README.md), December 2026; cited as a prior public claim, not as an independently validated theorem.

[8] L. Lovász, "On decomposition of graphs", *Studia Scientiarum Mathematicarum Hungarica* 1 (1966), 237–238. The standard maximum-degree partition lemma was also proved in Section 2 above for completeness.

[9] P. Hall, "On representatives of subsets", *Journal of the London Mathematical Society* s1-10 (1935), 26–30. DOI [10.1112/jlms/s1-10.37.26](https://doi.org/10.1112/jlms/s1-10.37.26).
