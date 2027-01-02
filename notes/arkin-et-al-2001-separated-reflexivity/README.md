# Polygonizations with few reflex vertices for projection- and angular-separated convex partitions

**Research note, 2 January 2027.** Partial results on Arkin–Fekete–Hurtado–Mitchell–Noy–Sacristán–Sethia, WADS 2001, Conjecture 2; extended version Conjecture 3.14.

## Abstract

Suppose a finite planar point set in general position is partitioned into $k$ subsets in convex position, whose convex hulls have disjoint projection intervals in some direction. We construct an ordinary simple polygonization with at most $4(k-1)$ reflex vertices, independently of the cluster sizes. The proof extends to partitions separated in projection after a projective change of chart. More generally, if there is a point outside all the individual hulls from which those hulls subtend pairwise disjoint angular intervals, we obtain at most $4k$ reflex vertices, even when that point is inside the hull of the entire set. A single cluster split suffices when a long angular shortcut would otherwise cause a problem. No extra vertices are used. We give explicit arbitrarily large examples and a parameter comparison. These are special cases of the conjectured linear relation between reflexivity and convex partition number, not a proof for arbitrary convex partitions.

## 1. Problem and definitions

A set $S$ consists throughout of $n\geq3$ distinct points in the plane in general position (no three collinear). A polygonization is a simple polygon whose vertices are exactly $S$. The reflexivity $\rho(S)$ is the minimum number of vertices of interior angle greater than $\pi$ over all polygonizations. For a subset $C\subseteq S$, write $K_C=\operatorname{conv} C$. A convex-position subset has all of its points on the boundary of its hull; the general-position convention makes all of them extreme for subsets with at least three points. Singletons and pairs are also allowed as convex-position subsets.

We use the convex partition number $\kappa_p(S)$, the least number of convex-position subsets partitioning $S$ with pairwise disjoint convex hulls. This is different from the convex cover number, which allows overlapping hulls. Arkin et al. proposed

$$
\rho(S)=O(\kappa_p(S))
$$

in [1, Conjecture 2, p. 200] under the notation $\kappa_2$ for $\kappa_p$. The same conjecture is [2, Conjecture 3.14, p. 14] (and appears as Conjecture 3.8 in the shortened 2003 volume [3]). The reverse inequality $\kappa_p(S)\leq \rho(S)+1$ was established there. A linear bound for the *Steiner* reflexivity, in which additional polygon vertices outside $S$ are permitted, is also old [1,2]. In particular the old doubled-bridge construction in [2, Corollary 5.4] cannot by itself establish the ordinary polygonization conjecture.

There are other known results on the worst-case reflexivity of $n$ points, including the two-layer bounds of [1,2] and the general upper bound $5n/12+O(1)$ of Ackerman, Aichholzer and Keszegh [4]. These are not bounds of the form in the conjecture when $\kappa_p(S)$ is small relative to $n$. We do not address the distinct worst-case problem TOPP 66.

Here we prove two types of linear bound for a supplied convex partition. In the first, all cluster projections on some line are pairwise disjoint closed intervals. We call this *projection separation*. A projective extension allows the same property after a change of affine chart with denominator of constant nonzero sign on $\operatorname{conv} S$.

The second type uses a point $o$ outside every cluster hull. Each hull then subtends a closed angular interval at $o$ of length strictly less than $\pi$: every ray meeting the hull has direction in that interval. We require these closed angular intervals to be pairwise disjoint on the direction circle, and call the partition *angular separated*. This is a condition on all the hulls, not just on the locations of their centers.

**Theorem 1.** If $S$ has a projection-separated convex partition into $k$ subsets, then $\rho(S)\leq4(k-1)$. The same holds for a partition that is projection separated after the projective change of chart described above.

**Theorem 2.** If $S$ has an angular-separated convex partition into $k$ subsets, then $\rho(S)\leq4k$. In particular the number of reflex vertices is bounded solely in terms of the number of supplied subsets.

When a supplied partition is optimal for $\kappa_p(S)$, these results give the corresponding conjectured linear bound for that class. An arbitrary such supplied partition may have more than $\kappa_p(S)$ parts; we do not replace its size by $\kappa_p(S)$ without justification.

## 2. Projection separation: two chains and local deletions

Rotate coordinates so the separating projection is the $x$-projection. The intervals are compact and disjoint, hence their gaps are positive. A sufficiently small additional rotation preserves separation and may be chosen so all $x$-coordinates of $S$ are distinct.

Order the clusters $C_1,\ldots,C_k$ by increasing $x$-projection. For each cluster construct its lower and upper hull chains from its leftmost point to its rightmost point. For a segment these chains coincide along the segment, and for a singleton they both consist of the one point. Concatenate the lower chains by straight gap edges between consecutive clusters, producing $L$. Do the same with the upper chains, using the identical gap edges, producing $U$. Both are strictly increasing in $x$ along their edges. Each input point is represented once in this pair except the leftmost and rightmost points of each cluster, which are represented in both chains. For any $x$ between the global extremes, the point of $L$ with that $x$-coordinate is no higher than the point of $U$.

A *duplicate* will mean a point appearing on both chains. Retain the global leftmost and rightmost points on both chains, since these are to become the endpoints of the two sides of the polygon. At every other duplicate delete its occurrence from one appropriate chain according to the following rule. A lower-chain vertex may be deleted if the incoming slope is strictly greater than the outgoing slope (a clockwise turn); an upper-chain vertex may be deleted if the incoming slope is strictly smaller than the outgoing slope (a counterclockwise turn). All slopes and tests here are those of the original concatenated chains, prior to any deletion.

At a duplicate rightmost point of a nonsingleton cluster, the incoming upper slope $u$ and incoming lower slope $l$ satisfy $u\leq l$. Both outgoing slopes are the same gap slope $g$. Therefore at least one of $l>g$ (delete the lower occurrence) or $u<g$ (delete the upper occurrence) holds: if neither held, it would force $l=g=u$, impossible by general position at an internal vertex. At a duplicate leftmost point, the same incoming gap slope $g$ is followed by lower and upper slopes $l\leq u$. At least one of $g>l$ or $g<u$ holds, again by general position. At an internal singleton the two chains have identical incoming and outgoing edges; their slopes are distinct, so exactly one of the two types of deletion works. An extreme at the global endpoint has already been exempted. These arguments include clusters consisting of two points.

Make all the designated deletions simultaneously, joining every pair of consecutive surviving vertices by a straight segment. In any maximal run of deleted lower vertices the original edge slopes are strictly decreasing; the new chord lies below the original broken line, strictly below at every interior point of that run's $x$-interval. This follows, for example, by comparing the secant slope over each initial portion of a strictly concave piecewise-linear graph with the secant slope over the entire interval. For upper runs the slopes strictly increase, so the chord lies above, strictly so in the interior. In particular the resulting lower and upper chains $L',U'$ remain ordered.

In fact $L'$ lies strictly below $U'$ at every $x$ strictly between the global endpoints. The original chains are strictly separated in the interior of the $x$-interval of any full-dimensional cluster. They can coincide only at cluster extremes, along gaps, or along segment clusters. Every internal duplicate has been deleted from one of the two chains, making the inequality strict at its $x$-coordinate. In addition, every common segment of the original chains has an internal duplicated endpoint unless it goes directly from the global leftmost to the global rightmost point with no intermediate input point (which would require $n=2$). A deletion at such an endpoint makes the inequality strict in the interior of the common segment, since that segment then lies in a deleted run on at least one chain. This proves strict separation everywhere needed, also when several successive clusters consist of singletons.

Now traverse $L'$ from left to right and $U'$ from right to left, including their two common endpoints just once. Strict separation and strict $x$-monotonicity give a simple polygon containing every input point exactly once. This is a counterclockwise traversal. Consecutive surviving points in the same cluster are consecutive points of its original hull in that traversal direction: only extreme endpoints of the original hull chains were deleted. Thus a vertex whose two incident edges both stay in its cluster has a convex turn. (For a singleton or segment there is no such vertex.) Each chain, in increasing $x$, has at most $k-1$ edges between different clusters, since labels occur in consecutive ordered blocks even if some blocks disappear on that chain. There are at most $2(k-1)$ intercluster edges in the polygon, and their endpoints contain every possible reflex vertex. This proves $\rho(S)\leq4(k-1)$.

## 3. Projective projection separation

Let $T$ be a nonsingular planar projective transformation, in coordinates

$$
T(p)=\frac{A p+b}{c^T p+d},
$$

with the associated homogeneous matrix invertible. Suppose $c^T p+d$ is nonzero and has constant sign on $\operatorname{conv} S$. On that convex set $T$ is a homeomorphism onto its image and maps a closed line segment bijectively to the closed segment joining the images of its endpoints. For example, at a convex combination of two endpoints the new affine coefficients are proportional to the original coefficients multiplied by their denominators, and are nonnegative after normalization. The image is convex, and inverse segment preservation follows as well. Thus convex-position subsets, hull disjointness, and simple polygonizations are preserved.

Let $\widetilde T$ be the homogeneous matrix, and write $\ell(p)=c^T p+d$. The signed area determinant of the three homogeneous columns for $T(p),T(q),T(r)$ is that for $p,q,r$ multiplied by

$$
\frac{\det\widetilde T}{\ell(p)\ell(q)\ell(r)}.
$$

The factor has the same nonzero sign for every triple under consideration. The orientation of a simple polygon is preserved or reversed globally, as is also immediate from the homeomorphism (or the constant sign of the local Jacobian). After choosing its counterclockwise traversal, a vertex is reflex precisely when the oriented turn is negative. The uniform orientation change therefore preserves the number of reflex vertices. Consequently, if the transformed partition is projection separated, the polygon just constructed in the image pulls back to a simple polygonization of $S$ with the same reflex count. This proves the second assertion of Theorem 1.

In particular, if an angular-separated partition has all directions from $o$ to $S$ inside an open semicircle, put $o$ at the origin and rotate so that $x>0$ for every point. The specific transformation

$$
(x,y)\longmapsto (y/x,\,1/x)
$$

maps the disjoint angular intervals to disjoint horizontal projection intervals. This is the exterior angular subcase, where the sharper bound $4(k-1)$ holds.

## 4. Angular separation around an arbitrary pivot

We prove Theorem 2. Translate $o$ to the origin, and by an arbitrarily small perturbation of the pivot, if necessary, assume that no line through two input points passes through it. This is possible while preserving the hypothesis: the distances from the pivot to the compact individual hulls are positive and their angular intervals are disjoint closed arcs of length less than $\pi$, giving positive angular gaps. A small perturbation keeps all these properties, and can avoid the finite union of lines through input pairs. Hence directions of individual points are distinct, and no two are antipodal.

If $k=1$, the set is in convex position and the conclusion is trivial. Suppose $k\geq2$. Order the clusters cyclically by their angular intervals. If some gap between successive intervals has angular size at least $\pi$, its size is actually greater than $\pi$ by the generic pivot choice, since both endpoints are directions of actual cluster vertices. The complementary angular arc has length strictly less than $\pi$. The exterior subcase of Section 3 applies. We may therefore suppose that every gap has size strictly less than $\pi$.

### 4.1. Two cyclic chains

A ray in the angular interval of a cluster meets its convex hull in one segment (possibly of length zero). Its farther endpoint traces a *far* hull chain, and its nearer endpoint a *near* hull chain, as the angle increases from the first extreme direction to the last. In a cluster of at least three points these are the two hull boundary chains from first to last angular extreme: increasing angle on the far chain traverses that part of the hull counterclockwise, while increasing angle on the near chain traverses it clockwise. This can be seen in a chart $(y/x,1/x)$ covering the single angular interval: the far chain maps to the lower hull chain in increasing horizontal coordinate, and the near chain to the upper. The transformation is orientation preserving in that chart. For a segment the two chains coincide and for a singleton both are just its point.

Concatenate the far chains cyclically using the same straight gap edges as in the near chains. Call the two closed walks $F$ and $N$, both traversed in increasing unwrapped angle. Each edge spans an angle strictly between zero and $\pi$: a cluster spans less than $\pi$ and every gap is less than $\pi$. Thus every edge is single valued in the radial direction (it meets each ray of its angular interval in precisely one point). At a direction where both walks are defined, $F$ is at least as far from the origin as $N$, with equality exactly on common gaps, segment hulls and extreme rays.

For an oriented edge from a point of angle $\theta_a$ to a point of angle $\theta_b$, with $0<\theta_b-\theta_a<\pi$, the direction of the edge has a unique lift $\phi$ satisfying

$$
\theta_b<\phi<\theta_a+\pi.
$$

Indeed the cross products of the vector from the origin to either endpoint with the edge vector are both positive, because the two endpoint angles differ by less than $\pi$. At a vertex of angle $\theta_v$, the lifted directions of the incoming and outgoing edges both belong to $(\theta_v,\theta_v+\pi)$. In these lifts, a clockwise turn is precisely a strict decrease, and a counterclockwise turn a strict increase; the difference of the two directions lies strictly between $-\pi$ and $\pi$.

Call an extreme of a cluster (including a singleton) a duplicate, because it appears in both closed walks. We designate exactly one occurrence for deletion at every duplicate: delete it in $F$ if $F$ has a clockwise turn there, otherwise delete it in $N$, where the turn will be counterclockwise.

To justify the rule, consider the last angular extreme of a full-dimensional cluster. In the original counterclockwise hull, the incoming far edge is followed by the reverse of the incoming near edge. Convexity implies that the cross product of the two incoming edges (both directed toward that extreme) is negative. Since their direction lifts are in $(\theta_v,\theta_v+\pi)$, the far incoming direction satisfies $\phi_F>\phi_N$. The outgoing gap direction $g$ is common: if $g<\phi_F$ we can delete from $F$, otherwise $g>\phi_N$ gives a counterclockwise turn in $N$. For the first angular extreme, the outgoing near direction instead satisfies $\phi_N>\phi_F$, by the counterclockwise hull turn from the reverse near edge to the outgoing far edge. The common incoming gap direction $g$ therefore satisfies $g>\phi_F$ (delete from $F$) or $g<\phi_N$ (delete from $N$). At a segment endpoint the compared directions are equal, but not equal to the gap direction, by general position. At a singleton both walks have the same two edges with a strict turn, and one of the deletions works. This proves the rule.

We will use the designations to produce two *open* radial chains, by cutting along a gap and retaining both occurrences of the two points at that gap's ends. A technical issue is that after deleting a consecutive run of vertices, a proposed straight chord must span an angular interval less than $\pi$. We next show that an appropriate cut, with at most one additional cluster split, ensures this.

### 4.2. Shortcuts and how to choose a seam

For every run of consecutive designated far deletions with surviving endpoints $a,b$, the original edge lifts strictly decrease as the run is traversed. Hence

$$
\theta_b<\phi_{\mathrm{last}}
\leq\phi_{\mathrm{first}}<\theta_a+\pi,
$$

where the first and last edge are those of the run including its endpoints. Thus its total angular span is less than $\pi$. The same conclusion holds for an edge with no deleted vertex by the original span condition. In particular the far cyclic walk cannot have zero surviving vertices: otherwise all its vertices would have clockwise turns, so the sum of their lifted direction increments over a full revolution would be strictly negative, whereas it is $2\pi$ (each edge lift is translated by $2\pi$ on the next revolution). It cannot have just one survivor, either: a whole revolution would then be a single far deletion run from that occurrence to its next occurrence, contradicting the span inequality. The far shortcuts are therefore available after any cut, since retaining extra endpoints only splits runs. For the near chain, the deleted turns are counterclockwise, and a run could be too long.

First suppose the original near deletion designations leave at least two surviving vertices. Unwrap angles in cyclic order, so the positive angular differences between consecutive survivors add up to $2\pi$. At most one difference exceeds $\pi$, and none is exactly $\pi$ because the pivot was chosen to avoid antipodes. If all differences are smaller than $\pi$, cut at any gap between two clusters. Retain the two gap endpoints on both sides and discard that gap edge from each side. The designations at all other vertices stay the same, so the cuts only subdivide previously valid runs.

Otherwise let $a,b$ be the consecutive near survivors for which the angular difference exceeds $\pi$, with $\theta_b>\theta_a+\pi$. Since there are at least two survivors, $\theta_b-\theta_a<2\pi$. The open interval

$$
J=(\theta_b-\pi,\ \theta_a+\pi)
$$

is nonempty, has length smaller than $\pi$, and is strictly between $\theta_a$ and $\theta_b$. If it meets a gap between clusters, cut that gap and retain its two endpoints on both chains. One may choose the cut direction $\theta^*\in J$ strictly inside the gap. If the gap ends have angles $\theta_l<\theta^*<\theta_r$, then $\theta_l\geq\theta_a$ and $\theta_r\leq\theta_b$, because a gap contains no input point. Also

$$
\theta_l-\theta_a<\pi,\qquad
\theta_b-\theta_r<\pi.
$$

Thus the formerly long near run is replaced by two runs of permissible span. Every other run is unchanged or shortened.

If $J$ meets no open gap, it is contained in a single cluster's angular interval $[L,R]$. This interval has length less than $\pi$. Necessarily $\theta_a<L$ and $R<\theta_b$: since $R\geq\theta_a+\pi$, the inequality $L\leq\theta_a$ would force $R-L\geq\pi$; the reasoning from $L\leq\theta_b-\pi$ similarly excludes $R\geq\theta_b$. Split that cluster into its points on the two sides of a direction $\theta^*$ inside $J$ not equal to any input direction. Both new clusters are nonempty (their original extremes lie to either side), convex-position subsets and angular separated. Choose the new gap created by the split as the cut, keeping both of its endpoints on both sides. These endpoints satisfy the same two span inequalities.

When the hull chains of the split cluster are recomputed, no original deletion designation elsewhere changes: the gap edges outside it are unchanged and the incident original hull chains of every other cluster are unchanged. Within the split cluster, the altered old extreme designations and any new duplicates all lie strictly inside the original long near run from $a$ to $b$, because the entire original angular interval was there. Thus its surviving endpoints $a,b$ and every other near run remain available. Additional survivors on either portion merely shorten the respective spans. The far span proof applies again to the recomputed far chains and their local clockwise deletions, since all gaps and cluster intervals still have length less than $\pi$. This deals rigorously with the possibility that the desired seam must split a cluster.

Next suppose there is just one surviving near vertex $a$. Choose the direction antipodal to $a$, with angle $\theta^*=\theta_a+\pi$, which by the pivot choice contains no input point. Cut the gap containing it, or if it lies inside a cluster interval, split that cluster at the direction and cut the resulting gap. That cluster cannot contain $a$ (its angular interval is strictly shorter than $\pi$), so the old survivor remains available. Keeping the two ends of the chosen gap ensures that the two near runs, from $a$ to one end and from the other end around to $a$, each span less than $\pi$. If a split changes any other designations, the only changes occur inside the split cluster; previously other than $a$ no near vertex survived, so any newly surviving ones only shorten these runs. The same far-chain proof applies as above.

Finally, if there are no near survivors then every input point is on the far chain and no far occurrence is designated for deletion. Indeed nonduplicates are never deleted, and each duplicate loses only one occurrence. The original far cyclic walk is already a simple polygon: all its edges span angular intervals less than $\pi$, and distinct nonconsecutive edges cover disjoint interiors of angular intervals in a full turn. The counterclockwise traversal has convex turns except possibly at endpoints of intercluster edges. It has just $k$ intercluster edges and hence at most $2k$ reflex vertices. This concludes that case without a seam or cluster split.

### 4.3. The resulting ordinary polygon

In all the remaining cases, there is now a chosen seam gap between two clusters of a possibly refined partition. Let $k'$ be its number of parts, so $k'\leq k+1$. Cut both cyclic walks at this gap, retain its endpoints on both walks, make all other designated deletions simultaneously, and join successive retained points by straight segments. The preceding argument shows that every new chord in both open walks spans an interval strictly less than $\pi$.

Consider any deleted far run, including its retained endpoints. Its angular interval lies in an open semicircle, so choose a positive projective chart around that interval as in Section 3. Angle order maps to increasing first coordinate, and the far radial chain maps to the lower chain with inverse radial height as its second coordinate. Clockwise turns remain clockwise (the displayed chart is orientation preserving), so the slopes of the transformed chain strictly decrease through the deleted run. The chord lies strictly below that piecewise-linear chain on the interior of the run's horizontal projection. Pulling it back, the new radial chord lies strictly farther from the pivot than the old chain at every interior direction of the run. The same argument for the near chain uses counterclockwise turns, increasing slopes, and a chord strictly above in the chart; the new near chord is strictly nearer the pivot. These conclusions are local to each run and do not require one projective chart covering the full angular range of the open walks.

The far and near chains, with strictly monotone angles along every chord, are therefore strictly radially separated between their two common endpoint directions. To see strictness, use the same reasoning as in Section 2: the original far and near boundaries of a full-dimensional cluster separate at interior directions of its angular interval; common gaps and segment clusters are shifted strictly on one chain by deletion of at least one internal duplicate endpoint, and each internal duplicate direction is itself shifted strictly on one chain. The only two duplicates retained on both are the global endpoints at the seam, and no single common segment consists just of those endpoints, as $n\geq3$ and the seam itself has been cut. Singleton clusters cause no difficulty because the duplicate deletion was defined at them too.

Traverse the retained far chain in increasing angle from one seam endpoint to the other, then the near chain in decreasing angle back to the start. These chains form a simple polygon: within the angular sweep each ray has a unique point of each chain, the points are strictly separated, and nonconsecutive edges to different angular intervals cannot cross. Each point appears once in the polygon because all nonduplicate vertices were retained, all internal duplicates lose one occurrence, and the two seam endpoints are identified once. There are no added vertices. The traversal is counterclockwise: along an increasing-angle far edge, inward radial directions are on its left (the cross product of the edge with the vector to the origin is positive), and the bounded region between the chains is inward; equivalently it is the radial strip between the two continuous radius functions on the cut angular interval.

As in Section 2, consecutive surviving points of the same cluster remain hull-boundary neighbours along their appropriate far or near chain, because only extremes were designated for deletion. Their orientation in the polygon coincides with the original counterclockwise hull traversal. Thus every possible reflex vertex is incident to an intercluster edge. On each open chain the cluster labels follow their angular order without returning to a cluster, so each has at most $k'-1$ intercluster edges. The total number of reflex vertices is at most

$$
4(k'-1)\leq4k.
$$

This concludes the proof of Theorem 2, including the case of a pivot inside the full hull, all mixed singleton and segment clusters, and the long-shortcut obstruction.

## 5. Examples and parameter scope

The hypotheses concern entire cluster hulls, and are not universal. The following constructions illustrate why the two proved sectors are more than a bound for a fixed total number of points.

### 5.1. A projection-separated family with comparable minimum partition number

For arbitrary $k\geq2$, choose $k$ convex-position clusters with pairwise separated horizontal projection intervals ordered from left to right, with gaps at least $D>0$, and with all their points in a common vertical interval of length $H>0$. Each cluster has the same number $m>k$ of points, with distinct heights, and satisfies the narrowness condition

$$
\frac{H}{D}|x(p)-x(p')|<|y(p)-y(p')|
$$

for each distinct pair in that cluster. Such sets exist for arbitrary $m$: choose finite distinct sample heights on a strictly convex narrow ellipse in each strip and shrink its horizontal width sufficiently, then choose the samples or perturb them generically preserving the strict inequalities and convex positions. All choices can be made in general position because only finitely many collinearities must be avoided. Thus $m$ is not restricted by $k$.

We claim that

$$
\lceil k/2\rceil\leq\kappa_p(S)\leq k.
$$

The upper bound is the displayed partition. For the lower bound, consider any convex-position subset $A$ meeting clusters on both sides of cluster $i$, and any point $p\in A\cap C_i$. Since $p$ is an extreme point of $A$, there is a nonzero supporting normal $u=(u_x,u_y)$ exposing it. Points of $A$ to its left and right are horizontally at distance at least $D$ and vertically at distance at most $H$. The two support inequalities imply

$$
|u_x|\leq (H/D)|u_y|,\qquad u_y\ne0.
$$

Consequently the sign of $u\cdot(p-p')$ for another selected point $p'$ of the same cluster is the sign of $u_y(y(p)-y(p'))$, by the narrowness condition. Only the highest or lowest selected point in that cluster can be exposed. As all points of a convex-position subset are extreme, such a subset $A$ has at most two points of cluster $i$.

Now if a convex partition into $t<k/2$ parts existed, every original cluster, having $m>k>2t$ points, would have at least three points in some one of the parts. By the preceding argument, that original cluster must be a leftmost or rightmost cluster met by this part. Each part has at most two such endpoint clusters, implying $k\leq2t$, a contradiction. This proves the lower bound for the convex partition number. By Theorem 1 the family has $\rho(S)\leq4(k-1)\leq8\kappa_p(S)$, with both the parameter and the cluster sizes unbounded.

### 5.2. A projective example beyond ordinary projection separation

Let $v_i=(1,m_i)$, where the four slopes are

$$
m_1=-3/4,\quad m_2=-1/4,\quad
m_3=1/4,\quad m_4=3/4.
$$

Include in each respective cluster the endpoints $\alpha_i v_i,\beta_i v_i$, with generic positive $\alpha_i\in(0.9,1.1)$ and $\beta_i\in(19,21)$. For any unit projection vector $u=(u_x,u_y)$ write $c_i=u_x+m_i u_y$. At most one of the four satisfies $|c_i|\leq0.1$. Indeed two such inequalities for different slopes, separated by at least $1/2$, would give $|u_y|\leq0.4$ and then $|u_x|\leq0.4$, contrary to unit length. Among the remaining at least three values, two have the same sign. The projected intervals of their radial segments overlap strictly, since

$$
\max_i\alpha_i|c_i|\leq1.1\cdot1.25=1.375
<1.9\leq\min_{|c_i|>0.1}\beta_i|c_i|.
$$

Thus **this prescribed partition** cannot have pairwise disjoint projection intervals in any ordinary Euclidean direction. We make no assertion excluding different partitions of the same point set.

Nevertheless the positive-chart homography $(x,y)\mapsto(y/x,1/x)$ sends the four radial segments to four distinct vertical lines. Replace each two-endpoint cluster by any desired number of convex-position points on a sufficiently thin ellipse through those same endpoints, keeping all points in $x>0$. The transformed horizontal projection intervals remain disjoint by continuity and compactness. The endpoints may first be chosen generically within their indicated radial ranges so no three endpoints are collinear (each ray contains only its two designated endpoints; for triples involving different rays avoid the corresponding proper finite conditions on the radial lengths). Then choose the further points generically on the ellipses, avoiding the finitely many lines determined by previously chosen pairs. Strict convexity of the ellipses makes each cluster convex-position.

For the outer two slopes choose $\alpha_i\in(0.9,0.95)$ and $\beta_i\in(20.5,21)$; for the middle two choose $\alpha_i\in(1.05,1.1)$ and $\beta_i\in(19,19.5)$. At every horizontal coordinate between $1.05$ and $19.5$ the convex hull of the outer two segments contains the vertical segment between $y=-3x/4$ and $y=3x/4$. The middle two radial segments therefore lie strictly inside that convex hull. Their sufficiently thin ellipses stay strictly inside as well. The number of interior points can thus be made arbitrarily large while the partition still obeys the projective condition with $k=4$, giving $\rho(S)\leq12$ by Theorem 1. This does not claim that the minimum partition size is four.

## 6. Exact finite illustrations

The accompanying **verify.py** uses integer and rational arithmetic and no external packages. It checks the construction on a deterministic set of narrow ellipse clusters with distinct horizontal intervals and varied sizes, and on the rational instance of Section 5.2 with additional ellipse points. The latter is checked both before and after the projective change of chart; a small horizontal shear in the image makes extreme coordinates distinct for the chain construction without destroying the gaps.

For polar configurations the program works with exact oriented-area signs rather than floating-point angle calculations. It sorts directions using a half-plane indicator and cross products, computes the two hull chains of each cluster, applies the local turn deletion rule, and tests the available seams. It tries the two types permitted by the proof (an existing gap or a single cluster split) and checks that every retained edge spans less than $\pi$, via a positive cross product in the lifted order. In the no-near-survivor case it uses the original far cycle. Each constructed polygon is independently checked for distinctness of all input vertices, exact nonintersection of nonincident segments, positive signed area, and its reflex count. Fixed configurations exercise the one-split, no-near-survivor and single-near-survivor cases in addition to the generated examples.

The finite checks are illustrations of the general geometric proofs, not their basis. Run with

~~~
python3 -B verify.py
~~~

The output of an actual run is recorded in **verification.txt**.

## 7. Scope and references

The main contribution is the linear ordinary-reflexivity bound for supplied separated partitions, including the angular condition with a pivot inside the full hull and the one-split argument for long shortcuts. The known construction using Steiner vertices, the reverse inequality, the raw worst-case bounds, and ordinary angular sorting of planar points are not claimed as new; angular sorting alone gives a polygon but does not control its many turns in terms of convex clusters. The proof here uses two radial hull chains, removes duplicate extremes by turn-sensitive shortcuts, and handles the global angular obstruction without extra points.

A bounded search of the cited sources and public title/abstract records, including specific projection-, projective- and angular-separation terms, did not find a prior explicit statement of the exact separated-partition bounds. This does not establish absolute priority. The full conjecture for arbitrary pairwise-disjoint convex partitions, the stronger general Steiner-to-ordinary comparison, and TOPP 66 remain outside this note. This is an independently checked research note, not an externally peer-reviewed publication.

[1] E. M. Arkin, S. P. Fekete, F. Hurtado, J. S. B. Mitchell, M. Noy, V. Sacristán and S. Sethia, *On the reflexivity of point sets*, Algorithms and Data Structures (WADS 2001), LNCS 2125, pp. 192–204. [Author PDF](https://www.ibr.cs.tu-bs.de/users/fekete/hp/publications/PDF/2001-On_the_Reflexivity_of_Point_Sets.pdf), Theorem 7 p. 199 and Conjecture 2 p. 200.

[2] The same authors, extended version, [arXiv:cs/0210003v2](https://arxiv.org/abs/cs/0210003v2), 2002, Section 2 definitions, Conjectures 3.5 and 3.14, Corollary 5.4 and its Steiner bridge construction.

[3] The same authors, *On the reflexivity of point sets*, in B. Aronov, S. Basu, J. Pach and M. Sharir (eds.), *Discrete and Computational Geometry: The Goodman–Pollack Festschrift*, Algorithms and Combinatorics 25, Springer, 2003, pp. 139–156. [DOI](https://doi.org/10.1007/978-3-642-55566-4_6).

[4] E. Ackerman, O. Aichholzer and B. Keszegh, *Improved upper bounds on the reflexivity of point sets*, Computational Geometry 42 (2009), 241–249. [DOI](https://doi.org/10.1016/j.comgeo.2008.05.004); [author PDF](https://publications.ist.tugraz.at/files/publications/geometry/aak-iubrp-08.pdf). This concerns general-position worst-case bounds and other related questions, rather than the separated-partition bounds above.
