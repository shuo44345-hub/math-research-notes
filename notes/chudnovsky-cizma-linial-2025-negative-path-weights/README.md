# Negative edge weights can strictly induce a consistent path system that positive weights cannot

A seven-vertex counterexample to Open Problem 5.2 of Chudnovsky, Cizma and Linial, *Strictly Metrizable Graphs are Minor-Closed* [1].

Research note, 2 January 2027. This gives a negative answer to that problem, not a result on the forbidden-minor conjecture in the same paper. The topology of the example and the idea of summing four competing path inequalities are credited to [1, Proposition 4.1(2), Figure 12]; the new weight assignment reverses those four comparisons. This note is not externally peer reviewed or a claim of absolute priority.

## 1. The question and the answer

We use the definitions in [1, §§2, 4 and 5]. Graphs are finite, simple and undirected. A path system \(\mathcal P\) selects exactly one path between each pair of vertices, with a path and its reverse identified. Consistency requires the nonempty intersection of any two selected paths to be itself a selected path. Simple paths have no repeated vertices; the single-vertex path between a vertex and itself has weight zero. A real edge weight function simply induces \(\mathcal P\) if each selected path is the unique minimum-weight **simple** path between its endpoints.

Open Problem 5.2 of [1, p. 15] asks whether every such consistent system induced by real edge weights can also be induced by strictly positive edge weights. Nonnegative weights alone present no difficulty: strict inequalities for the finitely many simple-path comparisons are preserved by a sufficiently small perturbation to positive weights (already observed in [1, §4.1]). The original authors further observe that a nonpositive edge of a real realization must be persistent, namely it belongs to every selected rooted path tree. This does not exclude the case of negative edges.

**Counterexample.** There is a consistent path system on a connected graph with seven vertices and nine edges, uniquely induced among simple paths by integer weights with exactly one negative edge, such that in every real weight function simply inducing the same system that edge is strictly negative. In particular, neither positive weights nor nonnegative weights can simply induce the system.

## 2. The graph and its weights

Let the vertex set be
\[
 V=\{A,B,C,a,b,c,d\}.
\]
The edge set and the weight function \(w\) are exactly as follows (all edges are undirected, and no other edges are present).

| Edge | \(w\) |
|:---:|---:|
| \(BC\) | -3 |
| \(Ba\) | 5 |
| \(Bb\) | 7 |
| \(Cc\) | 8 |
| \(Cd\) | 9 |
| \(Aa\) | 4 |
| \(Ab\) | 6 |
| \(Ac\) | 7 |
| \(Ad\) | 8 |

Thus the underlying graph is obtained from the three hubs \(A,B,C\) by using two internally disjoint length-two paths joining \(A\) to \(B\), through \(a\) and \(b\), two joining \(A\) to \(C\), through \(c\) and \(d\), and the edge \(BC\). It is connected. This is exactly the topology used in [1, Figure 12] after renaming the vertices as
\[
 (A,B,C,a,b,c,d)=(1,3,4,2,6,5,7).
\]
We use different integer weights and a different induced system.

The following table specifies \(\mathcal P\) and gives an exhaustive comparison with all simple paths. A sequence of vertex names such as \(AaBC\) means the path visiting those vertices in that order. The right-hand column contains the entire multiset of simple-path weights for that unordered pair, sorted in increasing order, including multiplicities. The indicated selected path in the middle column has weight equal to the first entry in its row.

| Endpoints | Selected path | All simple-path weights |
|:---|:---|:---|
| \(AB\) | \(AaB\) | \(9,12,13,14\) |
| \(AC\) | \(AaBC\) | \(6,10,15,17\) |
| \(Aa\) | \(Aa\) | \(4,17,18,19\) |
| \(Ab\) | \(Ab\) | \(6,16,19,21\) |
| \(Ac\) | \(Ac\) | \(7,14,18,25\) |
| \(Ad\) | \(Ad\) | \(8,15,19,24\) |
| \(BC\) | \(BC\) | \(-3,24,26,28,30\) |
| \(Ba\) | \(Ba\) | \(5,16,17,18\) |
| \(Bb\) | \(Bb\) | \(7,15,18,20\) |
| \(Bc\) | \(BCc\) | \(5,16,20,21,34,38\) |
| \(Bd\) | \(BCd\) | \(6,17,20,21,33,37\) |
| \(Ca\) | \(CBa\) | \(2,14,19,21,33,35\) |
| \(Cb\) | \(CBb\) | \(4,12,21,23,31,33\) |
| \(Cc\) | \(Cc\) | \(8,13,17,24\) |
| \(Cd\) | \(Cd\) | \(9,14,18,23\) |
| \(ab\) | \(aAb\) | \(10,12,23,23,25,25\) |
| \(ac\) | \(aBCc\) | \(10,11,22,25,26,29,43\) |
| \(ad\) | \(aBCd\) | \(11,12,23,25,26,28,42\) |
| \(bc\) | \(bBCc\) | \(12,13,20,23,28,31,41\) |
| \(bd\) | \(bBCd\) | \(13,14,21,24,27,30,40\) |
| \(cd\) | \(cAd\) | \(15,17,22,22,26,26\) |

Here is a short way to reproduce the whole table without a shortest-path algorithm, which also proves that the comparisons include every simple path:

1. For a given ordered pair of distinct endpoints \(s,t\), select the first and last hubs visited. If an endpoint is a hub, it must be the corresponding hub. If it is one of the four other vertices, choose one of its two neighboring hubs; add the corresponding endpoint-edge weight. A path between distinct vertices always visits at least one hub, because the four nonhubs have no edges between themselves.
2. List every ordered sequence of distinct hubs from the first to the last hub. There are at most three hubs in a sequence; if the first and last are equal the only allowed sequence is that single hub.
3. For each consecutive pair of hubs \(A,B\), choose the internal vertex \(a\) or \(b\), excluding any endpoint of the prescribed path. Its link weight is respectively \(9\) or \(13\). For \(A,C\) choose \(c\) or \(d\), with the same exclusion, and link weight respectively \(15\) or \(17\). For \(B,C\) the link is the edge of weight \(-3\). Add all link weights and the endpoint weights from step 1. Retain every cost with its multiplicity; a link with no admissible choice gives no path.

Every output is a simple path. Distinct hubs cannot repeat, and internal nonhubs on different links are distinct because they belong to different unordered hub pairs. Endpoints are excluded from the internal choices. Conversely, the nonhubs have degree two, so every internal nonhub of a simple path must join two consecutive distinct hubs. Every simple path therefore gives exactly one of the choices above (for fixed orientation), with no omission or duplication. This proves the exhaustiveness of the table.

For example, between \(a\) and \(c\), choose the endpoint hubs from \(\{A,B\}\) and \(\{A,C\}\), and exclude \(a,c\) as internal vertices. The admissible internal \(AB\)-link has weight \(13\) through \(b\); the \(AC\)-link has weight \(17\) through \(d\); the \(BC\)-link has weight \(-3\). The four first/last hub choices \((A,A),(A,C),(B,A),(B,C)\) give respectively the multisets
\[
 \{11\},\quad \{22,29\},\quad \{25,26\},\quad \{10,43\}.
\]
For instance the two routes with first and last hubs \(B,C\) use either the edge \(BC\) (cost \(5-3+8=10\)) or the links through \(b,d\) (cost \(5+13+17+8=43\)). This gives the row for \(ac\) after sorting. All other rows use the same three-step rule.

There are 21 unordered pairs of distinct vertices, and summing the lengths of the rows gives 109 simple paths. The first entry in every row occurs exactly once and each listed selected path attains it by direct addition of its edge weights. The smallest gap between the first and second entries over the whole table is 1. Hence the real integer weight assignment simply induces \(\mathcal P\).

## 3. The system is consistent

Uniqueness of shortest simple paths under signed weights does not, in general, imply consistency. Accordingly we check consistency directly.

Every edge of the graph is selected between its endpoints. The selected paths with three edges are precisely
\[
 AaBC,\quad aBCc,\quad aBCd,\quad bBCc,\quad bBCd
\]
up to reversal. Their two-edge subpaths occur in the selected-path column of the table, in the given direction or its reverse: these are \(AaB\), \(aBC\), \(bBC\), \(BCc\), \(BCd\). All selected paths of two edges have their single-edge subpaths selected, as do the three-edge paths. There are no selected paths of greater length. Consequently every subpath of every selected path is itself the selected path between its endpoints.

To verify the intersection-closed definition, let two selected paths have two or more common vertices; take the first and last common vertices along the first path. Both paths must contain the same subpath between them by the subpath property and uniqueness of the selected path for those endpoints. All common vertices lie on that subpath of the first path, and the other path cannot repeat vertices. Thus the full intersection is that common selected subpath. A single common vertex gives a trivial selected path. This proves consistency.

Also, the edge \(BC\) is persistent: for \(x=A,a,b\) the route to \(C\) is the route to \(B\) followed by \(BC\), and for \(x=c,d\) the route to \(B\) is the route to \(C\) followed by \(CB\). The cases \(x=B,C\) are immediate. This agrees with the necessary condition observed in [1, §5] for a nonpositive edge of a real simple-path realization.

## 4. No nonnegative realization is possible

Suppose \(u:E\to\mathbb R\) simply induces the same path system. For an edge \(xy\), write \(u_{xy}=u(xy)=u_{yx}\). It must preserve the following four strict comparisons against the indicated alternative simple paths:

| Pair | Selected path | Alternative path |
|:---|:---|:---|
| \(ab\) | \(aAb\) | \(aBb\) |
| \(cd\) | \(cAd\) | \(cCd\) |
| \(ac\) | \(aBCc\) | \(aAc\) |
| \(bd\) | \(bBCd\) | \(bAd\) |

In symbols,
\[
 \begin{aligned}
 u_{Aa}+u_{Ab}&<u_{Ba}+u_{Bb},\\
 u_{Ac}+u_{Ad}&<u_{Cc}+u_{Cd},\\
 u_{Ba}+u_{BC}+u_{Cc}&<u_{Aa}+u_{Ac},\\
 u_{Bb}+u_{BC}+u_{Cd}&<u_{Ab}+u_{Ad}.
 \end{aligned}
\]
Adding them cancels every weight except the two occurrences of \(u_{BC}\) on the left. It yields
\[
 2u_{BC}<0.
\]
In particular no weight function taking only nonnegative (and thus no one taking strictly positive) edge weights can simply induce \(\mathcal P\). Combined with §§2–3, this proves the claimed negative answer to Open Problem 5.2.

## 5. Relation to the original example and scope

The construction deliberately starts with the original authors' example for a different assertion, [1, Proposition 4.1(2) and Figure 12, p. 13]. There the authors exhibit a persistent edge \(34\) that must be *positive* in a realization of their chosen system. Under our renaming, their four path comparisons assert that \(aAc\) beats \(aBCc\), \(aBb\) beats \(aAb\), \(cCd\) beats \(cAd\), and \(bAd\) beats \(bBCd\). The resulting strict inequalities add to \(0<2u_{BC}\), with their example using positive edge weights. Here the directions of all four comparisons are reversed, and it is essential to check that the entire resulting system is actually induced by real weights and is consistent. That is the content of §§2–3. The graph topology and the four-comparison pattern are therefore explicitly old; we give the opposite-sign realization and obstruction, answering the separate question posed by the same authors in §5.

The distinction from the walk-based formulation of unique shortest-path realizability in Bodwin [2, v2 Definition 5.2.1; v3 Definition 1.2, Fact 2.1 and Lemma 3.7] matters: comparing to all walks in an undirected graph immediately excludes negative edges because of backtracking. We compare only to simple paths as requested in [1]. We do not address the characterization of all strictly metrizable graphs (Conjecture 5.1 of [1]), graph recognition with ties allowed, or minimality of the seven-vertex example. Recent results [3,4] concern graph-class characterization and recognition, not this signed-to-positive unique simple-path question.

A bounded priority check of the original and current literature, recent public title/abstract listings, and a targeted public repository search did not locate an earlier statement of this negative answer. One repository result concerned weak neighborly graph metrizability (ties permitted), a different question. This check is not a claim of absolute priority.

## 6. Reproducibility

The proof is the explicit table with its small exhaustive hub rule, consistency verification, and the four-inequality cancellation. For independent computational verification, the accompanying Python program enumerates the 109 paths by *permutations of the intermediate vertices* and tests the table, all pairwise intersections, and the formal coefficient cancellation, using only integers and the standard library. It does not rely on numerical shortest-path or optimization routines.

~~~sh
python3 -I -B verify.py
~~~

The exact stdout is in verification.txt.

## References

[1] M. Chudnovsky, D. Cizma and N. Linial, *Strictly Metrizable Graphs are Minor-Closed*, [arXiv:2501.08277v2](https://arxiv.org/abs/2501.08277v2), 23 January 2025, §2, §4.1 Proposition 4.1(2) and Figure 12 (p. 13), §5 Open Problem 5.2 (p. 15).

[2] G. Bodwin, *On the Structure of Unique Shortest Paths in Graphs*, SODA 2019, 2071–2089; [arXiv:1804.09745v2](https://arxiv.org/abs/1804.09745v2), Definition 2.1.1, Fact 2.2.3, §5.2, in particular Definition 5.2.1; updated [arXiv:1804.09745v3](https://arxiv.org/abs/1804.09745v3), August 2026, Definition 1.2, Fact 2.1 and Lemma 3.7 explicitly retain the cycle condition (walk comparisons).

[3] G. Wang, *A complete classification of metrizable and strictly metrizable theta graphs*, [arXiv:2606.16357v2](https://arxiv.org/abs/2606.16357v2), graph-class result.

[4] Z. Liu, W. Zhang and X. Li, *Structural Characterization and Recognition of Metrizable Graphs*, [arXiv:2612.08585v1](https://arxiv.org/abs/2612.08585v1), graph recognition for the definition allowing ties.
