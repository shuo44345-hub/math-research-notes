# The limiting directed diameter of random threshold digraphs

**Disclosure.** Developed with AI collaboration and independently reviewed by AI reviewers; not peer reviewed.

**Abstract.** Reilly, Scheinerman and Zhang (2014, Conjecture 32) predicted the limiting directed-diameter distribution of a random threshold digraph conditioned on strong connectivity. We disprove their proposed constants and obtain the correct distribution: diameter four has limiting probability \((8\log 2-3)/9\), and diameter three has the complementary probability. The conditional distribution converges in total variation at rate \(O(\log n/n)\). The proof uses the two extremal vertices and the lengths of two terminal runs in a random order representation.

## 1. Model, question and prior results

Let \(D_n\) have vertex set \(\{1,\ldots,n\}\). Independently sample \(X_i,Z_i\) uniformly on \([0,1]\), and for distinct vertices set
\[
i\longrightarrow j \quad\Longleftrightarrow\quad X_i>Z_j .
\]
This is the model of Reilly, Scheinerman and Zhang [1, Definition 9], with \(Z_i=1-Y_i\). All \(2n\) endpoints are distinct almost surely. Their order is a uniformly random permutation of the \(2n\) labelled endpoints. All distances here are directed distances in the loopless digraph.

Write \(S_n\) for the event of strong connectivity, and interpret diameter only on \(S_n\). Their Conjecture 32 [1, Section 4.3, p. 24] predicts, conditional on \(S_n\), limiting masses \(3/4\) at diameter three and \(1/4\) at diameter four, and zero elsewhere. It is distinct from their Conjecture 28 about universal vertices of the underlying simple graph.

The original paper already proves that \(\Pr(S_n)\to1/4\) and that the conditional diameter is at most four with high probability (Proposition 30 and Corollary 31). We explicitly use the quantitative bound of Proposition 30; these connectivity results themselves are not new here.

**Theorem.** Put
\[
q=\frac{8\log 2-3}{9}.
\]
For \(n\to\infty\),
\[
\begin{aligned}
\Pr(\operatorname{diam}(D_n)=4\mid S_n)&=q+O(\log n/n),\\
\Pr(\operatorname{diam}(D_n)=3\mid S_n)&=1-q+O(\log n/n),\\
\Pr(\operatorname{diam}(D_n)\notin\{3,4\}\mid S_n)&=O(\log n/n).
\end{aligned}
\]
In particular, \(q>1/4\), so Conjecture 32 is false.

## 2. A deterministic extremal-distance reduction

For any strict representation of a threshold digraph of this form, let \(a\) minimize \(X_i\) and \(b\) maximize \(Z_i\). Suppose \(a\ne b\) and there is a directed path from \(a\) to \(b\). Then the digraph is strongly connected and its diameter equals \(d(a,b)\).

To see this, choose a shortest such path, of length \(d\). If \(d=1\), the inequality \(X_a>Z_b\) implies every ordered pair of distinct vertices is an arc. If \(d\ge2\), consider the path \(a,v_1,\ldots,v_{d-1},b\). For any distinct \(u,v\), replace its first and last vertices by \(u,v\), respectively. The endpoint inequalities still hold, because \(X_u\ge X_a\) and \(Z_v\le Z_b\). If consecutive vertices coincide, omit the repeated vertex; no actual loop is needed. All consecutive distinct pairs are arcs, and any remaining repeated vertices can be removed by erasing closed subwalks. Thus there is a path from \(u\) to \(v\) of length at most \(d\). The pair \((a,b)\) itself realizes \(d\), which proves the claim.

## 3. The two terminal runs and their label sets

Let \(E\) be the event that the smallest of all \(2n\) endpoints is of type \(Z\) and the largest is of type \(X\). For \(n>1\), strong connectivity implies \(E\): otherwise some vertex has out-degree or in-degree zero. The probability of \(E\) is \(n/(4n-2)\). Let \(G_4\) denote strong connectivity with diameter at most four. Proposition 30 of [1] gives, for \(n>3\),
\[
\Pr(G_4)\ge \frac{n-H_{n-1}}{4n-2},\qquad
\Pr(G_4^c\mid E)\le \frac{H_{n-1}}n,
\tag{1}
\]
where \(H_m=\sum_{j=1}^m 1/j\), since \(G_4\subseteq E\).

On \(E\), let \(R\) be the number of initial \(Z\) endpoints before the first \(X\), and \(L\) the number of final \(X\) endpoints after the last \(Z\). They are positive. Let \(A\) be the vertex labels of the \(R\) initial endpoints, and \(B\) the vertex labels of the \(L\) final endpoints. These are the possible out-neighbors of \(a\) and in-neighbors of \(b\), respectively, except that a self-neighbor is excluded in the actual digraph.

Define the good-label event
\[
C=\bigl\{(A\cup\{b\})\cap(B\cup\{a\})=\varnothing\bigr\}.
\]
If \(R=n\) or \(L=n\), then \(C\) is impossible. On \(C\), the four sets \(A,B,\{a\},\{b\}\) are pairwise disjoint, since \(b\notin A\) and \(a\notin B\) when \(R,L<n\). Also the first \(X\) precedes the last \(Z\); otherwise all \(Z\)'s would precede all \(X\)'s and \(R=L=n\).

Thus on \(C\) there is neither a direct arc \(a\to b\) nor a path of length two from \(a\) to \(b\). There is a length-three path exactly when some \(s\in A,t\in B\) satisfy \(X_s>Z_t\). No such path exists precisely when
\[
\max_{s\in A}X_s<\min_{t\in B}Z_t.
\tag{2}
\]
The disjoint sets ensure all proposed path vertices are distinct.

Conditional on \(E,R=r,L=\ell\), fix the exact labels in the initial \(r\) positions and the following first \(X\) position, and in the final \(\ell\) positions and the preceding last \(Z\) position, provided \(r,\ell<n\). The remaining labelled endpoints have unrestricted uniform order. Whether \(C\) holds is already determined by the fixed labels. On \(C\), all \(r+\ell\) distinct endpoints appearing in (2) are among the remaining endpoints. Their relative order is uniform. Hence the conditional probability of (2), for each fixed choice giving \(C\), is
\[
\binom{r+\ell}{r}^{-1}.
\tag{3}
\]

We next bound the exceptional labels. Conditional on the endpoint-type word, the two label permutations (within the \(X\)'s and within the \(Z\)'s) are independent uniform permutations. If \(R=r,L=\ell<n\), the two subsets in the definition of \(C\) are independent uniform subsets of sizes \(r+1,\ell+1\). The probability they intersect is at most the expected size of the intersection, \((r+1)(\ell+1)/n\). This bound also holds if either run has length \(n\), when the right side is at least one.

The conditional run tails satisfy
\[
\Pr(R>u\mid E)\le 2^{-u},\qquad
\Pr(L>u\mid E)\le 2^{-u}\quad(u=0,1,2,\ldots).
\tag{4}
\]
Indeed, after the two extreme types are fixed, the interior is a uniform word of \(n-1\) symbols of each type. The first \(u\) interior symbols must all be \(Z\) for \(R>u\), with conditional probabilities of further \(Z\)'s at most \(1/2\); the other end is symmetric. If \(u\ge n\), the event is impossible. Consequently the second moments of both run lengths are bounded uniformly in \(n\), and Cauchy–Schwarz gives
\[
\Pr(C^c\mid E)\le \frac{\mathbb E[(R+1)(L+1)\mid E]}n=O(1/n).
\tag{5}
\]

## 4. Approximation by independent geometric runs

Under \(E\), the distribution of \((R,L)\) is within \(O(1/n)\) in total variation of independent geometric random variables \((R_0,L_0)\) satisfying
\[
\Pr(R_0=r)=\Pr(L_0=r)=2^{-r}\quad(r=1,2,\ldots).
\tag{6}
\]

Here is a coupling proof. Fix the known first \(Z\) and last \(X\), and reveal the remaining symbols, first from the left until the first \(X\) is revealed, then from the right until the first \(Z\) is revealed. Compare the draws without replacement from the balanced interior population with independent fair types, using a common independent uniform random variable at each draw. In the ideal fair process the two waiting times are independent and have the distribution (6), and their sum \(T=R_0+L_0\) has bounded second moment.

After \(t\) draws, of which \(z\) are \(Z\), the probability of \(Z\) in the finite process is \((n-1-z)/(2n-2-t)\), whose deviation from \(1/2\) is at most \(t/[2(2n-2-t)]\). Before the first discrepancy, the two processes choose the same end and have identical histories. Truncate at \(n-1\) draws so the two finite reveal fronts cannot meet. For \(0\le t\le n-2\), the conditional chance of a discrepancy on the next draw is at most \(t/[2(n-1)]\). The probability of any discrepancy before the ideal stopping time or of truncation is therefore at most
\[
\frac{1}{2(n-1)}\sum_{t=0}^{n-2}t\,\Pr(T>t)+\Pr(T>n-1)=O(1/n).
\]
The sum is bounded by the finite second moment of \(T\); the final tail is bounded by its finite mean divided by \(n-1\). On the complement of this exceptional event, the finite and ideal run lengths agree, proving the total-variation estimate.

## 5. Conditional diameter law

Within \(C\cap G_4\), the deterministic reduction in Section 2 shows that the diameter is four exactly when (2) holds, and otherwise is three. Equations (3) and (5) imply that the conditional probability of \(C\) and (2), given \(E\), differs from \(\mathbb E[\binom{R+L}{R}^{-1}\mid E]\) by \(O(1/n)\). The intersection with \(G_4\) changes this probability by at most \(H_{n-1}/n\) by (1). Therefore
\[
\Pr(S_n,\operatorname{diam}(D_n)=4\mid E)=
\mathbb E\left[\binom{R+L}{R}^{-1}\biggm|E\right]+O(\log n/n).
\]
Here and below, an event specifying a finite diameter implicitly includes strong connectivity. Since \(G_4\subseteq S_n\subseteq E\), (1) also gives \(\Pr(S_n\mid E)=1-O(\log n/n)\). Dividing by this probability and using the total-variation estimate of Section 4 yields
\[
\Pr(\operatorname{diam}(D_n)=4\mid S_n)=
\sum_{r,\ell\ge1}\frac{2^{-r-\ell}}{\binom{r+\ell}{r}}
+O(\log n/n).
\tag{7}
\]
The conditional probability of a diameter other than three or four is bounded by \(\Pr(C^c\cup G_4^c\mid E)/\Pr(S_n\mid E)\), hence is \(O(\log n/n)\). This also determines the diameter-three probability.

For completeness, the sum in (7) has a simple closed form. Given \(R_0,L_0\) from (6), sample independently \(R_0\) uniform values and another \(L_0\) uniform values in \([0,1]\). The probability that every first-group value is smaller than every second-group value is exactly the sum in (7). The maximum of the first group has distribution function \(x/(2-x)\), by summing the geometric series, and the minimum of the second group has survival function \((1-x)/(1+x)\). By independence the probability in question is
\[
\begin{aligned}
q&=\int_0^1\frac{2(1-x)}{(2-x)^2(1+x)}\,dx\\
 &=\int_0^1\left[
 \frac{4}{9(1+x)}+\frac{4}{9(2-x)}
 -\frac{2}{3(2-x)^2}\right]\,dx\\
 &=\frac89\log2-\frac13.
\end{aligned}
\]
It differs strictly from the conjectured \(1/4\): the terms of the series in (7) for \(r+\ell=2,3,4\) sum to \(1/8+1/12+1/24=1/4\), and the subsequent terms are positive. Numerically the limiting masses at diameters three and four are about \(0.7172025\) and \(0.2827975\), respectively. This proves the theorem.

## 6. Provenance and verification

The random-order model and the quantitative strong-connectivity bound used above are expressly due to [1]. The extremal-distance argument, two-run calculation and corrected constants address the separate unsolved-in-that-paper assertion of Conjecture 32. The later work [2] treats deterministic neighborhood inclusions and threshold/Ferrers relations; it does not analyze this limiting diameter law. Targeted literature and public GitHub searches using the article title, authors, conjecture number, and directed-diameter terminology did not locate a proof or corrected constants for this specific conjecture. This is a scoped prior-art check, not an absolute priority claim.

The theorem is proved analytically. The optional exact small-order regression in the accompanying source archive uses independent finite order permutations, graph distances, and rational counting, checking the deterministic reductions and conditional-order identity. It is not used to extrapolate the theorem or establish novelty.

## References

[1] E. Reilly, E. Scheinerman, and Y. Zhang, Random Threshold Digraphs, Electronic Journal of Combinatorics 21(2) (2014), P2.48. DOI: 10.37236/4050. Original journal PDF: https://www.combinatorics.org/ojs/index.php/eljc/article/download/v21i2p48/pdf/ . Definition 9, Proposition 30, Corollary 31, Conjecture 32.

[2] G. Marmulla and U. Brandes, On Relations between Neighborhoods of Threshold and Ferrers Digraphs, Journal of Graph Algorithms and Applications 30(1) (2026), 207–235. DOI: 10.7155/jgaa.v30i1.3099. Journal PDF: https://www.jgaa.info/index.php/jgaa/article/download/3099/3035/3839 .
