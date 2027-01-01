# Möbius signs and shellable intervals of separable permutations

## Scope

McNamara and Steingrímsson's Conjecture 9.2 in *On the topology of the permutation pattern poset* [1] asks whether a separable permutation interval of rank at least three is shellable precisely when it contains no disconnected subinterval of rank at least three. We prove three results in the same classical permutation containment poset.

1. **Möbius signs in the full separable class.** The absence of a disconnected subinterval of rank at least three implies
   \[
   (-1)^{|\beta|-|\alpha|}\mu(\alpha,\beta)\geq 0
   \]
   for every subinterval \([\alpha,\beta]\). This is the weaker consequence of the conjecture that [1, Section 9.3] checked computationally through certain small lengths.
2. **Shellability with a fixed nonterminal skeleton.** Let \(J(\pi)\) count the internal nodes having at least one internal child in the canonical signed decomposition tree of a separable permutation. When \(J(\sigma)=J(\tau)\), the interval is a direct product of intervals in generalized subword order on the positive integers if the common value is positive, and a chain otherwise. Consequently, if the interval has no disconnected subinterval of rank at least three, it is dual CL-shellable. The result permits arbitrary branching and depth, and an unbounded difference in the total number of internal nodes.
3. **Shellability of the full X-class.** Every interval with nonempty bottom and top in
   \[
   \mathcal X=\operatorname{Av}(2143,2413,3142,3412)
   \]
   is dual CL-shellable, without any disconnected-subinterval hypothesis. This is the class of separable permutations whose canonical decomposition tree has at most one internal child at each internal node. The class and its four-corner word encoding are established [2,3]; the new argument constructs a reverse-position chain-edge labeling that handles the ambiguity at the terminal monotone part.

The unrestricted shellability direction in Conjecture 9.2 remains open. In particular, alternating Möbius signs alone do not establish Cohen–Macaulayness or shellability. The results below are mathematical proofs for infinite classes, with exact finite regression checks. This is a collaboratively developed, internally reviewed research note, not an externally peer-reviewed publication or a representation of absolute priority.

## 1. Definitions and established results

For a nonempty sequence of distinct real numbers, its standardization replaces the smallest number by 1, the second smallest by 2, and so on. We use the classical permutation pattern order: \(\alpha\leq\beta\) means that some subsequence of \(\beta\) standardizes to \(\alpha\). The rank difference of \([\alpha,\beta]\) is \(|\beta|-|\alpha|\), where \(|\pi|\) is the length of a permutation. Every cover involves deleting one entry and standardizing. Indeed, if \(\alpha<\beta\) and the rank difference exceeds one, retain a fixed occurrence of \(\alpha\) and any one extra entry of \(\beta\) to obtain an intermediate permutation.

Unless discussed explicitly in a Möbius recursion, permutations are nonempty. The interval \([\alpha,\beta]\) is called good in this note if it has no subinterval \([a,b]\) of rank at least three whose open interval \((a,b)\) has a disconnected order complex. Equivalently, the comparability graph of that open interval is disconnected. Shellability implies goodness [1, Section 4]. Goodness is inherited by subintervals. For an interval of rank exactly three the two properties agree, because the order complex of the open interval is one-dimensional.

The direct sum \(\pi\oplus\rho\) is obtained by placing \(\pi\) at the lower left and \(\rho\) at the upper right (with value shifts so that the values are \(1,\ldots,|\pi|+|\rho|\)). In a skew sum \(\pi\ominus\rho\), \(\pi\) is instead above and to the left of \(\rho\). A nonempty permutation is separable if it can be built from the singleton permutation by these two operations, equivalently if it avoids \(2413\) and \(3142\) [1, Section 9.3]. Each pattern of a separable permutation is separable.

A permutation is sum indecomposable if it is not a direct sum of two nonempty permutations, and skew indecomposable if it is not a skew sum of two nonempty permutations. Each direct-sum decomposable permutation admits a unique finest direct-sum decomposition into sum indecomposable components; a skew decomposition has the analogous property. For the direct sum, the cut positions are exactly those \(i<|\pi|\) such that the first \(i\) values of \(\pi\) form \(\{1,\ldots,i\}\). For the skew sum, these values are instead the largest \(i\) values. A permutation of length at least two cannot simultaneously have a nontrivial direct and skew decomposition: a direct-sum cut places every value before it below every value after it, while a skew-sum cut has the reverse property. Considering one position before both cuts and one position after both cuts gives a contradiction.

Define the canonical ordered signed tree of a separable permutation recursively: the singleton is one leaf, and for a larger permutation the root sign is \(+\) for direct-sum decomposable and \(-\) for skew-sum decomposable. Its children in order are the canonical trees of the components of the finest decomposition of that sign. Every internal node has at least two children, and every edge joining two internal nodes joins opposite signs. This representation is unique by the finest decomposition just described. We call an internal node terminal if all its children are leaves; otherwise it is nonterminal. The integer \(J(\pi)\) introduced above counts the nonterminal internal nodes.

The Möbius function is determined by \(\mu(a,a)=1\) and
\[
\sum_{a\leq z\leq b}\mu(a,z)=0\quad(a<b).
\]
For the recursive argument only, add the empty permutation \(\varnothing\) below all nonempty permutations. Then \(\mu(\varnothing,1)=-1\) and \(\mu(\varnothing,\pi)=0\) for \(|\pi|\geq 2\). The latter follows inductively because the singleton is the unique atom of this enlarged poset.

We use dual CL-shellability in the standard sense of [1, proof of Theorem 7.5]. One labels a downward cover relative to the chain from the top to its upper endpoint, consistently along common initial segments of maximal chains. For every rooted subinterval, exactly one downward maximal chain has a weakly increasing label sequence, and it is lexicographically first. This gives CL-shellability of the dual and hence shellability of the order complex of the original open interval.

The following particular results of [1] are used:

* Corollary 5.7: a disconnected open interval remains disconnected upon applying any fixed common left or right direct- or skew-sum augmentation to both endpoints. Rank differences are unchanged.
* Lemma 9.3: if separable \(\beta\) has a contiguous block of consecutive values of the form \(p\oplus p\) with sum indecomposable \(p\), or \(p\ominus p\) with skew indecomposable \(p\), and \(\alpha\) is obtained by removing one copy of \(p\), then \((\alpha,\beta)\) is disconnected when the rank difference is at least three.
* Proposition 8.1 gives the precise Möbius recursion used in Section 2.
* Theorem 7.5: in generalized subword order over an alphabet whose order is a rooted forest, every good interval is dual CL-shellable. In particular this applies to positive integers in their usual order. The same order on finite words of positive integers is the pattern order on layered permutations [1, Definition 7.2].

All theorem, lemma and conjecture numbers referring to [1] are those in arXiv:1305.5569v2.

## 2. Alternating Möbius signs

**Theorem 1.** For every nonempty good interval \([\sigma,\tau]\) of separable permutations,
\[
(-1)^{|\tau|-|\sigma|}\mu(\sigma,\tau)\ \geq\ 0.
\tag{1}
\]
In particular the same inequality holds for every subinterval.

**Proof.** We induct on \(|\tau|\). The singleton case is immediate. Reversing a permutation preserves containment and interchanges the direct- and skew-sum operations (with the order of components reversed), so it suffices to treat the case of a direct-sum decomposable top. Since \(\tau\) is separable and \(|\tau|\geq 2\), either \(\tau\) or its reversal is direct-sum decomposable.

Write the finest decomposition
\[
\tau=\tau_1\oplus\cdots\oplus\tau_t,\qquad t\geq 2.
\]
The recursion of [1, Proposition 8.1, equation (8.1)] is
\[
\mu(\sigma,\tau)=
\sum_{\substack{\sigma=\rho_1\oplus\cdots\oplus\rho_t\\
                    \varnothing\leq \rho_i\leq\tau_i}}
\ \prod_{i=1}^t M_i,
\tag{2}
\]
where the summands include empty \(\rho_i\), and
\[
M_i=
\begin{cases}
\mu(\rho_i,\tau_i)+1,&
 \rho_i=\varnothing,\quad i>1,\quad\tau_{i-1}=\tau_i,\\
\mu(\rho_i,\tau_i),&\text{otherwise}.
\end{cases}
\tag{3}
\]
Fix one of these decompositions of \(\sigma\).

Suppose first that \(\rho_i\ne\varnothing\). The interval \([\rho_i,\tau_i]\) is good. Otherwise choose a disconnected subinterval \([a,b]\) of rank at least three in it. Put \(L=\rho_1\oplus\cdots\oplus\rho_{i-1}\) and \(R=\rho_{i+1}\oplus\cdots\oplus\rho_t\), where the empty direct sum is allowed. Both \(L\oplus a\oplus R\) and \(L\oplus b\oplus R\) lie in \([\sigma,\tau]\): the lower bound and upper bound follow from the componentwise pattern embeddings. Their interval is disconnected in its interior by Corollary 5.7 of [1], applied on both sides with a nonempty augmenting permutation when necessary. Its rank difference is \(|b|-|a|\), giving a contradiction. As \(|\tau_i|<|\tau|\), induction now gives
\[
(-1)^{|\tau_i|-|\rho_i|} M_i\geq 0.
\tag{4}
\]

When \(\rho_i=\varnothing\), we show the same inequality by inspecting (3). If the correction \(+1\) is not applied, the factor is \(-1\) for \(|\tau_i|=1\), and is zero otherwise; both are satisfactory. If the correction is applied and \(|\tau_i|=1\), it produces zero. If it is applied and \(|\tau_i|=2\), it produces \(+1\), again satisfactory.

The remaining possibility, a correction at an omitted repeated component \(\tau_i\) of length at least three, cannot occur in any decomposition in (2) of a good interval. Indeed, removing just the \(i\)-th component of \(\tau\) gives a permutation \(\widehat\tau\) satisfying \(\sigma\leq\widehat\tau<\tau\): the chosen \(\rho_j\) embed in the remaining components, and \(\rho_i=\varnothing\). The two adjacent components \(\tau_{i-1}=\tau_i\) form a contiguous block of consecutive values, and they are sum indecomposable by the finest decomposition. Lemma 9.3 of [1] gives a disconnected subinterval \([\widehat\tau,\tau]\) of rank \(|\tau_i|\geq 3\), which contradicts goodness.

Thus (4) holds also for empty \(\rho_i\). Multiply the inequalities for the factors, using
\[
\sum_{i=1}^t (|\tau_i|-|\rho_i|)=|\tau|-|\sigma|.
\]
Every summand of (2), after multiplication by \((-1)^{|\tau|-|\sigma|}\), is nonnegative. Summing proves (1). The assertion for subintervals follows by inheritance of goodness. \(\square\)

This proves in general the Möbius-sign consequence discussed immediately after Conjecture 9.2 in [1, pp. 29–30 of the preprint]. The recurrence and the disconnected-augmentation mechanism are established results; our application is the deduction for every good separable interval. It does not settle the stronger topological property of general intervals.

## 3. A fixed nonterminal skeleton

For words \(a=(a_1,\ldots,a_r)\), \(b=(b_1,\ldots,b_s)\) of positive integers, generalized subword order is denoted by \(a\preceq b\). This means that there are indices \(1\leq i_1<\cdots<i_r\leq s\) with \(a_j\leq b_{i_j}\) for all \(j\). The empty word is below all words. The rank function is the sum of the letters.

**Lemma 2 (restriction of the signed tree).** If \(\alpha\leq\beta\) are separable, then \(J(\alpha)\leq J(\beta)\). If equality holds with positive common value, then the ordered signed tree induced on the nonterminal internal nodes is the same for \(\alpha\) and \(\beta\), up to the unique rooted ordered isomorphism. Under any occurrence of \(\alpha\) in \(\beta\), every nonterminal node of \(\beta\) survives as the corresponding nonterminal node.

**Proof.** A choice of entries of \(\beta\) is a choice of leaves of its signed tree. Delete all unselected leaves and their empty branches, contract every unary internal node, and flatten any edge between two internal nodes of the same sign (replace the lower node by its ordered list of children). Direct and skew sums are associative, and these operations give the canonical signed tree of the selected standardized pattern.

Every surviving internal node can be assigned a distinct original internal node: use the original node itself when unmerged, and the highest original node in its merged cluster otherwise. The assignment is injective because different surviving nodes come from disjoint clusters. If a final node is nonterminal, its assigned original node must have had an internal descendant, and hence an internal child, in the original tree. A formerly terminal node, whose descendants were only leaves, cannot produce a nonterminal representative. We obtain an injection from final nonterminal nodes into original nonterminal nodes. This proves the inequality for \(J\).

When equality holds, the injection is onto. No original nonterminal node could have been deleted or contracted, absorbed into the cluster represented by a higher node, or changed to a terminal representative. Each would lose it from the image of the injection. The original nonterminal nodes form a rooted ordered subtree (the ancestors of a nonterminal node are also nonterminal) with their signs alternating along its edges. Their parent-child relations persist. Original terminal nodes may be reduced to fewer leaves, a singleton leaf, or nothing; none can acquire an internal descendant. Because no intervening nonterminal nodes were contracted or removed, no original terminal node can newly become adjacent to an internal node of its own sign and be flattened into it. In particular the nonterminal skeleton, including the order of its children and its signs, persists exactly. An isomorphism of rooted ordered trees is unique if it exists, since it must successively match the children in order. \(\square\)

When \(J(\pi)>0\), take the ordered signed skeleton just described. At a nonterminal internal node \(v\), let its nonterminal children, in order, be \(c_1,\ldots,c_h\). This makes \(h+1\) gaps: before \(c_1\), between successive \(c_j\), and after \(c_h\), with just one gap if \(h=0\). Each child lying in a gap is either a leaf (size 1) or a terminal internal node of sign opposite to \(v\), containing \(a\geq 2\) leaves and therefore representing a monotone block of size \(a\). Encode every gap as the word of these sizes in their order. The skeleton and the gap words determine the full canonical tree and thus its permutation.

**Theorem 3.** Let \(\sigma\leq\tau\) be separable permutations with \(J(\sigma)=J(\tau)>0\). Write \(a_g\) and \(b_g\) for their gap words, indexed by the common nonterminal skeleton. There is a rank-preserving poset isomorphism
\[
[\sigma,\tau]\ \cong\ \prod_g [a_g,b_g]_{\preceq}.
\tag{5}
\]
Here ranks are relative to the bottom of each interval. If \(J(\sigma)=J(\tau)=0\), the interval is a chain. In both cases a good interval is dual CL-shellable.

**Proof.** By Lemma 2, every intermediate permutation \(\pi\) has \(J(\pi)=J(\sigma)\) and exactly the same ordered signed skeleton. A pattern restriction between any two permutations with this skeleton must preserve each nonterminal node and its nonterminal children, matching their order. The children in each gap cannot move to another gap. Restricting a leaf or terminal monotone block gives a child of some smaller or equal positive size, or removes the child altogether. Hence every pattern restriction induces generalized subword containment separately in every gap.

Conversely, if the gap words of one valid tree are each below the corresponding gap words of another with the same skeleton, choose in each gap independent subword embeddings of the lengths. For each matched size, choose that many leaves from the corresponding original monotone block (or singleton). Keep these selected leaves, and likewise perform the specified selections in every nonterminal subtree. The intended lower skeleton is not lost because it is a valid tree and every nonterminal node has the required number and type of children. The restriction procedure of Lemma 2 yields the intended smaller tree. In particular \(a_g\preceq b_g\) for all \(g\).

Every tuple of words \((w_g)_g\) with \(a_g\preceq w_g\preceq b_g\) yields a valid canonical tree. At a skeleton node the number of children of the gap words cannot fall below that in \(\sigma\) (word length does not decrease upward in generalized subword order). The skeleton children stay fixed, so the total remains at least two. A node with a nonterminal child is automatically nonterminal. A skeleton node with no such child has, in \(\sigma\), at least one terminal internal child of size at least two; generalized subword containment of the corresponding lower gap word ensures that a child of at least this size remains in the chosen gap. Thus it too remains nonterminal. The resulting tree has the original signs on skeleton nodes, opposite signs on terminal children, and no adjacent internal nodes of equal sign. It is canonical. The previous paragraph shows that this tree lies between \(\sigma\) and \(\tau\). Uniqueness of the ordered signed tree, and the fixed skeleton, shows that different tuples cannot give the same permutation. This proves the bijection and the coordinatewise comparison (5).

All original leaves belong to exactly one encoded singleton or terminal block at a skeleton node. Consequently \(|\pi|\) is the sum of all the letters of its gap words. This establishes the asserted relative rank preservation.

If a factor in (5) contains a rank-at-least-three disconnected subinterval, holding every other coordinate fixed at its bottom value yields such a subinterval in the product and therefore in the original interval. If the original interval is good, every factor is good. The alphabet of positive integers is a chain and hence a rooted forest. Apply [1, Theorem 7.5] to the factors.

For clarity, the dual CL property of the product follows directly from the definitions. Order the finitely many factors. In a downward cover in the product, exactly one factor changes. Use the pair consisting of that factor's index and its label in its own dual CL-labeling, with the label computed using the projection of the rooted chain to this factor (delete the steps where the factor did not change). Order these pairs lexicographically with the factor index first. In any rooted product subinterval, an increasing sequence must finish the factors in increasing index order. Within each factor the projected sequence must be increasing, and there is exactly one such chain; taking those chains in index order is lexicographically first. This gives the required product chain-edge labeling.

When \(J=0\), a nonempty separable tree has either no internal nodes (the singleton) or exactly one internal node with all children leaves. Its permutation is monotone. An interval below a monotone permutation is a chain of monotone patterns of that sign, and is dual CL-shellable. This proves the theorem. \(\square\)

The theorem allows the ordinary number of internal nodes to change. For example \(a_g\) may be a word of one letter of size 2 while \(b_g\) has any number of size-2 letters, subject to the other lower gap data making a valid skeleton. Such factors have no rank-at-least-three disconnected subinterval, by [1, Theorem 7.3]. More generally, take any nonempty valid signed nonterminal skeleton, and vary its gaps independently with endpoints whose letters are all 1 or 2, keeping the required children at each node. Every resulting factor is good by the same theorem, and so is dual CL-shellable. The product argument then gives dual CL-shellability, hence goodness, for the whole interval.

To see that this is not restricted to layered permutations or equal descents, start with
\[
\sigma_0=21\oplus 1,\qquad
\tau_0=\underbrace{21\oplus\cdots\oplus 21}_{m\ \mathrm{copies}},\quad m\geq 3 .
\]
Both have \(J=1\), and their gap words are \((2,1)\) and \((2,\ldots,2)\). They yield a good interval by the product argument and [1, Theorems 7.3 and 7.5] (all factor letters are at most 2), and their descents differ by \(m-1\). Apply any common sequence of left singleton skew and direct sums alternating signs, starting with a skew sum. The new outer nodes are nonterminal, giving arbitrary depth with equal \(J\) and the original variable gap. Every added outer gap is fixed, so (5) supplies the same nontrivial factor. After at least one addition the top canonical tree has height at least three, whereas a layered permutation or any dihedral image has height at most two. This example illustrates the theorem; the product construction also allows changes in multiple gaps and branches, not only common augmentations.

## 4. Unconditional shellability of the X-class

The four-corner characterization below is established in [2, Section 3, Lemma 3.1 and the subsequent bijection] and [3, Proposition 3.4]. Waton is credited for identifying the X-class. We recall the characterization to specify the precise encoding used by our labeling.

Use the four operations on a nonempty permutation \(p\):
\[
 A(p)=1\oplus p,\quad B(p)=p\oplus 1,\quad
 C(p)=1\ominus p,\quad D(p)=p\ominus 1 .
\tag{6}
\]
These add a new minimum on the left, maximum on the right, maximum on the left, and minimum on the right, respectively. The signs of \(A,B\) are \(+\), and the signs of \(C,D\) are \(-\). A word \(w=w_1\cdots w_N\) in these letters denotes
\[
P(w)=w_1(w_2(\cdots w_N(1)\cdots)).
\tag{7}
\]
The innermost singleton, not corresponding to any token in the word, is called the anchor. The empty word denotes 1.

Every non-singleton permutation avoiding the four patterns in \(\mathcal X\) has at least one extreme value at an endpoint. Otherwise the minimum and maximum occur in its interior and the four entries formed by these and the two endpoints yield one of the four excluded patterns. Deleting an endpoint extreme preserves avoidance. Conversely, none of the four excluded patterns has an endpoint extreme, so adding such an entry to an avoider cannot introduce a forbidden pattern. Thus the nonempty X-class is exactly the collection of permutations \(P(w)\).

It is also exactly the class of separable permutations with at most one internal child at each internal node in the canonical signed tree. If a \(+\) node has two internal children, their signs are both \(-\), so each contains 21 and their sum contains 2143. Similarly, two internal children of a \(-\) node give 3412. Conversely, a tree with at most one internal child per internal node can be built by the four corner additions, ending in a monotone block. This also shows why the class permits arbitrary alternating depth.

The old one-to-one corner encoding [2] makes a canonical choice when two corners can be removed. For our proof it is useful instead to keep any representative word, and to describe exactly the ambiguity between such words.

**Lemma 4 (word representation).** Partition a four-corner word into its maximal consecutive runs of equal sign. Its permutation determines, and is determined by, the ordered sequence of these alternating signs together with the following data: for each nonfinal run the counts of both letter types in that run, and for the final run just its total length. For the empty word the data are empty. Every pattern of \(P(w)\) can be obtained as \(P(w_I)\) for a subset \(I\) of word positions, where \(w_I\) is the corresponding subword. More generally this holds for every subword as the upper representative, with its inherited token types.

**Proof.** In a positive run, \(A\) and \(B\) commute; their application places the specified number of singleton children to the left and right of the inner permutation at a \(+\) node. The negative operations \(C,D\) commute similarly. Any nonfinal run has a nonempty suffix beginning with the opposite sign; its inner permutation has at least two entries and the opposite root sign. Thus the run gives a node of the canonical signed tree with one internal child and the specified counts of leaves on its two sides. The final run applied to 1 gives a monotone block of that sign of size one more than the run length, independently of the distribution between the two types. This description of the canonical signed tree proves the first assertion. It includes words consisting of a single run.

For the pattern claim, each token \(w_i\) is a corner operation relative to the suffix consisting of all tokens later in the word and the anchor. Upon selecting any earlier or later points, its corner property relative to the selected later points is unchanged. Selecting the anchor and the tokens in \(I\) therefore gives \(P(w_I)\) directly. If a nonempty choice of points does not include the anchor, let \(i\) be its largest token index. In the selected pattern, the point corresponding to \(w_i\) is the innermost singleton, and all other chosen tokens act on it by the same corner operations as in the original word. Replacing that point by the original anchor gives exactly the same pattern. The argument applies equally to an arbitrary subword used as the upper word, since it is another representation of the form (7). \(\square\)

The final-run convention in this lemma is essential. The type counts need not be preserved in a terminal monotone block, and a run that was nonfinal in the original word can become final after deletions.

**Lemma 5 (ambiguity of a single deletion).** In any four-corner word, two distinct token positions can be deleted to give the same permutation precisely in one of the following cases:

* they lie in the same current nonfinal sign run and are of the same letter type;
* they lie in the same current final sign run (their types can differ).

**Proof.** By Lemma 4, equal resulting permutations have the same ordinary sign word (the sign runs expanded to their lengths). In an ordinary word, deleting positions \(i<j\) gives the same word only if all letters from \(i\) through \(j\) are equal: comparison of the letters of the two resulting words between these positions gives each equality in succession. Hence the two positions must be in one current sign run. Such a run contains at least two tokens because the positions were distinct. Deleting one leaves the run nonempty and preserves its status as final or nonfinal. For a nonfinal run, its two letter counts distinguish the types removed, whereas for a final run only the total length matters. In either stated case all other data remain the same. This proves the equivalence. \(\square\)

**Theorem 6.** If \(\tau\in\mathcal X\) and \(1\leq\sigma\leq\tau\), then \([\sigma,\tau]\) is dual CL-shellable.

**Proof.** Fix any four-corner word \(w=w_1\cdots w_N\) representing \(\tau\), with original token indices \(1,\ldots,N\). In a maximal chain read downward from \(\tau\), maintain an actual subset \(I\) of retained indices representing the current element by \(P(w_I)\); initially all indices are retained.

By Lemma 4, every cover below this element is represented by deleting a token from \(I\). There may be more than one token giving this same lower element. Choose the largest original index \(i\) among them, delete that token, and label the cover by \(-i\). The choice is unique and depends only on the preceding deletion history and the two elements of the cover. Thus this defines a downward chain-edge labeling, consistent on initial segments of maximal chains.

Fix an arbitrary top-rooted subinterval with upper element represented by the retained set \(I\) along the given root chain, and with lower element \(v\). It suffices to prove the increasing/lexicographically first chain condition for this root. Write the current upper word as \(w_I\) with its original, inherited indices in increasing order. A deletion is called feasible if the permutation that remains still contains \(v\).

First there exists a maximal chain with increasing labels, given by greedily deleting the largest feasible index until \(v\) is reached. If the upper element is different from \(v\), Lemma 4 supplies an embedding using a subset of the current tokens, so some deletion outside that subset is feasible. The chosen token is necessarily the latest representative of its cover, because any other token giving the same cover would also be feasible. Suppose a later step after deleting an index \(i\) could delete a larger retained index \(j>i\) feasibly. The final word after deleting \(j\) and all intervening deleted tokens is a subword of the word that existed immediately before deletion \(i\) with just \(j\) removed. Its permutation still contains \(v\) by feasibility and Lemma 4. Thus \(j\) was already feasible at that earlier step, contradicting the choice of \(i\). The greedy indices therefore strictly decrease and the labels strictly increase. At every step the chosen label is the smallest among feasible covers, so this chain is lexicographically first.

It remains to prove uniqueness of an increasing chain. Let \(T\subseteq I\) be the set of token indices retained when such a chain reaches \(v\). All omitted indices in \(I\setminus T\) must be deleted in strictly descending order (no index can occur twice). If \(v=1\), then \(T\) is empty and there is at most one such deletion chain. Otherwise, partition the sign word of \(w_T\) into its maximal runs. These runs and their type counts (except for the final run) or total count (for the final run) are fixed by \(v\), by Lemma 4.

We claim that, in every nonfinal run of \(w_T\), each letter type uses the earliest available occurrences of that type after the last retained index of the preceding run (or after the beginning, for the first run). Suppose not. Then there is a retained index \(p\) in this run and an omitted index \(q<p\) of the same type, after the preceding run's last retained index, which should have been used instead of a later occurrence. Between \(q\) and \(p\) there is no retained opposite-sign token, since all retained tokens in this range belong to the current run. At the instant when \(q\) is to be deleted, all omitted indices greater than \(q\) have already been deleted. Hence \(p\) and \(q\) lie in the same current sign run, of the same type. By Lemma 5 deleting \(p\) would give the same cover as deleting \(q\); the canonical representative is at least \(p>q\). This contradicts the rule that \(q\) is the chosen deletion. It proves the claim.

For the final run of \(w_T\), the same argument works for an omitted \(q<p\) of the same **sign**, even if its type differs. At its deletion time all greater omitted indices are gone, and there is no retained opposite-sign token after \(q\) because \(p\) is in the final retained run and \(q\) comes after the preceding retained run. Thus \(q\) and \(p\) lie in the same current *final* sign run. Lemma 5 again contradicts the choice of \(q\). The final run must therefore use the earliest available occurrences of its sign after the last index retained in the preceding run.

These claims specify \(T\) uniquely from left to right: in each nonfinal target run, take the earliest required number of each of its two types, independently, beyond the last selected index of the preceding run, and then proceed beyond the largest selected index in the present run. In the final target run, take the earliest required total number of indices with its sign. If the demand is zero for one type, no indices of that type are selected. This determination is conditional on an increasing chain's existence, already established by greediness. The possibility that a target nonfinal run might use a token in the current upper final run causes no ambiguity: it would need a retained opposite-sign token later, which cannot exist in the upper final run. Arbitrary inherited types in a terminal monotone run are therefore harmless.

Consequently every increasing chain has the same final set \(T\). The omitted indices must be deleted in the same descending order, and applying those deletions to \(w_I\) determines the chain of permutations. This proves uniqueness. The argument held for every rooted subinterval, not only the initial interval, and the lexicographically first condition was proved above. The reverse-position labeling is therefore a dual CL-labeling. \(\square\)

By the known necessity of goodness for shellability, Theorem 6 in particular implies that no interval with top in \(\mathcal X\) contains a disconnected subinterval of rank at least three. The theorem establishes the shellability direction unconditionally on this explicit pattern class, including intervals with bottom 1, arbitrarily many alternations in the decomposition tree, and no fixed number of descents. It does not say that all separable intervals are shellable.

## 5. Reproducibility and relation to prior work

The accompanying Python program uses only the standard library. It implements three types of finite regression checks.

* For all \(4^N\) four-corner words of each length \(0\leq N\leq6\), it compares actual permutation patterns with the patterns obtained by retaining the anchor. For each distinct bottom permutation it checks that the number of increasing chains using the canonical latest-index convention is exactly one. The test includes arbitrary representatives, not only canonical words, so it also exercises the terminal-run ambiguity.
* It generates all nonempty separable permutations through length seven by direct and skew sums. From actual pattern sets and Möbius recursion on the containment poset, it detects goodness and checks the sign inequality on the good intervals.
* In the same finite family it computes canonical trees and gap words independently from the extremal-value cut positions, checks the monotonicity of \(J\), and compares the observed elements of equal-\(J\) positive-skeleton intervals with the exact Cartesian product of generalized subword factors. The order comparisons inside those intervals are also checked against the word orders.

The original problem, the prior results for layered permutations and generalized subword order, and the recursion used here are from McNamara–Steingrímsson [1]. In addition to the known necessity and rank-three case, [1] records Cohen–Macaulayness checks for good separable intervals with top length at most nine, and sign checks with top length at most ten and in one further specified length pair. Those checks are not counted as new. Smith's theorem for intervals whose endpoints have the same number of descents [4] applies in the full permutation pattern poset, without a separability assumption; that theorem is also prior work and neither of our two structural hypotheses is restricted to it. Smith's later poset-fibration criterion [5, Theorem 5.23] provides another sufficient condition for shellability, involving recursive atom orderings of spaces of embeddings. We do not assume that criterion holds for general separable intervals.

The construction of the X-class and its four-letter corner representation are prior work [2,3]. In particular, the enumeration and geometric realization of this class are not our results. The reverse-position chain label, with a distinguished anchor and a proof of uniqueness that allows arbitrary final-run orientation, is the argument used here to prove shellability in the pattern order. The fixed-\(J\) theorem uses the earlier generalized-subword shellability theorem as a factor theorem, rather than asserting that earlier theorem as new.

A bounded check for earlier same-core material used one ordinary GitHub search for the authors' names and the shellability/separability terms. The two matching result files belonged to the same catalog at a fixed revision [6] and concerned unrelated work on orientation multisets and packing counts. Targeted searches of the research literature, including the X-class and skew-merged permutation terminology, identified the established encoding, enumeration, fixed-descents and embedding-fibration results noted above, but we did not find a proof of the specific three assertions established here. This limited check is not a claim of absolute priority.

Reproduce the accompanying finite checks with

    python3 -B verify.py

The expected standard output is recorded in verification.txt. The mathematical arguments for the three theorems do not rely on a finite length cutoff.

## References

[1] P. R. W. McNamara and E. Steingrímsson, *On the topology of the permutation pattern poset*, Journal of Combinatorial Theory, Series A **134** (2015), 1–35. DOI: [10.1016/j.jcta.2015.02.009](https://doi.org/10.1016/j.jcta.2015.02.009). Actual preprint used: [arXiv:1305.5569v2](https://arxiv.org/pdf/1305.5569v2), Corollary 5.7 (p. 15), Definition 7.2 (p. 17), Theorem 7.3 (p. 19), Theorem 7.5 (pp. 22–24), Proposition 8.1 equation (8.1) (p. 25), Conjecture 9.2 and sign-check discussion (pp. 29–30), and Lemma 9.3 (p. 30).

[2] S. Elizalde, *The X-class and almost-increasing permutations*, Annals of Combinatorics **15** (2011), 51–68. DOI: [10.1007/s00026-011-0082-9](https://link.springer.com/article/10.1007/s00026-011-0082-9). Actual preprint used: [arXiv:0710.5168v1](https://arxiv.org/pdf/0710.5168v1), Section 3, Lemma 3.1 and subsequent bijection (pp. 3–4), crediting S. Waton's 2007 thesis for the X-class.

[3] M. H. Albert, M. D. Atkinson and V. Vatter, *Subclasses of the separable permutations*, Bulletin of the London Mathematical Society (2011). DOI: [10.1112/blms/bdr022](https://doi.org/10.1112/blms/bdr022). Actual preprint used: [arXiv:1007.1014v1](https://arxiv.org/pdf/1007.1014v1), pp. 7–8 and Proposition 3.4.

[4] J. P. Smith, *Intervals of permutations with a fixed number of descents are shellable*, Discrete Mathematics (2016), [arXiv:1405.2560v4](https://arxiv.org/abs/1405.2560v4).

[5] J. P. Smith, *On the Möbius function and topology of general pattern posets*, Electronic Journal of Combinatorics **26**(1) (2019), P1.49. Actual preprint used: [arXiv:1705.08676v2](https://arxiv.org/pdf/1705.08676v2), Theorem 5.23 (p. 21).

[6] Fixed-revision catalog checked in the bounded GitHub search: [FACTORY.md](https://github.com/the-omega-institute/mathesis-catalog/blob/0f349d2f67318c8cf3ddd5cf436e8b4cf6740af5/FACTORY.md) and [repositories.json](https://github.com/the-omega-institute/mathesis-catalog/blob/0f349d2f67318c8cf3ddd5cf436e8b4cf6740af5/repositories.json). The returned excerpts concerned different problems and are not mathematical inputs to the proofs.
