---
title: "Two quantitative cases of Frid's conjecture on prefix palindromic length"
subtitle: "Power-free automatic words and positive-entropy stationary ergodic sources"
date: "2 January 2027"
---

## Abstract

Frid conjectured in 2019 that the maximum prefix palindromic length of an infinite power-free word grows at least logarithmically, with a uniform exponential first-hitting bound depending only on the forbidden power. We prove an exponential first-hitting bound for every power-free automatic word, with a constant allowed to depend on the word (or its automaton and base). The key is that the language of low digits of sufficiently long palindrome centers, conditional on a state of a finite automaton, is regular and slender. Its periodic-loop description gives a digit-transition potential that changes by a bounded amount at every palindromic cut. In a different direction, we prove an eventual linear lower bound almost surely for any stationary ergodic finite-alphabet source of positive entropy, without a power-freeness assumption. A block code with reversal-symmetric lengths compresses the first halves of palindrome factors; phase averaging and the ergodic theorems give the contradiction to positive entropy. In particular this second result applies to positive-entropy sources supported on power-free words. These results do not resolve the unrestricted deterministic conjecture or its uniformity requirement.

## 1. Definitions, question and results

Let \(\mathcal A\) be a finite alphabet and \(u=u_0u_1\cdots\) an infinite word. All letter indices start at zero. For cuts \(0\leq x\leq y\), write \(u[x:y]\) for the half-open factor of length \(y-x\). The palindromic length \(\operatorname{PL}(w)\) of a finite word is the smallest number of nonempty palindromes concatenating to \(w\); the empty word has length zero. Set

\[
P_u(n)=\operatorname{PL}(u[0:n]),\qquad
S_u(k)=\min\{n\geq0:P_u(n)=k\},
\]

taking the minimum to be infinity if the set is empty. A word is \(p\)-power-free if no factor is a concatenation of \(p\) copies of the same nonempty word, where \(p\) is an integer at least two.

Frid [1, Conjecture 2, p. 2] asks whether every infinite \(p\)-power-free word satisfies

\[
\limsup_{n\to\infty}\frac{P_u(n)}{\ln n}>0.
\tag{1}
\]

The conjecture also states an exponential first-hitting estimate \(S_u(k)\leq C^k\), with \(C\) depending only on \(p\). We distinguish the latter all-word uniformity assertion from a word-specific positive limsup. We will not assume one implies the other with a uniform constant.

The earlier proof of Frid, Puzynina and Zamboni [2, Lemmas 3--4 and Theorem 1] bounds the number of palindromes starting at a fixed position, of length at most \(N\), by a logarithmic function of \(N\) via the multiplicative spacing of their lengths. Counting decompositions then proves unboundedness; its quantitative scale for the maximum prefix length is of order \(\ln N/\ln\ln N\) (as a lower bound). General unboundedness for all aperiodic words, the earlier nonquantitative conjecture, was settled by Rukavicka [3]. The quantitative question was restated by him in [4, preprint Conjecture 1.3], and his later density result [5] compares record-attaining prefixes with palindromic prefixes, not their growth rates. The particular words solved in [1, 6, 7] and more recent publicly reported specific-word results are prior work; see Section 6 below.

Here are our two conclusions.

**Theorem A.** Suppose \(u\) is \(b\)-automatic in some integer base \(b\geq2\), and \(p\)-power-free for some \(p\geq2\). Then there is \(C_u>1\) such that

\[
S_u(k)\leq C_u^k\quad(k\geq1).
\tag{2}
\]

In particular, (1) holds. The constant in (2) may depend on \(b\) and the finite automaton, and is not asserted to depend only on \(p\).

Here \(b\)-automatic means that a deterministic finite automaton with output reads the base-\(b\) digits of \(n\) and outputs \(u_n\). We can take the input from most significant to least significant digit and use arbitrarily many leading zeros by modifying the automaton to ignore initial padding.

**Theorem B.** Let \(\mu\) be a stationary ergodic probability measure on \(\mathcal A^{\mathbb N_0}\) of strictly positive entropy rate \(h\) (measured in bits). There is \(\delta_\mu>0\) such that for \(\mu\)-almost every word \(u\),

\[
P_u(n)>\delta_\mu n\qquad\text{for all sufficiently large }n.
\tag{3}
\]

No power-free hypothesis is needed in Theorem B. In particular, if \(\mu\) is supported on \(p\)-power-free words, the corresponding typical infinite words satisfy (1). These two results have very different hypotheses: automata provide deterministic structure, whereas Theorem B concerns typical words of a positive-entropy source. Neither bounds all individual power-free words.

## 2. A sparse language of palindrome centers

Throughout this section \(u\) is as in Theorem A. Use the doubled cut center \(c=x+y\) of a palindromic factor \(u[x:y]\). Its letter reflection is \(R_c(i)=c-1-i\), not \(c-i\).

**Lemma 1 (center separation).** If \(c,c'\) are distinct doubled centers of palindromes of lengths at least \(L\), where \(L\) is a positive integer, then \(|c-c'|>L/p\).

*Proof.* Write \(c'=c+d\), \(d>0\), and let \(I,J\) be the two half-open intervals of letter indices. The reflected interval \(R_c(J)\), as a half-open interval of integers, has length \(|J|\) and doubled cut center \(c-d\). Thus \(I\cap R_c(J)\) consists of at least \(L-d\) consecutive integers if \(d\leq L\): the two interval lengths are at least \(L\) and their centers are distance \(d/2\) apart. For example the intersection length is at least \(L-d/2\) before weakening to \(L-d\). On this intersection both successive reflections apply, giving

\[
u_i=u_{R_c(i)}=u_{R_{c'}(R_c(i))}=u_{i+d}.
\]

If \(d\leq L/p\), these equalities hold on at least \((p-1)d\) consecutive positions. The factor of length \(pd\) starting at the first of those positions is then made of \(p\) identical length-\(d\) blocks, a contradiction. \(\square\)

Consequently, in each interval \([a b^k,(a+1)b^k)\) there are at most \(p+1\) different doubled centers of palindromes with length at least \(b^k\). We use this loose bound uniformly for every integer \(a,k\geq0\).

**Lemma 2 (regular suffix languages).** There is a finite collection of slender regular languages of base-\(b\) digit strings such that every lower \(k\)-digit string of a doubled center \(c\) of a palindrome of length at least \(b^k\) belongs to one of these languages. Here slender means that the number of words of any specified length is bounded by one constant.

*Proof.* The following relation in \(c,t\) is recognizable by a finite automaton on pairs of simultaneously read base-\(b\) digit strings:

\[
\exists x,y\in\mathbb N_0:
\quad x+y=c,\quad y\geq x+t,\quad t>0,\quad
u[x:y]\text{ is a palindrome}.
\tag{4}
\]

Indeed, addition, order and the predicates \(u_i=a\) for \(a\in\mathcal A\) are recognizable. The palindrome condition is the first-order formula asserting that for all \(i,j\in[x,y)\) with \(i+j+1=x+y\) one has \(u_i=u_j\). First-order closure under Boolean operations and projection gives (4); this is the standard logical method for automatic sequences, including the palindrome predicate in Schaeffer and Shallit [8, Section 4]. Leading-zero padding can be freely allowed for all representations. Equivalently, ordinary synchronous addition is recognizable by a carry automaton (and its reversal for most-significant-first reading), and existential quantification is projection followed by determinization. All quantified positions in (4) can be restricted to be at most \(c\), so the same padded width suffices.

Intersect (4) with the regular predicate that the \(t\)-coordinate is a power of \(b\), whose padded representations are \(0^*10^*\). Take a deterministic recognizing automaton \(M\) on equal-width padded pairs, accepting the relation for any sufficient common width. For an input \((c,b^k)\), split the pair of strings just after the \(1\) on the second tape. The remaining \(k\) digits of that tape are zeros. Let \(Q\) be the finite set of states which can be reached immediately after prefixes of paired digits of the form \((\alpha,0^{|\alpha|-1}1)\), where \(\alpha\) is any nonempty digit string. For \(q\in Q\), define

\[
\mathcal L_q=\{v:\text{starting in }q,\ (v,0^{|v|})
                  \text{ leads to an accepting state of }M\}.
\tag{5}
\]

This is a regular language over the digit alphabet. Fix one witnessing prefix \(\alpha\) for each such \(q\). For any \(v\in\mathcal L_q\) of length \(k\), the complete padded input

\[
(\alpha v,\ 0^{|\alpha|-1}10^k)
\]

is then accepted. Its integer coordinates are
\((\operatorname{val}_b(\alpha)b^k+\operatorname{val}_b(v),\,b^k)\).
Different \(v\)'s of the same length give different centers inside one interval of width \(b^k\). Lemma 1 bounds their number by \(p+1\). The witness prefix is fixed once, not chosen according to \(k\). Thus each \(\mathcal L_q\) is slender. Conversely, every accepted pair splits in some state \(q\in Q\), so the corresponding lower \(k\) digits belong to \(\mathcal L_q\). This includes \(k=0\) and centers whose representations use leading zeros. \(\square\)

## 3. The regular-language structure and a digit potential

The following characterization is classical (see the history and original references in Ilie, Rozenberg and Salomaa [9, pp. 77--78], and the polynomial-density generalization by Szilard et al. [10]). We give the short automaton argument to make the application precise.

**Lemma 3 (slender regular languages).** A slender regular language is a finite union of finite sets and languages \(a v^* z\), with fixed words \(a,v,z\) and \(v\) nonempty.

*Proof.* Trim a deterministic automaton for the language to states reachable from the start and from which an accepting state is reachable. Multiple labels on an edge are counted as different transitions. In a strongly connected component, if a state has two different outgoing transitions internal to that component, they have different labels. Complete each transition to a closed walk back to the state. By repeating the two closed walks to a common positive length, obtain two same-length walks whose first symbols differ. Concatenating an arbitrary sequence of these walks, between fixed start and accepting paths, gives exponentially many accepted words of a common length. This contradicts slenderness. Therefore each cyclic strongly connected component is a single directed cycle.

Nor can an accepting path traverse two different cyclic components. If their cycle lengths are \(l_1,l_2\), insert extra full cycles on fixed paths in each component, choosing \(j l_2\) extra cycles in the first and \((N-j)l_1\) in the second, for \(0\leq j\leq N\). The resulting paths have the same length but exit the first component at different times, so their state paths differ. Determinism gives distinct words. Slenderness again fails. Consequently any accepting path passes through at most one cyclic component. In the remaining acyclic part there are finitely many choices of path; with the entry and exit of a possible cyclic component fixed, the words are of the form \(a v^j z\) for \(j\geq0\). Paths without a cycle give finitely many words. \(\square\)

Apply Lemma 3 to the finitely many languages in (5). Choose a positive integer \(D\) divisible by all \(b^{|v|}-1\) for the finitely many nonempty loop words \(v\) in the resulting descriptions; if there are no loop words take \(D=1\). For a string \(a v^j z\), put \(l=|v|\), \(s=|z|\), \(A_0=\operatorname{val}_b(a)\), \(V_0=\operatorname{val}_b(v)\), and \(Z_0=\operatorname{val}_b(z)\). The positional value satisfies

\[
D\operatorname{val}_b(a v^j z)
=A b^{jl}+B,\qquad
A=D b^s A_0+\frac{D b^s V_0}{b^l-1},
\quad
B=D Z_0-\frac{D b^s V_0}{b^l-1}.
\tag{6}
\]

The integers \(A,B\) depend only on the fixed words, not on \(j\). For finite exceptional strings we have just a fixed integer value after multiplication by \(D\), which can be treated by setting \(A=0\).

Let \(K\) be a uniform upper bound on \(|A|+|B|\) for all these finitely many possibilities, possibly enlarged to at least \(1\). If \((c,b^k)\) satisfies (4), the lower \(k\)-digit string of \(c\) lies in one of these languages, so (6) implies that

\[
D c\bmod b^k\text{ is a sum of at most }K
\text{ signed powers of }b\text{ modulo }b^k .
\tag{7}
\]

Indeed a coefficient \(A\) or \(B\) is the sum of that many units of the appropriate sign. We do not need an optimal expression; any uniform finite \(K\) is sufficient.

For an integer \(N\geq0\) with base-\(b\) digits \(d_i(N)\), using all zeros above its representation, define

\[
T(N)=\sum_{i\geq0}[d_i(N)\ne d_{i+1}(N)].
\tag{8}
\]

The brackets denote an indicator. For \(k\geq0\), write \(T_k(N)\) for the number of unequal adjacent digits *internal* to the lower \(k\) digits, with \(T_0=T_1=0\). This is a function of \(N\bmod b^k\).

The elementary digit facts needed below are:

* Adding \(b^e\), \(e\geq0\), changes \(T\) by at most \(4\); subtracting does also when the result is nonnegative. In the addition, either one digit changes or a constant run of digits \(b-1\) becomes zeros and the next digit increases by one. All internal adjacencies of that run remain equal; only the adjacencies at its boundaries and next digit can change. Interpret subtraction by reversing the addition. The same bound applies to \(T_k\) under addition or subtraction of \(b^e\bmod b^k\): a carry past the top of the lower block is discarded, and \(e\geq k\) has no effect.
* Negating a residue modulo \(b^k\) changes \(T_k\) by at most \(4\). For \(k\geq1\), the result is the digitwise complement of the residue after subtracting \(1\), since \(b^k-1-(N-1\bmod b^k)\equiv-N\pmod{b^k}\). Complement preserves all equalities and inequalities between neighboring digits, and the subtraction costs at most \(4\). For \(k=0\) the count is zero.
* For \(k\geq1\), \(T(N)\) is the sum of \(T_k(N)\), \(T(\lfloor N/b^k\rfloor)\), and one indicator for the boundary between the two digit blocks. For \(k=0\) just the high term is needed.

These facts are valid even when all recorded lower digits are zeros or all are \(b-1\).

Now let \(u[x:y]\) be a nonempty palindrome and choose \(k\) by \(b^k\leq y-x<b^{k+1}\). Its doubled center \(c=x+y\) satisfies the recognizable relation (4) with \(t=b^k\). Put \(X=Dx\) and \(Y=Dy\). By (7),

\[
Y\equiv -X+Dc\pmod{b^k}.
\tag{9}
\]

Thus the lower internal count changes by at most \(4(K+1)\) using negation and signed-power additions. The two high quotients satisfy

\[
0\leq\left\lfloor\frac{Y}{b^k}\right\rfloor-
          \left\lfloor\frac{X}{b^k}\right\rfloor\leq Db+1.
\]

Their transition counts differ by at most \(4(Db+1)\), by successive additions of one. Including the possible joining boundary (or omitting it when \(k=0\)) proves the central estimate

\[
|T(Dy)-T(Dx)|\leq C,\qquad
C=4(K+1)+4(Db+1)+1.
\tag{10}
\]

Every palindrome decomposition of a prefix is a path of increasing cuts starting at \(0\). Since \(T(0)=0\), (10) implies

\[
P_u(n)\geq T(Dn)/C.
\tag{11}
\]

This inequality is deterministic for every prefix and does not rely on any assumption of ordinary digit statistics for the infinite word.

To obtain high values, take \(M_t\) to be the integer with base-\(b\) numeral \((10)^t\), for \(t\geq1\). Its internal digits alternate, with one extra transition to the leading zeros, so \(T(M_t)=2t\). With \(n_t=\lfloor M_t/D\rfloor\), successive subtractions of at most \(D-1\) units give \(T(Dn_t)\geq 2t-4(D-1)\). For any \(k\geq1\), choose

\[
t=\left\lceil\frac{Ck+4(D-1)}2\right\rceil.
\]

Then \(T(Dn_t)\geq Ck>0\), so \(n_t>0\), and \(P_u(n_t)\geq k\) by (11). Moreover \(n_t<b^{2t}\leq b^{Ck+4D+2}\). Since \(P_u(0)=0\) and successive prefix palindromic lengths differ by at most one (the old [1, Lemma 3], which follows by appending a single letter or deleting one letter from the last palindrome), the first hitting time satisfies

\[
S_u(k)\leq n_t\leq (b^{C+4D+2})^k .
\]

The witnesses tend to infinity as \(k\to\infty\), because \(P_u(n_t)\leq n_t\). This proves (2) and hence Theorem A.

## 4. A positive-entropy argument

We prove Theorem B now, without an automaticity or power-free assumption. We write \(\log_2\) for the logarithm in bits. Let \(H_l=H_\mu(u[0:l])\) denote the Shannon entropy of the length-\(l\) block distribution. The entropy rate of a stationary finite-alphabet process satisfies \(H_l/l\to h\). Assume \(h>0\).

For fixed \(l\geq2\) let \(\mu[v]\) be the probability of the cylinder with length-\(l\) word \(v\) at the beginning, and put

\[
q(v)=\frac{\mu[v]+\mu[v^R]}{2},\qquad
L(v)=\left\lceil-\log_2 q(v)\right\rceil\quad(q(v)>0).
\tag{12}
\]

Here \(v^R\) is reversal. The \(q(v)\)'s form a probability distribution and the lengths \(L(v)\) are symmetric under reversal. By the Kraft inequality they can be realized by a binary prefix-free code on the words with \(q(v)>0\). Fix one such code. Its mean length under \(\mu\) satisfies

\[
\mathbb E_\mu L(u[0:l])\leq H_l+2,
\tag{13}
\]

since \(q(v)\geq\mu[v]/2\) and rounding adds at most one. Words with \(\mu[v]=0\) cause no problem; with \(\mu\)-probability one every length-\(l\) factor of the realization has positive cylinder probability, by stationarity and countable additivity. The code and distribution are fixed for the source and block length, and need not be transmitted in the individual encodings.

**Lemma 4 (cost of encoding half a palindrome).** Consider a finite palindrome \(w\) of length \(m\), all of whose length-\(l\) factors have \(q>0\). If \(l\geq2\), the palindrome can be encoded from its first \(H=\lceil m/2\rceil\) letters, given \(m\), with at most

\[
\lceil\log_2 l\rceil+2l\lceil\log_2|\mathcal A|\rceil+
\frac1{2l}\sum_{i=0}^{m-l} L(w[i:i+l])
\tag{14}
\]

bits, where the sum is empty if \(m<l\).

*Proof.* The first half determines the full palindrome, including the central letter in the odd-length case. If \(H<l\), encode the half literally and include a fixed padding choice for its offset. Otherwise consider the \(l\) possible offsets of disjoint consecutive \(l\)-blocks wholly within the half \(w[0:H]\). Offset \(r\in\{0,\ldots,l-1\}\) starts at \(r,r+l,\ldots\), stopping before any block would exceed \(H\). Across all offsets each sliding length-\(l\) block in the half occurs exactly once. We can take an offset with sum of code lengths at most \(1/l\) times the sum of the sliding code lengths in the half.

Reflecting those sliding blocks in the palindrome gives reversed blocks, of the same code lengths by (12), all inside the full palindrome. Their starts are distinct from the starts in the first half: the first-half starts are at most \(H-l\), while the reflected starts are at least \(m-H\), with \(m-H>H-l\) when \(l\geq2\). Thus the sum on the half is at most half the sum on the whole palindrome, even for odd \(m\).

Transmit the chosen offset in \(\lceil\log_2 l\rceil\) bits, the at most \(2l\) fringe letters outside the disjoint blocks literally (each using \(\lceil\log_2|\mathcal A|\rceil\) bits), and then the block codes. Given \(m,l\) and the offset, the decoder knows both fringe lengths and the number of blocks and can parse their prefix-free codes. The symmetry reconstructs the full palindrome. The length bound is (14). The short-half case obeys the same bound. \(\square\)

The basic observation that a palindrome is determined by its first half is old and has been used in counting palindromic factorizations, for example by Ravsky [11, proof of Theorem 2] and in counting rich words [12, p. 3 in the author version]. The additional step here is the reversal-symmetric block source code and phase averaging, which give costs approaching the entropy rate of an arbitrary stationary ergodic source, rather than half the logarithm of the alphabet size.

### 4.1. Cost bound for a prefix

Suppose a length-\(n\) word \(W\) has a decomposition into \(J\geq1\) nonempty palindromes. For each \(W\), choose one optimal decomposition deterministically, for example the lexicographically first list of lengths. Thus \(J=\operatorname{PL}(W)\). A description of \(W\), given \(n\), consists of:

1. \(J\), in \(\lceil\log_2(n+1)\rceil\) bits;
2. the list of positive lengths summing to \(n\), represented by its rank among the \(\binom{n-1}{J-1}\) possible compositions, in \(\lceil\log_2\binom{n-1}{J-1}\rceil\) bits;
3. one encoding (14) for each palindrome in order.

The descriptions are injective: the decoder obtains the list of lengths, then recovers each first half from its offset, literal fringes and known number of prefix-coded blocks, and reflects the required letters. Unused integer bit patterns need not be assigned to a word.

For \(0<\delta<1/2\), when \(J\leq\delta n\), define

\[
B_l=\lceil\log_2 l\rceil+2l\lceil\log_2|\mathcal A|\rceil,\qquad
H_2(\delta)=-\delta\log_2\delta-(1-\delta)\log_2(1-\delta).
\]

The total description length is bounded by

\[
O(\log n)+nH_2(\delta)+\delta n B_l+
\frac1{2l}\sum_{i=0}^{n-l} L(W[i:i+l]).
\tag{15}
\]

Indeed, \(\binom{n-1}{J-1}\leq\binom n J\leq2^{nH_2(J/n)}
\leq2^{nH_2(\delta)}\). The sliding blocks that lie entirely inside one palindrome are a subset of those in the complete word, and all costs are nonnegative. Thus the sum in (15) can be enlarged to the full sliding sum. The \(O(\log n)\) term accounts only for the first field and integer rounding of the composition rank.

### 4.2. Typical prefixes do not admit cheap descriptions

Choose \(\eta>0\) and then \(l\geq2\) sufficiently large that

\[
\frac{H_l+2}{2l}<h-4\eta.
\]

This is possible since \(h>0\) and \((H_l+2)/(2l)\to h/2\). Fix these choices. Choose \(\delta\in(0,1/2)\) so small that \(H_2(\delta)+\delta B_l\leq\eta\). These constants depend only on the source and not on the realization.

The Birkhoff ergodic theorem applied to the bounded length-\(l\) code cost gives, for \(\mu\)-almost every \(u\), for all sufficiently large \(n\),

\[
\frac1n\sum_{i=0}^{n-l} L(u[i:i+l])
\leq \mathbb E_\mu L(u[0:l])+2l\eta.
\tag{16}
\]

The cost on blocks of zero probability can be set to zero when applying the theorem; they do not occur in almost every realization. By (13) and the choice of \(l\), the last term of (15), under (16), is at most \((h-3\eta)n\). After adding the other fields in (15), for all sufficiently large \(n\) the descriptions of prefixes with \(J\leq\delta n\), condition (16), and only supported blocks have length at most \((h-\eta)n\). The bound on the number of such words of length \(n\) is at most \(2^{(h-\eta)n+1}\), since distinct words have distinct binary descriptions of length at most that value.

The Shannon--McMillan--Breiman theorem for a stationary ergodic finite-alphabet source states that

\[
-\frac1n\log_2\mu[u[0:n]]\longrightarrow h
\quad\text{almost surely}.
\]

Thus for \(\mu\)-almost every realization, all sufficiently long prefixes have probability at most \(2^{-(h-\eta/2)n}\). Let \(E_n\) be the event that a prefix of length \(n\) has only supported blocks, satisfies (16), has \(J\leq\delta n\), and has this latter probability bound. For all sufficiently large \(n\),

\[
\mu(E_n)\leq 2^{(h-\eta)n+1}\,2^{-(h-\eta/2)n}
          =2^{1-\eta n/2}.
\]

The right side is summable. The first Borel--Cantelli lemma implies that almost every realization belongs to at most finitely many \(E_n\). Since the other three conditions hold eventually except possibly \(J\leq\delta n\), almost surely \(P_u(n)>\delta n\) for all sufficiently large \(n\). This proves Theorem B.

For comparison, Ravsky [11, 2003] already gives the counting inequality for binary words of length \(n\) and palindromic length \(J\), namely an upper bound \(2^{(n+J)/2}\binom{n-1}{J-1}\). This alone, with a small positive bound on \(J/n\), implies the almost-sure linear lower bound for the uniform binary iid source by Borel--Cantelli. That case, and its direct uniform-alphabet analogues, are not claimed as new. Theorem B instead treats arbitrary dependence and any positive entropy rate, which can be arbitrarily small.

## 5. Nonvacuity and exact finite regressions

For an illustration of Theorem A in which arbitrarily long palindromes occur, for each integer \(m\geq3\) define \(u_m(n)\) to be the number of digits \(1\) in the ternary expansion of \(n\), reduced modulo \(m\). This is 3-automatic by a finite digit counter. All prefixes of length \(3^r\) are palindromes: reversal of the index in this interval complements the \(r\) ternary digits, interchanging \(0\) and \(2\) and fixing \(1\). To check power-freeness, put \(v(n)=u_m(n+1)-u_m(n)\pmod m\). Carrying in base three gives

\[
v(3n)=1,\qquad v(3n+1)=-1,\qquad v(3n+2)=v(n).
\tag{17}
\]

These two fixed residues are different because \(m\geq3\).

If \(u_m\) contained a fifth power of a word of length \(P\geq1\), then on \(4P-1\) consecutive indices \(i\) one would have \(v(i)=v(i+P)\) by taking differences inside the power factor. Write \(P=3^r d\), \(3\nmid d\). Restrict these indices to \(i=3^r j+3^r-1\) and apply (17) \(r\) times. At least \(4d-1\geq3\) consecutive integers \(j\) then satisfy \(v(j)=v(j+d)\). Among any three consecutive integers all residues modulo three occur. If \(d\equiv1\pmod3\), take \(j\equiv0\), and if \(d\equiv2\pmod3\), take \(j\equiv1\); the two sides of the equality are then the opposite residues \(1,-1\). This is impossible. Thus all these words are 5-power-free, while having arbitrarily long palindromic prefixes. This is only an illustration of the proved general automatic-word statement, not a claimed new special-word classification.

The power-free application of Theorem B is also nonempty. For instance let \(X\) be the shift orbit closure of any of the preceding 5-power-free words. It is nonempty, compact and shift invariant, and all its elements are 5-power-free because the occurrence of a forbidden finite factor is an open cylinder condition. There is an invariant ergodic probability measure \(\nu\) on \(X\): take an invariant probability obtained from empirical shift averages and an ergodic component (or an extreme invariant probability). Take its product with the fair iid binary shift. That product is stationary and ergodic by the classical fact that the product of an ergodic system and a mixing Bernoulli shift is ergodic. Its entropy is at least one bit per position by projection onto the binary coordinate (also immediate from the block entropies). Pairing the letters preserves 5-power-freeness, since any fifth power would project to one in \(X\). Theorem B therefore yields an almost-sure linear lower bound on a genuinely positive-entropy power-free source. We do not claim that every individual power-free word satisfies this stronger linear estimate.

The accompanying standalone Python verifier performs exact finite regressions of the proof ingredients: digit-transition stability under signed unit powers and modular negation; the arithmetic identity behind (6); direct palindrome-center spacing, prefix lengths, and power-free tests on finite samples of (17); and the reversal-symmetric phase-averaged half-code inequality, including actual uniquely decoded binary descriptions on small finite words. It uses integer and rational arithmetic and the Python standard library. The probability limit theorems, regular-language theorem, and unbounded quantitative conclusions have their mathematical proofs above; finite regressions are not proofs of those assertions. Run the verifier with Python 3 and compare its actual output to the accompanying verification log.

## 6. Scope and credits

The original conjecture and its stated exponential first-hitting form are [1, Conjecture 2]. We have not proved the full statement over all power-free words, nor a bound uniform in just \(p\). Theorem A holds deterministically for all automatic words satisfying the forbidden-power hypothesis; the older computations for Thue--Morse [1], bounded-palindrome automatic words (including the examples in [6]), and the Sierpiński word [7] are not new. Recent publicly reported results on Fibonacci and period-doubling prefixes, and the bounded-type Sturmian factor-maximum setting, also have distinct, more specialized scopes (see [13--15]); we did not reconstruct those proofs. Theorem B is almost sure for each stationary ergodic positive-entropy measure and extends the elementary iid uniform counting range; it is not an individual-word assertion for every point in the support.

The automatability of the palindrome relation [8] and the characterization of slender languages [9, 10] are existing tools. The contribution in Theorem A is their combination with separated centers and the positional digit-transition estimate. The contribution in Theorem B is the entropy-sensitive encoding estimate via symmetric block lengths and phase averaging. The underlying half-palindrome encoding, Shannon coding, the ergodic theorems and the Borel--Cantelli lemma are established tools.

We checked the original statement and its cited earlier bound, later quantitative and nonquantitative work, and targeted searches for automatic-word logarithmic bounds and stationary ergodic entropy bounds. A bounded public repository search also examined the relevant pinned files returned. We did not locate either of the two stated general subclasses in those checks, but make no claim of absolute priority or external peer review. This is a mathematical research note.

## References

[1] A. E. Frid, “Prefix palindromic length of the Thue-Morse word,” *Journal of Integer Sequences* **22** (2019), Article 19.7.8, [published text](https://cs.uwaterloo.ca/journals/JIS/VOL22/Frid/frid4.pdf), [arXiv:1906.09392v2](https://arxiv.org/abs/1906.09392v2).

[2] A. Frid, S. Puzynina and L. Zamboni, “On palindromic factorization of words,” *Advances in Applied Mathematics* **50** (2013), [author version](https://arxiv.org/abs/1210.6179), titled “On minimal factorizations of words as products of palindromes,” especially Lemmas 3--4 and Theorem 1.

[3] J. Rukavicka, “Palindromic length of infinite aperiodic words,” *European Journal of Combinatorics* **131** (2026), 104237, [DOI:10.1016/j.ejc.2025.104237](https://doi.org/10.1016/j.ejc.2025.104237).

[4] J. Rukavicka, “Palindromic length and reduction of powers,” *Theoretical Computer Science* (2022), [arXiv:2103.14609v1](https://arxiv.org/abs/2103.14609v1), Conjecture 1.3 of that version.

[5] J. Rukavicka, “A lower bound on the density of prefixes with maximal palindromic length,” [arXiv:2609.15146v2](https://arxiv.org/abs/2609.15146v2), 2026.

[6] A. E. Frid, E. Laborde and J. Peltomäki, “On prefix palindromic length of automatic words,” *Theoretical Computer Science* (2021), 13--23, [DOI:10.1016/j.tcs.2021.08.016](https://doi.org/10.1016/j.tcs.2021.08.016).

[7] D. V. Bulgakova, A. E. Frid and J. Scanvic, “Prefix palindromic length of the Sierpinski word,” [arXiv:2201.09556v3](https://arxiv.org/abs/2201.09556v3), 2022.

[8] L. Schaeffer and J. Shallit, “Closed, palindromic, rich, privileged, trapezoidal, and balanced words in automatic sequences,” *Electronic Journal of Combinatorics* **23** (2016), P1.25, [DOI:10.37236/5752](https://doi.org/10.37236/5752), [arXiv:1508.02074v2](https://arxiv.org/abs/1508.02074v2), Section 4.

[9] L. Ilie, G. Rozenberg and A. Salomaa, “A characterization of poly-slender context-free languages,” *RAIRO -- Theoretical Informatics and Applications* **34** (2000), 77--86, [actual article](https://www.numdam.org/item/ITA_2000__34_1_77_0.pdf), pp. 77--78 for the history of the regular-language characterization and older references.

[10] A. Szilard, S. Yu, K. Zhang and J. Shallit, “Characterizing regular languages with polynomial densities,” *Mathematical Foundations of Computer Science 1992*, LNCS **629**, 494--503, [DOI:10.1007/3-540-55808-X_48](https://doi.org/10.1007/3-540-55808-X_48). Bibliographic credit; the characterization used here is explicitly recalled in [9], and is reproved in Lemma 3.

[11] O. Ravsky, “On the palindromic decomposition of binary words,” *Journal of Automata, Languages and Combinatorics* **8** (2003), 75--83, [arXiv:1004.1278v1](https://arxiv.org/abs/1004.1278v1), Theorem 2 and the counting argument on p. 7 of the author version.

[12] J. Rukavicka, “Palindromic factorization of rich words,” *Discrete Applied Mathematics* (2022), [DOI:10.1016/j.dam.2022.03.030](https://doi.org/10.1016/j.dam.2022.03.030), [arXiv:2110.13078](https://arxiv.org/abs/2110.13078), p. 3 in the author version.

[13] P. Ambrož, O. Kadlec, Z. Masáková and E. Pelantová, “Palindromic length of words and morphisms in class P,” *Theoretical Computer Science* **780** (2019), 74--83, [DOI:10.1016/j.tcs.2019.02.024](https://doi.org/10.1016/j.tcs.2019.02.024), [arXiv:1812.00711v2](https://arxiv.org/abs/1812.00711v2); the Fibonacci discussion concerns a specific prefix family and a consequent factor maximum.

[14] Trureturing, publicly reported [Fibonacci-prefix result](https://the-omega-institute.github.io/trureturing-mdbook/Problems/frid-2018-fibonacci-prefix-palindromic-length.html), [period-doubling and Fibonacci results](https://the-omega-institute.github.io/trureturing-visualize/viz/palindrome-cuts/), and [bounded-type Sturmian factor maximum (Ambrož--Pelantová Conjecture 6)](https://the-omega-institute.github.io/trureturing-mdbook/Problems/ambroz-pelantova-2018-sturmian-palindromic-length.html), accessed 2 January 2027. Related public claims, not used as black-box proofs here.

[15] G. Khaziev and T. Kuptsov, “Disproof of Fibonacci-Regularity of the Prefix Palindromic Length of the Fibonacci Word,” [arXiv:2612.29775v1](https://arxiv.org/abs/2612.29775v1), 2026, a particular-word result.

We also use the classical Birkhoff pointwise ergodic theorem, Shannon--McMillan--Breiman theorem (in particular L. Breiman, “The individual ergodic theorem of information theory,” *Annals of Mathematical Statistics* **28** (1957), 809--811, [DOI:10.1214/aoms/1177706899](https://doi.org/10.1214/aoms/1177706899)), Kraft inequality, and first Borel--Cantelli lemma, in their standard forms.
