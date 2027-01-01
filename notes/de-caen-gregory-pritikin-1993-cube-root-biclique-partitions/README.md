---
title: "A cube-root error bound for exact multiple biclique partitions"
author: "Research notes"
date: "2027-01-01"
---

## Abstract

Let \(b_k(n)\) be the smallest number of bicliques required to partition the edges of the complete multigraph \(kK_n\), having \(k\) parallel edges between each pair of vertices. De Caen, Gregory and Pritikin conjectured in 1993 that \(b_k(n)=n-1\) for each fixed positive integer \(k\) and every sufficiently large \(n\). Rohatgi, Urschel and Wellens proved \(b_k(n)=(1+o(1))n\), giving a general bound \(n+2kn^{3/4}+k\sqrt n\); for even \(k\), their proof gives \(n+k\sqrt n\). Here we establish
\[
 b_k(n)\le n+(k-1+o(1))n^{1/3}
 \quad\text{for each fixed }k\ge2 .
\]
We give two explicit finite inequalities using evaluations of quadratic polynomials over a finite field, the second reserving a family of vertices that need no padding stars. The first also implies \(b_{k(n)}(n)/n\to1\) whenever \(k(n)=o(\sqrt n)\). These statements improve the general error estimate, not the known exact optimum for multiplicities already settled. They do not prove the conjectured eventual equality.

## 1. The problem and previous bounds

For positive integers \(k,n\), \(kK_n\) is the loopless multigraph with \(k\) edges between each pair of distinct vertices. A biclique is a simple complete bipartite graph with two disjoint nonempty parts. A collection of bicliques on subsets of the vertex set is an exact \(k\)-fold cover if each pair of distinct vertices occurs in opposite parts in exactly \(k\) members of the collection. The collection is indexed: repeated pairs of parts are permitted and correspond to different parallel edge copies. Such a cover is equivalent to a partition of the edges of \(kK_n\), since the \(k\) occurrences of each pair can be assigned the \(k\) different copies independently. Denote its minimum size by \(b_k(n)\).

The conjecture of de Caen, Gregory and Pritikin [1] is that for every fixed positive integer \(k\),
\[
 b_k(n)=n-1
 \qquad\text{for all sufficiently large }n.
 \tag{1}
\]
See also Conjecture 1 in the published paper of Rohatgi, Urschel and Wellens [2] (Conjecture 1.1 in the preprint) and Conjecture 4 in the REGS 2011 problem list [3]. The lower bound \(b_k(n)\ge n-1\) is valid for every \(k\ge1\), while the classical Graham–Pollak theorem supplies equality for \(k=1\).

The original work gives eventual equality for many multiplicities, including all \(1\le k\le18\). This does not mean that every \(k>18\) is unresolved. For example, Huang [4, Theorems 3.2, 3.8, 3.15 and 3.16] gives specific equality cases and eventual-equality families using Hadamard, skew-Hadamard and conference matrices. Geertsema and Vander Meulen [5, Introduction and Theorems 1, 4 and 10] discuss the necessary condition \(n\ge2k\) for equality when \(n\ge2\), matrix-derived equality examples, and bounds mainly for \(n\le2k\). Moreover, Huang [4, p. 297] explicitly observes that a single equality case \(b_k(n_0)=n_0-1\), \(n_0\ge2\), already yields \(b_k(n)\le n+n_0-3\) for every \(n\ge2\), by his Corollary 2.2.1 (gluing equality cases) and monotonicity in \(n\). Thus for each multiplicity with a known equality case, an \(O_k(1)\) error is already available, whether or not (1) has been established for that multiplicity. Our estimate is a uniform explicit construction; it is not a stronger fixed-parameter bound in those known equality-case domains.

The general asymptotic result of Rohatgi, Urschel and Wellens [2, Theorem 2 and Section 2] gives, for each fixed \(k\) and all sufficiently large \(n\),
\[
 n-1\le b_k(n)\le n+2kn^{3/4}+k\sqrt n .
 \tag{2}
\]
For even \(k\) the intermediate correction of order \(n^{3/4}\) is not needed; the proof of their Theorem 11 gives \(b_k(n)\le n+k\sqrt n\) in that case. Our comparison is with these general upper estimates, not with exact results for specific multiplicities.

We distinguish this problem from covers with variable edge multiplicities (including odd covers) and the separate complementary clique partition problem also studied in [2].

## 2. Finite inequalities and consequences

**Theorem 1.** Let \(n\ge2\), \(k\ge1\) be integers. If \(q\) is a prime power such that \(q\ge k\) and \(n\le q^3\), then
\[
 n-1\le b_k(n)\le n+k(q-1).
 \tag{3}
\]

**Theorem 2.** Let \(k\ge2\), let \(q\ge k\) be a prime power, and put \(C=\binom{k}{2}\). If
\[
 q\le n\le q^3-Cq^2+q,
 \tag{4}
\]
then
\[
 b_k(n)\le n-q+k(q-1)=n+(k-1)q-k.
 \tag{5}
\]
Condition (4) is sufficient, not necessary, for the construction below.

**Corollary 3 (fixed multiplicity).** For each fixed integer \(k\ge2\),
\[
 b_k(n)\le n+(k-1+o(1))n^{1/3}
 \qquad(n\to\infty).
 \tag{6}
\]
Also \(b_1(n)=n-1\). The general upper error exponent in (6) is smaller than the exponents in (2) and its even-\(k\) refinement. No matching lower bound of order \(n^{1/3}\) on the error is claimed.

**Corollary 4 (uniform multiplicity).** For integers \(n\ge2,k\ge1\), define
\[
 M=\max\{2,k,\lceil n^{1/3}\rceil\}.
\]
Then
\[
 b_k(n)\le n+2kM.
 \tag{7}
\]
In particular, for a positive integer-valued function \(k=k(n)\) such that \(k=o(\sqrt n)\),
\[
 b_{k(n)}(n)/n\longrightarrow1 .
 \tag{8}
\]
This is a uniform consequence of (3), not a claim of novelty in every parity or subrange of (8). The earlier even-multiplicity proof in [2] already has a square-root-type error term. The sharper coefficient in (6) concerns fixed multiplicity.

## 3. Lower bound and two elementary operations

For completeness, the lower bound in (3) follows from the usual linear algebra argument. If an exact \(k\)-fold cover has \(d<n-1\) bicliques with parts \(A_j,B_j\), there exists a nonzero real vector \(x=(x_1,\ldots,x_n)\) satisfying \(\sum_i x_i=0\) and \(\sum_{i\in A_j}x_i=0\) for \(1\le j\le d\), since there are fewer than \(n\) homogeneous linear equations. Exact multiplicity gives
\[
 k\sum_{u<v}x_ux_v=
 \sum_{j=1}^d\left(\sum_{u\in A_j}x_u\right)
             \left(\sum_{v\in B_j}x_v\right)=0.
\]
But the left side is \(-\tfrac{k}{2}\sum_i x_i^2<0\), a contradiction. For \(k=1\), ordering the vertices and assigning each pair to its earlier endpoint gives the \(n-1\) stars attaining the lower bound.

**Observation 1 (pulling back a partition).** Let \(V\) be finite, \(Q\) a totally ordered set of \(q\) elements, and \(\pi:V\to Q\). There is a collection of at most \(q-1\) bicliques that separates two distinct vertices \(u,v\) exactly once if \(\pi(u)\ne\pi(v)\) and not at all otherwise.

For each \(a\) other than the largest element of \(Q\), take one biclique with parts
\[
 \{v:\pi(v)=a\},\qquad \{v:\pi(v)>a\}.
 \tag{9}
\]
Discard any member with an empty part. If two values differ, precisely the member indexed by the smaller value separates the pair. Equal values are never separated. This is the pullback of the ordinary \(q-1\)-star partition of \(K_q\).

**Observation 2 (padding with stars).** Suppose a collection of bicliques has multiplicity at most \(k\) for every pair, and let its residual multiplicities \(r(u,v)\) be in \(\{0,1,2\}\). Suppose that \(T\subseteq V\) satisfies
\[
 \begin{split}
 r(u,v)&=0 &&(u,v\in T,\ u\ne v),\\
 r(u,v)&\le1 &&(u\in T,\ v\notin T).
 \end{split}
 \tag{10}
\]
Then at most \(|V|-|T|\) extra bicliques suffice for exact multiplicity \(k\).

Choose an order on \(V\setminus T\). A pair with residual multiplicity two has both endpoints outside \(T\); assign it to both endpoint-centered stars. A pair of residual multiplicity one with both endpoints outside \(T\) is assigned to the earlier endpoint. If only one endpoint is outside \(T\), assign the pair to that endpoint. For each vertex in \(V\setminus T\), assemble all pairs assigned to it into one star, omitting empty stars. Each pair is now covered by precisely its residual multiplicity. A star has no edges between its leaves, so it introduces no unintended pairs. For \(T=\varnothing\), this is the star padding used by [2]; a distinguished set satisfying (10) will save stars.

## 4. Proof of Theorem 1

Let \(\mathbb F_q\) be the field of order \(q\) and fix \(k\) distinct evaluation points
\[
 t_1,\ldots,t_k\in\mathbb F_q.
 \tag{11}
\]
There are exactly \(q^3\) polynomials of degree at most two,
\[
 f(X)=aX^2+bX+c,\qquad a,b,c\in\mathbb F_q.
 \tag{12}
\]
Use \(n\) distinct such polynomials, including constants if desired, as vertices.

For each \(i\), apply Observation 1 to the map \(\pi_i(f)=f(t_i)\), with an arbitrary order of the field elements. The resulting collection uses at most \(k(q-1)\) bicliques, and a pair of distinct polynomials \(f,g\) occurs in precisely
\[
 k-\#\{i\in[k]:f(t_i)=g(t_i)\}
 \tag{13}
\]
of them. The difference \(f-g\) is a nonzero polynomial of degree at most two; hence it has at most two distinct roots in the field. Thus the number subtracted in (13) lies in \(\{0,1,2\}\) and is at most \(k\). This includes \(k=1\) or \(2\) and works in every characteristic.

Apply Observation 2 with \(T=\varnothing\). At most \(n\) extra stars make the multiplicity of every pair exactly \(k\), proving (3).

## 5. Proof of Theorem 2: the reserved constant family

Assume \(k\ge2\) and use the points (11). Let \(T\) consist of all \(q\) constant polynomials. For the other vertices use only polynomials of degree at most two whose values at the \(k\) evaluation points are pairwise distinct.

For two distinct points \(t_i,t_j\), equality of values in (12) is equivalent to
\[
 (t_i-t_j)(a(t_i+t_j)+b)=0.
\]
Because \(t_i-t_j\ne0\), this means \(b=-a(t_i+t_j)\); the coefficients \(a,c\) are free. Exactly \(q^2\) polynomials fail the distinctness test at that particular pair of points. The union bound over \(C=\binom{k}{2}\) pairs leaves at least \(q^3-Cq^2\) polynomials that pass all the tests. None is constant, because \(k\ge2\).

Condition (4) implies \(0\le n-q\le q^3-Cq^2\). Take every member of \(T\) and \(n-q\) distinct passing polynomials as vertices. Their evaluation cover still has at most \(k(q-1)\) bicliques and residual multiplicity at most two.

Two different constants disagree at every evaluation point, so their residual multiplicity is zero. A passing polynomial has pairwise distinct evaluation values, so it agrees with a given constant at most once. Conditions (10) hold for the distinguished set \(T\). Apply Observation 2, now using at most the \(n-q\) nonconstant vertices as centers. The number of bicliques is at most
\[
 k(q-1)+(n-q)=n+(k-1)q-k,
\]
as claimed. The improvement in the coefficient comes from eliminating \(q\) stars, not from increasing the number of evaluation bicliques.

## 6. Choosing the field

For Corollary 3, fix \(k\ge2\), let \(C=\binom{k}{2}\) and \(s=n^{1/3}\). Take the least prime \(q\ge\max\{k,s+C+1\}\). The prime number theorem implies \(q=(1+o(1))s\): for every fixed \(\varepsilon>0\) there is a prime in \([x,(1+\varepsilon)x]\) for all sufficiently large \(x\). This application keeps \(k\) fixed. In particular \(q\le n\) eventually. Also,
\[
 q^3-Cq^2+q=q^2(q-C)+q\ge s^3=n.
\]
Thus Theorem 2 applies, giving (6).

For Corollary 4, let \(q\) be the least power of two at least \(M\) as defined in the statement. The finite field exists and \(M\le q<2M\), \(q^3\ge n\), \(q\ge k\). By (3), \(b_k(n)<n+2kM\). If \(k=o(\sqrt n)\), then
\[
 \frac{kM}{n}
 \le\frac{2k+k^2+k(n^{1/3}+1)}{n}
 =o(1).
\]
The lower bound \(n-1\) supplies the other side for (8).

## 7. Relation to prior constructions

The pullback of ordinary graph partitions along coordinate maps occurs in earlier list-cover constructions: Cioabă and Tait [6, Examples 1 and 3] give a rectangular grid and a three-direction triangular grid. The latter gives multiplicities two or three, not exact arbitrary multiplicity. Rohatgi, Urschel and Wellens [2, Section 2] construct designs with bounded pair intersections (their Lemma 7), followed by membership versus nonmembership cuts. Their application uses intersections at most one and cut multiplicities that are even. The additional correction when \(k\) is odd produces the \(n^{3/4}\) error term.

Here we instead pull back a *one-fold* partition of each quotient; with quadratic evaluations, two coincident coordinates leave a deficit of at most two, exactly repairable with one star per vertex. That combination gives (3) without a parity distinction, and the reserved constants give (5). Finite fields, polynomial root bounds, coordinate pullbacks and star padding are classical; the contribution here is the new general upper estimate obtained by this combination.

For comparison with the method's limits, when \(k\ge3\), the general list-cover lower bound of Cioabă and Tait [6, Theorem 2.3] implies that a preliminary cover of \(K_n\) all of whose multiplicities belong to \(\{k-2,k-1,k\}\) needs \(\Omega(n^{1/3})\) bicliques. This is an existing lower bound for the *preliminary list-cover problem*, not a lower bound on the surplus of an arbitrary exact cover over \(n-1\). It is entirely compatible with (1).

We checked the cited accessible sources and performed a targeted search for this exact cube-root bound without finding it in those sources. The original 1993 chapter is identified by bibliographic records and the subsequent authors' precise formulations; its full text was not accessible in our search. We do not assert absolute priority, that all multiplicities above 18 are unresolved, or the full conjecture. The accompanying finite regression checks are supplementary and do not replace the analytic proofs.

## References

[1] D. de Caen, D. A. Gregory and D. Pritikin, *Minimum biclique partitions of the complete multigraph and related designs*, in R. S. Rees (ed.), *Graphs, Matrices, and Designs*, Lecture Notes in Pure and Applied Mathematics **139**, Marcel Dekker, 1993, pp. 93–119. [Publisher book preview](https://api.pageplace.de/preview/DT0400.9781351444385_A30456668/preview-9781351444385_A30456668.pdf).

[2] D. Rohatgi, J. C. Urschel and J. Wellens, *Regarding two questions about clique and biclique partitions*, Electronic Journal of Combinatorics **28**(4) (2021), #P4.53. [DOI: 10.37236/9564](https://doi.org/10.37236/9564). [Published PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p53/pdf/). [arXiv:2005.02529](https://arxiv.org/abs/2005.02529).

[3] S. M. Cioabă (presenter), *Extensions of biclique decomposition*, REGS 2011, Conjecture 4, in D. B. West's research problems list. [Problem page](https://www.dwest.web.illinois.edu/regs/hypbidec.html).

[4] Q.-X. Huang, *On complete bipartite decomposition of complete multigraphs*, Ars Combinatoria **38** (1994), 292–298. [Published paper](https://combinatorialpress.com/article/ars/Volume%20038/volume-38-paper-28.pdf).

[5] K. J. Geertsema and K. N. Vander Meulen, *Decompositions of complete multigraphs derived from Hadamard matrices*, Journal of Combinatorial Theory, Series A **103**(1) (2003), 17–26. [DOI: 10.1016/S0097-3165(03)00053-0](https://doi.org/10.1016/S0097-3165(03)00053-0). [Published article](https://www.sciencedirect.com/science/article/pii/S0097316503000530).

[6] S. M. Cioabă and M. Tait, *Variations on a theme of Graham and Pollak*, Discrete Mathematics **313**(5) (2013), 665–676. [DOI: 10.1016/j.disc.2012.12.001](https://doi.org/10.1016/j.disc.2012.12.001). [Published article](https://www.sciencedirect.com/science/article/pii/S0012365X12005237).
