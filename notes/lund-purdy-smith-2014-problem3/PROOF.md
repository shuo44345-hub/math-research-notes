# A bounded-multiplicity counterexample family for the strong pseudoline Dirac problem

**AI-assisted research note, 29 December 2026.** Developed with AI collaboration and independently reviewed by AI reviewers; not peer reviewed. This is an independent answer to Problem 3 of Lund, Purdy and Smith (2014), not a priority claim or a peer-reviewed publication.

## Abstract

For every integer $j\ge 1$ we construct an arrangement of $n=18j+7$ pseudolines in the real projective plane, of maximum vertex multiplicity at most $10$, in which every pseudoline contains at most $8j+7$ vertices. Consequently the strong form of Lund–Purdy–Smith's Problem 3 has a positive answer: for $j\ge8$ the maximum is at most $n/(2+1/8)$, while the maximum multiplicity stays bounded. The asymptotic upper ratio is at most $4/9$. We combine two published families by replacing the central pencil of the first with a disk containing the second. The point is a finer count on the original mirror axes, using the common bounces of the two beams.

## 1. Problem and result

An arrangement here consists of simple noncontractible closed curves in $\mathbb{RP}^2$, each pair meeting transversely at precisely one point. A vertex is a point incident to at least two curves. Let $r(\mathcal A)$ be the largest number of distinct vertices on an individual pseudoline and $M(\mathcal A)$ the largest number of pseudolines incident to an individual vertex.

Lund, Purdy and Smith [1, §3.1, Problem 3, p. 7] ask for an infinite family with $M=o(n)$ and $r\le n/(2+\varepsilon)$ for some fixed $\varepsilon>0$. Their Theorem 3 proves $r\le8j+2$ for $n=18j+7$, but in that construction $6j+2$ mirrors concur at the origin. Dumitrescu [2, §4, Question 1 and Theorem 10] records the same question and gives an older deltoid construction with $M\le3$ and $r\le n/2+O(1)$. The latter solves the weaker question with a constant less than one, not the strong question with a constant less than one half.

**Theorem.** For every integer $j\ge1$ there is an arrangement $\mathcal A_j$ of $n_j=18j+7$ pseudolines with
$$M(\mathcal A_j)\le10,\qquad r(\mathcal A_j)\le8j+7.$$
In particular $\limsup_{j\to\infty}r(\mathcal A_j)/n_j\le4/9$. Restricting to $j\ge8$ gives the two requirements in Problem 3 with $\varepsilon=1/8$.

## 2. The exterior of the old mirror pencil

Take the arrangement $\mathcal L_j$ of [1, §2.2, Theorem 3], built from the same-initial-side two-beam kaleidoscope family of Berman [3, §4.2.2, Theorem 2 and Figure 11]. Write $k=6j+2$ and $b=3j+1=k/2$. There are $k$ full mirror lines through the origin $O$, $k$ red pseudolines, $k$ blue pseudolines, and the line at infinity. In the standard wedge of angle $\pi/k$ the red beam has bounce points $r_1,\ldots,r_b$ and the blue beam has $b_1,\ldots,b_b$ (subscripts on the latter denote points, not the integer $b$). We use the actual features of the construction specified in [1, p. 5, Figs. 3 and 5]:

- Each list starts at the upper boundary and alternates between the upper and lower boundary. The beam runs from infinity towards its last listed point; subsequent reflected tracing reuses the bounce positions. Each orbit consists of $k$ pseudolines.
- For $1\le i\le j$ the points $r_i$ and $b_{3i}$ coincide.
- The entire arrangement is obtained from this wedge by successive reflections. The red and blue beams avoid $O$ and contact the bounding mirror rays only at their bounces. The infinite parts are parallel to mirrors; each individual beam generates the same single-beam arrangement with mirrors as the sides and symmetry axes of a regular $k$-gon [3, §§2–3].

These are properties of the published arrangement, not an assumption that an arbitrary beam creates a valid pseudoline arrangement. Its validity and the bound $r(\mathcal L_j)\le8j+2$ are the contents of the preceding published results [1,3].

**Lemma 1 (exterior budget).** Every mirror line has at most $5j+5$ vertices other than $O$ in $\mathcal L_j$. Away from $O$ the maximum vertex multiplicity is at most $10$.

**Proof.** On either boundary ray of the reference wedge, each of the two lists contributes at most $\lceil b/2\rceil$ bounce positions. Since $i$ and $3i$ have the same parity, the specified common bounces remove at least $\lfloor j/2\rfloor$ duplicates from the count on **each** boundary ray. Thus the number of distinct bounce positions on any mirror ray is at most
$$u_j=2\left\lceil\frac{3j+1}{2}\right\rceil-\left\lfloor\frac j2\right\rfloor.$$
The adjacent wedge is its reflection and agrees pointwise on the bounding ray; it adds no new positions there. The reflection construction covers the plane, so all intersections of a mirror ray away from the origin are among these bounce positions. Two opposite rays form a mirror line. Its finite exterior vertices therefore number at most $2u_j$. Its point at infinity contributes at most one more vertex. Directly, $2u_j+1=5j+5$ for even $j$ and $5j+4$ for odd $j$. This gives the first assertion.

For the multiplicity claim one may use the single-beam subarrangements. By Berman [3, §3], the mirrors and either one color alone form an arrangement combinatorially isomorphic to the regular $k$-gon's extended sides and its $k$ axes of symmetry. In that reference arrangement the only point incident to more than three lines is the center: the side lines are tangents to the incircle, so at a finite point there are at most two such lines, and at a point at infinity at most two parallel such lines. At any point other than the center at most one symmetry axis is present. Since $k\ge8$, the unique point of multiplicity at least $k$ in each single-beam arrangement identifies its center with $O$. Hence each single-beam subarrangement has multiplicity at most three away from $O$. Taking their union and adding back the line at infinity shows a bound of seven, in particular the conservative bound ten claimed here. $\square$

## 3. The replacement disk

We first record the local replacement principle explicitly. Suppose a disk $D$ around an $m$-fold intersection in a pseudoline arrangement meets exactly the $m$ incident pseudolines, each in a proper arc connecting two distinct boundary points, with no other intersections inside $D$. The cyclic labels of the $2m$ endpoints may be written as $1,\ldots,m,1,\ldots,m$: any two arcs cross once, and hence their boundary endpoint pairs alternate. An arrangement of $m$ distinct projective straight lines can be placed in an affine chart in which no intersection point is at infinity, by choosing a projective line avoiding its finitely many vertices. In this chart choose a sufficiently large round disk containing all pairwise intersections in its interior. Its intersections with the lines are chords, and their endpoints have the same cyclic paired pattern. Relabel the new chords by this cyclic order so that their pairs of endpoints match those of $D$. An orientation-preserving homeomorphism of the boundary circles takes the new endpoints to the old ones, and extends to a disk homeomorphism, for example by radial extension after identifying both disks with the unit disk.

Replace the old arcs within $D$ by the images of these chords. The new closed curves are simple (the interior replacement arcs are disjoint from the exterior portions and each is individually simple). They are still noncontractible, since an arc replacement in a disk is homotopic relative to its endpoints to the previous arc. Every pair of affected curves meets exactly once inside the replacement disk and has no other intersection outside it, whereas pairs with an unaffected curve keep their sole intersection outside it. All intersections remain topological crossings, and all new vertices are in the interior. Thus this operation creates a valid pseudoline arrangement and leaves all exterior incidences unchanged. Local replacement itself is a standard construction, used for example in enumeration by Dumitrescu and Mandal [4, p. 5, Outline of the proof].

For the disk contents, use the straight-line deltoid family in Dumitrescu [2, Theorem 10, §4], for the even integer $k=6j+2$. It has multiplicities at most three and each line has at most $k/2+1$ vertices. More explicitly, label its lines by $i\in\mathbb Z/k\mathbb Z$, with the line at angular parameter $2\pi i/k$. Three distinct lines with labels $i,h,t$ concur precisely when $i+h+t\equiv0\pmod k$ [2, Lemma 3, attributed to Rigby and to Füredi–Palásti]. In the absence of a third distinct label the pair is ordinary. For fixed $i$, an ordinary pair with label $h\ne i$ requires $h=-2i$ or $2h=-i$, so there are at most three ordinary vertices on that line. If $d$ is its number of ordinary vertices and $s$ its number of triple vertices, then $d+2s=k-1$. Thus $d+s=(k-1+d)/2\le k/2+1$. This argument uses the concurrency identity and the multiplicity cap, not the misprinted total triple-vertex count in the arXiv v3 text. For the indexed regression below, one can use an especially simple chart: the chord (or tangent) of the deltoid at parameter $2\pi i/k$ has direction $-\pi i/k$ modulo $\pi$, by the unit-circle chord-angle formula. Thus its lines are nonparallel and, on a sufficiently large disk, their cyclic paired order is the direction order. Matching mirror direction index $a$ to deltoid label $-a$ modulo $k$ gives exactly the zero-sum triples used by the regression, since simultaneous negation preserves the zero-sum condition.

## 4. Proof of the theorem

Choose a small disk $D$ about $O$ in $\mathcal L_j$ so that it meets only the $k$ mirror lines, each in a diameter. Such a disk exists since this is a finite collection of closed curves and the other curves miss $O$. Use the replacement just proved with the $k$ deltoid lines, and call the resulting arrangement $\mathcal A_j$. The line count is still $3k+1=18j+7$.

Every red, blue or infinity pseudoline remains outside the disk, with its original vertices and incidences, so it has at most $8j+2$ vertices by [1, Theorem 3]. On a replaced mirror the exterior budget of Lemma 1 remains unchanged, and the interior vertices are exactly those of one deltoid line. Thus every replaced mirror has at most
$$5j+5+\frac{k}{2}+1=8j+7$$
vertices. Exterior multiplicity is at most ten by Lemma 1, and interior multiplicity is at most three by the deltoid construction. Hence the asserted bounds hold. Since
$$17(8j+7)\le8(18j+7)\quad\Longleftrightarrow\quad 63\le8j,$$
for all $j\ge8$ we have $r(\mathcal A_j)\le n_j/(2+1/8)$, and $M(\mathcal A_j)/n_j\le10/n_j\to0$. This completes the proof. $\square$

## 5. Verification and scope

The accompanying exact integer program reconstructs the incidences of the two-beam family from its sector and bounce indices and replaces the center by the modular deltoid incidences. It checks that every pair occurs exactly once, validates the exterior count, and records the resulting vertex multiplicities and per-line counts for several $j$. It is only an arithmetic regression: the validity of the geometric witnesses for every $j$ comes from [1,3], [2] and the disk argument above. The theorem is a pure mathematical construction, not an inference from the finite test.

The question addressed is the stronger Question 1 in [2] and Problem 3 in [1], not the weaker previously solved question. We do not claim an optimal $4/9$ constant, a construction for all orders, a new general pencil-replacement technique, or a counterexample for straight-line arrangements. The separate Problem 5 about ordinary vertices is not addressed. A 28 December 2026 AI-generated, formally verified result [5] gives a lower bound $(1/3+\delta)n$ for sufficiently low multiplicity for an unspecified absolute $\delta>0$; in particular its result is a lower bound rather than this upper construction. The DeepMind formalization of [2] includes the original deltoid family but not this combination [6]. Our checked novelty search did not identify this answer to Problem 3. This is not an absolute priority guarantee or external human refereeing.

## References

[1] B. Lund, G. B. Purdy and J. W. Smith, *A Pseudoline Counterexample to the Strong Dirac Conjecture*, Electronic Journal of Combinatorics 21(2) (2014), #P2.31. DOI 10.37236/4015. Published article: https://www.combinatorics.org/ojs/index.php/eljc/article/download/v21i2p31/pdf/ .

[2] A. Dumitrescu, *The Dirac–Goodman–Pollack Conjecture*, Discrete & Computational Geometry, DOI 10.1007/s00454-023-00487-z; arXiv:2204.06101v3, §§2,4. https://arxiv.org/html/2204.06101v3 .

[3] L. W. Berman, *Symmetric Simplicial Pseudoline Arrangements*, Electronic Journal of Combinatorics 15 (2008), #R13. DOI 10.37236/737. Published article: https://www.combinatorics.org/ojs/index.php/eljc/article/download/v15i1r13/pdf/ .

[4] A. Dumitrescu and R. Mandal, *New Lower Bounds for the Number of Pseudoline Arrangements*, Journal of Computational Geometry (2020), arXiv:1809.03619; author manuscript https://adriandumitrescu.org/pseudolines.pdf .

[5] Hughes / mathdiscoveries, *A Uniform Surplus Above n²/3 Incidences for Low-Multiplicity Pseudoline Arrangements*, 28 December 2026, AI-generated proof, publicly available companion repository https://github.com/mathdiscoveries/surplus-above-n-2-3-incidences-in-pseudoline/tree/f0645985c25a5e94a6762e3937a8bac507f5b7fa .

[6] google-deepmind/formal-papers-2022, formalization of arXiv:2204.06101v3, actual README at https://github.com/google-deepmind/formal-papers-2022/blob/3945eb921d3385b07ded8c4eca6bd2645f624f10/arxiv/2204.06101/README.md .
