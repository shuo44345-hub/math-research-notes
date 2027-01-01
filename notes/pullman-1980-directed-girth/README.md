---
title: "A logarithmic-factor directed-girth bound for Pullman's path-decomposition conjecture"
date: "1 January 2027"
---

## Abstract

For a finite digraph \(D\), let \(\operatorname{ex}(D)\) be half the sum of the absolute differences between the outdegrees and indegrees. Every decomposition of its arcs into directed simple paths has at least \(\operatorname{ex}(D)\) paths. Pullman's conjecture asserts that every orientation of an odd-regular graph attains this lower bound. Patel and Yıldız (2026) established a sufficient directed-girth bound \(200d^2\) for digraphs of maximum semidegree at most \(d\) with no excess-zero vertices. We improve this to \(\lceil20d\ln(10d)\rceil\) for \(d\geq2\). We give a more precise sufficient criterion in terms of the ratio of the smaller to the larger semidegree, and in particular obtain consistency for every orientation of a five-regular graph having directed girth at least 70. The argument independently samples maximal local matchings of incoming and outgoing arcs, then excludes each possible repeated-vertex segment by the asymmetric Lovász Local Lemma. The essential estimate of the total weight of cycles of a given length through a vertex uses both forward and reverse walk probabilities. The unrestricted conjecture remains open.

## 1. Problem and results

Throughout, a digraph is finite and loopless, with at most one arc in each direction between any two different vertices; an oriented graph has at most one of those two arcs. A directed path has no repeated vertex. In a path decomposition every arc belongs to exactly one such path, and every path has at least one arc. We do not count closed walks, cycles or open trails with repeated vertices as paths.

Write \(a_v=d_D^+(v)\), \(b_v=d_D^-(v)\) and \(m_v=\max(a_v,b_v)\). For a real number \(x\), write \(x_+=\max(x,0)\). The number
\[
 \operatorname{ex}(D)=\frac12\sum_{v\in V(D)}|a_v-b_v|
 =\sum_{v\in V(D)}(a_v-b_v)_+
\]
is the excess. The equality holds because the total indegree equals the total outdegree. If a path decomposition has \(s_v\) starts and \(e_v\) ends at \(v\), internal path visits contribute equally to the two degrees, so \(s_v-e_v=a_v-b_v\). It follows that \(s_v\geq(a_v-b_v)_+\). Summing over the vertices gives the lower bound \(\operatorname{ex}(D)\) for the number of paths. A digraph is consistent when a path decomposition attains this bound. An undirected graph is strongly consistent when every orientation is consistent.

The conjecture attributed to N. Pullman in Reid and Wayland [1] is that every finite \(r\)-regular undirected graph is strongly consistent when \(r\) is odd. The authors of [1] established it for cubic graphs and recorded Pullman's private communication from 1980. Patel and Yıldız [2, Conjecture 1.2, p. 2] give its modern formulation. Their Theorem 1.3 covers almost all regular graphs of fixed odd degree as the order tends to infinity. Their Theorem 1.4 gives a sufficient undirected girth of \(200r^2\), and their more general Theorem 3.1 (p. 6) gives consistency when the maximum semidegree of a digraph is at most \(d\), the directed girth is at least \(200d^2\), and \(a_v\ne b_v\) for all \(v\). Their notation explicitly uses directed girth for a digraph (p. 5).

The directed girth \(g(D)\) is the length of its shortest directed simple cycle; it is infinite if no such cycle exists. This is not the minimum length of a cycle of the underlying undirected graph. The maximum semidegree is \(\max_v m_v\). We distinguish it from the undirected degree \(r\).

Here is the more precise sufficient criterion underlying the improved bound.

**Theorem 1 (weighted-cycle criterion).** Suppose a digraph \(D\) has \(a_v\ne b_v\) for every vertex. If \(D\) is acyclic, it is consistent. Otherwise set \(g=g(D)\), and define
\[
 U=\{v:a_vb_v>0\},\qquad M=\max_{v\in U}m_v,\qquad
 \rho=\max_{v\in U}\frac{\sqrt{a_vb_v}}{m_v}.
\]
In the cyclic case \(U\ne\varnothing\), \(M\geq2\), and \(0<\rho<1\). If there is a real number \(t>1\) such that \(q=t\rho<1\) and
\[
 S=M q^g\left(\frac{g}{1-q}+\frac{q}{(1-q)^2}\right)
 \leq\min\left\{\frac12,\frac{\ln t}{2}\right\},
 \tag{1}
\]
then \(D\) is consistent.

**Theorem 2 (uniform bound).** Let \(d\geq2\) be an integer. If a digraph has maximum semidegree at most \(d\), has \(a_v\ne b_v\) at every vertex, and has directed girth
\[
 g(D)\geq\left\lceil20d\ln(10d)\right\rceil,
 \tag{2}
\]
then it is consistent. The case \(d=1\) under the nonzero-excess assumption is automatically consistent.

Consequently an undirected \(r\)-regular graph with odd \(r\geq3\) is strongly consistent when its undirected girth is at least \(\lceil20r\ln(10r)\rceil\). More generally each of its orientations satisfying (2) with \(d=r\) is consistent irrespective of the undirected girth. For a given orientation the actual maximum semidegree can be used. These statements improve the girth scale in [2] from quadratic to \(O(d\ln d)\). They do not prove the conjecture for regular graphs of unrestricted girth.

**Corollary 3 (degree five).** Every orientation of a five-regular undirected graph of directed girth at least 70 is consistent. In particular, every five-regular graph of undirected girth at least 70 is strongly consistent.

This last constant is merely a convenient explicit use of Theorem 1. We make no claim that it is optimal.

## 2. Independent local transition choices

At each vertex we pair incoming arcs with outgoing arcs by a matching that uses all arcs on the smaller side. If \(b_v\leq a_v\), choose an injection from the set of incoming arcs to the set of outgoing arcs; if \(a_v<b_v\), choose an injection in the other direction. The result in either case can be regarded as a set of pairs consisting of one incoming arc and one outgoing arc at \(v\). A pair prescribes that the outgoing arc follows the incoming arc. If one side is empty, the matching is empty.

The unmatched outgoing arcs at \(v\) are precisely \((a_v-b_v)_+\) in number, and the unmatched incoming arcs are precisely \((b_v-a_v)_+\) in number. These are the prescribed starts and ends.

For each \(v\) choose its injection uniformly among all injections, independently of the choices at the other vertices. At a vertex with both degrees positive, if \(e\) is a specified incoming arc and \(f\) a specified outgoing arc, then the probability that the pair \((e,f)\) is chosen is
\[
 \frac{1}{m_v}.
 \tag{3}
\]
Indeed, in the uniform injection the image of any specified element of the smaller side is uniform over the larger side. This applies in either direction of the injection.

For any realization of these local choices define a directed graph on the arcs of \(D\): put an edge from the arc \(e\) to the arc \(f\) if that transition was chosen at their common vertex. Each arc has at most one predecessor and at most one successor. Thus each component is a directed path of arcs (possibly one arc alone) or a directed cycle of arcs. Reading a component in the original digraph gives an open trail or a closed trail, with distinct arcs. Every original arc occurs in exactly one component.

If the component is a path of arcs, its first arc is one of the unmatched outgoing arcs, and its last arc is one of the unmatched incoming arcs. In particular, the total number of open components is always
\[
 \sum_v(a_v-b_v)_+=\operatorname{ex}(D).
 \tag{4}
\]
The only difficulty is that some components may be closed trails, and some open components may revisit a vertex of \(D\). We will ensure neither can occur.

If \(D\) has no directed cycle, all choices already give a decomposition into simple paths: a repeated vertex in any walk would contain a directed cycle, as would a closed trail. The same observation handles the case \(d=1\) with no zero excess, since a vertex lying on a cycle would need both degrees at least one, forcing the two degrees equal. Henceforth suppose \(D\) contains a directed cycle.

For each directed simple cycle \(C\) of \(D\), count it just once up to cyclic rotation in its fixed directed order. Write \(\ell=|V(C)|=|E(C)|\). For each distinguished vertex \(x\in V(C)\), let \(E(C,x)\) denote the event that every transition along \(C\) at vertices of \(C\setminus\{x\}\) is chosen. No transition condition is imposed at \(x\). By (3) and independence at distinct vertices, its probability is
\[
 p(C,x)=\Pr(E(C,x))=\prod_{v\in V(C)\setminus\{x\}}\frac1{m_v}.
 \tag{5}
\]
All vertices of \(C\) are in \(U\). With
\[
 w(C)=\prod_{v\in V(C)}\frac1{m_v},
\]
equation (5) becomes \(p(C,x)=m_xw(C)\).

**Lemma 4 (forbidden segments).** If none of the events \(E(C,x)\) occurs, every component defined by the local matchings is an open simple directed path in \(D\).

**Proof.** In any open component with a repeated vertex, choose two occurrences of the same vertex with the positive distance between them as small as possible. The directed segment between the two visits is a simple directed cycle: any other repeated vertex would give a shorter repetition. All of its transitions except possibly the one at the repeated vertex \(x\) connect consecutive arcs within the component. This gives \(E(C,x)\).

For a closed component, read its arcs cyclically, start at an arbitrary arc and list a walk through the component back to the starting vertex. The same minimum-distance repetition argument finds a simple directed cycle segment whose internal transitions were all chosen. This again gives \(E(C,x)\). (A closed component already giving a simple directed cycle is included in this argument.) Therefore the absence of all the events eliminates closed components and any repeated-vertex open components. The remaining arc components are precisely directed simple paths, and (4) gives the required number. \(\square\)

The omission of the transition at \(x\) is important: forbidding only fully matched simple cycles need not rule out a repeated vertex in an open trail.

## 3. The two-direction weighted cycle estimate

**Lemma 5.** For a fixed vertex \(v\) and an integer \(\ell\geq2\), let \(\mathcal C_\ell(v)\) denote the directed simple cycles of length \(\ell\) containing \(v\). With \(w(C)\) and \(\rho\) as above,
\[
 \sum_{C\in\mathcal C_\ell(v)}w(C)\leq\rho^\ell.
 \tag{6}
\]

**Proof.** For each \(C\) in this set, root it at \(v\). Consider the hypothetical random walk starting from \(v\), at every step choosing uniformly among the outgoing arcs at its current vertex. If it reaches a vertex without outgoing arcs before the requisite number of steps, terminate that realization. The probability of following the rooted directed cycle for exactly \(\ell\) steps is
\[
 F_C=\prod_{u\in V(C)}\frac1{a_u}.
\]
All terms are defined, since every vertex of \(C\) has positive outdegree. Distinct cycles rooted at \(v\) give distinct trajectories of length \(\ell\). Their events in this walk experiment are disjoint. Hence
\[
 \sum_{C\in\mathcal C_\ell(v)}F_C\leq1.
 \tag{7}
\]

The analogous walk in the reversed digraph chooses uniformly among incoming arcs of \(D\) and follows each rooted cycle in reverse order. The resulting probability is
\[
 R_C=\prod_{u\in V(C)}\frac1{b_u},
 \qquad
 \sum_{C\in\mathcal C_\ell(v)}R_C\leq1.
 \tag{8}
\]
These forward and reverse experiments are only used to assign weights; they are not the local injection experiment of Section 2.

At each cycle vertex \(u\) we have
\[
 \frac{1}{m_u}
 =\frac{\sqrt{a_ub_u}}{m_u}\frac{1}{\sqrt{a_ub_u}}
 \leq \frac{\rho}{\sqrt{a_ub_u}}.
\]
Multiplying over the \(\ell\) different vertices yields
\[
 w(C)\leq\rho^\ell\sqrt{F_CR_C}.
\]
By the Cauchy–Schwarz inequality and (7)–(8),
\[
 \sum_{C\in\mathcal C_\ell(v)}w(C)
 \leq\rho^\ell
 \left(\sum_{C\in\mathcal C_\ell(v)}F_C\right)^{1/2}
 \left(\sum_{C\in\mathcal C_\ell(v)}R_C\right)^{1/2}
 \leq\rho^\ell.
\]
If the cycle set is empty the estimate also holds. \(\square\)

Thus the number of cycles does not need to be bounded by a crude exponential counting estimate based on the largest degree. The two walk probability laws control the sum of their actual transition weights, and the degree imbalance gives the additional factor \(\rho^\ell\). Specifically, at every vertex in \(U\),
\[
 \frac{\sqrt{a_vb_v}}{m_v}
 =\sqrt{\frac{\min(a_v,b_v)}{\max(a_v,b_v)}}<1,
\]
because of the nonzero-excess assumption. Finiteness makes their maximum strictly smaller than one.

## 4. Asymmetric local lemma and the precise criterion

We use the usual finite asymmetric Lovász Local Lemma, in the form stated in Moser and Tardos [3, Theorem 1.1, p. 1]. For completeness, its hypothesis is this: for a finite collection of events \(A_i\) with a dependency graph, each \(A_i\) is independent of the collection of all events outside itself and its neighborhood \(N(i)\). If numbers \(y_i\in(0,1)\) satisfy
\[
 \Pr(A_i)\leq y_i\prod_{j\in N(i)}(1-y_j),
 \tag{9}
\]
then with positive probability no event happens. Here we use only this existential statement, not an algorithmic or running-time conclusion.

There are finitely many events (5), indexed by the directed simple cycles and their distinguished vertices. Join two distinct events in a dependency graph whenever their underlying cycles have a vertex in common. This is a valid dependency graph, since events on disjoint vertex sets involve disjoint sets of independent vertex-local injections. Some joined events might in fact be independent, because the event with distinguished vertex \(x\) does not constrain the injection there; adding such edges is harmless for this application.

Suppose \(t\) satisfies (1), and abbreviate \(\ell(C)=|V(C)|\). Assign the local-lemma weight
\[
 y(C,x)=p(C,x)t^{\ell(C)}.
\]
For each fixed vertex \(v\), the total of these weights over events whose cycle contains \(v\) is bounded by
\[
 \begin{aligned}
 \sum_{\substack{C:\,v\in V(C)}}\ \sum_{x\in V(C)}y(C,x)
 &\leq M\sum_{\ell\geq g}\ell t^\ell
     \sum_{C\in\mathcal C_\ell(v)}w(C)\\
 &\leq M\sum_{\ell\geq g}\ell(t\rho)^\ell=S.
 \end{aligned}
 \tag{10}
\]
For the first inequality, each choice of distinguished vertex contributes \(m_x t^\ell w(C)\), and \(m_x\leq M\) on every cycle. There are exactly \(\ell\) choices. The second inequality is Lemma 5. For \(0<q<1\), summing the geometric series with its length factor gives
\[
 \sum_{\ell\geq g}\ell q^\ell
 =q^g\left(\frac{g}{1-q}+\frac{q}{(1-q)^2}\right).
 \tag{11}
\]
This establishes the equality between the last series in (10) and the expression \(S\) in (1).

Equation (10) includes an event's own weight when \(v\) lies in its cycle, so every \(y(C,x)\) is positive and at most \(S\leq1/2\). For \(0\leq z\leq1/2\) we have \(\ln(1-z)\geq-2z\), for example by integrating the inequality \(1/(1-z)\leq2\) on this interval.

Fix the event \(E(C,x)\). Each neighbor's cycle contains at least one of the \(\ell(C)\) vertices of \(C\). Summing (10) over those vertices may count a neighbor more than once, so it gives the upper bound
\[
 \sum_{E(C',x')\in N(C,x)}y(C',x')\leq\ell(C)S.
 \tag{12}
\]
Consequently the product in (9) for our event is at least
\[
 \exp\left(-2\sum_{E(C',x')\in N(C,x)}y(C',x')\right)
 \geq\exp(-2\ell(C)S)
 \geq t^{-\ell(C)}.
 \tag{13}
\]
The last inequality uses \(2S\leq\ln t\). Multiplying (13) by \(y(C,x)\) gives at least \(p(C,x)\), as required by (9). All hypotheses of the local lemma hold and there is a realization of the injections avoiding every forbidden event. By Lemma 4 and (4), its arc components are exactly \(\operatorname{ex}(D)\) simple directed paths. This proves Theorem 1. \(\square\)

## 5. Explicit uniform threshold

We now derive (2) without any asymptotic estimate left implicit. Let \(d\geq2\) and assume the hypotheses of Theorem 2. The acyclic case of Theorem 1 already applies if appropriate. Otherwise \(M\leq d\). Since the degrees are integers and unequal at every vertex, the minority semidegree at \(v\in U\) is at most \(m_v-1\), giving
\[
 \rho\leq\sqrt{1-\frac1d}.
\]
Take
\[
 t=1+\frac1{4d},
 \qquad
 q=t\rho\leq
 \exp\left(\frac1{4d}-\frac1{2d}\right)
 =\exp\left(-\frac1{4d}\right)<1.
 \tag{14}
\]
Here we used \(1+z\leq e^z\) and \(1-z\leq e^{-z}\). Also
\[
 \ln t\geq\frac{t-1}{t}=\frac1{4d+1}\geq\frac1{5d};
 \tag{15}
\]
the first inequality follows by integrating \(1/s\) from \(1\) to \(t\).

Set \(a=1/(4d)\), \(z=g/(4d)\). Since \(e^a\geq1+a\),
\[
 \frac1{1-e^{-a}}\leq1+\frac1a=4d+1\leq5d.
 \tag{16}
\]
Using (14), \(M\leq d\), and the exact geometric formula (11), we obtain
\[
 \begin{aligned}
 S
 &\leq d\sum_{\ell\geq g}\ell e^{-a\ell}\\
 &=d e^{-z}
   \left(\frac{g}{1-e^{-a}}+\frac{e^{-a}}{(1-e^{-a})^2}\right)\\
 &\leq d e^{-z}(5dg+25d^2)\\
 &=5d^3(4z+5)e^{-z}
 \leq25d^3(z+1)e^{-z}.
 \end{aligned}
 \tag{17}
\]
Under (2) we have \(z\geq z_0=5\ln(10d)\). The function \(z\mapsto(z+1)e^{-z}\) is decreasing on the nonnegative real axis. For \(d\geq2\), the elementary inequality \(5\ln(10d)+1\leq10d\) follows from monotonicity of \(u-5\ln u-1\) for \(u\geq20\) and its positive value at 20 (using \(\ln20<7/2\)). It follows that
\[
 \begin{aligned}
 S &\leq25d^3(z_0+1)e^{-z_0}\\
   &\leq \frac{25d^3}{(10d)^4}
    =\frac1{400d}.
 \end{aligned}
 \tag{18}
\]
In particular \(S\leq1/2\) and \(S<1/(10d)\leq(\ln t)/2\), by (15). Theorem 1 applies. This proves Theorem 2, and the case of maximum semidegree one was proved directly in Section 2. \(\square\)

To pass from Theorem 2 to odd-regular graphs, if the undirected degree is odd then \(a_v+b_v=r\) is odd, so \(a_v\ne b_v\) at every vertex, and \(m_v\leq r\). Every directed cycle follows an undirected cycle of the same length in an orientation, so the directed girth is at least the undirected girth. Thus the claimed sufficient undirected girth follows. The same reasoning applies directly to any individual orientation if only its own directed girth satisfies the bound.

In particular, for integer \(d\geq2\) the right-hand side of (2) is strictly smaller than \(200d^2\). One elementary comparison is \(\ln(10d)<10d-1\), so \(20d\ln(10d)<200d^2-20d\), which also allows for rounding. More importantly, the ratio of the new bound to \(d^2\) tends to zero. This is a change in the order of the sufficient girth, not just a constant-factor adjustment of the earlier quadratic estimate.

## 6. A five-regular specialization

Suppose \(D\) is an orientation of a five-regular graph. At every vertex \(a_v+b_v=5\), so none has zero excess. Among vertices with both degrees positive the unordered pair of semidegrees is either \(\{1,4\}\) or \(\{2,3\}\). Therefore for Theorem 1 we have
\[
 M\leq4,\qquad
 \rho\leq\sqrt{\frac23}.
\]
The possible semidegree five occurs only at a pure source or pure sink, which cannot contribute to any cycle in Theorem 1.

If \(D\) is acyclic it is already consistent. Otherwise choose \(t=101/100\), for which
\[
 q=t\rho\leq\frac{101}{100}\sqrt{\frac23}
 <\frac{83}{100}.
\]
The strict inequality follows by squaring both sides, which are positive. If \(g\geq70\), (11) and termwise monotonicity of its series in \(q\) give
\[
 \begin{aligned}
 S &\leq4\sum_{\ell\geq70}\ell(83/100)^\ell\\
 &=4(83/100)^{70}
   \left(\frac{7000}{17}+\frac{8300}{289}\right).
 \end{aligned}
\]
The integer inequality \(83^{10}<16\cdot100^9\) gives \((83/100)^{10}<4/25\). Consequently
\[
 \begin{aligned}
 S &<4(4/25)^7\left(\frac{7000}{17}+\frac{8300}{289}\right)\\
   &=\frac{333709312}{70556640625}
    <\frac1{202}.
 \end{aligned}
 \tag{19}
\]
For the strict final comparison, the product \(202\cdot333709312=67409281024\) is less than \(70556640625\). On the other hand, (15)'s elementary logarithm inequality gives \((\ln(101/100))/2\geq1/202\). Also \(1/202<1/2\). Hence (1) holds. This proves Corollary 3. \(\square\)

The argument does not claim that an arbitrary orientation of a five-regular graph is consistent; the explicit directed-girth assumption remains essential to this sufficient criterion.

## 7. Scope, proof checks and prior work

The original conjecture [1,2] concerns all orientations of odd-regular graphs. The three statements proved here are a precise weighted-cycle sufficient condition, its uniform \(O(d\ln d)\) directed-girth consequence (and odd-regular undirected version), and a convenient explicit bound for degree five. They do not resolve the unrestricted conjecture, the complete bipartite case posed in [2, Section 5], or the case of degree five without a girth condition. Neither do they strengthen [2, Theorem 1.3] as a statement about the probability of strong consistency for random regular graphs.

The nonzero-excess assumption is part of our theorems. Even with it, low directed girth need not suffice in a nonregular digraph: [1] includes an irregular example, and [2, Proposition 5.1, p. 15] shows that the difference between the minimum path number and excess can be arbitrarily large on graphs all of whose degrees are odd. Theorem 3.2 of [2] also permits certain well-separated zero-excess vertices at larger girth; we make no new assertion about this other domain.

Our proof differs from the cycle absorption in [2, Section 3]. It uses standard local pairings, the classical asymmetric local lemma, and the explicit two-direction weighted-cycle estimate (6) to bound the dependencies of the events that forbid repeated vertices. We credit these standard ingredients and [2]'s earlier girth results; the improvement is the sufficient threshold and its proof, rather than discovery of the local lemma or of path/cycle transition systems. No randomized algorithm, running-time assertion or claim of optimality is needed for the existence proof.

A bounded code-search query on GitHub for Pullman's odd-regular digraph path-decomposition conjecture and targeted scholarly searches for subsequent consistency results and random-transition/local-lemma girth arguments did not locate an earlier result with this precise improvement. This is not a proof of absolute priority. The original problem is attributable to Pullman, the 1987 published cubic result to Reid and Wayland, and the earlier general quadratic girth bound to Patel and Yıldız.

The companion file *verify.py* is a self-contained Python 3 standard-library reproducibility check. It enumerates small oriented graphs and small digraphs and their maximal local injections, tests the exact probability formula for every distinguished-cycle event in those instances, confirms the equivalence between a repeated/closed component and occurrence of a forbidden event, and checks the start/end counts. It also checks the weighted-cycle inequalities using rational arithmetic, the geometric series identity in finite sample cases, and the exact rational inequalities in the five-regular specialization. These finite regressions detect transcription and sign errors; they are not evidence substituted for the general proofs. The full recorded output is *verification.txt*. The proofs above do not require the program.

This note was developed using collaborative AI mathematical research, with independent internal AI review of the proofs and sources and an independently repeated reproducibility check. It is not external peer review or a journal publication.

## References

[1] K. B. Reid and K. Wayland, *Minimum path decompositions of oriented cubic graphs*, Journal of Graph Theory **11** (1987), no. 1, 113–118. DOI: <https://doi.org/10.1002/jgt.3190110115>. The actual publisher abstract <https://onlinelibrary.wiley.com/doi/abs/10.1002/jgt.3190110115> states the Pullman conjecture and cubic result; reference [3] of that paper records Pullman's 1980 private communication. We rely on the actual abstract and reference list here rather than claiming access to the full original proof.

[2] V. Patel and M. A. Yıldız, *Path decompositions of oriented graphs*, European Journal of Combinatorics **134** (2026), article 104346. DOI: <https://doi.org/10.1016/j.ejc.2026.104346>. Actual open-access final article: <https://ir.cwi.nl/pub/36262/36262.pdf>. Conjecture 1.2 and Theorems 1.3–1.4 on p. 2, directed-girth and maximum-semidegree definitions pp. 4–5, Theorem 3.1 on p. 6, and Proposition 5.1 and the open directions on pp. 15–16. Preprint: <https://arxiv.org/abs/2411.06982>.

[3] R. A. Moser and G. Tardos, *A constructive proof of the general Lovász Local Lemma*, arXiv:0903.0544v3 (20 May 2009), actual text <https://arxiv.org/pdf/0903.0544v3>. Theorem 1.1 on p. 1 states the finite asymmetric lemma and p. 2 explains the dependency graph coming from independent underlying variables. The local lemma is credited there to Erdős and Lovász. Only the existence statement is used here.
