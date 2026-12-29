# Universal vertices in random threshold digraphs: the conjecture and sharp-order failure probability

**AI-assisted research note, 29 December 2026.** Developed with AI collaboration and independently reviewed by AI reviewers; not peer reviewed. An independent answer to Reilly–Scheinerman–Zhang's Conjecture 28 (2014), not an absolute priority or external peer-review claim.

## Abstract

The underlying undirected graph of the random threshold digraph of Reilly, Scheinerman and Zhang has a universal vertex with probability tending to one, as they conjectured in 2014. We prove more: the probability of **no** universal vertex is of order $n^{-1/2}$, the expected number of universal vertices is exactly the harmonic number $H_n$, and that number divided by $\log n$ converges to one in probability. The proof uses a folded triangular sample, independent record ranks, and elementary conditional moments.

## 1. Model and theorem

In the model of Reilly, Scheinerman and Zhang [1, Definition 9], take $n$ independent points $P_i=(X_i,Y_i)$ uniformly distributed in $[0,1]^2$. For distinct indices $i,j$ put the directed arc $i\to j$ precisely when $X_i+Y_j\ge1$. The undirected graph $G_n=\operatorname{simp}(D_n)$ joins two distinct vertices if at least one of the two corresponding directed arcs is present. A universal vertex of $G_n$ is adjacent to every other vertex. Write $U_n$ for the number of such vertices, $H_n=\sum_{k=1}^n 1/k$, and
$$a_n=\frac{\binom{2n}{n}}{4^n},\qquad a_0=1.$$
All statements below concern this particular two-coordinate random-representation model, not the uniform distribution over the distinct threshold digraphs, a directed out-dominating vertex, or connectivity.

**Theorem.** For every $n\ge1$,
$$\Pr(U_n=0)\le a_n,\qquad \mathbf E U_n=H_n.$$
For $n\ge18$,
$$c\,a_n\le\Pr(U_n=0),\qquad c=\frac14(1-e^{-2/3})^2e^{-8}>0.$$
Consequently $\Pr(U_n=0)=\Theta(n^{-1/2})$, and
$$\frac{U_n}{\log n}\ \longrightarrow\ 1\quad\text{in probability}.$$
In particular this answers Conjecture 28 of [1, §4.2, p. 22] affirmatively. The $\Theta$ statement concerns the sharp order of the failure probability, not its exact leading constant.

All coordinate comparisons can be taken strict wherever appropriate: the probability of any equality between two independent continuous coordinates or of lying on a specified boundary is zero. We work on this probability-one event throughout.

## 2. A triangular folding and the upper bound

Put $T=\{(x,y):x>0,\ y>0,\ x+y<1\}$ and define the area-preserving involution $R(x,y)=(1-y,1-x)$. A sample point below the anti-diagonal gets color L and is kept; a point above gets color H and is reflected by $R$. The folded points $Q_i$ are independent and uniform in $T$, and their colors are independent fair bits, independent of all folded locations. Indeed, the two halves of the square have equally large area, and the reflection carries the upper half bijectively and measure-preservingly to the lower half.

For two points $p=(x,y)$ and $p'=(x',y')$, the pair is nonadjacent in $G_n$ exactly when
$$x'<1-y,\qquad y'<1-x,$$
i.e. $p'$ is strictly southwest of $R(p)$. Two H vertices in their original positions are always adjacent: if both cross sums were less than one, their sum would contradict $x+y>1$ and $x'+y'>1$. An H vertex with folded location $h\in T$ is therefore universal exactly when no L point is strictly southwest of $h$ in the folded sample.

A Pareto-minimal point is one with no other sample point strictly smaller in both coordinates. Let $K_n$ denote the number of Pareto-minimal folded points. There is a universal H vertex if and only if at least one of these minima is H. One implication is immediate. Conversely, if a folded H point $h$ has no L point southwest of it, successively following any strictly southwest points terminates at a sample minimum; every point on this finite descending chain is H, so that minimum has color H. It follows that
$$\Pr(\text{no universal H vertex})=\mathbf E[2^{-K_n}].$$
This identity is for the triangular folded sample, not the count of all universal vertices.

Sort the folded sample by its first coordinate, say $s_1<\cdots<s_n$. Conditional on these coordinates, the corresponding second coordinates have the form $(1-s_i)W_i$, where the $W_i$ are independent uniform $[0,1]$ variables. This follows from the constant density on $T$ and its vertical slices. The scales $1-s_i$ decrease in $i$. Whenever $W_i$ is a strict lower record, $(1-s_i)W_i$ is a strict lower record as well: for each $l<i$,
$$(1-s_i)W_i<(1-s_i)W_l\le(1-s_l)W_l.$$
Pareto minima are precisely the lower records of second coordinates after sorting by first coordinate.

For independent continuous identically distributed $W_i$, their insertion ranks among the first $i$ samples are independent uniform ranks in $\{1,\ldots,i\}$. One elementary proof is that the complete rank permutation of $n$ samples is uniform, and the sequence of successive insertion ranks is in bijection with the $n!$ possible permutations. Hence the number $Z_n$ of lower records of the $W_i$ is a sum of independent Bernoulli variables with probabilities $1/i$. Since $K_n\ge Z_n$, we have
$$
\Pr(U_n=0)\le\mathbf E[2^{-K_n}]\le\mathbf E[2^{-Z_n}]=
\prod_{i=1}^n\left(1-\frac{1}{2i}\right)
=\frac{\binom{2n}{n}}{4^n}=a_n.
$$
This proves the claimed explicit upper bound by elementary rank records alone. In particular, Stirling's formula gives $a_n\sim(\pi n)^{-1/2}$.

## 3. Matching lower order for failure

Continue with the same triangular model. Let $Q=[0,1/2]^2$ inside $T$ up to null boundaries, and let $M$ be the number of folded points in $Q$. Since $Q$ has half the area of $T$, $M$ has the binomial law $\operatorname{Bin}(n,1/2)$. Conditional on $M=m$, the central points are independent uniform in $Q$, the other $n-m$ points independent uniform in $T\setminus Q$, with all colors independent fair bits. This standard conditional product description also follows by first conditioning on the subset of labels in $Q$; the events considered below are invariant under relabeling.

Restrict to $n/3\le m\le2n/3$. For $n\ge18$ this event has probability at least one half, since the variance of $M$ is $n/4$ and Chebyshev's inequality bounds the probability of its complement by $9/n$. In particular $m\ge2$. Impose the following three conditions.

1. All Pareto minima of the $m$ points in $Q$ have color L, and the point second in first-coordinate order in $Q$ has color L. The number of minima in the square has precisely the law of $Z_m$ above, since the two coordinates are independent uniform variables. Thus the probability of the minima-color condition alone is $a_m$. Given all coordinates, forcing the second point's color costs at most a factor two, since either it is already a minimum or its color is still independent. The combined probability is at least $a_m/2$. It ensures there are at least two distinct central L points, because the first point in first-coordinate order is always a minimum.

2. Let $u$ be the minimum first coordinate in $Q$ and $v$ the minimum second coordinate in $Q$. Require $u,v\le1/n$. Each has probability $1-(1-2/n)^m\ge1-e^{-2/3}$ of satisfying its inequality. The two minima are independent. Moreover the complete vectors of first-coordinate and second-coordinate order statistics are independent of the permutation that matches their ranks and of the colors: each coordinate sample is independent and continuous, and its sorting permutation is independent of its order statistics. Condition 1 depends only on this rank matching and on the colors. Thus conditions 1 and 2 jointly have probability at least $(a_m/2)(1-e^{-2/3})^2$.

3. In the right arm of $T\setminus Q$ (first coordinate $>1/2$), require all second coordinates $>v$. In the upper arm (second coordinate $>1/2$), require all first coordinates $>u$. Given condition 2 and the actual central points, the total forbidden area in the two arms is at most $(u+v)/2\le1/n$, while $T\setminus Q$ has area $1/4$. Therefore each independent outside point is permitted with probability at least $1-4/n$. The joint probability, conditional on the central points and their colors, is at least $(1-4/n)^{n-m}\ge e^{-8}$ for $n\ge8$, using $\log(1-t)\ge-2t$ for $0\le t\le1/2$.

We claim that these three conditions force $U_n=0$. First, every H point folded into $Q$ has a strictly southwest L minimum in $Q$ by condition 1. A folded H point in the right arm is strictly northeast of the L minimum-second-coordinate point of $Q$ by condition 3 (and the latter's first coordinate is at most $1/2$). The upper arm is symmetric, using the minimum-first-coordinate point. So there is no universal H vertex.

For an L point in $Q$ there is another L point in $Q$ by condition 1, and these are nonadjacent in their original positions since all four coordinates are less than $1/2$. For an L point $q=(x,y)$ in the right arm, choose the minimum-second-coordinate point $w=(w_x,v)$ of $Q$; it is a Pareto minimum and therefore L. By conditions 2–3 and $q\in T$,
$$w_x<1/2<1-y,\qquad v<y<1-x.$$
Thus $w$ is nonadjacent to $q$ by the nonadjacency rectangle criterion of Section 2. For an L point in the upper arm the same argument uses the minimum-first-coordinate point. Hence no L vertex is universal either.

Since $a_m$ decreases with $m$ (its successive ratio is $(2m+1)/(2m+2)$), it is at least $a_n$. Multiplying the preceding conditional probabilities and the probability at least $1/2$ of the stated range of $M$, we obtain for $n\ge18$
$$\Pr(U_n=0)\ge\frac14 a_n(1-e^{-2/3})^2e^{-8}=c a_n.$$
Together with Section 2 this gives the claimed sharp-order bound.

## 4. Exact expectation and concentration

For a fixed vertex, conditional on its two deficits $1-X_i=A$ and $1-Y_i=B$, each of the other independent points fails to be its neighbor with probability $AB$, and the vertex is universal exactly when none does so. The deficits are independent uniform variables. Therefore
$$
\mathbf E U_n=n\int_0^1\int_0^1(1-ab)^{n-1}\,db\,da
=\int_0^1\frac{1-(1-a)^n}{a}\,da=H_n,
$$
where the last equality comes from a finite geometric sum after substituting $1-a$.

Let $U_n^\square$ count only universal vertices whose **original** point is in the upper-right square $[1/2,1]^2$. Let $m,h$ be the numbers of original sample points in the lower-left and upper-right squares respectively. Each of $m/n,h/n$ converges in probability to $1/4$ by the binomial law. Given these counts and the locations of the $m$ low-square points, the $h$ high-square points are independent uniform there. Reflecting them by $R$ gives independent uniform candidates in the low square. Such a candidate is universal precisely when its southwest rectangle contains no point of the low square; mixed-square and other high-square points cannot be nonneighbors. Rescale the low square to $[0,1]^2$, and denote the area of the region of successful candidates by $B_m$. The conditional law of $U_n^\square$ is $\operatorname{Bin}(h,B_m)$.

We compute sufficient moments of $B_m$. For the $m$ low-square points, in first-coordinate order, let $D_i$, $0\le i\le m$, be the spacings between consecutive first coordinates, including zero and one, and $L_i$ the running minimum of the first $i$ second coordinates in that same order, with $L_0=1$. Then
$$B_m=\sum_{i=0}^mD_i L_i.$$
The ordered first coordinates, and hence the spacings, are independent of the second-coordinate sequence, which remains iid uniform. The vector of spacings has the uniform simplex (Dirichlet with all parameters one) distribution; its moment formulas are
$$
\mathbf E D_i=\frac1{m+1},\quad
\mathbf E D_i^2=\frac{2}{(m+1)(m+2)},\quad
\mathbf E D_iD_j=\frac{1}{(m+1)(m+2)}\quad(i\ne j).
$$
These follow by the density $m!$ on the ordered first coordinates, the unit-Jacobian change to spacings, and integration on the simplex (or the beta integral for one spacing, then exchangeability and $\sum_i D_i=1$). Also $\Pr(L_i>t)=(1-t)^i$, giving $\mathbf E L_i=1/(i+1)$ and $\mathbf E L_i^2=2/((i+1)(i+2))$, including $i=0$. Hence
$$\mathbf E B_m=\frac{H_{m+1}}{m+1}.$$

For $1\le i\le j$,
$$\operatorname{Cov}(L_i,L_j)=\frac{i}{(i+1)(j+1)(j+2)}.$$
To verify this, conditional on $L_i=t$, the minimum $L_j$ has mean
$\int_0^t(1-s)^{j-i}\,ds=[1-(1-t)^{j-i+1}]/(j-i+1)$.
Multiplying by $t$ and integrating against the density $i(1-t)^{i-1}$ gives
$$
\mathbf E[L_i L_j]=\frac{1}{j-i+1}
\left(\frac1{i+1}-\frac{i}{(j+1)(j+2)}\right).
$$
Subtracting the product of the means yields the displayed covariance formula; $L_0$ is constant so its covariances vanish.

The law of total variance conditioned on the $L_i$ gives
$$
\begin{aligned}
\mathbf E[\operatorname{Var}(B_m\mid L)]&\le
\frac{\sum_{i=0}^m\mathbf E L_i^2}{(m+1)(m+2)}\le\frac{2}{(m+1)(m+2)},\\
\operatorname{Var}(\mathbf E[B_m\mid L])&=
\frac{\operatorname{Var}(\sum_{i=0}^mL_i)}{(m+1)^2}\\
&\le\frac{\sum_{j=1}^m(2j-1)/((j+1)(j+2))}{(m+1)^2}
\le\frac{2\log(m+1)}{(m+1)^2}.
\end{aligned}
$$
The first inequality uses the spacing second-moment formulas, dropping a nonnegative subtracted square; the second uses the covariance formula and $i/(i+1)\le1$. Thus
$$\operatorname{Var}(B_m)\le\frac{2+2\log(m+1)}{(m+1)^2}.$$

It follows by Chebyshev that $B_m/\mathbf E B_m\to1$ in probability as $m\to\infty$. In the random-count setting this holds uniformly on, for example, $m\ge n/5$, which has probability tending to one. Moreover $h\,\mathbf E B_m/\log n\to1$ in probability, since $m/n$ and $h/n$ both tend to $1/4$ and $H_{m+1}\sim\log(m+1)$. Therefore $hB_m/\log n\to1$ in probability. Conditional binomial fluctuations are negligible at this scale: on $m\ge n/5$, their conditional second moment after averaging over the low sample is at most $h\,\mathbf E B_m=O(\log n)$ uniformly in the possible counts. This gives
$$U_n^\square/\log n\longrightarrow1\quad\text{in probability}.$$

Finally, a universal vertex outside the upper-right square has at least one deficit above $1/2$. The same expectation integral as before yields
$$
\mathbf E(U_n-U_n^\square)\le
2n\int_{1/2}^1\int_0^1(1-ab)^{n-1}\,db\,da
\le2\int_{1/2}^1\frac{da}{a}=2\log 2.
$$
Since the difference is nonnegative, Markov's inequality makes it $o(\log n)$ in probability. This proves the remaining assertion of the theorem.

## 5. Scope, prior work, and reproducibility

The original paper [1, Proposition 26 and Corollary 27] establishes the law of the *directed out-domination number*, not that of universal vertices of its undirected OR graph. Proposition 29 establishes undirected connectivity. Neither is the present claim. The related random threshold-graph papers on the one-weight model, the random difference/Ferrers graph literature and the deterministic threshold-digraph neighborhood literature (including [2]) have other models or different questions. The folding, classical iid insertion ranks, elementary order-statistic moments and Stirling asymptotics are tools, not claimed new probability theorems. An exact-title and problem-specific literature and public GitHub search found no explicit prior solution of this conjecture or the sharp-order failure bound. A thesis cited in [1] was located by institutional bibliographic records, not read in full. This is a limited novelty search, not a priority guarantee.

We do not address Conjecture 32 of [1] or claim resolution of random directed domination in other models. The theorem is completely analytic and is not based on simulation. The attached small exact program enumerates all relative endpoint orders up to $n=4$, validating the folding equivalence, the exact expectation and the stated upper probability bound. To test the deterministic central-plus-arm obstruction it also uses equally spaced numerical representatives of these orders; the event counts for those representatives are not probabilities for the continuous model. The finite verification is a regression only, not a premise of the asymptotic proof.

## References

[1] E. Reilly, E. R. Scheinerman and Y. Zhang, *Random Threshold Digraphs*, Electronic Journal of Combinatorics 21(2) (2014), #P2.48, DOI 10.37236/4050. Definition 9 and Conjecture 28. Actual published paper: https://www.combinatorics.org/ojs/index.php/eljc/article/download/v21i2p48/pdf/ .

[2] Marmulla and Brandes, Journal of Graph Algorithms and Applications 30 (2026), 207–235, DOI 10.7155/jgaa.v30i1.3099, deterministic threshold-digraph structural results. Primary paper independently checked: https://www.jgaa.info/index.php/jgaa/article/download/3099/3035/3839 .
