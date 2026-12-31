# Uniform bounds on the antiferromagnetic Potts internal energy

This research note proves two partial ranges of Davies–Jenssen–Perkins–Roberts, *Extremes of the internal energy of the Potts model on cubic graphs*, Random Structures & Algorithms 53(1) (2018), 59–75, Conjecture 1 ([arXiv:1610.08496](https://arxiv.org/abs/1610.08496)):

- Both extremal energy bounds for every finite nonempty simple $d$-regular graph, $d\ge 2$, every integer $q\ge16(12d)^4$, and every finite positive inverse temperature.
- The same comparisons for all integer $q\ge2$ in an explicit high-temperature interval, uniform over graph order and colour number.

The note proves the expected equality conditions and quantitative stability bounds. It does **not** solve the original conjecture for all temperatures and colour numbers. The published zero theorem of Sokal and classical Fortuin–Kasteleyn expansion are explicitly credited. Earlier cubic and four-regular results, and free-energy inequalities, are distinguished in the manuscript. The accompanying exact program is a regression check, not the proof.

- [Proof (Markdown)](proof.md)
- [Proof (LaTeX)](proof.tex)
- [Regression program](check.py) and [actual log](check.log)
- [SHA-256 manifest](SHA256SUMS.txt)

Verification: two independent internal AI mathematical reviews of the identical corrected sources passed; a fresh run of the regression program reproduced the log byte for byte. No external peer review, Lean verification or absolute priority is claimed.
