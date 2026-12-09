# Sphere census growth study — reviewed 2026-12-07

The local headless census is complete through seven tetrahedra: at seven it finds **247,644 spheres**, including **169,077 one-vertex spheres**, after all 359 dual pairings and with no unresolved cases. Published counts extend the exact one-vertex sequence through ten, where the count is **391,515,746**. Independent checks include a fresh five-tetrahedron enumeration without checkpoints, a separate subgroup-count denominator, recognition of every sampled sphere, and replay of the two ten-tetrahedron batches containing hits. The fitted counts are unlabelled, orientation-forgotten combinatorial isomorphism classes of generalized tetrahedral triangulations.

The tenth count provides a held-out comparison. Fitting sizes 2–9, an exponential with a power prefactor predicts it within 0.7%; the tested n log n and n log log n corrections overshoot by about 16% and 28%. These observations leave the asymptotic question open. The useful lower-bound target is to control the sphere fraction within a large subgroup family, or to make the enrichment construction repeatable with recoverable records.

A subsequent exact search at eight tetrahedra measured which dual pairings admit at least one sphere. It found witnesses on 1,616 of 1,635 canonical pairings and exhausted the remaining 19. Weighted as rooted Euler matchings, the successful fraction is 2,020,817/2,027,025. The stopping rule gives support, while the sphere-count fits above use numbers of distinct triangulations. [Support census and audit](exact-euler-matching-support-at-eight-tetrahedra.md) · [Two probabilities and their growth thresholds](euler-tour-sphere-probability-and-automorphism-weights.md)

## Sources and recognition audit

The original `sphere_fibres.py::VERIFIED_CENSUS` records recognized one-vertex spheres through n=6. Regina `Triangulation3.isSphere()` supplies the sphere decision. In contrast, `schreier_census.cpp`, `schreier-census.tsv`, `schreier-n9.txt`, `schreier-regina-results.json`, and the link checks in `recognize.py` concern manifolds, including nonspheres. Spherical vertex links and trivial homology are not used as substitutes for sphere recognition.

The exact published one-vertex and all-vertex counts through nine are from [Burton, Table 1, PDF page 6](https://arxiv.org/pdf/1011.4169#page=6). Their one-vertex cumulative total is 31,017,533. [Burton–He, §1.2, PDF page 3](https://arxiv.org/pdf/2303.06321#page=3) gives 422,533,279 one-vertex spheres through ten. Subtracting gives **S₁₀ = 422,533,279 − 31,017,533 = 391,515,746**. The tenth value is published evidence, not a new exhaustive local enumeration. No all-vertex tenth count or tenth manifold denominator is assumed.

The native census enumerates connected, orientable, finite face gluings with no minimality or primeness purge. All completed sphere triples through six agree with the original unoriented, oriented and rooted data. All-vertex manifold totals are orientable-only in local results; the published manifold denominator below includes nonorientable manifolds.

## Exact counts and fits

| n | One-vertex spheres Sₙ | log(Sₙ)/n | Successive ratio | Provenance |
|---:|---:|---:|---:|---|
| 1 | 1 | 0.000000 | — | Local + published |
| 2 | 3 | 0.549306 | 3.000000 | Local + published |
| 3 | 20 | 0.998577 | 6.666667 | Local + published |
| 4 | 128 | 1.213008 | 6.400000 | Local + published |
| 5 | 1,297 | 1.433562 | 10.132812 | Local + published |
| 6 | 13,660 | 1.587038 | 10.531997 | Local + published |
| 7 | 169,077 | 1.719730 | 12.377526 | Local + published |
| 8 | 2,142,197 | 1.822168 | 12.669949 | Published |
| 9 | 28,691,150 | 1.908011 | 13.393329 | Published |
| 10 | 391,515,746 | 1.978554 | 13.645871 | Published |

OLS fits use natural logs and equal weights on exact log counts. The four models for log Sₙ are a+bn, a+bn+c log n, a+bn+c n log n, and a+bn+c n log log n. The comparison begins at n=2 because log log n is undefined at n=1. The all-vertex sequence is fitted separately through nine. Coefficients, residual vectors, condition numbers, deletion of early points and held-out-last errors are saved in `sphere_census_fits.json`. Regression coefficients have no claimed asymptotic confidence interval.

| Model for log Sₙ | a (fit 2–10) | b | c | Log RMSE | Prediction of S₁₀ from 2–9 | Relative error |
|---|---:|---:|---:|---:|---:|---:|
| a+bn | -4.247606 | 2.359962 | 0.000000 | 0.351605 | 195,057,525 | -50.179% |
| a+bn+c log n | -2.602216 | 2.949805 | -3.089164 | 0.057055 | 389,119,359 | -0.612% |
| a+bn+c n log n | -1.004869 | 0.601402 | 0.644355 | 0.058319 | 455,949,752 | +16.458% |
| a+bn+c n log log n | 5.475737 | -1.112258 | 3.060014 | 0.082656 | 500,700,279 | +27.888% |

The prediction column excludes n=10 from training. The coefficients and RMSE use n=2…10. Thus the held-out error is independent of the displayed full-fit residual. For a+bn+c log n, the corresponding count model is exp(a) exp(bn) nᶜ.

| Training starts at n | Model | Fit-through-10 c | Log RMSE | Held-out tenth error |
|---:|---|---:|---:|---:|
| 2 | a+bn+c log n | -3.089164 | 0.057055 | -0.612% |
| 2 | a+bn+c n log n | 0.644355 | 0.058319 | +16.458% |
| 2 | a+bn+c n log log n | 3.060014 | 0.082656 | +27.888% |
| 3 | a+bn+c log n | -3.677870 | 0.038612 | +8.890% |
| 3 | a+bn+c n log n | 0.634173 | 0.061649 | +18.429% |
| 3 | a+bn+c n log log n | 2.655788 | 0.068962 | +20.278% |
| 4 | a+bn+c log n | -2.871999 | 0.013872 | +1.424% |
| 4 | a+bn+c n log n | 0.443613 | 0.016410 | +5.302% |
| 4 | a+bn+c n log log n | 1.806075 | 0.016775 | +5.639% |

The positive fitted n log n coefficient changes substantially when early points are removed. Increasing successive ratios are also compatible with an exponential times a negative power of n. These fits test finite-data descriptions; they establish neither a superexponential lower bound nor an exponential upper bound. [Standalone figure](../sphere_census_growth.png) · [CSV](../sphere_census_counts.csv)

## The combinatorial and group-theoretic counting target

For $\Gamma=A_4*_{C_3}S_3$, a connected oriented tetrahedral table with $n$ tetrahedra is a conjugacy class of torsion-free index-$12n$ subgroups. These are equivalently transitive Schreier graphs with their generator labels preserved, up to isomorphism. Choosing a root selects an actual subgroup. The index of its normalizer bounds the number of conjugates by $12n$, so passing from actual subgroups to conjugacy classes loses only a linear factor. Forgetting ambient orientation loses at most another factor two.

There is an exact algebraic sphere certificate. Put $p=b^{-1}t$. For each $p$-cycle of length $\ell$ based at the coset $Hg$, take $gp^\ell g^{-1}\in H$. The truncated triangulation has fundamental group $H/\langle\!\langle gp^\ell g^{-1}\rangle\!\rangle_H$. If these edge returns normally generate $H$, the truncated manifold is simply connected; its boundary links are spheres by duality, and capping gives $S^3$. Thus a lower bound for subgroups satisfying normal generation gives a lower bound for spheres with a proved topological guarantee. [Normal-generation formula](../sphere-subgroup-upper-bound.md) · [Fixed Coxeter torsion-generation formulation](torsion-generated-four-generator-coxeter.md)

Let $F_n$ count all actual free index-$12n$ subgroups, let $R_n$ count those producing spheres, and let $q_n=R_n/F_n$. With $U_n$ the unoriented sphere count, $U_n\le R_n\le24nU_n$. The known ambient growth is $\log F_n=n\log n+O(n)$, giving

$$\log U_n=n\log n+\log q_n+O(n).$$

Consequently a bound $q_n\ge\exp[-n\log n+n f(n)]$ with $f(n)\to\infty$ would already give the requested superexponential lower bound. It also suffices along a subsequence to make $f(n)$ unbounded there. The same calculation can restrict the sphere numerator to one vertex. [Ambient free-subgroup count](../free-subgroups.md)

Conditioning first on being a manifold gives a useful empirical target. The following fractions use the same unrooted, orientation-forgotten, one-vertex convention in numerator and denominator; the denominator includes nonorientable manifolds.

| n | One-vertex manifold classes | Sphere classes | Sphere fraction |
|---:|---:|---:|---:|
| 5 | 3,961 | 1,297 | 32.744% |
| 6 | 43,584 | 13,660 | 31.342% |
| 7 | 538,409 | 169,077 | 31.403% |
| 8 | 7,148,483 | 2,142,197 | 29.967% |
| 9 | 99,450,500 | 28,691,150 | 28.850% |

For the all-vertex manifold pool, Burton proves $M_n=\exp(\Theta(n\log n))$. A lower bound $\Pr(S^3\mid\text{manifold})\ge\exp[-o(n\log n)]$ in that compatible class measure would therefore prove superexponential sphere growth. The finite fractions above motivate studying this conditional abundance; they do not supply its asymptotic lower bound. [All-manifold growth theorem, §3.1 and appendix](https://arxiv.org/pdf/1011.4169)

The accompanying enrichment work proves a write that retains the actual source–target edge and restores the full working link at $a_l$ for a net increase of one tetrahedron. It leaves two physical $bV$ edges. Merging them at zero extra cost splits the source, and an arbitrary-order decoder for the resulting source–target association is still missing. This identifies the relative attachment needed to make many independent choices at bounded cost. [Verified write and reuse audit](../two-address-octahedral-mutation.md#restoring-the-whole-lower-fan-while-retaining-the-written-edge)

The continuing audit also establishes two nested cut spheres using the same station involution: common-inner labels return, and a protected source edge becomes a source–target edge at a cost of two tetrahedra on the initial carrier. The source cuts use different physical copies of their identically named edge. Extending this to older records requires compatible gate order and actual face banks; the first-write calculation alone is not a repeated-write construction. [Same-involution construction and subsequent reuse audit](../two-address-octahedral-mutation.md#two-nested-lifted-seams-with-the-same-station-permutation)

## Completed computation and independent checks

| n | Complete | Pairings completed | Orientable manifolds, all vertices | Spheres, all vertices | One-vertex spheres | Oriented one-vertex spheres | Rooted one-vertex spheres | Seconds in completed pairings |
|---:|:---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | True | 1 | 4 | 2 | 1 | 2 | 12 | 0.000 |
| 2 | True | 2 | 16 | 6 | 3 | 5 | 48 | 0.001 |
| 3 | True | 4 | 76 | 32 | 20 | 39 | 894 | 0.012 |
| 4 | True | 10 | 532 | 198 | 128 | 248 | 9,288 | 0.088 |
| 5 | True | 28 | 4,807 | 1,903 | 1,297 | 2,587 | 140,392 | 1.413 |
| 6 | True | 97 | 52,946 | 19,935 | 13,660 | 27,239 | 1,882,560 | 32.168 |
| 7 | True | 359 | 658,474 | 247,644 | 169,077 | 338,079 | 27,986,964 | 632.827 |

Every row above is complete. The initial n=7 pass stopped after 222 pairings and about 421 seconds; its summary is preserved in `sphere_census_initial_n7.json`. Resuming with a further 240-second allowance completed all 359 pairings, with 632.827 seconds of total completed-pairing work and no unresolved cases. The independent reviewer resummed the checkpoint rows and verified that each pairing appeared exactly once. For future runs, a deterministic enumeration prefix is excluded from total-count fits and fractions; deadlines are checked between pairings, and an interrupted uncommitted pairing is rerun on resumption.

For an unoriented sphere T, the rooted contribution is 24n/|Aut(T)|. Its oriented contribution is one or two depending on orientation-reversing symmetries. The number of coherently oriented labelled tables is R·12ⁿn!/(12n). The ambient rooted denominator is checked both by the logarithm of the weighted gluing series and by the independent recurrence F₁=27, Fₙ₊₁=12(n+1)Fₙ+Σⱼ₌₁ⁿ⁻¹FⱼFₙ₋ⱼ. Ambient class/rooted denominators include all vertex counts, including when the numerator is restricted to one vertex. They represent a joint event, not conditioning on one vertex.

The independent fresh n=5 run reproduced all saved unoriented, oriented and rooted counts in 1.454 seconds. Validation also reconstructs and recognizes all 19 sampled sphere signatures. Both n=10 hit batches were replayed from their seeds, matching every counter and signature. [Independent review](sphere-census-independent-review.md) · [Validation record](../sphere_census_validation.json)

## Random samples

Each trial uniformly shuffles 4n labelled face slots, pairs them, and chooses each of the three coherent orientation-compatible face maps uniformly. On connected oriented classes the induced measure is proportional to 1/|Aut⁺|, equivalently uniform rooted measure. Every accepted manifold is checked with isSphere(). Samples are never fitted as exact unrooted counts.

| n | Draws | Connected | Manifolds | Recognized spheres | Sphere fraction among connected | Exact binomial 95% interval |
|---:|---:|---:|---:|---:|---:|---|
| 8 | 1,000,000 | 967,049 | 51 | 17 | 1.7579254e-05 | [1.0240596e-05, 2.814594e-05] |
| 10 | 1,000,000 | 975,624 | 2 | 2 | 2.0499701e-06 | [2.4826098e-07, 7.4051769e-06] |

Both samples completed the fixed 1,000 batches of 1,000 trials. Intervals are marginal and conditional on the connected sample size. The ten-tetrahedron sample is unusually high: the published one-vertex count bounds the chance of two or more one-vertex sphere hits in a million unconditional trials by 1.122%. The two hits were independently reproduced, but their sparse frequency is unsuitable for a growth estimate. Seeds, counts, signatures, Wilson intervals and exact binomial intervals remain in the sample artifacts.

## Reproduction

The original working interpreter is `/Users/sasha/.venvs/global/bin/python`. The independent fit interpreter is `/tmp/tetra-sphere-fit-venv/bin/python`, containing NumPy 2.4.4 and Matplotlib 3.10.9. The Regina wheel tree is `/tmp/tetra-regina-runtime`, metadata version 7.4.1 and runtime version string 7.4. No global packages were changed. Default Homebrew Python lacks NumPy; use an explicit interpreter.

```sh
export PYTHONPATH=/tmp/tetra-regina-runtime
census_python=/Users/sasha/.venvs/global/bin/python
fit_python=/tmp/tetra-sphere-fit-venv/bin/python
for n in 1 2 3 4 5 6; do "$census_python" sphere_census_compute.py "$n" --seconds 60; done
"$census_python" sphere_census_compute.py 7 --seconds 420
"$census_python" sphere_census_compute.py 7 --seconds 240
"$census_python" amalgam_counts.py 10 > sphere_census_ambient_oriented.txt
"$census_python" sphere_census_sample.py 8 --batches 1000 --seconds 65
"$census_python" sphere_census_sample.py 10 --batches 1000 --seconds 65
"$fit_python" sphere_census_fit.py
"$census_python" sphere_census_validate.py
"$census_python" sphere_census_report.py
```

Run in the repository directory. Census and sample commands resume their saved checkpoints; for a fresh independent run, use a separate directory with no checkpoints. If the runtime paths are unavailable, create an isolated environment with regina==7.4.1, numpy==2.4.4 and matplotlib==3.10.9. The report, plots and tables are regenerated from the saved summaries; a partial census never replaces a published exact total. Original input hashes are retained in `sphere_census_input_sha256.json`.
