# The intersection–union product conjecture at gaps five, six and seven

A uniform, computer-assisted resolution of three parameter ranges of Frankl's intersection–union product conjecture, using a parameter-independent finite type graph and exact polynomial certificates. AI-assisted mathematical research note; independently checked within the research workflow, not externally peer reviewed.

## 1. Problem and main theorem

For positive integers $p,q$ and $n\ge p+q$, call a family $\mathcal F\subseteq 2^{[n]}$ a $(p,q)$-family if every pair $F,G\in\mathcal F$, including $F=G$, satisfies

$$
|F\cap G|\ge p,\qquad |[n]\setminus(F\cup G)|\ge q.
\tag{1}
$$

Let $m(n,p,q)$ denote its largest possible cardinality, and let $m_1(s,t)$ denote the largest cardinality of a $t$-intersecting family of subsets of an $s$-element set, for $s\ge t$. The intersection–union product conjecture asserts

$$
m(n,p,q)=\max_{p\le s\le n-q}m_1(s,p)m_1(n-s,q).
\tag{2}
$$

Indeed partition the ground set into disjoint blocks, place a $p$-intersecting family on one and the complements of a $q$-intersecting family on the other, and take all unions of one member from each block. This gives the lower bound in (2). The conjecture says that some such product attains the maximum; it does not assert that every maximizing family is a product.

The classical problem is attributed to Katona's 1974 survey [1] and was studied by Frankl [2] in 1975, where the case $p=1$ was solved and the product conjecture was first posed for $p=q=2$. The general product conjecture is also recorded in Frankl and Tokushige's survey [3, Conjecture 6.1] and, in a related truncated-lattice formulation, in the Ahlswede–Bey–Engel–Khachatrian author manuscript [4, Conjecture 15]. Most directly we address **Conjecture 1.4** of Frankl and Wang [5, JCTA 217 (2026), 106100], whose Problem 1.2 is Katona's cardinality problem. It is also Problem 1.2 in normalized-size form, with a product conjecture stated just after it, in Chang–Frankl–Wang [6, arXiv:2610.25049v1, 18 October 2026].

Set $d=n-p-q$, and let $r=\lfloor d/2\rfloor$. Previously Frankl solved the cases $p=1$ or $q=1$; Bang, Sharp and Winkler solved $d\le3$ [5, Introduction]; Frankl and Wang prove $d=4$ [5, Theorem 1.7]. The latter paper also proves the product conjecture for even gaps $d=2r$ when $n\ge4r(r+1)^2$ [5, Theorem 1.5], and for odd gaps $d=2r+1$ when $n\ge8r(r+1)^2+6r$ [5, Theorem 1.6]. In particular these earlier results include gap five for $n\ge156$, gap six for $n\ge192$, and gap seven for $n\ge402$. Chang–Frankl–Wang [6, Theorem 1.3] prove (2) whenever $p,q\ge2$ and $n\ge2^{15}(p+q-2)^3$; certain asymptotic statements were previously established in [4]. None of those ranges is being claimed as new here.

For a nonnegative integer $a$ and an integer $u\ge0$, define

$$
T_a(u)=\sum_{i=0}^{a}\binom{u+2a}{i}.
$$

**Theorem 1.** Suppose $p\ge q\ge2$, $d=n-p-q\in\{5,6,7\}$, $r=\lfloor d/2\rfloor$, and $\varepsilon=d-2r$. Then

$$
\boxed{\displaystyle
m(n,p,q)=2^\varepsilon\max\{T_r(p),\,T_{r-1}(p)T_1(q)\}.}
\tag{3}
$$

By complements, the assumption $p\ge q$ may be arranged without loss of generality. Both terms in (3) are product constructions of the form in (2), so in particular the product conjecture holds throughout these three gap ranges. The cases with $p=1$ or $q=1$ remain covered by the earlier result, not by a new proof in this note.

Equation (3) gives the exact answer uniformly in both parameters. For example, the newly covered ranges outside the preceding Frankl–Wang thresholds are gap five with $n<156$, gap six with $n<192$, and gap seven with $n<402$, whenever $p,q\ge2$. The proof does not enumerate particular values of $p,q$ or families on those ground sets. Instead it uses a structural reduction for every fixed gap, followed by exact finite calculations on three graphs depending only on $d$. In particular this is a computer-assisted proof, with a fully specified executable finite certificate. The general conjecture, and the original $p=q=2$ conjecture for all remaining gaps, are not settled.

## 2. A structural reduction for every fixed gap

We first prove a general reduction, based on the standard shifting approach of [5, Section 2]. It applies to every gap $d\ge0$; only the finite certificates for $d=5,6,7$ will be asserted.

### 2.1 Shifted pairs and a common witness cut

For $i<j$ the usual left shift replaces a set containing $j$ but not $i$ by the set with $j$ replaced by $i$, provided the replacement is not already in the family. The cardinality is preserved. This operation preserves the $p$-intersection condition. To see this, suppose the shifted family has a pair violating it. A pair for which both members moved, or neither moved, has not lost any intersection size. If exactly one moved, a loss requires the unmoved member to contain $j$ but not $i$. It remained unmoved only because its shifted version already belonged to the original family. Comparing that shifted version with the original version of the moved member gives exactly the smaller intersection size of the allegedly bad pair, a contradiction. The same argument holds for a shift in either direction. Applying it to the complement family shows that the original left shift also preserves the $q$-union condition, since on complements the shift is in the opposite direction. Repeatedly applying nontrivial left shifts terminates, as each such operation decreases the sum of all element labels over all members by a positive integer. We may therefore assume that $\mathcal F$ is left-shifted.

We use the following elementary shifted-family criterion, as in [5, Lemma 2.2]. For any $F,G\in\mathcal F$,

$$
\exists i\in[0,n]:\quad |F\cap[i]|+|G\cap[i]|\ge i+p.
\tag{4}
$$

Here $[0]=\varnothing$. For completeness, if there is no such prefix, form the set $S$ consisting of $[n]\setminus F$ together with the smallest $p-1$ elements of $F$ (which exist since $|F|\ge p$ by self-intersection). For each $i$, if $|F\cap[i]|<p$, then $S$ contains all of $[i]$; otherwise the failure of (4) gives

$$
|S\cap[i]|=i-|F\cap[i]|+p-1\ge |G\cap[i]|.
$$

Hence $S$ has at least $|G|$ elements. Its smallest $|G|$ elements form a set $G'$ whose increasing sequence of elements is coordinatewise at most that of $G$. Such a set belongs to every left-shifted family containing $G$: each element can be moved left to the prescribed smaller position, in increasing order, using only shifts into a coordinate not already in the set. Yet $|F\cap G'|\le p-1$, a contradiction.

The complement and reversed order give the analogous suffix criterion:

$$
\exists j\in[0,n]:\quad
|F\cap[j+1,n]|+|G\cap[j+1,n]|\le n-j-q.
\tag{5}
$$

More explicitly, after complementing every set and reversing the labels, the resulting family is left-shifted and $q$-intersecting, so (4) for that family is (5). The prefix and suffix criteria can be satisfied **at the same cut**. Define

$$
h(i)=|F\cap[i]|+|G\cap[i]|-i.
$$

Then (4) is the condition that some $h(i)\ge p$, and (5) is the condition that some $h(j)\ge |F|+|G|-n+q$. Choose $i$ maximizing $h$. It satisfies both lower bounds. The prefix witness implies $i\ge p$ (because the sum of two prefix sizes is at most $2i$); the suffix witness implies $n-i\ge q$ (because its suffix sizes are nonnegative). Thus there is a cut at $i\in[p,p+d]$ satisfying (4) and (5) simultaneously. This also applies to a self-pair $F=G$.

Conversely, any two sets for which such a common prefix and suffix witness exists satisfy (1), regardless of whether they are in a shifted family. The first inequality forces at least $p$ elements in their common prefix by inclusion–exclusion, and the second forces at least $q$ common omitted elements in their suffix. The two witnesses even specify disjoint parts of the ground set.

### 2.2 Types independent of the large parameters

Split the coordinates into the head $P=[p]$, the ordered middle $D=[p+1,p+d]$ (identified with $[d]$ by subtracting $p$), and the tail $Q=[p+d+1,n]$. For a set $F$ define its type

$$
\tau(F)=(a,U,b),\qquad
a=|P\setminus F|,\quad U=F\cap D\subseteq[d],\quad b=|F\cap Q|.
\tag{6}
$$

The actual identities of the $a$ omitted head elements and $b$ included tail elements are forgotten. The number of sets with this type is

$$
w_{a,b}(p,q)=\binom pa\binom qb,
\tag{7}
$$

independent of the middle mask $U$. We use $\binom za=0$ for a nonnegative integer $z<a$.

For two types $\tau=(a,U,b)$ and $\tau'=(a',V,b')$, define integers

$$
H_0=0,\qquad H_i=\sum_{j=1}^i\bigl({\bf1}_{j\in U}+{\bf1}_{j\in V}-1\bigr)\quad(1\le i\le d),
\qquad H_{\max}=\max_{0\le i\le d}H_i.
\tag{8}
$$

By the common-cut criterion, any two members of a left-shifted $(p,q)$-family must have types satisfying

$$
H_{\max}\ge a+a',\qquad H_{\max}-H_d\ge b+b'.
\tag{9}
$$

Indeed (4) at cut $p+i$ reads $H_i\ge a+a'$ after cancelling the head counts $p-a$ and $p-a'$. Equation (5) at the same cut reads $H_i-H_d\ge b+b'$ after cancelling the tail counts $b,b'$. As before, both inequalities can be realized at a single maximum of $H_i$. Conversely (9) implies (1) for any two actual sets of those types: all actual head and tail choices have the same prefix size at that common cut, which witnesses (4) and (5).

In particular if a type is present, it must satisfy (9) with itself. At a maximizing index $i$, $H_i\le i$ and $H_i-H_d\le d-i$. The two self-inequalities thus imply $2a\le i$ and $2b\le d-i$, so $a+b\le r=\lfloor d/2\rfloor$. These arguments cover empty middle subsets and $d=0$.

**Proposition 2 (fixed-gap weighted clique reduction).** For every $d\ge0$ define a finite simple graph $J_d$ as follows. Its vertices are all triples $(a,U,b)$ with $a,b\ge0$, $a+b\le\lfloor d/2\rfloor$, $U\subseteq[d]$, such that (9) holds for the triple paired with itself. Two distinct vertices are adjacent precisely when (9) holds between them. Give a vertex $(a,U,b)$ weight (7). Then, for every positive $p,q$ and $n=p+q+d$,

$$
m(n,p,q)=
\max_{C\text{ a clique in }J_d}\ \sum_{(a,U,b)\in C}\binom pa\binom qb.
\tag{10}
$$

**Proof.** By shifting, there is a maximizing family whose represented types form a clique in $J_d$. Each type contributes at most its full weight (7), so the right side of (10) is an upper bound. For the opposite inequality, take any clique and include *all* sets of each of its types. The conditions (9) for distinct types and self-compatibility for equal types guarantee (1) for every resulting pair, by the common witness and pigeonhole argument above. Thus the filled clique gives a $(p,q)$-family of precisely its total weight. A type with $a>p$ or $b>q$ contributes zero actual sets, so its presence in the parameter-independent graph causes no difficulty. This proves both directions of (10). $\square$

This proposition is not an enumeration of subsets of $[n]$ at chosen parameter values. The graph used is the same for every $p,q$ with the fixed gap $d$. In particular the optimization over arbitrarily large $n$ has become optimization over finitely many weight polynomials of degree at most $r$.

## 3. Symbolic certificate for the three graphs

By (10) it suffices to consider inclusion-maximal cliques of $J_d$, since all vertex weights (7) are nonnegative at the allowed parameters and every clique of a finite graph extends to a maximal one.

For each clique $C$ let $c_{a,b}$ count its vertices of the indicated head/tail counts. Its weight polynomial is

$$
P_C(p,q)=\sum_{a,b\ge0,\ a+b\le r}c_{a,b}\binom pa\binom qb.
\tag{11}
$$

It has total degree at most $r$. We assume $p\ge q\ge2$, set $x=q-2$ and $y=p-q$, and substitute $q=2+x,\ p=2+x+y$. We write the resulting polynomial in the Newton basis

$$
B_{i,j}(x,y)=\binom xi\binom yj,\qquad i,j\ge0,\ i+j\le r,
\tag{12}
$$

in order of increasing $i$ and then increasing $j$. In particular for $r=2$ the order is

$$
(0,0),(0,1),(0,2),(1,0),(1,1),(2,0),
$$

and for $r=3$ it is

$$
(0,0),(0,1),(0,2),(0,3),(1,0),(1,1),(1,2),(2,0),(2,1),(3,0).
$$

All these basis elements are nonnegative for the required nonnegative *integer* $x,y$. The coefficients of an arbitrary polynomial $f(x,y)$ of total degree at most $r$ in this basis are exactly

$$
\widehat f(i,j)=\Delta_x^i\Delta_y^j f(0,0)
 =\sum_{u=0}^i\sum_{v=0}^j
   (-1)^{i+j-u-v}\binom iu\binom jv f(u,v).
\tag{13}
$$

Here $\Delta$ is the forward difference in the indicated variable. The binomial polynomials form a basis (their respective leading monomials are nonzero), and the difference rule $\Delta\binom xi=\binom{x}{i-1}$ gives the coefficient identity by applying mixed differences and setting $x=y=0$. Thus (13) is an exact polynomial transformation, not interpolation at a few sample parameters in lieu of a proof. Coordinatewise domination of two coefficient vectors in (12) proves pointwise domination at every allowed $(p,q)$.

For clarity, put

$$
A_d(p,q)=2^\varepsilon T_r(p),\qquad
B_d(p,q)=2^\varepsilon T_{r-1}(p)T_1(q).
\tag{14}
$$

Both occur as actual product constructions: choose a left block of size $p+2a$ and a right block of size $q+2b$ with $a+b=r$; in the former take sets with at least $p+a$ elements and in the latter take sets with at most $b$ elements. They satisfy (1) by pigeonhole. The $\varepsilon$ remaining coordinate can be chosen freely, giving size

$$
2^\varepsilon T_a(p)T_b(q).
$$

The choices $(a,b)=(r,0)$ and $(r-1,1)$ give (14). This proves $m(n,p,q)\ge\max(A_d,B_d)$.

The following is the complete finite certificate of the domination needed for the upper bound. The proof's deterministic verification script constructs $J_d$, exhaustively enumerates its maximal cliques, deduplicates their vectors $c$, applies (13) exactly to (11), and computes the coordinatewise maximal (Pareto-maximal) Newton vectors. The actual counts are:

In each record below the five counts are the number of vertices of $J_d$, maximal cliques, distinct weight polynomials, distinct Newton vectors, and Pareto-maximal vectors, respectively.

- Gap 5: 62, 105, 74, 74, 3.
- Gap 6: 150, 1648, 780, 780, 2.
- Gap 7: 300, 79620, 12446, 12446, 3.

The complete Pareto-maximal list, in the coefficient orders above, is:

- Gap 5, $A_5$: $(44,14,2,14,2,2)$; $B_5$: $(50,10,0,22,2,4)$; $M_5$: $(40,10,1,17,2,3)$.
- Gap 6, $A_6$: $(93,37,9,1,37,9,1,9,1,1)$; $B_6$: $(110,35,5,0,64,13,1,21,2,3)$.
- Gap 7, $A_7$: $(186,74,18,2,74,18,2,18,2,2)$; $B_7$: $(220,70,10,0,128,26,2,42,4,6)$; $M_7$: $(180,61,12,1,98,21,2,30,3,4)$.

The rows marked $A_d,B_d$ are exactly the Newton coefficients of the two polynomials in (14), which can also be obtained directly using (13). For the two other rows the displayed integers give the coordinatewise inequalities

$$
2M_5\le A_5+B_5,\qquad 2M_7\le A_7+B_7.
\tag{15}
$$

For example, $A_5+B_5=(94,24,2,36,4,6)$, while $2M_5=(80,20,2,34,4,6)$; the same comparison is verified for gap seven by the ten entries in the table. Inequalities (15), in a basis nonnegative at all nonnegative integer $x,y$, imply that a polynomial represented by $M_5$ or $M_7$ is at most the average of the two corresponding product polynomials and therefore at most their maximum.

Every Newton vector of a maximal clique is coordinatewise at most one of the Pareto-maximal rows, since a vector in a finite set either is maximal in the coordinatewise order or ascends to a maximal one. Thus the finite certificate and (15) imply $P_C(p,q)\le\max(A_d(p,q),B_d(p,q))$ for every maximal clique of $J_d$ and all $p\ge q\ge2$. Non-maximal cliques have no greater weight. Combine with (10) and the product lower bound to obtain (3). This proves Theorem 1, conditional only on the exact finite certificate made explicit and verified below.

## 4. Complete enumeration and reproducible checks

The certificate generation and verification are intentionally direct and parameter-independent. They use only standard-library integer arithmetic, finite sets, and integer bitsets. In particular there is no optimization solver, no randomized search for a maximizing clique, and no assertion based on testing finitely many $(n,p,q)$ instances.

**Graph generation.** For each $d=5,6,7$, enumerate $a,b\ge0$ with $a+b\le\lfloor d/2\rfloor$ and all $2^d$ middle masks. Inspect (8)–(9) against the type itself and keep it only if self-compatible. For each distinct pair inspect exactly the same compatibility test to obtain the adjacency bitsets, with no self edges. The bit order is the increasing order of the positions of $[d]$ (least significant bit first). This constructs precisely $J_d$ of Proposition 2.

**Complete maximal-clique enumeration.** The script uses the standard pivoted Bron–Kerbosch recursion. A call maintains a clique $R$, a set $P$ of prospective vertices adjacent to all of $R$, and a set $X$ of vertices already excluded by earlier branches, also adjacent to all of $R$. Initially $R=X=\varnothing$ and $P=V(J_d)$. It searches the maximal cliques that extend $R$, use only vertices in $P$ beyond $R$, and contain none of $X$.

If $P=X=\varnothing$, the current clique $R$ is maximal and its vector $c$ is recorded. If $P=\varnothing$ and $X\ne\varnothing$, there is no new such maximal clique. Otherwise choose a pivot $u\in P\cup X$ with a maximum number of neighbors in $P$. A maximal extension under consideration must use at least one vertex of $P\setminus N(u)$. Indeed if all vertices of the extension outside $R$ were neighbors of $u$, the pivot would be adjacent to all of the extension (it is adjacent to $R$ by the invariant). The pivot could not itself be in the extension because there are no self edges, so adding it would contradict maximality. For each $v$ in the list $P\setminus N(u)$ recurse with

$$
(R\cup\{v\},\ P\cap N(v),\ X\cap N(v));
$$

then transfer $v$ from the current $P$ to the current $X$ before the next branch. The first member of the pivot-complement list in any particular maximal extension determines its unique branch, and the transfer to $X$ prevents its enumeration again. The invariant holds because the remaining prospective and excluded vertices are exactly the old ones adjacent to $v$, hence adjacent to the enlarged clique. The recursion terminates since $|R|$ increases each time. This proves exhaustive and duplicate-free enumeration, not merely a procedure to find some cliques. The implementation stores the depth-first path and its head/tail counts rather than an unnecessary list of all clique vertex sets; it independently tests clique validity and maximality at every leaf.

**Polynomials and certificate.** Distinct weight vectors $c$ in (11) are stored as integer tuples. Apply the mixed-difference formula (13), using $p=2+x+y,q=2+x$, to each of the basis functions $\binom pa\binom qb$ in (11), then sum with the coefficients $c_{a,b}$. This gives the Newton vector exactly because the transformation is linear. Every operation is on integers and every polynomial has total degree at most $r$, so nothing above that degree is omitted. To find the complete maximal set in the coordinatewise order, insert the vectors one at a time: discard a vector if it is at most an already retained vector; otherwise remove any retained vectors at most the new one, then insert it. Inductively the retained vectors are precisely the maximal elements of the processed set, since the order is transitive and removing a dominated vector cannot destroy the domination of any previously discarded one. The final list must equal the complete displayed list, and the code asserts this exact equality, checks the tabulated counts, independently forms the product coefficients of (14) using (13), and verifies (15) by integer comparisons.

The checker uses the above finite calculation as part of the proof. Its output is the accompanying verification log. This establishes the required polynomial inequalities for every integer $p,q\ge2$, not only for the finitely many parameter pairs outside earlier published thresholds.

## 5. Scope and provenance

This note's contribution is the uniform gap-five, gap-six and gap-seven conclusion and the parameter-independent type-graph certificate. The classical shifting principle and prefix/suffix criteria are credited to the earlier literature [5]; the short arguments above justify their use and the common-cut reduction. The product constructions are the old ones in [5, 6]. The strong large-$n$ theorems of Frankl–Wang and Chang–Frankl–Wang, as well as the earlier asymptotic results, retain their proper attribution. For the earliest special case $p=q=2$, the present theorem only settles the new gaps five, six and seven (that is, $n=9,10,11$); it does not resolve the other small or intermediate gaps below the Chang–Frankl–Wang threshold.

A bounded search of original sources, later papers, and public code-index results found the cited known ranges, the general conjecture, and an extracted problem-list entry proposing small-instance tests, but no matching full parameter result for these gaps. The proof neither relies on that proposed test nor claims an exhaustive priority determination. The note is AI-assisted and independently reviewed within the research workflow, not formally refereed.

## References

1. G. O. H. Katona, *Extremal problems for hypergraphs*, in M. Hall Jr. and J. H. van Lint (eds.), *Combinatorics, Part 2*, Mathematical Centre Tracts 56, 1974, revised 2nd ed. 1975, pp. 13–42; historical survey: <https://ir.cwi.nl/pub/13259/13259D.pdf>. The later broad formulation is [5, Problem 1.2].
2. P. Frankl, *The proof of a conjecture of G. O. H. Katona*, J. Combin. Theory Ser. A 19 (1975), 208–213, in particular the special product conjecture in Section 3. DOI: <https://doi.org/10.1016/S0097-3165(75)80009-4>. Author copy: <https://www.renyi.hu/~pfrankl/j1.pdf>.
3. P. Frankl and N. Tokushige, *Invitation to intersection problems for finite sets*, J. Combin. Theory Ser. A 144 (2016), 157–211, Section 6, Conjecture 6.1. DOI: <https://doi.org/10.1016/j.jcta.2016.06.017>. Author survey: <https://www.renyi.hu/~pfrankl/F_T_Invitation.pdf>.
4. R. Ahlswede, C. Bey, K. Engel and L. H. Khachatrian, *The t-intersection problem in the truncated Boolean lattice*, European J. Combin. 23(5) (2002), 471–487. DOI: <https://doi.org/10.1006/eujc.2002.0590>. The author manuscript <https://www.math.uni-bielefeld.de/ahlswede/homepage/public/164.pdf> has Conjecture 15, Proposition 16 and Theorem 17 (author manuscript numbering).
5. P. Frankl and J. Wang, *Intersection-union families*, J. Combin. Theory Ser. A 217 (2026), 106100. Problem 1.2, Conjecture 1.4, Theorems 1.5–1.7, Lemma 2.2 and Proposition 2.3. DOI: <https://doi.org/10.1016/j.jcta.2025.106100>. Full article: <https://www.sciencedirect.com/science/article/pii/S0097316525000950>.
6. F. Chang, P. Frankl and J. Wang, *Proving the optimality of the product construction for the intersection–union problem*, arXiv:2610.25049v1 (18 October 2026), Problem 1.2 and Theorem 1.3. <https://arxiv.org/abs/2610.25049v1>.
