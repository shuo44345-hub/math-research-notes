---
title: "A single dense tetrahedral reflection chain: a corollary for Steinhaus's Problem 175(2)"
date: "2 January 2027"
geometry: margin=1in
---

## Abstract

We give a short affirmative answer to the single-chain formulation of the density question in Hugo Steinhaus's Problem 175(2) (1957). From any finite reduced reflection chain of regular tetrahedra one can extend to one infinite chain whose labelled poses visit every nonempty open subset of the Euclidean motion group infinitely often. Such chains form a dense \(G_\delta\) in the space of infinite reduced words. No supporting mirror plane is used twice, and the tetrahedra are pairwise distinct. The proof is an elementary corollary of two older results: the free-product theorem concerning tetrahedral reflections, and the full affine reflection-group density established, in particular, by Krifka (2015). We make no new claim about the latter theorem, or about the previously known density of the union of all finitely reachable vertices.

## 1. The question and its precise scope

Start with a fixed regular tetrahedron \(T\) in Euclidean three-space. At every step reflect the current tetrahedron in the plane of one of its four triangular faces. Steinhaus's Problem 175 appeared on p. 243 of *Colloquium Mathematicum* **4** (1957) [1]. It was originally Problem 290 of the New Scottish Book, dated 1 March 1956, according to Stewart [5, 6].

In Stewart's English restatements of the original French, Part (1) asks for the non-repetition of tetrahedra when a face is never used as a mirror twice. Part (2) asks for the existence of a chain whose vertices are dense in any prescribed region. In particular, Stewart [6, pp. 1–2] explicitly formulates the question with a single sequence and describes Part (2) as open in January 2023. We use this restatement as our formulation; the present audit verified the original journal issue and bibliographic data but did not retrieve a readable scan of the original French page.

The word *chain* here means successive face reflections with no reuse of a mirror, not a packing of tetrahedra with disjoint interiors. The requested density in a region means that the set of chain vertices meets every nonempty relatively open ball in that region (for a region open in three-space, the vertices inside it are dense in it). It does not require the entire chain to stay inside an arbitrarily small region while its initial tetrahedron is fixed. We prove the stronger conclusion of density throughout three-space using a single chain.

We separate the new deduction from several existing results:

- The impossibility of a repeated tetrahedron in a nontrivial reduced chain is the old affirmative answer to Part (1), due to Świerczkowski [2]. See [5, 6] for the relation to the free-product theorem. The original 1959 paper's bibliographic data and the indexed reply record [3], which cites that paper, were verified; the original full scanned paper was not retrievable in this audit.
- Maehara [4, Theorem 4, p. 169, and Section 7] proved that regular simplex clique-works starting from a fixed simplex can reach vertices in every open set. Bárány, Frankl and Maehara [7, Remark 3, p. 104] explicitly note the density of the set of vertices obtained across all tetrahedral snakes. This concerns the collective reachable set, not the vertices on one infinite path in the reflection tree.
- Stewart [5] establishes density of the linear reflection group in the orthogonal group. Glazyrin and Pak [8, Section 6.7], and Miranda [9, Section 5.1], discuss the full Euclidean pose-density interpretation and the distinction between linear and affine motions.
- The full affine reflection-group density itself is already an older theorem: Krifka [10, Proposition I.7.10, pp. 34–36] proves, for every regular Euclidean simplex of dimension \(n\ge3\), density of its facet-reflection group in the full Euclidean isometry group. Bader, Furman and Sauer [11, PDF p. 27] use the containment of Euclidean translations in such a closure in their hyperbolic reflection-group argument. Thus the affine-density interpretation of the question is not a new result of this note, notwithstanding later discussions describing that interpretation as open.

We use the affine density theorem without reproving it. Our specific deduction is the existence and genericity of *single* infinite dense chains, with a non-repetition constraint, from every finite reduced prefix. The distinction between a dense union of possible endpoints and one infinite trajectory is relevant: a density statement about all words alone does not require that those words be successive prefixes of one reduced word.

## 2. Reflections and pose words

Let \(F_1,\ldots,F_4\) be the four supporting face planes of \(T\), and let \(s_i\) be reflection in \(F_i\). The Euclidean motion group is

\[
 E(3)=\{x\mapsto Ax+b:A\in O(3),\ b\in\mathbb R^3\},
\]

with its usual topology on the matrix and translation, and composition as group operation. Put \(\Gamma=\langle s_1,s_2,s_3,s_4\rangle\subset E(3)\).

For a word \(w=i_1\cdots i_n\) on the alphabet \(\{1,2,3,4\}\), define \(g(w)=s_{i_1}\cdots s_{i_n}\), with the empty word representing the identity. Write \(g_k=g(i_1\cdots i_k)\) and \(g_0=1\). Word length means the number of symbols. We use composition with the rightmost factor acting first. This convention correctly tracks the chain: the next tetrahedron \(g_{k+1}T=g_ks_{i_{k+1}}T\) is the reflection of \(g_kT\) in the actual plane \(g_k F_{i_{k+1}}\), since that plane's reflection is \(g_ks_{i_{k+1}}g_k^{-1}\). Labelling the vertices of the initial tetrahedron makes \(g_k\) its full labelled pose, not just its location or orientation separately.

A reduced word has no identical consecutive letters. Immediate reversal of a face reflection would use the same spatial face twice and is excluded by this condition. We will prove that a reduced ray in fact never reuses even a supporting plane at any later time.

We use two old facts.

**Free-product input.** The four linear reflections parallel to the four faces generate the free product of four groups of order two, with their indicated generators; see [5, Sections 3–4] and the earlier proofs discussed there and in [6, pp. 2–3]. Consequently the affine generators \(s_i\) also generate the free product

\[
                 \Gamma\cong C_2*C_2*C_2*C_2. \tag{1}
\]

Indeed, the linear-part homomorphism takes the affine generators to the corresponding linear generators, so a nonempty reduced word in the affine generators cannot be the identity. This gives uniqueness of reduced normal forms. The old Part (1) theorem also rules out a nonempty reduced sequence returning the tetrahedron to itself as an unlabelled geometric solid.

**Affine-density input.** By [10, Proposition I.7.10],

\[
                             \overline{\Gamma}=E(3). \tag{2}
\]

We do not derive (2) from the linear-density theorem or claim it as a new affine theorem.

## 3. Extending any prefix

Here is the elementary extension argument. We first need a recurrence to the identity in a particularly useful reduced word form.

**Lemma 1.** If \(a\ne b\) are two face labels, there are positive integers \(N\) of arbitrarily large size for which \((s_as_b)^N\) is arbitrarily close to the identity in \(E(3)\).

*Proof.* The planes \(F_a,F_b\) meet along the line of an edge. Their reflection product is a rotation about that actual line, with no translation along its axis. For completeness, the cosine of the interior dihedral angle of a regular tetrahedron is \(1/3\); thus the unsigned rotation angle \(\theta\) has \(2\cos\theta=-14/9\). This also follows directly by taking outward unit normals \(u,v\) with \(u\cdot v=-1/3\): the product of \(I-2uu^{\mathsf T}\) and \(I-2vv^{\mathsf T}\) has trace \(-1+4(u\cdot v)^2=-5/9=1+2\cos\theta\).

If \(\theta/(2\pi)\) were rational, the complex numbers \(\exp(\pm i\theta)\) would be roots of unity. Their sum would then be an algebraic integer. A rational algebraic integer must be an integer, contradicting \(2\cos\theta=-14/9\). Hence this rotation has infinite order and its powers are dense in the circle of rotations about the edge line, by the elementary irrational-circle rotation theorem. In particular positive powers return arbitrarily close to the identity, with unbounded exponents. Convergence holds in the *affine* topology: one can put the origin on the fixed edge line, take the linear rotation limit there, then conjugate by the fixed translation back to the chosen coordinates. \(\square\)

We now use these arbitrarily small motions without introducing any cancellations.

**Lemma 2 (extension).** Let \(w\) be any finite reduced word, possibly empty. Let \(U\subset E(3)\) be a nonempty open set. There is a nonempty word \(v'\) such that \(wv'\) is reduced and

\[
                              g(wv')\in U. \tag{3}
\]

*Proof.* By (2), choose \(g(v)\in\Gamma\cap g(w)^{-1}U\), writing \(v\) in reduced normal form, perhaps as the empty word. If \(w\) is nonempty denote its last letter by \(\ell\); if \(v\) is nonempty denote its first letter by \(f\). Choose distinct labels \(a,b\) so that \(a\ne\ell\) when \(\ell\) exists, and \(b\ne f\) when \(f\) exists. This is always possible among four labels: after choosing \(a\) avoiding at most one forbidden value, at most two labels are forbidden for \(b\). For \(N\ge1\), the word

\[
                            w(ab)^N v \tag{4}
\]

is reduced as written. Its two junctions have distinct adjacent labels by construction, and the inserted alternating block is nonempty.

By Lemma 1 select a sequence of positive exponents \(N\) such that \(g((ab)^N)\to1\). Then

\[
                       g(w(ab)^N v)\longrightarrow g(w)g(v)\in U.
\]

As \(U\) is open, a sufficiently close term is in \(U\). Appending \(v'=(ab)^N v\) proves (3). No deletion of any letter of the existing prefix is required. \(\square\)

## 4. Dense rays, infinitely many visits, and no mirror reuse

**Theorem.** Every finite reduced prefix extends to a single infinite reduced word such that its labelled poses \(g_k\) visit every nonempty open subset of \(E(3)\) infinitely often. Moreover the set of all such infinite words is a dense \(G_\delta\) (and hence comeagre) in the space of infinite reduced words. Along each of these rays no actual supporting mirror plane repeats and all the tetrahedra are pairwise distinct.

*Proof of the topological assertion.* The space of infinite reduced words is

\[
 X=\{(i_1,i_2,\ldots)\in\{1,2,3,4\}^{\mathbb N}:
                              i_k\ne i_{k+1}\text{ for every }k\}.
\]

Give the alphabet the discrete topology and \(X\) the product subspace topology. The finite reduced prefixes define the basic open cylinders. \(X\) is a nonempty closed subspace of a compact metrizable product, so it is a compact metrizable Baire space. Let \((U_j)_{j\ge1}\) be a countable base of nonempty open sets of \(E(3)\), which exists because \(E(3)\) is a subspace of a finite-dimensional real matrix/vector space.

For \(j,m\ge1\), consider

\[
                 X_{j,m}=\{\boldsymbol i\in X:
                                   \exists k\ge m,\ g_k\in U_j\}.
\]

The condition depends, for each candidate \(k\), on finitely many initial letters, so \(X_{j,m}\) is open. To see density, start with any cylinder of prefix \(w\). If necessary, append letters to make its length at least \(m\) while keeping it reduced. By Lemma 2 this longer prefix has a finite reduced extension with its final pose in \(U_j\). Taking any infinite continuation gives a nonempty subcylinder in \(X_{j,m}\) and in the original cylinder. Thus \(X_{j,m}\) is open dense.

The set

\[
                              X_*=\bigcap_{j,m\ge1}X_{j,m} \tag{5}
\]

is a dense \(G_\delta\) by the Baire category theorem. Its definition says exactly that every basis open set is visited by poses at arbitrarily high indices. Therefore every nonempty open subset is visited infinitely often. Each original prefix cylinder meets \(X_*\). Equivalently, one may construct one such continuation by repeatedly applying Lemma 2 to a sequence of target basis sets in which every set reappears infinitely often; the nonempty extensions in (4) ensure that the resulting concatenation is infinite.

*Proof of the geometric non-repetition assertion.* Let a reduced infinite word be given, not necessarily in \(X_*\). At step \(k\) (from \(g_kT\) to \(g_{k+1}T\)), suppose \(i_{k+1}=a\). The reflection in its actual mirror plane is \(g_ks_ag_k^{-1}\). If two such spatial planes were equal, their reflections would coincide. In the free product (1) this would mean

\[
                            x s_a x^{-1}=s_b,\qquad
                            x=g_l^{-1}g_k
\]

for another step \(l\) with label \(b=i_{l+1}\). Passing to the abelianization, which is \(C_2^4\) with the four generators mapping to distinct basis elements, gives \(a=b\).

The centralizer of \(s_a\) in the free product is precisely \(\{1,s_a\}\). To verify this directly, take a reduced word for \(x\). Remove its last letter if that letter is \(a\), which leaves its conjugation of \(s_a\) unchanged. If the remaining word \(y\) is nonempty, it ends with a label different from \(a\), so the concatenation \(y a y^{-1}\) is reduced of length \(2|y|+1>1\). It therefore cannot equal the single letter \(a\). Thus \(y\) is empty, and the original \(x\) is either the identity or \(s_a\).

From \(g_l^{-1}g_k\in\{1,s_a\}\), the two steps traverse the same unoriented Cayley-tree edge:

\[
                     \{g_k,g_ks_a\}=\{g_l,g_ls_a\}.
\]

But distinct steps of an infinite reduced word traverse distinct edges, because the path of its prefixes is a geodesic ray in the free-product Cayley tree (or simply because the unique reduced words at its vertices have strictly increasing lengths). This is a contradiction. Consequently no supporting mirror plane is reused, which in particular rules out reuse of any actual face as a mirror. Pairwise distinctness of the tetrahedra themselves follows from the old Part (1) theorem [2, 5, 6], applied to the finite reduced subchain between any two indices. This last result concerns unlabelled solids, not just distinct elements of the motion group. \(\square\)

If a vertex \(v_0\) of the initial tetrahedron is fixed in advance, its image under a pose \(g\) is \(g(v_0)\). The evaluation map \(E(3)\to\mathbb R^3\), \(g\mapsto g(v_0)\), is continuous and surjective (translations suffice). The inverse image of any nonempty open ball in three-space is thus a nonempty open subset of \(E(3)\). For every ray in \(X_*\), that ball contains \(g_k(v_0)\) at arbitrarily large indices. In particular the vertices of that single chain are dense in \(\mathbb R^3\), answering the single-chain density question. This does not assert distinctness of all individual vertices, nor that the tetrahedra are disjoint away from neighboring faces.

## 5. Scope and checks

The only additional argument beyond the cited results is the reduced-word extension lemma and its single-ray consequences, including the explicit no-mirror-reuse deduction and the category statement. It is intentionally a short corollary. The full pose density in (2), and the collective reachable vertex density, were already established. No claim of a new solution to those weaker formulations is made.

The accompanying finite deterministic verifier checks the rational affine reflection matrices for a particular regular tetrahedron, the trace and fixed-line facts underlying Lemma 1, the boundary choices in (4), and finite examples of the free-product normal forms used for mirror uniqueness. The general proof uses (1), (2), irrational rotations and the Baire property, not finite samples or numerical simulation.

The priority check examined the named primary and historical sources and targeted current research titles and abstracts, including the distinction between the collective density results and a single infinite chain. We did not locate an explicit earlier single-ray conclusion with these conditions. This is not a claim of absolute priority. The note and its finite illustrative code are offered for independent mathematical checking, not as an externally refereed publication.

## References

[1] H. Steinhaus, Problem 175, in *Problèmes*, Colloquium Mathematicum **4** (1957), p. 243 (issue section pp. 239–245), [DOI 10.4064/cm-4-2-239-245](https://doi.org/10.4064/cm-4-2-239-245). Journal metadata verified; the formulation used is Stewart's published English restatement in [5, 6].

[2] S. Świerczkowski, *On chains of regular tetrahedra*, Colloquium Mathematicum **7** (1959), 9–10, [DOI 10.4064/cm-7-1-9-10](https://doi.org/10.4064/cm-7-1-9-10). Bibliographic record and the proof's scope as reported in [5, 6].

[3] *Problèmes*, Colloquium Mathematicum **7** (1959), 107–111, [DOI 10.4064/cm-7-1-107-111](https://doi.org/10.4064/cm-7-1-107-111), p. 108, indexed reply record P 175, R 2, citing [2]. R 2 is a reply identifier, not the number of the subquestion.

[4] H. Maehara, *Extending a flexible unit-bar framework to a rigid one*, Discrete Mathematics **108** (1992), 167–174, [DOI 10.1016/0012-365X(92)90671-2](https://doi.org/10.1016/0012-365X(92)90671-2), Theorem 4 and Section 7.

[5] I. Stewart, *Tetrahedral chains and a curious semigroup*, Extracta Mathematicae **34** (2019), 99–122, [DOI 10.17398/2605-5686.34.1.99](https://doi.org/10.17398/2605-5686.34.1.99), [journal page](https://revista-em.unex.es/index.php/EM/article/view/2605-5686.34.1.99). Original problem restatement, p. 99; free-product and linear-density results.

[6] I. Stewart, *Steinhaus's Problem on Chains of Regular Tetrahedra*, The Mathematics Consortium Bulletin **4**, issue 3 (January 2023), 1–8, [full bulletin](https://themathconsortium.in/sites/default/files/publications/TMCBulletinVol4Issue3.pdf), especially pp. 1–3.

[7] I. Bárány, P. Frankl and H. Maehara, *Reflecting a triangle in the plane*, Graphs and Combinatorics **9** (1993), 97–104, [DOI 10.1007/BF02988297](https://doi.org/10.1007/BF02988297), [author's full paper](https://www.renyi.hu/~barany/cikkek/54.pdf), Remark 3.

[8] A. Glazyrin and I. Pak, *Domes over curves*, [arXiv:2005.02555](https://arxiv.org/abs/2005.02555), Section 6.7 (published in International Mathematics Research Notices).

[9] R. Miranda, *Cobordism of domes over curves*, [arXiv:2408.02517](https://arxiv.org/abs/2408.02517), [author's full paper](https://www.math.ucla.edu/~robertmiranda/Papers/dome-cobordism.pdf), Section 5.1.

[10] Y. M. Krifka, *On Volume Rigidity of Lattices*, master's thesis, Ruprecht-Karls University Heidelberg, 2 December 2015, [university-hosted thesis](https://www.mathi.uni-heidelberg.de/~geodyn/teaching/Theses/MA_2015_Yannick%20M.%20Krifka%20%28Wienhard%29.pdf), Proposition I.7.10, printed pp. 34–36 (statement begins at PDF p. 42).

[11] U. Bader, A. Furman and R. Sauer, *Integrable measure equivalence and rigidity of hyperbolic lattices*, Inventiones Mathematicae **194** (2013), 313–379, [DOI 10.1007/s00222-012-0445-9](https://doi.org/10.1007/s00222-012-0445-9), [author-hosted published paper](https://homepages.math.uic.edu/~furman/preprints/mostow-published.pdf), PDF p. 27 (Euclidean simplex translation subgroup in the closure).
