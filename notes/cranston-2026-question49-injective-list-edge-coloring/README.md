# Injective list edge-coloring of bipartite graphs and independent-set cuts

## Statement and scope

All graphs in this note are finite, simple and undirected. Two distinct edges of a graph conflict for injective edge-coloring if they are disjoint and some edge joins one endpoint of the first to one endpoint of the second, or if they belong to a common triangle. Equivalently, they can occur as the first and last edges of a three-edge path or triangle. An injective coloring requires different colors on conflicting edges. It is not required to be a proper edge-coloring: two incident edges need not receive different colors unless they belong to a common triangle.

An edge list assignment $L$ specifies a set of permitted colors $L(f)$ for every edge $f$ to be colored. A list coloring chooses a color from each edge's own list. For a subset of edges of $G$, conflicts are measured in the entire graph $G$, not just in the subgraph of edges being colored.

**Theorem 1 (bipartite graphs).** Let $G$ be a bipartite graph of maximum degree $\Delta\geq2$. Every list assignment satisfying
$$
|L(f)|\geq\left\lceil \mathrm e\Delta(1+3\ln\Delta)\right\rceil\qquad(f\in E(G))
\tag{1}
$$
admits an injective list edge-coloring. Here $\mathrm e$ is the base of the natural logarithm. In particular, for sufficiently large $\Delta$, any fixed constant greater than $3\mathrm e$ suffices as the coefficient of $\Delta\ln\Delta$. The absolute constant $11$ suffices for all $\Delta\geq3$.

A lopsided local-lemma improvement below replaces the list size in (1) by
$$
\left\lceil\mathrm e\Delta\bigl(1+\ln(\Delta(2\Delta-1))\bigr)\right\rceil,
\tag{1a}
$$
with leading coefficient $2\mathrm e$ instead of $3\mathrm e$.

This answers **Question 49 affirmatively** in Daniel W. Cranston, *Coloring, List Coloring, and Painting Squares of Graphs (and other related problems)*, Electronic Journal of Combinatorics, Dynamic Survey 25, version 3 (3 July 2026), [DOI 10.37236/10898](https://doi.org/10.37236/10898), [journal PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/ds25/pdf/), Section 5.4, p. 33 (also repeated on p. 38). The question asks whether some absolute constant times $\Delta\ln\Delta$ colors per edge always suffice in the bipartite setting for arbitrary lists.

A stronger list version of the independent-set cut theorem of Kostochka, Raspaud and Xu holds as well.

**Theorem 2 (independent-set cut).** Let $G$ have maximum degree $\Delta\geq2$. Let $Y\subseteq V(G)$ be any independent set and let $X=V(G)\setminus Y$. Write $F=E_G(X,Y)$ for the edges of the cut. They can be colored from arbitrary lists satisfying
$$
|L(f)|\geq\left\lceil\mathrm e (2\Delta-1)
\bigl(1+\ln((2\Delta-1)\Delta^2)\bigr)\right\rceil\qquad(f\in F)
\tag{2}
$$
so that conflicting edges in $F$, measured in $G$, have different colors.

The lopsided improvement likewise replaces (2) by
$$
\left\lceil\mathrm e(2\Delta-1)\bigl(1+\ln(3\Delta^2)\bigr)\right\rceil,
\tag{2a}
$$
whose leading coefficient is $4\mathrm e$.

Moreover the color classes can each be chosen to be induced star forests in $G$, with all centers in $X$. Theorem 2 makes no assertion about simultaneously coloring the edges not in $F$.

The results follow from a local version of the random-set method, with an independent random subset indexed by each **actual color name**. Thus lists need not be identical, disjoint, or chosen from a common palette of bounded size.

## 1. Local parameters and admissible edges

We prove both theorems at once. Let $G$ be a finite simple graph with $Y$ independent, $X=V(G)\setminus Y$, and $F=E_G(X,Y)$. If $F$ is empty there is nothing to color. Otherwise each cut edge can be written uniquely as $f=xy$ with $x\in X$ and $y\in Y$. Write $N_X(v)=N_G(v)\cap X$ and put
$$
W_f=N_X(x)\cup N_X(y).
\tag{3}
$$
In particular $x\in W_f$ because $xy$ is an edge. Define the two positive integers
$$
r=\max_{f\in F}|W_f|,\qquad
B=\max_{z\in X}|\{f\in F:z\in W_f\}|.
\tag{4}
$$
The nonempty cut ensures that both maxima exist and are at least one.

For a subset $A\subseteq X$, say that a cut edge $xy$ is admitted by $A$ if
$$
A\cap W_{xy}=\{x\}.
\tag{5}
$$
The entire set of admitted edges is a union of induced stars in $G$ whose centers are in $X$. Indeed, if two admitted edges have the same center, their other endpoints are distinct vertices of the independent set $Y$. Two admitted edges with different centers cannot share a leaf, since that leaf would have two neighbors in $A$. Two different centers cannot be adjacent, because the center of either admitted edge would then have a neighbor in $A\cap N_X(x)$. A center of one admitted edge cannot be adjacent to the leaf of a different admitted edge, since the latter leaf would again have two neighbors in $A$. Finally there are no edges between leaves, by independence of $Y$. These observations rule out every possible extra edge between distinct stars and every triangle inside a star.

In particular any subset of the admitted edges is a valid single color class for injective coloring of the cut with conflicts measured in $G$. This also proves the result for $r=1$: take $A=X$, so every cut edge is admitted, and use any color in its nonempty list. This covers all nonempty cuts in graphs of maximum degree one. It also covers the relevant degree-one side of a bipartite graph. Graphs of maximum degree zero have no edges.

Henceforth assume $r\geq2$.

## 2. Independent sampling for each actual color

We prove the local bound
$$
k=\left\lceil \mathrm e r\bigl(1+\ln(rB)\bigr)\right\rceil.
\tag{6}
$$
Assume every cut edge has a list of at least $k$ colors. Since $G$ is finite, truncate each list to exactly $k$ distinct colors, if necessary. The union $\mathcal C$ of the truncated lists is finite even when the initial lists or their common universe are infinite.

For every pair $(z,c)\in X\times\mathcal C$, independently draw a Bernoulli random variable $Z_{z,c}$ with success probability $1/r$. The sampling is indexed by the color itself, not by its position within a list. Put
$$
A_c=\{z\in X:Z_{z,c}=1\}.
$$
Call a color $c\in L(xy)$ available to the cut edge $xy$ when $A_c$ admits $xy$ as in (5). All edges assigned any particular available color form a subset of the admitted edge set for $A_c$, and consequently have no conflict in $G$. It therefore suffices to show that there is an outcome in which every cut edge has at least one available color in its list.

For a particular color $c\in L(f)$ and edge $f=xy$,
$$
\Pr(c\text{ available to }f)
=\frac1r\left(1-\frac1r\right)^{|W_f|-1}
\geq \beta_r:=\frac1r\left(1-\frac1r\right)^{r-1}
>\frac1{\mathrm e r}.
\tag{7}
$$
The last strict inequality follows from $(1+1/(r-1))^{r-1}<\mathrm e$.

Events of availability for distinct colors are mutually independent, even if the edge is fixed. For each cut edge $f$, let $D_f$ be the bad event that it has no available color in its own list. By the independent color indexing and (7),
$$
\Pr(D_f)\leq (1-\beta_r)^k
<\exp\left(-\frac{k}{\mathrm e r}\right).
\tag{8}
$$
No bound on the number of times a color occurs in the lists is required.

## 3. Local dependencies

The event $D_f$ depends only on the random variables
$$
\mathcal Z_f=\{Z_{z,c}:z\in W_f,\ c\in L(f)\}.
\tag{9}
$$
In particular, if $W_f$ and $W_g$ are disjoint, then $\mathcal Z_f$ and $\mathcal Z_g$ are disjoint, regardless of how their lists overlap. Define a graph on the cut edges by joining distinct $f,g$ whenever $W_f\cap W_g\ne\varnothing$. This is a dependency graph for the bad events: the variables determining an event are disjoint from the union of the variables determining all its nonneighbor events, and hence the event is independent of their jointly generated sigma-algebra.

By the definition of $B$, every $z\in W_f$ belongs to at most $B$ of the sets $W_g$, counting $f$ itself. Their union over the at most $r$ vertices of $W_f$ thus contains at most $rB$ cut edges, counting $f$. The maximum dependency degree $b$ satisfies
$$
b+1\leq rB.
\tag{10}
$$

We use the classical symmetric Lovász Local Lemma: if a finite family of bad events, each of probability at most $q$, has a dependency graph of maximum degree $b$ and $\mathrm e q(b+1)<1$, then some outcome avoids all bad events. Taking the probability bound in (8) and the integer $k$ from (6),
$$
\mathrm e\,(b+1)\,\Pr(D_f)
< \mathrm e rB\exp\left(-\frac{k}{\mathrm e r}\right)
\leq 1.
$$
More precisely, the uniform probability upper bound $(1-\beta_r)^k$ is strictly smaller than the exponential on the right, so the strict hypothesis applies simultaneously to all events. Thus with positive probability every edge has an available color. Pick one such color independently of how other choices are made, from each edge's own list. The induced-star property in Section 1 proves that this is a valid injective list coloring of the cut.

This establishes (6), with the case $r=1$ handled separately. An alternative slightly sharper sufficient condition, retaining the exact success probability instead of its exponential estimate, is
$$
k>\frac{1+\ln(rB)}{-\ln(1-\beta_r)}.
\tag{11}
$$
It follows from the same local lemma calculation and is not needed for the main statements.

## 4. Degree bounds and consequences

For the general independent-set cut in a graph of maximum degree $\Delta$, an edge $xy$ has $|N_X(x)|\leq\Delta-1$ since $x$ is adjacent to $y\notin X$, while $|N_X(y)|\leq\Delta$. Therefore $r\leq 2\Delta-1$.

For any $z\in X$, membership $z\in W_{x'y'}$ means that $z$ is adjacent to $x'$ or $y'$. Thus any cut edge whose $W$-set contains $z$ has at least one endpoint in $N_G(z)$. There are at most $\Delta$ such neighbors, each incident with at most $\Delta$ cut edges. Hence $B\leq\Delta^2$. Applying (6) gives (2). The leading coefficient of this list bound is $6\mathrm e$ times $\Delta\ln\Delta$.

If $G$ is bipartite with parts $X$ and $Y$, then $N_X(x)$ is empty and $W_{xy}=N_X(y)$. More generally, let $a$ and $d$ be the maximum degrees on $X$ and $Y$, respectively, in a nonempty bipartite graph. We have $r\leq d$, and a vertex of $X$ lies in the $W$-sets of at most $a$ neighboring vertices of $Y$, each of which determines at most $d$ cut edges. Thus $B\leq ad$. For $d\geq2$ we obtain the asymmetric sufficient list size
$$
\left\lceil\mathrm e d\bigl(1+\ln(ad^2)\bigr)\right\rceil.
\tag{12}
$$
When $d=1$, each leaf on the $Y$ side belongs to just one star centered in $X$, so all nonempty lists suffice. For every bipartite graph one may exchange the roles of the two sides and use the better sufficient bound. Setting $a,d\leq\Delta$ in (12) proves (1). For $\Delta\geq3$ we have $\ln\Delta>1$ and $4\mathrm e<11$, so
$$
\mathrm e\Delta(1+3\ln\Delta)<11\Delta\ln\Delta.
$$
This proves the affirmative answer to Question 49.

## 5. Sharper bounds by lopsided dependence

We retain the same events and success probabilities, but use a smaller dependency graph. Write $c(f)=x$ for the center of a cut edge $f=xy$ and let
$$
\gamma=\max_{z\in X}|\{f\in F:c(f)=z\}|.
$$
Suppose $r\geq2$ as before. We claim that the sufficient list size (6) can be replaced by
$$
k=\left\lceil\mathrm e r\bigl(1+\ln(B+(r-1)\gamma)\bigr)\right\rceil.
\tag{13}
$$

The indicator of the bad event $D_f$ is nonincreasing in each center variable $Z_{c(f),u}$ with $u\in L(f)$, and nondecreasing in the other variables in (9). Increasing a center variable can only make the corresponding color more available, whereas increasing a competing variable can only make it less available. In a graph on the bad events, join two distinct edges $f,g$ if they share a random variable for which these monotonicity directions disagree. We may use the following supergraph instead, ignoring whether the lists share a color: join $f,g$ if
$$
c(f)\in W_g\setminus\{c(g)\}\quad\text{or}\quad
c(g)\in W_f\setminus\{c(f)\}.
\tag{14}
$$

We check the precise lopsided dependence property, not ordinary independence. Fix $f$, let $J$ be any subset of the nonneighbors of $f$ in this graph (not including $f$ itself), and let
$$
C_J=\bigcap_{g\in J}\overline{D_g}.
$$
Condition on all the random variables outside $\mathcal Z_f$. In the remaining independent variables, reverse the center coordinates for $f$, replacing each $Z_{c(f),u}$ by $1-Z_{c(f),u}$. The indicator of $D_f$ is now nondecreasing in every remaining coordinate. For each $g\in J$, its bad event is also nondecreasing in the remaining coordinates: each shared coordinate has the same monotonicity direction by the definition of nonadjacency, and a coordinate not used by $D_g$ is irrelevant to it. Consequently the indicator of $C_J$ is nonincreasing in those coordinates.

The Harris correlation inequality for a product measure says that an increasing and a decreasing event have nonpositive correlation. One can see this by induction on the number of independent coordinates: condition on the last coordinate, apply the induction hypothesis to the conditional covariance, and observe that the two conditional expectations are monotone in opposite directions. Applying this inequality with the exterior variables fixed, then averaging over them, gives
$$
\Pr(D_f\cap C_J)\leq \Pr(D_f)\Pr(C_J).
\tag{15}
$$
Here the conditional probability of $D_f$ is constant when the exterior variables vary, since $D_f$ depends only on $\mathcal Z_f$. Whenever $\Pr(C_J)>0$, (15) is precisely $\Pr(D_f\mid C_J)\leq\Pr(D_f)$.

Thus the graph in (14) is a lopsided dependency graph in the sense of the [Erdős–Spencer lopsided Local Lemma](https://doi.org/10.1016/0166-218X(91)90040-4) (Discrete Applied Mathematics 30 (1991), 151–154). Its symmetric version gives the same sufficient criterion $\mathrm e q(b+1)<1$ as the ordinary lemma, using (15) in place of joint independence from the nonneighbors.

For fixed $f$ with center $x$, the first category in (14) contains at most $B-1$ cut edges: among the at most $B$ edges $g$ with $x\in W_g$, at least the edge $f$ has center $x$ and must be excluded. The second category contains at most $(r-1)\gamma$ edges, since its possible centers are the at most $r-1$ elements of $W_f\setminus\{x\}$. Thus its maximum degree $b$ satisfies
$$
b+1\leq B+(r-1)\gamma.
$$
With (8), the lopsided local lemma now proves (13) by exactly the same strict exponential estimate used for (6).

For the general independent-set cut, $r\leq 2\Delta-1$, $B\leq\Delta^2$ and $\gamma\leq\Delta$, giving $B+(r-1)\gamma\leq3\Delta^2$ and hence (2a). For bipartite graphs with side maximum degrees $a$ on $X$ and $d$ on $Y$, $r\leq d$, $B\leq ad$ and $\gamma\leq a$. If $d\geq2$, the asymmetric sufficient list size is now
$$
\left\lceil\mathrm e d\bigl(1+\ln(a(2d-1))\bigr)\right\rceil.
\tag{14a}
$$
In the remaining degree-one case the direct argument from Section 1 applies. Taking $a,d\leq\Delta$ proves (1a).

## 6. The logarithmic factor is necessary: complete bipartite graphs

Write $\operatorname{ch}'_{\mathrm{inj}}(G)$ for the least list size that always permits an injective edge-coloring. We establish
$$
\operatorname{ch}'_{\mathrm{inj}}(K_{d,d})=(1+o(1))d\ln d
\quad\text{as }d\to\infty.
\tag{15a}
$$
The upper bound here already follows from Alon's theorem on the choice number of complete multipartite graphs, as explained below. We give the matching lower bound for the smaller conflict graph.

Represent the edges of $K_{d,d}$ as the cells $(i,j)$ of a $d\times d$ array. Two cells conflict exactly when they lie in different rows and different columns. Each nonempty single color class must therefore be contained in one row or one column. To prove this, a color class with two cells in different rows must have these two cells in the same column. Every other cell of the class must then be in that column, since otherwise it conflicts with at least one of the two differing rows. If there are no two cells in distinct rows, the whole class is in a single row. Singletons are included in either type.

Fix a real $0<\varepsilon<1$. For all sufficiently large integers $d$, put
$$
k=\lfloor(1-\varepsilon)d\ln d\rfloor,
\qquad M=\lceil k\ln d\rceil.
$$
Use a palette of $M$ colors. For each cell independently choose a uniformly random $k$-element subset of this palette as its list.

If these lists admit an injective coloring, then each color can be assigned to a single row or column that contains its color class; a color not used by the coloring may be assigned arbitrarily. There are at most $(2d)^M$ such assignments. For a fixed assignment, let $u_i$ be the number of colors assigned to row $i$ and $v_j$ the number assigned to column $j$. The set of colors that could be used by cell $(i,j)$ has size $s_{ij}=u_i+v_j$, since each color is assigned to exactly one row or column. We have
$$
\sum_{i,j}s_{ij}=d\left(\sum_i u_i+\sum_j v_j\right)=dM.
$$
Choose a fixed $\eta>0$ small enough that $\theta=(1+\eta)(1-\varepsilon)<1$. At least $\eta d^2/(1+\eta)$ cells have $s_{ij}\leq(1+\eta)M/d$, by the displayed sum.

For such a cell put $s=s_{ij}$. Uniformly over these cells and over the assignments, the probability that its chosen list misses all its $s$ possible colors is
$$
\frac{\binom{M-s}{k}}{\binom{M}{k}}
=\prod_{h=0}^{k-1}\left(1-\frac{s}{M-h}\right)
\geq \exp\left(-\frac{ks}{M-k+1-s}\right)
\geq d^{-\theta-o(1)}.
\tag{16}
$$
For the first inequality, use $\ln(1-t)\geq-t/(1-t)$ for $0\leq t<1$ on every factor. All factors are positive for sufficiently large $d$ because $k/M=O(1/\ln d)$ and $s/M=O(1/d)$. The second inequality uses $M-k+1-s=(1-o(1))M$, $s/M\leq(1+\eta)/d$, and $k\leq(1-\varepsilon)d\ln d$.

A fixed assignment therefore has all lists hit with probability at most
$$
\left(1-d^{-\theta-o(1)}\right)^{\eta d^2/(1+\eta)}
\leq \exp\bigl(-\Omega(d^{2-\theta-o(1)})\bigr),
$$
because the cell lists are mutually independent. The union bound over the at most $(2d)^M$ assignments gives an upper estimate for the probability of admitting an injective coloring. This estimate tends to zero: the logarithm of the number of assignments is $M\ln(2d)=O(d(\ln d)^3)$, whereas $2-\theta>1$. Hence some $k$-list assignment is not colorable. Since $\varepsilon$ was arbitrary,
$$
\liminf_{d\to\infty}\frac{\operatorname{ch}'_{\mathrm{inj}}(K_{d,d})}{d\ln d}\geq1.
$$

For the reverse bound, group the cells by row. Their conflict graph is a spanning subgraph of the complete $d$-partite graph with $d$ vertices in each part. Noga Alon, [Problems and results in Extremal Combinatorics - IV](https://arxiv.org/pdf/2009.12692v1), Theorem 3.1 and Proposition 3.3 (pp. 10–12), proved that the latter graph has choice number $(1+o(1))d\ln d$. A proper list coloring of the supergraph is a valid list coloring of the conflict graph, proving the upper bound in (15a). This is an application of Alon's earlier theorem, not a new upper bound for complete multipartite graphs.

The random-list lower bound uses the familiar strategy of enumerating possible independent-set covers and bounding the probability that all random lists meet a prescribed cover, as in Vera Bulankina and Andrey Kupavskii, [Choice number of Kneser graphs](https://arxiv.org/pdf/2108.00502v2), Discrete Mathematics 345 (2022), 113097, Section 2. Their results concern Kneser graphs, not the smaller array conflict graph. In particular a lower bound for the larger Kneser graph on all two-subsets of the two parts' union does not imply our lower bound for its induced subgraph on the crossing pairs. Here the row-or-column property enables the sharper direct count in (16).

Together (1a) and (15a) establish the order of magnitude $\Theta(\Delta\ln\Delta)$ for the maximum injective list chromatic index among bipartite graphs of maximum degree $\Delta$. In particular the lower and upper limits of the worst-case value normalised by $\Delta\ln\Delta$ are both between $1$ and $2\mathrm e$; existence of a common limit and its value are not determined.

## 7. Relation to earlier work

The random-selection method for ordinary colors has earlier roots. Noga Alon, Amotz Bar-Noy, Nathan Linial and David Peleg, *Single Round Simulation on Radio Networks*, Journal of Algorithms 13 (1992), 188–210, [DOI 10.1016/0196-6774(92)90015-5](https://doi.org/10.1016/0196-6774(92)90015-5), established the ordinary single-round simulation upper bound in Theorem 3.4 and explicitly formulated the bipartite unique-neighbor covering problem in the appendix of the available [author PDF](https://web.math.princeton.edu/~nalon/PDFS/radio3.pdf). Alon's survey [Probabilistic Methods in Coloring and Decomposition Problems](https://www.math.tau.ac.il/~nogaa/PDFS/japan.pdf), Theorem 4.2, describes ordinary induced-star-forest covers with all centers on one specified side of a bipartition. Its lower bound pertains to that more restrictive covering problem; we do not claim it as a lower bound for the unrestricted bipartite injective list chromatic index.

Alexandr Kostochka, André Raspaud and Jingwei Xu, *Injective edge-coloring of graphs with given maximum degree*, European Journal of Combinatorics 96 (2021), 103355, [DOI 10.1016/j.ejc.2021.103355](https://doi.org/10.1016/j.ejc.2021.103355), [arXiv:2010.00429v2](https://arxiv.org/pdf/2010.00429v2), prove the ordinary version of Theorem 2 with $\lceil27\Delta\ln\Delta\rceil$ colors in their Theorem 15 (preprint pp. 8–10). In Section 5 (preprint p. 12), they explicitly leave the analogous list bound open. Cranston's Question 49 asks about its bipartite specialization. Our eligible-edge sets are an adaptation of their existing random sets. The contribution is the per-color indexing for arbitrary edge lists, the local dependency argument independent of list overlaps, and the resulting list bounds, including the independent-set cut version. Optimizing the sampling rate and establishing the lopsided dependencies give the explicit constants above. The matching logarithmic lower bound for complete bipartite graphs uses a separate row-or-column argument, with its upper bound credited to Alon’s complete multipartite theorem.

We do not claim a new ordinary coloring theorem in order of magnitude or a sharp numerical constant for the worst-case bipartite list problem. The proof does not establish the list analogue of a full-graph bound for general nonbipartite graphs by combining cuts, since a color used in two different cuts can create conflicts.

## Auxiliary checks and provenance

The standard-library script `verify.py` checks the local set and dependency estimates and the conflict-free induced-star property for all subsets of the center side of every independent-set cut in all simple graphs on up to five vertices. It additionally generates deterministic examples with overlapping, identical and disjoint edge lists, including general independent-set cuts, and tests actual list-color outcomes using local variable resampling and explicit conflict checks. The script also checks finite monotonicity/dependency tests and finite arithmetic instances of the probability estimates for the row-or-column lower bound. These computations are auxiliary regressions; the proof is the all-input local-lemma argument above, and the resampling experiments are not a claim about algorithmic running time.

This note was developed through collaborative AI mathematical research followed by independent internal AI mathematical review. It does not claim external peer review, formal proof-assistant certification, or absolute priority.
