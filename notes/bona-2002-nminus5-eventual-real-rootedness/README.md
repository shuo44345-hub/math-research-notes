---
title: "Eventual real-rootedness in the near-maximal stack-sorting regime"
subtitle: "A partial result on Bóna's 2002 conjecture"
author: "AI-assisted research note with independent internal mathematical checks"
date: "2027-01-01"
---

## Abstract

Let \(W_{n,t}(x)\) be the descent generating polynomial of the permutations of \([n]\) sorted by at most \(t\) iterations of West's stack-sorting map. We prove that \(W_{n,n-5}(x)\) has \(n-1\) distinct negative roots for every \(n\geq10^{44}\). The threshold is deliberately coarse. The proof combines an existing bounded marked-word description of the complement with a descent-weighted generating function and uniform sign tests at two families of negative real points. The first family uses the ordinary power-series representation of Eulerian transforms; the second uses the complex poles of the exponential generating function. No enumeration at such large \(n\) is performed. This result does not settle the remaining finite range of the \(n-5\) case or Bóna's general conjecture.

## 1. Statement and scope

For a word \(\pi\) with distinct letters, West's map \(s\) fixes the empty word and is given recursively by \(s(LMR)=s(L)s(R)M\), where \(M\) is the maximum letter. Write \(\mathcal W_{n,t}=\{\pi\in S_n:s^t(\pi)=12\cdots n\}\) and
\[
W_{n,t}(x)=\sum_{\pi\in\mathcal W_{n,t}}x^{\operatorname{des}(\pi)},\qquad
A_n(x)=\sum_{\pi\in S_n}x^{\operatorname{des}(\pi)}.
\]
Here \(A_0(x)=1\). The conjecture attributed to Bóna [1] asks that \(W_{n,t}\) be real-rooted for all positive \(n,t\); see Zhang [2, Conjecture 1.1] and Defant [3, Conjecture 1.4] for exact numbered formulations. Bóna proved symmetry and unimodality of these descent coefficients [1]. The cases \(t=1,2,n-1,n-2\) are classical; see [2,3,4]. The formulas for \(t=n-3,n-4\) appear in [5], and [6] proves the real-rootedness of the \(n-3\) case. A subsequent journal article entitled *Real-rootedness of the descent polynomials of (n-3)- and (n-4)-stack-sortable permutations* (DOI \(\text{10.1016/j.jcta.2026.106300}\)) is listed by the publisher; we do not claim a result for either case. Defant's more recent nonreal-rooted example [9, Proposition 9.1] concerns an individual stack-sorting fiber, not the whole class of \(t\)-stack-sortable permutations.

**Theorem 1.** For every integer \(n\geq10^{44}\), the polynomial \(W_{n,n-5}(x)\) has \(n-1\) distinct negative real zeros.

Write \(W_n=W_{n,n-5}\) and \(B_n=A_n-W_n\). The decreasing as well as the increasing permutation is sorted in at most one pass, so \(W_n\) is monic of degree \(n-1\) and has constant coefficient one. Its symmetry is the classical result of [1]. It is therefore enough to find the appropriate number of alternating signs on \([-1,0)\).

The scalar enumeration of \(W_{n,n-5}(1)\) is a different problem, namely Claesson–Dukes–Steingrímsson [7, Conjecture 2.4]. A public proof report [8] claims that formula and describes a bounded eleven-mark enumeration using the filtered-prefix principle of Jerry Zhang [10, Theorems 1.5 and 2.1]. We use that marked-order method, crediting it explicitly, and give the relevant structural argument below; our proof does not assume the enumerated count, coefficient table, or reported Lean verification in [8]. The new assertion here is the eventual real-rootedness of the descent-weighted polynomial, not the unweighted enumeration or the marked-word description.

## 2. The bounded templates for the complement

For a word \(U\), let \(p(U)\) be the output of one stack pass *before* the last flush. The last flush contains exactly the right-to-left maxima of \(U\). Define
\[
h(U)=\min\{i\geq0:p^i(U)=\varnothing\},\qquad e(U)=|U|-h(U).
\]
If \(U\) is nonempty with \(r(U)\) right-to-left maxima, its length drops by \(r(U)\) under \(p\), and
\[
e(U)=r(U)-1+e(p(U)). \tag{1}
\]
If the maximum is last, then \(p(U)\) is the stack-sorted word of the other entries, so it is empty or itself ends in its maximum. In that case \(e(U)=0\). Thus every round preceding a first nonempty maximum-last state costs at least one unit of excess.

For a permutation \(\pi\) and value \(b\), let \(X_b\) be the larger entries before \(b\), in their original order, and \(t_b\) the number of larger entries after \(b\). Its sorting depth is
\[
\operatorname{depth}(\pi)=\max_b h(X_b).
\tag{2}
\]
This is the filtered-prefix principle [10]; a direct proof is as follows. An originally ordered pair stays ordered in a stack pass. An inversion \(a>b\) stays inverted precisely if a larger letter than \(a\) occurs between the two entries: such a letter pops \(a\) before \(b\) arrives; without it, \(b\) is emitted ahead of \(a\). Thus deleting entries below a fixed threshold commutes with passes on the retained entries. In the word retaining values at least \(b\), the prefix before the minimum \(b\) after a pass is \(p(X_b)\), regardless of the suffix. Iteration gives (2). Since \(|X_b|=n-b-t_b\), the complement counted by \(B_n\) consists exactly of permutations with at least one witness satisfying
\[
b+t_b+e(X_b)\leq4. \tag{3}
\]
Every such \(b\) belongs to \(\{1,2,3,4\}\).

We describe explicitly the decomposition of this complement that will be needed. The bounded templates are the same type as in the counting argument of [8], but we retain their descent weights.

**Lemma 2 (bounded templates).** For \(n\geq18\), \(B_n\) has a signed sum description, with at most \(11!\,120\,7^{12}\,6!<10^{23}\) terms. A term fixes the positional order of the four lowest and seven highest values and specifies some of the twelve intervening and end gaps completely: their total number of generic entries \(q\) is at most six and the relative order of those \(q\) entries is prescribed. All other gaps may be filled with the remaining generic values arbitrarily, including arbitrary lengths. Their number \(g\) lies between one and ten. Each term has sign \(+1\) or \(-1\) from inclusion–exclusion. For each term at least one chosen low mark \(b\) has all the gaps after it constrained.

*Proof.* Fix a nonempty subset \(I\) of the possible witnesses and use inclusion–exclusion. For \(b\in I\), write \(d=4-b-t_b\), and fix the first maximum-last round \(r_b\), starting at round zero. Under (3), \(0\leq r_b\leq d\leq4-b\). Before this state, (1) shows that the total number of removed letters is at most \(2d\): there are at most \(d\) nonterminal rounds, and their excess cost plus their number equals the total removal count. Initially the prefix \(X_b\) contains at least \(7-t_b\) of the top seven marks; since \(t_b+2d\leq6\), at least one high mark is present throughout all these states. This also precludes an empty state before absorption into maximum-last states, for a successful witness.

Fix the positional order of the eleven marks. After restriction to \(X_b\) (deleting marks at most \(b\) and the part after \(b\)), represent the remaining word as a sequence of high marks interleaved with low packets. Each low packet is a concatenation, in some order, of lower marks and entries coming from original generic gaps. The recursive stack rule splits at the high marks before sorting the high-free packets themselves. Consequently, the positional order of the high marks and the movement of packets relative to the high marks are determined solely by the high sequence. A packet can join another packet but cannot be split by a later high mark. The high right-to-left maxima depend only on that high sequence, while all low right-to-left maxima belong to the packet following the last high mark. In passing to \(p(U)\), the high right-to-left maxima and the low right-to-left maxima are removed from \(s(U)\). Moreover, low letters after the last high mark that survive the pass remain after every surviving high mark: decomposing \(U=U_1r_1\cdots U_mr_m\) at its successive right-to-left maxima gives \(p(U)=s(U_1)\cdots s(U_m)\), and the last high mark is among the \(r_i\).

Call a generic gap exposed if its packet is after the last high mark at any input state through round \(r_b\). The exposed gaps, including formal empty ones, can be determined by tracing only the high marks and opaque low packets, removing high right-to-left maxima and keeping low placeholders even after real low letters have been deleted. Such placeholders cannot change movements of the other packets, which depend on the high marks alone. A previously removed low letter is already from an exposed packet, and packets never split. Thus if a packet later matters for low right-to-left maxima or for the maximum being last, every original generic gap contributing to it is exposed.

In a successful witness, every low letter ever behind the last high mark must have been removed by the first maximum-last state, since otherwise it would still follow a high mark. Each such removal contributes to the excess cost in (1), because at least one high right-to-left maximum is removed in every nonterminal round. There are therefore at most \(d\) entries in the exposed generic gaps. Also all generic gaps after \(b\) together have at most \(t_b\) entries. Constrain the union of these two sets of gaps: it contains at most \(4-b\) generic entries. Both the gap immediately before \(b\) (exposed at round zero) and the gap immediately after \(b\) belong to this union, regardless of emptiness. Taking the union over \(b\in I\) bounds the number of constrained generic entries by \(\sum_{b=1}^4(4-b)=6\), and leaves at most ten free gaps.

For each fixed choice of \(I\), first rounds and mark order, the trace just described specifies the constrained gaps. If a required state has no high mark, reject that choice. Specify the constrained lengths and the relative order of their generic entries, and test the witness requirements with the other gaps empty. The test is exact for all completions: the high sequence is independent of free-gap contents; the low packets affecting the successive excess charges and maximum-last test comprise only constrained gaps and known low marks. The value \(t_b\) also uses only constrained gaps and known marks. A successful specification therefore accepts every completion, and every permutation in the intersection is counted uniquely for its prescribed first rounds and other data. The unconstrained contents cannot affect the tests, because any packet whose contents enter a test is exposed and constrained as a whole. The preceding bounds ensure that every successful specification is included.

The mark order has at most \(11!\) possibilities. For each \(b\) there is the option of not selecting it or selecting one of \(5-b\) possible rounds, giving at most \(5\cdot4\cdot3\cdot2=120\) choices in total. Each of the twelve gap lengths when constrained has at most seven possibilities, and the relative order has at most \(6!\) choices. These numbers bound the total number of signed terms, with no enumeration required. If \(g=0\), there can be at most six generic entries, which is impossible for \(n\geq18\). The claimed count and final constraint follow. \(\square\)

## 3. Exact descent refinement of a template

Put \(N=n-11\) and \(L=N-q\). Regard the low marks as type \(0\), the high marks as type \(1\), and introduce a left sentinel of type \(0\) less than everything and a right sentinel of type \(1\) greater than everything. They introduce no descents. For a free gap with endpoints \(l,r\) (actual marked values or sentinels), set
\[
\delta=[l>r],\quad a=\delta+\operatorname{type}(r)-\operatorname{type}(l)\in\{0,1\}.
\]
When there are \(m\geq1\) generic letters in a gap, its contribution, averaged over their internal order, is \(x^{[l\text{ high}]+[r\text{ low}]}A_m(x)/m!\) in exponential generating function notation. An empty gap contributes \(x^\delta\). The usual Eulerian exponential generating function is
\[
E(z)=\sum_{m\geq0}A_m(x)\frac{z^m}{m!}
=\frac{\beta e^{\beta z}}{1-xe^{\beta z}},\qquad \beta=1-x.
\]
For each of the four possible ordered endpoint types, retaining their comparison in the equal-type cases, direct substitution gives the free-gap generating function
\[
G_{l,r}(z)=x^\delta+x^{[l\text{ high}]+[r\text{ low}]}(E(z)-1)
=\frac{\beta x^\delta e^{a\tau}}{1-xe^\tau},\qquad \tau=\beta z.
\tag{4}
\]
The constrained gaps have fixed descent counts: all generic letters lie between the bottom and top marks, and the relative order of constrained generic letters has been specified.

For a template let \(D\) be the total descent count in the constrained gaps (including boundary comparisons), plus the sum of the empty-gap descents \(\delta\) of the free gaps. Let \(\Gamma=\sum_{\text{free}}a\), so \(0\leq\Gamma\leq g\). The template's unsigned polynomial is
\[
T_n(x)=\frac{N!}{q!}\,\beta^{L+g}x^D [\tau^L]\frac{e^{\Gamma\tau}}{(1-xe^\tau)^g}.
\tag{5}
\]
Indeed there are \(\binom Nq\) choices of the constrained values and, for any prescribed free lengths summing to \(L\), the free label allocation has multinomial factor \(L!/\prod m_i!\). The internal permutations give the Eulerian factors in (4). Thus the ordinary coefficient of the product of the exponential gap functions is multiplied by \(\binom Nq L!=N!/q!\), with the conversion from \(z\) to \(\tau\) giving the power \(\beta^L\).

A useful uniform inequality is
\[
\Gamma\leq D. \tag{6}
\]
To see it, associate to a constrained gap its actual number of descents plus the type of the right endpoint minus that of the left. This is nonnegative: a path from type \(1\) to type \(0\) must have a descent. For every term there is a selected low mark \(b\) with all subsequent gaps constrained. The total of these constrained-gap quantities from \(b\) to the right sentinel is at least one, since the endpoint type change is \(+1\). Summing across the whole marked word including the end gaps gives \(D+1\), by telescoping the endpoint types. The free portion is \(\Gamma\), so (6) follows. This inequality also applies if \(q=0\).

## 4. The sign samples away from \(-1\)

For each integer \(1\leq k\leq\lfloor(n+1)/2\rfloor\) choose \(u_k\) and a negative test point by
\[
u_k=\begin{cases}
n/k,&k\leq\sqrt n/2,\\
\pi\cot(k\pi/(n+1)),&k>\sqrt n/2,
\end{cases}
\qquad x_k=-e^{-u_k}. \tag{7}
\]
We will prove \(\operatorname{sign}W_n(x_k)=(-1)^{k-1}\). First consider \(k\leq\sqrt n/2\).

For \(m\geq1\), label each value \(v\in[n]\) independently by a number \(f(v)\in[m]\) and form a permutation by ordering by \((f(v),v)\) lexicographically. Let \(C(n,m)\) count the labelings whose resulting permutation is in \(\mathcal W_{n,n-5}\). For a given permutation with \(d\) descents, the number of labels creating it is \(\binom{m+n-1-d}{n}\), with the convention that the binomial is zero when the upper entry is smaller than \(n\). This is the count of weakly increasing labels along the permutation, strictly increasing at each descent. Summing their generating series gives
\[
\sum_{m\geq1} C(n,m)x^m=\frac{xW_n(x)}{(1-x)^{n+1}}\qquad (|x|<1).
\tag{8}
\]
In particular \(0\leq C(n,m)\leq m^n\).

If a labeling creates a bad permutation, there is a witness \(b\leq4\) with at most three larger letters after it, by (3). Every larger letter with label at least \(f(b)\) follows \(b\), even in the event of a tie. Conditional on \(f(b)\), the count of these letters is binomial with \(n-b\) trials and success probability at least \(1/m\). Bounding its lower tail by that with probability \(1/m\), and then using \((1-p)^a\leq e^{-pa}\) and \(\binom ni\leq n^i\), yields
\[
1-\frac{C(n,m)}{m^n}\leq16n^3\exp(-(n-7)/m).
\]
In the edge range \(m=k\leq\sqrt n/2\) this is at most \(\eta_n=16n^3 e^{-2(n-7)/\sqrt n}\), which is smaller than \(1/5\) for \(n\geq10^4\): the logarithm is \(\log16+6\log t-2t+14/t\) with \(t=\sqrt n\), decreasing for \(t\geq100\) and already less than \(-\log5\) there.

At \(u=n/k\), compare the magnitudes of terms indexed by \(m\neq k\) in the full Eulerian label series with the magnitude of its \(k\)-th term. Their ratios are
\[
\left(\frac{m}{k}\right)^n e^{-n(m/k-1)}.
\]
For \(m=k-h<k\) they are at most \(e^{-2h^2}\). For \(m=k+h>k\) with \(1\leq h\leq k\) they are at most \(e^{-h^2}\), while for \(h>k\) they are at most \(e^{-kh}\). Indeed \(\log(1-v)+v\leq-v^2/2\) for \(0<v<1\), and \(\log(1+v)-v\leq-v^2/(2(1+v))\) for \(v\geq0\); these follow by integrating \(v/(1\pm v)\). Also \(n\geq4k^2\). Their total is bounded by
\[
\frac{e^{-2}}{1-e^{-6}}+\frac{e^{-1}}{1-e^{-3}}+
\frac{e^{-2}}{1-e^{-1}}<\frac45.
\tag{9}
\]
For example, \(h^2\geq1+3(h-1)\) for integral \(h\geq1\); the last geometric-tail bound is largest at \(k=1\). The strict numerical inequality follows already by replacing \(e\) with \(8/3\), giving \(1593363/2091320<4/5\).

Since the \(k\)-th term of (8) has magnitude greater than \(4/5\) of the full Eulerian \(k\)-th term and all off-center terms have combined magnitude smaller than \(4/5\) of it, its sign is \((-1)^k\). Dividing (8) by \(x/(1-x)^{n+1}<0\) proves the desired sign at \(x_k\).

## 5. The remaining sign samples: a uniform meromorphic estimate

Write \(u=u_k\geq0\) in the second range of (7), \(x=-e^{-u}\), \(\beta=1+e^{-u}\), and
\[
\rho_\ell=u+(2\ell+1)i\pi,\qquad R=(u^2+\pi^2)^{1/2}.
\]
The relevant poles in the variable \(\tau=\beta z\) are exactly the \(\rho_\ell\), \(\ell\in\mathbb Z\).

**Lemma 3 (coefficient bound).** For integers \(1\leq g\leq10,\ 0\leq\Gamma\leq g,\ L\geq1\), one has
\[
\left|[\tau^L]\frac{e^{\Gamma\tau}}{(1+e^{\tau-u})^g}\right|
\leq10^8 e^{\Gamma u}\sum_{h=1}^g
\binom{L+h-1}{h-1}\sum_{\ell\in\mathbb Z}|\rho_\ell|^{-L-h}.
\tag{10}
\]

*Proof.* At a pole \(\rho\), put \(\tau=\rho+w\). The factor of \(w^g e^{-\Gamma\rho}\) times the meromorphic function is
\[
(-1)^g e^{\Gamma w}\left(\frac{w}{e^w-1}\right)^g.
\]
On \(|w|=1/4\), \(\left|(e^w-1)/w-1\right|\leq1/6\), from its power series. Consequently the displayed analytic factor has modulus bounded by \(e^{5/2}(6/5)^{10}<100\). The latter inequality follows from \(e<3\), \(3^{5/2}<16\), and \(16(6/5)^{10}<100\). Cauchy's coefficient estimate up to degree \(g-1\leq9\) bounds every principal part coefficient of \((\tau-\rho)^{-h}\) by \(100\cdot4^9 e^{\Gamma u}<10^8 e^{\Gamma u}\).

Integrate the meromorphic function divided by \(\tau^{L+1}\) on rectangles with real coordinates \(u\pm2\pi M\) and imaginary coordinates \(\pm2\pi M\), for positive integers \(M\) tending to infinity. For fixed \(u\) these rectangles eventually enclose zero and avoid all poles. On the horizontal sides \(e^{\tau-u}\) is positive real; on the vertical sides its modulus is \(e^{\pm2\pi M}\). The function is bounded there by a constant times \(e^{\Gamma u}\), since \(0\leq\Gamma\leq g\). The integral tends to zero for \(L\geq1\). The coefficient at zero equals the negative of the sum of the other residues, with absolute convergence because \(L+h\geq2\). Each principal part term produces the factor \(\binom{L+h-1}{h-1}|\rho|^{-L-h}\) from differentiating \(\tau^{-L-1}\). This proves (10). \(\square\)

In particular for \(g=\Gamma=1\) the residue of \(e^\tau/(1+e^{\tau-u})\) at each pole is \(e^u\), so the identical contour argument gives the exact formula
\[
A_n(-e^{-u})=-n!\,\beta^{n+1} e^u
\sum_{\ell\in\mathbb Z}\rho_\ell^{-n-1}\qquad (n\geq1).
\tag{11}
\]
It remains valid when \(u=0\).

For \(k>\sqrt n/2\), (7) gives \(u\leq(n+1)/k\leq2(n+1)/\sqrt n\). For \(n\geq64\) this implies \(R^2\leq5n\). The pair \(\rho_0,\rho_{-1}\) has arguments \(\pm k\pi/(n+1)\), so its combined term in (11) is \(2R^{-n-1}(-1)^k\). This statement includes \(u=0\) when \(n\) is odd. For any \(v\geq n/2\), the ratios for the remaining pairs obey
\[
\sum_{\ell\geq1}\left(1+\frac{4\pi^2\ell(\ell+1)}{R^2}\right)^{-v/2}
\leq\frac5{\pi^2}.
\tag{12}
\]
In fact Bernoulli's inequality bounds each summand by \(5/(\pi^2\ell(\ell+1))\), and their reciprocal telescoping series sums to one. With exponent \(v=n+1\) the same reasoning improves the constant to \(5/(2\pi^2)<1/2\). Thus \(A_n(x)\) has sign \((-1)^{k-1}\) and
\[
|A_n(x)|>n!\,\beta^{n+1}e^u R^{-n-1}.
\tag{13}
\]

We now bound \(B_n(x)\) absolutely. For \(n\geq64\), \(L=n-11-q\geq n-17\). Thus \(L+h\geq n/2\) in (10), and by (12) the inner pole sum is at most \(4R^{-L-h}\). Equations (5), (6), (10), (13) imply
\[
\frac{|T_n(x)|}{|A_n(x)|}
\leq 4\cdot10^8\,\frac{(n-11)!}{n!}
\sum_{h=1}^g n^{h-1}R^{12+q-h}e^{-u}.
\tag{14}
\]
Here \(\beta^{L+g-n-1}\leq1\) since \(g\leq10\), \(q!\geq1\), and \(\binom{L+h-1}{h-1}\leq n^{h-1}\). The factor \(e^{-u}\) in (14) follows from \(|x^D|e^{\Gamma u}/e^u\leq e^{-u}\), by (6).

For \(n\geq64\) we have \((n-11)!/n!\leq2^{11}n^{-11}\). Uniformly for \(q\leq6\), \(R^q e^{-u}\leq(u+4)^6e^{-u}<10^5\); the latter function is maximized at \(u=2\). Also \(R/n\leq\sqrt{5/n}\leq1\). All exponents \(12-h\) are at least two, so
\[
\sum_{h=1}^g(R/n)^{12-h}\leq 50/n.
\]
Combining these bounds gives
\[
\frac{|T_n(x)|}{|A_n(x)|}
<\frac{4\cdot10^8\,2^{11}\,10^5\,50}{n}
<\frac{10^{19}}n.
\tag{15}
\]
The signed sum has fewer than \(10^{23}\) terms by Lemma 2. Therefore
\[
|B_n(x)|<\frac{10^{42}}n |A_n(x)|.
\tag{16}
\]
For \(n\geq10^{44}\), this is strictly smaller than \(|A_n(x)|\), and \(W_n(x)=A_n(x)-B_n(x)\) has the sign \((-1)^{k-1}\) as claimed.

## 6. Root count and conclusion

In each range the \(u_k\) in (7) are strictly decreasing. At the transition, \(\pi\cot((k+1)\pi/(n+1))<(n+1)/(k+1)<n/k\). Thus the test points are distinct and strictly decreasing from a point in \((-1,0)\) toward \(-1\). Their signs alternate strictly. For \(n=2m+1\) there are \(m+1\) points, the last of which equals \(-1\); the alternating signs give \(m\) distinct roots in \((-1,0)\). Reciprocity of \(W_n\) gives \(m\) distinct roots in \((-\infty,-1)\). For \(n=2m\) there are \(m\) points in \((-1,0)\), giving \(m-1\) distinct roots there and \(m-1\) reciprocal roots below \(-1\). The reciprocal polynomial of odd degree has the additional root \(-1\). In both cases the \(n-1\) distinct negative roots exhaust the degree of \(W_n\). This proves Theorem 1.

The explicit numerical cutoff is not intended as a practical bound. In particular, no claim is made for the remaining intermediate values of \(n\), for other near-maximal depths, or for the general conjecture. The accompanying checker tests small instances of the filtered-prefix identity, symbolic exposure, descent-weighted gap formula, labeling count and exact constants. These are finite regression checks, not a substitute for the uniform proof.

## References

1. M. Bóna, *Symmetry and Unimodality in t-Stack Sortable Permutations*, J. Combin. Theory Ser. A **98** (2002), 201–209. DOI: [10.1006/jcta.2001.3235](https://doi.org/10.1006/jcta.2001.3235).
2. P. B. Zhang, *On the Real-Rootedness of the Descent Polynomials of (n-2)-Stack Sortable Permutations*, Electron. J. Combin. **22**(4) (2015), P4.12, Conjecture 1.1. [arXiv:1408.4235v2](https://arxiv.org/abs/1408.4235v2).
3. C. Defant, *Counting 3-Stack-Sortable Permutations*, [arXiv:1903.09138v3](https://arxiv.org/abs/1903.09138v3), Conjecture 1.4 and Section 6.
4. P. Brändén, *On linear transformations preserving the Pólya frequency property*, Trans. Amer. Math. Soc. **358** (2006), 3697–3716.
5. P. B. Zhang and S. Kitaev, *Descent generating polynomials for (n-3)- and (n-4)-stack-sortable (pattern-avoiding) permutations*, Discrete Appl. Math. **372** (2025), 1–14. DOI: [10.1016/j.dam.2025.03.032](https://doi.org/10.1016/j.dam.2025.03.032); [arXiv:2503.22067v1](https://arxiv.org/abs/2503.22067v1).
6. S.-M. Ma, *Sharp bounds and interlacing for linear combinations of Eulerian-type polynomials*, [arXiv:2611.37621v1](https://arxiv.org/abs/2611.37621v1), Section 4, Theorem 4.1.
7. A. Claesson, M. Dukes and E. Steingrímsson, *Permutations Sortable by n-4 Passes Through a Stack*, [arXiv:0812.0143v2](https://arxiv.org/abs/0812.0143v2), Conjecture 2.4.
8. C. Davis (curated proof report), *Claesson–Dukes–Steingrímsson's stack-sorting conjecture*, [result overview](https://itsdavis.com/solved-conjectures/results/claesson-dukes-steingrimsson-stack-sorting/), [posted counting proof](https://itsdavis.com/solved-conjectures/results/claesson-dukes-steingrimsson-stack-sorting/proof/), in particular “A witness with a bounded budget”, “Eleven marked labels and exposed gaps” and “An exact table of counts”. Public claim with reported computational/formal verification and contributors credited on the site; that verification was not independently reproduced here.
9. C. Defant, *Log-Concavity in Narayana Transforms and Stack-Sorting Fibers*, [arXiv:2611.13479v2](https://arxiv.org/abs/2611.13479v2), Section 9.1, Proposition 9.1.
10. J. Zhang, *Polynomial Time Enumeration of t-Stack-Sortable Permutations Ending in Their Least Entry*, [arXiv:2604.10779v3](https://arxiv.org/abs/2604.10779v3), Theorems 1.5, 2.1 and Lemma 5.3.

*Research status:* AI-assisted, internally cross-checked research note, not an external peer review or a claim of absolute priority. The cited published and preprint results and the separate public counting report are credited as such.
