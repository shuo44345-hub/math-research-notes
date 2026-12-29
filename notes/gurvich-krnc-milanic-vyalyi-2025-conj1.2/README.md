# Adjacent-rooted induced paths: a seven-vertex obstruction

**Status:** Partial result on Gurvich–Krnc–Milanič–Vyalyi, [Conjecture 1.2](https://doi.org/10.37236/13023), Electronic Journal of Combinatorics 32(2) (2025), P2.27.

A graph with an induced three-vertex path but no avoidable one rooted at its endpoint and middle vertex must contain an induced graph \(F\) on seven vertices:
\[
 E(F)=\{xa,ab,bc,cd,dx,by,dy,yz\}.
\]
This gives the conjecture for all induced-\(F\)-free graphs, including induced-banner-free and induced-C4-free graphs. The claw-free case is already immediate from the absence of an induced fork. The unrestricted conjecture is not settled.

The proof extends the original avoiding-bag method and is entirely mathematical. The Hoffman–Singleton graph supplies a non-vacuous example outside the three previously established graph classes, in which every rooted path has a fork extension. The included Python regression checks the displayed examples only; it is not required by the theorem.

* Read [PROOF.md](PROOF.md) for the full proof, scope, and references.
* [proof.tex](proof.tex) is the matching LaTeX source.
* Run the optional check with Python 3:

      python3 verify/a_examples.py

  The recorded output is [verify/a_examples.log](verify/a_examples.log).

This note was developed through AI collaboration and independently checked by two AI reviewers. It is not peer reviewed and makes no claim of absolute priority. The original question and prior results are explicitly credited in the proof.
