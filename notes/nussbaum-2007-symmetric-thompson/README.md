---
title: "The Thompson-metric Denjoy–Wolff conjecture on finite-dimensional symmetric cones"
date: "2 January 2027"
geometry: margin=1in
---

## Abstract

Nussbaum's Conjecture 4.23 (2007) asks whether the convex hull of all norm accumulation points of all forward orbits of a fixed-point-free Thompson-metric nonexpansive map on the interior of a finite-dimensional closed pointed cone lies in its boundary. We prove the conjecture for every finite-dimensional symmetric cone, with no order-preservation or homogeneity assumption on the map. In fact, if any finite norm accumulation point exists, there is a single nonzero positive linear functional that tends to zero along every forward orbit. We prove this conclusion for general finite-dimensional cones in the case of positive metric escape rate, and for cones with a specified common-anchor geodesic contraction property also in the zero-rate case. The latter uses contracting resolvents whose anchors vary along the orbit, a bound uniform in the anchor, and normalized reverse order gauges on the closed cone. The common-anchor property for symmetric cones is a theorem of Gunawardena and Walsh. The previously known polyhedral and precompact-orbit cases are not new. In particular, the result does not settle the zero-rate case on arbitrary cones or claim a new theorem for the Hilbert projective metric.

## 1. Question and statement

Let \(V\) be a finite-dimensional real vector space and \(C\subset V\) a closed, convex, pointed cone with nonempty interior \(C^\circ\). The order is \(x\le_C y\) if \(y-x\in C\). Pointed means \(C\cap(-C)=\{0\}\). We may assume \(\dim V\ge 1\), since the zero-dimensional case has no fixed-point-free self-map of its nonempty interior.

For \(x\in C\) and \(p\in C^\circ\), write

\[
 M(x/p)=\inf\{\lambda\ge 0:x\le_C\lambda p\}.
\]

In particular \(M(0/p)=0\). The Thompson metric on the interior is

\[
 d_T(x,y)=\log\max\{M(x/y),M(y/x)\}.
\]

For a map \(g:C^\circ\to C^\circ\) its norm omega-limit set at \(x\) is

\[
 \omega(x;g)=\{q\in V:\exists\, n_i\to\infty,\ g^{n_i}(x)\to q
                   \text{ in norm}\}.
\]

This set consists of finite limits, not limits of normalized projective points. Roger D. Nussbaum [1, p. 236, Conjecture 4.23] proposes that for any fixed-point-free \(d_T\)-nonexpansive \(g\),

\[
 \operatorname{conv}\left(\bigcup_{x\in C^\circ}\omega(x;g)\right)
 \subseteq\partial C. \tag{1}
\]

His discussion credits Brian Lins for the polyhedral case and explicitly leaves even the strictly convex case open. The subsequent theorem of Lemmens, Lins, Nussbaum and Wortel [2, Theorem 1.3, p. 673; Theorem 3.2, p. 678] proves (1) for finite-dimensional cones if even one orbit has norm-precompact closure. Their Corollary 3.5 also gives a common positive linear functional vanishing on all norm omega-limit sets in the precompact case. In finite dimensions this norm-precompactness is equivalent to norm-boundedness; it is not equivalent to having a finite subsequential limit.

A symmetric cone here means the closure of a nonempty open convex homogeneous self-dual cone in a finite-dimensional real inner-product space. Equivalently, it is a cone of squares of a Euclidean Jordan algebra, with an appropriate linear identification. This class includes the Lorentz cones, the positive semidefinite matrix cones over the real and complex numbers and quaternions, the exceptional symmetric cone, and finite products of such cones.

**Theorem 1.** Let \(C\) be any finite-dimensional symmetric cone, and let \(g:C^\circ\to C^\circ\) be Thompson-metric nonexpansive and fixed-point-free. Then (1) holds. More precisely, if at least one forward orbit has at least one finite norm accumulation point, there exists a nonzero positive linear functional \(\phi\) on \(V\) such that, for every \(z\in C^\circ\),

\[
                     \lim_{n\to\infty}\phi(g^n(z))=0. \tag{2}
\]

Thus all finite norm accumulation points belong to a single proper exposed face \(C\cap\ker\phi\). If there are no such points, (1) is vacuous; we do not assert (2) in that case.

We prove a slightly more general metric criterion, stating its hypothesis precisely. Denote \(d_T\) by \(d\).

**Common-anchor property.** For each \(y,z\in C^\circ\) select a constant-speed Thompson-metric geodesic \(\gamma_{y,z}:[0,1]\to C^\circ\) from \(y\) to \(z\), satisfying, for every \(y,z,w\in C^\circ\) and \(0\le t\le1\),

\[
                  d(\gamma_{y,z}(t),\gamma_{y,w}(t))
                    \le t\,d(z,w). \tag{3}
\]

No assertion about every possible choice of geodesics is made.

**Theorem 2 (criterion).** Let \(C\) be a finite-dimensional closed, convex, pointed cone with nonempty interior and let \(g\) have the properties in (1). If (3) holds, then the conclusions of Theorem 1 hold.

**Proposition 3 (positive escape).** In the same setting as Theorem 2, (3) may be omitted if the metric escape rate

\[
               \tau=\lim_{n\to\infty}\frac{d(x,g^n(x))}{n}
\]

is strictly positive. As in Theorem 1, the conclusion (2) is conditional on the existence of a finite norm accumulation point somewhere.

We use the common-anchor contraction theorem of Gunawardena and Walsh [3, Proposition 1 and Corollary 1, p. 199] to deduce Theorem 1 from Theorem 2. Proposition 3 is proved separately because it does not need geodesics. We give the order-gauge and moving-resolvent arguments in detail.

## 2. Metric and order preliminaries

Fix an interior vector \(e\). The order-unit norm is

\[
 \|v\|_e=\inf\{r\ge0:-re\le_C v\le_C re\},\qquad v\in V.
\]

The interior hypothesis makes this finite, and pointedness makes it a norm. Indeed, an ordinary ball about \(e\) contained in \(C\) gives an upper bound by a constant times the ordinary norm; an unbounded order interval \([-e,e]\) would, by normalizing an unbounded sequence and taking a unit-norm limit, give a nonzero vector in \(C\cap(-C)\). Thus \([-e,e]\) is compact and the two norms are equivalent. For \(x\in C\), \(\|x\|_e=M(x/e)\).

The dual cone is \(C^*=\{\phi\in V^*: \phi(x)\ge0\text{ for all }x\in C\}\), and its normalized state section is

\[
                      S=\{\phi\in C^*: \phi(e)=1\}.
\]

Every nonzero member of \(C^*\) is strictly positive on every interior vector: if \(p\in C^\circ\), then a small ordinary ball centered at \(p\) is in \(C\), and a functional zero at \(p\) would vanish on every direction. Separation for the closed convex cone shows that \(S\) is nonempty. It is compact, since it is closed and each member satisfies \(|\phi(v)|\le\|v\|_e\). By separation again,

\[
                 M(x/p)=\max_{\phi\in S}\frac{\phi(x)}{\phi(p)}
                           \quad(x\in C,\ p\in C^\circ). \tag{4}
\]

The denominator is positive on the compact section \(S\). Formula (4) in particular includes \(x=0\). For \(x\in C^\circ\), \(\min_{\phi\in S}\phi(x)>0\).

A closed Thompson ball of radius \(R\ge0\) about \(p\in C^\circ\) is exactly

\[
                       [\exp(-R)p,\exp(R)p]_C. \tag{5}
\]

It is convex and norm compact, and lies in \(C^\circ\), because \(C^\circ+C\subset C^\circ\). The norm topology on the interior agrees with the Thompson topology. For example, if \(v\) is small in the order-unit norm at \(p\), then \((1-\|v\|_p)p\le_C p+v\le_C(1+\|v\|_p)p\), showing norm-to-metric continuity; (5) gives the reverse implication. In particular the Thompson space is proper and complete. We will use the elementary multiplicative order bound

\[
 M(x/z)\le M(x/y)M(y/z)
 \quad (x\in C,\ y,z\in C^\circ), \tag{6}
\]

obtained by chaining the two order comparisons.

For a fixed-point-free map as above, every orbit escapes every Thompson ball. Here are the details of the standard bounded-orbit reduction. By Całka's theorem, in a metric space in which every bounded subset is totally bounded, a nonexpansive map having an orbit with a bounded subsequence has all orbits metrically bounded; see the exact formulation used in [2, Theorem 3.4, p. 681]. The hypothesis holds by (5). Furthermore a metrically bounded orbit \(x_n=g^n(x_0)\) would itself imply a fixed point. Set \(D=\sup_n d(e,x_n)<\infty\) and

\[
 K=\{z\in C^\circ:\limsup_{n\to\infty}d(z,x_n)\le D\}.
\]

This set contains \(e\), is closed in \(C^\circ\) (the limsup function is 1-Lipschitz), and is convex: for any two members \(z,w\) and any \(\epsilon>0\), both are eventually in each ball of radius \(D+\epsilon\) about \(x_n\); use convexity of (5) and then let \(\epsilon\downarrow0\). The triangle inequality gives \(K\subseteq\{z:d(e,z)\le2D\}\), so \(K\) is norm compact by (5). Nonexpansivity and deletion of one initial term of a sequence show \(g(K)\subset K\). The map is norm continuous on \(K\) and Brouwer's fixed point theorem applies. This proves the assertion about escape from every metric ball. As a consequence, any finite norm omega-limit point of a fixed-point-free map must lie in \(\partial C\), since an interior limit would give a metrically bounded subsequence.

Suppose henceforth that at least one finite norm omega-limit point exists. Choose an orbit \(x_n=g^n(x_0)\) having such a point and use \(e=x_0\) for normalization. Write

\[
                        s_k=d(e,x_k),\qquad s_0=0.
\]

The sequence is subadditive by nonexpansivity. Thus Fekete's lemma gives the escape rate \(\tau=\inf_{k\ge1}s_k/k\ge0\), with \(s_k/k\to\tau\). This limit is independent of the chosen initial point: the corresponding distances for two initial points differ by at most twice their original distance. For every orbit anchor \(y=x_j\), all \(k\ge0\) satisfy

\[
                 d(y,g^k(y))\le s_k. \tag{7}
\]

Fix a subsequence \(y_i=x_{n_i}\to q\in\partial C\), where \(n_i\to\infty\), and thus \(M(y_i/e)\) is bounded above. The limit \(q=0\) is allowed. Also \(R_i=d(e,y_i)\to\infty\).

## 3. Normalized reverse gauges on the closed cone

For each \(p\in C^\circ\) define the function on the *closed* cone

\[
               \psi_p(x)=\frac{M(x/p)}{M(e/p)},\qquad x\in C. \tag{8}
\]

Formula (4) expresses (8) as a maximum of positive linear forms:

\[
 \psi_p(x)=\max_{\phi\in S}w_p(\phi)\phi(x),\qquad
 w_p(\phi)=\frac{1}{\phi(p)M(e/p)}\in(0,1]. \tag{9}
\]

There is some \(\phi_p\in S\) for which \(w_p(\phi_p)=1\), by (4) with \(x=e\). In particular,

\[
 \phi_p(x)\le\psi_p(x)\le M(x/e),\qquad
 \psi_p(e)=1,\qquad
 |\psi_p(x)-\psi_p(z)|\le\|x-z\|_e\quad(x,z\in C). \tag{10}
\]

The last inequality holds because each form in (9) is 1-Lipschitz in the order-unit norm. This uniform control at boundary points, not only interior points, is important.

For any sequence \(p_i\in C^\circ\), the Arzelà–Ascoli theorem on compact subsets of \(C\), diagonal selection, and compactness of \(S\) give a subsequence (relabeled) such that

\[
       \psi_{p_i}\longrightarrow\psi\text{ locally uniformly on }C,
       \qquad \phi_{p_i}\longrightarrow\phi\in S. \tag{11}
\]

Consequently \(\psi\) is nonnegative, continuous, normalized at \(e\), and \(\psi\ge\phi\). In particular \(\psi\) is positive on the interior.

For clarity we also record a direct criterion identifying a limit of normalized metric distances. Put

\[
 \begin{split}
 D_i&=\exp(d(e,p_i)),\\
 A_i&=M(e/p_i)/D_i,\qquad B_i=M(p_i/e)/D_i,\\
 h_i(x)&=d(x,p_i)-d(e,p_i)\qquad (x\in C^\circ).
 \end{split} \tag{12}
\]

Then \(\max(A_i,B_i)=1\). If \(B_i\to0\), eventually \(A_i=1\), and

\[
 \exp(h_i(x))=
 \max\left\{\psi_{p_i}(x),\ \frac{M(p_i/x)}{D_i}\right\}. \tag{13}
\]

The second term in the maximum is at most \(B_i M(e/x)\) by (6); it tends to zero for fixed interior \(x\). The first term converges to the positive value \(\psi(x)\). Thus along a subsequence as in (11),

\[
                         h_i(x)\longrightarrow\log\psi(x)
                                \quad(x\in C^\circ). \tag{14}
\]

In the arguments below, the functions (8) are already defined at the finite boundary limits, while logarithms are taken only at interior points. No classification of all Thompson horofunctions is required.

## 4. Positive escape: proof of Proposition 3

Assume \(\tau>0\). Take an increasing sequence of record indices \(k_i\) for the real sequence \(s_k-\tau k/2\). Such indices tend to infinity because this sequence is unbounded above, as follows from \(s_k/k\to\tau>0\). Set \(p_i=x_{k_i}\). For each fixed \(m\ge0\) and \(k_i\ge m\), nonexpansivity and the record property give

\[
 \begin{split}
 d(x_m,p_i)&\le s_{k_i-m}\\
            &\le s_{k_i}-\tau m/2.
 \end{split}
\]

Therefore \(h_i(x_m)\le-\tau m/2\), with \(h_i\) defined at (12).

Pass to a subsequence satisfying (11), and also make \(B_i\to b\in[0,1]\). For every \(x\in C^\circ\), the inequality \(x\le_C M(x/e)e\) and (6) give

\[
 \frac{M(p_i/x)}{D_i}\ge \frac{B_i}{M(x/e)}. \tag{15}
\]

If \(b>0\), then (12) and (15) imply

\[
 -\tau m/2\ge \log b-\log M(x_m/e) \quad\text{for all }m\ge0.
\]

This is impossible along \(m=n_i\) of the finite norm cluster fixed in Section 2, because \(M(x_{n_i}/e)\) is bounded above and \(n_i\to\infty\). Hence \(b=0\), and (14) applies. We conclude

\[
              0\le\phi(x_m)\le\psi(x_m)\le\exp(-\tau m/2).
\]

Thus \(\phi(x_m)\to0\). Section 6 transfers this estimate to all other orbits and proves the proposition.

The metric record argument is the elementary positive-drift metric-functional method associated with Karlsson [4]; see also Gaubert and Vigeral [5]. The point here is that the existence of a finite norm subsequential limit excludes any surviving forward-gauge component by (15), so the metric-functional estimate gives a common positive supporting functional on the cone.

## 5. Zero escape: orbit-anchored resolvents

Now assume \(\tau=0\) and the common-anchor property (3). We prove (2) in this remaining case. The use of centers varying with the orbit will allow the limit of the resolvents to detect the specific finite norm cluster \(q\), even though the orbit need not be norm bounded.

### 5.1. A uniform estimate for moving anchors

For \(0<\epsilon<1\), let \(t=1-\epsilon\). For any \(y\in C^\circ\) define

\[
              F_{\epsilon,y}(z)=\gamma_{y,g(z)}(t).
\]

By (3) and nonexpansivity, \(F_{\epsilon,y}\) is a \(t\)-contraction of the complete Thompson space into itself. It has a unique fixed point \(p=p(\epsilon,y)\), by the Banach contraction theorem.

Assume the anchor \(y=x_j\) is on the selected orbit and put \(D=d(p,y)\). For \(k\ge1\), compare \(p=\gamma_{y,g(p)}(t)\) with \(\gamma_{y,g^k(y)}(t)\), and use constant speed and (7). This gives

\[
 \begin{split}
 d(p,g^k(y))
 &\le t\,d(g(p),g^k(y))+\epsilon\,d(y,g^k(y))\\
 &\le t\,d(p,g^{k-1}(y))+\epsilon s_k.
 \end{split}
\]

Iterating from \(k=0\),

\[
            d(p,g^k(y))\le t^kD+
                       \epsilon\sum_{j=1}^k t^{k-j}s_j.
\]

Since \(D\le s_k+d(p,g^k(y))\), we have the anchor-independent estimate

\[
 (1-t^k)D\le s_k+\epsilon\sum_{j=1}^k t^{k-j}s_j
             \le 2\max_{1\le j\le k}s_j. \tag{16}
\]

Take \(k=\lceil1/\epsilon\rceil\). Then \(1-t^k\ge1-\exp(-1)\). Moreover \(\max_{j\le k}s_j=o(k)\): for every \(\alpha>0\), eventually \(s_j\le\alpha j\), and the finitely many earlier values are bounded. Since \(\epsilon k\le1+\epsilon\), (16) proves

\[
 \eta(\epsilon):=\sup_{y\in\{x_0,x_1,\ldots\}}
                 \epsilon d(p(\epsilon,y),y)
                   \ \longrightarrow\ 0
                     \quad(\epsilon\downarrow0). \tag{17}
\]

The supremum in (17) is finite for each \(\epsilon\) by (16). Uniformity over orbit anchors is the crucial feature of the estimate.

### 5.2. Selecting the contraction parameters near a finite cluster

Recall \(y_i=x_{n_i}\to q\) in norm and \(R_i=d(e,y_i)\to\infty\). Discard a finite initial segment so that \(R_i>1\), and set

\[
 \delta_i=\max\left\{R_i^{-1/2},
             \sqrt{\sup_{0<\epsilon\le R_i^{-1/2}}\eta(\epsilon)}\right\}.
\]

By (17) the suprema are finite for all sufficiently large \(i\) and \(\delta_i\to0\). Now choose

\[
             \epsilon_i=\delta_i/R_i,\qquad p_i=p(\epsilon_i,y_i).
\]

For large \(i\), \(0<\epsilon_i\le R_i^{-1/2}<1\). By definition,

\[
 \epsilon_i R_i=\delta_i\to0,\qquad
 \frac{d(p_i,y_i)}{R_i}
   \le\frac{\eta(\epsilon_i)}{\delta_i}
   \le\delta_i\to0. \tag{18}
\]

In particular \(d(p_i,y_i)=o(R_i)\), but we do not require convergence of \(p_i\) in norm. Since \(M(y_i/e)\) is bounded, say by \(L>0\), comparison in Thompson distance gives

\[
              M(p_i/e)\le L\exp(d(p_i,y_i)).
\]

On the other hand \(d(e,p_i)\ge R_i-d(p_i,y_i)\). Hence, using (12),

\[
              B_i\le L\exp(-R_i+2d(p_i,y_i))\to0. \tag{19}
\]

Thus eventually \(A_i=1\) and \(M(e/p_i)=\exp(d(e,p_i))\). From (8),

\[
 \psi_{p_i}(y_i)\le
       \frac{\exp(d(p_i,y_i))}{M(e/p_i)}
       \le\exp(-R_i+2d(p_i,y_i))\to0. \tag{20}
\]

Select a subsequence as in (11). By (10), local uniform convergence, and \(y_i\to q\), (20) gives

\[
                               \psi(q)=0. \tag{21}
\]

In particular this conclusion holds also at \(q=0\). Equations (19) and (14) give \(h_i(x)\to\log\psi(x)\) at every interior \(x\).

### 5.3. Invariance of the limiting reverse gauge

Write \(t_i=1-\epsilon_i\) and \(F_i=F_{\epsilon_i,y_i}\). Since \(p_i=F_i(p_i)\), by contraction and constant speed we have for every \(x\in C^\circ\)

\[
 \begin{split}
 d(p_i,g(x))
 &\le d(p_i,F_i(x))+d(F_i(x),g(x))\\
 &\le t_i\, d(p_i,x)+\epsilon_i\,d(y_i,g(x)).
 \end{split}
\]

Subtract \(d(e,p_i)\) and use \(d(p_i,x)\ge0\), obtaining

\[
                    h_i(g(x))\le h_i(x)+\epsilon_i\,d(y_i,g(x)).
\]

The error tends to zero by (18), because

\[
       \epsilon_i d(y_i,g(x))
       \le \epsilon_i R_i+\epsilon_i\,d(e,g(x))\to0.
\]

Using (14) at \(x\) and \(g(x)\) yields

\[
              \log\psi(g(x))\le\log\psi(x),
                  \qquad\text{hence }\psi(g(x))\le\psi(x). \tag{22}
\]

Along the original orbit, the nonnegative sequence \(\psi(x_n)\) is now nonincreasing. Along its subsequence \(y_i\) it tends to \(\psi(q)=0\) by (21). Therefore \(\psi(x_n)\to0\). By (11), \(\phi\le\psi\) on \(C\), giving

\[
                               \phi(x_n)\to0. \tag{23}
\]

This proves the zero-escape estimate needed for Theorem 2. The construction uses the standard contraction-resolvent idea, as in the metric-functional construction of [5, Definition 5 and Theorem 16]. Here, unlike a construction using a fixed center, (16)–(18) control the choice of varying centers at a finite boundary accumulation point in the zero-escape case. The limit (21) and inequality (22) together are what produce a common support functional even without a norm-precompact orbit.

## 6. Transfer to every orbit and the exposed face

In either the positive- or the zero-rate proof we have a single \(\phi\in S\) such that \(\phi(x_n)\to0\). For any \(z\in C^\circ\), nonexpansivity gives

\[
 d(g^n(z),x_n)\le d(z,e)
       \quad\Longrightarrow\quad
 g^n(z)\le_C \exp(d(z,e))x_n.
\]

Positivity of \(\phi\) now proves \(0\le\phi(g^n(z))\le\exp(d(z,e))\phi(x_n)\to0\). This is (2) simultaneously for every initial point.

Finite norm limits lie in \(C\) by closedness, and continuity of \(\phi\) makes them all lie in \(C\cap\ker\phi\). Since \(\phi\ge0\) on \(C\), this set is a closed exposed face of \(C\). It is proper because \(\phi(e)=1\); it does not meet \(C^\circ\), by positivity of states there. Its convexity puts the convex hull in (1) in \(\partial C\). This completes the proof of Theorem 2 and Proposition 3, including the vacuous case in which all the norm omega-limit sets are empty.

## 7. Symmetric cones and an illustration

For the open part of a finite-dimensional symmetric cone, Gunawardena and Walsh [3, Section 3, pp. 198–199] select geodesics via the symmetric-cone power operation. Equation (4) of that paper establishes their constant speed for the Thompson metric. Specifically their Proposition 1 and Corollary 1 on p. 199 give, for each common initial point and \(0\le t\le1\), contraction by the factor \(t\) in Thompson distance between points at parameter \(t\) on these selected geodesics. Their proof uses the order-preserving power operation and its scaling property on the symmetric cone; the corollary includes the endpoints. This is exactly (3), not a claim that all Thompson geodesics enjoy (3). Their theorem is for symmetric cones, with no restriction to strictly convex ones or to the real positive definite matrix cone. The criterion in Theorem 2 requires no other Jordan-algebra properties. Thus Theorem 1 follows.

For example, consider the Lorentz cone

\[
                 C=\{(u,v)\in\mathbb R\times\mathbb R^d:
                                     u\ge\|v\|_2\},\qquad d\ge2.
\]

It is symmetric. Any proper exposed face is either \(\{0\}\) or a ray, by the self-duality and strict convexity of its unit section (equivalently by equality in the Euclidean Cauchy–Schwarz inequality). Consequently all nonzero finite norm omega-limit points of all orbits lie on the same boundary ray, when such points exist. They need not be asserted to be the same point. The two-dimensional Lorentz cone is polyhedral and is already covered by the old polyhedral theorem.

For the real positive semidefinite matrix cone, a nonzero positive functional is \(X\mapsto\operatorname{tr}(QX)\) for \(Q\ne0\) positive semidefinite. Thus (2) says this trace tends to zero for every orbit; all finite accumulation points \(X\) have \(\operatorname{tr}(QX)=0\), so they annihilate the range of \(Q\). This last implication follows because \(Q^{1/2}XQ^{1/2}\) is positive semidefinite with trace zero, hence is zero.

The accompanying finite verifier checks exact rational examples of the gauge inequalities in Section 3, including normalization at \(e\), the uniform Lipschitz estimate at boundary vectors, and a sequence of example center/anchor pairs exhibiting the distinction in (18)–(20) between relative metric closeness and boundedness in norm. These are illustrations of the algebraic estimates, not evidence substituted for the analytical proof.

## 8. Scope and provenance

The original question is about arbitrary finite-dimensional closed pointed cones and arbitrary fixed-point-free Thompson nonexpansive maps. Our conclusion covers the symmetric cones and, without assuming (3), positive escape whenever a finite norm accumulation exists. The new case of the symmetric-cone theorem beyond the old one-precompact-orbit theorem includes arbitrary zero-escape maps with no norm-bounded orbit but with a finite subsequential limit. We do not assume that the map preserves order, is homogeneous, is an isometry, or acts projectively. No existence of such exceptional orbit dynamics on any particular cone is needed or asserted. The zero-rate argument is not a claim that arbitrary cones admit (3); the canonical geodesic bounds for general Thompson cones in Nussbaum and Walsh [6] do not supply that hypothesis in general.

Gunawardena–Walsh [3] also study asymptotic cycles and Hilbert-metric dynamics, not just geodesics. Gaubert–Vigeral [5] develop general metric-functional / escape-rate tools, including on symmetric cones. We use and credit these inputs explicitly. The earlier polyhedral result credited to Lins in [1] and the norm-precompact theorem of [2] are unaffected. The Hilbert projective metric is a different metric on normalized cone sections; in particular the December 2026 Lemmens–Walsh preprint [7] addresses the Hilbert problem. This note does not claim that result or derive its proof. The recent fixed-point-set and iteration results of Lins [8] are likewise distinct from the stated norm omega-limit conclusion.

Targeted checks of the cited primary sources and current research titles and abstracts did not locate the precise symmetric-cone Thompson theorem or the varying-anchor zero-rate argument with (2). This is a limited priority check, not an absolute priority claim. The present note is an independent argument with the stated old mathematical inputs; the analytic proof and illustrative exact calculation are intended to be independently checkable. No external peer-review or journal publication is claimed.

## References

[1] R. D. Nussbaum, *Fixed point theorems and Denjoy–Wolff theorems for Hilbert's projective metric in infinite dimensions*, Topological Methods in Nonlinear Analysis **29** (2007), 199–249. [Author's full paper](https://sites.math.rutgers.edu/~nussbaum/Pubs/DW-TMNA.pdf), Conjecture 4.23, p. 236.

[2] B. Lemmens, B. Lins, R. D. Nussbaum and M. Wortel, *Denjoy–Wolff theorems for Hilbert's and Thompson's metric spaces*, Journal d'Analyse Mathématique **134** (2018), 671–718. [DOI 10.1007/s11854-018-0022-2](https://doi.org/10.1007/s11854-018-0022-2); [author's full paper](https://sites.math.rutgers.edu/~nussbaum/Pubs/Lemmens2018_Article_Denjoy-Wolff.pdf). Theorems 1.3, 3.2, 3.4 and Corollary 3.5.

[3] J. Gunawardena and C. Walsh, *Iterates of maps which are non-expansive in Hilbert's projective metric*, Kybernetika **39** (2003), 193–204. [Publisher's full paper](https://www.kybernetika.cz/content/2003/2/193/paper.pdf); Section 3, Proposition 1 and Corollary 1, pp. 198–199.

[4] A. Karlsson, *Non-expanding maps and Busemann functions*, Ergodic Theory and Dynamical Systems **21** (2001), 1447–1457. [Author's full paper](https://www.unige.ch/~karlssob/etds.pdf).

[5] S. Gaubert and G. Vigeral, *A maximin characterisation of the escape rate of non-expansive mappings in metrically convex spaces*, Mathematical Proceedings of the Cambridge Philosophical Society **152** (2012), 341–363. [arXiv:1012.4765](https://arxiv.org/abs/1012.4765); [author's full paper](https://www.cmap.polytechnique.fr/~gaubert/COURSM2/DENJOY/FURTHERREADING/GaubertVigeralCambridge.pdf), especially Definition 5 and Theorem 16.

[6] R. D. Nussbaum and C. Walsh, *A metric inequality for the Thompson and Hilbert geometries*, [arXiv:math/0405130](https://arxiv.org/abs/math/0405130), especially the symmetric-cone discussion and Theorem 1.

[7] B. Lemmens and C. Walsh, December 2026 preprint, [arXiv:2612.21224v1](https://arxiv.org/abs/2612.21224v1), Hilbert-metric result (distinct problem).

[8] B. Lins, Journal of the Korean Mathematical Society **62** (2025), 285–304, [DOI 10.4134/JKMS.J240009](https://doi.org/10.4134/JKMS.J240009), fixed-point sets and Krasnosel'skii iteration for Thompson nonexpansive maps.
