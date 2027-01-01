# Restrictions on geodetic Cayley graphs of nilpotent groups of class two

**AI-assisted research note.** We give further restrictions on potential
counterexamples to Federici's conjecture on finite geodetic Cayley graphs.
In the outstanding class-two case of special \(3\)-groups of exponent \(9\),
we exclude even rank of the center and obtain necessary lower and upper
bounds on the rank of the central quotient. The central quotient's
generating directions also satisfy a minimum-distance condition over
\(\mathbb F_3\). We do not resolve the entire class-two case or the
general conjecture. The results have undergone two independent internal
AI mathematical reviews, not external peer review. No claim of absolute
priority is made.

## 1. Statement and previous work

For a finite group \(G\) and an inverse-closed generating set
\(S\subseteq G\setminus\{1\}\), the undirected Cayley graph has vertices
\(G\) and edges \(\{g,gs\}\) for \(g\in G\), \(s\in S\). It is
*geodetic* if between any pair of vertices there is precisely one
shortest path. Equivalently, each \(g\in G\) is represented by a unique
shortest word over the alphabet \(S\). Write \(\ell(g)\) for that word's
length.

Federici [1, Conjecture 6] conjectured that each finite geodetic Cayley
graph is a complete graph or an odd cycle. Elder, Piggott, Stober, Thumm
and Weiß [2] study this conjecture, denoting it Conjecture A. Their
Theorem B and the discussion following it report verification for all
groups of order at most \(1024\), all even orders at most \(2014\), all
simple groups of order at most \(5000\), and \(S_7\). Their Theorems C
and D and Sections 3--5 give numerous theoretical restrictions,
including the exclusion of groups with even-order center, groups with
an abelian subgroup of index two, numerous nilpotent groups, and
groups with commutativity degree greater than \(11/32\). The abelian
case is already due to Georgakopoulos, as recorded in [1, Proposition
10]. In the nilpotency-class-two case, [2, Proposition 5.13 in
arXiv version 3] reduces all remaining counterexamples to special
\(3\)-groups of exponent \(9\) with center not isomorphic to \(C_3\).

Here are additional necessary conditions in that remaining case.

**Theorem 1.** Suppose that \(G\) is finite of nilpotency class two,
\(S\) is an inverse-closed generating set not containing \(1\), and
\(\operatorname{Cay}(G,S)\) is geodetic but not complete. By the cited
reduction it is a special \(3\)-group of exponent \(9\). Put
\[
 W=Z(G)=G'=\Phi(G),\qquad V=G/Z(G),\qquad
 m=\dim_{\mathbb F_3}W,\quad r=\dim_{\mathbb F_3}V,
 \qquad N=\frac{3^m-1}{2}.
\]
Here \(G'\) is the commutator subgroup, \(\Phi(G)\) is the Frattini
subgroup, and \(W,V\) are elementary abelian \(3\)-groups.

There are \(N\) inverse pairs of generators of order \(9\) and,
for some \(e\in\{0,1\}\), \(e\) inverse pairs of generators of order
\(3\). This generator count is already implicit in the cited work
(and explicit in [2a, Proposition 5.14(ii)]); we rederive it for use in
the proof. Choose one generator \(s_i\) from each inverse pair and
write \(v_i=s_i Z(G)\) in \(V\), for \(i=1,\ldots,L=N+e\).
Define the surjective linear map
\[
 T:\mathbb F_3^L\longrightarrow V,\qquad T(\mathbf e_i)=v_i,
 \qquad K=\ker T,\qquad k=\dim K=L-r.
\]
Here \(\mathbf e_i\) are the standard coordinate vectors. Then:

1. \(m\) is odd (in particular \(m\geq3\)).
2. Every nonzero vector of \(K\) has Hamming weight at least \(5\).
3. The ranks satisfy
\[
             2m\leq r,\qquad 5k\geq N-e,
 \qquad\text{so}\qquad
 2m\leq r\leq N+e-\left\lceil\frac{N-e}{5}\right\rceil.
\]

The theorem excludes all remaining special exponent-\(9\) groups with
even \(m\), and further excludes small and large quotient ranks. In
particular, without knowing \(e\), a necessary upper bound for a
counterexample is
\[
        r\leq N+1-\left\lceil\frac{N-1}{5}\right\rceil.
\]
The separate generator count is not our new claim. The new restrictions
are the parity, the absence of short projected relations, and the
rank bounds. They do not exclude all odd-\(m\) special groups.

## 2. Algebra and metric facts used below

We cite the numbering of arXiv:2406.00261v3 throughout; the final
journal article has some different numbering in Section 3. In the
class-two counterexample considered in Theorem 1, Proposition 5.13 of
[2] gives the asserted structure, and its proof gives that \(W\) and
\(V\) are elementary abelian \(3\)-groups. We assume this structure
throughout the rest of the argument.

Use additive notation for \(V\) and \(W\), and multiplicative notation
in \(G\). Write \(v_x=xZ(G)\). A central factor denoted by an additive
expression in \(W\) means the corresponding product in \(G\). The maps
\[
 c:V\longrightarrow W,\quad c(v_x)=x^3,\qquad
 B:V\times V\longrightarrow W,\quad B(v_x,v_y)=[x,y]
\]
are respectively linear and alternating bilinear. We write
\(c_x=c(v_x)\), \(B(x,y)=B(v_x,v_y)\). Indeed the commutators are central
of exponent dividing \(3\); the class-two formula for \((xy)^3\)
therefore gives \(x^3y^3\), and changing a lift by a central element
does not affect either map. The convention for the commutator is
\([x,y]=x^{-1}y^{-1}xy\), so \(y^{-1}xy=x[x,y]\) and
\(yx=xy[x,y]^{-1}\).

Since the Cayley graph is noncomplete, Corollary 3.8 of [2] excludes
central generators. Theorem 3.21 of [2] states that the unique
geodesic of each nonidentity central element is a constant power of
a generator whose exponent is its order in \(G/Z(G)\), and that all
such geodesic lengths agree. Here that order is \(3\). Thus every
nonzero element of \(W\) has length \(3\), and for
\[
          \Delta=\{x\in S:x^3\neq1\}
\]
the cubic map \(x\mapsto c_x\) is a bijection
\(\Delta\to W\setminus\{0\}\). In particular \(\Delta\) is inverse-closed,
consists of the order-\(9\) generators, and has \(3^m-1=2N\) elements.
We refer to these generators as roots. The remaining generators have
order \(3\); write \(U=S\setminus\Delta\).

We will use two further previously proved facts from [2]:
Lemmas 5.11 and 5.12 imply

- if \(x,y\in S\) and at least one belongs to \(\Delta\), then
  \(B(x,y)=0\) holds only when \(y\in\{x,x^{-1}\}\);
- for \(x\in S\), \(y_1,y_2\in S\setminus\{x,x^{-1}\}\) and
  \(y_1\in\Delta\), equality \(B(x,y_1)=B(x,y_2)\) implies
  \(y_1=y_2\).

The first statement also holds in the indicated converse direction
because an element commutes with itself and its inverse. The condition
that one of the two compared letters is a root in the second statement
is important; we use it explicitly below. These facts are due to [2].

We also use the flat-coset lemma [2, Lemma 3.18]: if \(g\) commutes with
\(a\in S\) and does not lie in \(\langle a\rangle\), then every point of
\(g\langle a\rangle\) has the same length as \(g\). This is the
noncyclic-coset case of the cited lemma and is the only case we need.

**Generator count.** Let \(u\in U\), if such a generator exists.
By the two commutator facts, \(x\mapsto B(u,x)\) maps \(\Delta\)
bijectively onto \(W\setminus\{0\}\). It follows that all elements of
\(U\) commute with \(u\): otherwise a second generator would have the
same nonzero commutator value as a root, contradicting injectivity.
Thus \(U\) is pairwise commuting. Moreover \(U\cup\{1\}\) is an
elementary abelian subgroup: products within one inverse pair stay in
that set, and two generators from distinct inverse pairs in \(U\)
generate a complete subgroup by [2, Corollary 3.10]. They commute and
have order three, so every nonidentity element of that subgroup has
order three and belongs to \(U\). This proves closure; inversion
preserves \(U\).

For a fixed root \(x\), the values of \(B(x,y)\) for
\(y\in\Delta\setminus\{x,x^{-1}\}\) are distinct nonzero values,
numbering \(3^m-3\). Any \(y\in U\) must give another nonzero value
distinct from these, by the two old lemmas. There are only two unused
values in \(W\setminus\{0\}\). On the subgroup \(U\cup\{1\}\),
the homomorphism \(y\mapsto B(x,y)\) has trivial kernel, again by
Lemma 5.11. Hence that subgroup has at most three elements, giving
\(U=\varnothing\) or \(U=\{u,u^{-1}\}\). This rederives the order-three
generator restriction already given in [2a, Proposition 5.14(ii)].

**Consequence.** From now on, for each \(x\in S\), distinct
\(y_1,y_2\in S\setminus\{x,x^{-1}\}\) cannot have the same
nonzero commutator value with \(x\). If either is a root this is
the cited Lemma 5.12. Otherwise they are the two elements
\(u,u^{-1}\) just identified, and their nonzero commutator values
are opposites, hence distinct in characteristic three. This
is the injectivity consequence used in the rest of the proof.

For future use, projection from \(S\) to \(V\) is injective: if
\(x\neq y\) have \(v_x=v_y\), then \(x^{-1}y\) is a nonidentity
central element of length at most two, impossible. No generator
projects to zero.

## 3. Short words in a generator fiber

Fix \(x\in S\) and a nonzero \(z\in W\). The only possible length-at-most-two
point \(xz\) in its fiber \(xW\setminus\{x\}\) is \(x^{-2}\) when
\(x\in\Delta\). To see this, if \(xz\) has a representative of length
at most two, prepending \(x^{-1}\) to it represents \(z\) in length
at most three. The unique geodesic of \(z\) must consist of three
copies of one letter. Thus that letter is \(x^{-1}\), forcing
\(z=-c_x\) in \(W\), and \(xz=x^{-2}\). If \(x\) is a root, this
exceptional point indeed has length two, because \(x^{-3}\) has
length three. If \(x\in U\), it cannot occur at all, since \(c_x=0\)
and \(z\neq0\). Also, \(x\) itself is the only length-one element in
its fiber by the projection injectivity above.

Whenever \(z\notin\langle c_x\rangle_{\mathbb F_3}\), it is a nonzero
central element outside \(\langle x\rangle\). Hence the cited
flat-coset lemma gives \(\ell(xz)=3\). We do **not** assert that
\(\ell(x^4)=3\); this latter element has a central shift in
\(\langle c_x\rangle_{\mathbb F_3}\).

For \(y\in S\setminus\{x,x^{-1}\}\) with a nonzero commutator,
\[
             y^{-1}xy=x B(x,y).
\]
When \(B(x,y)\neq-c_x\), the previous length-at-most-two restriction
shows that \(y^{-1}xy\) is its unique geodesic, of length three.
This provides specific geodesics at the nonzero central shifts
covered by the commutator map, with the single possible exception
\(-c_x\) at a root.

We next record a triangle restriction. No triangle can contain an
edge labelled by a root \(x\). Translate the triangle so that it
consists of \(1,x,y\) with \(y\in S\) and \(t=x^{-1}y\in S\).
Neither \(y\) nor \(t\) lies in \(\{x,x^{-1}\}\): \(y=x\) or
\(t=x^{-1}\) makes the triangle degenerate; the two other cases
would require \(x^{-2}\) or \(x^2\) to belong to \(S\), contrary
to the length-two property of both squares of roots. But
\(B(x,y)=B(x,t)\), a nonzero value, and \(y\neq t\).
This contradicts the commutator injectivity. In particular, any
two-letter word with a root letter and no adjacent inverse pair
represents an element of length exactly two. Its two letters,
if it is a geodesic, form the unique geodesic.

## 4. No projected relation with at most four coordinates

Choose one representative \(s_i\) of every inverse pair, as in
Theorem 1. We have \(L=N+e\); its projections span \(V\) because
\(S\) generates \(G\). The nonzero vectors \(v_i\) are all distinct
up to sign. We prove that no nonzero vector in \(K\) can have
Hamming weight at most four, where a vector's weight counts its
nonzero coordinates (not occurrences in a word).

Weight one or two is already impossible by the nonzero and
distinct-up-to-sign projection. For weight three, orient each
representative by its coefficient \(+1\) or \(-1\). A hypothetical
relation then has the form \(v_a+v_b=v_x\) with \(a,b,x\) from three
distinct inverse pairs. At least one of \(a,b\) is a root, since
there is at most one nonroot pair. Thus \(ab\) and \(ba\) are
distinct length-two elements; they both lie in the fiber \(xW\).
Section 3 shows that this fiber contains at most one element of
length two. This is impossible.

For weight four, once more orient each representative using its
coefficient, and write the relation as
\[
                  v_a+v_b+v_d=v_x,
\]
where \(a,b,d,x\) all have distinct inverse-pair types and \(x\) is
a root. The latter is possible since there is at most one nonroot
pair. Denote the three commutators by
\[
             p=B(a,b),\qquad q=B(a,d),\qquad t=B(b,d).
\]
They are nonzero, and no two lie on the same one-dimensional
subspace of \(W\). Indeed two of the commutators share a generator;
equality up to sign would contradict the commutator injectivity
for that generator on the other two distinct inverse-pair types.
The only nonzero scalars in \(\mathbb F_3\) are \(1,-1\).

Every permutation of the three letters \(a,b,d\) is a word of length
three representing a point in \(xW\). Relative to the value of
\(abd\), their central shifts, in some order, are
\[
                 0,\ -p,\ -t,\ -p-q,\ -q-t,\ -p-q-t .
\]
These have at least five distinct values. Multiplying by \(-1\)
if desired, the only possible equalities between distinct displayed
expressions are \(0=p+q+t\), \(p=q+t\), and \(t=p+q\).
Indeed all the other potential equalities would contradict a
nonzero or nonparallel hypothesis. No two of these three equalities
can hold at once: they would force one of \(2p,2q,2t\) to vanish.
The characteristic is three and all three vectors are nonzero.
So at most one identification occurs.

On the other hand, at the root \(x\), the conjugation words from
Section 3 already occupy the unique geodesics for all nonzero
central shifts in the commutator image except possibly \(-c_x\).
The image on \(\Delta\setminus\{x,x^{-1}\}\) omits at most two
nonzero values in \(W\), and including \(U\) does not enlarge the
omission. None of the six three-letter permutations can equal one
of these conjugation words as a sequence of letters, since their
letters have three distinct inverse-pair types. They cannot
represent an element with a different unique geodesic of length
three. Their only remaining possible values are \(x\), \(x^{-2}\)
and the at most two omitted shifts of the fiber, totaling at most
four. This contradicts the five distinct values just found.
It is immaterial for this argument whether one of the omitted
fiber elements has length four.

This proves the weight bound in Theorem 1.

## 5. Missing commutator colors and parity

In this section \(c_x\) for a root \(x\) is always nonzero.
Use the one-dimensional subspaces of \(W\) as colors, so there
are \(N\) colors. Identify a root inverse pair with the projective
color \(\langle c_x\rangle_{\mathbb F_3}\), bijectively, since the
cube map is a bijection on \(\Delta\).

Color the edges of the abstract complete graph on the \(N\) root
inverse pairs by
\[
                \operatorname{color}(\{x,y\})
                         =\langle B(x,y)\rangle_{\mathbb F_3}.
\]
This is well-defined under replacing either representative by its
inverse. All colors are nonzero and colors incident to the same
vertex are different by the two old commutator facts. There are
\(N-1\) incident edges at each vertex and \(N\) available colors,
so each vertex misses precisely one color.

We show that each color is missed at precisely one vertex, in both
possible generator-count cases.

**Case \(e=1\).** Write \(U=\{u,u^{-1}\}\). The missing color at
root \(x\) is \(\langle B(x,u)\rangle_{\mathbb F_3}\) by injectivity:
both signs of each other root's commutator value are already used,
and the values from \(u,u^{-1}\) are distinct nonzero values not
used there. The bijection \(x\mapsto B(u,x)\) on \(\Delta\) proved
in Section 2 induces a bijection of the root inverse pairs with
the \(N\) colors. Hence each color is missed once.

**Case \(e=0\).** We claim that the missing color at \(x\) is
its own cube color \(\langle c_x\rangle_{\mathbb F_3}\).
Suppose instead a nonzero omitted commutator value \(z\) lies
outside that line. By Section 3, \(xz\) has length three.
Take its geodesic word \(w\) of length three, and let
\(\omega(w)\in\mathbb F_3^L\) be its signed coordinate-count
vector (each occurrence of \(s_i\) contributes \(+1\) in the
\(i\)-th coordinate, each occurrence of \(s_i^{-1}\) contributes
\(-1\)). Orient signs so that \(x=s_i\). Since
\(T(\omega(w))=v_x\), the vector
\(\omega(w)-\mathbf e_i\in K\) has weight at most four.
Section 4 gives \(\omega(w)=\mathbf e_i\).

A word of length three with that count vector is either wholly
in the inverse pair of \(x\) or has one occurrence of \(x\) and
a cancelling inverse pair of a different generator. To check this
explicitly, any other type present must have total signed count
\(0\) modulo three; it must occur twice with opposite signs, or
three times with the same sign. The latter leaves no occurrence
of \(x\), which is impossible. In the first alternative (all
letters of type \(x\)), the word evaluates to \(x\): its integer
exponent is among \(-3,-1,1,3\), and only \(1\) is congruent to
\(1\) modulo three. In the second alternative the word evaluates
either to \(x\) or to a conjugate of \(x\) by a generator.
The corresponding nonzero central shift would occur as a
commutator value, contrary to its choice as omitted. This
contradiction proves the missing-color claim. The argument uses
the flat-coset lemma only for \(z\) outside the cube line, and
does not require \(\ell(x^4)=3\).

The projective cube colors of the roots are all different, so
again each color is missed precisely once. In either case, the
edges of any one color form a matching covering exactly \(N-1\)
vertices of the abstract complete graph, because each other
vertex has exactly one incident edge of this color. Therefore
\(N-1\) is even. The equality \(N=(3^m-1)/2\) now implies that
\(m\) is odd: \(3^m\equiv3\pmod4\) if \(m\) is odd and
\(3^m\equiv1\pmod4\) if it is even. This proves the parity
restriction. In particular, the all-root case is not itself
excluded when \(m\) is odd.

## 6. Lower bound for the quotient rank

The weight restriction on \(K\) implies that all vectors in
\(\mathbb F_3^L\) of Hamming weight zero, one or two have distinct
images under \(T\). Indeed the difference of two such vectors has
weight at most four. This count includes the possible order-three
inverse pair without any change. Thus
\[
 3^r\ \geq\ 1+2L+4\binom L2\ =\ 1+2L^2
          \ \geq\ \frac{3^{2m}-2\cdot3^m+3}{2}.
\]
For \(m\geq2\) the final expression is strictly larger than
\(3^{2m-1}\): writing \(w=3^m\), its difference from \(w^2/3\)
is \((w-3)^2/6>0\). Since \(r\) is an integer, \(r\geq2m\).

## 7. Upper bound for the quotient rank

The upper bound uses two further consequences of the word
geometry. For roots \(a,b\) from distinct inverse pairs, write
\[
 \alpha=c_a,\quad \beta=c_b,\quad
 h=B(a,b),\quad D=\langle h\rangle_{\mathbb F_3}.
\]
Here \(h\neq0\), and \(\alpha,\beta\) are nonparallel by the
cubic bijection.

**Lemma 2.** Neither \(\alpha+\beta\) nor \(\alpha-\beta\) belongs
to \(D\).

*Proof.* In the fiber with projection \(v_a+v_b\), compare the
three permutations of \(a^{-1},a^{-1},b\) and the three
permutations of \(a,b^{-1},b^{-1}\). The first set of products is
the translate of the central affine line \(-\alpha+D\) by
\(ab\). Indeed \(a^{-2}=a(-\alpha)\), and moving \(b\) across
the two copies of \(a^{-1}\) changes the central component by
the three different multiples of \(h\). Similarly the second
set of products is \(ab(-\beta+D)\). If
\(\alpha-\beta\in D\), the two sets coincide. Their three
elements each have two different three-letter representatives,
since the two multisets of letters are different. Geodeticity
forces each of the three elements to have length at most two.

However there are at most two elements of length at most two in
this fiber. To see this, any representative word of length at most
two must have signed count vector exactly that with a \(+1\)
at the types of \(a,b\) and zero elsewhere (orienting the signs
by \(a,b\)). Otherwise subtracting that vector would give a
nonzero vector of \(K\) of weight at most four. The only such
words of length at most two are \(ab,ba\). This contradicts the
three elements just found. Thus \(\alpha-\beta\notin D\).
Replacing \(b\) by \(b^{-1}\) changes \(\beta,h\) by a sign,
leaving \(D\) unchanged, and establishes
\(\alpha+\beta\notin D\). This proves the lemma.

Call a root coordinate \(i\) *clean* if it is outside the support
of every vector in \(K\) of weight at most five. Otherwise call it
nonclean. These terms are just definitions for the following
argument.

**Lemma 3.** If at least one coordinate of a pair of distinct root
types \(a,b\) is clean, then
\[
                  D=\langle c_a\rangle_{\mathbb F_3}
                    \quad\text{or}\quad
                  D=\langle c_b\rangle_{\mathbb F_3}.
\]

*Proof.* Suppose the coordinate of \(a\) is clean. The six
permutations of two copies each of \(a,b\) all have length four.
Their inversion counts relative to \(aabb\) are \(0,1,2,2,3,4\).
Swapping adjacent different letters changes the central component
by a signed copy of \(h\); thus, modulo three, each value occurs
twice in the above list. The three distinct elements represented
in this way are all of length at most three, for otherwise each
would have two different shortest words of length four. Relative
to \(a^{-1}b^{-1}\) they are exactly
\[
                    \alpha+\beta+D ,
\]
because \(a^2b^2=a^{-1}b^{-1}(\alpha+\beta)\).

We classify possible words of length at most three in the fiber
with projection \(-v_a-v_b\), under the clean-coordinate
assumption. With signs oriented by the chosen \(a,b\), such a word
\(w\) has
\[
       \omega(w)+\mathbf e_a+\mathbf e_b\in K
\]
of weight at most five; here \(\mathbf e_a,\mathbf e_b\) denote
the unit coordinates of the two respective inverse pairs.
Cleanliness implies \(\omega(w)_a=-1\) in \(\mathbb F_3\).
If only one occurrence of the type of \(a\) appears, it is
\(a^{-1}\), and the remaining at most two letters project to
\(-v_b\). Their signed count vector must equal
\(-\mathbf e_b\) by the weight bound on \(K\). They are consequently
\(b^{-1}\) or the pair \(b,b\). If exactly two occurrences of the
type of \(a\) appear, they must both be \(a\); the remaining
letter projects to \(-v_b\) and is \(b^{-1}\) by injectivity.
Three occurrences of the type of \(a\) cannot project to
\(-v_a-v_b\) (the other type is distinct up to sign and nonzero).
No occurrence would violate the required coefficient. Thus the
possible multisets are
\[
        \{a^{-1},b^{-1}\},\qquad
        \{a^{-1},b,b\},\qquad
        \{a,a,b^{-1}\}.
\]
Their values, relative to \(a^{-1}b^{-1}\), lie respectively in
\(D\), \(\beta+D\), \(\alpha+D\). The two latter families have
three permutations each, but the inclusion in the indicated
central lines alone is enough.

It follows that the line \(\alpha+\beta+D\) of three elements of
length at most three meets one of those three lines. Cosets of
\(D\) are either disjoint or equal, so one of
\(\alpha+\beta,\alpha,\beta\) is in \(D\).
Lemma 2 excludes the first. The latter two are nonzero, forcing
the asserted equality of lines. This proves Lemma 3.

We now count clean coordinates using the proper coloring on the
\(N\) root vertices from Section 5.

If \(e=0\), each vertex misses its own cube color, so no edge can
have the cube color of either endpoint. Since \(N\geq4\) for
\(m\geq2\), any clean root would have an incident edge to a
distinct root, which by Lemma 3 is impossible. Thus all \(N\)
root coordinates are nonclean.

If \(e=1\), any root vertex has at most one incident edge of its
own cube color, by properness of the coloring. Hence there are at
most \(N\) edges of the complete graph on the root vertices
having the cube color of an endpoint. (The two endpoints' cube
colors are different, so each such edge has only one possible
endpoint to charge.) If there were two clean root vertices,
all \(2N-3\) edges incident to at least one of them would have an
endpoint's cube color by Lemma 3. Since \(2N-3>N\) for \(N\geq4\),
this is impossible. Thus at least \(N-1\) root coordinates are
nonclean.

Finally let \(K_5\) be the subspace of \(K\) spanned by its vectors
of weight at most five. Choose a basis of \(K_5\) from among
these vectors; each has support of size at most five and the
basis has at most \(k\) members. Any coordinate outside the union
of their supports vanishes on all of \(K_5\). Hence the number
of nonclean root coordinates is at most \(5k\). Combining the two
cases gives \(5k\geq N-e\), proving the upper bound in Theorem 1.

## 8. Scope and verification

The new conclusions are necessary conditions for a noncomplete
geodetic Cayley graph of a finite class-two group. Combined with
the previously established Proposition 5.13, they exclude even
center rank in the only remaining group family and give both
rank restrictions for odd center rank. They also identify
a linear code associated with any candidate whose minimum nonzero
weight is at least five. No claim is made that these conditions
are sufficient or that all remaining odd center ranks are
excluded. In particular the argument does not resolve all
nilpotency class two or the full Federici conjecture.

The accompanying standard-library Python file checks the finite
algebra used in the proof: the six permutation shifts over small
ternary vector spaces, the multiplicities of four-letter
permutations, the signed-count classifications, the affine-line
identities for repeated-word collisions, and the rank/parity
arithmetic. These are regression checks for the identities and
small cases, not a group enumeration or a computational proof of
the theorem. The proof above uses the algebraic statements in
arbitrary dimension.

## References

[1] B. Federici, *Interactions between large-scale invariants in
infinite graphs*, doctoral thesis, University of Warwick, 2017.
Conjecture 6, printed p. 55; Proposition 10 for the abelian case
credited to A. Georgakopoulos.
[Institutional thesis PDF](https://wrap.warwick.ac.uk/id/eprint/108882/1/WRAP_Theses_Federici_2017.pdf).

[2] M. Elder, A. Piggott, F. Stober, A. Thumm and A. Weiß,
*Finite groups with geodetic Cayley graphs*, Experimental Mathematics,
501--524, published online 7 May 2025.
DOI: [10.1080/10586458.2025.2486403](https://doi.org/10.1080/10586458.2025.2486403).
We use the theorem numbering of
[arXiv:2406.00261v3](https://arxiv.org/pdf/2406.00261v3), 17 March
2025, especially Corollaries 3.8 and 3.10, Lemma 3.18, Theorem 3.21,
Lemmas 5.11--5.12 and Proposition 5.13. In the journal version,
the corresponding flat-coset lemma and central-geodesic theorem
are numbered 3.19 and 3.22.

[2a] The first preprint version of [2],
[arXiv:2406.00261v1](https://arxiv.org/pdf/2406.00261v1),
Proposition 5.14(ii), printed p. 17, already gives the restriction
on the subgroup generated by order-three generators. Our short
rederivation of the generator count in Section 2 is included to
make its later use explicit, not as a new result.
