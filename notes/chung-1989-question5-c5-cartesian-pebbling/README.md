# Exponentially accurate asymptotics for the pebbling number of Cartesian powers of the pentagon

An asymptotic partial answer to Fan R. K. Chung's 1989 Question 5. AI-assisted mathematical research note, independently checked within the research workflow; not externally peer reviewed.

## 1. Result and context

For a finite connected graph $G$, a configuration assigns a nonnegative integer number of pebbles to each vertex. A pebbling move removes two pebbles from a vertex and places one pebble at a neighbor. For an integer $t\ge1$, the $t$-pebbling number $\pi_t(G)$ is the least number such that every configuration of that size can put at least $t$ pebbles simultaneously at any specified target vertex by a sequence of legal moves. Thus $\pi_1(G)=\pi(G)$, the ordinary pebbling number. These are worst-case configuration parameters, not optimal pebbling parameters, which ask for the existence of a favorable initial configuration.

Write $G_n=C_5^{\square n}$ for the $n$-fold Cartesian product of the five-cycle, with $G_0$ the one-vertex graph. The product moves change one coordinate by an edge of that factor. Chung's original Question 5 [1, p. 472, Section 4] asks whether

$$
\pi(G_n)=5^n
\tag{1}
$$

for every positive integer $n$. The cases $n=1,2$ are known [1, 2]. In particular Herscovici and Higgins [2, Theorem 3.1] prove $\pi(G_2)=25$. Herscovici [3] established in 2026 that $\pi(C_5\square H)\le5\pi(H)$ for any connected graph $H$ with the odd two-pebbling property, and in particular $\pi(G_3)=125$. We cite the 2026 result from its actual published abstract and highlights, which state precisely these conclusions; our argument does not require its proof or any claim of closure of that property under Cartesian product. The odd two-pebbling property means that every configuration $C$ with $|C|+r(C)>2\pi(H)$ can deliver two pebbles to any specified vertex, where $r(C)$ counts vertices with an odd number of pebbles; the ordinary two-pebbling property instead counts nonempty vertices [4]. The two properties need not be equivalent. The previously known ordinary two-pebbling property of $G_2$ [5] and the exact formula $\pi_t(G_2)=16t+7$ for $t\ge2$ [6] are distinct results.

We give an unconditional asymptotic partial answer to (1).

**Theorem.** For every integer $n\ge0$ and every integer $0\le k\le n$,

$$
5^n\le \pi(G_n)\le
1+5^n+\frac{3\cdot5^n+4^{n-k}13^k-5\cdot4^{n-k}5^k}{(5/2)^k}.
\tag{2}
$$

In particular,

$$
0\le \pi(G_n)-5^n\le10(211/50)^n
\quad\text{and}\quad
\pi(G_n)=5^n+O(4.22^n).
\tag{3}
$$

Consequently $\pi(G_n)/5^n=1+O((211/250)^n)$ and the ratio tends to one. Thus Chung's proposed value is asymptotically correct, with an exponentially small relative error, without assuming odd two-pebbling of any unknown higher power. The exact value in (1) for $n\ge4$ is not settled by this theorem.

The method consists of two ingredients: a basic $t$-pebbling bound on powers from single-coordinate fibers, and an averaging argument over all possible intermediate target vertices in a separate block of coordinates. Only ordinary, integer pebbling moves are used.

## 2. Basic multi-pebbling estimate

For integers $j\ge0$ and $t\ge1$ set

$$
M_j(t)=\pi_t(G_j)-1.
$$

Equivalently $M_j(t)$ is the largest possible mass of a configuration failing to deliver $t$ pebbles to some specified target in $G_j$. The parameters are finite, since a sufficiently large pile can send a pebble along a path; on the one-vertex graph $M_0(t)=t-1$. Adding pebbles cannot decrease reachability, so the extremal failing-mass definition is equivalent to the minimum guaranteed-size definition.

We use the old formula

$$
\pi_t(C_5)=4t+1\qquad(t\ge1)
\tag{4}
$$

from Herscovici and Higgins [2, Propositions 2.1--2.2]. A direct consequence is that any configuration of mass $a$ on a copy of $C_5$ that can deliver at most $b$ pebbles to a specified vertex has $a\le4(b+1)$. Indeed otherwise (4) with $t=b+1$ would guarantee another pebble. This also applies for $b=0$.

**Lemma 1.** For every integer $j\ge0$ and $t\ge1$,

$$
M_j(t)\le4^jt+4\cdot5^j-5\cdot4^j.
\tag{5}
$$

**Proof.** Consider a configuration on $C_5\square G_{j-1}$ failing to deliver $t$ to the specified root $(0,r)$. For each $v\in V(G_{j-1})$ independently work in its $C_5$ fiber, and let $b_v$ be the maximum number of pebbles obtainable at $(0,v)$ using only that fiber. The maximum is attainable: every move decreases total mass, so only finitely many configurations can be reached. Because the fibers have disjoint vertex sets and no outside moves are used, all these maxima can be attained simultaneously. In the resulting $G_{j-1}$ layer discard the unused pebbles elsewhere. If $\sum_v b_v\ge\pi_t(G_{j-1})$, it would be possible to deliver $t$ pebbles to $(0,r)$, a contradiction. Thus this sum is at most $M_{j-1}(t)$. Formula (4) bounds the original mass in each fiber by $4b_v+4$. Consequently

$$
M_j(t)\le4M_{j-1}(t)+4\cdot5^{j-1}
\qquad(j\ge1).
\tag{6}
$$

Induction from $M_0(t)=t-1$ gives (5): substituting $4^{j-1}t+4\cdot5^{j-1}-5\cdot4^{j-1}$ into (6) yields $4^jt+4\cdot5^j-5\cdot4^j$. $\square$

This is only a baseline estimate; for the one-pebble case it gives a constant-factor upper bound rather than the asymptotic conclusion.

## 3. Averaged intermediate targets

For a finite connected graph $K$, a configuration $a$ on $K$ and a vertex $y$ of $K$, write $m_a(y)$ for the largest number of pebbles deliverable to $y$ from $a$ by legal moves on $K$. Let $p=\sum_x a(x)$ and let $d_K(x,y)$ denote graph distance. Define the distance weight

$$
W_a(y)=\sum_{x\in V(K)}a(x)\,2^{-d_K(x,y)}.
$$

We recall the elementary distance-potential observation: a move strictly decreasing distance to $y$ preserves this weight, since the weight of the receiving vertex is twice the weight of the sending vertex. In particular fix a breadth-first spanning tree of $K$ rooted at $y$. Process its nonroot vertices in decreasing order of depth, using all available pairs at each vertex to send pebbles to its parent, and leaving zero or one pebble there. Subsequent processing cannot send any pebble back to a processed vertex. At the end every nonroot vertex has at most one pebble, whereas the root may contain arbitrarily many. Conservation of $W_a(y)$ during this procedure gives

$$
m_a(y)\ge W_a(y)-\sum_{x\ne y}2^{-d_K(x,y)}.
\tag{7}
$$

This lower bound need not be an integer; the constructed root pile is an integer at least the right-hand side. It is a lower bound, not an assertion that all solvable configurations can be solved along shortest paths.

**Lemma 2 (averaged delivery).** Suppose $K$ is vertex-transitive with $N_K$ vertices. Put

$$
S_K=\sum_{x\in V(K)}2^{-d_K(x,y)}
$$

for any fixed $y$ (independent of $y$ by transitivity). Then every configuration $a$ on $K$ of mass $p$ satisfies

$$
\sum_{y\in V(K)}m_a(y)\ge S_Kp-(S_K-1)N_K.
\tag{8}
$$

**Proof.** Sum (7) over all $y$. By symmetry of graph distance and vertex-transitivity, for each $x$ the sum of its distance weights over all $y$ is exactly $S_K$. Therefore $\sum_yW_a(y)=S_Kp$. The subtracted sum in (7) is $S_K-1$ for every $y$. This proves (8). The executions for different $y$ are separate executions started from the same original $a$; they need not be jointly feasible. $\square$

The standard distance potential in (7) is not a new general pebbling technique; it is used here to combine many different intermediate-target upper constraints. The summation in (8) has a large factor $S_K$ while its correction is only $(S_K-1)N_K$; that form is important for powers.

**Lemma 3 (two-factor estimate).** Let $G,K$ be finite connected graphs with $N_G=|V(G)|$ and $N_K=|V(K)|$, where $K$ is vertex-transitive. Let $r_G\in V(G)$, $r_K\in V(K)$ and $t\ge1$. If a configuration of total mass $P$ on $G\square K$ fails to deliver $t$ to $(r_G,r_K)$, then

$$
S_KP-(S_K-1)N_GN_K
\le \sum_{y\in V(K)}\bigl(\pi_{t2^{d_K(y,r_K)}}(G)-1\bigr).
\tag{9}
$$

**Proof.** Let $a_v$ be the restriction of the original configuration to the fiber $\{v\}\times K$, regarded as a configuration on $K$. For each fixed $y\in V(K)$, independently realize the maxima $m_{a_v}(y)$ in all these disjoint fibers. Using only the $G$-layer at coordinate $y$, if their total were at least $\pi_{t2^{d_K(y,r_K)}}(G)$, we could put $t2^{d_K(y,r_K)}$ pebbles at $(r_G,y)$. Following a shortest path in the copy of $K$ at $r_G$, repeated pair moves could then put at least $t$ pebbles at $(r_G,r_K)$: each edge costs a factor of two. This would give one valid solution in the full product, contradicting the assumed failure. Thus, for every $y$ separately,

$$
\sum_{v\in V(G)}m_{a_v}(y)
\le\pi_{t2^{d_K(y,r_K)}}(G)-1.
\tag{10}
$$

It is legitimate to sum (10) without actually realizing all its configurations at once, since failure excludes the solution obtained by any one of the separately chosen $y$. On the other hand, applying (8) to every fiber and summing gives the left side of (9), since the sum of their original masses is $P$. This proves the lemma. No condition on $G$ other than connectivity is required, and no Graham product inequality or two-pebbling closure is invoked. $\square$

## 4. Application to the pentagon powers

Take $G=G_j$, $K=G_k$, $j+k=n$. Cartesian product distances add across coordinates: every edge can change at most one coordinate toward its target, and concatenating coordinate shortest paths attains the sum of the coordinate distances. A five-cycle has one vertex at distance zero, two at distance one, and two at distance two from any vertex. Therefore the distance enumerator in $G_k$ is

$$
\sum_{y\in V(G_k)}z^{d_K(y,r_K)}
=(1+2z+2z^2)^k.
\tag{11}
$$

In particular $N_G=5^j$, $N_K=5^k$,

$$
S_K=(5/2)^k,\qquad
\sum_{y\in V(K)}2^{d_K(y,r_K)}=13^k.
\tag{12}
$$

The formulas also hold at $k=0$ by the one-vertex convention, with distance zero and $S_K=1$.

Lemmas 1 and 3 now apply to every configuration failing a demand $t$ at a specified target in $G_n$. By (5), (9) and (12),

$$
\begin{aligned}
S_K P-(S_K-1)5^n
&\le \sum_y M_j(t2^{d_K(y,r_K)})\\
&\le4^j t13^k+4\cdot5^n-5\cdot4^j5^k.
\end{aligned}
$$

Rearranging gives the exact real-valued bound

$$
M_n(t)\le 5^n+\frac{4^{n-k}t13^k+3\cdot5^n-5\cdot4^{n-k}5^k}{(5/2)^k}.
\tag{13}
$$

There is no rounding issue in (13): the mass of a failing configuration is an integer no larger than the displayed real expression. Taking $t=1$, and using $\pi(G_n)=M_n(1)+1$, proves the upper bound in (2). The lower bound in (2) holds on every connected graph of order $5^n$: the configuration consisting of one pebble on every vertex except the target has $5^n-1$ pebbles, contains no legal move, and fails.

To obtain the exponential estimate, put $k=\lfloor n/5\rfloor$ and discard the nonpositive term in (2). Since $n/5-1<k\le n/5$ (with the same weak bounds sufficient when $k=0$), we obtain

$$
\begin{aligned}
\pi(G_n)-5^n
&\le1+3\cdot5^n(2/5)^k+4^n(13/10)^k\\
&\le1+\frac{15}{2}\bigl[5(2/5)^{1/5}\bigr]^n
       +\bigl[4(13/10)^{1/5}\bigr]^n.
\end{aligned}
\tag{14}
$$

Both bracketed bases are strictly less than $211/50$. Indeed their fifth powers are $1250$ and $6656/5$, respectively, whereas $(211/50)^5>6656/5>1250$ by exact integer comparison. Since $(211/50)^n\ge1$ for $n\ge0$, the right side of (14) is at most $10(211/50)^n$. This proves (3) at all $n$, including $n<5$ without an asymptotic qualification. For the desired one-pebble problem the exponential estimate does not require solving any new finite power.

## 5. Remarks on scope and verification

The estimate is a sharp leading-term asymptotic for ordinary worst-case pebbling in pentagon powers. In particular it determines the exponential growth rate $5$ and the leading factor one, with a strictly smaller exponential upper bound for the additive error. This is stronger than merely deriving a bound $O(5^n)$, or than attaining an exponential growth rate with a larger base by repeatedly applying a generic approximate product inequality. Neither an optimal constant in the error term nor (1) for all $n$ is asserted.

A bounded search of the original and recent literature and public code-index results found the explicit $n\le3$ results, general Graham-type product bounds and counterexamples for other graphs, and work on optimal pebbling of pentagon powers. For example Asplund, Hurlbert and Kenter [7] give the general upper bound $(\pi(G)+|V(G)|)\pi(H)$, Pleanmani, Nupo and Worawiset [9, Proposition 2.3] sharpen general product bounds to $\pi(G)\pi(H)+\min\{(\pi(G)-1)|V(H)|,(\pi(H)-1)|V(G)|\}$, and Herscovici, Hester and Hurlbert [8] study powers of $C_5$ for the different optimal-pebbling parameter. None is being reasserted as a new result here. The recent 2026 paper [3] is credited for its previously established range, and only its published abstract and highlights were accessible for this check. We did not locate the stated ordinary-pebbling asymptotic and exponential error in the bounded search; this is not an exhaustive priority determination, in particular concerning material whose full text was unavailable.

The accompanying deterministic verification script checks the exact pentagon distance polynomial, conservation and legality of the breadth-first moves on finite product graphs, the averaging inequality (8) on concrete configurations, the elementary recurrence algebra and the integer comparisons in (14). These are regression checks of the proof's mechanisms, not a finite search purporting to establish the asymptotic theorem or any new exact pebbling number. The general proof above supplies all quantifiers.

## References

1. F. R. K. Chung, *Pebbling in hypercubes*, SIAM J. Discrete Math. 2(4) (1989), 467–472, Question 5, p. 472. DOI: <https://doi.org/10.1137/0402041>. Original article: <https://pesc.coppe.ufrj.br/~celina/cursos/cps845/Chung1989.pdf>.
2. D. S. Herscovici and A. W. Higgins, *The pebbling number of $C_5 \times C_5$*, Discrete Math. 187 (1998), 123–135; Propositions 2.1–2.3 and Theorem 3.1. DOI: <https://doi.org/10.1016/S0012-365X(97)00229-X>. Original article: <https://glennhurlbert.github.io/pebbling/papers/HersHigg_C5C5.pdf>.
3. D. S. Herscovici, *Pebbling Cartesian products of $C_5$*, Discrete Math. 349(5) (2026), 114943. DOI: <https://doi.org/10.1016/j.disc.2025.114943>. Publisher's abstract and highlights: <https://www.sciencedirect.com/science/article/pii/S0012365X25005515>.
4. C. A. Cusack, A. Bekmetjev and M. Powers, *Two-pebbling and odd-two-pebbling are not equivalent*, Discrete Math. 342 (2019), 777–783. DOI: <https://doi.org/10.1016/j.disc.2018.10.030>. Original article: <https://cusack.hope.edu/Papers/2PP_Not_Odd2PP_PublishedVersion.pdf>.
5. D. S. Herscovici, *Graham's pebbling conjecture on products of many cycles*, Discrete Math. 308 (2008), 6501–6512. DOI: <https://doi.org/10.1016/j.disc.2007.12.045>.
6. Z.-T. Gao and J.-H. Yin, *The $t$-pebbling number of $C_5\square C_5$*, Discrete Math. 313 (2013), 2778–2791. DOI: <https://doi.org/10.1016/j.disc.2013.08.024>.
7. J. Asplund, G. H. Hurlbert and F. Kenter, *Pebbling on graph products and other binary graph constructions*, Australas. J. Combin. 71(2) (2018), 246–260. <https://arxiv.org/abs/1801.07808>.
8. D. S. Herscovici, B. D. Hester and G. H. Hurlbert, *Optimal pebbling in products of graphs*. <https://arxiv.org/abs/0907.5577>.
9. N. Pleanmani, N. Nupo and S. Worawiset, *Bounds for the pebbling number of product graphs*, Trans. Comb. 11(4) (2022), 317–326. DOI: <https://doi.org/10.22108/TOC.2021.128705.1855>.
