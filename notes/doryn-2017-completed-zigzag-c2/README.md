---
title: "The completed zigzag c2 invariant over the fields of two and three elements"
date: "2 January 2027"
---

**Abstract.** In Conjecture 25 of Doryn's 2017 paper on 4-regular Feynman graphs, the affine graph-hypersurface count for the completed $h$-loop zigzag is predicted to have $c_2$ invariant $-h(h+2)$ modulo every finite-field cardinality. We prove this arithmetic assertion for $q=2$ and $q=3$ and every $h\geq 3$. A boundary-forest transfer with projective finite-field states gives an exact finite certificate, extended to all sizes by Cayley--Hamilton over $\mathbb Z/q^3\mathbb Z$. For $q=2$ we also derive a closed formula for the entire number of nonzeros of the graph polynomial. We do not settle the other field sizes or semilinear reducibility.

# 1. The precise claim

Let $\Gamma_n=C_n(1,2)$, $n\geq5$, on vertices $0,1,\dots,n-1$ modulo $n$, with edges between vertices differing by $1$ or $2$ modulo $n$ up to sign. Each edge is counted once. There are $2n$ edges, and the completed graph has cycle rank $n+1$. Its decompletion is the usual zigzag with $h=n-2$ loops.

For a connected graph $G$, write

$$
\Psi_G(\alpha)=\sum_{T\text{ spanning tree of }G}\prod_{e\notin T}\alpha_e,
\qquad Z_G(q)=\#\{\alpha\in\mathbb F_q^{E(G)}:\Psi_G(\alpha)=0\}.
$$

These are the complementary spanning-tree polynomial and its **affine** zero count. In particular zero edge coordinates are included. Doryn [1, (1)--(2)] uses the invariant $c_2(G)_q=Z_G(q)/q^2\bmod q$; the integer division is well defined for the graphs at issue here (and the congruence proved below itself gives the needed divisibility).

**Theorem 1.** For every $n\geq5$ and $q\in\{2,3\}$,

$$
Z_{\Gamma_n}(q)\equiv -q^2n(n-2)\pmod{q^3}.
\tag{1}
$$

Equivalently, for every $h\geq3$,

$$
c_2(\widehat{ZZ}_h)_q\equiv-h(h+2)\pmod q
\qquad(q=2,3).
$$

Doryn's original Conjecture 25 [1, preprint p. 22, (102)] also asks for semilinear reducibility, separately defined in [1, Definitions 20 and 22], and for the arithmetic equality at every prime power. Proposition 26 there treats $h\leq8$. Theorem 1 extends the arithmetic equality at these two fields to all loop counts. Neither semilinear reducibility in Doryn's sense nor any other field size follows from this note.

The full completed graph should not be confused with its decompletion. In particular Yeats [2, Proposition 3.1] proves the different formula $-1$ for the decompleted zigzag at every prime, and develops finite recurrences for other decompleted circulants. Chorney and Yeats [3] develop fixed-prime finite procedures for recursive graph families using spanning forest polynomials, including decompleted graphs. We credit those earlier methods: the present assertion is a specific exact evaluation for the completed graph, not a new general assertion that finite computations can be made for recursive families. The completion theorem of Panzer and Yeats [4] concerns invariance of the usual decompleted values under the choice of removed vertex, not the zero count of the polynomial of the entire completed graph used here.

# 2. An exact boundary-forest transfer

Let $H_m$ be the square of the ordinary $m$-vertex path, on $0,\dots,m-1$, with edges of ordinary absolute difference $1$ or $2$. For $m\geq4$ use the ordered boundary

$$
B_m=(0,1,m-2,m-1).
$$

The initial graph $H_4$ has the five edges $01,02,12,13,23$. The first two boundary vertices are maintained until closure. In the extension from $H_m$ to $H_{m+1}$, append a new vertex $m$, insert edges $\{m-1,m\}$ and $\{m-2,m\}$, and forget boundary vertex $m-2$. This yields the ordered boundary $B_{m+1}$. Finally, for $n\geq5$, adding the three wrap edges $\{0,n-1\}$, $\{0,n-2\}$ and $\{1,n-1\}$ produces $\Gamma_n$. These are all distinct from one another and from the edges of $H_n$, even when $n=5$. No forgotten vertex ever acquires another edge.

A partition of a boundary of size $k$ is represented by a restricted-growth word: for example $0012$ for blocks $\{0,1\},\{2\},\{3\}$. The first new block label is always the smallest nonnegative integer not yet used. Write $\mathcal P_k$ for the lexicographically ordered collection of these partitions. Its size is $15$ for $k=4$ and $52$ for $k=5$. The notation $\operatorname{can}$ means to rename block labels in order of first appearance.

For a fixed assignment of all edge variables processed so far, an intermediate vector $v\in\mathbb F_q^{\mathcal P_k}$ records forest weights. Its coordinate $v_P$ is the sum of the products of $\alpha_e$ over processed edges **omitted** by forests having boundary partition $P$. Forests are spanning on the vertices inserted so far, include isolated vertices, and are allowed only if every component still meets the boundary. This last restriction loses no forest that can form a final spanning tree: a component that has ceased to meet the boundary has no unprocessed edge incident with it.

Here are the three exact linear operations on this vector.

* Adding an isolated vertex appends a new singleton to each partition.
* When inserting edge $ij$ of value $x$, omission sends a coordinate's weight to the same partition multiplied by $x$; inclusion sends its weight to the partition obtained by merging the blocks of $i,j$, with multiplier $1$, only if those blocks are distinct. Inclusion within one block would create a cycle and is forbidden.
* Forgetting a boundary vertex drops any partition in which that vertex is a singleton block, and otherwise deletes the vertex from the word and canonicalizes the word. We add contributions that arrive at the same word.

The restriction in the last rule checks whether the boundary intersection of a whole component would disappear, not whether the forgotten vertex was isolated in the graph.

**Lemma 2.** For each fixed edge assignment, the vector produced by these rules records exactly the stated weighted forest sum. The final coordinate for partition $0000$, after inserting the three wrap edges, is precisely $\Psi_{\Gamma_n}(\alpha)$.

**Proof.** Initially the vector on an edgeless boundary is supported on the discrete partition with weight $1$, representing its empty spanning forest. At an insertion the forest either omits or includes the inserted edge; the two options exhaust all forests because inclusion merges distinct components precisely when it does not create a cycle. At the insertion of an isolated vertex the component is exactly a new singleton. At forgetting, no future edge can join a disappearing component to another component, so no forest with such a component can complete to a spanning tree. The rules thus hold by induction. At closure every forest remains acyclic, and every component meets the boundary. The condition $0000$ says that the entire forest has one component, or equivalently is a spanning tree. Each final weight uses exactly the omitted edges, so the stated coordinate is the graph polynomial. $\square$

# 3. Projective states and recurrence

Every operation in Lemma 2 is linear over $\mathbb F_q$, including the function that extracts the final coordinate. Consequently to decide whether the final value is zero we can replace any nonzero vector by a nonzero scalar multiple. We store the normalized representative $N(v)$ of a state by dividing all coordinates by the first nonzero entry in lexicographic order. Store the zero vector as a separate state. Normalization is compatible with every following operation and preserves every zero test: if $v'=cv$ with $c\ne0$, then $Lv'=cLv$ for a linear map $L$.

For each field $q$ the initial distribution $v_4$ counts, as ordinary integers, the normalized vectors obtained from all $q^5$ assignments on the five edges of $H_4$. The notation $v_4$ here is a distribution on states, distinct from the individual field-valued forest vectors used above. For each normalized state and each of the $q^2$ pairs of edge values in the extension, the linear operations of Section 2 followed by normalization give a uniquely determined next state. Starting with the initial states, enumerate new states by applying all these pairs until no new state is obtained. There are finitely many possible states because they are normalized vectors in $\mathbb F_q^{15}$. This defines the full closed reachable set, not just a set of states observed up to some vertex count.

Order the reachable states in any fixed order, and write $D$ for their number. The state-count matrix $A$ has entries

$$
A_{yx}=\#\{(a,b)\in\mathbb F_q^2: \text{extension from state }x\text{ leads to }y\}.
$$

Every column sum is $q^2$. Also define an integer closure weight $w_x$ to be the number, from $0$ to $q^3$, of assignments of the three wrap edges for which the final forest coordinate from state $x$ is zero. Each assignment of the completed graph arises uniquely from an assignment on the open path square and an assignment of the three wrap variables. Normalization discards a scalar but no assignments, since multiplicities are accumulated in $A$ and $v_4$.

**Lemma 3.** For $n\geq5$,

$$
Z_{\Gamma_n}(q)=w^{\mathsf T}A^{n-4}v_4.
\tag{2}
$$

**Proof.** The distribution for $H_n$ is $A^{n-4}v_4$, since each successive insertion has two freely chosen field values. The closure count of Lemma 2 is determined by the normalized state and the three remaining edge values. Summing the closure weights with these integer multiplicities proves (2). $\square$

In particular (2) holds in the ring $R=\mathbb Z/q^3\mathbb Z$, and the distribution can be updated in that ring to avoid large integers. The graph polynomial operations themselves, in contrast, are taken over $\mathbb F_q$.

**Lemma 4 (finite certificate for an infinite periodic conclusion).** Suppose the sequence $z_n=w^{\mathsf T}A^{n-4}v_4$ in $R$, with a $D\times D$ matrix $A$, satisfies

$$
z_{n+q}=z_n\quad(5\leq n\leq D+4).
\tag{3}
$$

Then it satisfies this equality for every $n\geq5$.

**Proof.** In $R$, the differences are

$$
d_n=z_{n+q}-z_n=w^{\mathsf T}A^{n-4}(A^q-I_D)v_4.
$$

Cayley--Hamilton for matrices over a commutative ring gives a monic degree-$D$ annihilating polynomial for $A$. It applies here also because the integer matrix satisfies its characteristic polynomial, and we may reduce that identity in $R$. Thus $d_{n+D}$ is a linear combination of $d_n,\dots,d_{n+D-1}$ for every $n\geq5$. The $D$ consecutive zero differences in (3) force all subsequent differences to be zero by induction. $\square$

The verification below constructs the actual matrix rather than guessing a recurrence. Since $-q^2n(n-2)$ is periodic modulo $q^3$ with period $q$, checking all values from $n=5$ through $D+q+4$ proves (1) for all sizes. For the two fields, the exact counts of states and transitions are:

| $q$ | Initial states | Closed reachable states $D$ | Labelled transitions | Distinct ordered transitions | Last $n$ checked |
|---|---:|---:|---:|---:|---:|
| 2 | 14 | 31 | 124 | 109 | 37 |
| 3 | 109 | 1745 | 15705 | 14977 | 1752 |

"Distinct" counts a pair of states once irrespective of how many of the $q^2$ labels give that transition. These counts are useful independent checks of the enumeration, not assumptions about its completeness. The enumeration applies **all** labels at every newly discovered state and ends only upon closure.

The accompanying short standalone Python program implements these definitions directly with ordinary integer arithmetic. It constructs the ordered partitions by canonicalizing all words over a finite alphabet, initializes the distribution by all five-edge assignments, precomputes the linear transition maps on the partition basis, enumerates the reachable states, checks closure and all transition multiplicities, and obtains the closure weights from all three-edge assignments. It verifies the indicated ranges and (3) exactly in $R$.

For $q=2$ the first six residues of $Z_{\Gamma_n}(q)$ for $n=5,\dots,10$ are $4,0,4,0,4,0$. For $q=3$ they are $0,0,9,0,0,9$. In each case exactly $D$ consecutive zero differences are checked. These are the starting periodic words of $-q^2n(n-2)$ modulo $q^3$. Lemmas 3 and 4 therefore prove Theorem 1, without any assumption of eventual stabilization or extrapolation from a finite list of graph sizes. The deterministic certificate uses no numerical rank or floating-point calculation.

# 4. A closed binary formula

The following independent argument gives the whole zero count over $\mathbb F_2$ and does not rely on the finite-state certificate.

Label the perimeter edge $\{i,i+1\}$ by $x_i$ and the diagonal $\{i,i+2\}$ by $y_i$, using indices modulo $n$. The $n$ triangles through $i,i+1,i+2$, together with the perimeter cycle, are a basis of the binary cycle space. Indeed the $i$-th triangle has a unique diagonal $y_i$ and the perimeter contains none of the diagonals, so these $n+1$ cycles are independent; their number equals the cycle rank.

Let $S$ be the binary matrix having these cycles as rows, and let $D(\alpha)$ be the diagonal matrix of the $2n$ edge variables. The binary complementary spanning-tree polynomial is

$$
\Psi_{\Gamma_n}(\alpha)=\det\!\bigl(SD(\alpha)S^{\mathsf T}\bigr).
\tag{4}
$$

For completeness, Cauchy--Binet expands the right-hand side over sets $E'$ of $n+1$ edges, with coefficient the square of the corresponding square minor of $S$. The restriction of the cycle space to the coordinates in $E'$ is invertible exactly when there is no nonzero cycle supported in the complement. That complement has $n-1$ edges on $n$ vertices, so it is a spanning tree precisely when it is a forest. In the binary field an invertible minor has determinant $1$. The expansion consequently coincides with the definition of $\Psi_{\Gamma_n}$.

Write this Gram matrix in blocks, separating the perimeter cycle:

$$
\mathcal G=\begin{pmatrix}T&r\\r^{\mathsf T}&s\end{pmatrix},
\quad T_{ii}=d_i=y_i+x_i+x_{i+1},\quad
T_{i,i+1}=T_{i+1,i}=x_{i+1},
\quad r_i=x_i+x_{i+1},\quad s=\sum_i x_i.
\tag{5}
$$

Other off-diagonal entries of $T$ are zero except the cyclic adjacency indicated by the indices. For fixed $x$, the coordinates $d_i$ are independent and range over all binary vectors as $y$ varies.

## 4.1. Nonempty set of cuts

Call a zero among the cyclic perimeter edge values a cut. If there are $k\geq1$ cuts, $T$ splits into $k$ path blocks with positive lengths $\ell_1,\dots,\ell_k$ summing to $n$. In each block the off-diagonal entries along the path are $1$, and the diagonal entries are arbitrary binary values. For a non-singleton block, $r$ has value $1$ at its two endpoints and zero at the interior vertices; for a singleton block, its coordinate in $r$ is zero.

A singular path block has a nonzero kernel vector whose two endpoint coordinates are both nonzero: if an endpoint coordinate is zero, the tridiagonal equations with unit off-diagonal entries force successively every coordinate to be zero. Its two endpoints must then both equal $1$ over $\mathbb F_2$. In a singleton block the same orthogonality is immediate because $r$ is zero there. Hence every singular path block supplies a kernel vector orthogonal to $r$, and $\mathcal G$ is singular. If all path blocks are invertible, its determinant is nonzero precisely when the Schur complement of $T$ is $1$:

$$
s+r^{\mathsf T}T^{-1}r=1.
\tag{6}
$$

Denote the contribution of a path block of length $\ell$ to the second term of (6) by $\delta\in\{0,1\}$. The path tridiagonal matrix is symmetric. In characteristic two the off-diagonal terms in this scalar cancel in pairs. Thus for $\ell\geq2$, $\delta$ is the sum of the first and last diagonal entries of the inverse; it is zero for $\ell=1$.

For path diagonal entries $d_1,\dots,d_\ell$, the matrices

$$
M_a=\begin{pmatrix}a&1\\1&0\end{pmatrix},\qquad a\in\mathbb F_2
$$

encode the usual tridiagonal determinant recurrence. The upper-left entry of $M_{d_1}\cdots M_{d_\ell}$ is the path determinant; its two off-diagonal entries are the leading and trailing length-$\ell-1$ path determinants. This follows by induction from the recurrence $D_j=d_jD_{j-1}+D_{j-2}$ with $D_0=1$, $D_{-1}=0$ (or by expanding the tridiagonal determinant at an endpoint). When the path determinant is $1$, the diagonal entries of the inverse at the endpoints are the corresponding principal minors. The sum of the two off-diagonal entries of the product therefore equals $\delta$, including $\ell=1$ where those entries are both $1$.

Let $f_\ell$ be the number of diagonal assignments giving a nonsingular path. Let $g_\ell$ be their signed count with sign $(-1)^{\delta+\ell-1}$. These are integer counts. The group $\mathrm{GL}_2(\mathbb F_2)$ has six matrices. Identify a matrix with its four entries in row-major order, and order the six as $0110,0111,1001,1011,1101,1110$. In this order the following table lists the state indices (starting at zero) reached by right multiplication by $M_0,M_1$:

| State | $M_0$ | $M_1$ |
|---:|---:|---:|
| 0 | 2 | 3 |
| 1 | 3 | 2 |
| 2 | 0 | 5 |
| 3 | 1 | 4 |
| 4 | 5 | 0 |
| 5 | 4 | 1 |

The initial state is the identity, index $2$. After two letters the integer row of state counts is $(0,1,1,1,1,0)$. At length $\ell\geq2$ it has the form $(a,b,b,b,b,a)$ with $(a,b)\mapsto(2b,a+b)$ at the next letter. Therefore

$$
a-b=(-1)^{\ell-1},\qquad a+2b=2^{\ell-1}.
$$

The four states with upper-left entry $1$ have indices $2,3,4,5$; the off-diagonal sum is $0$ at indices $2,5$ and $1$ at $3,4$. It follows (also checking $\ell=1$ directly) that

$$
f_\ell=\frac{2^{\ell+1}+(-1)^\ell}{3},\qquad g_\ell=1.
\tag{7}
$$

With fixed cut positions, the number of nonzeros of $\Psi_{\Gamma_n}$ is thus

$$
\frac{1}{2}\left(\prod_{j=1}^k f_{\ell_j}-1\right).
\tag{8}
$$

Indeed $s=n-k=\sum_j(\ell_j-1)$ modulo two. The sign of the sum in (6) is the product of the signs used to define $g_{\ell_j}$, so half of the total count minus half the signed count gives the number with the sum equal to $1$. Every binary diagonal vector is counted once.

To sum the products in (8), distinguish one of the $k$ cuts. There are $n$ choices of its location and then one ordered composition of $n$ into $k$ positive path lengths for the remaining cuts. Each cut set has been counted $k$ times. Since the weight of a cut set is independent of the starting cut, with

$$
F(z)=\sum_{\ell\geq1}f_\ell z^\ell
=\frac{z+2z^2}{1-z-2z^2}
$$

the sum over all nonempty cut sets of the products in (8) is

$$
n[z^n]\sum_{k\geq1}\frac{F(z)^k}{k}
=n[z^n]\bigl(-\log(1-F(z))\bigr).
\tag{9}
$$

This is an identity of formal power series. Write $L_n=\lambda_1^n+\lambda_2^n$, where $\lambda_1+\lambda_2=2$, $\lambda_1\lambda_2=-4$. Then $L_0=2$, $L_1=2$, and $L_n=2L_{n-1}+4L_{n-2}$ for $n\geq2$. Because $1-F(z)=(1-2z-4z^2)/(1-z-2z^2)$, the coefficient in (9) equals $L_n-2^n-(-1)^n$. There are $2^n-1$ nonempty cut sets, so their total nonzero count is

$$
\frac{L_n-2^{n+1}-(-1)^n+1}{2}.
\tag{10}
$$

## 4.2. No cuts

If all $x_i=1$, then $r=0$ and $s=n\bmod2$. For even $n$, the block matrix is singular. For odd $n$ it is invertible exactly when $T$ is invertible. The cyclic tridiagonal equation for its kernel is the recurrence $u_{i+1}=d_i u_i+u_{i-1}$ with periodic values, so there is a nonzero kernel precisely when the product of the $M_{d_i}$ fixes a nonzero vector. This product can be taken in the reverse of the order used above; reversing the names of the freely assigned diagonal values does not change its count distribution. An invertible $2\times2$ binary matrix has a nonzero fixed vector exactly when its trace is zero (its characteristic polynomial is $t^2+\operatorname{tr}(M)t+1$). The two trace-one states in the displayed table are $1,5$. At length $n$ their total count is $a+b=(2^n-(-1)^n)/3$. Thus the no-cut contribution is $(2^n+1)/3$ for odd $n$ and zero for even $n$.

Combining with (10) proves the following exact formula.

**Theorem 5.** For every $n\geq5$, the number of assignments at which the binary graph polynomial is nonzero is

$$
2^{2n}-Z_{\Gamma_n}(2)=
\frac{L_n-2^{n+1}-(-1)^n+1}{2}
+
\begin{cases}
(2^n+1)/3,&n\text{ odd},\\
0,&n\text{ even}.
\end{cases}
\tag{11}
$$

The stated recurrence for $L_n$ proves by induction that $2^n\mid L_n$ for $n\geq0$. For $n\geq5$, (10) is therefore congruent to $0$ modulo $8$ if $n$ is even and $1$ modulo $8$ if $n$ is odd. The no-cut contribution for odd $n$ is congruent to $3$ modulo $8$ because $3$ is a unit modulo $8$. Hence the nonzero count is congruent to $4(n\bmod2)$ modulo $8$. Subtracting it from $2^{2n}$ leaves the same residue, proving (1) for $q=2$ independently.

The verifier also evaluates the packed binary matrix in (5) for every edge assignment at $n=5,6,7$ (21,504 assignments altogether), checking (11) against these exact direct counts. This supplements, rather than replaces, the derivation of (11).

# 5. Scope, reproducibility, and further work

For $q=2$ and $q=3$ Theorem 1 proves an arithmetic clause of Doryn's Conjecture 25 for the full unbounded zigzag family, including $h\geq9$ outside Proposition 26. The binary formula (11) provides a second proof in one field and an exact point count. The finite computation in Section 3 for the field of three elements is a proof of an infinite recurrence assertion via its full state closure and $D$ consecutive zero differences, not merely a verification of $h$ up to a cutoff.

The included program is entirely deterministic and needs only Python 3 standard-library facilities. Run the included file with `python3 verify.py`; its expected text output is in the accompanying verification log. Calculations use integers or elements of the two explicitly specified prime fields. The mathematical derivation uses no physical assumptions about Feynman integrals. No assertion is made for $q=2^r$ or $3^r$ when $r>1$, or for other prime powers. No statement about Doryn's semilinear reduction tree or the full Conjecture 25 is asserted.

The exact primary statement, earlier finite results and nearby recurrence methods have been taken into account. A limited search for a subsequent claim evaluating the *completed* family in the two stated fields did not identify such a claim; that is not a proof of absolute priority. This is a research note checked by internal independent mathematical and computational reviews, not a claim of peer review by a journal.

# References

[1] D. Doryn, *On c2 invariants of some 4-regular Feynman graphs*, Letters in Mathematical Physics 107 (2017), 1471--1490. DOI [10.1007/s11005-017-0950-2](https://doi.org/10.1007/s11005-017-0950-2). Preprint [arXiv:1610.00668v1](https://arxiv.org/abs/1610.00668v1), Conjecture 25 and Proposition 26, p. 22; Definitions 20 and 22, pp. 19--20.

[2] K. Yeats, *A few c2 invariants of circulant graphs*, Communications in Number Theory and Physics 10 (2016), 63--86. DOI [10.4310/CNTP.2016.v10.n1.a3](https://doi.org/10.4310/CNTP.2016.v10.n1.a3). [arXiv:1507.06974v2](https://arxiv.org/abs/1507.06974v2), Proposition 3.1, and later finite-recursion results.

[3] W. Chorney and K. Yeats, *c2 invariants of recursive families of graphs*, Annales de l'Institut Henri Poincaré D 6 (2019), 289--311. DOI [10.4171/AIHPD/72](https://doi.org/10.4171/AIHPD/72). [Publisher PDF](https://www.numdam.org/item/10.4171/aihpd/72.pdf).

[4] E. Panzer and K. Yeats, *Feynman symmetries of the Martin and c2 invariants of regular graphs*, Combinatorial Theory 5(1) (2025), article 10. DOI [10.5070/C65165021](https://doi.org/10.5070/C65165021). [arXiv:2304.05299v2](https://arxiv.org/abs/2304.05299v2).
