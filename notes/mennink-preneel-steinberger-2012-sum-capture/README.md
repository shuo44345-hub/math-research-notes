---
title: "Saturated sum multiplicities and upper bounds for random sum-capture"
date: "2027-01-01"
---

# Abstract

The sum-capture problem of Mennink and Preneel, in the uniform-subset formulation of Steinberger, asks how many triples with \(x+y=z\) can be formed when \(z\) belongs to a random set of size \(q\) in \(\mathbb F_2^n\), and the sets containing \(x\) and \(y\) are arbitrary sets of that same size. Write \(N=2^n\), fix \(0<\alpha<1/2\), and set \(q=\lfloor N^\alpha\rfloor\). We prove that, with probability tending to one, the maximum number of such triples is

\[
 O_\alpha\!\left(q^{1+1/t}\bigl(q^t/N+\ln N\bigr)^{1/t}\right),
 \qquad t=\lceil 1/\alpha\rceil.
\]

For each integer \(t\geq3\), this gives a strict improvement in the power of \(q\) over the earlier Fourier bound and over an optimized subcritical rainbow-walk benchmark throughout

\[
 \frac1t\leq\alpha<\frac{t-1}{t(t-1)-1}.
\]

The proof bounds the maximum multiplicity of a sum of \(t\) distinct random elements even at and above the threshold \(q^t=N\), by counting disjoint representations and recursively bounding the number of representations meeting each element. It combines this bound with the previously used rainbow-walk method. The conjectured near-linear bound remains open here.

# 1. Problem and result

Let \(n\) be a positive integer, \(G=\mathbb F_2^n\) with its additive group operation, and \(N=|G|=2^n\). For \(1\leq q\leq N\), choose \(Z\) uniformly among the \(q\)-element subsets of \(G\), without replacement. For \(X,Y\subseteq G\) of size \(q\), put

\[
 \mu(Z;X,Y)=|\{(x,y,z)\in X\times Y\times Z:x+y=z\}|,
 \qquad
 \mu(Z)=\max_{|X|=|Y|=q}\mu(Z;X,Y).
\]

In particular, the maximum permits \(X,Y\) to depend arbitrarily on \(Z\). The sets \(X,Y\) need not be disjoint. We study the asymptotic regime in which \(0<\alpha<1/2\) is fixed independently of \(n\), and \(q=\lfloor N^\alpha\rfloor\).

Mennink and Preneel [1, Conjecture 1, equation (6)] proposed a bound of order \(q\log q\) with high probability when \(q<2^{n/2}\), and also a bound of order \(q^{3/2}\) when \(q<2^{2n/3}\). There is an important distinction between sampling models: although the paper calls \(Z\) a set of random elements, their accompanying slides explicitly permit duplicates in \(Z\). Our formulation above is the uniform distinct-subset formulation studied explicitly by Steinberger [2, pp. 1--3]. We work only with that formulation and fixed \(\alpha\). In this regime \(\log q\) and \(\ln N\) are asymptotically proportional for any fixed logarithm base greater than one.

The Fourier upper bound recorded by Steinberger is

\[
 \mu(Z)\leq \frac{q^3}{N}+4q^{3/2}\sqrt{\ln N}
 \tag{1}
\]

with probability tending to one. Steinberger's revised manuscript explicitly credits earlier work of Babai and Hayes for the argument; we do likewise. For the range considered here, \(q^3/N\leq q\). The result of Kiltz, Pietrzak and Szegedy (KPS) [3] uses rainbow paths and a compression estimate to obtain better bounds for sufficiently small \(\alpha\). We discuss the exact scope and the stronger conservative comparison to that method in Section 4.

For a set \(Z\subseteq G\) and positive integer \(j\), define

\[
 R_j(Z)=\max_{w\in G}|\{S\subseteq Z: |S|=j,\ \sum_{z\in S}z=w\}|.
 \tag{2}
\]

These are counts of unordered subsets of distinct elements. In particular, \(R_1(Z)=1\) for \(Z\ne\varnothing\). The zero vector is allowed as an element of \(Z\) and as a target \(w\).

**Theorem 1 (saturated sum-representation bound).** Fix \(0<\alpha<1/2\), set \(q=\lfloor N^\alpha\rfloor\), and put \(t=\lceil 1/\alpha\rceil\). Thus \(t\geq3\), \(j\alpha<1\) for every \(1\leq j<t\), and \(t\alpha\geq1\). There are constants \(C_j\), depending only on \(\alpha\) and \(j\), such that with probability at least \(1-(t-1)/N\),

\[
 R_j(Z)\leq C_j\quad(1\leq j<t),\qquad
 R_t(Z)\leq C_t\bigl(q^t/N+\ln N\bigr).
 \tag{3}
\]

One can take the explicit finite bounds in Section 2. In particular, all these inequalities hold on a single event.

**Theorem 2 (sum-capture bound).** Under the same hypotheses, with probability at least \(1-(t-1)/N\),

\[
 \mu(Z)=O_\alpha\!\left(
 q^{1+1/t}\bigl(q^t/N+\ln N\bigr)^{1/t}
 \right).
 \tag{4}
\]

The implicit constant is independent of \(n,X,Y,Z\). The notation with a probability lower bound means that there is a constant depending only on \(\alpha\) for which the asserted inequality holds with at least that probability.

The notable regime in (3) is \(t\alpha\geq1\). In the subcritical range, bounded multiplicity of shorter sums already gives a natural rainbow-walk argument. At and above the threshold the number of \(t\)-term representations of a target is not bounded in the same way. Instead of insisting on bounded multiplicity of the longest sums, we keep its dependence on \(q^t/N\). This is what yields the new comparison intervals in Section 4.

# 2. Matching estimates for representations

We prove Theorem 1 with a direct counting argument. All the events and estimates in this section concern the single random subset \(Z\).

## 2.1. A disjoint-representation estimate

For \(w\in G\) and an integer \(j\geq2\), let \(\mathcal H_j(w)\) be the \(j\)-uniform hypergraph on \(Z\) whose edges are the \(j\)-subsets having sum \(w\). Its corresponding ambient hypergraph on all of \(G\) has at most \(N^{j-1}/j!\) edges: there are at most \(N^{j-1}\) ordered \(j\)-tuples with the specified sum, since the first \(j-1\) entries determine the last, and each unordered set of \(j\) distinct entries contributes exactly \(j!\) such tuples. We only count the tuples with distinct entries when dividing by \(j!\).

For \(m\geq1\), the number of matchings of \(m\) edges of this ambient hypergraph is at most

\[
 \frac{(N^{j-1}/j!)^m}{m!}.
\]

Indeed, if the ambient hypergraph has \(a\) edges, there are at most \(\binom{a}{m}\) matchings, and this binomial coefficient is at most \(a^m/m!\). The disjointness requirement ensures that each matching consists of \(jm\) distinct group elements.

For any particular subset \(S\) of \(h\) distinct ambient elements, the probability that it is contained in \(Z\) is zero if \(h>q\). For \(h\leq q\),

\[
 \Pr(S\subseteq Z)=\frac{\binom{N-h}{q-h}}{\binom Nq}
     =\prod_{i=0}^{h-1}\frac{q-i}{N-i}
     \leq (q/N)^h.
\]

Thus any fixed matching of \(m\) ambient edges is contained in \(Z\) with probability at most \((q/N)^{jm}\), including the case \(jm>q\) when the event is impossible. A union bound over all such matchings and the \(N\) possible target sums gives

\[
 \Pr\bigl(\exists w\in G:\nu(\mathcal H_j(w))\geq m\bigr)
 \leq N\,\frac{(q^j/(j!N))^m}{m!}.
 \tag{5}
\]

Here \(\nu\) is the maximum number of pairwise disjoint edges. This argument does not assume independence of the events that individual elements belong to \(Z\); the without-replacement sampling calculation is used explicitly.

## 2.2. From disjoint to arbitrary representations

For any \(v\in Z\), the edges of \(\mathcal H_j(w)\) containing \(v\) give distinct \((j-1)\)-subsets of sum \(w-v\) by deleting \(v\). Consequently the maximum vertex degree of this hypergraph is at most \(R_{j-1}(Z)\). This bound is valid for all targets, including \(w-v=0\).

Choose a maximal matching in \(\mathcal H_j(w)\). Every edge meets the union of the matching's edges, otherwise the matching could be extended. If there is no matching of size \(m\), this cover has at most \(j(m-1)\) vertices. Counting all edges meeting the cover, with possible multiple counting, proves the deterministic implication

\[
 \bigl(\forall w,\ \nu(\mathcal H_j(w))<m\bigr)
 \ \Longrightarrow\ 
 R_j(Z)\leq j(m-1)R_{j-1}(Z).
 \tag{6}
\]

The estimate also holds when the hypergraph is empty. We will apply it successively to fixed small orders \(j\), rather than attempting to bound all representations directly by counting independent events.

## 2.3. Subcritical levels

Recall \(t=\lceil 1/\alpha\rceil\). Set \(C_1=1\). For each \(2\leq j<t\), choose the fixed positive integer

\[
 m_j=\left\lceil\frac{2}{1-j\alpha}\right\rceil,\qquad
 C_j=j(m_j-1)C_{j-1}.
 \tag{7}
\]

Since \(q\leq N^\alpha\) and \(m_j(1-j\alpha)\geq2\), (5) gives

\[
 \Pr\bigl(\exists w:\nu(\mathcal H_j(w))\geq m_j\bigr)
 \leq N^{1-m_j(1-j\alpha)}
 \leq N^{-1}.
\]

The omitted factorial denominators only make this upper bound smaller. On the simultaneous complement of these bad events, we start with \(R_1(Z)=1\) and use (6) inductively to deduce \(R_j(Z)\leq C_j\) at every level \(j<t\).

## 2.4. The final, saturated level

At \(j=t\), write \(u=q^t/N\) and take

\[
 m_t=\left\lceil e^2 u+2\ln N\right\rceil.
 \tag{8}
\]

This threshold may depend on \(n\). We use the elementary bound \(m!\geq(m/e)^m\) for a positive integer \(m\), which follows for example from comparing \(\sum_{k=1}^m\ln k\) with \(\int_1^m\ln x\,dx\). Applying (5), omitting \(t!\) in its denominator and using \(m_t\geq e^2u\), we get

\[
 \begin{aligned}
 \Pr\bigl(\exists w:\nu(\mathcal H_t(w))\geq m_t\bigr)
 &\leq N\frac{u^{m_t}}{m_t!}\\
 &\leq N(eu/m_t)^{m_t}\\
 &\leq Ne^{-m_t}\leq N^{-1}.
 \end{aligned}
\]

By (6), on the good event at the final level and all lower levels,

\[
 R_t(Z)\leq t(m_t-1)C_{t-1}
          \leq tC_{t-1}\bigl(e^2q^t/N+2\ln N\bigr).
 \tag{9}
\]

The last inequality uses the fact that \(\lceil x\rceil-1\leq x\) for real \(x\). Summing the failure probabilities for levels \(2,\ldots,t\) gives at most \((t-1)/N\). This proves Theorem 1. The constants for the lower levels and the explicit final-level estimate (9) apply also when \(1/\alpha\) is an integer. No limit in \(t\) as \(n\) grows is taken.

# 3. The deterministic rainbow-walk step

We next give the simple deterministic connection between (2) and sum-capture. This uses the rainbow-walk idea already present in KPS [3, Section 6]. The contribution in this note lies in the saturated multiplicity estimate and its resulting range of bounds, not in the notion of a rainbow walk.

**Lemma 3.** For arbitrary \(Z,X,Y\subseteq G\) with \(|X|=|Y|=q\geq1\) and any positive integer \(t\),

\[
 \mu(Z;X,Y)
 \leq 2q\left(t-1+\bigl(q\,t!\,R_t(Z)\bigr)^{1/t}\right).
 \tag{10}
\]

**Proof.** Form a simple bipartite graph with the disjoint vertex copies \(X\times\{0\}\) and \(Y\times\{1\}\). Put an edge between the copies of \(x\) and \(y\) exactly when \(x+y\in Z\), with that sum as its label. The edge label is unique and the number of edges is precisely \(M=\mu(Z;X,Y)\). At any fixed vertex, incident edges have distinct labels: for a fixed group element \(x\) and label \(z\), its possible neighbor on the other side has group element \(z-x=z+x\). This graph has \(2q\) vertices even when \(X\) and \(Y\) overlap as subsets of \(G\).

If \(M=0\) the inequality is immediate. Otherwise iteratively delete any vertex having current degree strictly less than \(M/(2q)\), always using this same threshold. If the procedure removed all vertices, then the total number of edges removed would be strictly less than \(2q\cdot M/(2q)=M\), a contradiction. Hence a nonempty subgraph remains of minimum degree \(\delta\geq M/(2q)>0\).

A rainbow walk of length \(t\) in this subgraph is a walk using \(t\) pairwise distinct edge labels. It need not have distinct vertices. Fix any starting vertex. If \(\delta\geq t\), at step \(h+1\) of such a walk there are at least \(\delta-h\) available choices for \(0\leq h<t\), since at most \(h\) incident edges have previously used labels. There are therefore at least

\[
 \delta(\delta-1)\cdots(\delta-t+1)\geq(\delta-t+1)^t
\]

rainbow walks of length \(t\) from this start. If \(\delta\leq t-1\) the claimed upper bound on \(\delta\) below holds trivially.

The endpoint of a length-\(t\) walk must lie in one specified side of the graph, according to the parity of \(t\), and there are at most \(q\) possible endpoints. For a fixed endpoint with group element \(b\), and a fixed start with group element \(a\), the labels \(z_1,\ldots,z_t\) of the walk satisfy

\[
 z_1+\cdots+z_t=a+b.
\]

All intermediate vertex elements cancel in characteristic two. Because the labels are distinct, the unordered label set is among the representations counted by \(R_t(Z)\). Each such set can be ordered in at most \(t!\) ways. Given the starting vertex and the ordered labels, every next vertex, including its side, is uniquely determined; if a necessary edge is absent, there is no such walk. Thus at most \(t!\,R_t(Z)\) rainbow walks can end at each fixed endpoint.

It follows that when \(\delta\geq t\),

\[
 (\delta-t+1)^t\leq q\,t!\,R_t(Z).
\]

Together with the trivial case \(\delta\leq t-1\), this implies \(\delta\leq t-1+(q\,t!\,R_t(Z))^{1/t}\). Substituting \(M/(2q)\leq\delta\) proves (10). \(\square\)

Because (10) holds for every \(X,Y\), the same upper bound holds for \(\mu(Z)\) without any union bound over the choices of the two sets. On the event proved in Section 2, we obtain the explicit probabilistic inequality

\[
 \mu(Z)\leq 2q\left[t-1+
 \left(q\,t!\,t C_{t-1}(e^2q^t/N+2\ln N)\right)^{1/t}\right].
 \tag{11}
\]

Its probability is at least \(1-(t-1)/N\). Since \(t\) and \(C_{t-1}\) depend only on the fixed \(\alpha\), and \(q\geq1\), \(N\geq2\), the additive term \(2q(t-1)\) is absorbed by the right-hand side of (4) up to a constant depending only on \(\alpha\). This proves Theorem 2.

# 4. Asymptotic comparison and the precise new range

We now spell out the powers of \(q\). When \(\alpha=1/t\), \(q^t/N\leq1\). Hence (4) implies

\[
 \mu(Z)=O_\alpha\bigl(q^{1+1/t}(\ln N)^{1/t}\bigr).
 \tag{12}
\]

When \(1/t<\alpha<1/(t-1)\), the quantity \(q^t/N\) grows as a fixed positive power of \(N\), so it eventually dominates \(\ln N\). We then obtain

\[
 \mu(Z)=O_\alpha(q^{2+1/t}N^{-1/t})
       =O_\alpha\bigl(q^{2+1/t-1/(t\alpha)}\bigr).
 \tag{13}
\]

The last expression uses \(q=\lfloor N^\alpha\rfloor\): for sufficiently large \(N\), \(N^\alpha/2\leq q\leq N^\alpha\), so the change from \(N\) to \(q\) costs only a constant. These are consequences of the uniform high-probability bound, rather than estimates conditional on special choices of \(X,Y\).

## 4.1. Earlier subcritical and Fourier bounds

The Fourier bound (1) has power \(3/2\) in \(q\), up to its logarithmic factor, for the range \(0<\alpha<1/2\).

KPS [3, submitted manuscript, Section 6, Theorem 6.2, Corollary 6.3, Definition 6.4 and Lemma 6.6] developed the earlier combinatorial approach using distinct-label paths. To avoid a misleadingly weak comparison, we take account of their optimization in path length. Specifically, their stated Theorem 6.2 uses \(0<r_0<n/4\), where \(r_0=\log_2 q\), and a path length \(\ell\), with a compression parameter \(B=n-\ell(r_0+1)\). The relevant bound uses a parameter of order \(2^{s-r_0/\ell}/(2\ell+2)\) in the exponential probability estimate for a count at least \(2^{r_0+s}\). In the range of that theorem, for fixed \(\ell\) with \(\ell\alpha<1\), taking \(s=(1/\ell+\varepsilon)r_0\) for any fixed \(\varepsilon>0\) gives the power \(1+1/\ell+\varepsilon\). In particular the natural optimized power of this subcritical method is \(1+1/\ell\), up to subpower factors, and can be better than the frequently quoted \(1+2\alpha\) bound at particular values of \(\alpha\).

For purposes of a conservative comparison even outside the formal hypothesis \(r_0<n/4\), we use that same subcritical benchmark whenever \(\ell\alpha<1\). We do not attribute a published theorem over this enlarged range to KPS. For \(t=\lceil 1/\alpha\rceil\) the largest fixed integer \(\ell\) satisfying \(\ell\alpha<1\) is \(t-1\). Consequently our comparison benchmark is

\[
 1+\frac1{t-1},
 \tag{14}
\]

which is at most \(3/2\) since \(t\geq3\). This comparison avoids counting the older distinct-label walk idea or a mere optimization of the earlier subcritical estimates as new. The parameter \(B\) of the cited subcritical compression estimate is not positive at the saturated length \(t\) when \(t\alpha\geq1\). Our proof instead uses an estimate for that saturated order, whose multiplicity can grow with \(n\).

## 4.2. Strict improvement intervals

At \(\alpha=1/t\), (12) has power \(1+1/t\), strictly less than (14); its logarithmic factor does not affect the strict power comparison. For \(1/t<\alpha<1/(t-1)\), (13) has strictly smaller power than (14) exactly when

\[
 \begin{aligned}
 2+\frac1t-\frac1{t\alpha}&<1+\frac1{t-1},\\
 \frac1\alpha&>t-\frac1{t-1},\\
 \alpha&<\frac{t-1}{t(t-1)-1}.
 \end{aligned}
\]

Every integer \(t\geq3\) therefore supplies a nonempty interval

\[
 I_t=\left[\frac1t,\frac{t-1}{t(t-1)-1}\right).
 \tag{15}
\]

Each such interval lies in \([1/t,1/(t-1))\) (its right endpoint is strictly smaller than \(1/(t-1)\)). The value of \(t\) in Theorems 1 and 2 is indeed the designated integer for every \(\alpha\in I_t\). On these intervals our power is strictly smaller both than the Fourier power \(3/2\) and than the generous subcritical benchmark (14). The first intervals are:

| \(t\) | Interval \(I_t\) |
|---:|:---|
| 3 | \([1/3,\,2/5)\) |
| 4 | \([1/4,\,3/11)\) |
| 5 | \([1/5,\,4/19)\) |
| 6 | \([1/6,\,5/29)\) |

In particular, for \(1/3<\alpha<2/5\), formula (13) reads

\[
 \mu(Z)=O_\alpha(q^{7/3}N^{-1/3})
       =O_\alpha(q^{7/3-1/(3\alpha)}),
\]

and at \(\alpha=1/3\) it gives \(O(q^{4/3}(\ln N)^{1/3})\). For example \(\alpha=3/8\) gives power \(13/9\) instead of \(3/2\). The exponent reduction on a fixed interior value of \(\alpha\) is a positive constant, not merely a logarithmic saving.

We only claim strict improvement over the stated comparison bounds on (15); formula (4) is valid also elsewhere in \(0<\alpha<1/2\) but need not improve the earlier bound there. Neither (4) nor (15) proves the conjectured \(O(q\log q)\) bound on any fixed positive-density exponent interval. All assertions are about uniform subsets of the binary vector space, with \(\alpha\) fixed, and not about arbitrary sampling processes or arithmetic settings.

# 5. Reproducibility and scope

The accompanying Python program uses exact integer and rational arithmetic to check finite instances of the ingredients. It enumerates small binary-vector-space subsets and target sums, verifies the ambient representation counts, the probability of containment and matching-count inequality, the degree and vertex-cover implication, the deterministic graph pruning and distinct-label walk inequalities, and the rational exponent comparisons in (15). It includes overlap of \(X,Y\), zero labels, and the reciprocal boundary. Its output is stored in the accompanying log. These checks are regression tests, not a numerical proof of the asymptotic statements. The universal argument is Sections 2 and 3.

The bounded literature review identified the Babai--Hayes Fourier estimate (recorded by Steinberger), the KPS subcritical distinct-label path method, and Jha's 2024 generalization [4, Theorems 1--3], whose \(k=2\), \(p=q\) form retains the same power \(3/2\). The matching count, cover argument, and walk count themselves are standard ingredients; we do not assert novelty for these in isolation. The narrower claimed contribution is the saturation-aware sum-capture bound and the strict intervals (15). The original near-linear conjecture and Steinberger's conjecture [2, equation (4)] remain unresolved here.

This is an AI-assisted mathematical research note, independently checked by two internal AI reviewers. It is not externally peer reviewed and makes no claim of absolute publication priority.

# References

[1] B. Mennink and B. Preneel, *Hash Functions Based on Three Permutations: A Generic Security Analysis*, CRYPTO 2012, LNCS **7417**, 330--347. DOI: [10.1007/978-3-642-32009-5_20](https://doi.org/10.1007/978-3-642-32009-5_20). The [conference paper, p. 10 of the PDF](https://www.iacr.org/archive/crypto2012/74170328/74170328.pdf#page=10), Conjecture 1 and equation (6), contains the precise sum-capture question. The [authors' conference slides, p. 34 of the PDF](https://www.iacr.org/conferences/crypto2012/slides/6-1-Mennink.pdf#page=34), explicitly allow duplicates among the random elements. The source statement and slide were checked in indexed primary-source text.

[2] J. Steinberger, *The sum-capture problem for abelian groups*, [arXiv:1309.5582v2](https://arxiv.org/pdf/1309.5582v2), version 2 (6 January 2014), pp. 1--3, equations (1)--(4). The version-history paragraph on p. 4 credits L. Babai's *The Fourier Transform and Equations over Finite Abelian Groups*, version 1.3, Section 4, and the paper uses T. P. Hayes's large-deviation estimate (Theorem 1 on p. 7). We credit those prior sources rather than claim (1) as Steinberger's original discovery. This note adopts Steinberger's without-replacement formulation over \(\mathbb F_2^n\).

[3] E. Kiltz, K. Pietrzak and M. Szegedy, *Digital Signatures with Minimal Overhead from Indifferentiable Random Invertible Functions*, CRYPTO 2013, LNCS **8042**, 571--588. DOI: [10.1007/978-3-642-40041-4_31](https://doi.org/10.1007/978-3-642-40041-4_31). [Institutional submitted manuscript](https://research-explorer.ista.ac.at/download/2258/4744/IST-2016-685-v1%2B1_658.pdf), pp. 18--20, Section 6, Theorem 6.2, Corollary 6.3, Definition 6.4 and Lemma 6.6. Used for the prior distinct-label path method and the subcritical parameter comparison, not any other subject of the paper.

[4] A. Jha, *A Note on the Generalized Sum-Capture Problem for Rings*, [author manuscript](https://ashwin-jha.github.io/papers/gsc.pdf), 12 July 2024, pp. 1--2, Theorems 1--3. The earlier Fourier bounds and their extensions to more summands and more general sampling retain the relevant older two-summand order.
