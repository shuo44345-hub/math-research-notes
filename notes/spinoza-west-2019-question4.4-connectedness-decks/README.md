---
title: "Smaller cards suffice to recognize connectedness of graphs"
---

# Abstract

Let $\mathcal D_k(G)$ be the multiset of unlabeled $k$-vertex induced subgraphs of an $n$-vertex finite simple graph $G$. We prove that $\mathcal D_k(G)$ determines whether $G$ is connected whenever $k\ge\lceil7n/8\rceil$, and moreover whenever $n\ge3000$ and $k\ge\lceil41n/50\rceil$. This strictly improves the previous general linear threshold of Groenland, Johnston, Scott and Tan, including the approximately $0.8931n$ asymptotic refinement reported in that paper. Our proof applies classical discrete orthogonal polynomials to their neighborhood-size moment construction, using the one-sided support restriction that arises from a component of a disconnected reconstruction. We also prove a smaller-card recognizability result for connected graphs with a small nonempty $2$-core by recovering decks of a contracted graph. We do not resolve the conjectured general half-order threshold of Spinoza and West.

# 1. The problem and results

All graphs are finite, undirected and simple. For a graph $G$ on $n$ vertices and an integer $1\le k\le n$, its $k$-deck $\mathcal D_k(G)$ consists of all induced graphs $G[S]$ over $k$-element subsets $S$ of the vertex set, considered as unlabeled graphs with multiplicity. A graph property is recognizable from the $k$-deck if any two $n$-vertex graphs with that deck agree on the property.

Spinoza and West [1, Question 4.4 of the revised author manuscript; Question 1.9 of the original arXiv version] ask for the least card order $k$ ensuring universal recognizability of connectedness, and specifically whether $\lfloor n/2\rfloor+1$ suffices for $n\ge6$. Their conjecture in [1, Conjecture 2.2] also concerns connectedness from the deck obtained by deleting a specified number of vertices. The half-order lower obstruction is already known from [1]: a path on $n$ vertices and the disjoint union of a cycle on $\lceil n/2\rceil+1$ vertices with a path on $\lfloor n/2\rfloor-1$ vertices have the same $k$-deck for $k\le\lfloor n/2\rfloor$ (in the nondegenerate range $n\ge6$).

The important recent general upper bound is [2, Theorem 5], by Groenland, Johnston, Scott and Tan, which gives recognizability of connectedness for $k\ge9n/10$. That paper uses a neighborhood-size moment argument and a positive-real-root bound of Schur type. It additionally observes, at the end of the proof of Theorem 5, that its proof works when
$$\sqrt{2(1-\epsilon)\epsilon\log(e/\epsilon)+2\log(2)/n}
\le1-2\epsilon,$$
where $k\ge(1-\epsilon)n$. The asymptotic refinement reported there is $\epsilon\approx0.1069$, or card order approximately $0.8931n$. We compare our results with this stronger previously reported limit rather than merely with the rounded statement $9n/10$.

For special classes, Kostochka, Nahvi, West and Zirlin [3, Theorem 1.2 and Corollary 1.3] establish half-order recognition of acyclic graphs and trees, with the small exception of order five and card order three. The result on the $2$-core below uses their theorem rather than reproving that forest case. Their earlier result [4] determines connectedness from the $(n-3)$-deck for $n\ge7$.

**Theorem 1.** For every $n\ge1$, connectedness of $n$-vertex graphs is recognizable from the $k$-deck whenever
$$k\ge\left\lceil\frac{7n}{8}\right\rceil. \tag{1}$$

**Theorem 2.** For every $n\ge3000$, connectedness of $n$-vertex graphs is recognizable from the $k$-deck whenever
$$k\ge\left\lceil\frac{41n}{50}\right\rceil. \tag{2}$$

**Theorem 3.** Let $G$ be a connected $n$-vertex graph with nonempty $2$-core of order $h$. Suppose $1\le k\le n$ and
$$ k\ge h+1,\qquad k\ge h+\left\lfloor\frac{n-h+1}{2}\right\rfloor. \tag{3}$$
Then every graph with the same $k$-deck as $G$ is connected. In particular this gives a threshold $n/2+O(h)$ for connected graphs with small nonempty $2$-core, including connected unicyclic graphs of small cycle length.

We also record in Section 6 a bounded-degree consequence of the neighborhood moment calculation.

# 2. Deck moments and an endpoint polynomial

We first recall the counting ingredient from [2, Lemma 8 and the proof of Theorem 5]. A $k$-deck determines the number of induced copies of any graph on $j\le k$ vertices: sum its copy counts across all $k$-cards and divide by $\binom{n-j}{k-j}$. In particular, it determines all smaller decks. The same double-counting argument works for copies of a fixed subgraph that need not be induced.

Fix a connected graph $C$ of order $h\le k$ and, in a graph $G$, let $\mathcal C(G)$ be the family of vertex sets $S$ such that $G[S]\cong C$. For $S\in\mathcal C(G)$ define its external neighbor count
$$b_G(S)=\bigl|\{x\in V(G)\setminus S:\text{some vertex of }S\text{ is adjacent to }x\}\bigr|.$$
The $k$-deck determines, for every $0\le j\le k-h$,
$$F_j(G;C)=\sum_{S\in\mathcal C(G)}\binom{b_G(S)}j. \tag{4}$$
Indeed, this is the number of pairs $(S,U)$ of vertex subsets with $S\subseteq U$, $G[S]\cong C$, $|U|=h+j$, and every vertex of $U\setminus S$ adjacent to at least one vertex of $S$. For each isomorphism type of $(h+j)$-card the number of such distinguished subsets $S$ can be computed from the card, and summing with the multiplicities determined by the $k$-deck gives (4). In particular, if $G$ and $H$ have equal $k$-decks and $c_i$ is the difference of their counts of copies $S$ with external neighbor count $i$, then
$$\sum_i c_i P(i)=0\quad\text{for every polynomial }P\text{ of degree at most }k-h. \tag{5}$$
This follows because the binomial polynomials $\binom{x}{j}$ with $0\le j\le k-h$ form a basis of that polynomial space. The zero-neighbor count for a connected $C$ is specifically the number of components isomorphic to $C$.

The polynomial needed here is an elementary discrete orthogonal polynomial for the uniform grid. This is a classical construction (the Hahn family for uniform weights; see [5]); for clarity we derive its norm and signs directly, rather than assuming a polynomial approximation result.

**Lemma 4 (endpoint estimate).** Let $M\ge1$ and let $0\le d\le M-1$ be integers. There is a real polynomial $P_{M,d}$ of degree $d$ such that
$$P_{M,d}(0)=1,\qquad
\sum_{j=1}^M P_{M,d}(j)^2=\frac1{A(M,d)},\qquad
A(M,d)=\frac{(2d+1)(M+d)!(M-d-1)!}{(M!)^2}. \tag{6}$$
For odd $d$, it also satisfies $P_{M,d}(j)<0$ whenever $j>M$.

**Proof.** Write $(x)_{\underline d}=x(x-1)\cdots(x-d+1)$, with the value one for $d=0$. Set
$$f(x)=(x)_{\underline d}(x-M)_{\underline d},\qquad
R_d(x)=\Delta^d f(x),$$
where $\Delta f(x)=f(x+1)-f(x)$ is the forward difference. The leading coefficient of the degree-$d$ polynomial $R_d$ is $(2d)!/d!$.

Let $q$ be any polynomial, and write $\nabla q(y)=q(y)-q(y-1)$ for the backward difference. We have the finite summation-by-parts identity
$$\sum_{x=0}^{M-1}R_d(x)q(x)
=(-1)^d\sum_{y=d}^{M-1} f(y)\nabla^d q(y). \tag{7}$$
To check it, expand the forward difference on the left as $\sum_{j=0}^d(-1)^{d-j}\binom dj f(x+j)$ and set $y=x+j$. The terms with $y\in\{0,\ldots,d-1\}\cup\{M,\ldots,M+d-1\}$ vanish by the defining factors of $f$. For every remaining $y\in\{d,\ldots,M-1\}$, all values $x=y-j$ belong to the original range, giving exactly the right hand side. Hence $R_d$ is orthogonal on the grid $\{0,\ldots,M-1\}$ to all polynomials of degree smaller than $d$.

Apply (7) with $q=R_d$, for which $\nabla^dR_d=(2d)!$. For $d\le y\le M-1$,
$$(-1)^d f(y)=(d!)^2\binom yd\binom{M+d-1-y}{d}.$$
The sum of the two-binomial product is $\binom{M+d}{2d+1}$: choose $2d+1$ elements of $\{0,\ldots,M+d-1\}$ and let the median element be $y$. It follows that
$$\sum_{x=0}^{M-1}R_d(x)^2
=(2d)!(d!)^2\binom{M+d}{2d+1}
=\frac{(d!)^2(M+d)!}{(2d+1)(M-d-1)!}. \tag{8}$$
At $x=-1$, only the term $j=0$ survives in the forward difference, since $f(j-1)=0$ for $1\le j\le d$. Therefore
$$R_d(-1)=(-1)^d d!\frac{(M+d)!}{M!}. \tag{9}$$
Define $P_{M,d}(x)=R_d(x-1)/R_d(-1)$. Equations (8) and (9) yield (6).

For the sign statement, $R_d$ has $d$ distinct simple roots in $(0,M-1)$ when $d\ge1$. Otherwise, let $Q$ be the product of the distinct factors $x-r$ corresponding to its sign-changing roots in that open interval. If there were fewer than $d$ such roots, $Q$ would have degree below $d$. The real polynomial $R_dQ$ has constant sign throughout the interval, except for zeros, and by continuity the same sign at grid points including the endpoints. It is nonzero at at least one of the $M$ grid points since $R_d$ has degree at most $M-1$, and a root of $Q$ is also a root of $R_d$. Consequently its sum over the grid could not vanish, contradicting orthogonality. Thus all roots are simple and in that open interval, so $R_d(x)>0$ for $x>M-1$ by its positive leading coefficient. The denominator in (9) is negative for odd $d$, giving the stated sign. (For $d=0$ only (6) is required.) This proves the lemma.

In particular (6) implies
$$|P_{M,d}(j)|\le A(M,d)^{-1/2}\quad(1\le j\le M). \tag{10}$$

# 3. The all-order $7/8$ bound

Suppose that two $n$-vertex graphs with equal $k$-decks are $G$, which is disconnected, and $H$, which is connected. Write $r=n-k$. If $r=0$, the deck consists of the whole graph and the assertion is immediate, so assume $r\ge1$. Because the connected graph $H$ has some connected induced subgraph on $k$ vertices (take a connected vertex set of the required size by successively adding neighboring vertices), there is a connected $k$-card also in $G$. It lies in a component of order at least $k$. A component $C$ in the remaining vertices therefore has order $1\le h\le r$.

Use the notation for neighborhood counts from Section 2, with this fixed connected $C$. The two graphs have the same number $m$ of induced copies of $C$, since $h\le k$. Let $c_j$ be the number of copies counted in $G$ with external neighbor count $j$ minus the corresponding number in $H$. Then
$$c_0\ge1,\qquad \sum_j |c_j|\le2m. \tag{11}$$
The first inequality follows because $C$ is a component of $G$ and no proper nonempty connected induced subgraph of the connected $H$ can have empty external neighborhood. All counts have support in $\{0,\ldots,n-h\}$.

Set $N=n-h$ and $d=k-h=N-r$. With $r\ge1$ we have $d\le N-1$, so Lemma 4 applies with $M=N$. By (5) and (10),
$$0=\sum_{j=0}^N c_jP_{N,d}(j)
\ge 1-\frac{2m}{\sqrt{A(N,d)}}. \tag{12}$$
We show that the right hand side is strictly positive if $n\ge8r$, which will prove Theorem 1.

For fixed $r\ge1$,
$$A(N,N-r)=\frac{(2N-2r+1)(2N-r)!(r-1)!}{(N!)^2}.$$
This expression is increasing as an integer function of $N\ge n-r$: the ratio at $N+1$ to that at $N$ equals
$$\frac{2N-2r+3}{2N-2r+1}\,
\frac{(2N-r+2)(2N-r+1)}{(N+1)^2}>1.$$
Here $N>r$, so both factors in the second numerator are larger than $N+1$; the first fraction is also larger than one.

As $h\le r\le n/8$, the copy count satisfies $m\le\binom nh\le\binom nr$. Also $N\ge n-r$. Consequently
$$\frac{A(N,N-r)}{4m^2}\ge
\frac{2n-4r+1}{4r}\cdot
\frac{(2n-3r)!(r!)^3}{(n!)^2}. \tag{13}$$
For fixed $r$, this last expression increases with $n\ge8r$: the prefactor increases, and the factorial ratio at $n+1$ to that at $n$ is $(2n-3r+2)(2n-3r+1)/(n+1)^2>1$. It thus suffices to check $n=8r$.

Using the usual Stirling inequalities
$$\sqrt{2\pi m}(m/e)^m\le m!\le
\sqrt{2\pi m}(m/e)^m e^{1/(12m)}\quad(m\ge1),$$
we obtain
$$\frac{(13r)!(r!)^3}{((8r)!)^2}
\ge \frac{2\pi\sqrt{13}}8 r
\left(\frac{13^{13}}{8^{16}}\right)^r e^{-1/(48r)}>1. \tag{14}$$
Indeed $13^{13}=302875106592253>281474976710656=8^{16}$, $r\ge1$, and the prefactor times $e^{-1/(48r)}$ is larger than one, for example using $\pi>3$, $\sqrt{13}>3$ and $e^{-1/(48r)}\ge1-1/(48r)\ge47/48$. At $n=8r$ the first fraction in (13) is $(12r+1)/(4r)>3$. Thus (13) is strictly greater than one, contradicting (12). This establishes (1) for $r\ge1$ as well as the trivial case $r=0$.

# 4. The one-sided count: $41/50$ for large orders

We again suppose $G,H$ have the same $k$-deck, with $G$ disconnected and $H$ connected. As before, if $k=n$ there is nothing to prove; otherwise put $r=n-k$ and use a component $C$ of $G$ with order $1\le h\le r$ outside a component containing a connected $k$-card. The same $m,c_j$ satisfy (11) and (5).

Here we use a further consequence of the existence of the component $C$ in $G$. Any induced copy of this connected graph is either its own component on the vertex set of $C$, or lies entirely outside that vertex set. Every latter copy has all of its external neighbors among the remaining $n-2h$ vertices outside the two disjoint vertex sets under consideration. Thus
$$m\le1+\binom{n-h}{h},\qquad
c_j\le0\quad\text{for }j>M:=n-2h. \tag{15}$$
In the second inequality we use the order of subtraction $G-H$; the counts for $G$ there are zero, whereas the counts for $H$ are nonnegative. We did not assume that the connected graph $H$ has any degree bound or a component of order $h$. Its total copy count $m$ is equal to that of $G$ by the common $k$-deck.

Put $J=k-h=M-(r-h)\le M$. For our new threshold $n\ge3000$ and $k\ge41n/50$, both $M$ and $J$ are at least $16n/25$. Choose $d$ to be the largest odd integer at most $\min(J,M-1)$. It is positive, satisfies $J-2\le d\le J$, and meets the hypotheses of Lemma 4. In particular its oddness makes the tail of $P_{M,d}$ negative. By (5), (10), (11) and (15), including this tail with its known sign, we have
$$\begin{aligned}
0=\sum_{j=0}^{n-h}c_jP_{M,d}(j)
&=c_0+\sum_{j=1}^{M}c_jP_{M,d}(j)+\sum_{j>M}c_jP_{M,d}(j)\\
&\ge1-\frac{2m}{\sqrt{A(M,d)}}. 
\end{aligned} \tag{16}$$
We now give estimates ensuring $\sqrt{A(M,d)}>2m$ uniformly on the stated range.

## 4.1. Factorial estimates including rounding

For $0\le z\le1$, let
$$\phi(z)=\tfrac12\bigl((1+z)\log(1+z)+(1-z)\log(1-z)\bigr),$$
and let the binary entropy function in natural logarithms be
$$H(z)=-z\log z-(1-z)\log(1-z),$$
using the continuous convention $0\log0=0$.

Rewrite the expression in (6) as
$$A(M,d)=\frac{2d+1}{M-d}\frac{(M+d)!(M-d)!}{(M!)^2}.$$
The fraction preceding the factorial ratio is at least one on the range considered: $d\ge J-2\ge16n/25-2$ and $M-d\le r-h+2\le9n/50+2$, while $M-d\ge1$. For any positive integer $a$, elementary integral comparison for the increasing function $\log x$ gives
$$a\log a-a+1\le\log(a!)\le a\log a-a+1+\log a.$$
Applying the lower bounds to the numerator factorials and the upper bound to the denominator gives
$$\tfrac12\log A(M,d)\ge M\phi(d/M)-\log M. \tag{17}$$

Rounding $J$ down to $d$ loses at most $\log M+1$ in the first term of (17). To see this, the derivative of $M\phi(x/M)$ for $0\le x<M$ is
$$\tfrac12\log\frac{M+x}{M-x},$$
which is nonnegative and increasing. Since $J-d\le2$, the loss is bounded by
$$\frac12\int_{M-2}^M\log\frac{2M}{M-x}\,dx=\log M+1.$$
The integral is finite, so this also handles $J=M$. Together with $M\le n$, we obtain
$$\tfrac12\log A(M,d)\ge M\phi(J/M)-2\log n-1. \tag{18}$$

On the other hand, $\binom{a}{b}\le\exp(aH(b/a))$ for $0\le b\le a$: substitute $z=b/a$ in $1=(z+1-z)^a\ge\binom ab z^b(1-z)^{a-b}$, with continuous interpretation at the endpoints. Using (15) we therefore have
$$\log(2m)\le\log4+(n-h)H\bigl(h/(n-h)\bigr). \tag{19}$$

Let $\epsilon=r/n\le9/50$ and $t=h/n\in(0,\epsilon]$. Subtract (19) from (18). The result is at least
$$nF_\epsilon(t)-2\log n-1-\log4, \tag{20}$$
where
$$\begin{aligned}
F_\epsilon(t)
&=(1-2t)\phi\left(\frac{1-\epsilon-t}{1-2t}\right)
 -(1-t)H\left(\frac{t}{1-t}\right)\\
&=\tfrac12\bigl((2-\epsilon-3t)\log(2-\epsilon-3t)
 +(\epsilon-t)\log(\epsilon-t)\bigr)
 +t\log t-(1-t)\log(1-t).
\end{aligned} \tag{21}$$
The second form follows by expanding and cancelling the terms in $(1-2t)\log(1-2t)$.

## 4.2. A uniform analytic inequality

For fixed $t$, in the interior $t<\epsilon\le9/50$ the partial derivative with respect to $\epsilon$ of (21) is
$$\frac{\partial F_\epsilon(t)}{\partial\epsilon}
=\tfrac12\log\frac{\epsilon-t}{2-\epsilon-3t}<0.$$
Thus by continuity $F_\epsilon(t)\ge F_{9/50}(t)$ on $0\le t\le\epsilon\le9/50$.

Set $F=F_{9/50}$. On $0<t<9/50$, putting $a=2-9/50-3t$ and $b=9/50-t$, differentiation gives
$$F'(t)=\log t+\log(1-t)-\tfrac32\log a-\tfrac12\log b,$$
$$F''(t)=\frac1t-\frac1{1-t}+\frac9{2a}+\frac1{2b}>0.$$
All assertions also concern the continuous extension of $F$ at the endpoints. In particular its graph is above its tangent at any interior point.

We use the single rational point $t_0=171/1000$, at which $a=1307/1000$ and $b=9/1000$. The following simple rational log enclosures suffice:
$$F(t_0)>\frac{72}{10000},\qquad
|F'(t_0)|<\frac1{1000}. \tag{22}$$
For reproducibility, these inequalities can be certified without any floating-point comparisons. For any positive rational argument in the formulas above, write $x=2^p y$, with integer $p$ and $1\le y<2$. With $z=(y-1)/(y+1)$, define
$$L(y)=2\sum_{j=0}^{11}\frac{z^{2j+1}}{2j+1},
\qquad
U(y)=L(y)+\frac{2z^{25}}{25(1-z^2)}.$$
The usual power series for the logarithm, or its integral, gives $L(y)\le\log y\le U(y)$. The same enclosure at $y=2$ gives bounds on $\log2$, and signed interval addition bounds $p\log2+\log y$. Applying these rational interval rules to the four values $1307/1000$, $9/1000$, $171/1000$, $829/1000$ proves (22). For orientation, the resulting enclosure for $F(t_0)$ lies between $0.00723199800$ and $0.00723199802$, and that for $F'(t_0)$ lies between $0.00003685252$ and $0.00003685255$; it is the rational inequalities (22), not these descriptive decimals, that are used. The accompanying code performs these exact rational operations.

Convexity and the tangent inequality at $t_0$ yield the desired uniform estimate
$$F_\epsilon(t)\ge F(t)\ge F(t_0)+F'(t_0)(t-t_0)
>\frac{72}{10000}-\frac{9/50}{1000}>\frac7{1000}. \tag{23}$$
This estimate controls the entire interval, including its endpoints, not just a numerical sample of values of $t$.

Combining (20) and (23), we find
$$\tfrac12\log A(M,d)-\log(2m)
>\frac{7n}{1000}-2\log n-1-\log4>0\qquad(n\ge3000).$$
For the last inequality at $n=3000$, use $\log3000<9$ and $\log4<2$ (for instance $e>5/2$ gives both inequalities); then the right hand side is positive. It increases thereafter because its derivative is $7/1000-2/n>0$ for $n\ge3000$. Hence $\sqrt{A(M,d)}>2m$, contradicting (16). This proves Theorem 2 including the indicated integer rounding and all $1\le h\le r$.

The improvement over [2] uses not only the known moment method but the component-derived one-sided support in (15) and the odd endpoint polynomial sign in (10) and Lemma 4. The construction in Section 2 is not a new family of orthogonal polynomials.

# 5. Small nonempty $2$-cores

The $2$-core of a graph is obtained by repeatedly deleting vertices of degree below two; it is the unique largest induced subgraph of minimum degree at least two, or empty. To see uniqueness, any vertex set inducing a graph of minimum degree at least two remains present in every step of this deletion procedure.

Let $G$ satisfy the hypotheses of Theorem 3. Write $C$ for the induced graph on its nonempty $2$-core, and $U$ for its vertex set, of order $h$. Then $C$ is connected: if two components of the core were different, take a path between them with internal vertices outside the core. The induced subgraph on the core and those internal vertices would have minimum degree at least two, contradicting maximality. Any induced copy of $C$ in $G$ has minimum degree at least two, so its vertices lie in the core and the copy must be on exactly $U$. This is the unique induced copy of $C$.

Every component of $G-U$ is a tree: any outside cycle itself would survive the $2$-core deletion process. Each such tree component has at least one attachment edge to the core because $G$ is connected. It has at most one such edge, since if it had two distinct attachment edges, the path in the outside tree between their outside endpoints, together with the core, would form a larger induced subgraph of minimum degree at least two. This argument includes the case of a common outside endpoint, with its two distinct core neighbors; it also includes the case of a common core endpoint. Thus contracting all of $C$ to one vertex yields a simple tree $G^*$ on $n'=n-h+1$ vertices.

Consider now an arbitrary graph $H$ with the same $k$-deck as $G$. Since $k\ge h+1$, the deck determines the number of induced copies of $C$ and the number of vertex sets of order $h+1$ containing a copy of $C$ together with an outside vertex adjacent to two or more vertices of the copy. The former is one and the latter is zero in $G$, hence also in $H$. Consequently $H$ contains a unique induced copy of the connected $C$ (we do not assume a priori that this is the $2$-core of $H$), and no outside vertex has multiple neighbors there. Contracting that copy yields a simple graph $H^*$ on $n'$ vertices. There are no parallel edges to the contracted vertex because of the just established external-neighbor property, and its internal edges disappear under contraction.

We show that the original deck determines the entire $s$-deck of the contracted graph, where
$$s=k-h+1.$$ 
This uses uniqueness of the copy of $C$. We describe the procedure for either of $G,H$ with the distinguished vertex set denoted by $U$.

- An $s$-card of the quotient containing the contracted vertex corresponds exactly to a $k=(h+s-1)$-card of the original graph containing all of $U$. In every such original card the unique induced copy of $C$ can be identified, and contracting it gives the desired $s$-card, with multiplicity.
- For the $s$-cards of the quotient not containing the contracted vertex, start with the original $s$-deck and subtract the multiset of cards $S$ that intersect $U$. To count the latter cards, fix $j=|S\cap U|\ge1$. Then $S\cup U$ has size $h+s-j\le k$. From the reconstructed $(h+s-j)$-deck, retain the cards containing all of the distinguished $U$, identifiable again by uniqueness of $C$. For each occurrence of such a card, take all vertices outside its distinguished $U$ and every $j$-element subset of $U$. Record the induced graphs on these $s$-vertex sets. Every original $S$ with $|S\cap U|=j$ is counted exactly once because its union with $U$ and its intersection with $U$ specify this procedure uniquely. Sum over $1\le j\le\min(h,s)$ and subtract with multiplicities from the original $s$-deck. The remainder is the multiset of cards disjoint from $U$, exactly as needed.

Every deck invoked in these steps has card order at most $k$ and is therefore available by smaller-deck counting. This proves $\mathcal D_s(G^*)=\mathcal D_s(H^*)$.

By (3), $s\ge\lfloor n'/2\rfloor+1$. The tree $G^*$ is recognizable as a tree from this deck by [3, Corollary 1.3], except when $(n',s)=(5,3)$. In the exception, $n=h+4\ge7$ and $k=h+2=n-2$, so the original deck determines connectedness directly by the earlier $(n-3)$-deck result [4]. Otherwise $H^*$ is a tree by [3], hence connected. Contracting a connected graph within one component preserves whether the entire graph is connected, so $H$ is connected. This proves Theorem 3. Its hypotheses exclude the impossible quotient sizes requiring more than the available number of original vertices; if $k=n$, the assertion is immediate.

# 6. A bounded-degree consequence

For completeness, here is a direct quantitative consequence of (4) that gives another near-half threshold on restricted classes. Let a graph have maximum degree at most $D$, where $D\ge3$ is an integer, and $m_E$ edges, and put $Q=Dn-2m_E\ge0$. For $k\ge D+2$, existence of a star with $D+1$ leaves is detectable by counting subgraphs (not necessarily induced) on $D+2$ vertices. Therefore any other graph with the same $k$-deck also has maximum degree at most $D$ and the same edge count.

Assume $k>n/2$ and either
$$2k-n\ge Q\quad\text{or}\quad Dk\ge(D-1)n+2. \tag{24}$$
Then connectedness is recognizable among such graphs. In fact any putative disconnected and connected pair with the same deck provides a connected component $C$ of order $h\le n-k$ in the disconnected graph as above. For an induced copy of $C$ in either graph, the number of external neighbors is at most the number of edges leaving the copy, which is at most
$$B=Dh-2|E(C)|\le\min\{Q,(D-2)h+2\}.$$
Here the first upper bound follows by summing the nonnegative deficits $D-\deg(v)$ over the actual component $C$ in the disconnected graph, with its entire graph deficit equal to $Q$. The second follows from $|E(C)|\ge h-1$ by connectedness. Under the first part of (24) we have $k-h\ge2k-n\ge Q$, and under the second part $k\ge(D-1)(n-k)+2\ge(D-1)h+2$. Either suffices for $B\le k-h$. Thus the polynomial $\prod_{j=1}^B(1-x/j)$ (the constant one if $B=0$) has degree at most $k-h$ and exactly detects the zero external neighbor count in either graph. Equation (5) contradicts the positive difference at zero.

For instance, $k\ge\max\{5,\lceil(2n+2)/3\rceil\}$ suffices for maximum degree at most three. If $Q$ is bounded, $k>n/2$ with $2k-n\ge Q$ gives a half-order plus constant criterion, subject to $k\ge D+2$. A regular graph case can also be handled by elementary regularity detection and component saturation (the degree variance is determined from the $3$-deck); we regard this as a simple special case, not a new method. The derivation in this section is an explicit consequence of the neighborhood-count technique of [2], rather than a separate new general counting technique.

# 7. Scope and checks

Theorems 1 and 2 are uniform bounds over all finite simple graphs of their stated orders. Theorem 3 is a recognition theorem for connected graphs with a sufficiently small nonempty $2$-core; it does not reconstruct the original graph. Section 6 gives restricted degree or deficit ranges. In particular we do not claim that the conjectured general threshold $\lfloor n/2\rfloor+1$ has been attained. We also do not assert an absolute priority claim or external peer review.

The separate script `verify.py` verifies the endpoint polynomial identities and sign on finite ranges using exact integers and rationals, the rational logarithm certificate (22), the finite algebraic threshold estimates, and the neighborhood and contraction counting constructions on finite sample graphs. Its recorded output is `verification.txt`. These computational checks support the proof above; they do not replace its all-parameter mathematical arguments.

# References

1. H. Spinoza and D. B. West, *Reconstruction from the deck of $k$-vertex induced subgraphs*, Journal of Graph Theory 90 (2019), 497–522. [DOI 10.1002/jgt.22409](https://doi.org/10.1002/jgt.22409). [Revised author manuscript](https://www.dwest.web.illinois.edu/pubs/krecon.pdf), Question 4.4 and Conjecture 2.2; [earlier preprint arXiv:1609.00284v1](https://arxiv.org/pdf/1609.00284v1), Question 1.9.
2. C. Groenland, T. Johnston, A. Scott and J. Tan, *Reconstruction from smaller cards*, Israel Journal of Mathematics 273 (2026), 823–860. [DOI 10.1007/s11856-025-2858-3](https://doi.org/10.1007/s11856-025-2858-3). [Author manuscript](https://people.maths.ox.ac.uk/scott/Papers/smalltreerecon.pdf) and [arXiv:2103.13359v3](https://arxiv.org/pdf/2103.13359v3), Theorem 5 including its concluding remark, and Lemmas 8 and 11.
3. A. V. Kostochka, M. Nahvi, D. B. West and D. Zirlin, *Acyclic graphs with at least $2\ell+1$ vertices are $\ell$-recognizable*, Journal of Graph Theory 109 (2025), 184–200. [DOI 10.1002/jgt.23027](https://doi.org/10.1002/jgt.23027). [Revised author manuscript](https://dwest.web.illinois.edu/pubs/acycrec.pdf), Theorem 1.2 and Corollary 1.3.
4. A. V. Kostochka, M. Nahvi, D. B. West and D. Zirlin, *Degree lists and connectedness are 3-reconstructible for graphs with at least seven vertices*, Graphs and Combinatorics 36 (2020), 491–501. [DOI 10.1007/s00373-020-02131-6](https://doi.org/10.1007/s00373-020-02131-6). [arXiv:1904.11901](https://arxiv.org/abs/1904.11901).
5. NIST Digital Library of Mathematical Functions, [§18.19, Hahn Class: Definitions](https://dlmf.nist.gov/18.19), especially Table 18.19.1 (classical discrete orthogonal polynomials with uniform weights upon setting the two Hahn parameters to zero). The particular finite-difference calculations in Lemma 4 were proved explicitly above.

