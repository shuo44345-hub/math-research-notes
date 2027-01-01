# A four-dimensional counterexample to Bölcskei's two-size cube-tiling conjecture

**Result.** There are two inequivalent unilateral, equitransitive tilings of $\mathbb R^4$ by axis-parallel cubes of side lengths $1$ and $2$. In fact they are inequivalent even under the homeomeric equivalence used in the original conjecture, which requires a tile-preserving homeomorphism conjugating the full Euclidean symmetry groups. One is the previously known common-lattice Pythagorean tiling; the other is constructed below using a ternary linear code. The latter has three translation orbits of tiles rather than two.

The construction gives a counterexample to the universal uniqueness statement in Attila Bölcskei's 2001 paper [1], and in particular to Conjecture 1 of Jakob Führer's 2022 paper [2]. It does not classify all equitransitive tilings in dimension four or higher, nor does it contradict the common-lattice theorem of [2].

## 1. The problem and the known results

We use closed axis-parallel cubes with pairwise disjoint interiors that cover $\mathbb R^d$. Two cubes of equal side length *share a full facet* when their intersection is a complete $(d-1)$-dimensional facet of both. Unilaterality forbids such a pair; it does not forbid partial facet contacts, edge contacts, or corner contacts. A tiling is equitransitive when its full Euclidean isometry group acts transitively on the tiles of each given size.

Bölcskei's original paper [1, p. 318] proposed uniqueness of equitransitive unilateral tilings in every dimension, using two cube sizes. The paper's equivalence is stronger than merely having the same tile incidence data: it requires a homeomorphism of the ambient space mapping tiles, faces, edges and vertices and conjugating the tilings' full symmetry groups. The planar result is stated as Theorem 2 (p. 319); Theorem 1 (p. 318) concerns dimension three.

Führer [2, Introduction, Conjecture 1] restated the question and proved Theorem 1 for lattice tilings, for every fixed positive pair of distinct side lengths in every dimension at least two. The lattice hypothesis used in the proof [2, §4, opening paragraph] is that the two families of cube centers are translates of a **common** full-rank lattice. Existence of the common-lattice Pythagorean tiling is old; [2, Remark 2] also credits Kolountzakis's earlier extended-cube construction [3, Theorem 8].

Our counterexample has a lattice of small centers and a lattice of large centers separately, in the sense of affine lattice translates, but the two lattices are *different*. The proof below identifies the full translation group and shows that no common lattice can represent both families. Thus we do not use the term "nonlattice" to deny the existence of any lattice of periods.

## 2. The ternary code

Let $\mathbb F_3=\mathbb Z/3\mathbb Z$ and define the linear code

\[
C=\{(u,v,u+v,u-v):u,v\in\mathbb F_3\}\subseteq\mathbb F_3^4.
\]

Here all code coordinates and operations are modulo $3$. The code has nine words. The four coordinate functionals on $\mathbb F_3^2$ have pairwise linearly independent coefficient vectors,

\[
(1,0),\quad(0,1),\quad(1,1),\quad(1,-1).
\]

Consequently the restriction of $C$ to any two distinct coordinates is a bijection onto $\mathbb F_3^2$. Each single-coordinate restriction takes each value on exactly three codewords.

Every nonzero $(u,v)\in\mathbb F_3^2$ is annihilated by exactly one of these four functionals: their kernels are the four distinct one-dimensional subspaces of $\mathbb F_3^2$, whose nonzero vectors partition the eight nonzero vectors of the plane. Thus every nonzero codeword has Hamming weight exactly three. By linearity any two distinct codewords have Hamming distance exactly three.

For $z\in\mathbb F_3^4$ write

\[
J(z)=\{c\in C:c_i\ne z_i \text{ for every }i=1,2,3,4\}.
\]

We claim that

\[
|J(z)|=\begin{cases}
0&\text{if } z\in C,\\
2&\text{if } z\notin C.
\end{cases}\tag{1}
\]

If $z\in C$, it shares at least one coordinate with every codeword, by the distance-three property.

For $z\notin C$, note that the radius-one Hamming balls about the nine codewords are disjoint by distance three. Each has $1+4\cdot2=9$ words and $9\cdot9=3^4$, so they partition $\mathbb F_3^4$. Hence there is exactly one codeword agreeing with $z$ on three coordinates, and no codeword agrees on all four. In inclusion-exclusion over the four events $c_i=z_i$, the sum of the single-event sizes is $4\cdot3$, the sum of the pair-event sizes is $\binom42\cdot1$, the sum of the triple-event sizes is exactly one, and the quadruple event is empty. Thus

\[
|J(z)|=9-4\cdot3+\binom42-1=2,
\]

which proves (1). This is only a small linear-code calculation, not an assumption about an unknown coding-theory result.

## 3. The new tiling

For $x\in\mathbb Z^4$, write $\bar x$ for coordinatewise reduction modulo three, and $\sigma(x)=x_1+x_2+x_3+x_4$. Let $\mathbf 1=(1,1,1,1)$.

Define two sets of integer lower corners:

\[
\begin{aligned}
S&=\{x\in\mathbb Z^4:\bar x\in C\},\\
A&=\{a\in\mathbb Z^4:\overline{a-\mathbf 1}\in C,\
                         \sigma(a)\equiv0\pmod2\}.
\end{aligned}
\]

Take the family

\[
\mathcal T=\{x+[0,1]^4:x\in S\}
\ \cup\
\{a+[0,2]^4:a\in A\}.\tag{2}
\]

All axes are common. Both families are nonempty: $0\in S$ and $\mathbf1\in A$.

### 3.1. Exact covering and packing

For an arbitrary $x\in\mathbb Z^4$, consider the unit cell $x+[0,1]^4$. A cube of side two with integer lower corner $a$ contains the open unit cell exactly when

\[
a\in x-\{0,1\}^4.\tag{3}
\]

Equivalently, in each coordinate, $a_i=x_i$ or $a_i=x_i-1$.

Temporarily ignore the sum-parity condition in the definition of $A$. Such a candidate lower corner $a$ has associated codeword $c=\overline{a-\mathbf 1}$. For each coordinate this residue is either $\bar x_i-1$ or $\bar x_i-2$, exactly the two residues different from $\bar x_i$. Conversely, every $c\in J(\bar x)$ determines a unique integer vector satisfying (3), by choosing in each coordinate the unique one of $x_i$ and $x_i-1$ giving $c_i$.

If $x\in S$, (1) therefore gives no large-cube candidate, and the unit cell is itself a small tile.

If $x\notin S$, (1) gives exactly two candidate lower corners. Their associated distinct codewords differ in exactly three coordinates. The two lower corners thus differ by $1$ or $-1$ in exactly those three coordinates and agree in the fourth. Their coordinate sums have opposite parity. Exactly one candidate satisfies the condition defining $A$.

It follows that each open integer unit cell belongs to exactly one tile in (2). Every closed integer unit cell is contained in the corresponding closed tile as well, so all boundary points are covered. If the interiors of two distinct tiles intersected, their open intersection would contain a point with no integer coordinate, in an open integer unit cell covered by both, which is impossible. The family is locally finite because its lower corners are integer points and the side lengths are at most two. This proves that (2) is a genuine tiling of the entire Euclidean space, not just a packing on a finite torus.

### 3.2. Unilaterality

Two distinct axis-parallel cubes of equal side length $r$ share a full facet if and only if their lower-corner difference is $\pm r e_i$ for some standard coordinate vector $e_i$.

A difference of lower corners in $S$ reduces to a codeword of $C$ modulo three, by linearity. None of the vectors $\pm e_i$ has this property: each reduces to a vector of Hamming weight one, whereas all nonzero codewords have weight three.

A difference of lower corners in $A$ likewise reduces to a codeword. None of the vectors $\pm2e_i$ reduces to a codeword, for the same reason.

Thus $\mathcal T$ is unilateral. In particular the proof checks full facets of the same size, not all positive-dimensional contacts.

### 3.3. Equitransitivity

Set

\[
L=\{t\in\mathbb Z^4:\bar t\in C,\ \sigma(t)\equiv0\pmod2\}.
\tag{4}
\]

This is an additive subgroup containing $6\mathbb Z^4$, so it is a full-rank lattice. We have

\[
A=\mathbf1+L,\qquad
S=L\ \dot\cup\ (3e_1+L).\tag{5}
\]

Indeed $\sigma(\mathbf1)=4$ is even, and the two cosets of $L$ in $S$ are distinguished by the parity of the coordinate sum; $3e_1\in S$ has odd coordinate sum.

Every translation by an element of $L$ preserves both families of tiles. By (5) these translations are transitive on the large tiles and on the two separate parity classes of small tiles.

To exchange the two small-tile classes, use the Euclidean isometry

\[
g(y_1,y_2,y_3,y_4)=(y_2,y_1,y_3,4-y_4).
\tag{6}
\]

For a cube with lower corner $b$ and side length $r$, its image has lower corner

\[
(b_2,b_1,b_3,4-b_4-r).
\tag{7}
\]

The signed permutation $(z_1,z_2,z_3,z_4)\mapsto(z_2,z_1,z_3,-z_4)$ preserves $C$, because it sends the codeword with parameters $(u,v)$ to the codeword with parameters $(v,u)$.

For $r=1$, formula (7) sends the fourth coordinate to $3-b_4$. Modulo three the lower corner therefore transforms by precisely this signed permutation, and its coordinate-sum parity changes, since $\sigma(b')-\sigma(b)=3-2b_4$ is odd. Thus $g$ preserves $S$ and interchanges the two small-tile classes in (5).

For $r=2$, the fourth coordinate becomes $2-b_4$. Subtracting $\mathbf1$ from the transformed lower corner gives fourth coordinate $1-b_4=-(b_4-1)$, so the code condition for $A$ is preserved. Its coordinate-sum parity is unchanged, since the difference is $2-2b_4$. Thus $g$ preserves $A$ as well.

The isometry $g$ and translations by $L$ are symmetries of the whole tiling. Together they act transitively on all small tiles and on all large tiles. This proves equitransitivity in the full Euclidean sense, without needing to identify the entire symmetry group.

## 4. A known comparison tiling and inequivalence

For completeness, the common-lattice Pythagorean comparison tiling at these particular side lengths can also be given by a short modular formula. Define

\[
\phi:\mathbb Z^4\longrightarrow \mathbb Z/17\mathbb Z,\qquad
\phi(x)=x_1+2x_2+4x_3+8x_4\pmod {17}.
\]

Let $K=\ker\phi$, and choose $S_0=\phi^{-1}(16)$ and $A_0=K$. The comparison tiling is

\[
\mathcal T_0=\{x+[0,1]^4:x\in S_0\}
\ \cup\
\{a+[0,2]^4:a\in A_0\}.\tag{8}
\]

The values of $\phi$ on $\{0,1\}^4$ are exactly $0,1,\ldots,15$, each once, by binary expansion. Hence every cell of residue $16$ is small and belongs to no large cube, while every other cell belongs to exactly one large cube. The same open-cell argument as in §3.1 proves tiling. Neither $\pm e_i$ nor $\pm2e_i$ lies in $K$, proving unilaterality. The two lower-corner sets are single cosets of $K$, a full-rank lattice containing $17\mathbb Z^4$, so translations alone are already transitive on each size. This is an instance of the old common-lattice construction covered by [2, Theorem 1], not a new result about lattice tilings.

In particular both (2) and (8) are unilateral, equitransitive tilings in the same dimension with precisely the same two lengths.

### 4.1. The full translation subgroups

The full translation group of $\mathcal T$ is exactly $L$. We have already proved that every element of $L$ is a period. Conversely, if a translation by $t\in\mathbb R^4$ preserves the tiling, it maps the small tile at the origin to a small tile, so $t\in S$ (in particular $t$ is an integer vector). It maps a large tile with even coordinate-sum lower corner to another large tile, forcing $\sigma(t)$ even. These conditions give $t\in L$.

Similarly, the full translation group of $\mathcal T_0$ is exactly $K$: all its elements are periods, and the translation of the large tile at the origin forces any period to have lower corner in $K$.

The translation action on all tiles thus has exactly three orbits for $\mathcal T$ (two small and one large, by (5)), whereas it has exactly two for $\mathcal T_0$ (one of each size). In particular these tilings are not congruent, as congruence conjugates translation groups. The distinct orbit counts also establish that (2) cannot have both families of centers as translates of any common lattice.

We next show a stronger statement that handles the original homeomeric equivalence in [1] even if the homeomorphism does not preserve metric tile sizes.

### 4.2. An intrinsic group invariant

Let $\Gamma$ be the full Euclidean symmetry group of any common-axis cube tiling with a full-rank lattice of translations. Each member of $\Gamma$ is an isometry $x\mapsto Rx+b$ with $R$ orthogonal. Its linear part necessarily permutes the signed coordinate directions, since it maps a cube to a congruent cube and maps its edge directions accordingly. Hence the set of possible linear parts is finite.

Define intrinsically

\[
\operatorname{FC}(\Gamma)=\{h\in\Gamma: h\text{ has a finite conjugacy class in }\Gamma\}.
\]

We claim that $\operatorname{FC}(\Gamma)$ is exactly the translation subgroup of $\Gamma$.

For a translation $\tau_v$ by $v$, conjugation by an affine isometry of linear part $R$ gives $\tau_{Rv}$. Since there are only finitely many possible $R$, its conjugacy class is finite.

Conversely, suppose $h(x)=Rx+b$ has $R\ne I$. Let $\Lambda$ be the full-rank lattice of translation periods contained in $\Gamma$. There is $\lambda\in\Lambda$ with $(I-R)\lambda\ne0$, because $\Lambda$ spans $\mathbb R^4$ (or $\mathbb R^d$ in general). For integer $k$,

\[
\tau_{k\lambda}h\tau_{-k\lambda}(x)
=Rx+b+k(I-R)\lambda.
\]

These conjugates are distinct as $k$ varies, giving an infinite conjugacy class. This proves the claim; no crystallographic classification theorem is needed.

Any group isomorphism induced by conjugation preserves the property of having a finite conjugacy class. In particular a homeomorphism $\psi$ of the ambient space conjugating the full Euclidean symmetry group of one tiling to that of another must map the respective translation subgroups onto one another. If $\psi$ also maps tiles bijectively to tiles, it therefore induces a bijection between their translation orbits: $\psi(h(T))=(\psi h\psi^{-1})(\psi(T))$ for every tile $T$ and symmetry $h$.

Apply this to (2) and (8), whose full translation groups have respectively three and two orbits on tiles. Such a bijection is impossible. This proves that the tilings are not homeomeric, even allowing an equivalence that might exchange their two tile-size classes.

### 4.3. A second, local invariant

There is also a separate way to distinguish the homeomeric types without using translation counts.

In $\mathcal T$, the small tiles with lower corners $0$ and $(1,0,1,1)$ both exist and intersect in a segment. The large tiles with lower corners $\mathbf1$ and $\mathbf1+(1,0,1,-2)$ both exist as well: $(1,0,1,-2)\in L$. They intersect in a three-dimensional rectangular patch within a facet, but do not share a full facet. Thus **each** of the two full symmetry orbits of tiles in $\mathcal T$ contains distinct tiles that intersect.

In $\mathcal T_0$, all distinct small tiles are disjoint, including their boundaries. Indeed if two distinct small lower corners differed by $v$ with $|v_i|\le1$ for all $i$, then $\phi(v)=0$ modulo $17$ and $|v_1+2v_2+4v_3+8v_4|\le15$. This forces the integer sum to be zero. Its largest nonzero coefficient in absolute weight would be strictly larger than the sum of all smaller weights, which is impossible. Thus no nonzero such $v$ belongs to $K$.

Consequently $\mathcal T_0$ has a full symmetry orbit whose distinct tiles never intersect. A tile-bijective homeomorphism conjugating the full symmetry groups must preserve the full symmetry-orbit structure and the property that two tiles intersect. The tiling $\mathcal T$ has no such disjoint orbit, even if the orbit labels are exchanged. This again rules out homeomeric equivalence. This argument is consistent with the general small-cube separation property for the common-lattice tilings in [2, Lemma 3].

## 5. Finite regression and scope

The algebraic proof in §§2–4 covers all integer lower corners and therefore the whole of $\mathbb R^4$. A small independent arithmetic regression is included as `verify.py`, with recorded output in `verification.txt`. The checker uses only the Python standard library. It verifies the nine codewords, the coordinate-restriction properties and distances, the perfect radius-one partition, the exact cover of all $6^4=1296$ unit cells modulo six, the absence of full same-size facet contacts, preservation under the explicit symmetry, and the three translation orbits. The volume count on the period-six torus is

\[
144\cdot1^4+72\cdot2^4=1296.
\]

Each of the 144 small cells has no candidate large anchor even before parity selection; each of the other 1152 cells has two candidates and exactly one selected anchor. The test also checks the comparison construction via its 17 residues and the local touching witnesses. The code is a reproducible regression supporting the proof, not a substitute for it or a finite search extrapolation.

The conclusion is that the universal equitransitive uniqueness conjecture is false, already for the two lengths $1$ and $2$ in dimension four. Uniform scaling gives the same counterexample for lengths $r$ and $2r$ with $r>0$. We make no assertion about every other size ratio or dimension, about uniqueness within some additional class of tilings, or about all tilings allowing different cube-axis orientations. The prior common-lattice theorem is unaffected, and the known two- and three-dimensional cases remain as stated in the cited papers.

Our bounded preflight included primary-source checks and a targeted current-literature search for a ternary perfect-code, two-size unilateral tiling construction. No matching construction was found in that search; this is not a claim to an exhaustive priority determination. A publicly available AI-generated Lean formalization [4] covers the earlier Führer lattice theorem and uses the general equitransitive conjecture as an explicit hypothesis in its conditional comparison result. We did not rerun that independent formalization, and it is not used in the proof here. The present note has undergone internal mathematical review and arithmetic reproduction, not journal peer review.

## References

[1] Attila Bölcskei, *Filling space with cubes of two sizes*, Publicationes Mathematicae Debrecen **59** (3–4) (2001), 317–326. DOI: [10.5486/PMD.2001.2480](https://doi.org/10.5486/PMD.2001.2480). [Journal record](https://publi.math.unideb.hu/paper/742); [original PDF](https://publi.math.unideb.hu/paper/742/download/10_5486_PMD_2001_2480.pdf), especially pp. 318–319 (equivalence, original conjecture, Theorems 1 and 2).

[2] Jakob Führer, *Filling space with hypercubes of two sizes – The pythagorean tiling in higher dimensions*, Mathematika **68** (3) (2022), 827–839. DOI: [10.1112/mtk.12152](https://doi.org/10.1112/mtk.12152); [arXiv:2204.11529v2](https://arxiv.org/pdf/2204.11529v2), especially p. 3 (Conjecture 1, Theorem 1, Remark 1), p. 4 (Theorem 2, Remark 2), and §4 beginning p. 9 (common lattice hypothesis and Lemma 3).

[3] Mihail N. Kolountzakis, *Lattice tilings by cubes: whole, notched and extended*, Electronic Journal of Combinatorics **5** (1998), Research Paper 14. DOI: [10.37236/1352](https://doi.org/10.37236/1352); [journal record](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v5i1r14). The extended-cube existence construction in Theorem 8 is explicitly credited in [2, Remark 2].

[4] Formal Papers contributors, AI-generated formalization of Führer's arXiv:2204.11529v2. [Fixed public README](https://github.com/google-deepmind/formal-papers-2022/blob/3945eb921d3385b07ded8c4eca6bd2645f624f10/arxiv/2204.11529/README.md) and [fixed UniquenessGlobal.lean](https://github.com/google-deepmind/formal-papers-2022/blob/3945eb921d3385b07ded8c4eca6bd2645f624f10/arxiv/2204.11529/Papers/arxiv_2204_11529/UniquenessGlobal.lean). Its stated scope is the existing common-lattice theorem; the open conjecture is a hypothesis of `remark1_bolcskei_uniqueness_implication`. These files were read as part of prior-work checking, not used as proof dependencies.
