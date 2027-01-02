---
title: "New exact parameter intervals with interior for fat Sierpiński gaskets"
author: "AI-assisted mathematical research note (internal independent checks)"
date: "2 January 2027"
geometry: margin=1in
---

## Abstract

Broomhead, Montaldi and Sidorov (Nonlinearity 17, 2004, 1455–1480)
conjectured that the common-ratio triangular iterated-function-system
attractor has nonempty planar interior for every contraction ratio
between $(\sqrt5-1)/2$ and $2/3$. We prove this on the closed interval
$[0.64214,0.64302]$ and on eight additional rational intervals given
below, all outside the previously proved interior intervals of
Hasselblatt and Plante. The first interval lies entirely below
$0.6439$, their smallest proved endpoint. In fact, throughout our
first interval, all three pairwise first-level triangle intersections
belong to the attractor. The proof uses the earlier return-cover
method, with new uniform integer bounds on inner triangles and an
exact finite certificate of their union coverage. The main interval
is covered by 175 adjoining certified parameter subintervals; return
words of length at most 23 suffice. The arithmetic checks use no
numerical tolerance, plotting, or finite sampling of points. The
whole conjectured range remains unresolved here.

## 1. Statement and earlier results

Let
$$
\Delta=\{(x_0,x_1,x_2)\in\mathbb R_{\ge0}^3:
x_0+x_1+x_2=1\},
$$
with its two-dimensional affine-plane topology. For $0<\lambda<1$
and $i\in\{0,1,2\}$ define
$$
f_i(x)=\lambda x+(1-\lambda)e_i,
$$
where $e_i$ is the $i$th coordinate vector. These are the three
similitudes with fixed points at the triangle vertices, expressed in
barycentric coordinates. Any three noncollinear fixed points give
an affinely equivalent model. Denote the compact attractor by
$S_\lambda$, so
$$
S_\lambda=\bigcap_{n\ge0}\Delta_n,\qquad
\Delta_0=\Delta,\quad
\Delta_{n+1}=\bigcup_{i=0}^2 f_i(\Delta_n).
$$

The first assertion of the conjecture in item (4) of Section 8
of the 26 March 2004 author manuscript [1, p. 25] asks whether
$S_\lambda$ has nonempty interior for every
$$
\omega_2<\lambda<2/3,\qquad
\omega_2=(\sqrt5-1)/2.
$$
The earlier arXiv version [1] gives it in Section 7, item (4).
For $\lambda\ge2/3$, the attractor is the whole triangle, which
is outside the nontrivial conjectured range.

For reference, let $\lambda_{\mathrm{rad}}$ be the unique real root in
$(0.64,0.65)$ of
$$
2\lambda^3-2\lambda^2+2\lambda-1=0.
$$
Proposition 2.7 of [1, author manuscript p. 8] gives nonempty
interior for all $\lambda\in[\lambda_{\mathrm{rad}},2/3)$, with
$\lambda_{\mathrm{rad}}\simeq0.6478$, and also describes the radial
holes there. Plante's 2012 dissertation [2, Main Theorem, p. 10]
and the published Hasselblatt–Plante paper [3] give exact
interior on the three closed intervals
$$
[0.6439,0.6441]\ \cup\ [0.6458,0.6466]\
\cup\ [0.6470,0.6472].
$$
Their stronger property of being generalized radial means
that all three intersections $f_i(\Delta)\cap f_j(\Delta)$
for $i\ne j$ are contained in the attractor [2, Definition 1.12,
p. 9]. Their work also distinguishes this property from mere
nonempty interior. The smaller threshold in [2, Proposition 1.13]
is the root $\lambda_{\mathrm{gr}}$ in $(0.64,0.65)$ of
$$
3\lambda^4-3\lambda^3+2\lambda-1=0.
$$
The thesis describes the corresponding approximate threshold
as $0.6422$. For precise comparison, this root lies strictly
between $0.64212$ and $0.64214$: the polynomial has opposite
signs at the indicated rational endpoints and is strictly increasing
on $(0.64,0.65)$. We do not claim a generalized-radial or interior
result below $\lambda_{\mathrm{gr}}$.

The dimension and measure results of Jordan [4], Jordan and
Pollicott [5], and the later Shmerkin–Solomyak absolute-continuity
theorem [6, Corollary 4.1] are important prior results about this
model. The latter gives positive measure for all supercritical real
ratios outside an exceptional set of Hausdorff dimension zero.
These do not assert interior for every parameter in the intervals
considered here. Positive measure alone does not imply nonempty
interior for arbitrary self-similar sets [7].

**Theorem 1.** For every real $\lambda\in[0.64214,0.64302]$,
$$
\bigcup_{i<j}\bigl(f_i(\Delta)\cap f_j(\Delta)\bigr)
\ \subseteq\ S_\lambda.
$$
In particular $S_\lambda$ has nonempty interior and is generalized
radial in the sense of [2, Definition 1.12], for every such
$\lambda$.

**Theorem 2.** For every real $\lambda$ in any of the following
eight closed intervals, $S_\lambda$ has nonempty interior:

| Left endpoint | Right endpoint |
|---:|---:|
| 0.64384900 | 0.64385100 |
| 0.64578990 | 0.64579010 |
| 0.64669000 | 0.64671000 |
| 0.64679900 | 0.64680100 |
| 0.64689990 | 0.64690010 |
| 0.64729000 | 0.64731000 |
| 0.64749900 | 0.64750100 |
| 0.64769900 | 0.64770100 |

All printed endpoints are exact terminating decimals. All nine
closed intervals are pairwise disjoint, within the conjectured
range, above $\lambda_{\mathrm{gr}}$, below $\lambda_{\mathrm{rad}}$,
and disjoint from the three earlier intervals in [2,3].
Their total length is exactly $0.00092840$.
The main interval in Theorem 1 has length $0.00088$.
Theorem 2 does not assert that the full pairwise intersections
belong to the attractor on those eight intervals.

## 2. Return-cover criterion and simplex coordinates

For a triple $l=(l_0,l_1,l_2)\ge0$ with $\sum_i l_i\le1$,
write
$$
T(l)=\{x\in\Delta:x_i\ge l_i\ \text{for all }i\}.
$$
This is a closed triangle (possibly a point). For $0<a<1/2$,
let
$$
K(a)=\bigcup_{\sigma}T(\sigma(a,a,0)),
$$
where $\sigma$ ranges over all three distinct permutations of the
triple. By symmetry of the IFS it suffices to cover the one target
$T(a,a,0)$ by images of these three triangles. When $a=1-\lambda$,
$K(a)$ is precisely the union of the three pairwise first-level
intersections. When $a$ is fixed at $1-L$ for $\lambda\in[L,U]$,
it is a (possibly smaller) union of closed triangles.

Here is the finite return-cover criterion, used in the earlier
work [2, Sections 1.2–2.2; 3]. Let $K\subseteq\Delta$ be nonempty.
Suppose there is a finite set of nonempty words $w$ in the alphabet
$\{0,1,2\}$ such that
$$
K\subseteq\bigcup_w f_w(K),\qquad
f_w=f_{w_0}\circ\cdots\circ f_{w_{d-1}}
\quad (d=|w|\ge1).
$$
Then $K\subseteq S_\lambda$. Indeed, first $K\subseteq\Delta_0$.
If $K\subseteq\Delta_n$, then $f_w(K)\subseteq\Delta_{n+d}
\subseteq\Delta_{n+1}$, because $\Delta_k$ are nested. Induction
gives $K\subseteq\Delta_n$ for all $n$. This proof uses a cover of
the full closed triangles, not just their interiors or a dense
sample.

For a word $w$ of length $d$, put
$$
t_w(\lambda)=\sum_{j=0}^{d-1}(1-\lambda)\lambda^j e_{w_j}.
$$
Direct composition gives
$$
f_w(x)=t_w(\lambda)+\lambda^d x.
$$
In particular the image of $T(l)$ consists of those points of
$\Delta$ with coordinates at least $t_w(\lambda)+\lambda^d l$.
Inside the target $T(a,a,0)$ use the affine coordinates
$$
x=(a,a,0)+s u,\qquad u\in\Delta,\quad s=1-2a>0.
$$
If a source triangle has lower triple $\sigma(a,a,0)$, its image
intersected with the target is represented in $u$-coordinates by
the lower bounds
$$
u_i\ge \max\left(0,\frac{t_{w,i}(\lambda)
+\lambda^d (\sigma(a,a,0))_i-(a,a,0)_i}{s}\right).
$$
Thus uniform upper estimates for these normalized lower bounds
give closed **inner** triangles that belong to the true images
for every $\lambda$ in a given interval.

## 3. Uniform integer bounding of inner triangles

The parameter interval is always $[L,U]=[\ell/Q,h/Q]$ where
$Q=10^8$ and $0.64\le L\le U\le0.65$. We use a fixed maximum
word length $H=28$ and the common integer scale $D=Q^{H+1}$.
Define integers
$$
\begin{aligned}
A_{\mathrm{hi}}&=(Q-\ell)Q^H,\\
A_{\mathrm{lo}}&=(Q-h)Q^H,\\
S&=(2\ell-Q)Q^H,\\
B_j&=\max\{(Q-\ell)\ell^j,(Q-h)h^j\}Q^{H-j}
\qquad(0\le j\le H).
\end{aligned}
$$
Here $B_j/D$ is an upper bound on $(1-\lambda)\lambda^j$:
for $j=0$ this expression is decreasing, for $j=1$ its
derivative is $1-2\lambda<0$, and for $j\ge2$ its derivative
has sign $j-(j+1)\lambda>0$ on this interval. Consequently
the maximum really is one endpoint. All bounds are valid at
both parameter endpoints.

There are two versions, both using the same integer routine.

* In the variable version used for Theorem 1, choose
  $a=1-\lambda$. Then $s=2\lambda-1\ge S/D$.
  The term $t_w(\lambda)-(a,a,0)$ has an exact cancellation
  in the first coordinate if the first letter is $0$, and in
  the second if it is $1$. After multiplying by $D$, the three
  possible first-letter componentwise upper bounds are
  $$
  (0,-A_{\mathrm{lo}},0),\quad
  (-A_{\mathrm{lo}},0,0),\quad
  (-A_{\mathrm{lo}},-A_{\mathrm{lo}},A_{\mathrm{hi}}),
  $$
  respectively. Subsequent letter $i$ in position $j$ increases
  the upper bound by $B_j e_i$. Thus the exact relative lower
  triple of the word cylinder is bounded above coordinatewise
  by $v/D$, with $v$ the integer triple obtained from this rule.
  For each choice of two source coordinates add $B_d$ to those
  coordinates of $v$, bounding $\lambda^d a$ from above.

* In the fixed version used for Theorem 2, put $a=1-L$ for
  the whole parameter interval, so $s=S/D$ is constant.
  The same first-letter upper bounds apply with $A_{\mathrm{lo}}$
  replaced by $A_{\mathrm{hi}}$: for example
  $(1-\lambda)-a\le0$ when the first letter is $0$.
  Subsequent increments are the same $B_j e_i$.
  The image-source term now has upper bound
  $$
  R_d=(Q-\ell)h^d Q^{H-d}
  $$
  in place of $B_d$ on the chosen two coordinates, since
  $\lambda^d a\le U^d(1-L)$.

Let $v'$ be the triple after adding the source term at a
word of depth $d$. Clip its coordinates at zero, obtaining
$p_i=\max(v'_i,0)$. If $\sum_i p_i\le S$, retain the inner
triangle in normalized coordinates with lower bounds $p_i/S$.
Indeed the true relative numerator is at most $v'_i/D$;
its positive part divided by $s\ge S/D$ is at most $p_i/S$.
This also covers the case of a negative numerator and the case
of an exact zero on a triangle boundary. If $\sum p_i>S$,
the proposed inner triangle is empty and is discarded.

For checking coverage it is convenient to multiply normalized
coordinates by $S$. Thus all retained triangles have integer
lower triples $p=(p_0,p_1,p_2)$ and are subsets of
$$
\Delta(S)=\{(X,Y,Z)\ge0:X+Y+Z=S\}.
$$
The proof only uses these uniformly contained triangles.
It does not claim that the bounds give the whole true image
or that a failed certificate implies an empty interior.

## 4. Finite dominance pruning and full closed coverage

We give the mathematical justification of the two exact pruning
steps and the coverage algorithm used in the attached program.

### 4.1. Dominance

For two lower triples $p,q$ in $\Delta(S)$, the inequality
$q_i\le p_i$ for each $i$ implies that the triangle with lower
bounds $p$ is contained in the triangle with lower bounds $q$.
Deleting $p$ from a candidate union therefore does not change
that union if $q$ is present. The program keeps only the
coordinatewise minimal lower triples, called the frontier below.

At a word prefix let $v$ be the relative integer upper triple
before the source term is added. Every continuation increases
its coordinates by nonnegative weights; the source term is
also nonnegative. Consequently every proposed descendant
inner triangle has lower triple at least
$$
\widehat v=(\max(v_i,0))_{i=0}^2
$$
coordinatewise. If $\sum_i\widehat v_i>S$, no such proposed
inner triangle is nonempty. If an already kept lower triple
$q$ satisfies $q\le\widehat v$ coordinatewise, every possible
proposed descendant triangle is contained in the existing
triangle $q$. The entire subtree may therefore be pruned.
Every retained lower triple still comes from a nonempty word
and one of the source triangles, even when duplicate triples
are stored only once. In particular all retained triangles
are certified inner images of the required kind.

For efficiency the program finds coordinatewise dominators
by lexicographic sorting and prefix minima. At any scan
position, candidates already inserted have first coordinate
no larger than the current one. A prefix minimum of their
third coordinates over second coordinates at most the current
second coordinate detects exactly whether such a dominator
exists. The binary indexed array in the code implements these
prefix minima: entry $i$ represents the minimum over the
index block ending at $i$ of length equal to its least
positive binary place. The query walks disjoint blocks of
the requested prefix, and a point update visits its containing
blocks. It is initialized with $S+1$, larger than every
valid lower coordinate. When a point is dominated in the
frontier procedure, the same earlier dominator suffices for
any later point it could have dominated.

The same prefix-minimum check is applied to all prefixes
before generating the next depth. Because the kept frontier
is a sorted list of lower triples, the first-coordinate sweep
in the prefix pruning is exact. Neither pruning step is
necessary for the soundness of an affirmative cover: deleting
legitimate triangles can only make a sufficient certificate
harder to obtain.

### 4.2. A finite sweep with exact closed boundaries

A triangle with integer lower triple $(p_0,p_1,p_2)$ is, at
fixed first coordinate $X$, the interval
$$
[p_1,S-p_2-X]
$$
in the second coordinate, provided $X\ge p_0$ and the interval
is nonempty. The second-coordinate section of the target is
$[0,S-X]$ for $0\le X\le S$.

Sort all distinct first-coordinate starts $p_0$ of the kept
triangles and include the endpoints $0,S$. On each nonzero
slab $[x,r]$ between consecutive such values, use only triangles
whose start is at most $x$, including those starting exactly
at $x$. Triangles starting at $r$ are not used in this slab.
It is sufficient to check that their intervals cover
$[0,S-r]$ at the right endpoint $r$. To prove this, take a
chain of intervals covering that interval at $r$, starting
at second coordinate zero and extending its upper reach.
When $X$ moves from $r$ to any smaller value in the slab,
every lower endpoint is unchanged and every upper endpoint
increases by $r-X$. The intervals in the chain remain
nonempty; every previous overlap persists, and the last
one reaches the extended target top $S-X$. This also proves
coverage of both closed slab boundaries.

For the check at $r$, sort the active intervals by their lower
endpoint. Begin with reach zero and scan. An interval whose
lower endpoint is at most the present reach increases the
reach to the larger of the old reach and its upper endpoint.
If the upper endpoint is at least $S-r$, the target section
is covered. If instead the next lower endpoint exceeds the
reach, there is a gap and the check fails. Empty or nonextending
intervals do not raise the reach. If the last target section
degenerates to the point zero, success still requires an
actual active interval covering zero; the code does not
return success from the initial reach alone. Thus a positive
result is an exact cover of the whole closed target simplex,
including its boundary.

This reduces the geometric claim for a whole parameter
interval to finitely many integer comparisons. The algorithm
tries all word lengths up to its fixed maximum, stopping
when the retained union covers the target. On a successful
interval its finite set of words therefore proves the
return-cover criterion of Section 2 for every real parameter
in that interval.

## 5. Exact certificates and results

The main interval is verified by adaptive integer bisection.
Starting at $(\ell,h)=(64214000,64302000)$ with denominator
$Q=10^8$, run the variable-overlap certificate. If it does
not yet certify a cover, split at the integer midpoint and
run both closed halves. The program has a finite call cap
and asserts that no unit-width failing interval is encountered.
A failure is not silently accepted. Each accepted whole
interval is certified by Sections 2–4. At termination
the program sorts all accepted intervals and checks equality
of every adjoining pair of endpoints and equality to the
original outer endpoints. Therefore the finite list covers
the entire claimed continuum without gaps.

The actual run of the exact code gives 349 adaptive calls
and 175 accepted adjoining closed subintervals. The largest
return length is 23, the largest frontier has 159 triangles,
and the largest count of checked slabs is 103.
These values refer to the dominated-triangle removal
implemented in the supplied verifier. The first interval
requires no fixed-size parameter grid and no assumption that
the interior property is monotone in the contraction ratio.

For the eight intervals in Theorem 2, apply the fixed version
directly once per interval. The actual output is as follows.

| Interval | Word depth | Frontier | Slabs |
|---|---:|---:|---:|
| $[0.64384900,0.64385100]$ | 17 | 325 | 189 |
| $[0.64578990,0.64579010]$ | 14 | 261 | 158 |
| $[0.64669000,0.64671000]$ | 17 | 257 | 157 |
| $[0.64679900,0.64680100]$ | 17 | 271 | 168 |
| $[0.64689990,0.64690010]$ | 23 | 357 | 228 |
| $[0.64729000,0.64731000]$ | 17 | 283 | 171 |
| $[0.64749900,0.64750100]$ | 23 | 313 | 197 |
| $[0.64769900,0.64770100]$ | 17 | 291 | 181 |

In both versions, a successful cover of the single target
implies a cover of the three target triangles by symmetry:
coordinate permutations permute the three IFS maps and
also the three source triangles. The return-cover criterion
then puts $K(a)$ in $S_\lambda$. Its triangle side scale
$1-2a$ is positive on our intervals, so its interior in the
plane of $\Delta$ is nonempty. In the variable version
$a=1-\lambda$, giving the entire primary overlap union,
as asserted in Theorem 1. In the fixed version it suffices
that $a=1-L$. This proves both theorems.

The exact program is reproduced below and also provided
as a standalone Python 3 file, together with the actual
verification output. It uses only standard-library integer
arithmetic, integer index operations, and exact fractions for
the stated threshold comparisons. Every affirmed parameter
interval is covered uniformly, and every planar coverage
check includes the whole target simplex. The method is
deliberately sufficient, not a necessary test for interior.
No result for the remaining parameters or a general
classification of holes is asserted.

## 6. Reproducible verifier

```python
"""Exact integer certificates for the triangular IFS interior intervals."""
from bisect import bisect_right
from itertools import groupby
from fractions import Fraction

Q = 10**8
H = 28
MAIN = (64214000, 64302000)
FIXED = (
    (64384900, 64385100),
    (64578990, 64579010),
    (64669000, 64671000),
    (64679900, 64680100),
    (64689990, 64690010),
    (64729000, 64731000),
    (64749900, 64750100),
    (64769900, 64770100),
)

def prefix_min(tree, i, infinity):
    value = infinity
    while i:
        value = min(value, tree[i])
        i -= i & -i
    return value

def update_min(tree, i, value):
    while i < len(tree) and tree[i] > value:
        tree[i] = value
        i += i & -i

def frontier(points, S):
    """Delete a lower-bound triple if an earlier triple is <= coordinatewise."""
    points = sorted(set(points))
    ys = sorted({v for _, v, _ in points})
    index = {v: i+1 for i, v in enumerate(ys)}
    tree = [S+1] * (len(ys)+1)
    result = []
    for x, y, z in points:
        i = index[y]
        if prefix_min(tree, i, S+1) <= z:
            continue
        result.append((x, y, z))
        update_min(tree, i, z)
    return result

def clip(v, S):
    p = tuple(max(x, 0) for x in v)
    return p if sum(p) <= S else None

def prune(words, kept, S):
    candidates = []
    for w in set(words):
        p = clip(w, S)
        if p is not None:
            candidates.append((p, w))
    if not kept:
        return [w for _, w in candidates]
    candidates.sort()
    ys = sorted({v for _, v, _ in kept})
    index = {v: i+1 for i, v in enumerate(ys)}
    tree = [S+1] * (len(ys)+1)
    j = 0
    result = []
    for (x, y, z), w in candidates:
        while j < len(kept) and kept[j][0] <= x:
            _, v, t = kept[j]
            update_min(tree, index[v], t)
            j += 1
        if prefix_min(tree, bisect_right(ys, y), S+1) > z:
            result.append(w)
    return result

def cover(kept, S):
    """All x-slabs, using only triangles started at or before the left end."""
    if not kept:
        return False, 0
    active = []
    last = 0
    checks = 0
    def slab(r):
        reach = 0
        top = S-r
        for y, s in sorted(active):
            if y > reach:
                return False
            upper = s-r
            if upper >= top:
                return True
            reach = max(reach, upper)
        return False
    for x, group in groupby(kept, lambda p: p[0]):
        if x > last:
            checks += 1
            if not slab(x):
                return False, checks
        active.extend((y, S-z) for _, y, z in group)
        last = x
    if last < S:
        checks += 1
        if not slab(S):
            return False, checks
    return True, checks

def certify(lo, hi, mode, H=H):
    assert 64*Q <= 100*lo <= 100*hi <= 65*Q
    # Common denominator Q^(H+1); S is the normalized coordinate scale.
    den = Q**H
    S = (2*lo-Q)*den
    T = [max((Q-lo)*lo**j, (Q-hi)*hi**j)*Q**(H-j)
         for j in range(H+1)]
    high = (Q-lo)*den
    low = (Q-hi)*den if mode == "variable" else high
    # Subtract target lower (a,a,0); first-letter cancellation is exact.
    words = [(0,-low,0), (-low,0,0), (-low,-low,high)]
    kept = []
    checks = 0
    for depth in range(1, H+1):
        words = prune(words, kept, S)
        r = (T[depth] if mode == "variable"
             else (Q-lo)*hi**depth*Q**(H-depth))
        new = []
        for x, y, z in words:
            for w in ((x+r,y+r,z), (x+r,y,z+r), (x,y+r,z+r)):
                p = clip(w, S)
                if p is not None:
                    new.append(p)
        kept = frontier(kept+new, S)
        if depth >= 8:
            ok, checks = cover(kept, S)
            if ok:
                return depth, len(kept), checks
        if not words:
            break
        w = T[depth]
        words = [v for x,y,z in words
                 for v in ((x+w,y,z), (x,y+w,z), (x,y,z+w))]
    return None

def adaptive(lo, hi):
    stack = [(lo,hi)]
    passed = []
    calls = 0
    while stack:
        l,h = stack.pop()
        calls += 1
        assert calls <= 2000
        result = certify(l,h,"variable")
        if result is not None:
            passed.append((l,h,*result))
            continue
        assert h-l > 1, (l,h)
        m = (l+h)//2
        stack.extend(((m,h),(l,m)))
    passed.sort()
    assert passed[0][0] == lo and passed[-1][1] == hi
    assert all(a[1] == b[0] for a,b in zip(passed,passed[1:]))
    return calls, passed

def endpoint(u):
    return f"{u//Q}.{u%Q:08d}"

def main():
    old = ((64390000,64410000),(64580000,64660000),
           (64700000,64720000))
    # Both thresholds are used only to state the exact scope of the results.
    f = lambda x: 3*x**4 - 3*x**3 + 2*x - 1
    g = lambda x: 2*x**3 - 2*x**2 + 2*x - 1
    assert f(Fraction(64212,100000)) < 0 < f(Fraction(MAIN[0],Q))
    assert g(Fraction(max(h for _,h in FIXED),Q)) < 0
    for l,h in (MAIN,)+FIXED:
        assert l < h and all(h<a or l>b for a,b in old)
    calls, rows = adaptive(*MAIN)
    print(f"variable overlap interval [{endpoint(MAIN[0])},{endpoint(MAIN[1])}]")
    print(f"adaptive calls={calls}, adjoining certified intervals={len(rows)}")
    print(f"max depth={max(r[2] for r in rows)}, max frontier={max(r[3] for r in rows)}, max slabs={max(r[4] for r in rows)}")
    width = MAIN[1]-MAIN[0]
    for lo,hi in FIXED:
        result = certify(lo,hi,"fixed")
        assert result is not None, (lo,hi)
        depth, triangles, slabs = result
        width += hi-lo
        print(f"fixed [{endpoint(lo)},{endpoint(hi)}] depth={depth}, frontier={triangles}, slabs={slabs}")
    print(f"total disjoint new interval length={endpoint(width)}")
    print("PASS: exact integer inner-triangle and complete-slab certificates")

if __name__ == "__main__":
    main()
```

## References

[1] D. Broomhead, J. Montaldi and N. Sidorov,
*Golden gaskets: variations on the Sierpiński sieve*,
Nonlinearity **17**(4) (2004), 1455–1480,
DOI: [10.1088/0951-7715/17/4/017](https://doi.org/10.1088/0951-7715/17/4/017).
[26 March 2004 author manuscript, Manchester MIMS EPrint 2005.16](https://eprints.maths.manchester.ac.uk/43/1/golden.pdf),
Eq. (1.1), Lemma 1.3, Proposition 2.7 (printed p. 8),
Section 8 item (4), assertion (1) (printed p. 25).
The earlier [arXiv:math/0309304](https://arxiv.org/abs/math/0309304)
has the conjecture in Section 7 item (4).

[2] D. J. Plante Jr., *On the Interior of "Fat" Sierpinski
Triangles*, Ph.D. dissertation, Tufts University, May 2012.
[Institutional dissertation](https://dl.tufts.edu/downloads/dj52wg71n?filename=fx719z67w.pdf).
Indexed primary text at printed pp. 9–13 (Definition 1.12,
Proposition 1.13, Main Theorem, Inclusion Theorem,
Criterion 1.17 and the primary-overlap return construction);
open questions pp. 70–71.

[3] B. Hasselblatt and D. Plante Jr.,
*On the Interior of "Fat" Sierpiński Triangles*,
Experimental Mathematics **23**(3) (2014), 285–309,
DOI: [10.1080/10586458.2014.900731](https://doi.org/10.1080/10586458.2014.900731).
Published bibliographic record and author abstract give the
same three closed intervals as [2].

[4] T. Jordan, *Dimension of fat Sierpiński gaskets*,
Real Analysis Exchange **31**(1) (2005/06), 97–110.
[Author manuscript](https://people.maths.bris.ac.uk/~matmj/overlapgasket.pdf).

[5] T. Jordan and M. Pollicott, *Properties of measures
supported on fat Sierpinski carpets*,
Ergodic Theory and Dynamical Systems **26**(3) (2006), 739–754,
DOI: [10.1017/S0143385705000696](https://doi.org/10.1017/S0143385705000696).

[6] P. Shmerkin and B. Solomyak,
*Absolute continuity of complex Bernoulli convolutions*,
Mathematical Proceedings of the Cambridge Philosophical Society
**161**(3) (2016), 435–453,
DOI: [10.1017/S0305004116000335](https://doi.org/10.1017/S0305004116000335).
[Author manuscript, arXiv:1504.00631](https://arxiv.org/pdf/1504.00631),
Section 4.1, Corollary 4.1.

[7] M. Csörnyei, T. Jordan, M. Pollicott, D. Preiss and
B. Solomyak, *Positive-measure self-similar sets without interior*,
Ergodic Theory and Dynamical Systems **26**(3) (2006), 755–758,
DOI: [10.1017/S0143385705000702](https://doi.org/10.1017/S0143385705000702).

## Scope and verification status

The original conjecture, the earlier return-cover criterion,
and the earlier interior, dimension and measure results are
credited above. This note supplies new explicit interval
certificates for the nontrivial interior assertion; it does not
claim an entirely new return-cover principle, a full resolution
of the conjecture, or absolute literature priority. The
mathematical proofs and exact integer computations have undergone
independent internal AI checks. This is not external peer review.
