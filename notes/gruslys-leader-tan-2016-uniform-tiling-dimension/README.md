# A uniform dimension bound for tiling integer lattices by finite tiles

**AI-assisted research note.** We give a proof of Conjecture 20 in Gruslys, Leader and Tan [1] and of its fixed-original-dimension extension suggested immediately before that conjecture. The proof uses a finite incidence alphabet to remove the dependence on a tile's coordinate span from their product-space construction. This note is not externally peer reviewed and does not claim absolute priority. The different, stronger genus-only question of Cambie [2] is not settled here.

## Abstract

For positive integers \(b,t\) there exists an integer \(d(b,t)\) such that every nonempty finite \(T\subset\mathbb Z^b\), with \(|T|\le t\), tiles \(\mathbb Z^{d(b,t)}\) by isometric copies. We in fact use only translates of copies of \(T\) placed in specified coordinate blocks of size \(b\). Our proof gives an explicit, very large computable bound depending only on \(b,t\). The previous general theorem of Gruslys, Leader and Tan guarantees some dimension for each \(T\), with their quantitative estimate depending on its span. Their conjecture asks for a uniform dimension in terms of the cardinality when \(b=1\). The main change is to replace the large finite cyclic alphabet of their argument by the set of all possible incidence types of a bounded proper colouring of translates of \(T\). Pullback through this alphabet need not be a group homomorphism. The intermediate product-tiling argument extends from translations in a finite abelian group to a finite transitive permutation action. We provide the detailed extension and a self-contained proof of the needed modular-cover step.

## 1. Statement and context

A tile is a nonempty finite subset \(T\subset\mathbb Z^b\). The ordinary meaning of a tiling by copies of \(T\) is a partition into subsets isometric to \(T\), with the Euclidean distance induced on the lattice. We prove a more specific form. For any positive integer \(d\), identify \((\mathbb Z^b)^d\) with \(\mathbb Z^{bd}\). A **block copy** of \(T\) is a product in which exactly one of the \(d\) block coordinates ranges over a translate \(T+x\), and all other block coordinates are fixed points of \(\mathbb Z^b\). These copies are isometric embeddings, obtained by a coordinate-block placement and translation, without reflection. In particular, for \(b=1\) the copies run along a coordinate axis in the positive orientation. The theorem does not assert tiling in the original dimension by translations alone.

Gruslys, Leader and Tan proved the existence of some dimension for every finite \(T\subset\mathbb Z^b\), resolving Chalcraft's conjecture [1, Theorem 2]. Their Theorem 2' bounds the dimension by
\[
\left\lceil \exp\!\left(100(b\log k)^2\right)\right\rceil
\quad\text{when }T\subseteq[k]^b.
\]
They asked whether the bound can depend only on the cardinality and original dimension. Conjecture 20 of their arXiv version [1, p. 22] specifically asserts that, given \(t\), a single dimension should work for every one-dimensional tile of size at most \(t\). Metrebian restates it as Conjecture 12 in [3, Section 5]; Cambie restates the cardinality version as Conjecture 1.1 in [2]. The latter also asks a stronger Question 1.2, with the bound depending only on the genus (the number of maximal consecutive integer intervals making up the tile, minus one). Cambie's Theorem 1.3 and Appendix A establish dimension three for the two-interval tiles whose separating gap has length one or two. These are earlier results, as is one-dimensional tiling by congruent copies of every three-point tile (see [4, Introduction]). The result of this note is not a new proof of those special cases alone; its point is the uniformity over all tiles of bounded cardinality.

**Theorem 1 (uniform dimension).** For \(s\ge1\) set
\[
c_s=s^2,\qquad N_s=\binom{c_s}{s},\qquad M_s=c_s!,
\]
and
\[
D_s=(M_s+1)M_s s^2,\qquad
F(s)=(D_s+2)^{N_s}.
\]
For every positive integer \(b\) and every nonempty finite \(T\subset\mathbb Z^b\) of size \(s\), there is an integer \(u\le F(s)\) such that \((\mathbb Z^b)^u\) is partitioned into block copies of \(T\). Consequently
\[
d(b,t)=b\max_{1\le s\le t}F(s)                         \tag{1}
\]
is a dimension that works for all nonempty \(T\subset\mathbb Z^b\) of size at most \(t\). In particular this proves Conjecture 20 of [1] when \(b=1\).

All bounds here are deliberately nonoptimal. In particular, a singleton needs no new dimensions. Once a tile partitions \((\mathbb Z^b)^u\), it also partitions \((\mathbb Z^b)^v\) for every \(v\ge u\), by fixing the extra block coordinates and repeating the tiling. This explains why the upper bound in the first assertion implies the single dimension in (1), not merely a different dimension for each shape.

The proof has three components: an exact modular cover by translates of the original tile; a finite product construction using only a transitive permutation action; and a compression of all translates to a bounded finite alphabet of incidence types.

## 2. The modular-cover step

We first record the mechanism of [1, Lemma 14], in a form convenient for later use. The proof below gives the constant right-hand-side version of their deconvolution argument. Let \(G=\mathbb Z^b\) and keep \(T\subset G\), \(|T|=s\), fixed.

**Lemma 2.** Let \(K\ge2\) be an integer. Suppose \(Y\) is any set and \(F_1,\ldots,F_h\subseteq Y\) are nonempty pairwise disjoint subsets, with \(h\ge(K-1)s^2\). There is a subset \(X\subseteq G\times Y\) that is a disjoint union of products \((T+x)\times F_i\), and for every \(z\in G\) the slice
\[
X_z=\{y\in Y:(z,y)\in X\}
\]
is the union of a number \(m(z)\) of distinct \(F_i\)'s, where
\[
1\le m(z)\le h,\qquad m(z)\equiv1\pmod K.               \tag{2}
\]

**Proof.** Choose an integer-valued linear functional \(\ell:G\to\mathbb Z\) that is injective on \(T\). Such a functional exists: for instance, if \(T-T\) is finite, exclude the finitely many nonzero polynomial roots obtained by taking coefficient vectors \((1,R,\ldots,R^{b-1})\) with integer \(R\) large enough. For \(b=1\) the identity suffices. Let \(U\) be \(\ell(T)\) translated so that its least element is zero, and write \(L=\max U\). We construct \(h_0:\mathbb Z\to\{0,\ldots,K-1\}\) satisfying
\[
\sum_{a\in U}h_0(n-a)\equiv1\pmod K
\quad\text{for every }n\in\mathbb Z.                     \tag{3}
\]
If \(L=0\), \(U=\{0\}\), and \(h_0=1\) works. Otherwise assign arbitrary initial values to \(h_0(-L),\ldots,h_0(-1)\). For \(n=0,1,2,\ldots\), equation (3) uniquely determines \(h_0(n)\) modulo \(K\) from earlier values, since \(0\in U\) and the coefficient of \(h_0(n)\) is one. Then for \(n=-1,-2,\ldots\), equation (3) uniquely determines \(h_0(n-L)\) from already defined larger indices, since \(L\in U\) and its coefficient is one. At each step take the representative between zero and \(K-1\). Thus all equations hold.

Define \(g(x)=h_0(\ell(x))\). Translating the set \(\ell(T)\) in (3) only shifts the integer argument and therefore does not change its constant right-hand side. Since \(\ell\) is injective on \(T\), we get
\[
\sum_{u\in T}g(z-u)\equiv1\pmod K
\quad (z\in G).                                         \tag{4}
\]
For every \(x\in G\), we will select a set \(J_x\subseteq[h]\) of \(g(x)\) indices, with the property that \(J_x\cap J_{x'}=\varnothing\) whenever \(x\ne x'\) and the translates \(T+x,T+x'\) intersect. Enumerate \(G\) and make the selections successively. For a fixed \(x\), any intersecting translate has its start in \(x+(T-T)\). There are at most \(s^2-1\) distinct other starts, so earlier choices exclude at most \((s^2-1)(K-1)\) indices. At least \(K-1\) remain because \(h\ge(K-1)s^2\); this suffices since \(g(x)\le K-1\).

Now let
\[
X=\bigcup_{x\in G}\ \bigcup_{i\in J_x}(T+x)\times F_i.
\]
The products are disjoint: if they intersect, their tags \(i\) must be equal, and intersecting distinct starts were assigned disjoint sets of tags. For a fixed \(z\), the translates containing it have starts exactly \(z-u\) for \(u\in T\), so the number of distinct active tags is \(\sum_{u\in T}g(z-u)\). Equation (4) gives (2). As the residue is one modulo \(K\ge2\), this count cannot be zero. \(\square\)

This step does not require \(Y\) to be a group or finite. Its dependence on the original tile is only through \(s\) in the number of tags. We will apply it to finite tag sets in products of an auxiliary alphabet.

## 3. Finite transitive permutation actions

Let \(H\) be a nonempty finite set and let \(\Gamma\) be a finite group acting transitively on \(H\) by permutations. Write \(M=|\Gamma|\). For a nonempty subset \(A\subseteq H\), use the following family of allowed one-coordinate sets:
\[
\mathcal A=\{\gamma A:\gamma\in\Gamma\}.
\]
An \(\mathcal A\)-tile in \(H^j\), or in a product of subsets of \(H\), is a set obtained by fixing all but one coordinate and letting the remaining coordinate range over one member of \(\mathcal A\). It must lie completely in the product or region being tiled. A set is \(\mathcal A\)-tileable if it admits a partition into such tiles. When some factors are \(G=\mathbb Z^b\), we will also allow copies of \(T\) along a single \(G\) factor. A permissible tile in that mixed product varies in exactly one factor of its own kind. When an allowed set is a singleton, a tile may of course have only one point; in arguments that use the choice of varying factor we may label this factor as part of its tiling description.

We prove a finite-action version of [1, Lemma 10]. We give the corner and hole construction in full because it is the part of [1] that originally takes place in a finite abelian group. The proof here uses only the orbit family, not an abelian group structure on \(H\).

### 3.1 Corner complements and adjoining one factor

Suppose \(A\ne H\). Transitivity supplies an orbit member \(A'\ne A\): otherwise \(A\) would be a nonempty \(\Gamma\)-invariant proper subset of the transitive set \(H\). Set
\[
B=A\cup A',\qquad P=A\setminus A',\qquad Q=A'\setminus A,
\qquad I=A\cap A'.
\]
Since \(A,A'\) have the same cardinality and differ, \(P,Q\) are nonempty, and \(B=P\sqcup I\sqcup Q\) is a disjoint union. We have
\[
B\setminus Q=A,\qquad B\setminus P=A'.                  \tag{5}
\]

For \(r\ge1\) define the disjoint corner sets
\[
C_{0,r}=P^r,\qquad
C_{i,r}=P^{i-1}\times Q\times P^{r-i}\quad(1\le i\le r).
\]
All lie in \(B^r\). Each \(B^r\setminus C_{i,r}\), for \(0\le i\le r\), is \(\mathcal A\)-tileable. Indeed, the corner prescribes either membership of \(P\) or of \(Q\) in each coordinate. Partition its complement by the first coordinate that fails its prescribed membership. Within that part, fix all the other coordinates. The failing coordinate runs over either \(B\setminus P=A'\) or \(B\setminus Q=A\). These are allowed tiles by (5). This proves the corner-complement fact (cf. [1, Proposition 11]).

Call \(U\subseteq B^r\) a hole if \(B^r\setminus U\) is \(\mathcal A\)-tileable. Define, for any subset \(U\subseteq B^r\),
\[
U^\dagger=(U\times P)\cup C_{r+1,r+1}\subseteq B^{r+1}.
\]
The dimension of the domain of each dagger operation is understood from its argument.

**Lemma 3 (hole extension).** If \(X\subseteq B^r\) is a hole containing \(C_{i,r}\) for some \(0\le i\le r\), then \((X\setminus C_{i,r})^\dagger\) is a hole in \(B^{r+1}\). More generally, if \(i_1,\ldots,i_m\in\{0,\ldots,r\}\) are distinct, and
\[
U=B^r\setminus\bigcup_{\nu=1}^m C_{i_\nu,r},
\]
then \(U^{\dagger(m)}\) is a hole in \(B^{r+m}\), where \(\dagger(m)\) denotes \(m\) successive applications.

**Proof.** The complement of \((X\setminus C_{i,r})^\dagger\) splits into four disjoint sets:
\[
\begin{split}
& C_{i,r}\times(B\setminus Q),\\
& (B^r\setminus X)\times P,\\
& (B^r\setminus C_{i,r})\times I,\\
& (B^r\setminus C_{0,r})\times Q.
\end{split}                                             \tag{6}
\]
To see this, consider separately whether the last coordinate belongs to \(P\), \(I\), or \(Q\). In the first case the complement is \((B^r\setminus X)\cup C_{i,r}\), in the second it is all of \(B^r\), and in the third it is \(B^r\setminus P^r\). The containment \(C_{i,r}\subseteq X\) ensures disjointness. In (6), the first set tiles along the new coordinate by (5), the second by the assumption that \(X\) is a hole, and the third and fourth by the corner-complement fact. This proves the first assertion, adapting [1, Proposition 12].

For the second assertion start with the hole \(B^r\) (empty complement). At each step remove one of the prescribed corners and then apply the dagger. A corner not yet removed extends by \(P\) in every new coordinate, and it remains a corner with its original index. It remains inside the current hole because the other prescribed corners and the newly added corners are disjoint from it. Hence the first assertion can be applied successively \(m\) times. More explicitly, for any \(W\subseteq B^r\),
\[
W^{\dagger(m)}=(W\times P^m)\cup
                \bigcup_{j=r+1}^{r+m}C_{j,r+m};           \tag{7}
\]
this follows by induction from the definition. Formula (7) also shows that the result of the successive removals and extensions is exactly \(U^{\dagger(m)}\) as claimed. This is the set-theoretic version of [1, Corollary 13]. \(\square\)

### 3.2 Many independently selectable corner holes

For a fixed nonempty \(A\subseteq H\) the number of group elements \(\gamma\in\Gamma\) satisfying \(z\in\gamma A\) is independent of \(z\in H\), by transitivity. Denote it by
\[
K=\frac{M|A|}{|H|}.                                     \tag{8}
\]
This is a positive integer, as seen by counting all pairs \((z,\gamma)\) with \(z\in\gamma A\). Here orbit copies are counted with their multiplicities in the group-element list. Stabilizers need not be trivial. If \(K=1\), the collection of all \(\gamma A\) is already a disjoint partition of \(H\), since each element occurs once in the list. Thus we can tile \(H\) by \(\mathcal A\) immediately. Below we may assume \(A\ne H\) and \(K\ge2\).

**Lemma 4 (finite-action corner lemma).** Choose a positive integer \(d_0\), and let \(d=(M+1)d_0\). With \(A',B,P,Q\) as above, consider \(d_0\) of the corner sets \(C_{i,d}\) with \(1\le i\le d\), for example those indexed by \(1,\ldots,d_0\). If \(J\) is a subset of those indices with size \(m\) satisfying
\[
1\le m\le d_0,\qquad m\equiv1\pmod K,
\]
then
\[
H\times\left(B^d\setminus\bigcup_{i\in J}C_{i,d}\right)
\quad\text{is }\mathcal A\text{-tileable}.                \tag{9}
\]

**Proof.** Permuting the \(B\)-coordinates preserves the allowed tiles and takes each nonzero-index corner to another such corner. It suffices to prove (9) when \(J=\{r+1,\ldots,d\}\), where \(r=d-m\). Put
\[
\lambda=\frac{m-1}{K}.
\]
We have \(r=(M+1)d_0-m\ge Md_0\ge\lambda M\). Select a list \(A_1,\ldots,A_r\) of members of \(\mathcal A\) whose first \(\lambda M\) entries are the orbit copies \(\gamma A\) for every \(\gamma\in\Gamma\), each repeated \(\lambda\) times. Fill any remaining entries with \(A\), for example. Every \(z\in H\) belongs to exactly \(\lambda K=m-1\) of the first \(\lambda M\) entries. The first part of the list is empty if \(m=1\).

We claim that \(H\times B^r\) has a partition into the single exceptional part
\[
Y_0=H\times C_{0,r}
\]
and \(\mathcal A\)-tiles, with the extra property that
\[
Y_i=A_i\times C_{i,r}\quad (1\le i\le r)
\]
is a union of whole tiles in this partition. For \(j=0\), the partition of \(H\times B^0=H\) consists of its exceptional part \(H\) alone. Extend inductively a partition of \(H\times B^{j-1}\) to a partition of \(H\times B^j\) by the following four kinds of parts:
\[
\begin{array}{ll}
\text{(i)} & H\times P^j,\\[2pt]
\text{(ii)} & E\times\{p\}\quad\text{for every prior tile }E
                           \text{ and }p\in P,\\[2pt]
\text{(iii)} & \{z\}\times\{a\}\times A'
               \quad(z\in H\setminus A_j,\ a\in B^{j-1}),\\[2pt]
\text{(iv)} & A_j\times\{a\}\times\{b'\}
               \quad(a\in B^{j-1},\ b'\in A').
\end{array}                                             \tag{10}
\]
The first two kinds partition the portion with last coordinate in \(P\). The remaining kinds partition the portion with last coordinate in \(B\setminus P=A'\), according to whether the first coordinate is outside or inside \(A_j\). Apart from (i), each part is an allowed tile. For \(i<j\) the earlier property that \(A_i\times C_{i,j-1}\) is a union of whole tiles persists upon taking its product with \(P\) in (ii). For \(i=j\), the set \(A_j\times C_{j,j}=A_j\times P^{j-1}\times Q\) is a union of tiles of kind (iv), because \(Q\subseteq A'\). This proves the claim by induction.

Let \(\Omega=H\times B^r\), and remove \(Y_0,Y_1,\ldots,Y_{\lambda M}\) from \(\Omega\); write
\[
S=\Omega\setminus\bigcup_{i=0}^{\lambda M}Y_i.
\]
The removed sets are pairwise disjoint (because the corner sets are), and the claim implies that \(S\) is \(\mathcal A\)-tileable. For each \(z\in H\), the slice
\[
S_z=\{a\in B^r:(z,a)\in S\}
\]
is \(B^r\) with exactly \(m\) distinct corners removed, namely \(C_{0,r}\) and the \(m-1\) corners \(C_{i,r}\) with \(1\le i\le\lambda M\) and \(z\in A_i\). By Lemma 3, \(S_z^{\dagger(m)}\) is a hole in \(B^d\). Hence the complement of
\[
\bigcup_{z\in H}\{z\}\times S_z^{\dagger(m)}
=(S\times P^m)\ \cup\
     \left(H\times\bigcup_{j=r+1}^d C_{j,d}\right)       \tag{11}
\]
in \(H\times B^d\) is \(\mathcal A\)-tileable: simply take the tiling in each fixed-\(z\) slice. The equality follows from (7), and the two displayed parts on its right are disjoint. Since \(S\) is \(\mathcal A\)-tileable, \(S\times P^m\) is also tileable by repeating its tiling for every point of \(P^m\). Adding this part back proves (9). \(\square\)

The proof of Lemma 4 is the regular-incidence adaptation of [1, Lemma 10]. In their setting the list of translates is indexed by the finite group itself and each point occurs in \(|A|\) translates. Here we allow a general finite permutation group and replace that count by \(K\) in (8). The proof of (10) and all the corner identities are unchanged at the set-theoretic level. In particular, no operation of addition on \(H\), and no regularity assumption on the action beyond transitivity, is required. We designate only \(d_0\) corner sets for selection, so that every count \(m\) to which the proof is applied lies within its specified bound.

## 4. Mixed product tilings uniformly over the action

Continue to fix \(G=\mathbb Z^b\) and \(T\subset G\) of size \(s\). For a finite transitive action on \(H\) with \(|\Gamma|=M\), let
\[
D=(M+1)Ms^2,\qquad N=|H|.
\]

**Lemma 5 (mixed product).** For every nonempty \(A\subseteq H\) there exist integers \(p\ge0\), \(q\ge1\) with
\[
p+q\le(D+2)^{N-|A|}                                    \tag{12}
\]
such that \(G^p\times H^q\) has a tiling by copies of \(T\) along one \(G\) factor or members of the orbit \(\mathcal A\) along one \(H\) factor, with all other factors held fixed.

**Proof.** We use reverse induction on \(|A|\). If \(A=H\), take \(p=0,q=1\). The same choice is valid whenever \(K=1\) in (8), because the orbit copies then partition \(H\). In either case (12) holds.

Otherwise choose \(A'\), \(B=A\cup A'\) and the nonempty sets \(P,Q\) as in Section 3. Here \(|B|>|A|\) and \(K\ge2\). Set
\[
d_0=(K-1)s^2,\qquad d=(M+1)d_0\le D.
\]
Apply Lemma 2 to the factors \(G\) and \(Y=H\times B^d\), with the \(d_0\) disjoint tags
\[
F_i=H\times C_{i,d}\quad(1\le i\le d_0).
\]
They are nonempty and disjoint by the definitions of \(H,P,Q\) and the corners. Lemma 2 places disjoint sets \((T+x)\times F_i\), each a union of copies of \(T\) along the first \(G\) factor. In each slice at \(z\in G\), the occupied region is the union of \(m(z)\) distinct tags as in (2). Lemma 4 tiles its complement in \(H\times B^d\) by \(\mathcal A\)-tiles. Consequently we obtain a mixed tiling of
\[
G\times H\times B^d                                    \tag{13}
\]
by \(T\) along its \(G\) factor and the orbit \(\mathcal A\) along the other factors.

By the induction hypothesis for \(B\), there exist \(u\ge0,v\ge1\) such that
\[
G^u\times H^v
\quad\text{is tiled by }T\text{ or the orbit }\mathcal B
=\{\gamma B:\gamma\in\Gamma\}
\]
along the corresponding factors, and \(u+v\le(D+2)^{N-|B|}\).

We next justify the substitution of a \(B\) factor explicitly. This is the permutation-action form of [1, Proposition 16 and Corollary 17]. Suppose a mixed tiling by \(T\) and \(\mathcal A\) has domain
\[
W\times B,
\]
where \(W\) is a product of the other \(G\), \(H\), or restricted \(B\) factors. Consider \(W\times G^u\times H^v\). Partition it first into \(W\times E\), where \(E\) ranges over the tiles of the tiling of \(G^u\times H^v\) just obtained. If \(E\) is a copy of \(T\), keeping each point of \(W\) fixed gives disjoint copies of \(E\) and hence a tiling of \(W\times E\). If \(E\) is a copy of an orbit member \(\gamma B\) along an \(H\) coordinate, the other coordinates of \(E\) are fixed. Identify \(W\times E\) with \(W\times\gamma B\) and transport the stipulated tiling of \(W\times B\) through \(\gamma\) acting only on its last factor. An \(\mathcal A\)-tile along that factor stays allowed: \(\gamma(\gamma' A)=(\gamma\gamma')A\). Tiles along other factors have only their fixed coordinate changed, and they too remain valid. This partitions \(W\times E\) into tiles of the desired kinds. The domains \(W\times E\) are disjoint, so the result is a mixed tiling of \(W\times G^u\times H^v\). The argument applies even if a permitted tile is a singleton, since we can use its specified varying-factor label.

Starting from (13), apply this substitution to one \(B\) factor at a time, treating the remaining factors as \(W\). After \(d\) steps and reordering factors we obtain a tiling of
\[
G^{1+du}\times H^{1+dv}
\]
by the \(T\)-axis and the orbit \(\mathcal A\)-axis tiles. Thus \(p=1+du\), \(q=1+dv\) are valid, and
\[
\begin{aligned}
p+q&=2+d(u+v)\\
&\le 2+D(D+2)^{N-|B|}\\
&\le (D+2)^{N-|B|+1}\\
&\le (D+2)^{N-|A|}.
\end{aligned}
\]
The penultimate inequality uses \((D+2)^{N-|B|}\ge1\), and the last uses the strict enlargement of \(A\) to \(B\). This completes the induction. \(\square\)

In this argument there is no need for a map or homomorphism between \(G\) and \(H\). The original tile enters the mixed tiling through the modular-cover step only. The orbit-family induction occurs entirely inside a finite set with a permutation action. This is the point allowing the size of the alphabet to be bounded independently of the geometry of \(T\).

## 5. A bounded incidence alphabet and the final pullback

We now construct \(H\), its transitive permutation action, and the map to it from the original lattice.

### 5.1 Colour translates and encode their incidences

All translates \(T+x\) for \(x\in G\) are distinct: if \(T=T+y\) for a nonzero \(y\in G=\mathbb Z^b\), iterating that translation from any point of the nonempty \(T\) would give infinitely many points in the finite set \(T\). Form the graph on the starts \(x\in G\), joining distinct starts precisely when their translates intersect. It has maximum degree at most \(|T-T|-1\le s^2-1\). Since \(G\) is countable, greedy colouring along any enumeration of its elements produces a proper colouring
\[
\chi:G\longrightarrow[c],\qquad c=s^2.
\]
At each step at most \(c-1\) colours are forbidden by earlier neighbours.

For \(z\in G\), exactly \(s\) distinct translates contain \(z\), with starts \(z-u\) for \(u\in T\). Since they all intersect at \(z\), their colours are distinct. Therefore we can define
\[
\theta(z)=\{\chi(z-u):u\in T\},\qquad
H=\binom{[c]}s.                                         \tag{14}
\]
So \(\theta:G\to H\) records the set of incident colours, not the positions of any of the points of \(T\). The full set \(H\) has cardinality \(N=\binom{c}{s}\), depending only on \(s\). Some of its symbols may never occur as actual values of \(\theta\); this causes no difficulty below.

The group \(\Gamma=\operatorname{Sym}([c])\) acts on \(H\) by applying a permutation to each member of a subset. This is transitive and has order \(M=c!\). For \(i\in[c]\), define the star
\[
A_i=\{J\in H:i\in J\}.
\]
The \(A_i\)'s are exactly the orbit of \(A_1\) under \(\Gamma\), with repetition if some of the images happen to coincide. For each \(i\) we have
\[
\theta^{-1}(A_i)
   =\bigsqcup_{\substack{x\in G\\\chi(x)=i}}(T+x).        \tag{15}
\]
Indeed, by (14) a point is in the preimage exactly when it belongs to at least one translate of colour \(i\), and there cannot be two such translates containing one point because \(\chi\) is proper. In particular every set on the left of (15) is a union of disjoint translates of \(T\), whether or not the colour occurs.

The finite alphabet, the action, and the sizes of all of these sets in the alphabet depend only on \(s\). In contrast to reduction modulo a large integer, no information about the diameter, distances, or coordinate span of \(T\) is retained in the size of \(H\).

### 5.2 Pullback of the mixed tiling

Apply Lemma 5 to this action on \(H\) and \(A=A_1\). Taking \(D=(M+1)Ms^2=D_s\) and \(N=N_s\), there exist \(p,q\) such that
\[
p+q\le(D_s+2)^{N_s}
\]
and \(G^p\times H^q\) has a mixed tiling whose \(H\)-factor tiles are stars \(A_i\). Define a coordinatewise map
\[
\Phi:G^{p+q}\longrightarrow G^p\times H^q,\qquad
\Phi(x_1,\ldots,x_p,y_1,\ldots,y_q)
 =(x_1,\ldots,x_p,\theta(y_1),\ldots,\theta(y_q)).
\]
We do not require \(\Phi\) to be onto or a homomorphism. We now partition the full preimage of each tile in the mixed tiling.

* A tile along a \(G\) factor has a translate of \(T\) in one of the first \(p\) factors, fixed points of \(G\) in the other such factors, and a fixed symbol of \(H\) in each of the last \(q\) factors. In the preimage, the varying \(T\) factor is unchanged. For each choice of points from the fibres of the fixed symbols, keep those points fixed and take a block copy of \(T\). These copies partition the preimage.
* A tile along an \(H\) factor has a star \(A_i\) in one of the last \(q\) factors, and fixed points or symbols in every other factor. In the preimage the star factor ranges over the disjoint union in (15). For every choice of other coordinates from their prescribed points or fibres, use each translate from that union in the star factor. Again the result is a disjoint partition into block copies of \(T\).

If a prescribed symbol has an empty fibre, the corresponding preimage is empty, so there is simply nothing to tile there. If a preimage of a star is empty, (15) has an empty union and the same conclusion holds. If a fibre is infinite, the construction still partitions it by independent choices of its points; all factors that are fixed in an individual tile are fixed to single points. As the mixed tiles form a disjoint partition of their entire domain, their preimages under the single map \(\Phi\) are disjoint and cover \(G^{p+q}\) regardless of whether \(\Phi\) is surjective. This proves that \(G^{p+q}\) is tiled by block copies of \(T\).

For \(s=1\) the original statement is trivial, and the argument is also consistent: \(c=1\), \(H\) is a singleton, \(A_1=H\), and the base case \(p=0,q=1\) applies. This completes the proof of Theorem 1. In particular, no lower bound on the number of actually occurring incidence types, and no divisibility assumption relating \(s\) to a coordinate period or the size of a spatial bounding box, enters the result. \(\square\)

The pullback in this section replaces the homomorphic lift of [1, Proposition 18 and Corollary 19]. That homomorphic lift uses injectivity of the tile on a finite group quotient. Here the different condition (15), namely that the preimage of each allowed orbit set already partitions into translates of the original tile, is sufficient. This is why the new alphabet can be constructed by bounded greedy colouring rather than by a modulus large enough to contain the whole tile.

## 6. Scope, quantitative dependence, and checks

The preceding argument uses the same basic modular-cover and corner-hole mechanisms as [1], with explicit generalizations from translation to permutation actions, and with the new bounded incidence-type construction. Their original existence theorem and span-dependent bound remain the source of these product-tiling ideas. The conclusion here proves their stated uniform-cardinality conjecture for one-dimensional tiles, and proves the uniform bound for every fixed original dimension \(b\). It uses only axis-aligned block translations of \(T\); no reflection or other isometric embedding is needed.

The expression in (1) is extremely large. It is offered to make the uniformity and its computability explicit, not as an estimate close to the least dimension. The proof makes no assertion that the constructed tilings are periodic. It also does not bound the dimension only in terms of the genus of a one-dimensional tile: the number of points in a single interval, or in a union of two intervals, can be arbitrarily large while its genus stays fixed. Thus Cambie's stronger Question 1.2 is not claimed to follow. The ordinary one-dimensional tilings of small-cardinality tiles, earlier gap-one and gap-two results, and the separate periodic translational tiling problems are not asserted as new consequences beyond their known scopes.

The accompanying `verify.py` uses the Python standard library and prints deterministic finite checks. It implements the first-failed-coordinate corner tilings, the four-part hole extension, and the exact orbit-incidence partition in Lemma 4 on several small finite actions, including actions with nontrivial point stabilizers and nontrivial selected hole counts. It checks that the resulting tile collections partition the prescribed finite regions, that every tile varies in a single coordinate by an allowed orbit member, and that the hole-set identities hold with exact finite sets. It also checks the incidence-type identity for translates on finite cyclic examples, in which not all symbols occur, and the modular recursion on finite windows. These checks are illustrations of the finite set identities and the colouring construction, not an attempt to enumerate the very large dimensions in (1), and they do not substitute for the proof over all \(b,t\).

`note.tex` is a derived LaTeX source and `verification.txt` is the recorded output of the verifier. Regeneration commands are

```sh
python3 -B verify.py
pandoc -s --wrap=none -f markdown+tex_math_dollars+tex_math_single_backslash -t latex README.md
```

## References

[1] V. Gruslys, I. Leader and T. S. Tan, *Tiling with arbitrary tiles*, Proceedings of the London Mathematical Society **112**(6) (2016), 1019–1039. DOI: [10.1112/plms/pdw017](https://doi.org/10.1112/plms/pdw017). See [arXiv:1505.03697v2](https://arxiv.org/pdf/1505.03697v2), Theorem 2, Theorem 2' and Conjecture 20 on p. 22. The modular-cover construction in Lemma 14 and Proposition 15, the corner-hole construction in Lemma 10 and Propositions 11–12 and Corollary 13, and the substitution and lift in Proposition 16 and Corollaries 17–19 are the starting points for Sections 2–5 of this note.

[2] S. Cambie, *Punctured intervals tile \(\mathbb Z^3\)*, Mathematika **67** (2021). DOI: [10.1112/mtk.12085](https://doi.org/10.1112/mtk.12085). See [arXiv:1808.05433v2](https://arxiv.org/pdf/1808.05433v2), Conjecture 1.1, Question 1.2, Theorem 1.3 and Appendix A.

[3] H. Metrebian, *Tiling with punctured intervals*, Mathematika **65**(2) (2019), 181–189. [arXiv:1805.03259](https://arxiv.org/pdf/1805.03259), Conjecture 12 in Section 5.

[4] A. Kupavskii and E. Popova, *Tilings of \(\mathbb Z\) with multisets of distances*, Discrete Mathematics **347**(9) (2024), 114053. DOI: [10.1016/j.disc.2024.114053](https://doi.org/10.1016/j.disc.2024.114053). See the [publisher's Introduction](https://www.sciencedirect.com/science/article/abs/pii/S0012365X24001845) for discussion of earlier congruent three-point tilings.
