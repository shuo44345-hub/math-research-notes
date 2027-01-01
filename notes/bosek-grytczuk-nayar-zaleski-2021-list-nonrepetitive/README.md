# Constant additive list bounds for nonrepetitive words

## Scope and results

Bosek, Grytczuk, Nayar and Zaleski [1, Conjecture 3] ask for a choice of colors from arbitrary lists of size \(k+1\) on the positive integers such that any \(k\) consecutive, nonoverlapping intervals of equal positive length have pairwise different color sequences. Their stronger Conjecture 2 asks for a separation property at arbitrary gaps for lists of size \(k\), when \(k\ge5\). This note improves the sufficient list sizes without resolving either conjecture in full.

**Theorem 1.** Let \(k\ge1\) be an integer. From arbitrary lists of \(k+5\) distinct letters at each position, there exists an infinite word in which no two equal factors of length \(r\ge1\) have positive start-distance \(d<kr\). In this statement the factors may overlap.

In particular the requirement in [1, Conjecture 3] holds with \(k+5\) lists for every \(k\ge2\), a constant additive overhead instead of the published square-root overhead. It also yields [1, Conjecture 2]'s separation property for every parameter \(K\ge5\) with \(K+4\) lists instead of \(K\).

Writing \(RT_\ell(q)\) for the list repetition threshold, Theorem 1 implies
\[
 RT_\ell(q)\le 1+\frac{1}{q-5}\quad(q\ge6),\qquad
 RT_\ell(q)=1+\frac{1}{q}+O(q^{-2})\quad(q\to\infty).
\]
Here, as in the standard repetition threshold, exponents strictly larger than the threshold parameter are excluded. The equality in the asymptotic formula does not determine the exact value of \(RT_\ell(q)\). The constant-bound theorem is a direct counting proof which does not use a finite-state computation.

**Theorem 2.** In the case \(k=3\) of [1, Conjecture 3], arbitrary lists of five distinct letters suffice. Equivalently there exists an infinite word from the lists which avoids both \(XX\) and \(XYX\) with \(X\) nonempty and \(|Y|=|X|\).

This is an improvement over the general entropy-compression bound, but the four-list conjecture at \(k=3\) is not settled. Theorem 2 does not claim to avoid every power of exponent at least \(3/2\): the forbidden gaps in this theorem are just one or two times the repeated block length. Its proof uses a small, exact, finite-state weight certificate to control short repetitions, followed by a rigorous summation bound for repetitions of every larger block length. It is not a search for finite words with a length cutoff.

Both proofs work for every fixed tree of adaptive lists, in the sense that the tree has at least one infinite good branch. This includes the ordinary setting of lists fixed in advance. The note does not assert a separately constructed uniform online algorithm or a bound on the time needed to choose a branch.

The proof methods of prefix counting and finite-state weights have precedents described below. The retained-first-letter count in Section 2 and the five-list certificate in Section 4 are the specific contributions here. This is an internally reviewed research note, not an externally peer-reviewed publication or a claim of absolute priority.

## 1. Formulation and prior bounds

A word \(w=w_1\cdots w_n\) has factors \(w_i\cdots w_{i+r-1}\), where \(i,r\) are positive integers and \(i+r-1\le n\). For two factors of the same length with starts \(i-d,i\), \(d\) is their start-distance. The factors are nonoverlapping precisely when \(d\ge r\); in that case there are \(d-r\) positions between them.

Define the **aligned** property with parameter \(k\ge2\) by prohibiting equal factors of length \(r\) at distances
\[
                           d=jr,\qquad 1\le j\le k-1.
\]
This is exactly the condition on \(k\) consecutive equal-length nonoverlapping intervals in [1, Conjecture 3]. Indeed any two blocks of those \(k\) have one of the listed gaps; conversely any such equal pair can be included among \(k\) consecutive blocks starting with the earlier block in an infinite word. The proof of [1, Theorem 3] likewise uses back-degree \(k-1\) for each interval length. Thus the intended setting is the consecutive blocks in their natural order, not a walk that doubles back to an already visited interval. For \(k=3\), the prohibited factors are precisely \(XX\) and \(XYX\) with \(|Y|=|X|>0\). This does not prohibit all unequal intervening block lengths.

For the more general property in Theorem 1, call a word \(k\)-good if it contains **no** equal factors of length \(r\) with \(1\le d<kr\), without any alignment or disjointness assumption. This definition makes sense also at \(k=1\); in particular this case imposes no restriction on length-one repetitions at positive distance. It is stronger than the aligned property for every \(k\ge2\).

A finite word \(v=v_1\cdots v_m\) has period \(d\), \(1\le d\le m\), if \(v_i=v_{i+d}\) whenever \(1\le i\le m-d\). A word of length \(m\) and period \(d\) has exponent \(m/d\); one can also use its least period to define its maximum exponent. Equal factors of length \(r\) at distance \(d>0\) are equivalent to a segment of length \(d+r\) having period \(d\). This holds whether the two occurrences overlap or not, since the period condition is precisely the set of \(r\) equalities between corresponding letters. Consequently \(k\)-goodness is equivalent to avoiding factors with some period for which the exponent is strictly larger than \(1+1/k\). Indeed
\[
                  1+\frac{r}{d}>1+\frac1k
                  \quad\Longleftrightarrow\quad d<kr .
\]
Using least periods instead gives the same avoidance condition.

A list assignment supplies distinct allowed letters at each position. We may restrict any list of size at least \(q\) to \(q\) distinct letters, so only exactly \(q\) matters below. We will also consider a fixed tree rooted at the empty word: at each prefix \(w\), a list of \(q\) distinct allowed next letters is specified. Its children are \(wa\) for those choices. For fixed lists the supplied set depends only on the length; a general fixed tree permits it to depend on the whole prefix. Counts always refer to distinct prefixes in this tree. The branches found by the argument guarantee the fixed-list existence statements in [1].

The relevant prior results are as follows.

* The established bound of [1, Theorem 3] for the aligned property is \(k+2\sqrt{k}\); its proof yields an exponential record rate \(k+2\sqrt{k-1}\), and directly gives sufficiency for integer list size strictly larger than that rate. We compare against even the rounded-up rate when determining whether our bound is an improvement. For \(k=3\), this rate is \(3+2\sqrt2\), so six lists suffice by the old bound. For the separate unaligned separation condition, [1, Corollary 2] already treats lengths \(r\ge2\) for \(k\ge30\) with \(k\) lists, but does not impose Conjecture 2's length-one spacing. That earlier result is not an improvement claimed here. The ordinary common-alphabet four-letter case \(k=3\) follows from Currie and Bendor-Samuel [2]; the arbitrary-list case is different.
* Rosenfeld [3, Lemmas 1 and 3] treats the growth of power-free words over a fixed alphabet by bounding words that first fail after appending a letter. The bound groups failures by period and reconstructs the entire repeated suffix from the shorter word. The general argument in Section 2 uses the same style of induction but retains one letter of the repeated suffix to reduce the possible periods. The recent Hexagon preprint [4, Section 10, Theorem 5 on p. 19] records the list versions of these older growth inequalities and the upper bound \(RT_\ell(q)\le1+(\sqrt q-1)^{-2}\) for \(q\ge5\). It also gives a sufficient bound \(q\ge t+2\sqrt{t}\) to avoid exponents strictly above \(1+1/t\), even allowing adaptive lists. At five letters the latter gives avoidance strictly above \(3/2\), which does not forbid equality at an aligned \(XYX\).
* In [1, Conjecture 3] the \(k=2\) instance is the ordinary square-free list problem. Rosenfeld [5, Theorems 1.1--1.3] proves the three-list result, including an adaptive strategy; we do not re-count that case as an improvement. The weighted counting scheme in Section 4 is in the spirit of [5, Sections 2 and 4--7] but applies to a different language and a different exact finite certificate.

## 2. An injection with constant additive loss

Fix an integer \(k\ge1\), fix \(q=k+5\), and fix a tree of lists as in Section 1. Let \(N_n\) be the number of \(k\)-good words of length \(n\) in the tree. In particular \(N_0=1\). We prove
\[
                              N_{n+1}\ge 2N_n\qquad(n\ge0).           \tag{1}
\]

Every good word of length \(n\) has \(q\) children, so there are \(qN_n\) extensions before testing goodness. If an extension of length \(n+1\) is no longer good, a newly prohibited pair of factors must include the newly appended position. Thus its later factor is a suffix. We use a union bound over its length \(r\); if a bad word has multiple such witnesses, counting it several times is harmless.

### 2.1 Loss from length-one factors

A good word has no two equal letters at distance less than \(k\). Thus it has pairwise distinct letters in every segment of length at most \(k\). A newly bad length-one factor can result only if the appended symbol equals one of the preceding \(k-1\) letters. There are at most \(k-1\) such children per good prefix, including when \(k=1\) (zero) or the word is too short to have that many previous positions. Therefore this loss is at most \((k-1)N_n\).

### 2.2 Loss from factors of length \(r\ge2\)

Suppose that the first-invalid extension \(w\) has two equal length-\(r\) factors with positive start-distance \(d<kr\), the later of which ends at position \(n+1\). Write \(i=n+2-r\) for its start. Erase the last \(r-1\) letters, **keeping the letter at \(i\)**, and call the resulting length-\(i\) word \(u\). Necessarily \(r\le n+1\), and for every possible bad pair \(i-d\ge1\). The prefix \(u\) is good because it is a prefix of the originally good length-\(n\) parent.

The earlier repeated factor starts at a position \(i-d\) where the letter equals \(u_i\). It lies in the at most \(kr-1\) preceding positions. All occurrences of that letter in \(u\) are separated by at least \(k\), by the length-one condition, including separation from its retained occurrence at \(i\). If there are \(t\) matching earlier positions in this window, the earliest of them is therefore at distance at least \(tk\) from \(i\). Since the distance is at most \(kr-1\),
\[
                          t\le\left\lfloor\frac{kr-1}{k}\right\rfloor
                           = r-1.                                  \tag{2}
\]
This is the key bound, independent of the parameter \(k\).

Once \(u\) and one of these possible start positions \(i-d\) are specified, the entire erased suffix is uniquely reconstructed by
\[
                         w_{i+j}=w_{i+j-d}\qquad(1\le j\le r-1).
\]
Recover the letters in increasing order of \(j\). Even when \(d<r\), the right-hand position has smaller index than the letter currently being recovered and is already known. Thus the injection works unchanged for overlapping factors. A reconstructed word might not respect the lists or might not have a good parent; this can only decrease the number of valid bad extensions.

For a fixed \(r\), every bad extension of the indicated kind has such a reconstruction, and for each good prefix \(u\) there are at most \(r-1\) possible reconstructions. Therefore the number of bad extensions witnessed by length \(r\) is at most
\[
                            (r-1)N_{n+2-r}.                         \tag{3}
\]

No assumption about repeated letters being from a common underlying alphabet was used. The sets in the lists can vary arbitrarily, including in response to earlier letters.

### 2.3 Counting all lengths

The base \(N_1=q\ge2N_0\) is immediate. Assuming (1) up to length \(n\), for all \(0\le j\le n\) we have \(N_j\le 2^{j-n}N_n\). For every relevant \(r\ge2\), the index \(n+2-r\) lies between zero and \(n\); if there is no pair of factors fitting in the word, its loss is simply zero. By (3) and the length-one estimate, the following holds:
\[
\begin{split}
 N_{n+1}
 &\ge qN_n-(k-1)N_n
             -\sum_{\text{relevant }r\ge2}(r-1)N_{n+2-r}\\
 &\ge \left(q-(k-1)-\sum_{r\ge2}(r-1)2^{\,2-r}\right)N_n.
\end{split}
\]
The infinite numerical sum in this last bound is a convergent geometric derivative:
\[
                        \sum_{r\ge2}(r-1)2^{\,2-r}=4 .
\]
Substitution of \(q=k+5\) gives a coefficient \(q-(k-1)-4=2\), proving (1) by induction. This gives at least \(2^n\) good prefixes of every length \(n\). Good prefixes form a finitely branching tree closed under taking prefixes, and hence König's infinity lemma yields an infinite good branch.

This proves Theorem 1, including the fixed-tree adaptive formulation. The count used an infinite sum to account for all block lengths; no computation for some bounded length would justify it.

## 3. Consequences for both conjectures and the repetition threshold

For \(k\ge2\), every forbidden start-distance \(d=jr\) in the aligned property satisfies \(d<kr\). Theorem 1 therefore gives list size \(k+5\) for Conjecture 3's property. This is a genuine improvement on the square-root overhead, even the sharper rounded-up proof rate of [1, Theorem 3] for \(k\ge8\). It is not the conjectured size \(k+1\).

For Conjecture 2, denote its parameter by \(K\ge5\) to distinguish it from \(k\) in Theorem 1. Taking \(k=K-1\), two equal factors of length \(r\) must have start-distance at least \((K-1)r\). They are disjoint and separated by at least \((K-2)r\) letters. The size of the lists used is \((K-1)+5=K+4\). This supplies a constant additive overhead in place of the desired \(K\); it handles length one as well as all other lengths. We do not claim a solution of Conjecture 2.

The list repetition threshold \(RT_\ell(q)\) is the infimum of the real \(\alpha\) for which every sequence of \(q\)-element lists admits an infinite word having no factor of exponent strictly greater than \(\alpha\). The equivalent infimum convention using avoidance of exponents at least \(\alpha\) gives the same threshold: if strict avoidance above \(\alpha\) is possible then non-strict avoidance at \(\alpha+\varepsilon\) is possible for every \(\varepsilon>0\), and the other implication at a given \(\alpha\) is immediate. The formulation agrees with the threshold discussed in [4, p. 19], where the notion is attributed to Zhao and Zhu [6].

For \(q\ge6\), set \(k=q-5\). The exponent equivalence of Section 1 and Theorem 1 give
\[
                           RT_\ell(q)\le 1+\frac1{q-5}.
\]
The ordinary repetition threshold for a \(q\)-letter alphabet is \(q/(q-1)\) for \(q\ge5\) by Dejean's theorem (see [7, introduction], and [1, Section 3.3]). Taking all lists equal gives the corresponding lower bound for the list threshold. In particular
\[
               1+\frac1{q-1}\le RT_\ell(q)\le 1+\frac1{q-5}
                           \qquad(q\ge6).
\]
Both endpoints have expansion \(1+1/q+O(q^{-2})\), establishing the asymptotic formula in the theorem. The upper bound \(1+1/(q-5)\) is strictly smaller than \(1+(\sqrt q-1)^{-2}\) from [4, Theorem 5] when \(q>9\), since then \(q-5>q-2\sqrt q+1\). We do not claim it improves every previous numerical estimate at small values of \(q\). The error order \(q^{-2}\) improves the error term \(q^{-3/2}\) recorded in [4, Theorem 5] for the list threshold. Neither the exact list threshold nor equality with the ordinary threshold is proved here.

## 4. Five lists for three consecutive blocks

The preceding argument uses \(k+5\) lists for all \(k\). We now give a separate improvement in the small case \(k=3\), with five lists. In this section a word is called **good** if it has no equal blocks of length \(r\ge1\) at start-distance \(r\) or \(2r\), i.e. it satisfies the aligned property for \(k=3\). Call it **short-good** if the same restriction is imposed only for \(1\le r\le4\). Every good word is short-good; every prefix or factor of a short-good word is short-good.

### 4.1 Universal finite states for short repetitions

The largest possible forbidden factor with block length \(r\le4\) has length \(3r\le12\). Hence whether appending a letter to a short-good prefix creates a short forbidden factor depends only on its last at most eleven letters and the appended letter. A repeated pattern is invariant under a one-to-one renaming of letters. For a finite word define its canonical encoding by replacing the first distinct letter encountered from left to right by 0, the next distinct letter by 1, and so on. This encodes precisely the equality pattern among its letters.

Let \(S\) consist of all canonical short-good words of length at most 11, including the empty word. There is also a formal illegal destination \(\bot\) of weight zero. For any short-good word \(w\), its state \(s(w)\in S\) is the canonical encoding of its last \(\min(11,|w|)\) letters.

If \(s\in S\) contains \(h\) distinct symbols, the possible next-letter types comprise the \(h\) existing symbols \(0,\ldots,h-1\) and one new-symbol type \(h\). For each such type append it to \(s\); test whether the resulting word ends in equal blocks of length \(r\le4\) at start-distance \(r\) or \(2r\). If so, the destination is \(\bot\). Otherwise truncate to the last at most eleven symbols and take the canonical encoding, which is again in \(S\). Every extension of any short-good word with state \(s\) has exactly the corresponding transition: letters outside its recorded suffix have the same destination as the new-symbol type, whether or not those letters had appeared much earlier.

Use the \(h\) existing-symbol destinations once each, and the new-symbol destination five times, as a multiset of \(h+5\) potential destinations. Any list of five distinct letters corresponds to a five-element selection from this multiset, counting occurrences: at most one letter has each given old type, and at most five list letters have the identical new type. Illegal transitions are present with destination \(\bot\). Thus the sum of the five smallest destination weights is a lower bound on the total weight of short-good extensions for **every** such list. This includes lists over arbitrarily large or unbounded alphabets, not just a fixed alphabet of five colors.

The state set is enumerated without a word-length assumption on the original problem. Start with the empty canonical word and recursively append each of its existing symbols or its next new symbol, keeping an extension only if it has no new prohibited suffix with \(r\le4\), until length 11. This enumeration is exact: every canonical short-good word of length at most 11 has a canonical short-good prefix and final one of the enumerated types, and every appended extension kept by the test is short-good. There are 21,108 states, distributed by length \(0,1,\ldots,11\) as follows:
\[
           (1,1,1,1,2,5,13,44,168,710,3317,16845).                    \tag{4}
\]

### 4.2 The finite exact certificate

Define a positive integer weight function on \(S\) by iteration. Start with \(f_0(s)=1\) for all \(s\in S\) and \(f_0(\bot)=0\). For each \(j\ge0\), set \(f_{j+1}(\bot)=0\); for \(s\in S\), let \(f_{j+1}(s)\) be the sum of the five smallest values of \(f_j\) on the multiset of possible destinations defined above. This recurrence requires only integer additions and sorting finite lists of integers.

Use \(f=f_{19}\) as the weight function, and write \(Tf=f_{20}\). The companion program enumerates (4), constructs the transition rows exactly, evaluates these twenty rounds of integer recurrence, and verifies the following rational inequalities:
\[
\begin{array}{rl}
 m=\min_{s\in S} f(s)&=46091556>0,\\[2pt]
 M=\max_{\substack{s\in S\\|s|\ge10}} f(s)&=132522308,\\[2pt]
 \alpha_*=\min_{s\in S} (Tf)(s)/f(s)
              &=64227940/24204547\ \ge 2653/1000,\\[2pt]
 M/m&=33130577/11522889\ \le 72/25.
\end{array}                                                         \tag{5}
\]
The bound on \(M\) is for states with length at least ten, not all states; the reason this restricted maximum suffices is given in Section 4.3. The positivity of \(m\) ensures that no division by zero is hidden in any ratio. All comparisons in the certificate are exact rational comparisons. No numerical approximation to an eigenvalue, estimation of a growth rate, or word-length extrapolation is used.

In particular put \(\alpha=2653/1000\). For any short-good word \(w\) and any five distinct allowed next letters, the sum of weights \(f(s(wa))\) over the short-good extensions is at least \(\alpha f(s(w))\), by the five-smallest-values argument and (5). The fact is uniform over all short-good prefixes of *every* length, since the state and transition test only need the specified suffix.

### 4.3 Summing the larger forbidden repetitions

Fix any tree of lists of size five. Define \(W_n\) as the sum of \(f(s(w))\) over all length-\(n\) good words (with the restriction for all \(r\), not just \(r\le4\)) following the tree. In particular \(W_0=f(\varnothing)>0\). We prove
\[
                              W_{n+1}\ge b W_n,\qquad b=11/5.         \tag{6}
\]
Starting from a length-\(n\) good word, its extensions which are short-good have total weight at least \(\alpha\) times its weight. Therefore the sum of weights of all these extensions is at least \(\alpha W_n\). To get \(W_{n+1}\) we must discard those that fail at a block length \(r\ge5\).

Fix such an \(r\), and an aligned separation \(jr\) with \(j\in\{1,2\}\). A first-invalid extension \(wa\) of length \(n+1\) witnessed by this pair must end in its later length-\(r\) factor. Delete that entire factor, leaving a length-\((n+1-r)\) prefix from the original good parent. The earlier factor at distance \(jr\) is contained wholly in this prefix, since \(j\ge1\). It determines the erased letters uniquely. Thus for fixed \(r,j\) there is at most one such extension for each shorter good word. This remains true for adaptive lists as the reconstructed extension is uniquely determined as a word, even when some reconstructed letters are not allowed by the tree. We only need an upper bound.

Also every such bad extension has length at least \(2r\ge10\), and it is short-good by construction. Its state has length at least ten (the suffix length is capped at eleven), so its weight is at most \(M\) from (5). Each shorter good word has weight at least \(m\). Consequently the weight discarded for this fixed \(r,j\) is at most \((M/m)W_{n+1-r}\).

If an extension has more than one long witness, counting it several times in the loss bound is allowed. Summing over \(j=1,2\) and all relevant \(r\ge5\) gives
\[
                  W_{n+1}\ge\alpha W_n
                    -2(M/m)\sum_{\text{relevant }r\ge5} W_{n+1-r}.
\]
For induction, assume (6) up to length \(n\), so that every relevant term satisfies \(W_{n+1-r}\le b^{1-r}W_n\). At \(n=0\) and whenever there is no relevant \(r\), the discarded sum is zero; there is no use of a negative index. Bounding the finite sum by the convergent infinite sum and using (5) gives
\[
\begin{split}
 W_{n+1}
   &\ge\left(\alpha-2(M/m)\sum_{r=5}^{\infty}b^{1-r}\right)W_n\\
   &\ge\left(\alpha-2\frac{72}{25}\frac{b^{-3}}{b-1}\right)W_n .
\end{split}
\]
Here the numerical inequality needed for (6) is the following exact comparison, also checked by the program:
\[
          b+2\frac{72}{25}\frac{b^{-3}}{b-1}
             =\frac{17641}{6655}<\frac{2653}{1000}=\alpha.             \tag{7}
\]
This proves the induction, including the base with zero loss. Thus \(W_n>0\) for every \(n\). Since the weights are positive and finite, there are good words at every length. These words form a prefix-closed, finitely branching tree, so König's infinity lemma proves Theorem 2. In fact the number of good words is at least a positive constant times \((11/5)^n\), since the maximum weight over the full finite state set is finite and \(W_n\ge (11/5)^nW_0\).

The computation in (4)--(5) establishes a local inequality over every possible suffix state and every five-letter offer. The passage from that inequality to (6) is the argument that handles arbitrarily long forbidden patterns. No finite-prefix enumeration by itself establishes the result.

## 5. Scope relative to prior work

For large \(k\), the constant overhead improves the sufficient list-size estimates in [1, Theorem 3] and extends beyond aligned pairs of intervals. The crucial change to the usual reconstruction by period in [3] is to retain the first letter of the later repeated factor, and charge candidate earlier starts against the spacing of occurrences of this retained letter. This reduces a loss count depending on \(k\) to at most \(r-1\), while reconstructing from the retained prefix even in the overlapping case. The bound in Section 3 improves the stated asymptotic list repetition threshold estimate of [4, Theorem 5], not merely an ordinary fixed-alphabet estimate.

At \(k=3\), our five-list result is weaker than the four-list conjecture. The ordinary four-symbol result [2] is stronger than the aligned property on a common alphabet but does not deal with arbitrary lists. Although [4, Theorem 5 and Table 6] give a five-list result for avoiding exponents strictly larger than \(3/2\), that property need not exclude an exact exponent-\(3/2\) occurrence \(XYX\) with \(|Y|=|X|\). Conversely Theorem 2 here does not assert a bound on all fractional powers, because it only forbids the aligned gaps. The \(k=2\) breakthrough of [5] addresses ordinary squares, not the extra two-block separation at \(k=3\).

The old prefix-counting tools and weight-certificate ideas are credited to the cited papers. A bounded public code search using the original authors/problem terminology and the exact consecutive-interval phrase found unrelated graph catalog and bibliography entries but no matching claimed proof. Bounded literature checks of the original 2021 paper, recent list-repetition work, the 2026 square-free lists result, and the recent Hexagon preprint found no matching constant-overhead theorem for arbitrary gaps or aligned five-list theorem for \(k=3\). These checks are not exhaustive priority determinations. No formal proof artifact of the cited prior work was independently rerun to establish these bibliographic distinctions.

### Reproducibility

Run:

    python3 -B verify.py

The script uses only the Python standard library. It generates the canonical state set from scratch, checks the length distribution, derives transition rows from the explicit suffix test, computes integer weights by the stated recurrence, and checks every ratio in (5) and the exact inequality (7). Auxiliary checks exercise the strict gap arithmetic and sequential recovery of overlapping repetitions. It uses no floating point arithmetic, optimization library, stored weights, or data files. The mathematics in Sections 2--3 is independent of these regressions, and exactness of the finite certificate in Section 4 follows from the assertions checked here.

The LaTeX proof source is generated with

    pandoc -s --wrap=none -f markdown+tex_math_dollars+tex_math_single_backslash -t latex README.md

## References

[1] Bartłomiej Bosek, Jarosław Grytczuk, Barbara Nayar and Bartosz Zaleski, *Nonrepetitive List Colorings of the Integers*, Annals of Combinatorics 25 (2021), 393--403, DOI [10.1007/s00026-021-00534-7](https://link.springer.com/article/10.1007/s00026-021-00534-7), in particular Section 3.3, Theorem 3, and Section 4, Conjectures 2 and 3 (p. 401).

[2] J. Currie and A. Bendor-Samuel, *Words without Near-Repetitions*, Canadian Mathematical Bulletin 35(2) (1992), 161--166, DOI [10.4153/CMB-1992-023-6](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/words-without-nearrepetitions/F86509D865F222F1FC63ACA8545C069E). The original first page states the four-symbol ordinary-alphabet result.

[3] Matthieu Rosenfeld, *Lower-bounds on the growth of power-free languages over large alphabets*, [arXiv:2008.05192v2](https://arxiv.org/pdf/2008.05192v2), 2021, Lemmas 1 and 3, pp. 4 and 6. The fixed-alphabet counting mechanism is used as prior context.

[4] Sinity, *Power-free words from lists*, [Hexagon:2612.06314v1](https://hexagonmath.org/pdf/2612.06314v1), 23 December 2026, Section 10, Theorem 5 on p. 19 and Table 6 on p. 20. The work explicitly records AI-generated/reviewed provenance, not human peer review (p. 25). This is a Hexagon preprint identifier, not an arXiv identifier.

[5] Matthieu Rosenfeld, *Avoiding squares over words with lists of size three*, [arXiv:2611.26768v1](https://arxiv.org/pdf/2611.26768v1), submitted 19 November 2026, Theorems 1.1--1.3 on p. 2; weighted argument and certificate development in Sections 2 and 4--7. This result concerns \(k=2\) of [1, Conjecture 3], not the five-list \(k=3\) result here.

[6] Huanhua Zhao and Xuding Zhu, *\((2+\epsilon)\)-nonrepetitive list colouring of paths*, Graphs and Combinatorics 32 (2016), 1635--1640, DOI [10.1007/s00373-015-1652-0](https://doi.org/10.1007/s00373-015-1652-0). Attribution of the list threshold is also given in [4, p. 19]; the publisher full text of [6] was not accessible in the bounded check and no theorem of [6] is used in the proof.

[7] James Currie and Narad Rampersad, *A proof of Dejean's conjecture*, Mathematics of Computation 80(274) (2011), 1063--1070, DOI [10.1090/S0025-5718-2010-02407-X](https://doi.org/10.1090/S0025-5718-2010-02407-X); author preprint [arXiv:0905.1129v3](https://arxiv.org/pdf/0905.1129v3), introductory statement of the ordinary threshold and proof history.
