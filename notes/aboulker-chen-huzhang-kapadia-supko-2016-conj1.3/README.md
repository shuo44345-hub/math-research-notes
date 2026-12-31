# Metric lines with three arbitrary distance values

For every finite metric space on $n\ge2$ points with at most three distinct positive distances, there are $\Omega(n^{4/3})$ distinct Chen–Chvátal lines. The constant is independent of the three real values, and universal lines are allowed. Binary constructions already show that this exponent is best possible for the minimum.

The [proof](proof.md) handles the rainbow triangle pattern (represented by $\{2,3,5\}$) and the doubling chain $\{1,2,4\}$, after reducing the remaining patterns to cited results. This is the three-distance case of [Aboulker et al., Conjecture 1.3](https://arxiv.org/abs/1412.8283), not a proof for arbitrary fixed numbers of distances or of the all-orders Chen–Chvátal conjecture. The proof credits the published $\{1,2,3\}$ argument and the [previously posted aspect-ratio-two result](https://github.com/1337isnot1337/solved-conjectures/pull/2825).

[LaTeX version](proof.tex) · [Regression code](check.py) · [Recorded output](check.log). Run `python3 -I -B check.py` with a standard Python 3.10+ interpreter. The tests examine all labeled assignments on 3–5 points for seven palettes and 102 additional block constructions; they do not establish the asymptotic claim.

This repository note was written and checked with AI assistance, including two independent internal AI reviews. It has not been peer reviewed. No third-party proof code is included.
