"""Generate the reviewed sphere census report from reproducible data artifacts."""
import csv, json, pathlib
P = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader(open(P/'sphere_census_counts.csv')))
fits = json.load(open(P/'sphere_census_fits.json'))
local = sorted((json.load(open(p)) for p in P.glob('sphere_census_n*_summary.json')),key=lambda r:r['n'])
samples = sorted((json.load(open(p)) for p in P.glob('sphere_census_sample_n*_summary.json')),key=lambda r:r['n'])
out = []
def w(s=''): out.append(s)
def table(lines): w('\n'.join(lines))
w('# Sphere census growth study — reviewed 2026-12-07')
w('The local headless census is complete through seven tetrahedra: at seven it finds **247,644 spheres**, including **169,077 one-vertex spheres**, after all 359 dual pairings and with no unresolved cases. Published counts extend the exact one-vertex sequence through ten, where the count is **391,515,746**. Independent checks include a fresh five-tetrahedron enumeration without checkpoints, a separate subgroup-count denominator, recognition of every sampled sphere, and replay of the two ten-tetrahedron batches containing hits. The fitted counts are unlabelled, orientation-forgotten combinatorial isomorphism classes of generalized tetrahedral triangulations.')
w('The tenth count provides a held-out comparison. Fitting sizes 2–9, an exponential with a power prefactor predicts it within 0.7%; the tested n log n and n log log n corrections overshoot by about 16% and 28%. These observations leave the asymptotic question open. The useful lower-bound target is to control the sphere fraction within a large subgroup family, or to make the enrichment construction repeatable with recoverable records.')
w('## Sources and recognition audit')
w('The original `sphere_fibres.py::VERIFIED_CENSUS` records recognized one-vertex spheres through n=6. Regina `Triangulation3.isSphere()` supplies the sphere decision. In contrast, `schreier_census.cpp`, `schreier-census.tsv`, `schreier-n9.txt`, `schreier-regina-results.json`, and the link checks in `recognize.py` concern manifolds, including nonspheres. Spherical vertex links and trivial homology are not used as substitutes for sphere recognition.')
w('The exact published one-vertex and all-vertex counts through nine are from [Burton, Table 1, PDF page 6](https://arxiv.org/pdf/1011.4169#page=6). Their one-vertex cumulative total is 31,017,533. [Burton–He, §1.2, PDF page 3](https://arxiv.org/pdf/2303.06321#page=3) gives 422,533,279 one-vertex spheres through ten. Subtracting gives **S₁₀ = 422,533,279 − 31,017,533 = 391,515,746**. The tenth value is published evidence, not a new exhaustive local enumeration. No all-vertex tenth count or tenth manifold denominator is assumed.')
w('The native census enumerates connected, orientable, finite face gluings with no minimality or primeness purge. All completed sphere triples through six agree with the original unoriented, oriented and rooted data. All-vertex manifold totals are orientable-only in local results; the published manifold denominator below includes nonorientable manifolds.')
w('## Exact counts and fits')
t = ['| n | One-vertex spheres Sₙ | log(Sₙ)/n | Successive ratio | Provenance |','|---:|---:|---:|---:|---|']
for r in rows:
    if r['scope'] != 'one': continue
    ratio = f"{float(r['successive_ratio']):.6f}" if r['successive_ratio'] else '—'
    t.append(f"| {r['n']} | {int(r['spheres_unoriented']):,} | {float(r['logS_per_n']):.6f} | {ratio} | {'Local + published' if r['provenance'].startswith('local') else 'Published'} |")
table(t)
w('OLS fits use natural logs and equal weights on exact log counts. The four models for log Sₙ are a+bn, a+bn+c log n, a+bn+c n log n, and a+bn+c n log log n. The comparison begins at n=2 because log log n is undefined at n=1. The all-vertex sequence is fitted separately through nine. Coefficients, residual vectors, condition numbers, deletion of early points and held-out-last errors are saved in `sphere_census_fits.json`. Regression coefficients have no claimed asymptotic confidence interval.')
t = ['| Model for log Sₙ | a (fit 2–10) | b | c | Log RMSE | Prediction of S₁₀ from 2–9 | Relative error |','|---|---:|---:|---:|---:|---:|---:|']
labels = {'linear':'a+bn','logn':'a+bn+c log n','nlogn':'a+bn+c n log n','nloglogn':'a+bn+c n log log n'}
for f in fits:
    if (f['scope'],f['lo'],f['hi']) != ('one',2,10): continue
    b = f['coefficients']
    t.append(f"| {labels[f['model']]} | {b[0]:.6f} | {b[1]:.6f} | {b[2] if len(b)>2 else 0:.6f} | {f['rmse']:.6f} | {f['heldout_last_prediction']:,.0f} | {100*f['heldout_last_relative_prediction_error']:+.3f}% |")
table(t)
w('The prediction column excludes n=10 from training. The coefficients and RMSE use n=2…10. Thus the held-out error is independent of the displayed full-fit residual. For a+bn+c log n, the corresponding count model is exp(a) exp(bn) nᶜ.')
t = ['| Training starts at n | Model | Fit-through-10 c | Log RMSE | Held-out tenth error |','|---:|---|---:|---:|---:|']
for f in fits:
    if f['scope']=='one' and f['hi']==10 and f['lo'] in (2,3,4) and f['model']!='linear':
        t.append(f"| {f['lo']} | {labels[f['model']]} | {f['coefficients'][2]:.6f} | {f['rmse']:.6f} | {100*f['heldout_last_relative_prediction_error']:+.3f}% |")
table(t)
w('The positive fitted n log n coefficient changes substantially when early points are removed. Increasing successive ratios are also compatible with an exponential times a negative power of n. These fits test finite-data descriptions; they establish neither a superexponential lower bound nor an exponential upper bound. [Standalone figure](../sphere_census_growth.png) · [CSV](../sphere_census_counts.csv)')
w('## The combinatorial and group-theoretic counting target')
w(r'For $\Gamma=A_4*_{C_3}S_3$, a connected oriented tetrahedral table with $n$ tetrahedra is a conjugacy class of torsion-free index-$12n$ subgroups. These are equivalently transitive Schreier graphs with their generator labels preserved, up to isomorphism. Choosing a root selects an actual subgroup. The index of its normalizer bounds the number of conjugates by $12n$, so passing from actual subgroups to conjugacy classes loses only a linear factor. Forgetting ambient orientation loses at most another factor two.')
w(r'There is an exact algebraic sphere certificate. Put $p=b^{-1}t$. For each $p$-cycle of length $\ell$ based at the coset $Hg$, take $gp^\ell g^{-1}\in H$. The truncated triangulation has fundamental group $H/\langle\!\langle gp^\ell g^{-1}\rangle\!\rangle_H$. If these edge returns normally generate $H$, the truncated manifold is simply connected; its boundary links are spheres by duality, and capping gives $S^3$. Thus a lower bound for subgroups satisfying normal generation gives a lower bound for spheres with a proved topological guarantee. [Normal-generation formula](../sphere-subgroup-upper-bound.md) · [Fixed Coxeter torsion-generation formulation](torsion-generated-four-generator-coxeter.md)')
w(r'Let $F_n$ count all actual free index-$12n$ subgroups, let $R_n$ count those producing spheres, and let $q_n=R_n/F_n$. With $U_n$ the unoriented sphere count, $U_n\le R_n\le24nU_n$. The known ambient growth is $\log F_n=n\log n+O(n)$, giving')
w(r'$$\log U_n=n\log n+\log q_n+O(n).$$')
w(r'Consequently a bound $q_n\ge\exp[-n\log n+n f(n)]$ with $f(n)\to\infty$ would already give the requested superexponential lower bound. It also suffices along a subsequence to make $f(n)$ unbounded there. The same calculation can restrict the sphere numerator to one vertex. [Ambient free-subgroup count](../free-subgroups.md)')
w('Conditioning first on being a manifold gives a useful empirical target. The following fractions use the same unrooted, orientation-forgotten, one-vertex convention in numerator and denominator; the denominator includes nonorientable manifolds.')
t = ['| n | One-vertex manifold classes | Sphere classes | Sphere fraction |','|---:|---:|---:|---:|']
for r in rows:
    if r['scope']=='one' and 5<=int(r['n'])<=9:
        t.append(f"| {r['n']} | {int(r['manifolds_unoriented_including_nonorientable']):,} | {int(r['spheres_unoriented']):,} | {100*float(r['fraction_among_all_manifolds']):.3f}% |")
table(t)
w(r'For the all-vertex manifold pool, Burton proves $M_n=\exp(\Theta(n\log n))$. A lower bound $\Pr(S^3\mid\text{manifold})\ge\exp[-o(n\log n)]$ in that compatible class measure would therefore prove superexponential sphere growth. The finite fractions above motivate studying this conditional abundance; they do not supply its asymptotic lower bound. [All-manifold growth theorem, §3.1 and appendix](https://arxiv.org/pdf/1011.4169)')
w(r'The accompanying enrichment work proves a write that retains the actual source–target edge and restores the full working link at $a_l$ for a net increase of one tetrahedron. It leaves two physical $bV$ edges. Merging them at zero extra cost splits the source, and an arbitrary-order decoder for the resulting source–target association is still missing. This identifies the relative attachment needed to make many independent choices at bounded cost. [Verified write and reuse audit](../two-address-octahedral-mutation.md#restoring-the-whole-lower-fan-while-retaining-the-written-edge)')
w(r'The continuing audit also establishes two nested cut spheres using the same station involution: common-inner labels return, and a protected source edge becomes a source–target edge at a cost of two tetrahedra on the initial carrier. The source cuts use different physical copies of their identically named edge. Extending this to older records requires compatible gate order and actual face banks; the first-write calculation alone is not a repeated-write construction. [Same-involution construction and subsequent reuse audit](../two-address-octahedral-mutation.md#two-nested-lifted-seams-with-the-same-station-permutation)')
w('## Completed computation and independent checks')
t = ['| n | Complete | Pairings completed | Orientable manifolds, all vertices | Spheres, all vertices | One-vertex spheres | Oriented one-vertex spheres | Rooted one-vertex spheres | Seconds in completed pairings |','|---:|:---:|---:|---:|---:|---:|---:|---:|---:|']
for r in local:
    c=r['counts']
    t.append(f"| {r['n']} | {r['complete']} | {r['pairings_completed']} | {c.get('manifold_all',0):,} | {c.get('sphere_all',0):,} | {c.get('sphere_one',0):,} | {c.get('oriented_one',0):,} | {c.get('rooted_one',0):,} | {r['seconds_completed_pairings']:.3f} |")
table(t)
w('Every row above is complete. The initial n=7 pass stopped after 222 pairings and about 421 seconds; its summary is preserved in `sphere_census_initial_n7.json`. Resuming with a further 240-second allowance completed all 359 pairings, with 632.827 seconds of total completed-pairing work and no unresolved cases. The independent reviewer resummed the checkpoint rows and verified that each pairing appeared exactly once. For future runs, a deterministic enumeration prefix is excluded from total-count fits and fractions; deadlines are checked between pairings, and an interrupted uncommitted pairing is rerun on resumption.')
w('For an unoriented sphere T, the rooted contribution is 24n/|Aut(T)|. Its oriented contribution is one or two depending on orientation-reversing symmetries. The number of coherently oriented labelled tables is R·12ⁿn!/(12n). The ambient rooted denominator is checked both by the logarithm of the weighted gluing series and by the independent recurrence F₁=27, Fₙ₊₁=12(n+1)Fₙ+Σⱼ₌₁ⁿ⁻¹FⱼFₙ₋ⱼ. Ambient class/rooted denominators include all vertex counts, including when the numerator is restricted to one vertex. They represent a joint event, not conditioning on one vertex.')
w('The independent fresh n=5 run reproduced all saved unoriented, oriented and rooted counts in 1.454 seconds. Validation also reconstructs and recognizes all 19 sampled sphere signatures. Both n=10 hit batches were replayed from their seeds, matching every counter and signature. [Independent review](sphere-census-independent-review.md) · [Validation record](../sphere_census_validation.json)')
w('## Random samples')
w('Each trial uniformly shuffles 4n labelled face slots, pairs them, and chooses each of the three coherent orientation-compatible face maps uniformly. On connected oriented classes the induced measure is proportional to 1/|Aut⁺|, equivalently uniform rooted measure. Every accepted manifold is checked with isSphere(). Samples are never fitted as exact unrooted counts.')
t = ['| n | Draws | Connected | Manifolds | Recognized spheres | Sphere fraction among connected | Exact binomial 95% interval |','|---:|---:|---:|---:|---:|---:|---|']
for r in samples:
    c=r['counts']; ci=r.get('sphere_fraction_connected_exact95',r['sphere_fraction_connected_wilson95'])
    t.append(f"| {r['n']} | {c['trials']:,} | {c['connected']:,} | {c.get('manifolds',0)} | {c.get('spheres',0)} | {r['sphere_fraction_connected']:.8g} | [{ci[0]:.8g}, {ci[1]:.8g}] |")
table(t)
w('Both samples completed the fixed 1,000 batches of 1,000 trials. Intervals are marginal and conditional on the connected sample size. The ten-tetrahedron sample is unusually high: the published one-vertex count bounds the chance of two or more one-vertex sphere hits in a million unconditional trials by 1.122%. The two hits were independently reproduced, but their sparse frequency is unsuitable for a growth estimate. Seeds, counts, signatures, Wilson intervals and exact binomial intervals remain in the sample artifacts.')
w('## Reproduction')
w('The original working interpreter is `/Users/sasha/.venvs/global/bin/python`. The independent fit interpreter is `/tmp/tetra-sphere-fit-venv/bin/python`, containing NumPy 2.4.4 and Matplotlib 3.10.9. The Regina wheel tree is `/tmp/tetra-regina-runtime`, metadata version 7.4.1 and runtime version string 7.4. No global packages were changed. Default Homebrew Python lacks NumPy; use an explicit interpreter.')
w('```sh\nexport PYTHONPATH=/tmp/tetra-regina-runtime\ncensus_python=/Users/sasha/.venvs/global/bin/python\nfit_python=/tmp/tetra-sphere-fit-venv/bin/python\nfor n in 1 2 3 4 5 6; do "$census_python" sphere_census_compute.py "$n" --seconds 60; done\n"$census_python" sphere_census_compute.py 7 --seconds 420\n"$census_python" sphere_census_compute.py 7 --seconds 240\n"$census_python" amalgam_counts.py 10 > sphere_census_ambient_oriented.txt\n"$census_python" sphere_census_sample.py 8 --batches 1000 --seconds 65\n"$census_python" sphere_census_sample.py 10 --batches 1000 --seconds 65\n"$fit_python" sphere_census_fit.py\n"$census_python" sphere_census_validate.py\n"$census_python" sphere_census_report.py\n```')
w('Run in the repository directory. Census and sample commands resume their saved checkpoints; for a fresh independent run, use a separate directory with no checkpoints. If the runtime paths are unavailable, create an isolated environment with regina==7.4.1, numpy==2.4.4 and matplotlib==3.10.9. The report, plots and tables are regenerated from the saved summaries; a partial census never replaces a published exact total. Original input hashes are retained in `sphere_census_input_sha256.json`.')
(P/'worklogs/sphere-census-growth-fit.md').write_text('\n\n'.join(out)+'\n')
print('Wrote reviewed report with n=10, independent checks and subgroup lower-bound target.')
