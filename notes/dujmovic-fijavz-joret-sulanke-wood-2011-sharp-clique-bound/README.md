---
title: "The sharp asymptotic clique bound for graphs on surfaces"
date: "2027-01-02"
---

# 1. Statement and scope

Dujmović, Fijavž, Joret, Sulanke and Wood [1, Conjecture 1, p. 1250] conjectured that every graph $G$ embedded in a surface satisfies
$$
c(G)\le 8|V(G)|+2^\omega+o(2^\omega).
$$
Here $c(G)$ counts all cliques, including the empty clique, and $\omega$ is the largest order of a complete graph embeddable in the surface. Graphs are finite, simple and undirected, and a surface is a closed connected surface. The limit is as $\omega\to\infty$, uniformly in the graph and surface. The sphere and Klein bottle have their usual exceptional conventions in [1]; neither affects this limit.

The published Theorem 2 of [1] gives the coefficient $5/2$ in place of the conjectured $1$. (The unrevised abstract of arXiv:0906.4142 still gives $3/2$. The published theorem is the correct baseline; an earlier proof used a minimum-genus assumption for the complete graph which need not hold on the specified surface.)

We disprove Conjecture 1, determine the optimal universal asymptotic coefficient $3/2$, and obtain a stronger bound depending on the edge budget of the particular surface.

**Theorem.** Let $\Sigma$ be a surface of Euler characteristic $\chi$ with largest complete embeddable graph $K_\omega$, where $\omega\ge1024$. Define
$$
D=\binom{\omega+1}{2}-3(\omega+1)+3\chi,\qquad
L=\lfloor\sqrt{\omega}\rfloor,\qquad
a_\omega=\frac{(\omega-2)\log_2(4/3)}{6L+2}.
$$
Then $1\le D\le\omega-3$ and every graph $G$ embedded in $\Sigma$ satisfies
$$
\boxed{
c(G)\le8|V(G)|+
2^\omega\left(1+2^{-D}+3\omega^2 2^{-L}+2^{2-a_\omega}\right).
}
\tag{1}
$$
In particular,
$$
c(G)\le8|V(G)|+(1+2^{-D})2^\omega+
O\!\left(2^{\omega-\sqrt{\omega}/24}\right),
\tag{2}
$$
with an absolute implied constant. Thus the original conjectured coefficient $1$ does hold along every sequence of surfaces with $D\to\infty$.

Nevertheless, on infinitely many orientable surfaces there is a graph $G$ for which
$$
\frac{c(G)-8|V(G)|}{2^\omega}\longrightarrow\frac32.
\tag{3}
$$
Consequently the optimal universal asymptotic coefficient is $3/2$, not $1$. This is a complete negative answer to Conjecture 1 and a sharp replacement for its universal coefficient; we do not claim that (1) gives the exact maximum on each individual surface or that it solves Conjectures 2–6 of [1].

# 2. The classical embeddings giving the lower bound

Write $K_t-e$ for the complete graph on $t$ vertices with exactly one edge deleted. There are triangular orientable embeddings of $K_t-e$ for arbitrarily large $t\equiv2,5\pmod {12}$. This is a classical embedding fact, not a new construction: see Jungerman and Ringel [2, Theorem 1.2, p. 123 and Sections 4.6, 4.9, pp. 139, 144], which credit earlier embedding constructions, and Sun [3, Section 5.1, proof of Theorem 5.1]. More precisely, the hypotheses of [2, Theorem 1.2] hold with one missing edge and $t=12k+2$ or $12k+5$, $k\ge1$.

In such an embedding the number of edges is $\binom t2-1$, and every face is a triangle. Euler's formula gives the orientable genus
$$
g=\frac{(t-3)(t-4)-2}{12}.
\tag{4}
$$
The edge bound on this surface is $\binom t2-1$ for a simple graph on $t$ vertices, so $K_t$ cannot embed. The graph $K_t-e$ itself contains a $K_{t-1}$. It follows that $\omega=t-1$.

A subset of vertices is a clique precisely when it does not contain both endpoints of the missing edge. Therefore
$$
c(K_t-e)=3\cdot2^{t-2}=\frac32\,2^\omega.
$$
Since $8t/2^{t-1}\to0$, (3) follows. In this family $D=1$. In particular, an error term which is $o(2^\omega)$ cannot make the originally conjectured coefficient $1$ valid. The same example rules out every universal coefficient smaller than $3/2$.

# 3. Two elementary counting bounds

We count independent sets of a complementary graph; the empty set is included.

**Lemma 1.** If a graph $F$ has $r$ vertices and $e$ edges, its number $i(F)$ of independent sets satisfies
$$
i(F)\le 2^{r-1}(1+2^{-e}).
\tag{5}
$$

**Proof.** For $e=0$ this is equality. Otherwise order the edges $e_1,\ldots,e_e$. For each $i$, require a subset to contain both endpoints of $e_i$, and, for each earlier edge, forbid one of its endpoints outside $e_i$. Such an endpoint exists because the graph is simple and the earlier edge differs from $e_i$. At most $i-1$ vertices have been forbidden, none of them among the two required vertices. The resulting subsets contain $e_i$ but no earlier edge, and number at least $2^{r-2-(i-1)}$. This lower bound remains valid when its exponent is negative, since there is at least one subset.

The resulting families for different $i$ are disjoint. The total number of non-independent subsets is thus at least
$$
\sum_{i=1}^{e}2^{r-1-i}
=2^{r-1}(1-2^{-e}).
$$
Subtracting from $2^r$ proves (5). $\square$

For $e\le r-1$, equality occurs for a star with $e$ edges together with isolated vertices. The classical fixed-edge independent-set extremal theory, in particular the lex-graph result discussed by Cutler and Radcliffe [4, Section 2], includes this sharp small-edge case. We have supplied the elementary weaker bound (5) for all $e$, and make no novelty claim for the independent-set ingredient.

**Lemma 2.** If $F$ has maximum degree at most $\Delta$, where $\Delta\ge1$, and $e>0$ edges, then
$$
i(F)\le2^r(3/4)^{e/(2\Delta-1)}.
\tag{6}
$$

**Proof.** A maximal matching of size $\nu$ covers every edge at one of its endpoints. The two endpoints of a matched edge are incident with at most $2\Delta-1$ distinct edges, so $\nu\ge e/(2\Delta-1)$. For each matched pair an independent set can select neither endpoint or exactly one endpoint, giving three rather than four possibilities. Since the pairs are disjoint,
$$
i(F)\le3^\nu 2^{r-2\nu}=2^r(3/4)^\nu.
$$
This implies (6). $\square$

# 4. Reducing to a small triangulation

For the surfaces in the theorem, the classical complete-graph embedding formula used in [1, Section 1] gives
$$
\omega=\left\lfloor\frac{7+\sqrt{49-24\chi}}2\right\rfloor.
$$
In particular,
$$
-6\chi<\omega^2-5\omega-6.
\tag{7}
$$
Indeed, the expression before taking the floor is strictly less than $\omega+1$; squaring the positive inequality for its radical gives (7). It follows that $D>0$. Since $D$ is an integer, $D\ge1$. The Euler edge bound on $K_\omega$ gives
$$
\binom\omega2-3\omega+3\chi\le0.
$$
The difference between $D$ and the left hand side here is $\omega-3$. Hence $D\le\omega-3$, as claimed.

We use the following existing results. By [1, Theorem 1], for each fixed surface the excess $c(G)-8|V(G)|$ of any embedded graph is at most the excess of some irreducible triangulation $H$ of the same surface. By Joret and Wood [5, Theorem 1], if the Euler genus $2-\chi$ is positive, then the number $n_0$ of vertices of an irreducible triangulation is at most $13(2-\chi)-4$. Equation (7) implies
$$
n_0\le 22-13\chi<3\omega^2.
\tag{8}
$$
Thus it suffices to bound $c(H)$, because
$$
c(G)-8|V(G)|\le c(H)-8n_0\le c(H).
\tag{9}
$$
The reductions and the size bound are old results, used as stated here. In particular, $H$ need not be on a surface of minimum possible genus for $K_\omega$.

# 5. A high-minimum-degree remainder

Starting from $H$, repeatedly delete any vertex whose degree in the current graph is less than $\omega-L$, until there is none. Let $J$ be the final graph on $r$ vertices. Every clique lost in one deletion consists of the deleted vertex followed by some subset of its neighbors at that step. Its contribution is at most $2^{\omega-L}$, whether or not all those subsets are cliques. By (8),
$$
c(H)\le c(J)+3\omega^2 2^{\omega-L}.
\tag{10}
$$
This also holds if all the vertices are deleted.

If $J$ is nonempty, its minimum degree is at least $\omega-L$, so $r\ge3$. It is still embedded in the same surface. The simple-graph Euler edge bound and (7) give
$$
r(\omega-L)\le2|E(J)|\le6r-6\chi,
$$
$$
r(\omega-L-6)\le-6\chi<\omega^2-5\omega-6.
$$
For $\omega\ge1024$ we have $\omega-L-6\ge\omega/2>0$, and consequently
$$
r\le\omega+2(L+1).
\tag{11}
$$
For example, subtracting $\omega$ after division gives the upper bound $\bigl(\omega(L+1)-6\bigr)/(\omega-L-6)\le2(L+1)$ for the difference.

If $r\le\omega$, the trivial bound $c(J)\le2^r\le2^\omega$ suffices, including the empty remainder.

Suppose next that $r=\omega+1$. The Euler edge bound implies that its complement $F$ has at least $D$ edges. Since cliques of $J$ are independent sets of $F$, (5) gives
$$
c(J)\le 2^\omega(1+2^{-D}).
\tag{12}
$$

Finally, suppose $r=\omega+j$, where $j\ge2$. Let $F$ again be the complement of $J$. Its maximum degree is at most
$$
r-1-(\omega-L)\le3L+1
\tag{13}
$$
by (11). Its number $e$ of edges satisfies
$$
\begin{aligned}
e&\ge\binom{\omega+j}{2}-3(\omega+j)+3\chi\\
 &= D+(j-1)(\omega+j/2-3)\\
 &\ge (j-1)(\omega-2).
\end{aligned}
\tag{14}
$$
Here the middle expression is simply the difference of the two Euler edge deficits, and the final inequality uses $j\ge2$ and $D\ge1$.

By (6), (13), and (14),
$$
\begin{aligned}
c(J)&\le2^{\omega+j}(3/4)^{(j-1)(\omega-2)/(6L+2)}\\
&=2^\omega\,2^{j-a_\omega(j-1)}.
\end{aligned}
\tag{15}
$$
Since $\log_2(4/3)>1/3$ and $\omega-2>18\sqrt{\omega}+6$ for $\omega\ge1024$, we have $a_\omega>1$. The exponent $j-a_\omega(j-1)$ is then decreasing in integer $j\ge2$. It follows that
$$
c(J)\le2^\omega 2^{2-a_\omega}.
\tag{16}
$$

This treatment of the larger remainder is the useful extra step: its high minimum degree forces small maximum degree in the complement, and the surface budget forces many complement edges. Their combination gives a large matching, whose restrictions eliminate enough subsets to offset the extra vertices.

The three cases together give
$$
c(J)\le2^\omega(1+2^{-D}+2^{2-a_\omega}).
$$
Combining this with (10) and (9) proves (1).

# 6. Uniform asymptotics

For $\omega\ge1024$, writing $s=\sqrt{\omega}\ge32$, we have
$$
\frac{\omega-2}{6L+2}
\ge\frac{s^2-2}{6s+2}\ge\frac{s}{8}.
$$
The second inequality is equivalent to $2s^2-2s-16\ge0$. Together with $\log_2(4/3)>1/3$ this gives $a_\omega>\sqrt{\omega}/24$. Also $L\ge\sqrt{\omega}-1$, so
$$
3\omega^2 2^{-L}=O(2^{-\sqrt{\omega}/24}).
$$
The implied constant is absolute. Substitution into (1) proves (2).

Let
$$
b(\Sigma)=\sup_{G\text{ embedded in }\Sigma}
\frac{c(G)-8|V(G)|}{2^\omega}.
$$
This supremum is finite by [1, Theorem 1]. Equations (1)–(2) give $b(\Sigma)\le1+2^{-D}+o(1)$, uniformly in the surface. Since $D\ge1$, this is at most $3/2+o(1)$. Section 2 gives an infinite sequence of surfaces along which $b(\Sigma)\ge3/2-o(1)$. The resulting limit superior over surfaces with $\omega\to\infty$ is exactly $3/2$.

For any sequence with $D\to\infty$ the same argument gives the originally conjectured upper bound $8|V(G)|+2^\omega+o(2^\omega)$ along that sequence. These conclusions are asymptotic and do not resolve the smaller-surface or exact equality conjectures in [1].

# 7. Prior results and verification

The note uses the old complete-graph embedding formula, classical near-complete orientable triangulations, the irreducible-triangulation reduction of [1], the size bound of [5], and elementary independent-set and matching estimates. It does not construct new surface embeddings. Its contribution is the counterexample to the stated universal coefficient and a sharp uniform replacement, including the surface-deficit refinement. The individually fixed clique-size bounds of Huynh, Joret and Wood [6, Section 6] address a different asymptotic problem and do not provide the all-sizes inequality above.

A bounded literature and repository status search was made for the original title, conjecture, near-complete triangulations, and the corrected coefficient. No direct prior statement of this refutation together with the deficit-dependent upper bound was identified in the material examined. This is not an assertion of absolute priority. In particular, the classical embedding fact and the earlier (unrevised) arXiv abstract should not be mistaken for new results of this note.

The accompanying standalone Python program uses exact integer arithmetic. It verifies the finite combinatorial inequalities on every labelled simple graph through six vertices, the arithmetic of an illustrative sequence of orientable one-edge-deficient triangulations, and the relevant Euler and pruning inequalities on selected parameter values. These tests are supplementary to the proofs for all parameters, not substitutes for them.

# References

[1] V. Dujmović, G. Fijavž, G. Joret, T. Sulanke and D. R. Wood, *On the maximum number of cliques in a graph embedded in a surface*, European Journal of Combinatorics **32** (2011), 1244–1252. DOI: [10.1016/j.ejc.2011.04.001](https://doi.org/10.1016/j.ejc.2011.04.001). [Author copy of published paper](https://cglab.ca/~vida/pubs/papers/Dujmovic-etal-EuJC.pdf); [corrected preprint v3](https://arxiv.org/abs/0906.4142v3). In particular Theorems 1–2 and Conjecture 1.

[2] M. Jungerman and G. Ringel, *Minimal triangulations on orientable surfaces*, Acta Mathematica **145** (1980), 121–154. DOI: [10.1007/BF02414187](https://doi.org/10.1007/BF02414187). [Primary paper](https://projecteuclid.org/journals/acta-mathematica/volume-145/issue-none/Minimal-triangulations-on-orientable-surfaces/10.1007/BF02414187.pdf), Theorem 1.2, p. 123; Sections 4.6, 4.9, pp. 139, 144.

[3] T. Sun, *Face distributions of embeddings of complete graphs*, Journal of Graph Theory **97** (2021), 281–304. DOI: [10.1002/jgt.22655](https://doi.org/10.1002/jgt.22655). [Author paper](https://timothysun.info/papers/Sun-FaceDist.pdf), Section 5.1, proof of Theorem 5.1, with credits to earlier embedding constructions.

[4] J. Cutler and A. J. Radcliffe, *Extremal problems for independent set enumeration*, Electronic Journal of Combinatorics **18** (2011), P169. [Journal article](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p169); [author preprint](https://msuweb.montclair.edu/~cutlerjo/preprints/indsets.pdf), Section 2.

[5] G. Joret and D. R. Wood, *Irreducible triangulations are small*, Journal of Combinatorial Theory, Series B **100** (2010), 446–455. DOI: [10.1016/j.jctb.2010.01.004](https://doi.org/10.1016/j.jctb.2010.01.004). [Preprint v2](https://arxiv.org/abs/0907.1421v2), Theorem 1.

[6] T. Huynh, G. Joret and D. R. Wood, *Subgraph densities in a surface*, Combinatorics, Probability and Computing **31** (2022), 812–839. DOI: [10.1017/S0963548321000560](https://doi.org/10.1017/S0963548321000560). [Preprint v4](https://arxiv.org/abs/2003.13777v4), Section 6.
