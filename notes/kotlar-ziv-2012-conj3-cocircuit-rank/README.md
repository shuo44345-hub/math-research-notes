# A Hatami–Shor bound for matroidal Latin squares with bounded cocircuit rank

## Result and scope

A matroidal Latin square (MLS) of order $n$ over a rank-$n$ matroid $M$ is an $n\times n$ array whose entries in each row and in each column form a basis of $M$. An independent partial transversal is a selection of independent entries in distinct rows and columns. Let $T$ be its largest possible size and write $\delta=n-T$.

For any nonzero-rank finite matroid $M$, put
$$b=b(M)=\max\{r_M(D):D\text{ is a cocircuit of }M\}.$$
Here the rank is taken in the original matroid, not its dual. Write
$$\lambda=\frac{2(b+2)}{2b+3},\qquad p=\lceil\log_{3/2}n\rceil+2.$$

**Theorem.** For every MLS over $M$, one has
$$\delta<2+p(1+\log_\lambda n).$$
In particular, $\delta=O((b+2)(1+\ln n)^2)$, uniformly in the matroid and order. For fixed $b$, this is the bound $T\ge n-O(\log^2 n)$.

This proves the asymptotic conclusion of Problem 1 posed by Kotlar and Ziv in their workshop contribution *Hatami-Shor for matroids*, for matroids of bounded cocircuit rank. It is a partial result toward Conjecture 3 of their 2012 paper. The general conjecture asks for $T\ge n-1$; neither it nor the unrestricted workshop problem is resolved here. Aharoni, Kotlar and Ziv proved $T\ge n-\sqrt n$ even when only the rows are bases. Their argument in fact yields $n-\delta\ge\delta^2$; that general bound can be retained whenever stronger than the bound here.

The proof follows the swap and nested-square approach of Hatami and Shor (2008). The new condition permits the crucial rectangle estimate in that approach to be replaced by a rank estimate.

## 1. A bound for a difference of flats

If $G\subseteq F$ are flats of $M$, then
$$r_M(F\setminus G)\le b\bigl(r_M(F)-r_M(G)\bigr). \tag{1}$$
Indeed, extend $G$ to $F$ along a chain of flats with rank increasing by one at each step. For two consecutive flats $L\subset K$, extend a basis of $L$ by $e\in K\setminus L$, and then extend to a basis $B$ of $M$. The flat $H=\operatorname{cl}_M(B\setminus\{e\})$ is a hyperplane containing $L$ but not $e$. Its intersection with $K$ is $L$: otherwise that intersection would be a flat strictly between consecutive flats, or all of $K$. Thus $K\setminus L$ is contained in the cocircuit $E(M)\setminus H$, whose rank is at most $b$. The union of the successive differences is $F\setminus G$, and rank subadditivity proves (1).

We may treat every array cell as a separate element, even if entries repeat. First restrict $M$ to its set $E_0$ of appearing elements, a spanning restriction because a row is a basis. A hyperplane $H_0$ of this restriction has closure in $M$ a hyperplane $H$ with $H\cap E_0=H_0$. Each cocircuit $E_0\setminus H_0$ of the restriction is therefore contained in a cocircuit of $M$ and has rank at most $b$. Next replace each appearing element by distinct parallel copies, one for each cell holding it. A hyperplane in this parallel extension is the inverse image of a hyperplane in the restriction; the ranks of its complementary cocircuit and that of the restriction agree. Consequently (1) with the same $b$ holds in the cell matroid, denoted by $N$. Each row and column remains an independent set.

## 2. Rank-preserving exchanges and active square systems

In any square of selected rows and columns, a *full matching* is a set of cells using each selected row and each selected column once. Its rank, computed in $N$, equals the size of a largest independent subset. Let a full matching of the original array have largest rank $T$. Such a matching exists and has this rank because every partial matching extends to a full matching.

For a full matching $P$ of rank $t$, use the following exchange, adapted from the operation $\#$ of Hatami and Shor. If two of its cells $(i,j),(u,v)$ can be deleted while retaining rank $t$, replace them by $(i,v),(u,j)$. Call the operation $\#$, with the rank threshold specified by the initial matching. At a maximum-rank matching of the original array this operation preserves rank and span: the surviving cells span the old flat, and a larger rank is impossible. In particular both new cells are in the old flat. Every operation used below is of this type, or is lifted to such an operation in an already constructed larger system.

Consider the full family $\mathcal C$ reachable by $\#$ from a starting matching, and mark as *filled* the cells that occur in some member of $\mathcal C$. Write $m$ for the order of the square, $t$ for the common rank, $k=m-t$ for its defect, and $F$ for the common span. All members have $m$ cells and all filled cells lie in $F$. We use only families that are closed under the exchange in their square and in which exchanges preserve rank and span.

**Deletion of fixed cells.** Suppose $k\ge2$. A cell present in every member of $\mathcal C$ is a coloop of the restriction to each of those members. If it were not a coloop in some matching, deleting it would preserve rank; since the remaining matching would still have positive defect, a second cell could also be deleted preserving rank. The operation $\#$ would remove the supposedly fixed cell, a contradiction.

Let $U$ consist of all fixed cells. They are independent, and each matching without $U$ has rank $t-|U|$. Delete their rows and columns. Under any exchange in the original family, both deleted cells are outside $U$, and the remaining cells outside $U$ still have rank $t-|U|$: otherwise adding $U$ would give rank less than $t$. After the exchange the reduced matching also has rank $t-|U|$, because the fixed cells are coloops in the new matching. The reduced matchings therefore all have a common span. Every reduced rank-preserving exchange lifts, by adding $U$, to an exchange in the original family; and every original exchange projects to a reduced one. The reduced reachable family is exactly the projection of the original and has no fixed cell. The size and rank both decrease by $|U|$, leaving defect $k$. We call such a resulting system *active*. The argument also applies to a system whose valid exchanges lift into a larger closed family, so the reduction can be iterated.

Assume now that an active system of defect $k\ge3$ and order $m$ has been constructed. For any row choose its cell $a$ in a matching. Since $a$ is not fixed, some reachable matching containing $a$ admits an exchange removing $a$ (take the step just before its first removal). In that matching $a$ is redundant, meaning deletion does not lower rank. The same is true for a chosen initial cell in any column. Choose that matching, retain $a$ as a fixed exterior cell and delete its row and column. The remaining matching has rank $t$, hence defect $k-1$. Generate the $\#$ family in the remaining square, holding $a$ outside every operation. Each exchange lifts into the parent family, so rank and span remain $t$ and $F$. Because $k-1\ge2$, strip its fixed cells using the preceding deletion rule. Write $s$ for the order of the resulting active child, $G$ for its common span, and $U$ for the fixed cells stripped in this last step. Then
$$r(G)=s-k+1,\qquad |U|=m-1-s.$$
The fixed cells $U$, in the contraction by $G$, form a basis of the quotient flat $F/G$. In fact the matching before stripping spans $F$, with $U$ as coloops, so the rank difference is precisely $|U|$, and the child span together with $U$ spans $F$. In particular $G\subseteq F$. All filled child cells are parent filled cells.

## 3. The line-size inequality

**Lemma.** For $k\ge3$, choose among the active children just described one of smallest order $m'$. Every row and column of the active parent of order $m$ has at least $m'+k$ filled cells. Consequently $m\ge m'+2k$.

*Proof.* To bound the column containing a given cell $a$, choose the matching and its child as in Section 2, with $s\ge m'$. Relabel column positions so the starting child matching has cells $z_i$ on its diagonal, $1\le i\le s$. Each $z_i$ can be made redundant in some child matching containing it by considering a step just before its first removal in the active child. Denote that matching by $P_i$. Then $P_i\setminus\{z_i\}$ spans $G$.

Lift $P_i$ to the parent by adding $U$ and $a$. Removing $a$ and $z_i$ leaves a set spanning $G\cup U$, hence spanning $F$. Apply $\#$ to these two cells. This produces filled cells $x_i$ in the row of $a$ and the column of $z_i$, and $y_i$ in the row of $z_i$ and the column of $a$. The $s$ cells $x_i$ are independent, being distinct cells of one original row. As they lie in $F$, their rank in the contraction $N/G$ is at least
$$s-r(G)=k-1.$$
Select $k-1$ of them independent in that contraction.

In the contraction, $U$ is a basis of the restricted flat $F/G$. Each of the selected $x_i$ has a fundamental circuit with that basis. Its support is the subset of basis elements whose exchange with $x_i$ gives another basis. For any subset of the selected elements, the union of their supports spans that subset; therefore the union has cardinality at least the subset's cardinality, by independence in the contraction. Hall's theorem assigns distinct supported basis elements $u_i\in U$ to these $k-1$ cells. For each selected $i$,
$$\operatorname{cl}_N(G\cup(U\setminus\{u_i\})\cup\{x_i\})=F.$$

Now return individually to the parent matching obtained by the first exchange for $i$. Delete its cells $y_i$ and $u_i$. The remaining child cells still span $G$, and the displayed equality proves that the remaining parent matching spans $F$. A second valid $\#$ exchange therefore produces the filled cell in the row of $u_i$ and the column of $a$. As the $u_i$ are distinct fixed cells outside the child and outside $a$, those are $k-1$ additional rows of this column. They are distinct from the $s$ rows containing the $y_i$ and from the row of $a$ itself. This column thus has at least $s+k\ge m'+k$ filled cells. The identical argument applied to the transposed array proves the row bound. Finally, a line's filled cells are independent and lie in a flat of rank $m-k$; hence $m-k\ge m'+k$. ∎

## 4. A nested family and its rectangle estimate

If $\delta\ge2$, begin from the maximum-rank matching of the MLS, form its reachable family and remove fixed cells. The resulting active system has order $n_\delta\le n$ and defect $\delta$. While its defect is $k\ge3$, take a smallest child as in the lemma. This forms nested systems of orders $n_2<\cdots<n_\delta$, with nested common flats $F_2\subseteq\cdots\subseteq F_\delta$, $r(F_k)=n_k-k$. Each child uses a subset of the parent rows and columns and its filled cells are parent filled cells. We have
$$d_k:=n_k-n_{k-1}\ge2k \quad(3\le k\le\delta), \tag{2}$$
and each line at level $k$ contains at least $n_{k-1}+k$ filled cells.

Fix $3\le j<k\le\delta$, put $\Delta=n_k-n_j$, and consider the rectangle $P$ consisting of the rows of the level-$j$ square and all level-$k$ columns outside that square. Each of these $\Delta$ columns has at least $n_{k-1}+k$ filled cells in the large square, at most $\Delta$ of them outside the rows of $P$. Thus the number of filled cells in $P$ is at least $\Delta(n_{k-1}+k-\Delta)$.

Count the same filled cells using their membership in $F_j$. Each of the $n_j$ rows already contains at least $n_{j-1}+j$ filled cells of the small square, all in $F_j$. Independence of the original row implies that there are at most $r(F_j)=n_j-j$ cells in $F_j$ anywhere in that row. Accordingly at most $n_j(d_j-2j)$ filled cells of $P$ lie in $F_j$. For the remaining cells, each column consists of independent cells in $F_k\setminus F_j$. By (1), that difference has rank at most $b(\Delta-(k-j))$. The other filled cells of $P$ therefore number at most $b\Delta(\Delta-(k-j))$. Combining,
$$\Delta\bigl[n_k-d_k-(b+1)\Delta+(b+1)k-bj\bigr]\le n_j(d_j-2j). \tag{3}$$
This is the replacement for the rectangle inequality of Hatami and Shor. The bound (1) is essential; independence alone would not justify counting the entries outside a flat by the rank difference.

## 5. Quantitative growth

Put $q=1-1/[2(b+2)]$, so $\lambda=1/q$. Whenever $n_j\ge qn_k$ with $3\le j<k$, we have $d_k\le\Delta$ and $\Delta\le n_k/[2(b+2)]$. The expression in brackets on the left side of (3) is at least $n_k-(b+2)\Delta\ge n_k/2$. Since $n_j\le n_k$, equation (3) implies
$$d_j\ge \tfrac12(n_k-n_j),\qquad n_k-n_j\le\tfrac23(n_k-n_{j-1}). \tag{4}$$

For any $j\ge2$ with $j+p\le\delta$, suppose $n_{j+p}\le\lambda n_j$. Taking $k=j+p$, all intermediate $l=j+1,\ldots,k-1$ obey $n_l\ge qn_k$ and $l\ge3$. Repeatedly applying (4) gives
$$1\le n_k-n_{k-1}\le (2/3)^{p-1}(n_k-n_j) \le (2/3)^{p-1}n<1,$$
a contradiction from the definition of $p$. Hence $n_{j+p}>\lambda n_j$ whenever the indices exist. Iterating from $j=2$, and writing $a=\lfloor(\delta-2)/p\rfloor$, yields $a\le\log_\lambda n$ (the case $a=0$ is immediate). It follows that $\delta<2+p(1+\log_\lambda n)$. For $\delta=0$ or $1$ the claim holds directly, and for $\delta=2$ the inequality also holds without iteration. Finally $\ln\lambda\ge1/[2(b+2)]$, so the stated uniform estimate follows. ∎

## 6. Examples and limitations

- A direct sum of arbitrary matroids of ranks at most $b$ has cocircuit rank at most $b$, since each cocircuit belongs to a single summand.
- If $M$ has corank $c$, meaning $|E(M)|-r(M)=c$, every hyperplane has at least $r(M)-1$ elements, so every cocircuit has size, and hence rank, at most $c+1$. The parameter in the theorem is computed before replacing array cells by parallel copies.
- For the cographic matroid of $K_{a,m}$, with fixed $a\ge3$ and $m\ge a$, its cocircuits are the simple cycles of $K_{a,m}$, each of length at most $2a$. Thus $b\le2a$, while the rank $(a-1)(m-1)$ is unbounded as $m$ increases. These matroids are connected (indeed 3-connected), because $K_{a,m}$ with $a,m\ge3$ is 3-connected and matroid duality preserves 3-connectivity. This gives examples beyond bounded-rank summands and beyond ordinary Latin squares. The cycle matroid of a single cycle also has $b\le2$.

The theorem gives a strict asymptotic improvement over the general square-root error whenever $b=o(\sqrt n/(1+\ln n)^2)$. No bound on $b$ is assumed in the original problem; it can grow with $n$, and the displayed estimate then need not improve the earlier general result.

## References

1. D. Kotlar and R. Ziv, [On the Length of a Partial Independent Transversal in a Matroidal Latin Square](https://doi.org/10.37236/2229), *Electronic Journal of Combinatorics* 19(2) (2012), P12. Conjecture 3.
2. R. Aharoni, D. Kotlar and R. Ziv, [Rainbow sets in the intersection of two matroids](https://doi.org/10.1016/j.jctb.2016.01.002), *Journal of Combinatorial Theory, Series B* 118 (2016), 129–136. Theorem 1.4, Corollary 4.1 and the stronger inequality in the proof, (3.3) in [arXiv:1405.3119v3](https://arxiv.org/abs/1405.3119v3).
3. P. Hatami and P. W. Shor, [A lower bound for the length of a partial transversal in a Latin square](https://www.sciencedirect.com/science/article/pii/S0097316508000071), *Journal of Combinatorial Theory, Series A* 115 (2008), 1103–1113. Sections 2–4, especially Theorems 1 and 2; also [author-hosted revised version](https://math.mit.edu/~shor/papers/Latin25.pdf).
4. D. Kotlar and R. Ziv, [Hatami-Shor for matroids](https://www.renyi.hu/~emlektab/emlektabla12.pdf#page=10), *12th Emléktábla Workshop* problem booklet, Problem 1, PDF p. 10.

The argument is purely mathematical. An auxiliary standard-library checker verifies (1) and the integer implications behind (3)–(4) on the stated finite test families; run **python3 verify.py** and compare **verification.txt**. The finite checks do not establish the theorem.

This AI-assisted research note is not a formal proof-assistant certification or an externally peer-reviewed paper, and does not assert absolute priority.
