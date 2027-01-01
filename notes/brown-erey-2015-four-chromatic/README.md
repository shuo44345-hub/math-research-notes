# The four-chromatic case of the Brown–Erey conjecture

January 2027. Research note on Brown and Erey's 2015 conjecture, with an exact offline computational component.

## Abstract

For a finite simple graph \(G\), write \(P_G(q)\) for its number of proper colourings with \(q\) labelled colours. We prove the Brown–Erey upper bound for every 2-connected graph with chromatic number four and every integer \(q\ge4\). The new part follows from a stronger bound for connected four-chromatic graphs without a \(K_4\). We use the connected colouring bound of Knox and Mohar to constrain colour collisions, and apply the random-order entropy method of Fox, He and Manners to selected neighbourhoods. A refinement using Gallai's theorem gives an explicit finite reduction. Six exact polynomial coefficient certificates and the published Lalonde–McKay enumerations of small edge-critical graphs complete the proof. The accompanying Python program uses only the standard library, contains the normalized graph6 data, and reproduces all integer checks offline. The conjecture for larger chromatic numbers is not addressed.

## 1. Statement and previous results

All graphs here are finite and simple. Write \((q)_j=q(q-1)\cdots(q-j+1)\), and let \(C_m\) be the cycle on \(m\) vertices. Brown and Erey [1, Conjecture 3.2] proposed that a 2-connected graph \(G\) of order \(n>k\ge4\) and chromatic number \(k\) satisfies

\[
P_G(q)\le \frac{(q)_k P_{C_{n-k+2}}(q)}{q(q-1)}
       =(q-1)_{k-1}\big((q-1)^{n-k+1}+(-1)^{n-k}\big).
\]

We consider integer colour counts \(q\ge k\). The original conjectured extremal example is a \(K_k\) with an ear joining two distinct clique vertices. Engbers, Erey, Fox and He [2, Theorem 1.2] proved the result for \(q=k\). Yang [3, Theorems 2.8 and 3.12] established it when the clique number is \(k\), or the independence number is two. These are prior results, not new cases here.

**Theorem 1.** If \(G\) is a 2-connected four-chromatic graph on \(n>4\) vertices and \(q\ge4\) is an integer, then

\[
P_G(q)\le(q-1)(q-2)(q-3)
  \big((q-1)^{n-3}+(-1)^{n-4}\big).
\]

For the outstanding case we prove the following stronger statement, which does not require 2-connectivity.

**Theorem 2.** Let \(G\) be a connected four-chromatic graph with no copy of \(K_4\), of order \(n\). For every integer \(q\ge5\), putting \(r=q-1\), we have

\[
P_G(q)<B_n(q),\qquad
B_n(q)=r(r-1)(r-2)(r^{n-3}-1).
\]

Theorem 2 implies Theorem 1 for \(q\ge5\) and \(K_4\)-free graphs because \((-1)^{n-4}\ge-1\); the remaining cases are the previously proved results [2,3]. The ear example attains the bound of Theorem 1 by the clique-sum formula and cycle polynomial; we do not undertake an independent equality classification.

The connected analogue, Tomescu's generalized conjecture, has the weaker upper bound \((q)_k(q-1)^{n-k}\). For \(k=4\), Knox and Mohar [4] proved this bound even for connected graphs of chromatic number at least four. Sun, Wang and Zeng [5] recently established the generalized connected conjecture for all \(q\ge k\ge4\); their proof of the remaining cases uses colour collisions and entropy. This connected statement is not the 2-connected conjecture of [1]. We use [4] as an input and adapt the established entropy method [5,6] to produce the additional strict deficit in Theorem 2. The present proof is computer-assisted: the unbounded parameters are handled by mathematical inequalities, with the remaining finite graph checks based on a published complete enumeration. No independent generation of that enumeration, external review of this note, or absolute priority is asserted.

## 2. Reduction to critical graphs

A graph is called four-critical here if its chromatic number is four and every proper subgraph is three-colourable. Take a four-chromatic induced subgraph of \(G\) with the least possible number of vertices, and then delete edges until no further edge can be deleted while preserving chromatic number four. The resulting graph \(H\) is four-critical: deleting a vertex from the original chosen induced graph already makes it three-colourable, and deleting an edge from \(H\) does as well. Let \(h=|V(H)|\).

Such \(H\) is connected, has minimum degree at least three, and has no cut vertex. Indeed, a vertex of degree at most two could be added back to a three-colouring of the remaining graph. If it were disconnected, or had a cut vertex, its proper pieces would admit three-colourings, which can be combined (permuting colours on pieces sharing a cut vertex). Since \(G\) is \(K_4\)-free, so is \(H\). Thus \(h>4\). If \(h=5\), the complement has maximum degree one; two disjoint edges in the complement would give a three-colouring of \(H\), while at most one edge gives a \(K_4\) in \(H\). Hence \(h\ge6\).

It suffices to prove

\[
P_H(q)<B_h(q)
\]

for all such \(H\) and all integers \(q\ge5\). Order the other \(n-h\) vertices along a rooted spanning forest extending the connected subgraph \(H\), so that each has an already coloured neighbour. For every colouring of \(H\) there are at most \(r^{n-h}\) extensions to \(G\). Consequently,

\[
P_G(q)\le r^{n-h}P_H(q)<r^{n-h}B_h(q)
    \le B_n(q).
\]

This also explains why we prove the fixed negative sign in \(B_h\), rather than a bound depending on the parity of \(h\).

### The case \(h=6\)

For clarity, this order can be handled without the computer. The complement \(J\) of \(H\) has maximum degree at most two. A triangle of \(J\) would be a whole component. If the other three vertices contained an edge, \(H\) could be three-coloured, using the triangle, that edge and the remaining singleton as colour classes. If not, those three vertices and one triangle vertex would form a \(K_4\) in \(H\). Thus \(J\) is triangle-free. All its cliques have size at most two, so a clique partition is made of matching edges and singletons. We obtain

\[
\nu(J)=|V(J)|-\chi(H)=2.
\]

Since \(H-v\) is three-colourable for every vertex \(v\), \(\nu(J-v)=2\) for every \(v\). Components of \(J\) are paths, cycles and isolated vertices. A nontrivial component with an even number of vertices has a perfect matching; deleting any one of its vertices reduces its matching number. In a nontrivial odd path, deleting the second vertex from an end also reduces its matching number, leaving an isolated vertex and a shorter odd path. These possibilities contradict \(\nu(J-v)=2\). Every nontrivial component is therefore an odd cycle of length at least five. As \(\nu(J)=2\), we have \(J=C_5\cup K_1\). Thus \(H\) is the five-rim wheel \(W_5\), with a universal hub. Its polynomial is

\[
P_H(q)=q\big((q-2)^5-(q-2)\big)
=r(r-1)(r-2)(r+1)(r^2-2r+2).
\]

In particular,

\[
B_6(q)-P_H(q)=r(r-1)(r-2)(r^2-3)>0.
\]

For the rest of the proof assume \(h\ge7\).

## 3. Collision probability and entropy

Suppose that \(P_H(q)\ge B_h(q)\), and choose a proper \(q\)-colouring \(\gamma\) uniformly at random. For any distinct nonadjacent vertices \(u,v\), identifying them gives a connected simple graph \(H/uv\) on \(h-1\) vertices (suppress parallel edges). Its chromatic number is at least four because any colouring of the quotient induces a colouring of \(H\). Its \(q\)-colourings are in bijection with colourings of \(H\) in which \(u,v\) receive the same colour. If its chromatic number exceeds \(q\), this number is zero; otherwise the connected theorem of Knox and Mohar [4, Theorem 1.2 in the author preprint] gives

\[
P_{H/uv}(q)\le(q)_4r^{h-5}.
\]

Consequently, for every such pair,

\[
\Pr(\gamma(u)=\gamma(v))
 \le\frac{(q)_4r^{h-5}}{B_h(q)}
 =\frac{q}{r^2(1-r^{-(h-3)})}
 \le\frac{r^2}{(r-1)(r^2+1)}.
\]

Write

\[
D=(r-1)(r^2+1),\qquad p_N=r^2,\qquad p=p_N/D.
\]

Adjacent vertices have collision probability zero. The inequality above is the only place where the connected colouring bound is used; it neither assumes an inductive Brown–Erey statement nor assumes its conclusion for a quotient.

For each vertex \(v\), choose a designated subset \(S_v\) of either three or four neighbours. Independently of the uniform colouring \(\gamma\), choose a uniformly random ordering of the vertices. Let \(j\) be the number of designated neighbours earlier than \(v\), and \(Y_v\) the number of distinct colours they use. In a fixed ordering, the conditional entropy of the colour at \(v\) given all previous colours is at most the logarithm of the number of colours not used by its earlier neighbours. Ignoring non-designated neighbours can only increase this upper bound. The entropy chain rule, followed by averaging over the ordering, consequently gives

\[
\log P_H(q)\le \sum_{v\in V(H)}\mathbb E\log(q-Y_v).
\]

This is the Overprediction Lemma of Fox, He and Manners [6, Section 2] in a conditional-entropy form. The designated-neighbour reduction is also an established technique [5,6].

If \(d=|S_v|\), the relative ordering of \(v\) and its \(d\) chosen neighbours is uniform, so \(j\) is uniform on \(0,\ldots,d\), and conditional on \(j\) the earlier subset of \(S_v\) is a uniform \(j\)-subset independent of \(\gamma\). In any colouring, a colour occurring \(a\ge1\) times in that subset contributes \(a-1\le {a\choose2}\) to \(j-Y_v\). Summing over colours and taking conditional expectations gives

\[
\mathbb E[j-Y_v\mid j]\le {j\choose2}p.
\]

Hence, by concavity of the logarithm and \(q-j\ge q-4\ge1\),

\[
\mathbb E\log(q-Y_v)
 \le \frac1{d+1}\sum_{j=0}^{d}
       \log\left(q-j+{j\choose2}p\right).
\]

A useful improvement occurs when \(d=3\) and two of the chosen neighbours are adjacent. Then those two vertices cannot collide. Conditional on \(j=2\), at most two of the three possible pairs can collide, giving \(2p/3\) instead of \(p\); for \(j=3\) we get \(2p\) instead of \(3p\). We refer to this choice as a marked triple.

The following rational functions encode the resulting normalized bounds. All denominators are positive for \(r\ge4\):

\[
\begin{aligned}
 A_N&=(r+1)((r-1)D+p_N)((r-2)D+3p_N),&
 A_D&=r^3D^2,\\
 C_N&=(r-3)D+6p_N,& C_D&=rD,\\
 T_N&=(r+1)(3(r-1)D+2p_N)((r-2)D+2p_N),&
 T_D&=3r^3D^2.
\end{aligned}
\]

Put \(A=A_N/A_D\), \(C=C_N/C_D\), and \(T=T_N/T_D\). Exponentiating the preceding estimates, and dividing the contribution of each vertex by \(r\), yields respectively

\[
\begin{array}{c|c}
\text{chosen neighbours}&\exp(\mathbb E\log(q-Y_v))/r\\
\hline
\text{three}&\le A^{1/4}\\
\text{four}&\le (AC)^{1/5}\\
\text{marked triple}&\le T^{1/4}.
\end{array}
\]

For example, the first product of unnormalized factors is
\((r+1)r(r-1+p)(r-2+3p)\); the corresponding factor for four neighbours acquires \(r-3+6p\). The marked product replaces \(p,3p\) in the last two factors by \(2p/3,2p\). These observations give exactly the displayed rational functions.

We will compare the entropy bounds with a common lower bound for the normalized target:

\[
\frac{B_h(q)}{r^h}
 =\frac{(r-1)(r-2)}{r^2}(1-r^{-(h-3)})
 \ge U=\frac{(r-1)(r-2)(r^4-1)}{r^6}.
\]

Denote the numerator and denominator of \(U\) by \(U_N\) and \(U_D\), respectively.

## 4. Infinite parameter reduction

We call a vertex high if its degree in \(H\) is at least four. By Brooks' theorem there is at least one high vertex: otherwise the connected graph \(H\) would be cubic, and since it is not \(K_4\) it would be three-colourable.

First choose four neighbours at one high vertex and three at every other vertex. The entropy estimate gives

\[
\frac{P_H(q)}{r^h}\le A^{(5h-1)/20}C^{4/20}.
\]

To handle large \(h\) for even the smallest colour count, we use the following additional alternatives.

**At least two high vertices.** Choose four neighbours at two high vertices and three elsewhere. Then

\[
\frac{P_H(q)}{r^h}\le A^{(5h-2)/20}C^{8/20}.
\]

**Exactly one high vertex.** Let it be \(v\). The graph \(H-v\) is connected and has minimum degree at least two. Since all its vertices had degree three in \(H\), it is the entire subgraph induced by degree-three vertices of the four-critical graph. Gallai's classical theorem says that every component of the low-degree subgraph of a critical graph is a Gallai tree, whose blocks are complete graphs or odd cycles. We use the version for graphs critical under proper subgraphs, stated explicitly in [7, Theorem 1.2], also [8, Theorem 1.4]. Thus \(H-v\) is a Gallai tree.

A leaf block (or its sole block if there is just one) cannot be a single edge, by minimum degree two. It cannot be \(K_4\), since \(H\) is \(K_4\)-free; its blocks with more vertices are therefore an odd cycle, including a possible triangle. At most one vertex of this endblock is a cut vertex, so it contains two adjacent non-cut vertices. Each of these has degree two in \(H-v\) and degree three in \(H\), and hence each is adjacent to \(v\). Together with \(v\) they form a triangle. Choose the ordinary four-neighbour set at \(v\) and marked triples at the two degree-three vertices of this triangle. Use ordinary triples elsewhere. It follows that

\[
\frac{P_H(q)}{r^h}\le A^{(5h-11)/20}C^{4/20}T^{10/20}.
\]

We next give exact algebraic inequalities that make these bounds effective.

### Polynomial certificates

All polynomials in this subsection have integer coefficients. The difference \(A_D-A_N\), on writing \(r=4+z\), has coefficients in descending order

\[
2,\ 57,\ 707,\ 4980,\ 21753,\ 60187,\ 102617,\ 97981,\ 39714.
\]

In particular \(0<A<1\) for every real \(r\ge4\).

For nonnegative integers \(a,c,t\), define the polynomial

\[
X_{a,c,t}(r)=
U_N^{20}A_D^a C_D^c T_D^t
 -
U_D^{20}A_N^a C_N^c T_N^t.
\]

The following six rows certify that \(X_{a,c,t}(r)>0\) for every real \(r\ge q_0-1\), by expanding in \(z=r-(q_0-1)\). The table records the degree and the least coefficient over the entire nonzero degree range, including the constant coefficient. In every row all coefficients are strictly positive.

| \(q_0\) | \(m\) | choices | \(a\) | \(c\) | \(t\) | degree | least coefficient |
|---:|---:|:---|---:|---:|---:|---:|---:|
| 5 | 13 | two high | 63 | 8 | 0 | 718 | 90 |
| 5 | 13 | one high, two marked | 54 | 4 | 10 | 711 | 4723920 |
| 6 | 10 | one high | 49 | 4 | 0 | 576 | 50 |
| 7 | 9 | one high | 44 | 4 | 0 | 531 | 40 |
| 8 | 8 | one high | 39 | 4 | 0 | 486 | 30 |
| 9 | 7 | one high | 34 | 4 | 0 | 441 | 20 |

These are finite identities for polynomials, not tests at sampled \(q\)-values. They can be verified using just integer addition, subtraction and convolution: construct the coefficient lists of the displayed numerators and denominators after substituting \(r=z+q_0-1\); raise to the indicated powers by repeated multiplication; subtract the two resulting lists, remove only leading zero coefficients, and check the claimed degree and every coefficient. The attached verifier carries this out for all 3469 coefficients in the six differences and the nine coefficients in the preliminary difference, using integer arithmetic only.

The inequality \(X_{a,c,t}>0\) is exactly

\[
A^a C^c T^t<U^{20}.
\]

The corresponding exponents in the entropy estimates have the value \(a\) at \(h=m\), and increase by five each time \(h\) increases by one, with \(c,t\) unchanged. Since \(A<1\), the same strict inequality therefore holds for all \(h\ge m\). In any certified case we have

\[
P_H(q)/r^h<U\le B_h(q)/r^h,
\]

contradicting the assumption \(P_H(q)\ge B_h(q)\).

The first two rows cover every \(h\ge13,q\ge5\), using the high-vertex alternatives. The last four rows cover \(q\ge6,h\ge10\); \(q\ge7,h\ge9\); \(q\ge8,h\ge8\); and \(q\ge9,h\ge7\), respectively. Together with the analytical \(h=6\) argument, this leaves precisely the following integer ranges in the critical-graph reduction:

\[
\begin{array}{c|l}
h&\text{colours }q\\
\hline
7&5,6,7,8\\
8&5,6,7\\
9&5,6\\
10,11,12&5.
\end{array}
\]

## 5. Exact finite verification

For the finite ranges we rely on the published complete edge-critical graph enumeration of Olivier Lalonde [9, Section 3.1 and Table 1], hosted by Brendan McKay [10]. The catalogue was generated with nauty and filters for criticality. In [9, p. 10], Lalonde reports that McKay independently enumerated the edge-four-critical graphs through order 13 and that the two enumerations agree. This is the completeness input to this proof: we do not claim to have independently generated the graph list. An edge-four-critical graph in [9,10] has chromatic number four and deleting any edge makes it three-colourable; the catalogue excludes isolated vertices. Every \(H\) from Section 2 therefore belongs to the corresponding list up to isomorphism.

The graph data used here are the public files

`crit_6_4.g6`, ..., `crit_12_4.g6`

at [10]. They contain the following numbers of graph6 records, as reported by [9, Table 1]. For offline reproducibility the verifier embeds the normalized ASCII data in losslessly compressed form, preserving the catalogue order within each file, with exactly one LF after every row. The following are SHA-256 hashes of those normalized files, not a claim about the byte transfer format of the originating web server.

| order | records | normalized bytes | normalized SHA-256 |
|---:|---:|---:|:---|
| 6 | 1 | 5 | 602c591d7dd97904e73c59d05f856b1b81228a90295c7fbf4fc5298af1e38fb1 |
| 7 | 2 | 12 | 38ea8ea0d63a8bf9c15a8de27749e7b4af0278a6fe783798930ef9b3600263fc |
| 8 | 5 | 35 | 315f6126022d9c49ffe4341a6a9d5114d81614d9f7c37415ab086a827af9ec14 |
| 9 | 21 | 168 | 99382e1315e4b4901a4d72071072aa7b06e8b0fc90d13df4fdc520b9aa0ade08 |
| 10 | 150 | 1500 | 560084a4299d6d8fe60dfefc580fb733a9383dfea00ef1280bb137aecebf16b6 |
| 11 | 1221 | 14652 | 7cb4cfa692994986438ce55d3a75ce821d715953de3d93932943be79395b7025 |
| 12 | 14581 | 189553 | a23e960528ea64065b1321b6dbb7c3615917a4800f7e46ad0ec93323b4dbbcac |

The concatenation has 15981 rows and 205925 bytes, with SHA-256

`8cf91003b1fef31c44b8e69e75f09731e883b8ddecf6bf38bfdaf0785e91ac46`.

Each record is decoded using the graph6 specification [10]. For these orders the header is the number of vertices plus 63 as one ASCII character, followed by six-bit groups (each stored as the corresponding integer plus 63) describing edges in the order
\((0,1),(0,2),(1,2),(0,3),\ldots,(h-2,h-1)\), most significant bit first. At the end of a record the unused padding bits are zero. The program verifies record lengths, padding, counts, exact row distinctness, all normalized hashes and chromatic criticality. In particular it checks that every original graph is four-colourable but not three-colourable and that each of its 347933 edge-deleted graphs is three-colourable (this is an additional validation, not a proof of completeness of the list).

For exact evaluation of the chromatic polynomial at integer \(q\), let \(F(S,q)\) count the colourings of the induced graph on a subset \(S\) of vertices. Set \(F(\varnothing,q)=1\) for \(q\ge0\) and \(F(S,0)=0\) for nonempty \(S\). For nonempty \(S\) and \(q\ge1\), choose its least vertex \(v\). Its colour class is a unique independent set \(I\subseteq S\) containing \(v\). Choose the labelled colour of \(v\) in \(q\) ways; the remaining vertices must use other colours. We have the exact recurrence

\[
F(S,q)=q\sum_{\substack{I\subseteq S\\v\in I\\ I\text{ independent}}}
              F(S\setminus I,q-1).
\]

Thus \(P_H(q)=F(V(H),q)\). The implementation precomputes independent sets and memoizes this recurrence; all values are integers. The positivity/existence checks for three- and four-colourability use a separate elementary backtracking routine. The finite evaluation table below includes the \(h=6,q=5\) case as a redundant regression, not as a necessary base of the proof.

For each row, we record the maximum polynomial value \(P_H(q)\) over the corresponding catalogue and the minimum of \(B_h(q)-P_H(q)\). Because \(B_h(q)\) depends only on \(h,q\), it suffices that the latter value is strictly positive.

| \(h\) | \(q\) | records | maximum \(P_H(q)\) | minimum gap |
|---:|---:|---:|---:|---:|
| 6 | 5 | 1 | 1200 | 312 |
| 7 | 5 | 2 | 5040 | 1080 |
| 7 | 6 | 2 | 31680 | 5760 |
| 7 | 7 | 2 | 134400 | 21000 |
| 7 | 8 | 2 | 443520 | 60480 |
| 8 | 5 | 5 | 16080 | 8472 |
| 8 | 6 | 5 | 131760 | 55680 |
| 8 | 7 | 5 | 690480 | 242520 |
| 9 | 5 | 21 | 56160 | 42120 |
| 9 | 6 | 21 | 580320 | 357120 |
| 10 | 5 | 150 | 205920 | 187272 |
| 11 | 5 | 1221 | 715680 | 857160 |
| 12 | 5 | 14581 | 2301120 | 3990312 |

The total number of exact graph-colour-count evaluations is 16018 (16017 required by the mathematical reduction). Different direct counting implementations were also used in internal independent checks of these data and inequalities. No floating-point tolerance enters the finite proof. Every gap is strictly positive; by Sections 2–4 these finite checks complete the proof of Theorem 2 and hence Theorem 1.

## 6. Reproduction and scope

In a local Python 3 installation run

```sh
python3 -B verify.py
```

as a terminal command. No downloads or third-party Python packages are needed. The program contains the graph data attributed to [9,10], a coefficient-convolution check of the unbounded-parameter certificates, exact graph6 decoding, criticality checks, and the counting recurrence. Its recorded output is in `verification.txt`. It does not generate all edge-four-critical graphs: the published enumeration is the explicit completeness input, independently reported to agree across Lalonde and McKay. This differs from merely testing a finite set of examples; the mathematical proof eliminates all remaining orders and colour counts before the finite computations are used.

The contribution is the full four-chromatic, integer-colour-count case of [1, Conjecture 3.2], and the stronger strict connected \(K_4\)-free estimate. The \(q=4\) and \(K_4\)-containing cases already follow from [2,3], and the independence-number-two case was already covered by [3]. The connected theorem and the entropy and collision techniques are prior work [4–6]. We make no claim about the Brown–Erey conjecture for \(k\ge5\), nonintegral values of the chromatic polynomial, an independent equality classification, or a new enumeration of small critical graphs.

## References

[1] J. Brown and A. Erey, *New bounds for chromatic polynomials and chromatic roots*, Discrete Mathematics 338 (2015), 1938–1946, [doi:10.1016/j.disc.2015.04.021](https://doi.org/10.1016/j.disc.2015.04.021); [author preprint, Conjecture 3.2, p. 13](https://arxiv.org/pdf/1611.09545v1).

[2] J. Engbers, A. Erey, J. Fox and X. He, *Tomescu's graph coloring conjecture for \(\ell\)-connected graphs*, [arXiv:1912.03236v1, Theorem 1.2, p. 2](https://arxiv.org/pdf/1912.03236v1). The theorem gives the \(q=k\) case.

[3] Y. Yang, *Some results on the maximal chromatic polynomials of 2-connected \(k\)-chromatic graphs*, [arXiv:2310.16382v1, Conjecture 1.3 and Theorems 2.8, 3.12](https://arxiv.org/pdf/2310.16382v1).

[4] F. Knox and B. Mohar, *Maximum number of colourings: 4-chromatic graphs*, Journal of Combinatorial Theory, Series B (2020), [doi:10.1016/j.jctb.2020.01.002](https://doi.org/10.1016/j.jctb.2020.01.002); [author preprint, Theorem 1.2](https://arxiv.org/pdf/1708.01781v1). The published abstract explicitly states the connected bound for graphs with chromatic number at least four.

[5] S. Sun, Y. Wang and J. Zeng, *A proof of Tomescu's generalized coloring conjecture*, [arXiv:2612.11866v1, Theorem 1.3 and Sections 2–4](https://arxiv.org/pdf/2612.11866v1), 2026. Theorem 1.3 concerns connected graphs; the proof for the previously outstanding \(q>k\ge6\) range uses nonedge identification and the entropy method.

[6] J. Fox, X. He and F. Manners, *A proof of Tomescu's graph coloring conjecture*, Journal of Combinatorial Theory, Series B (2019), [arXiv:1712.06067v3, Sections 2 and 5](https://arxiv.org/pdf/1712.06067v3). The cited final preprint contains the Overprediction Lemma and the selected-neighbour technique.

[7] P. Bradshaw, I. Choi, A. Kostochka and J. Xu, *A lower bound on the number of edges in DP-critical graphs*, Journal of Combinatorial Theory, Series B 179 (2026), 118–146, [doi:10.1016/j.jctb.2026.03.002](https://doi.org/10.1016/j.jctb.2026.03.002); [publisher text, Theorem 1.2](https://www.sciencedirect.com/science/article/abs/pii/S009589562600016X), stating the classical structural theorem of T. Gallai (1963) for ordinary colour-critical graphs.

[8] B. Farzad and M. Molloy, *On the edge-density of 4-critical graphs*, [author manuscript, Section 1.2, Theorem 1.4](https://www.cs.toronto.edu/~molloy/webpapers/gallai.pdf), another precise statement and discussion of Gallai's theorem.

[9] O. Lalonde, *On the quantum chromatic numbers of small graphs*, Electronic Journal of Combinatorics 32(1) (2025), #P1.18, [doi:10.37236/12506](https://doi.org/10.37236/12506); [published PDF, Section 3.1, pp. 8–11, Table 1](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v32i1p18/pdf). The enumeration of edge-critical graphs, and its agreement through order 13 with McKay's independent enumeration, is reported there. The paper is released under CC BY 4.0.

[10] B. D. McKay, [Combinatorial Data: Graphs, Edge-critical graphs](https://users.cecs.anu.edu.au/~bdm/data/graphs.html), catalogue hosted at the Australian National University, generated by O. Lalonde. The exact public data URLs are [order 6](https://users.cecs.anu.edu.au/~bdm/data/crit/crit_6_4.g6), [order 7](https://users.cecs.anu.edu.au/~bdm/data/crit/crit_7_4.g6), [order 8](https://users.cecs.anu.edu.au/~bdm/data/crit/crit_8_4.g6), [order 9](https://users.cecs.anu.edu.au/~bdm/data/crit/crit_9_4.g6), [order 10](https://users.cecs.anu.edu.au/~bdm/data/crit/crit_10_4.g6), [order 11](https://users.cecs.anu.edu.au/~bdm/data/crit/crit_11_4.g6), [order 12](https://users.cecs.anu.edu.au/~bdm/data/crit/crit_12_4.g6). These graph6 records are credited to Lalonde and McKay; the normalized data hashes are given in Section 5. The catalogue page links its data-format documentation.
