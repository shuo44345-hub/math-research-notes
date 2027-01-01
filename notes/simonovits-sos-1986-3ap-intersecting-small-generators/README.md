# Sharp 3AP-intersection bounds with sparse witnesses or small generators

*AI-assisted research note, 1 January 2027. Two independent internal mathematical and computational reviews; not external peer review.*

## Abstract

The Simonovits–Sós conjecture asks whether every family of subsets of \([n]\) whose pairwise intersections contain a nonconstant three-term arithmetic progression has size at most \(2^{n-3}\). We prove this sharp bound for two classes, with no restriction on the ambient \(n\): families having a member that contains at most two distinct such progressions, and families all of whose inclusion-minimal members have size at most five. We classify equality in these classes. The first proof is by complementary sections. For the second, every five-point set containing three or more progressions has one of only sixteen affine types, so an exact finite certificate on rationally aligned generators gives the required inequality for every ambient interval. The general conjecture remains unresolved here.

## 1. Statement and scope

For a finite set \(S\) of real numbers, write \(\mathcal P(S)\) for its collection of nonconstant three-term arithmetic progressions, regarded as three-element sets. Thus \(a<b<c\) form such a progression if \(a+c=2b\). A family \(\mathcal F\subseteq 2^{[n]}\) is **3AP-intersecting** if \(\mathcal P(F\cap F')\ne\varnothing\) for all \(F,F'\in\mathcal F\), including \(F=F'\). Put \(\mu(\mathcal F)=|\mathcal F|/2^n\).

The conjecture of Simonovits and Sós, recorded in Chung–Graham–Frankl–Shearer [1, Conjecture 4, p. 36] and restated in [3, Conjecture 1.2], is that \(\mu(\mathcal F)\le 1/8\) for every such family on \([n]\), \(n\ge3\). Families consisting of all supersets of a fixed 3AP attain this value.

**Theorem 1.** The conjectured bound holds if either of the following conditions is satisfied:

1. Some \(A\in\mathcal F\) contains at most two distinct nonconstant 3APs.
2. Every inclusion-minimal member of \(\mathcal F\) has size at most five.

In either class, equality holds only for one of the following families:

- all subsets containing a fixed 3AP;
- all subsets containing a fixed two-element set \(C\) and at least two of three distinct points \(u,v,w\in[n]\setminus C\), where each of \(C\cup\{u\}\), \(C\cup\{v\}\), \(C\cup\{w\}\) is a 3AP.

Both displayed families are 3AP-intersecting and have density \(1/8\) whenever their specified points exist.

The second equality type need not have a common 3AP. For example, on \([7]\), take \(C=\{3,5\}\) and completions \(1,4,7\). This gives a nonkernel equality example on \([7]\) and on every larger interval.

The upward closure \(\mathcal F^\uparrow=\{B\subseteq[n]:F\subseteq B\text{ for some }F\in\mathcal F\}\) remains 3AP-intersecting. Its inclusion-minimal members are precisely those of \(\mathcal F\), and a witness \(A\in\mathcal F\) remains present. It therefore suffices to prove the bounds for upward families. Equality for the original family then forces it to equal its upward closure. We assume the family is nonempty, since the empty family is immediate.

The result is structural, not a bound on the size of the ambient interval. It does not establish any new unrestricted bound below the existing one of Keevash [2]. The latter gives \(\mu(\mathcal F)\le 1/2-c\) for an absolute \(c>0\), using bounded pair-codegrees. Gillott [4] treats related longer progressions, and the later work [3] obtains exponential decay in the length of the progression; its constant is not sufficient for the sharp three-term question. The consecutive-block theorem of [1, Theorem 5] and its partition theorem address other restrictions. Our two hypotheses concern the members or generators of the family rather than the permitted common differences. They are also distinct from the problem of requiring the intersection itself to be an arithmetic progression.

## 2. Complementary sections at a sparse witness

Suppose \(A\in\mathcal F\) contains at most two 3APs. Because \(A\) must intersect itself in a 3AP, it contains at least one. If it contains just \(E\), then for every \(F\in\mathcal F\) the set \(A\cap F\) contains \(E\). Thus the family lies in the kernel family of \(E\). The bound and equality assertion follow.

Suppose now that \(\mathcal P(A)=\{E_1,E_2\}\), with \(E_1\ne E_2\). Write \(O=[n]\setminus A\). For \(X\subseteq O\), define the section
\[
 \mathcal F_X=\{D\subseteq A:D\cup X\in\mathcal F\}.
\]
Every trace \(D\in\mathcal F_X\) contains \(E_1\) or \(E_2\), by intersecting \(D\cup X\) with the witness \(A\). Since the family is upward, \(A\in\mathcal F_X\) for every \(X\). Also for any \(D\in\mathcal F_X\) and \(D'\in\mathcal F_{O\setminus X}\), their intersection contains \(E_1\) or \(E_2\): there is no overlap on the outside.

Partition the subsets of \(A\) containing a progression into three types: containing \(E_1\) only, containing \(E_2\) only, or containing both. With the uniform measure on \(2^A\), their measures are
\[
 p-b,\quad p-b,\quad b,\qquad
 p=2^{-3},\quad b=2^{-|E_1\cup E_2|}.
\]
In particular \(b<p\). Across the two complementary sections, an exclusive type \(1\) cannot coexist with exclusive type \(2\), in either order. If a section contains both exclusive types, its opposite contains only the both-type traces; the combined measure is at most \((2p-b)+b=2p\). If neither contains both exclusive types, then either both have the same exclusive type available, giving combined measure at most \(2p\), or one has none, giving at most \(p+b<2p\) (and opposite exclusive types cannot occur). Hence for every \(X\),
\[
  \frac{|\mathcal F_X|+|\mathcal F_{O\setminus X}|}{2^{|A|}}\le 2p.
\]
Averaging over the uniform \(X\subseteq O\) proves \(\mu(\mathcal F)\le p\).

### Equality

Assume the measure is \(p\). The preceding section bound must attain equality for every complementary pair. Thus in each pair, either both sections include exactly all traces containing the same \(E_i\), or one includes all traces containing at least one of \(E_1,E_2\) and the opposite includes exactly all traces containing both. This follows from saturation of the three type capacities in the proof. In particular, every section includes all both-type traces.

For \(i=1,2\), put
\[
 \mathcal G_i=\{X\subseteq O:E_i\cup X\in\mathcal F\}.
\]
These are upward families, and the equality cases for paired sections show
\[
 X\in\mathcal G_1 \ \Longleftrightarrow\ O\setminus X\notin\mathcal G_2,
 \qquad
 X\in\mathcal G_2 \ \Longleftrightarrow\ O\setminus X\notin\mathcal G_1.
 \tag{1}
\]
The full family is determined by \(\mathcal G_1,\mathcal G_2\): the both-type traces are always included, and the \(i\)-only traces are included precisely when \(X\in\mathcal G_i\).

If either \(\mathcal G_i\) is empty or all of \(2^O\), (1) forces a kernel family. Otherwise both are nonempty proper upward families. Take any inclusion-minimal \(X\in\mathcal G_1\); necessarily \(X\ne\varnothing\). For each \(x\in X\), the set \(X\setminus\{x\}\) does not belong to \(\mathcal G_1\), so (1) gives \(O\setminus(X\setminus\{x\})\in\mathcal G_2\). The two corresponding members of \(\mathcal F\) have intersection
\[
 (E_1\cup X)\cap
 \bigl(E_2\cup(O\setminus(X\setminus\{x\}))\bigr)
    =(E_1\cap E_2)\cup\{x\}.
\]
This must contain a 3AP. Consequently \(|E_1\cap E_2|=2\), and every \(x\) in every minimal \(X\in\mathcal G_1\) completes that common pair \(C=E_1\cap E_2\) to a 3AP.

For real \(a<b\), the two-element set \(\{a,b\}\) has at most three possible completion points: \(2a-b\), \((a+b)/2\), \(2b-a\). Two are already in \(A\), namely the remaining points \(u\in E_1\setminus C\) and \(v\in E_2\setminus C\). At most one completion \(w\) can lie in \(O\), and the existence of a nonempty minimal \(X\) proves that this \(w\) exists. Every minimal \(X\in\mathcal G_1\) is therefore \(\{w\}\), so \(\mathcal G_1\) is the family of all sets containing \(w\), and (1) shows that \(\mathcal G_2\) is the same. This gives exactly the second family of Theorem 1.

Conversely, two sets each containing \(C\) and at least two of \(\{u,v,w\}\) share at least one completion as well as \(C\). The probability of containing \(C\) is \(1/4\), and independently the probability of containing at least two of three other points is \(1/2\). Hence the density is \(1/8\), as asserted.

## 3. Reduction for generators of size at most five

We now assume all minimal members have size at most five. If any member contains at most two progressions, Section 2 applies, so we may assume every member contains at least three distinct progressions.

A set of at most four real points contains at most two distinct 3APs. For four ordered points \(a<b<c<d\), the triples \(abc\) and \(abd\) cannot both be progressions, nor can \(acd\) and \(bcd\). This exhausts the four possible triples. The statement for fewer points is immediate.

It follows that all inclusion-minimal members are five-point sets containing at least three 3APs.

### 3.1 Sixteen affine templates

Write the five ordered points as \(x_0<x_1<x_2<x_3<x_4\), with gaps \(g_\ell=x_{\ell+1}-x_\ell>0\) for \(0\le \ell<4\). A chosen triple of indices \(i<j<k\) is a progression exactly when
\[
 x_i-2x_j+x_k=0,\qquad
 -\sum_{\ell=i}^{j-1}g_\ell+\sum_{\ell=j}^{k-1}g_\ell=0.
 \tag{2}
\]

Any three different equations from actual progressions in a five-point set are linearly independent. In the \(x\)-coordinates two distinct rows have different supports and cannot be proportional. Thus a dependence of three would use all three with nonzero coefficients. Every point in their support union would have to occur in at least two rows, since a point occurring once has a nonzero coordinate in the alleged dependence. There are nine incidences in total; the support union would have at most four points. It would then contain three distinct 3APs, contradicting the preceding four-point observation. Since all rows annihilate translations, passing to the gap coordinates in (2) preserves their rank.

There are only \(\binom{10}{3}=120\) choices of three index triples. For each rank-three choice in the four gap coordinates, its kernel is a line spanned by the signed three-by-three cofactors, i.e., if \(R\) is the three-by-four row matrix then
\[
 v_\ell=(-1)^\ell\det R_{\widehat\ell},\qquad 0\le\ell<4.
 \tag{3}
\]
A positive gap solution requires all cofactors to have one strict sign after a possible common sign change. Divide by the greatest common divisor to make the positive integer gaps primitive, and take their cumulative sums starting at zero. If the rank is less than three, all these cofactors vanish and the choice contributes nothing.

This finite calculation gives exactly sixteen ordered templates, listed in Table 1. Every five-point set with at least three progressions is an increasing affine image of one of them. Conversely, the templates come from positive kernels of genuine equations and therefore have the required progressions. The accompanying certificate enumerates all 120 row choices by (3), without bounding point magnitudes or enumerating ambient intervals.

### 3.2 Aligning all other generators to one chosen generator

Choose one minimal member \(A\), normalize it by an increasing affine map to a template, and view the other generators on the same normalized finite ground set of rational points. Every other generator \(B\) contains a 3AP \(U\) of \(A\), since \(A\cap B\) contains one.

For every template \(T\), every \(U=\{u_0<u_1<u_2\}\in\mathcal P(A)\), and every \(V=\{v_0<v_1<v_2\}\in\mathcal P(T)\), make the five-point candidate
\[
   \left\{u_0+\frac{u_1-u_0}{v_1-v_0}(t-v_0):t\in T\right\}.
 \tag{4}
\]
The factor is positive and rational, and it sends \(V\) to \(U\). The set \(\mathcal C_A\) of distinct candidates includes \(A\), and contains every possible normalized generator compatible with \(A\): select its template and the inverse image of a common progression to obtain (4).

Use the finite compatibility graph on \(\mathcal C_A\), joining two distinct candidates if they share a 3AP. Equivalently their two sets of 3APs have nonempty intersection. Every candidate is compatible with \(A\); all actual generators form a clique containing \(A\). It extends to a maximal clique, also containing \(A\).

It is harmless that the rational candidate universe may have points not in the normalized interval. Take the union of the original normalized ground set and all candidate points, with independently uniform inclusion of each point. An event defined by the original generators has unchanged probability after freely adding extra coordinates. The event defined by a maximal clique containing those generators includes it, and its measure depends only on the union of the candidate generators. Thus an upper bound for the maximal-clique up-closures proves the same upper bound for every original interval and every family in this case.

### 3.3 Exact finite certificate

For Table 1, the candidates are distinct sets, including \(A\). A maximal clique is called a *star clique* here if all its generators have a common 3AP. Its up-closure is contained in the corresponding kernel family and has measure at most \(1/8\). For the other maximal cliques we compute the exact up-closure measure.

For a clique of generators \(B_1,\ldots,B_s\), all of size five, inclusion-exclusion gives
\[
 \Pr(\exists i:B_i\subseteq Z)
 =\sum_{\varnothing\ne I\subseteq[s]}(-1)^{|I|+1}
       2^{-|\bigcup_{i\in I}B_i|},
 \tag{5}
\]
where \(Z\) is a uniformly random subset of the finite ground set. The checker implements (5) by grouping equal unions and accumulating their signed integer coefficients. As an independent arithmetic recurrence in the same checker, conditioning on whether a chosen point belongs to \(Z\) gives the average of the probabilities for the reduced generator collections, with empty event of probability zero and a collection containing the empty generator of probability one. Both recurrences use exact rational arithmetic.

The graph enumeration uses the standard recursive maximal-clique search with a current clique \(R\), remaining possible vertices \(P\), and already examined adjacent vertices \(X\). When \(P=X=\varnothing\), the current clique is maximal. Otherwise choose a pivot \(u\in P\cup X\). Any maximal extension which avoids previously examined vertices contains some \(v\in P\setminus N(u)\); it cannot consist exclusively of neighbors of \(u\) while omitting \(u\), because then \(u\) could be added. Branch on such \(v\), restricting both \(P\) and \(X\) to its neighbors, and then move \(v\) from \(P\) to \(X\). This partitions maximal extensions without omission or duplication. We start at \(R=\{A\}\), \(P=N(A)\), \(X=\varnothing\). All candidates are adjacent to \(A\) except \(A\) itself, so this covers precisely the desired maximal cliques.

The full reproducible calculation is summarized below.

Table 1: normalized template, number of candidates (including \(A\)), number of maximal cliques, and number of star cliques.

| Template | Candidates | Maximal cliques | Star cliques |
|---|---:|---:|---:|
| 0,1,2,3,4 | 163 | 81 | 4 |
| 0,1,2,3,5 | 131 | 34 | 3 |
| 0,1,2,3,6 | 140 | 44 | 3 |
| 0,1,2,4,6 | 131 | 38 | 3 |
| 0,1,2,4,7 | 139 | 31 | 3 |
| 0,1,2,4,8 | 130 | 24 | 3 |
| 0,2,3,4,5 | 131 | 34 | 3 |
| 0,2,3,4,6 | 171 | 97 | 4 |
| 0,2,3,4,8 | 130 | 28 | 3 |
| 0,2,4,5,6 | 131 | 38 | 3 |
| 0,2,4,5,8 | 139 | 32 | 3 |
| 0,3,4,5,6 | 140 | 44 | 3 |
| 0,3,4,6,8 | 139 | 32 | 3 |
| 0,3,5,6,7 | 139 | 31 | 3 |
| 0,4,5,6,8 | 130 | 28 | 3 |
| 0,4,6,7,8 | 130 | 24 | 3 |
| Total | | 640 | 50 |

For every row, the largest exact measure of an up-closure of a nonstar maximal clique is \(511/4096<1/8\). There are 590 such cliques in total. The checker also verifies the template list, counts, and the equality of the two exact probability calculations.

For any original family having all minimal members of size at most five and with no sparse witness, the preceding reduction embeds its generator clique into a maximal clique. If this clique is a nonstar, (5) and Table 1 give the stronger bound \(511/4096\). If it is a star, the family is contained in a kernel family and has measure at most \(1/8\), with equality only if it is that full kernel family. (In the AP-rich case such equality in fact contradicts the absence of a sparse witness.) Combining with Section 2 proves all the claims of Theorem 1.

The maximal-clique calculation is an exact finite certificate after the arithmetic reduction. It is not a test of the conjecture for finitely many \(n\): (2)–(4) exhaust all magnitudes and locations of possible AP-rich five-point generators, and the measure argument is valid for every \(n\).

## 4. Reproduction and boundaries

The accompanying Python 3 program uses only the standard library. Run it directly to regenerate the output log. The finite part of the proof is fully specified by the equations (2)–(5), graph construction and exhaustive recursion. It has been checked independently using exact affine-template generation, maximal-clique search and separately implemented probability evaluation. The complementary-section proof and equality classification are analytic.

Only the two structural classes in Theorem 1 are resolved here. General families may have arbitrarily large minimal generators and every member may contain many progressions. Neither the full Simonovits–Sós conjecture nor any assertion of general sharp nonkernel extremality follows from this note. The earlier partition and entropy arguments and the recent concentration results are not reproduced as new claims.

## References

[1] F. R. K. Chung, R. L. Graham, P. Frankl and J. B. Shearer, Some intersection theorems for ordered sets and graphs, *Journal of Combinatorial Theory, Series A* 43 (1986), 23--37. DOI: 10.1016/0097-3165(86)90019-1. Author copy: https://mathweb.ucsd.edu/~ronspubs/86_03_intersection.pdf. Conjecture 4, p. 36, attributed to Simonovits and Sós; Theorems 1 and 5.

[2] P. Keevash, A non-trivial bound for 3AP-intersecting families, arXiv:2609.18870v1 (2026), Theorem 1.1 and Corollary 1.2. https://arxiv.org/abs/2609.18870v1.

[3] A. Kupavskii, F. Noskov, G. Sokolov and N. Terekhov, Families that intersect in an arithmetic progression, arXiv:2610.26243v1 (2026), Conjecture 1.2 and Theorem 1.3. https://arxiv.org/abs/2610.26243v1.

[4] B. Gillott, A generalisation of the concentration-of-measure phenomenon with applications to intersection problems, arXiv:2606.30351v1 (2026), Theorems 2.1 and 3.3, Section 4. https://arxiv.org/abs/2606.30351v1.
