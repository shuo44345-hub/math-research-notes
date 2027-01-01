---
title: "Eight colors suffice for ordinary 3-dynamic coloring of planar graphs"
date: "2 January 2027"
---

**Status.** An internally checked research note, not a refereed publication. The result proves the $r=3$ ordinary-coloring case of Song--Fan--Chen--Sun--Lai's 2014 Conjecture 3.1. It uses the Four-Colour Theorem and standard local planar graph operations. The accompanying finite tests illustrate the construction; the general proof does not depend on them.

# 1. Statement and context

All graphs in this note are finite, simple and undirected. For $v\in V(G)$, write $N_G(v)$ for the open neighborhood and $d_G(v)=|N_G(v)|$. A coloring $c$ is $r$-dynamic (also called $r$-hued) if it is proper and satisfies, for every vertex,

$$|c(N_G(v))|\geq \min\{r,d_G(v)\}.$$

Here $c(X)=\{c(x):x\in X\}$ is a set of distinct colors. Write $\chi_r(G)$ for the minimum number of colors in such a coloring. The original Conjecture 3.1 of Song, Fan, Chen, Sun and Lai [1, p. 52] gives the bound $r+5$ for all planar graphs when $3\leq r\leq 7$, in particular $\chi_3(G)\leq 8$. A recent result of Wei and Chen [2] proves the stronger *type* of coloring guarantee with a larger numerical bound: arbitrary lists of size nine suffice for the $r=3$ condition. Their Conjecture 1 restates the ordinary conjecture, and their Problem 2 concerns the optimum list bound. These are different questions.

**Theorem 1.** Every finite simple planar graph $G$ admits a proper 3-dynamic coloring using at most eight colors. Equivalently,

$$\chi_3(G)\leq 8.$$

Thus the entire ordinary $r=3$ case of [1, Conjecture 3.1] follows. No bound for arbitrary eight-element lists is asserted here. Nor do we assert that eight is the smallest possible universal bound, or settle the cases $r\geq 4$.

# 2. A locally maximal cut

**Lemma 2.** Every finite graph has a vertex partition $V(G)=A\sqcup B$ such that every vertex has at least as many neighbors in the other part as in its own part.

**Proof.** Start with any partition and, as long as a vertex has more neighbors in its own part than in the other, move it to the other part. Each move increases the number of crossing edges by a positive integer: if the vertex had $a$ neighbors in its original part and $b$ in the other, the increase is $a-b>0$. The cut size is bounded by $|E(G)|$, so this procedure terminates. At termination, writing $b(v)$ for the number of crossing neighbors, we have

$$2b(v)\geq d_G(v).$$

In particular $b(v)\geq\lceil d_G(v)/2\rceil$. A globally maximum cut would have the same local property, but global optimization is unnecessary. $\square$

Fix such a partition. For each vertex $v$, select any subset $T(v)$ of its crossing neighbors of cardinality $\min\{3,b(v)\}$. Choices are independent across vertices. We will make the colors on each $T(v)$ pairwise different, while also making the final coloring proper.

# 3. Two planar auxiliary graphs

The following local embedding fact is the only planar step beyond the Four-Colour Theorem.

**Lemma 3.** Let $G$ be a finite simple planar graph, with any partition $V(G)=S\sqcup U$. For every $u\in U$, let $T(u)$ be any set of at most three distinct neighbors of $u$ in $S$. On vertex set $S$, form the simple graph $F_S$ by retaining all edges of $G[S]$ and adding an edge between every two distinct vertices of each $T(u)$. Then $F_S$ is planar.

**Proof.** Choose a plane embedding of $G$ (equivalently, a sphere embedding). First delete every edge with both endpoints in $U$. For each $u\in U$, delete its spokes to $S$ except for those with ends in $T(u)$. All edges of $G[S]$ remain. The vertices in $U$ are now mutually nonadjacent, each with zero, one, two, or three incident spokes.

The zero- or one-spoke vertices can be deleted, since their chosen sets impose no edges. At a two-spoke vertex, replace the vertex inside a small disk by two ports joined by an edge, with one old spoke incident to each port. At a three-spoke vertex, replace it inside a disk by three ports joined by a triangle, again with one old spoke incident to each port and with the ports in the cyclic order of the three spokes. The triangle can be drawn inside the disk with no crossings. These disks are pairwise disjoint and meet only the retained spokes at their respective centers. Thus these operations can be done together without intersections with one another or with the retained edges of $G[S]$.

Finally contract every spoke joining a port to its endpoint in $S$. Planarity is preserved by edge contraction. The two-spoke replacement produces the edge between the two chosen neighbors; the three-spoke replacement produces all three edges on the three chosen neighbors. Since the neighbors at each center are distinct, these replacements do not produce loops. If two centers produce copies of the same edge, or a copy duplicates an original edge of $G[S]$, retain just one copy. This gives exactly $F_S$, and removing parallel copies preserves planarity. Isolated vertices in $S$ are kept. This is the standard degree-two suppression and degree-three star-to-triangle operation, expressed with ports so that simultaneous replacements and shared endpoints are explicit. $\square$

Apply Lemma 3 twice. In the first application, $S=A$, $U=B$, and the selected sets are $T(v)$ for vertices $v\in B$; call the result $F_A$. In the second, reverse $A$ and $B$ to obtain $F_B$. These are two *separate* planar graphs. There is no requirement that their new edges can all be drawn simultaneously on the original graph.

By the Four-Colour Theorem [3], each of $F_A,F_B$ has a proper coloring with at most four colors. Use disjoint palettes, say colors $1,2,3,4$ for $F_A$ and $5,6,7,8$ for $F_B$, and combine their colorings into a map $c$ on $V(G)$. Empty parts cause no difficulty.

Every original edge of $G$ within a part belongs to the corresponding auxiliary graph and hence has differently colored endpoints. Every crossing edge is proper because the palettes are disjoint. Furthermore, for all $v$, the vertices in $T(v)$ form a clique in the auxiliary graph on the *other* part, so their colors are pairwise distinct.

# 4. Verification at every degree

We have already proved properness. Fix $v$ and abbreviate $d=d_G(v)$ and $b=b(v)$. Its chosen crossing neighbors contribute $\min\{3,b\}$ distinct colors. If $d>b$, there is at least one neighbor in the same part as $v$, whose color is outside the palette of the crossing neighbors. Therefore

$$|c(N_G(v))|\geq \min\{3,b\}+\mathbf{1}_{d>b}.$$

We verify that this is at least $\min\{3,d\}$, using $2b\geq d$.

- If $d=0$, the required inequality is vacuous.
- If $d=1$, then $b=1$, so the one neighbor contributes a color.
- If $d=2$, then $b=2$ or $b=1$. In the first case the two chosen crossing neighbors receive different colors. In the second, the two neighbors are in different palettes.
- If $d\geq 3$ and $b\geq 3$, the three chosen crossing neighbors already suffice.
- If $d\geq 3$ and $b<3$, then $b=2$ and $d\in\{3,4\}$, since $d\leq 2b$. The two chosen crossing neighbors have different colors and there is a same-part neighbor supplying a third.

All possible degrees are covered. Consequently $c$ is a proper 3-dynamic coloring with at most eight colors, proving Theorem 1. $\square$

Notice that one locally maximal cut, not an independent-set partition, is used. Retaining the original edges inside each part in Lemma 3 is essential for properness. The disjoint choice of palettes is essential both for crossing edges and for the third neighborhood color when only two neighbors cross. This last point is why the argument does not prove the arbitrary-list analogue: arbitrary vertex lists need not supply two globally disjoint four-color palettes. Also, retaining four or more crossing spokes and completing all their neighbors to a clique would not enjoy the planar replacement property in Lemma 3. No such stronger reduction is used.

# 5. Prior results and precise limits

The universal result previously available from Loeb, Mahoney, Reiniger and Wise [4] was 3-dynamic 10-choosability (indeed their result includes the paintability version). Their planar examples requiring seven ordinary colors also give a universal lower bound of seven. Wei and Chen [2, Theorem 1] subsequently lowered the universal list upper bound to nine. Since fixed palettes are a special case of lists, these earlier results gave ordinary upper bounds as well. Our proof improves the ordinary upper bound to eight while leaving the stronger list question untouched.

There were already stronger bounds or the target bound on important subclasses:

- Song et al. [1, Theorem 1.2] proved ordinary six and list seven for $K_4$-minor-free graphs at $r=3$. Chen et al. [10] give ordinary six for planar $K_4(7)$-minor-free graphs, since they have no $K_6$ block; Wei et al. [11, Theorem 1.5] give list seven for 2-connected members. Here $K_4(7)$ refers to the family of seven-vertex subdivisions of $K_4$, not the single complete graph $K_7$.
- Song, Lai and Wu [5] established the target for planar graphs of girth at least six. Kim and Park [6] gave the stronger list guarantee of eight when the maximum average degree is less than three.
- Thomassen [7] proved the seven-color square bound for planar cubic graphs (the planar subcubic case is included by the usual cubic completion). For maximum degree at most three, the 3-dynamic requirement is the same as a proper square coloring. That older result is not being claimed here.
- Asayama et al. [8] proved the sharp bound five for planar triangulations. Gu et al. [9] proved list six for near-triangulations (all bounded faces triangles and the outer face bounded by a cycle).
- Li and Lai [12, Theorem 1.3] proved $\chi_3(G)\leq\max\{\chi(G)+3,7\}$ for claw-free graphs, giving seven for planar members by the Four-Colour Theorem. Li and Zhang [13, Theorem 8] obtained list six for outer-1-planar graphs.

The result here does not require any of those restrictions, and works for arbitrary degrees, triangles, cut vertices and disconnected planar graphs. Recent work on specific maximal planar families [14, 15] and on large $r$ [16, 17] is related but has a different scope. We credit the old Four-Colour Theorem, locally maximal cut observation and planar degree-three star-to-triangle replacement as standard tools. The content of the proof here is their particular combination with the choice of three crossing neighbors and two disjoint palettes to achieve the ordinary $r=3$ bound.

A bounded search of public mathematical literature and public claims, including the original authors' formulation, recent papers and title/abstract queries for the exact ordinary bound and the cut/planar-replacement method, did not identify an earlier statement of this unrestricted eight-color theorem. This is a bounded priority check, not a claim of absolute novelty. The manuscript is an internally audited note, not a statement that external peer review or formal publication has occurred.

# 6. Reproducible finite checks

Run the accompanying Python 3 standard-library script:

~~~
python3 -B verify.py
~~~

The recorded output is in verification.txt. The script checks the integer inequality in Section 4 for all admissible degrees and crossing counts through degree 64, and implements the proof on explicitly planar test graphs. These include all edge-subgraphs (with the full vertex set retained) of the triangle bipyramid and octahedron, plus cycles, wheels, bipyramids, stars, small grids and disconnected/empty examples. The host bipyramids are planar because their two apices are placed on opposite sides of a cycle in a sphere embedding. Wheels and grids have their usual planar drawings. No external graph database, planarity tester or random input is needed.

On each graph it computes a locally maximal cut by improving vertex flips and constructs the two auxiliary graphs by adding the selected clique edges, suppressing duplicates. It colors them by an exact four-color backtracking search (only for these small examples), combines the palettes, and checks every original edge and neighborhood. Two orders of vertex flips and two orders of crossing-neighbor selection are tested independently. The logged occurrences include degree-zero, degree-one and degree-two cases, both crossing counts for degree two, and the critical cases with two crossing neighbors at degree three or four. These are finite illustrations of the general argument above, not a finite reduction of the theorem or a replacement for the Four-Colour Theorem.

# References

[1] H. Song, S. Fan, Y. Chen, L. Sun and H.-J. Lai, *On r-hued coloring of K4-minor free graphs*, Discrete Mathematics 315--316 (2014), 47--52, especially Theorem 1.2 and Conjecture 3.1, p. 52. [DOI](https://doi.org/10.1016/j.disc.2013.10.001); [coauthor-hosted published PDF, p. 52](https://math.wvu.edu/~hlai2/Pdf/Hong-Jian_Lai_Pdf/166_DM_2014.pdf#page=6).

[2] W. Wei and M. Chen, *List 3-dynamic colorings of planar graphs*, Discrete Applied Mathematics 381 (2026), 349--357. Conjecture 1, Theorem 1 and Problem 2. [DOI](https://doi.org/10.1016/j.dam.2025.12.020); [publisher](https://www.sciencedirect.com/science/article/pii/S0166218X25007243).

[3] N. Robertson, D. Sanders, P. Seymour and R. Thomas, *The Four-Colour Theorem*, Journal of Combinatorial Theory, Series B 70 (1997), 2--44; a second proof of the classical theorem first proved by K. Appel and W. Haken. [DOI](https://doi.org/10.1006/jctb.1997.1750); [published PDF, p. 2](https://users.math.msu.edu/users/magyarp/Math881-2006/4ColorThm.pdf#page=1).

[4] S. Loeb, T. Mahoney, B. Reiniger and J. Wise, *Dynamic coloring parameters for graphs with given genus*, Discrete Applied Mathematics 235 (2018), 129--141. [arXiv:1511.03983](https://arxiv.org/abs/1511.03983); [publisher](https://www.sciencedirect.com/science/article/pii/S0166218X17304365).

[5] H. Song, H.-J. Lai and J.-L. Wu, *On r-hued coloring of planar graphs with girth at least 6*, Discrete Applied Mathematics 198 (2016), 251--263. [Publisher abstract](https://www.sciencedirect.com/science/article/pii/S0166218X15002413); this scope is also stated in [2].

[6] S.-J. Kim and B. Park, *List 3-dynamic coloring of graphs with small maximum average degree*, Discrete Mathematics 341 (2018), 1406--1418. [DOI](https://doi.org/10.1016/j.disc.2017.09.025); [arXiv:1609.05824](https://arxiv.org/abs/1609.05824).

[7] C. Thomassen, *The square of a planar cubic graph is 7-colorable*, Journal of Combinatorial Theory, Series B. [DOI](https://doi.org/10.1016/j.jctb.2017.08.010); [arXiv:1708.04406](https://arxiv.org/abs/1708.04406).

[8] Y. Asayama, Y. Kawasaki, S.-J. Kim, A. Nakamoto and K. Ozeki, *3-dynamic coloring of planar triangulations*, Discrete Mathematics (2018), Theorem 6. [DOI](https://doi.org/10.1016/j.disc.2018.07.020); [author-hosted PDF](https://tgt.ynu.ac.jp/ozeki/2017AKKNO.pdf).

[9] R. Gu, S.-J. Kim, Y. Ma and Y. Shi, *On list 3-dynamic coloring of near-triangulations*, Discrete Applied Mathematics 288 (2021), 87--90. [DOI](https://doi.org/10.1016/j.dam.2020.08.009); [arXiv:1909.04533](https://arxiv.org/abs/1909.04533).

[10] Y. Chen, S. Fan, H.-J. Lai, H. Song and M. Xu, *Decomposition and r-hued coloring of K4(7)-minor free graphs*, Applied Mathematics and Computation 384 (2020), 125206. [DOI](https://doi.org/10.1016/j.amc.2020.125206); [publisher](https://www.sciencedirect.com/science/article/pii/S0096300320301752).

[11] W. Wei, F. Liu, W. Xiong and H.-J. Lai, *On r-hued list coloring of K4(7)-minor free graphs*, Discrete Applied Mathematics 309 (2022), 301--309. [DOI](https://doi.org/10.1016/j.dam.2021.12.013); [coauthor-hosted PDF](https://math.wvu.edu/~hlai2/Pdf/Hong-Jian_Lai_Pdf/294_DAM_2022.pdf).

[12] H. Li and H.-J. Lai, *3-dynamic coloring and list 3-dynamic coloring of K1,3-free graphs*, Discrete Applied Mathematics 222 (2017), 166--171. [DOI](https://doi.org/10.1016/j.dam.2017.01.006); [coauthor-hosted PDF](https://math.wvu.edu/~hlai2/Pdf/Hong-Jian_Lai_Pdf/217_DAM_2017.pdf).

[13] Y. Li and X. Zhang, *The structure and the list 3-dynamic coloring of outer-1-planar graphs*, Discrete Mathematics & Theoretical Computer Science 23(3) (2021), paper 4. [Official article](https://dmtcs.episciences.org/8381); [arXiv:1910.09419](https://arxiv.org/abs/1910.09419).

[14] J. Gutiérrez and G. Ugarte, *On dynamic colorings of planar graphs*, arXiv:2612.15099v2 (2026). [Abstract](https://arxiv.org/abs/2612.15099v2) on specific planar classes.

[15] X. Hu and B. Duan, *On the r-dynamic coloring conjecture for maximal planar graphs*, Discrete Applied Mathematics, 2026 online publication. [Publisher](https://www.sciencedirect.com/science/article/pii/S0166218X26005032).

[16] X. Hu, J. Kong, W. Wang and W. Yang, *A note on the r-hued coloring of planar graphs*, Discrete Mathematics 349 (2026), 114829. [DOI](https://doi.org/10.1016/j.disc.2025.114829).

[17] C. Guo and B. Wu, *Improved bounds of r-hued colorings of planar graphs*, Discrete Applied Mathematics 394 (2026), 200--209. [DOI](https://doi.org/10.1016/j.dam.2026.07.020); [publisher](https://www.sciencedirect.com/science/article/pii/S0166218X26003884).
