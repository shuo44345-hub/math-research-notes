---
title: "Twelve and thirteen colors for long subdivisions in the facial edge-coloring conjecture"
date: "2 January 2027"
---

# 1. Statement and scope

In the Facial Edge-Coloring Conjecture of Lužar, Mockovčiaková, Soták, Škrekovski and Šugerek [1, Conjecture 2], the edges of a plane graph are to be colored with at most $3\ell+1$ colors so that distinct edges at facial distance at most $\ell$ have different colors. We settle the first unresolved parameter $\ell=4$ on a class with arbitrarily long subdivisions, give a stronger bound on its uniform length-three members, and give a separate consequence for bases that have a three-color edge-cyclic coloring.

All graphs in this note are finite plane graphs, allowed to have loops and parallel edges. A facial boundary walk is cyclic, with an occurrence of an edge for each side of that edge incident with the face. A bridge has two occurrences on the same facial walk. An edge-coloring is an $\ell$-facial edge-coloring ($\ell$-FEC) if distinct edges having occurrences separated by at most $\ell$ positions in at least one cyclic facial boundary walk have different colors. Distances here refer to the positions along the facial walk, not distances in the abstract line graph over all paths. This is the original boundary-walk formulation of [1]. In particular, the color of a single edge need not differ from itself at another occurrence, and the coloring is not necessarily a proper edge-coloring at vertices of degree greater than three. The least number of colors is written $\chi'_{\ell\mathrm{-f}}(G)$.

Let $R$ be a plane graph (the base), and replace each of its edges $e$ by a sequence of $t_e$ edges in its given embedding, with $t_e-1$ new internal degree-two vertices disjoint from all other replacements. For a loop this is a cycle attached at its two distinguished incidences with its original vertex; its two ends are considered distinct incidences even though the vertex is the same. We call the replacement of $e$ its thread. The construction also permits bases already having degree-two vertices; there is no assertion that $R$ is necessarily the graph obtained by suppressing *all* degree-two vertices.

**Theorem.** Let $R$ be any connected plane pseudograph (loops, parallel edges and bridges allowed).

1. If $G$ is obtained by replacing **every** base edge by a thread of exactly three edges, then $\chi'_{4\mathrm{-f}}(G)\le12$.
2. If instead the lengths of the replacement threads are independently chosen integers $t_e\ge3$, then $\chi'_{4\mathrm{-f}}(G)\le13$.

In particular, the second assertion proves the conjectured four-facial edge-coloring bound on this complete long-subdivision domain. There is no maximum face-size, degree, edge-connectivity or upper thread-length restriction. The first assertion improves the conjectured general bound by one in the uniform case. There is also a separate arbitrary-subdivision corollary for three-color edge-cyclic bases (Section 5). The theorem applies to disconnected graphs when each nontrivial component has such a base representation, since the same palette can be used on different components. The empty-edge graph is trivial.

## Relation to previous results

The original conjecture [1, printed p. 194] concerns all plane graphs, and the initial paper already proves the $\ell=2$ case (the $\ell=1$ case follows from the Four Color Theorem). The $\ell=3$ case is solved by Horňák, Lužar and Štorgel [2, Theorem 1]; these are old. For $\ell=4$ a general bound of 15 follows from the 4-facial vertex-coloring bound of Kráľ, Madaras and Škrekovski [3] and the usual medial-graph reduction in [1]. The number 13 is the tight general conjectured value, with a tight example given in [1]. We do not claim a new bound for general graphs, nor the optimal maximum within our restricted families.

Jendroľ and Onderko [4, Theorems 1 and 2] prove the conjectured bound for graphs with 3-edge-connected reduction and longest thread length at most $(3\ell+1)/10$, or with maximum face degree at most $2\ell+1$, respectively. Thus for $\ell=4$ their first result covers length-one threads under that restriction, and the second covers maximum face degree at most nine. Their concluding remarks also already give the elementary long-thread contraction reduction to maximum length at most $\ell$ in a minimal counterexample, and consider the parameterized thread-length problem. We explicitly use and credit this contraction reduction, with boundary-walk multiplicities checked below.

Our two assertions address the opposite regime, in which all designated threads have length at least three, including mixtures of lengths three and four and any larger lengths. For example, take a wheel with rim of length $m\ge4$ in its standard plane embedding and subdivide every edge into three edges. The base has no degree-two vertex, the resulting maximum thread length is three, and its outer face degree is $3m>9$. This is an unbounded family outside both hypotheses of [4]. The same observation applies to mixed lengths at least three. Moreover, the uniform length-three assertion gives the stronger upper bound of 12 on all such examples, not a new tightness claim.

The proof uses the classical Four Color Theorem through the medial graph, Brooks' theorem, and elementary degree-list coloring (in particular the classical degree-choosability criterion of Borodin and Erdős–Rubin–Taylor, also used in [1, Theorem 3]). We give the specific list-extension argument directly so its use is transparent.

A bounded targeted priority search found no exact same-scope earlier result in the original and subsequent academic literature or recent public mathematical-result title/abstract records. The sole initial normal code-repository search for facial edge-coloring and conjecture returned 30 excerpts; we read the three relevant contextual files at their returned fixed commits (a November 2026 open-problem catalogue and two entries on Grünbaum coloring, which concerns a different surface-triangulation problem). The catalogue's Lužar references concern unrelated induced-forest and linear-arboricity questions. The search is not exhaustive and does not establish absolute priority. This is an internally independently checked research note, not external peer review. **The general four-facial edge-coloring conjecture is not solved here.**

# 2. Facial occurrences and two simple general observations

We use the following precise convention for occurrences. An undirected base edge has two directed traversals, or darts, opposite to one another, also when it is a loop. The boundary walks of a connected plane graph can be oriented consistently (with the incident face on a fixed side of the walk). The oriented facial walks partition its darts. In particular a nonbridge has two distinct incident faces and occurs once in each; a bridge occurs twice in one face, once in each direction. These statements follow, for example, from the usual rotation-system description of a plane embedding.

When traversing a thread of length $t$ in one direction, its edges appear in order on that facial walk, and the opposite dart traverses them in reverse order. Subdivision replaces each base-edge occurrence by such a block; hence the facial walks of the subdivision are exactly these expanded base walks. All the arguments below count actual occurrences in these cyclic walks, even when a face repeats a vertex or an edge. We do not need a face to be a simple cycle.

The base admits a 1-FEC with at most four colors: place a vertex at the midpoint of each base edge and join midpoints at successive face corners to obtain the plane medial multigraph. Suppress parallel edges and remove loops in this medial graph, keeping adjacencies of distinct edges at face corners. This is a simple plane graph, so the Four Color Theorem [7] gives the required coloring of the base. In what follows, write $\gamma(e)\in\{1,2,3,4\}$ for any such coloring.

## 2.1. How conflicts cross threads of length at least three

Suppose all thread lengths are at least three. Consider distinct base edges $e,f$, and any occurrences of their replacement edges at facial gap at most four in an expanded walk. Choose the direction along the walk witnessing this gap. If positions $i,j\ge1$ of the edges of $e,f$ are measured inward from the respective thread ends contacted by this part of the walk, and the intervening full thread occurrences have lengths $a_1,\ldots,a_s$, the gap in positions is
$$
i+j-1+\sum_{r=1}^s a_r.
\tag{1}
$$
Consequently:

- If there is no intervening thread, the base occurrences are consecutive. Their colors $\gamma(e),\gamma(f)$ are different.
- If there is exactly one intervening thread, a conflict at gap at most four requires its length to be three and $i=j=1$. Only the endpoint edges closest to that intervening thread conflict.
- Two or more intervening threads are impossible for gap at most four.

These are assertions about occurrences. They hold when the same base edge appears elsewhere in the walk and when the walk passes the repeated incidence of a bridge. If the two distinct edges belong to the same thread, we impose the required distinctness directly when its length is at most four; for longer threads we will restore edges one at a time.

## 2.2. Maximum conflict degree and long-thread restoration

Let the 4-conflict graph of a plane graph have the graph's edges as its vertices, two distinct vertices adjacent exactly when their edges are within facial distance four. A given edge has two oriented facial occurrences. At each occurrence there are four forward and four backward offsets, for a total of sixteen slots, labeled by occurrence, direction and offset. Every conflicting edge appears in at least one such slot. On a short facial walk the same occurrence can appear at more than one offset; on a walk with repeated edges distinct occurrences can name the same edge. Both forms of repetition only lower the number of distinct conflicting edges. A slot that names the edge itself also does not contribute a conflicting edge.

In particular, for a thread of length four every edge has the other three edges of that thread in its slots on **each** of its two facial occurrences, so three independent duplicate counts yield conflict degree at most
$$16-3=13.$$
For a thread of length at least five, any edge of the thread has at least four other distinct edges of the thread within distance four in that thread: there are $t-1\ge4$ other edges, and the sum of counts of the edges up to four positions on either side is at least four. The same four distinct edges appear on each side of the given edge. Thus its conflict degree is at most $16-4=12$.

We will use the following restoration rule (the contraction principle in [4, Section 3], with occurrence counting). Shorten a thread of length at least five by contracting one of its internal edges, never deleting an original vertex of the base. It is a nonloop edge in the subdivided graph, even for a loop-thread, and is incident to internal degree-two vertices if an edge strictly inside the thread is chosen. The two oriented occurrences of that thread in the expanded facial walks simply shorten by one; all other occurrences keep their cyclic order. Thus every conflict between retained edges before contraction is still a conflict afterward. A 13-coloring of the shortened graph gives a proper partial 4-FEC of the original graph. The single restored edge has conflict degree at most 12 by the preceding bound, so one of the 13 colors is available. This provides 13-color restoration repeatedly, down from arbitrary lengths to a coloring problem with every length at most four and back up. No bridge or loop deletion in the base is required.

# 3. Uniform three-edge threads: twelve colors

Allocate a separate palette of three shades to each of the four base colors from $\gamma$. Different palettes are disjoint, so there are twelve available colors. Each replacement thread of length three will use its own base palette, with its two endpoint edges in different shades and its middle edge in the remaining third shade.

To select the endpoint shades, for each base color define an auxiliary graph $P$ with two vertices per base edge of that color, representing its two endpoint incidences. We refer to these vertices as ports, and the two ports of a single base edge are joined by an edge of $P$. Thus these edges constitute a matching that covers all ports. For distinct base edges $e,f$ of the color under consideration, add a port edge for each consecutive triple of base occurrences
$$ e,\ g,\ f $$
on a facial walk: join the terminal port of the displayed occurrence of $e$ to the initial port of the occurrence of $f$. This is exactly the endpoint conflict through a length-three intervening thread from (1). Multiple realizations of a port edge give just one adjacency; there are no loops in $P$ because the extra edges are added only for distinct base edges.

Every port has at most two possible cross-thread neighbors in $P$, one outward direction at that endpoint for each of the two occurrences of its base edge in the facial walks. More explicitly, in one oriented occurrence the port appears at the initial endpoint and the preceding two positions determine the possible cross neighbor; in the reverse occurrence it appears at the terminal endpoint and the following two positions determine the possible cross neighbor. Thus $P$ is a simple graph of maximum degree at most three, counting the matching edge to the other port of the same base edge.

We prove that $P$ contains no $K_4$. This is the part that needs care for general plane pseudographs.

## 3.1. Excluding a port $K_4$

Suppose there were a clique on four ports in $P$. Because the maximum degree is three, all their neighbors belong to this clique. In particular their own matched partner ports belong to the clique. The four ports therefore comprise the two ports of each of two distinct base edges $e,f$ having the same base color. Each port of $e$ would need both ports of $f$ as cross neighbors, and conversely. There are only two outward directions available at each port, so both directions have to give one of the cross links to $f$.

Equivalently, in each of the two oriented occurrences of $e$ on base facial boundary walks, the entries two positions before and two positions after that occurrence must both name $f$. The same requirement holds with $e,f$ interchanged. We use this exact occurrence requirement, which is stronger than simply saying that $e$ and $f$ are cofacial.

First suppose $e$ is a nonbridge. Its two occurrences lie on distinct faces. Then $f$ must occur in both those faces, so $f$ too is a nonbridge and occurs only once in each of them. On either of these two faces the positions two before and two after $e$ must name the single occurrence of $f$. Thus the face length divides four. They are distinct edges, not facially consecutive (since $\gamma(e)=\gamma(f)$), so each such face is a walk of length four with $e,f$ at opposite positions.

Write one of the oriented face walks with darts of $e$ and $f$ in the order
$$
e:\ u\longrightarrow v,\qquad g,\qquad
f:\ x\longrightarrow y,\qquad h.
$$
This notation names endpoint incidences, so identities of the underlying vertices, including loops, do not change it. The cross links supplied by the two directions on this face connect the terminal port $v$ of $e$ with the initial port $x$ of $f$, and the initial port $u$ of $e$ with the terminal port $y$ of $f$. On the other face the occurrences of both $e$ and $f$ have opposite orientation (the two darts of each nonbridge). They again lie opposite, so the very same two port pairs are obtained. There are only two distinct cross links, not the four required for $K_4$.

Now suppose $e$ is a bridge. Its two occurrences lie in a single cyclic face walk $F$. If $f$ were a nonbridge, it would occur only once in $F$, and the requirement that the two positions at offsets $\pm2$ from **each** occurrence of $e$ equal that unique occurrence of $f$ would force the length of $F$ to divide four. Since $F$ has at least the two occurrences of $e$ plus the occurrence of $f$, it would have length four. A single position in a cyclic length-four walk has a unique opposite position, so both occurrences of $e$ could not be opposite the single occurrence of $f$. Therefore $f$ is also a bridge.

The cyclic walk $F$ now has two occurrences of $e$ and two of $f$. Let its length be $L\ge4$. For $L=4$, the walk is entirely occupied by these two distinct edges, which necessarily are consecutive somewhere, contrary to their same base color. For $L>4$, write the positions of $e$ as $i\ne j$ modulo $L$. Each of the two sets
$$
\{i-2,i+2\},\qquad \{j-2,j+2\}
$$
has two distinct positions, and each must be the same pair of positions of $f$. Since $i\ne j$ and $L>4$, the correspondence must be swapped. It follows that $j\equiv i+4\equiv i-4\pmod L$ and hence that $L=8$. In particular $i,j$ are opposite positions and the two occurrences of $f$ are at $i-2,i+2$. They strictly interleave the two occurrences of $e$ around the walk.

This is impossible for two distinct bridges. Since $R-e$ has two connected components, the part of a facial walk between traversal of $e$ in one direction and its reverse stays wholly in the component that it entered; the other part stays in the other component. No edge other than $e$ can switch between these components. Both occurrences of the different edge $f$ therefore lie in the same part of the walk, not in different parts. This contradicts interleaving. We have treated all possibilities, so $P$ has no $K_4$.

## 3.2. Completing the twelve-color construction

Brooks' theorem [5] implies that each component of a finite simple graph of maximum degree at most three with no $K_4$ is 3-colorable (components of maximum degree below three also have such a coloring by greediness). Apply it to each port graph $P$, and interpret the three port colors as the three shades of the corresponding palette.

Give the endpoint edges of each length-three thread the shades of its two ports. These shades differ by the matching edge in $P$. Give its middle edge the remaining shade, so all three distinct edges have distinct colors. By (1), any conflicting edges in different threads either belong to consecutive base edges, and hence different palettes, or are endpoint edges linked by one of the added port constraints, and hence have different shades if in the same palette. There are no other conflicts to check. A different occurrence of the very same edge does not impose a new constraint. This proves the 12-color assertion for all bases covered by the theorem.

# 4. Mixed long lengths: thirteen colors

By Section 2.2, it is enough to consider lengths $t_e\in\{3,4\}$, since arbitrary greater lengths can be restored afterward with thirteen colors. Retain the four base colors $\gamma$ and their four disjoint palettes of three shades. Let the thirteenth color be a common extra color $\ast$.

Temporarily regard all the threads of length four as having length three and apply the uniform construction of Section 3 on the same base with the same base colors. Keep the colors only on those threads whose actual length is three, leaving all actual length-four threads uncolored. This is a valid partial 4-FEC of the actual graph: lengthening a thread in an expanded facial walk cannot create new conflicts between edges of the other (retained length-three) threads. Their cyclic order and their positions within their own occurrences are unchanged.

Let $H$ be the graph induced in the actual 4-conflict graph by the uncolored edges (all length-four threads). On each $u\in V(H)$, let $L(u)$ be the list of colors among the thirteen that are not used by any already colored conflicting edge. By the conflict-degree bound of Section 2.2 for a length-four thread,
$$
|L(u)|\ge13-(\deg_{\mathrm{conf}}(u)-\deg_H(u))\ge\deg_H(u).
\tag{2}
$$
Here $\deg_{\mathrm{conf}}(u)$ is the degree in the full actual 4-conflict graph. Every thread of length four is a clique of order four in $H$ (the four edges are pairwise within distance three).

We will show that every nonempty connected component of $H$ either contains an induced diamond (a $K_4$ minus one edge) or contains a vertex $u$ where (2) is strict. Either property allows the component to be colored from these lists. Indeed, the classical degree-choosability characterization (Borodin and Erdős–Rubin–Taylor, [6, p. 142]; also [1, Theorem 3]) gives that any connected graph which is not a Gallai tree, meaning that not every block is a clique or odd cycle, is colorable from lists of sizes at least its degrees. An induced diamond ensures this condition: its four vertices lie in the same 2-connected block, which is neither a clique nor an odd cycle. If one vertex has a strictly larger list than its degree, greedy coloring away from it in decreasing distance order and then coloring it last works.

For completeness, only the following elementary diamond case of the degree-choosability theorem is actually necessary. Given an induced diamond in a connected graph and lists of sizes at least degrees, greedily color the vertices outside the diamond in nonincreasing order of their distance to it; each such vertex has an uncolored neighbor on a shortest path to the diamond. On the diamond the remaining lists have size at least its internal degrees (two at the nonadjacent ends and three at each of the adjacent centers). If the two end lists intersect, give both ends a common color; the centers can each retain at least two colors and receive different colors. If the end lists are disjoint, choose their two colors. The two centers each retain at least one color. The only way they cannot be colored differently is if both are left with the same singleton, so both original center lists were the same three-element set containing both end colors. In this case the union of the two disjoint end lists has at least four elements, so one may instead choose one end color outside that common center list, leaving at least two colors for each center. Thus the diamond always has the required degree-list coloring. This proves the local assertion directly (the general list theorem is classical prior work).

## 4.1. A component containing consecutive length-four threads

Suppose a connected component of $H$ contains the two length-four threads of distinct base edges $e,f$ that appear consecutively somewhere on a base facial walk. We count the contacts of $e$ with $f$: for each of the two oriented occurrences of $e$, inspect its immediate predecessor and immediate successor along its facial walk. A contact is one of these four labeled choices whose neighboring base occurrence names $f$. At least one exists. They are counted by occurrence and direction, not by graph vertex: even two contacts at the same vertex may be different, and two contacts to the very same edge occurrence from opposite directions on a short walk are different choices.

There are two cases.

**Exactly one contact.** From that contact index the four edges of each thread inward, as $e_1,e_2,e_3,e_4$ and $f_1,f_2,f_3,f_4$. The conflict across this consecutive occurrence is
$$
e_i\sim f_j\quad\text{if }i+j-1\le4.
$$
On the four vertices $e_1,e_2,f_1,f_4$ we have the matching internal clique edges $e_1e_2,f_1f_4$ and the three cross edges $e_1f_1,e_1f_4,e_2f_1$. The missing pair $e_2,f_4$ is at gap five through the unique contact. There is no other consecutive contact, and a route across one or more full intervening threads cannot give a conflict of gap at most four with the interior edge $e_2$: formula (1) requires both edges to be endpoint edges when there is a full intervening thread. This remains true for repeated occurrences, since every witnessing walk has either a consecutive contact or a full intervening thread. Thus the missing pair is genuinely nonadjacent, so these four vertices induce a diamond in the component.

**At least two contacts.** Choose two distinct contacts incident to $e$ and let $u$ be the interior edge of its thread that is nearer the endpoint incidence of the first chosen contact. In a length-four thread this means position two from that incidence, hence position three from the other. For the first contact, the four offsets from $u$ in the indicated direction along the corresponding facial occurrence include the first three edges of the thread of $f$ from that contact (the gaps are two, three and four). For the second contact, the relevant offsets include at least the first two edges of $f$ (the gaps are three and four if the contact is at the farther end, and two, three and four otherwise).

Since these are two distinct occurrence/direction contacts, the two collections of offsets are disjoint subsets of the **labeled** sixteen slots around the two occurrences of $u$. They could name the same graph edge and could even name the same position of a short walk, but this does not identify the labeled slots. At least five slots therefore name edges of the single length-four thread of $f$, containing only four distinct graph edges. At least one additional duplication occurs among these slots. It is disjoint from the three duplications of the other edges of $e$ established in Section 2.2, since $f\ne e$. Consequently the number of distinct conflicting edges of $u$ is at most
$$
16-3-1=12.
$$
Inequality (2) is now strict at $u$.

This proves the desired property for such a component, including when one or both threads have base loops or bridges. The count does not presuppose distinct faces.

## 4.2. A component with no consecutive pair of distinct length-four threads

If no such consecutive pair belongs to the component, choose any length-four thread in it. All four of its edges belong to the component, since they form a clique. Choose an interior edge $u$. No edge of another length-four thread can conflict with $u$: either the base edges would be consecutive (and the two threads would then belong to the same component, contrary to the assumption), or formula (1) would make a conflict with an interior edge impossible. Therefore $\deg_H(u)=3$.

Every already colored edge conflicting with $u$ belongs to a length-three thread whose base edge is consecutive to the base edge of $u$, again by (1). All these base edges have base colors different from $\gamma(e)$, where $e$ is the base edge of the chosen length-four thread, so their shades are in different palettes. Thus all three shades of $u$'s own base palette are in $L(u)$, as is the common extra color $\ast$ (unused on length-three threads). Hence $|L(u)|\ge4>3=\deg_H(u)$.

All components of $H$ have now been shown colorable from $L$, finishing the capped 13-coloring. When $H$ is empty the partial uniform construction already colors the graph. Restoring longer threads by Section 2.2 completes the proof of the theorem for arbitrary independent lengths $t_e\ge3$.

# 5. A separate arbitrary-subdivision corollary

A base graph has an edge-cyclic coloring with at most three colors if every two distinct edges occurring on the same facial boundary walk have different colors. This is stronger than a 1-FEC, since it requires all the distinct edges incident with the face to have different colors regardless of their distance along its walk.

**Corollary.** If a connected plane pseudograph $R$ has an edge-cyclic coloring with at most three colors, every graph obtained by independently replacing its edges by threads of any lengths $t_e\ge1$ has a 4-FEC with at most thirteen colors. If all these lengths are at most four, twelve suffice.

**Proof.** Use disjoint palettes of four shades for each of the three base colors. For lengths at most four, choose distinct shades within each thread. In the expanded face walks, any conflicting edges from distinct threads belong to distinct base edges occurring on the same base face, hence have different palettes. Any conflicting distinct edges in the same thread have different shades as well, independently of repeat occurrences. This gives twelve colors. For greater lengths, shorten threads to length four and restore as in Section 2.2, using the extra thirteenth color when needed. This argument covers loops and bridges without requiring the base to be bridgeless. $\square$

This corollary applies, for example, to every subdivision of a simple plane triangulation. To see the premise directly, use the Four Color Theorem to assign vertices distinct colors on adjacent vertices, with the four colors represented by the elements of $\mathbb F_2^2$. Give each base edge the nonzero sum of the colors at its two endpoints. On a facial triangle its three vertices have distinct colors, so the three pairwise sums are distinct nonzero elements of $\mathbb F_2^2$. Thus this is an edge-cyclic three-coloring of the triangulation. Equivalently, this is the usual Tait-coloring consequence of the Four Color Theorem; we do not claim it as new.

For instance, a bipyramid over any rim cycle of length $m\ge4$ is a simple plane triangulation with no degree-two vertices (one apex lies on each side of the rim). On a triangular face replace its three edges by threads of lengths four, four and two, respectively, and replace every other edge independently by any positive length. The resulting graph has a face of length ten and a thread of length at least four in its fully suppressed reduction, and includes a length-two thread. Thus it is outside the earlier two hypotheses of [4] for $\ell=4$ and outside our all-lengths-at-least-three theorem. Such base graphs have unbounded size. The corollary proves 13 throughout this family, or 12 when the other lengths are at most four.

# 6. Exact finite regression checks

Run the accompanying standalone Python 3 program:

~~~
python3 -B verify.py
~~~

The proof of the infinite-domain theorem is the mathematical argument above, not an enumeration. The verifier is a reproducible finite regression of its occurrence-counting and coloring constructions, using only the Python standard library and exact integers.

For base sizes of one through four edges, assemble oriented combinatorial maps from permutations of the $2m$ darts: the fixed reversal $d\mapsto d\mathbin{\mathrm{xor}}1$ pairs the opposite darts of each undirected edge, and the rotation permutation $\sigma$ encodes cyclic vertex orders. The orbits of $\sigma$ give the vertices and the orbits of $\sigma$ composed with dart reversal give the oriented facial walks (a consistent choice of direction). For connected maps, the Euler characteristic condition $v-m+f=2$ selects genus zero. A deterministic relabeling from each possible root dart by traversing the rotation and its paired darts gives a canonical representative for the finite tests. The program iterates the resulting representative maps and all their admissible base 1-FEC palettes with at most four colors up to color relabeling. These cases include loops, parallel edges, bridges and repeated facial boundaries.

The checks construct the port graphs directly from the base face walks and verify maximum degree three, absence of a port $K_4$, and actual 12-colorings in the uniform case. For each mixture of lengths three and four other than the uniform three case, the verifier constructs the full actual conflict graph by expanded facial cyclic positions, counts the sixteen labeled slots, tests the list sizes, and checks the component dichotomy (diamond, extra duplicate, or interior-palette surplus) from the proof. It also finds an actual list coloring by exact finite backtracking to test the resulting valid extension, and restores lengths individually, explicitly checking the degree bound and all retained/new coloring conflicts. For the edge-cyclic-three corollary it tests the base-face condition and independent lengths chosen from $\{1,2,4,6\}$, using the capped palette construction and restoration.

Actual deterministic totals are in verification.txt. These checks are intentionally small; they are not an exhaustive verification for arbitrary graph sizes and do not establish any of the previously open general cases by computation. They serve as independent exact regressions of the constructions.

# References

[1] B. Lužar, M. Mockovčiaková, R. Soták, R. Škrekovski and P. Šugerek, *ℓ-facial edge colorings of graphs*, Discrete Appl. Math. 181 (2015), 193–200. DOI [10.1016/j.dam.2014.10.009](https://doi.org/10.1016/j.dam.2014.10.009); [published article, full HTML](https://www.sciencedirect.com/science/article/pii/S0166218X14004260); [arXiv:1303.4346v1](https://arxiv.org/abs/1303.4346v1). Conjecture 2 (printed p. 194), Definition in the Introduction and generality (loops/parallel edges) in Section 1.1; Theorem 2 for two-facial edges; Theorem 3 for the standard list lemma.

[2] M. Horňák, B. Lužar and K. Štorgel, *3-facial edge-coloring of plane graphs*, Discrete Math. 346 (2023), 113312. DOI [10.1016/j.disc.2022.113312](https://doi.org/10.1016/j.disc.2022.113312); [publisher abstract and Theorem 1 in the introduction](https://www.sciencedirect.com/science/article/abs/pii/S0012365X22005180); [arXiv:2105.14856v3](https://arxiv.org/abs/2105.14856v3). The preceding resolved value $\ell=3$.

[3] D. Kráľ, T. Madaras and R. Škrekovski, *Cyclic, diagonal and facial colorings*, European J. Combin. 26 (2005), 473–490. DOI [10.1016/j.ejc.2004.01.016](https://doi.org/10.1016/j.ejc.2004.01.016); [author's institutional publication record](https://www.muni.cz/en/research/publications/1689752). The 15-color bound for four-facial vertices is explicitly stated in the abstract and cited in [1], with its application to edges by the medial graph.

[4] S. Jendroľ and A. Onderko, *A Note on the Facial Edge-Coloring Conjecture*, Graphs Combin. 41 (2025), Article 40. DOI [10.1007/s00373-025-02904-x](https://link.springer.com/article/10.1007/s00373-025-02904-x). Theorems 1 and 2; concluding remarks in Section 3 including the old contraction reduction for long threads and Questions 1 and 2. We use their long-thread idea directly.

[5] R. L. Brooks, *On colouring the nodes of a network*, Proc. Cambridge Philos. Soc. 37 (1941), 194–197. DOI [10.1017/S030500410002168X](https://doi.org/10.1017/S030500410002168X). For the statement also see [6, p. 144].

[6] P. Erdős, A. L. Rubin and H. Taylor, *Choosability in graphs*, Proc. West Coast Conference on Combinatorics, Graph Theory and Computing (1979), Congressus Numerantium 26 (1980), 125–157. [Archival author PDF](https://www.renyi.hu/~p_erdos/1980-07.pdf#page=19), printed p. 142 for the degree-choosability characterization. The corresponding independent result of O. V. Borodin, *Criterion of chromaticity of a degree prescription*, Abstracts of IV All-Union Conference on Theoretical Cybernetics (1977), 127–128, is cited in [1, reference 1]; we use the classical criterion and give the elementary local list argument directly.

[7] N. Robertson, D. Sanders, P. Seymour and R. Thomas, *The Four-Colour Theorem*, J. Combin. Theory Ser. B 70 (1997), 2–44. DOI [10.1006/jctb.1997.1750](https://doi.org/10.1006/jctb.1997.1750). The old Four Color Theorem proved by Appel and Haken supplies the two base-coloring facts used above; this reference gives the subsequent proof.

