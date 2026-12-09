# Independent check of the sphere census and its tenth-level holdout

Burton’s Table 1 counts generalized triangulations up to combinatorial isomorphism, with orientation forgotten. Its two columns restricted to \(S^3\) give 46,916,426 triangulations through nine tetrahedra, including 31,017,533 with one vertex. Burton and He report 422,533,279 one-vertex triangulations of \(S^3\) with **at most** ten tetrahedra. Subtraction gives **391,515,746 at exactly ten tetrahedra and one vertex**. The all-vertex column ends at nine in the sources checked. [Burton, Table 1](https://arxiv.org/pdf/1011.4169#page=6) · [Burton and He, §1.2](https://arxiv.org/pdf/2303.06321#page=3)

### Prediction at ten tetrahedra

I evaluated the four least-squares models trained through \(n=9\) against the independent one-vertex count at \(n=10\). The reported errors are \(100(\widehat S_{10}/391515746-1)\), where \(\widehat S_{10}\) is obtained by exponentiating the fitted log count.

| Model for \(\log S_n\) | Prediction, training on 2–9 | Error, 2–9 | Error, 3–9 | Error, 4–9 |
|---|---:|---:|---:|---:|
| \(a+bn\) | 195,057,525 | −50.18% | −37.80% | −23.11% |
| \(a+bn+c\log n\) | 389,119,359 | −0.61% | +8.89% | +1.42% |
| \(a+bn+cn\log n\) | 455,949,752 | +16.46% | +18.43% | +5.30% |
| \(a+bn+cn\log\log n\) | 500,700,279 | +27.89% | +20.28% | +5.64% |

The power correction to exponential growth gave the smallest relative error in all three training windows. Even its fitted exponential base ranged from 18.89 to 21.84. This is a comparison on one held-out level. [Fit code](../sphere_census_fit.py)

### Exact and sampled counting measures

The exact census enumerates connected closed facet pairings up to isomorphism, passes the full pairing automorphism list to the gluing search, requires orientability and finite vertex links, and uses empty purge flags. Regina’s sphere recognition selects the \(S^3\) classes. After coherent orientation, if a sphere has \(a\) automorphisms, \(a_+\) of them orientation-preserving, it contributes \(2a_+/a\) oriented classes and \(24n/a\) rooted flags up to isomorphism. Multiplying that rooted contribution by \(12^n n!/(12n)\) counts its coherently oriented labelled tables. The all-vertex ambient oriented denominator in a one-vertex row gives the joint fraction of ambient classes that are one-vertex spheres. [Census driver](../sphere_census_compute.py) · [Independent automorphism counts](../schreier_regina_check.py)

The completed checkpoint files at \(n=1,\ldots,7\) had precisely \(1,2,4,10,28,97,359\) distinct consecutive pairing IDs respectively. Their sphere totals reproduce both published columns. At seven tetrahedra I resummed all 359 entries. The all-vertex orientation-forgotten, oriented and rooted sphere counts were 247,644, 494,054 and 40,739,444. The one-vertex counts were 169,077, 338,079 and 27,986,964. The orientable manifold totals of 658,474 all-vertex and 487,820 one-vertex match the independent manifold census. All seven-tetrahedron recognition calls completed, taking 632.827 seconds for all pairing work. [Completed summary](../sphere_census_n7_summary.json) · [Checkpoints](../sphere_census_n7_checkpoints.jsonl)

Independent facet-pairing enumeration gives 1,635 pairings at eight tetrahedra. The deadline is checked before starting each pending pairing. An in-progress pairing can run beyond the budget, and only finished pairings are checkpointed. A partial file therefore gives exact subtotals for its completed pairings. Its zero unresolved-recognition count concerns the triangulations submitted to recognition. The prefix of pairing IDs is deterministic.

For sampling, shuffling the \(4n\) facets and pairing successive entries generates a uniform perfect matching. Each pair independently receives one of its three orientation-compatible maps. The resulting labelled space has \(Z=(4n-1)!!\,3^{2n}\) tables, of which each unoriented \(S^3\) class receives \(2\cdot12^n n!/a\). Conditional on connectedness this is the rooted measure. The Wilson intervals use the appropriate connected or manifold subsample sizes and have approximate binomial coverage. I checked that each saved sample at \(n=8,10\) has 1,000 distinct batch seeds and 1,000 trials per batch. Thus both reached their fixed sample size. Restarting an interrupted sample resumes by batch ID and requires the same batch size and seed convention. [Sampler](../sphere_census_sample.py)

I rerecognized the saved signatures. All 17 hits at \(n=8\) and both hits at \(n=10\) are asymmetric spheres. The two at ten tetrahedra both have one vertex. The published one-vertex count quantitatively checks the scale of this observation. Since \(a\ge1\), the unconditional per-trial probability of a one-vertex \(S^3\) at \(n=10\) is at most \(2\cdot12^{10}10!\cdot391515746/Z=1.577645\times10^{-7}\), rounded up. One million independent trials therefore expect at most 0.158 such hits, with probability at most 1.122% of observing two or more. This is an unusually high draw at that level. [Eight-tetrahedron sample](../sphere_census_sample_n8_summary.json) · [Ten-tetrahedron sample](../sphere_census_sample_n10_summary.json)

I replayed both ten-tetrahedron batches containing hits in memory. An independent loop enumerated the three allowed face maps by Regina permutation sign, rebuilt all 2,000 labelled tables from the two seeds, and repeated recognition. Every saved counter and the exact ordered signature list matched in both batches. This checks reproducibility of the unusual draw. The replay uses the same random seeds.

| Batch | Seed | Connected out of 1,000 | Closed manifolds | One-vertex spheres | Hit trial, zero-based | Isomorphism signature |
|---:|---:|---:|---:|---:|---:|---|
| 545 | 202612170545 | 977 | 1 | 1 | 618 | kLLAMvQkcdecfghjiijakavdaohofj |
| 980 | 202612170980 | 975 | 1 | 1 | 483 | kLALALMkaccdefgiijjbgfcgabppwv |

A separate exact five-tetrahedron run started with no checkpoint files and finished in 1.454 seconds. The all-vertex sphere counts were 1,903 orientation-forgotten, 3,735 oriented and 198,214 rooted. The corresponding one-vertex counts were 1,297, 2,587 and 140,392. All six totals matched the original run.

The original fit environment imports Regina 7.4, NumPy 2.4.4 and Matplotlib 3.10.9 together using the first command below. The isolated interpreter used to cross-check the fits imports the same NumPy and Matplotlib versions.

~~~sh
PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python -c 'import regina, numpy, matplotlib; print(regina.versionString(), numpy.__version__, matplotlib.__version__)'
/tmp/tetra-sphere-fit-venv/bin/python -c 'import numpy, matplotlib; print(numpy.__version__, matplotlib.__version__)'
~~~
