# Two diameter ranges in the Csikvári–Lin tree homomorphism conjecture

## Abstract and scope

Write \(\operatorname{hom}(F,G)\) for the number of vertex maps sending every edge of a finite simple graph \(F\) to an edge of \(G\). Csikvári and Lin conjectured that for each \(n\ge5\) and every source tree \(T\), the path \(P_n\) minimizes \(\operatorname{hom}(T,G)\) among trees \(G\) of order \(n\) (Conjecture 1.7 in [CL14]). Their Theorem 1.6 reduces the problem to even \(n\ge6\) and the exceptional target \(D_n=Y_{1,1,n-3}\) (a path on \(n-1\) vertices with an extra leaf attached to the neighbor of one endpoint).

We prove two complementary sufficient conditions, for every even \(n\ge6\):

**Theorem.** Let \(T\) be any finite nonempty tree, with diameter \(d\). Then
\[
\operatorname{hom}(T,P_n)\le \operatorname{hom}(T,D_n)
\]
if either:

1. \(d\le n-1\); or
2. \(T\) has at least three vertices, \(\ell\) leaves, radius \(R=\lceil d/2\rceil\), and
\[
 R\le \frac{(n-1)^2}{8\log(8\ell)}.
\]

Here and below \(\log\) denotes the natural logarithm. By [CL14, Theorem 1.6] these conclusions give the original path-minimizing inequality for every target tree of the corresponding order. The new boundary in part 1 is \(d=n-1\), with no maximum degree, branch-vertex or order restriction. Part 2 reaches diameter of order \(n^2\) for each fixed number of leaves, including non-starlike sources. Part 1 also covers sources of arbitrarily many leaves at each fixed even target order, even when the quantitative condition fails. The cases of starlike source (at most one vertex of degree exceeding two), odd target order and nonexceptional targets were already covered by [CL14]. The unrestricted conjecture for larger source diameter is **not** resolved.

## 1. A height identity

Fix any root in \(T\), and independently assign increment \(+1\) or \(-1\) to each edge directed away from the root. Integrate along the edges, and normalize the smallest resulting integer height to zero. This bijects edge-sign assignments with integer height functions \(h\) satisfying \(|h(u)-h(v)|=1\) on every edge, up to additive translation. Write \(r(h)=\max h-\min h\) and \(b(h)=|\{v:h(v)=\min h\}|\).

For \(P_n\), each such configuration contributes \(\max(n-r(h),0)\) homomorphisms, by translation into the interval of levels \(0,\ldots,n-1\). For \(D_n\), fold the two twin leaves to level zero, leaving a weighted path on levels \(0,\ldots,n-2\). If \(r\le n-2\), there are \(n-2-r\) translations avoiding level zero, and the translation attaining level zero has \(2^b\) independent choices of twin leaves. For \(r>n-2\) there are no translations. A homomorphism to the folded path lifts in exactly the described ways, since level zero has the common neighbor at level one and no internal edges. Thus
\[
\operatorname{hom}(T,D_n)-\operatorname{hom}(T,P_n)
=S-B,\qquad
S=\sum_{r(h)\le n-2}(2^{b(h)}-2),\quad B=|\{h:r(h)=n-1\}|. \tag{1}
\]
For a one-vertex tree the identity also holds (both counts equal \(n\)); for a two-vertex tree each target has \(2(n-1)\) homomorphisms. If \(d\le n-2\), then \(B=0\) because height difference is bounded by graph distance. In the rest we may assume \(|V(T)|\ge3\).

## 2. The boundary diameter \(n-1\)

Let \(n=2k+2\), so \(k\ge2\), and let \(d=2k+1\). The unique central edge splits \(T\) into rooted halves \(A,B\), each of depth \(k\). Indeed the endpoints of a diametral path have depth \(k\) in their respective halves, and any greater depth would give a longer path to the opposite endpoint. All signs inside the halves are independent fair signs even after conditioning on the central edge sign.

For either half, assign its root height zero. Define \(X\) as the number of depth-\(k\) leaves reached by an all-minus path, and \(Z\) as the number of depth-\((k-1)\) vertices with at least one depth-\(k\) child that are reached by an all-minus path. Define
\[
 q=\mathbb P(X=0),\quad M=\mathbb E(2^X),\quad W=\mathbb E(2^Z\mathbf1_{\{X=0\}}),\quad
 p=1-q,\quad a=M+q-2,\quad w=W-q.
\]
These definitions also apply within subtrees at intermediate depths, using the remaining depth to the common boundary \(k\). At a depth-\((k-1)\) vertex with \(f\ge1\) deepest children, the corresponding triple is
\[
 (q,M,W)=(2^{-f},(3/2)^f,2^{1-f});
\]
if \(f=0\), it is \((1,1,1)\), because that vertex is not counted as a deepest parent. At vertices above this layer use the following recursion: a child triple becomes \(((1+q)/2,(1+M)/2,(1+W)/2)\) after averaging the sign of its edge (an up-edge contributes \(X=Z=0\)), and then take coordinatewise products over children by independence. Branches ending early have triple \((1,1,1)\).

We need two inequalities:
\[
0<q\le W\le1,\qquad M+W+q\ge3; \tag{2}
\]
and, at depth at least two from the chosen boundary,
\[
 MW\ge(3-W)/2. \tag{3}
\]
For (2), all bottom triples satisfy it: the sum is 3 for \(f=0,1,2\), and \(M>3\) for \(f\ge3\). Averaging preserves the sum inequality and the range conditions. For a product of two triples, \(M\ge1\) and \(W,q\le1\) imply that the gain \(M-1\) is superadditive under products, while the losses \(1-W,1-q\) are subadditive. Hence \(M-1\ge(1-W)+(1-q)\) is preserved. Induction gives (2).

For (3), the first averaging of a bottom triple gives \((M',W')=(1,1),(5/4,1),(13/8,3/4),(35/16,5/8)\) for \(f=0,1,2,3\), respectively. These satisfy (3); for \(f\ge4\), \(M'>3\) and \(W'\ge1/2\) suffice. Under products, the difference
\[
 \frac{(3-u)(3-v)}4-\frac{3-uv}2=\frac{3(1-u)(1-v)}4\ge0
\]
shows preservation for \(W=u,v\in(0,1]\). Under averaging, substitute \(M\ge(3-W)/(2W)\) into \(M'W'=(1+M)(1+W)/4\). The excess over \((3-W')/2\) is at least \(3(W+W^{-1}-2)/8\ge0\). Both roots are at least two layers from their deepest boundary, so (3) holds.

Now \(a=M+q-2\ge1-W\) by (2). We claim
\[
 a(q+W)\ge(1-W)^2. \tag{4}
\]
If \(W\ge1/2\), then \(q+W\ge1-W\), proving (4). If \(W\le1/2\), then (3) gives
\[
 a(q+W)\ge aW\ge MW-2W\ge \tfrac32-\tfrac52 W\ge (1-W)^2,
\]
where the final difference is \((1/2-W)(1+W)\).

We count the surplus in (1), using conditional expectation given each central edge sign. Normalize the central edge from \(A\) to \(B\) to have sign plus, so the two root heights are 0 and 1. The only possible width \(2k+1\) occurs when \(A\) contains a vertex at absolute height \(-k\) and \(B\) a vertex at absolute height \(1+k\): the width within a half is at most \(2k\), and the reverse order of the halves has difference at most \(2k-1\). Thus the probability of width \(n-1\) is \(p_Ap_B\), by sign symmetry and independence.

Use two disjoint classes of low-width configurations:

* If \(X_A>0\) and \(B\) has no depth-\(k\) all-plus leaf, then the width is at most \(2k=n-2\), the global minimum has multiplicity \(X_A\), and the expected surplus contributed is \(a_A q_B\), since \(\mathbb E[(2^X-2)\mathbf1_{\{X>0\}}]=M+q-2=a\).
* If \(X_A=0\) and \(X_B>0\), the minimum is \(1-k\). At least \(Z_A+X_B\) vertices attain it: no vertex in \(A\) is below that height and each counted deepest parent has exactly that height, while the counted leaves of \(B\) have height \(1-k\). The width is again at most \(2k\). The contributed expected surplus is at least
\[
 W_A(M_B-q_B)-2q_Ap_B=W_A a_B+2w_Ap_B.
\]

For the other sign of the central edge, exchange the two halves and translate the heights: exactly the same argument applies with \(A,B\) interchanged. Add the two conditional expected surpluses (each sign has probability \(1/2\), which cancels when comparing with the two conditional bad probabilities). The sum is at least
\[
 a_A(q_B+W_B)+a_B(q_A+W_A)+2w_Ap_B+2w_Bp_A.
\]
By AM–GM and (4) the first two terms sum to at least \(2(1-W_A)(1-W_B)\). Write \(1-W_i=p_i-w_i\); then the full bound is at least
\[
 2(p_A-w_A)(p_B-w_B)+2w_Ap_B+2w_Bp_A
 =2p_Ap_B+2w_Aw_B\ge2p_Ap_B.
\]
This pays both signs' width-\((n-1)\) probabilities, so \(S\ge B\). Formula (1) proves part 1 for \(d=n-1\).

## 3. A uniform surplus bound for narrow random height distributions

Let \(L=n-2\ge4\), and let \(\mathcal H_L\) be all height configurations of width at most \(L\), each normalized to minimum zero. For each such configuration the surplus \(2^b-2\) is nonnegative. We prove
\[
 |\mathcal H_L|\le 3S. \tag{5}
\]
This uses only the tree structure and at least three vertices.

A unique minimum \(v\) can be lifted by two units (all its neighbors have height 1), and then the heights renormalized. Denote the resulting configuration by \(g\). Width does not increase: if the old width is at least two, the new minimum is the old height 1 and the old maximum is unchanged; if the old width is one then the new width is one. Let
\[
 C(g)=\{v:g(v)=1,\ \text{all neighbors of }v\text{ have }g\text{-height }0\}.
\]
Every old unique minimum lifted to \(g\) must lie in \(C(g)\); its inverse is uniquely determined by the vertex, by lowering it two units and renormalizing.

If \(c=|C(g)|\ge2\), there are at most \(c\) unique-minimum preimages of \(g\). Lower simultaneously any subset \(U\subseteq C(g)\) of size at least two by two units, then renormalize. These vertices, all at the same height before lowering, are independent, so the result is again a height configuration, and its exact minimum set is \(U\). Its width is \(\operatorname{width}(g)+1\) if the width of \(g\) is at least two; this equals the width of any unique-minimum preimage. For \(g\) of width one the width after lowering is at most two, also allowed. Lifting all the new minima by two and renormalizing recovers \(g\), so the resulting repeated-minimum fibers for distinct \(g\)'s are disjoint. Taking \(U=C(g)\) contributes \(2^c-2\ge c\), sufficient to pay the unique-minimum preimages. The total count of this class is at most \(S\).

If \(c=1\) and \(g\) has a repeated minimum, the unique-minimum preimage is uniquely determined by \(g\), so at most \(S/2\) configurations belong to this class, as each repeated minimum contributes at least two.

If \(c=1\) and \(g\) has a unique minimum \(u\), then the original configuration has a unique level-one vertex, namely \(u\); its old minimum \(v\) is a leaf with unique neighbor \(u\). Lift \(u\) in \(g\) by two and renormalize once more. In original height coordinates \(v\) is now at height two, \(u\) at height three, and all other vertices have height at least two. Since the tree has at least three vertices, \(u\) has another neighbor, of old height two; hence the output has a repeated minimum. Its width is no larger than the original width (an original width two produces width one). From an output with \(b\) minima the choice of the old \(v\) is among those \(b\) vertices, and it must be a leaf, determining \(u\). The reverse two lowerings reconstruct the original height configuration uniquely, up to translation. Thus at most \(b\le2^b-2\) preimages charge each output, and the count of this class is at most \(S\).

Finally, the number of original configurations with a repeated minimum is at most \(S/2\). Adding the four class bounds proves (5). The same surplus may be charged across different classes, precisely as allowed by the factor 3.

Equip the \(2^{|V(T)|-1}\) sign assignments with the uniform measure. If \(\mathbb P(r(h)\ge n-1)\le1/4\), then by (5) the normalized surplus is at least \(\mathbb P(r(h)\le n-2)/3\ge1/4\). The normalized loss \(B/2^{|V(T)|-1}\) is at most \(1/4\). Hence (1) yields the desired inequality.

Choose the root at a center of \(T\). Every vertex lies on one of the \(\ell\) root-to-leaf paths, all of length at most \(R=\lceil d/2\rceil\). The height along any one of these paths before normalization is an ordinary symmetric random walk \(S_t\). For \(x>0\), the nonnegative exponential martingale \(\exp(\theta S_t)/(\cosh\theta)^t\), together with the maximal inequality (or stopping at the first crossing), gives
\[
 \mathbb P(\max_{0\le t\le r} S_t\ge x)\le \exp(-\theta x+r\theta^2/2)
\]
for \(\theta>0\), using \(\log\cosh\theta\le\theta^2/2\). The same holds for \(-S_t\). Taking \(r\le R\) and \(\theta=x/R\) bounds the probability that any such walk reaches absolute height at least \(x\) by \(2e^{-x^2/(2R)}\). Width at least \(n-1\) entails absolute height at least \((n-1)/2\) somewhere, since the unnormalized root height is zero. A union bound over the leaf paths therefore gives
\[
 \mathbb P(r(h)\ge n-1)\le2\ell\exp(-(n-1)^2/(8R)).
\]
The stated condition on \(R\) makes the right side at most \(1/4\). This proves part 2.

For each fixed \(\ell\ge4\), there are non-starlike trees of that leaf count obtained by stretching edges between branch vertices; their diameter can be chosen proportional to \(n^2\) with sufficiently small fixed coefficient, satisfying part 2 even at diameter exceeding \(n\). Moreover, at each fixed even \(n\ge6\), arbitrary numbers of disjoint paths of length \(k=(n-2)/2\) may be attached at each endpoint of a central edge; these have diameter \(n-1\), two branch vertices and arbitrarily many leaves. Part 1 applies even when part 2 does not.

## Prior work and limits

* [CL14] P. Csikvári and Z. Lin, *Graph homomorphisms between trees*, Electronic Journal of Combinatorics 21(4) (2014), P4.9, DOI [10.37236/4096](https://doi.org/10.37236/4096), [actual journal PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v21i4p9/pdf/). Theorem 1.3 includes even-KC monotonicity for arbitrary source trees and odd-KC for starlike source trees. Theorem 1.6 and its proof (p. 35) reduce to the exceptional even-order host, and Remark 5.12 describes a real four-vertex-target counterexample. The original conjecture is numbered 1.7 (pp. 5, 36). Neither that reduction nor the old source classes is claimed here as new.
* [CL15] P. Csikvári and Z. Lin, *Homomorphisms of trees into a path*, SIAM Journal on Discrete Mathematics 29(3) (2015), 1406–1422, DOI [10.1137/140993995](https://doi.org/10.1137/140993995), [author's PDF](https://csikvarip.web.elte.hu/tree_hom2_V3.pdf). Its fixed-path-target source comparison and Problems 5.1–5.2 concern different inequalities.
* [BCNS25] N. Behague, G. Crudele, J. A. Noel, and L. M. Simbaqueba, *Sidorenko-type inequalities for pairs of trees*, [arXiv:2305.16542v2](https://arxiv.org/html/2305.16542v2), Random Structures & Algorithms 67 (2025), e70026, DOI [10.1002/rsa.70026](https://doi.org/10.1002/rsa.70026). In particular, the work settles the question about source leaf counts and arbitrary common hosts asked in [CL15, Problem 5.2], rather than the fixed-source path-minimization of [CL14, Conjecture 1.7].

Targeted public literature and code searches, including the authors' follow-up and exact exceptional-host expressions, did not locate these two sufficient diameter ranges. This is a scoped prior-art observation, not a claim of exhaustive knowledge or absolute priority. The maximal random-walk bound used in part 2 is standard; the contribution there is the uniform factor-three bound (5) relating minima surplus to admissible height configurations. The result in part 1 is the all-branching central-edge factorization and its moment inequalities. The argument is mathematical and independent of any computational checks; the accompanying finite checks are regression tests only, not exhaustive verification of the unrestricted conjecture.
