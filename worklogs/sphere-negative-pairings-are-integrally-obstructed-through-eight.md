# Sphere-negative pairings are integrally obstructed through eight

For every quartic facet pairing on at most eight tetrahedra, the following two existence tests agree:

* some closed orientable gluing is S³;
* some closed orientable gluing is an integral homology sphere.

This is an exhaustive finite-census statement. It does **not** say that every integral homology sphere gluing at these sizes is S³. In particular, it concerns the existence of at least one successful gluing on a fixed pairing, not the topology of each gluing individually. No pairing-level obstruction requiring more than integral first homology occurs through eight tetrahedra.

At sizes at most five every pairing already supports a sphere. At sizes six, seven and eight there are respectively 2, 2 and 19 sphere-negative pairings. We independently replayed all their closed orientable gluings, with no purge and no early exit: 58, 331 and 10,499 callbacks respectively, a total of 10,888. None has integral H₁ equal to zero. This independently confirms every sphere exclusion by an abelian obstruction. The script was prepared to run `isSphere()` on every integral-H₁-zero candidate; there were none, so that conditional branch made zero calls.

The mod-2 test is strictly weaker. Let q_N^Z and q_N^F2 be the probabilities that a uniform rooted Euler matching admits respectively an integral or mod-2 homology sphere gluing. The exact probabilities are:

| N | All rooted matchings | Sphere/integral-supported matchings | Mod-2-supported matchings | q_N^Z = q_N^sphere | q_N^F2 |
|---:|---:|---:|---:|---:|---:|
| 6 | 10,395 | 10,310 | 10,392 | 2062/2079 | 3464/3465 |
| 7 | 135,135 | 135,093 | 135,093 | 6433/6435 | 6433/6435 |
| 8 | 2,027,025 | 2,020,817 | 2,026,353 | 2020817/2027025 | 96493/96525 |

Both homological support probabilities are one through N=5. At N=6, pairing 95 contributes the extra 82 mod-2-supported matchings. At N=8 the six extra pairings below contribute 5,536 matching records. All remaining sphere-negative pairings fail even the mod-2 test.

| N | Original pairing index | Matching mass | Closed orientable gluings | Mod-2 homology sphere gluings | First witness H₁ |
|---:|---:|---:|---:|---:|---|
| 6 | 95 | 82 | 44 | 9 | Z/3 |
| 8 | 1477 | 656 | 381 | 69 | Z/3 |
| 8 | 1501 | 656 | 321 | 64 | Z/3 |
| 8 | 1536 | 504 | 254 | 53 | Z/3 |
| 8 | 1551 | 2,272 | 775 | 136 | (Z/3)² |
| 8 | 1624 | 1,360 | 167 | 27 | Z/3 |
| 8 | 1634 | 88 | 15 | 1 | Z/3 |

These are matching-weighted probabilities, not uniform probabilities on unrooted quartic graphs and not probabilities of success for a uniformly chosen gluing. The matching weight of a canonical pairing F is 4N e(F)/|Aut(F)|, as in the [exact Euler ensemble](euler-tour-sphere-probability-and-automorphism-weights.md).

## Exhaustiveness and reproducibility

The [replay script](classify_sphere_negative_homology.py) uses Regina 7.4, the same canonical facet-pairing order as the completed sources. It independently enumerates every pairing at N=6,7,8 and matches its physical face mates and automorphism count to the saved metadata. For N=6,7 it reads the completed full-census checkpoints and compares against the [previous exact facet records](exact-euler-sphere-probabilities-n1-7.json). For N=8 it verifies all 1,635 terminal records in the [support checkpoint](euler-matching-support-n8-checkpoints.jsonl), their unique indices, graph hashes, flags, normal-return status and complete summary counts. Only its 19 exhausted pairings are replayed.

Each replay uses `GluingPermSearcher3.findAllPerms` with orientable-only and finite-only enabled, empty purge flags, and a callback that returns normally for every gluing. Every callback is checked to be connected, valid, closed, orientable and non-ideal. Its final count must equal the original exhaustive negative's callback count; for N=6,7 this is the original `manifold_all` count. Each negative matching weight is also recomputed by the independent rollback union-find transition counter.

For a closed connected orientable three-manifold, H₁=0 is exactly the integral homology sphere condition by Poincaré duality. For mod-2 homology, we require free rank zero and every integral invariant factor odd. The script independently checks this against Regina's `torsionRank(2)`. All homology invariant-factor histograms are retained. Saved positive mod-2 witness signatures are reconstructed, their homology recomputed, and their canonical pairing checked against the corresponding negative record.

The complete [summary JSON](sphere-negative-homology-n6-8-summary.json) contains source hashes and exact support ratios. The [per-pairing CSV](sphere-negative-homology-n6-8-pairings.csv) contains all 23 negatives, not just the seven with mod-2 witnesses. The [replay checkpoint](sphere-negative-homology-n6-8-checkpoints.jsonl) additionally retains every homology histogram and witness signature. Run the script without options to resume any missing replay, or with `--summarize-only` to validate the completed records without gluing enumeration.

The conclusion is finite and existential: the first pairing that admits an integral homology sphere but no sphere, if one occurs, must have at least nine tetrahedra. Nothing here extends the equality of support tests to arbitrary size.
