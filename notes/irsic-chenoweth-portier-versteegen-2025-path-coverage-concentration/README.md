# Concentration of long-path coverage in uniform labeled trees

**A proof of Iršič Chenoweth–Portier–Versteegen, Conjecture 5.2.**  
Research note, 2 January 2027. Independent internal review; not a claim of journal acceptance or external peer review.

## 1. Statement and prior work

For a finite graph $G$ and an integer $\ell\ge1$, write $W_\ell(G)$ for the maximum number of vertices covered by a family of pairwise vertex-disjoint paths in $G$, each having at least $\ell$ edges. The empty family is permitted. Thus a path of length $L$ has $L+1$ vertices. This is $\operatorname{cov}_{\ell}(G)$ in the final journal article [1], Sections 1 and 5.

Let $T_n$ be a uniformly chosen tree on $[n]=\{1,\ldots,n\}$. We prove:

**Theorem 1.** For every sequence of positive integers $\ell=\ell(n)=o(\sqrt n)$,
$$
\frac{\ell}{n}\,\mathbb E\left|W_\ell(T_n)-\mathbb E W_\ell(T_n)\right|\longrightarrow0.
$$
In particular, for each fixed $\delta>0$,
$$
\mathbb P\left(\left|W_\ell(T_n)-\mathbb EW_\ell(T_n)\right|
                    \ge \frac{\delta n}{\ell}\right)\longrightarrow0.
$$

The probability statement is precisely the conclusion of Conjecture 5.2 of [1] (where the number of vertices is denoted by $t$). The expectation statement is a stronger mode of convergence on the same range. We do not consider a different packing problem with merely edge-disjoint paths.

The prior result [1, Theorem 1.5 and Proposition 5.1] gives absolute constants $C_1,C_2>0$ with
$$
\mathbb EW_\ell(T_n)\le C_1 n/\ell\qquad(1\le\ell\le n),
$$
and a matching-order lower bound for $1\le\ell\le C_2\sqrt n$. We use the upper bound below. The authors prove concentration by Talagrand's inequality on the smaller range $\ell=o((n/\log n)^{1/3})$, and explain why their method does not reach the conjectured range. The same choice of normalization is in general not concentrated at the critical scale $\ell=\Theta(\sqrt n)$, as already noted in [1, immediately after Conjecture 5.2]. We make no new assertion about that scale.

The proof below uses random deletion of a fixed number of edges. The resulting forest law, the Borel law for component sizes, and its conditional representation are classical; see [2, Lemma 3 (attributed there to Moon), Theorem 5, Propositions 6–7, and Section 4.1 (Pavlov's representation)], and [3]. Our contribution is the application to the growing-length packing statistic, using a bound on the loss from deleting selected edges, a branching-process second-moment bound, and controlled two-component marginals under the fixed-total-size conditioning. We give the forest and probability calculations explicitly.

## 2. Deleting edges

For the remainder, assume $\ell=o(\sqrt n)$. It suffices to consider large $n$, so $1\le\ell\le n$. Choose
$$
c=\left\lfloor\frac{n^{3/4}}{\sqrt\ell}\right\rfloor,\qquad
p=\frac cn,\qquad \lambda=1-p.
$$
Then $c\to\infty$, $p\to0$, $p\sqrt n\to\infty$ and $p\ell\to0$. In particular, $1<c<n$ and $0<\lambda<1$ for large $n$.

Given $T_n$, delete a uniformly sampled subset of exactly $c-1$ of its $n-1$ edges. Let $F_n$ be the resulting forest, and put
$$
W=W_\ell(T_n),\qquad Z=W_\ell(F_n).
$$
A path belongs to a single connected component, so the forest statistic is the sum of the component statistics.

Fix one optimal packing in $T_n$, using any deterministic tie-breaking rule. Upon deletion of an edge of one of its current paths, split the path and keep every resulting fragment of length at least $\ell$. The two possible discarded fragments each have at most $\ell$ vertices. Edges not in the current packing do not require discarding any vertices. Moreover, every edge used in the current fragmented packing comes from the original optimal packing. If $J$ counts deleted edges belonging to the original packing, this procedure gives
$$
0\le W-Z\le 2\ell J.
$$
The original packing has at most $W$ edges. Conditional on the tree, each edge is deleted with probability $(c-1)/(n-1)$, and hence
$$
\mathbb E(W-Z)
\le 2\ell\frac{c-1}{n-1}\mathbb EW
=O(c)=o(n/\ell).                                      \tag{1}
$$
The last two steps use [1, Theorem 1.5] and $p\ell\to0$. This is a witness-sensitive use of the deletion bound, rather than charging every cut edge the full worst-case cost.

## 3. The cut forest and a conditioned branching-process law

Write the components of $F_n$ in independent uniformly random order, with sizes $s_1,\ldots,s_c$. For any particular forest on $[n]$ with these sizes, the number of trees which contain all of its edges is
$$
n^{c-2}\prod_{i=1}^c s_i.                              \tag{2}
$$
Indeed, contract the components. Each tree $H$ on the $c$ component indices can be lifted to an extension of the forest in $\prod_i s_i^{\deg_H(i)}$ ways, by choosing endpoints of the new edges. Summing over $H$ by the Prüfer-code identity gives (2). For $c=1$ the count is one. A tree containing the forest gives exactly one cut set which produces it.

Consequently, the probability of a particular forest is proportional to $\prod_i s_i$. After the components are independently ordered, the probability of their ordered size vector is proportional to
$$
\frac{n!}{\prod_i s_i!}\prod_{i=1}^c s_i^{s_i-2}
                 \prod_{i=1}^c s_i
       =n!\prod_{i=1}^c\frac{s_i^{s_i-1}}{s_i!}.
                                                               \tag{3}
$$
Here the one-vertex tree count is interpreted as one. Conditional on the ordered sizes and the sets of labels in the components, the component trees are independent uniform labeled trees on their respective label sets. Since the statistic $W_\ell$ does not depend on the labels, the same independence of their statistics holds conditional on sizes alone. These are the classical cut-forest laws of [2].

Let $\mathcal T$ be a branching-process tree whose offspring numbers are independent Poisson random variables of mean $\lambda=1-p$. Let $S=|\mathcal T|$ be its total number of vertices. Its probability generating function $B(z)=\mathbb E z^S$ satisfies
$$
B(z)=z\exp(\lambda(B(z)-1)).
$$
For $r$ independent copies $S_1,\ldots,S_r$, Lagrange inversion gives
$$
\begin{aligned}
\mathbb P(S_1+\cdots+S_r=N)
&=[z^N]B(z)^r\\
&=\frac rN[z^{N-r}]\exp(\lambda N(z-1))\\
&=\frac rN\frac{e^{-\lambda N}(\lambda N)^{N-r}}{(N-r)!},
\qquad N\ge r\ge1 .
\end{aligned}                                  \tag{4}
$$
The probability is zero for $N<r$. In particular,
$$
\mathbb P(S=s)=\frac{e^{-\lambda s}(\lambda s)^{s-1}}{s!},
\qquad s\ge1.                                         \tag{5}
$$
These are the Borel–Tanner and Borel formulae, respectively. Given a sum of $c$ sizes equal to $n$, the exponential and $\lambda$ factors in the product of (5) cancel as common factors. Equation (3) is thus exactly the law of $(S_1,\ldots,S_c)$ conditioned on $S_1+\cdots+S_c=n$.

For completeness, conditional on $S=s$, the Poisson branching-process tree, after uniform labeling, is a uniform rooted labeled tree. To see this, view the offspring trees in order. A plane rooted tree with $s$ vertices and child counts $d_v$ has probability
$$
e^{-\lambda s}\lambda^{s-1}\prod_v (d_v!)^{-1}.
$$
After assigning uniformly random distinct labels, a given rooted labeled tree can be ordered in $\prod_v d_v!$ ways. Summing these probabilities therefore cancels the factorials and gives the same mass for every rooted labeled tree of size $s$. Forgetting its root gives a uniform (unrooted) labeled tree. Thus not just the size vector but also its packing statistics have the following exact description.

Let $(S_i,Y_i)$, $1\le i\le c$, be independent copies of $(S,Y)$, where
$$
Y=W_\ell(\mathcal T).
$$
Denoting the event $\mathcal E=\{\sum_{i=1}^c S_i=n\}$, we have
$$
Z\ \stackrel{\mathrm d}{=}\ \left(\sum_{i=1}^cY_i\ \bigg|\ \mathcal E\right).
                                                               \tag{6}
$$
Both $p$ and the law of the mark $Y$ may vary with $n$.

## 4. Moments of an unconditioned packing mark

We next prove the uniform bounds
$$
\mathbb EY=O(1/(p\ell)),\qquad
\mathbb EY^2=O(1/(p^3\ell^2)),                            \tag{7}
$$
when $p\ell\le1$. These estimates are for the **unconditioned** Poisson branching process. No uniform conditional-on-size height tail or conditional packing variance estimate is needed.

For an arbitrary rooted tree, let $h=\lfloor\ell/4\rfloor$, and let $X$ be the number of its vertices whose descendant subtree has height at least $h$ (height measured in edges). Consider any path with $L\ge\ell$ edges. At its least common ancestor the path splits into two arms of lengths $a,b\ge0$, $a+b=L$, each directed away from that ancestor. The ancestor itself has a descending arm of length at least $L/2\ge h$. Along either arm, at most $h$ vertices can lack a descendant at distance $h$ on that arm. Thus at least $L+1-2h\ge (L+1)/2$ of the path's vertices are counted by $X$. For $h=0$ every vertex is counted. As the paths in a packing have disjoint vertex sets, we obtain the deterministic inequality
$$
W_\ell(\mathcal T)\le 2X.                               \tag{8}
$$

Let $q_j$ denote the probability that a Poisson($\lambda$) branching-process tree has height at least $j$. The offspring recursion gives
$$
q_0=1,\qquad q_{j+1}=1-e^{-\lambda q_j}
              \le q_j-\frac{q_j^2}{3}.
$$
For the inequality, use $\lambda\le1$ and, for $0\le x\le1$, the bound $e^{-x}\ge1-x+x^2/3$. Taking reciprocals gives $1/q_{j+1}\ge 1/q_j+1/3$, so $q_j\le3/(j+3)$ (the bound also holds if a probability vanishes). In particular $q=q_h=O(1/\ell)$, including $h=0$.

Let $D$ be the root offspring count, $X_i$ the tall-fringe counts in its child subtrees, and $A$ the indicator that the root has height at least $h$. The decomposition
$$
X=A+\sum_{i=1}^{D}X_i
$$
does not require $A$ to be independent of the child subtrees. The moments are finite because $X\le S$ and $\lambda<1$. The elementary moments of total progeny are
$$
\mathbb ES=\frac1p,\qquad \mathbb ES^2=\frac1{p^3}.
                                                               \tag{9}
$$
For example, the recursion $S=1+\sum_{i=1}^{D}S_i$ gives $\mathbb ES=1+\lambda\mathbb ES$. Squaring and using $\mathbb ED(D-1)=\lambda^2$ gives
$$
p\,\mathbb ES^2=1+2\lambda\mathbb ES+\lambda^2(\mathbb ES)^2
               =p^{-2}.
$$
The use of these moments is justified first for generation-truncated trees, whose means and second moments are bounded by the right-hand solutions, and then by monotone convergence.

Taking expectations and squaring the decomposition of $X$ now yields
$$
\begin{aligned}
\mathbb EX&=\frac q p,\\
p\,\mathbb EX^2
 &=q+2\mathbb E\left[A\sum_{i=1}^D X_i\right]
                         +\lambda^2(\mathbb EX)^2\\
 &\le q+2\lambda\mathbb EX+\lambda^2(\mathbb EX)^2.
\end{aligned}
$$
Here $A\le1$, the $X_i$ are independent conditional on $D$, and are independent of $D$ before forming $A$. Using $q=O(1/\ell)$ and $p\ell\le1$ gives
$$
\mathbb EX^2=O\left(\frac1{p\ell}
                  +\frac1{p^2\ell}+\frac1{p^3\ell^2}\right)
            =O(1/(p^3\ell^2)).
$$
Together with (8) this proves (7).

We also need a weighted tail bound on the component size. With $K>0$, Markov's inequality from (9) and Cauchy–Schwarz from (7) give
$$
\begin{aligned}
\mathbb P(S>K/p^2)&\le p/K,\\
\mathbb E\left[Y\,\mathbf1_{\{S>K/p^2\}}\right]
   &\le \sqrt{\mathbb EY^2\ \mathbb P(S>K/p^2)}
     =O(1/(p\ell\sqrt K)).
\end{aligned}                                                    \tag{10}
$$
The constants in (7) and (10) are absolute.

## 5. Controlling the fixed-total-size conditioning

We show that the conditioning in (6) changes the first and mixed second moments by quantities negligible on the scales in (7). We will use only the exact distribution (4) and elementary Poisson estimates.

For $j\in\{1,2\}$ and a possible sum $s$ of the first $j$ sizes, set
$$
R_j(s)=
\frac{\mathbb P(S_{j+1}+\cdots+S_c=n-s)}
     {\mathbb P(S_1+\cdots+S_c=n)}.
$$
Write $N=n-s$, $r=c-j$, and $m=N-r$. When $N<r$, set $R_j(s)=0$. Otherwise (4), with $p=c/n$ and $\lambda=1-p$, gives
$$
R_j(s)
=\frac{r/N}{p}\,
    \frac{\pi_{\lambda N}(m)}{\pi_{\lambda n}(\lambda n)},
\qquad
\pi_\mu(k)=e^{-\mu}\mu^k/k! .                             \tag{11}
$$
The denominator index $\lambda n=n-c$ is a positive integer for large $n$.

We claim
$$
\sup_s R_j(s)=O(1),\qquad
\sup_{j\le s\le K/p^2}|R_j(s)-1|\longrightarrow0
\quad\text{for each fixed }K>0.                         \tag{12}
$$
All bounds refer to $n\to\infty$ and hold for both $j=1,2$.

By Stirling's formula,
$$
\pi_{\lambda n}(\lambda n)
   \sim\frac1{\sqrt{2\pi\lambda n}},
$$
which is of order $n^{-1/2}$ because $p\to0$. For $N\ge n/2$, $\pi_{\lambda N}(m)\le C/\sqrt N$ uniformly in $m$. This follows from the Poisson mass ratio $\pi_\mu(k+1)/\pi_\mu(k)=\mu/(k+1)$ and Stirling at a maximizing integer. The factor $(r/N)/p$ is at most $n/N\le2$, proving the first bound in this case.

When $r\le N<n/2$, the deviation from the Poisson mean satisfies
$$
\lambda N-m = r-pN \ge c/3
$$
for large $n$. If $m\ge\lambda N/2$, Stirling's formula implies
$$
\pi_{\lambda N}(m)
\le \frac{C}{\sqrt N}
     \exp\left(-\frac{(r-pN)^2}{2\lambda N}\right).
$$
Indeed, for $0<m\le\mu$ the exponent in the Stirling expression for $\pi_\mu(m)$ is the negative of
$$
I_\mu(m)=\mu-m+m\log(m/\mu)\ge\frac{(\mu-m)^2}{2\mu};
$$
the inequality follows from integrating the derivative of $(1-u)\log(1-u)+u$ for $u=(\mu-m)/\mu$. The condition $m\ge\lambda N/2$ ensures the square-root prefactor is $O(N^{-1/2})$. Recalling (11), we get
$$
R_j(s)\le C(n/N)^{3/2}\exp(-a c^2/N)
$$
with an absolute $a>0$. This is uniformly bounded: $c^2/n\to\infty$, so for all large $n$ the expression is bounded by $C x^{3/2}e^{-a x}$ with $x=n/N\ge2$.

If instead $m<\lambda N/2$ (including $m=0$), the Poisson lower-tail bound gives $\pi_{\lambda N}(m)\le e^{-\lambda N/8}$. This follows by the exponential Markov inequality, or the same lower-tail rate inequality. Here $N\ge r=c-j$, so (11) is at most $C n^{3/2}e^{-a'(c-j)}$ for a fixed $a'>0$, tending to zero because $c/\sqrt n\to\infty$. This completes the uniform upper bound.

For the convergence to one, suppose $s\le K/p^2$ with $K$ fixed. Since $np^2\to\infty$, we have $N/n\to1$ uniformly, and therefore $(r/N)/p=(1-j/c)n/N\to1$. In addition,
$$
m-\lambda N=j-ps,\qquad |j-ps|\le j+K/p=o(\sqrt N).
$$
Stirling's formula at such a central deviation gives
$$
\pi_{\lambda N}(m)=\frac{1+o(1)}{\sqrt{2\pi\lambda N}}
$$
uniformly. In detail, $m/(\lambda N)\to1$, the square-root prefactor is asymptotic to $(2\pi\lambda N)^{-1/2}$, and $I_{\lambda N}(m)=O((m-\lambda N)^2/N)=o(1)$ by the Taylor expansion of $u\log u-u+1$ near $1$. Both $m$ and $\lambda N$ tend to infinity uniformly. The ratio of Poisson masses in (11) therefore tends to one, proving (12).

## 6. Conditional variance and conclusion

Write $\mathbb E_*[\cdot]=\mathbb E[\cdot\mid\mathcal E]$ and $\mu_Y=\mathbb EY$. Independence of the component marks before conditioning gives
$$
\begin{aligned}
\mathbb E_*Y_1&=\mathbb E[Y_1 R_1(S_1)],\\
\mathbb E_*Y_1^2&=\mathbb E[Y_1^2R_1(S_1)],\\
\mathbb E_*(Y_1Y_2)&=\mathbb E[Y_1Y_2R_2(S_1+S_2)].
\end{aligned}                                                   \tag{13}
$$
These identities are valid even when a mark depends on more than its component size, since the other components are independent of the entire marked components in the numerator.

Using the uniform bound in (12) and (7) gives immediately
$$
\mathbb E_*Y_1^2=O(1/(p^3\ell^2)).
                                                               \tag{14}
$$
To handle the first identity in (13), split into $S_1\le K/p^2$ and its complement. On the first event, (12) gives a uniform $o(1)$ error multiplying $\mathbb EY_1=O(1/(p\ell))$. On the complement, (10) and the boundedness of $R_1$ give an error $O(1/(p\ell\sqrt K))$. First let $n\to\infty$ with $K$ fixed, then take $K\to\infty$. We obtain
$$
\mathbb E_*Y_1=\mu_Y+o(1/(p\ell)).
                                                               \tag{15}
$$

For the last identity of (13), use the event that both $S_1$ and $S_2$ are at most $K/p^2$. Their sum is then at most $2K/p^2$, so (12) applies with $2K$. The error on this event is $o(1)(\mathbb EY)^2$. Independence and (10) bound the product-weighted complement by
$$
\begin{aligned}
&\mathbb E\left[Y_1Y_2\mathbf1_{\{S_1>K/p^2\ \text{or}\ S_2>K/p^2\}}\right]\\
&\qquad\le 2\mu_Y\mathbb E[Y\,\mathbf1_{\{S>K/p^2\}}]
=O(1/(p^2\ell^2\sqrt K)).
\end{aligned}
$$
Using the uniform bound on $R_2$ and again sending $n$ to infinity before $K$, we conclude
$$
\mathbb E_*(Y_1Y_2)=\mu_Y^2+o(1/(p^2\ell^2)).
                                                               \tag{16}
$$
By (7) and (15), $(\mathbb E_*Y_1)^2=\mu_Y^2+o(1/(p^2\ell^2))$. Combining (14)–(16), exchangeability and (6), we have
$$
\begin{aligned}
\operatorname{Var}(Z)
 &=c\big(\mathbb E_*Y_1^2-(\mathbb E_*Y_1)^2\big)\\
 &\quad+c(c-1)\big(\mathbb E_*(Y_1Y_2)-(\mathbb E_*Y_1)^2\big)\\
 &=O\left(\frac{c}{p^3\ell^2}\right)
    +o\left(\frac{c^2}{p^2\ell^2}\right)\\
 &=O\left(\frac{n}{p^2\ell^2}\right)
    +o\left(\frac{n^2}{\ell^2}\right)
  =o\left(\frac{n^2}{\ell^2}\right).
\end{aligned}
$$
In the third line, the variance of a single mark is bounded as indicated, and the covariance term is bounded in absolute value. The final equality uses $np^2\to\infty$.

It remains to pass from the cut forest back to the original tree. The expectations in the joint cut experiment satisfy
$$
|\mathbb E W-\mathbb E Z|=\mathbb E(W-Z),
$$
because $Z\le W$. Equation (1), the triangle inequality and Cauchy–Schwarz give
$$
\begin{aligned}
\mathbb E|W-\mathbb EW|
&\le \mathbb E(W-Z)+\mathbb E|Z-\mathbb EZ|
                  +|\mathbb EZ-\mathbb EW|\\
&\le 2\mathbb E(W-Z)+\sqrt{\operatorname{Var}(Z)}
 =o(n/\ell).
\end{aligned}
$$
The distribution of $W$ is unchanged by adding the random cut experiment. This proves Theorem 1. Markov's inequality applied to the last display proves the original probability statement for every $\delta>0$.

## 7. Scope, reproducibility and references

The complete mathematical argument is in Sections 2–6. The only prior packing estimate used is the upper first-moment bound from [1, Theorem 1.5]. In particular, neither a Talagrand estimate outside its established range nor an asymptotic conditional central limit theorem has been assumed. The classical forest-size conditioning [2–3] is used with two explicitly controlled marginals and with moments of the growing-length mark itself. This is a proof of Conjecture 5.2 as printed in the final version of [1]; it is not a result about every related random-graph question in that paper.

A bounded search of current scholarly sources for the exact conjecture, its long-path statistic, and the cut-forest approach, together with a bounded public GitHub search, found no earlier proof of this exact conclusion. This is a record of the checks made, not an assertion of absolute priority.

The companion standard-library Python program exhaustively checks small labeled trees, all their edge-cut subsets, exact optimal path-packing values and deletion losses, and the deterministic tall-fringe inequality. It also verifies the weighted forest extension count, the Borel size-multiset law, and Borel–Tanner coefficient arithmetic. These finite checks illustrate the identities and inequalities; they are not a computational substitute for the unbounded asymptotic proof.

**References.**

[1] Vesna Iršič Chenoweth, Julien Portier and Leo Versteegen, *Packing Paths in Sparse Random Graphs*, Random Structures & Algorithms **67**(1) (2025), e70022. DOI: [10.1002/rsa.70022](https://doi.org/10.1002/rsa.70022). Final journal text: [publisher full article](https://onlinelibrary.wiley.com/doi/full/10.1002/rsa.70022), Section 1, Theorem 1.5 and Section 5, Proposition 5.1 and Conjecture 5.2. The final text uses vertex-disjoint paths.

[2] Jim Pitman, *Coalescent Random Forests*, Journal of Combinatorial Theory, Series A **85**(2) (1999), 165–193. DOI: [10.1006/jcta.1998.2919](https://doi.org/10.1006/jcta.1998.2919). [Author's full PDF](https://www.stat.berkeley.edu/~pitman/457.pdf): Lemma 3 (p. 167), Theorem 5 (p. 169), Propositions 6–7 (p. 173), Section 4.1 (p. 174).

[3] Yu. L. Pavlov, *Limit theorems for the number of trees of a given size in a random forest*, Mathematics of the USSR-Sbornik **32**(3) (1977), 335–345. DOI: [10.1070/SM1977v032n03ABEH002390](https://doi.org/10.1070/SM1977v032n03ABEH002390). See also the attribution and conditional Borel formulation in [2, Section 4.1].

## Appendix. Exact finite checks

Run the following code using Python 3.10 or later (no third-party packages). It is also provided as the separate file verify.py.

```python
#!/usr/bin/env python3
"""Exact small-instance checks; not a substitute for the asymptotic proof."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, factorial, prod


def prufer_tree(n, code):
    deg = [1] * n
    for v in code:
        deg[v] += 1
    edges = []
    for v in code:
        u = next(i for i in range(n) if deg[i] == 1)
        edges.append(tuple(sorted((u, v))))
        deg[u] -= 1
        deg[v] -= 1
    edges.append(tuple(i for i in range(n) if deg[i] == 1))
    return tuple(sorted(edges))


def adjacency(n, edges):
    adj = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        adj[u].append((v, i))
        adj[v].append((u, i))
    return adj


def all_paths(n, edges):
    adj = adjacency(n, edges)
    out = []
    for a in range(n):
        todo = [(a, -1, 1 << a, 0)]
        while todo:
            v, parent, vs, es = todo.pop()
            if a < v:
                out.append((vs, es))
            for w, i in adj[v]:
                if w != parent:
                    todo.append((w, v, vs | (1 << w), es | (1 << i)))
    assert len(out) == comb(n, 2)
    return out


def best(n, paths, ell, cut):
    candidates = [(vs, es) for vs, es in paths
                  if es.bit_count() >= ell and not es & cut]
    groups = [[(vs, es) for vs, es in candidates if vs >> i & 1]
              for i in range(n)]

    @lru_cache(None)
    def rec(left):
        if not left:
            return (0, 0)
        b = left & -left
        i = b.bit_length() - 1
        ans = rec(left ^ b)
        for vs, es in groups[i]:
            if left & vs == vs:
                val, used = rec(left ^ vs)
                alt = (val + vs.bit_count(), used | es)
                ans = max(ans, alt)
        return ans

    return rec((1 << n) - 1)


def heights(n, edges, root):
    adj = adjacency(n, edges)
    result = [0] * n

    def go(v, parent):
        result[v] = max((1 + go(w, v) for w, _ in adj[v]
                         if w != parent), default=0)
        return result[v]

    go(root, -1)
    return result


def sizes(n, edges):
    adj = adjacency(n, edges)
    unseen = set(range(n))
    parts = []
    while unseen:
        todo = [min(unseen)]
        unseen.remove(todo[0])
        k = 0
        while todo:
            v = todo.pop()
            k += 1
            for w, _ in adj[v]:
                if w in unseen:
                    unseen.remove(w)
                    todo.append(w)
        parts.append(k)
    return tuple(sorted(parts))


def weight(s):
    return Fraction(s ** (s - 1), factorial(s))


def power(n, r):
    # coefficient of z^n in (sum_{s>=1} weight(s) z^s)^r
    if not r:
        return Fraction(int(n == 0))
    if n < r:
        return Fraction(0)
    return Fraction(r * n ** max(n-r-1, 0),
                    factorial(n-r) * (n if n == r else 1))


def check_series(N=20):
    prev = [Fraction(1)] + [Fraction(0)] * N
    checks = 0
    for r in range(1, N + 1):
        cur = [sum((prev[n-s] * weight(s) for s in range(1, n+1)),
                   Fraction(0)) for n in range(N + 1)]
        for n in range(N + 1):
            assert cur[n] == power(n, r)
            checks += 1
        prev = cur
    print("Borel-Tanner coefficient identities:", checks)


def check_trees(max_n=6):
    trees = cut_pairs = packing_checks = tall_checks = forest_checks = 0
    for n in range(2, max_n + 1):
        forests = Counter()
        for code in product(range(n), repeat=n-2):
            edges = prufer_tree(n, code)
            paths = all_paths(n, edges)
            trees += 1
            opt = [None] + [best(n, paths, ell, 0) for ell in range(1, n+1)]
            for root in range(n):
                hs = heights(n, edges, root)
                for ell in range(1, n+1):
                    assert opt[ell][0] <= 2 * sum(h >= ell//4 for h in hs)
                    tall_checks += 1
            for cut in range(1 << (n-1)):
                remaining = tuple(e for i,e in enumerate(edges) if not cut >> i & 1)
                forests[remaining] += 1
                cut_pairs += 1
                for ell in range(1, n+1):
                    val, used = opt[ell]
                    z, _ = best(n, paths, ell, cut)
                    assert 0 <= val-z <= 2*ell*(used & cut).bit_count()
                    packing_checks += 1
        hist = Counter()
        for es, multiplicity in forests.items():
            ss = sizes(n, es)
            r = len(ss)
            expected = 1 if r == 1 else n**(r-2)*prod(ss)
            assert multiplicity == expected
            hist[ss] += multiplicity
            forest_checks += 1
        for ss, count in hist.items():
            r = len(ss)
            orders = factorial(r)//prod(factorial(v) for v in Counter(ss).values())
            prob = Fraction(count, n**(n-2)*comb(n-1, r-1))
            assert prob == orders*prod(weight(s) for s in ss)/power(n, r)
        print("n =", n, "distinct forests =", len(forests),
              "size multisets =", len(hist))
    print("Pruefer trees:", trees, "tree/cut pairs:", cut_pairs)
    print("Optimal-packing cut checks:", packing_checks)
    print("Rooted tall-fringe checks:", tall_checks)
    print("Forest completion checks:", forest_checks)


def check_long_paths():
    checks = 0
    for L in range(1, 101):
        for ell in range(1, L+1):
            h = ell//4
            for a in range(L+1):
                b = L-a
                tall = 1 + max(0,a-h) + max(0,b-h)
                assert 2*tall >= L+1
                checks += 1
    print("Long-path arm arithmetic checks:", checks)


if __name__ == "__main__":
    check_series()
    check_trees()
    check_long_paths()
    print("All exact finite checks passed.")
```
