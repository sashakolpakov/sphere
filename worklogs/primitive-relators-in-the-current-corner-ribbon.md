# Primitive relators in the current corner ribbon

The [root-broken two-bank chart](planar-primary-cuts-and-the-free-basis-of-the-secondary-rim-pivots.md) supplies the signed images of its darts in a free basis. In the ribbon remaining after earlier cuts, choose a simple cycle given by one nontree edge and the tree path between its endpoints. Freely and cyclically reduce its signed word in the current basis. If some generator occurs exactly once, imposing this word eliminates that generator by substitution, leaving a free group of rank one less. This uses the full word and permits arbitrary occurrences of all the other generators. Every selected cycle is simple in the current disk-and-band graph. Choosing successive curves in the split sectors keeps them disjoint when viewed on the original ribbon. Their traced paths can use parallel lanes in the same old band. [Cut operation](cut_registered_corner_ribbon.py) · [Parallel lane assembly](verify_primitive_ribbon_fillings.py)

The [complement search](verify_primitive_cuts_in_the_rim_complement.py) tries trees rooted at large disks and at sampled other disks, then chooses a short eligible cycle. On success it compiles the actual four-colour matching table and checks the native tetrahedral triangulation for manifold validity, orientability, closedness, connectedness and trivial fundamental group by signed presentation simplification. A failed search would only mean that the sampled trees did not furnish a certificate.

In the one-bank case the orders were exhausted up to independent cyclic shifts of the two banks. Each canonical representative was tested for the single-main-contour condition. All the following eligible input classes gave sphere triangulations.

| Number of matched pairs | Input order classes | Minimum old-band traversals | Maximum old-band traversals |
| ---: | ---: | ---: | ---: |
| 3 | 1 | 20 | 20 |
| 5 | 4 | 25 | 30 |
| 7 | 30 | 31 | 44 |

In a separate three-bank input with bank length five and order seed 22, the 21 primitive cuts use 86 old-band traversals, down from 341 for the nested-pair rule. The resulting native triangulation has 4,664 tetrahedra. These are counts of successful input classes. The table does not count distinct unmarked output spheres or give a uniform asymptotic cost.

### Transport through a new cap disk

One can also work on the current polygon frontier. A cap now supplies real material faces on which new arcs can run. The [adaptive verifier](verify_adaptive_ribbon_cap_voltages.py) builds this chart from each selected simple curve. At turn \(i\) of directed band visits \(x_0,\ldots,x_{\ell-1}\), insert a new dart in each of the two cut sectors and pair it with a dart on the corresponding cap. Order one cap backwards around the visits and the other forwards. If \(p_i\) is the signed word along the prefix ending at \(x_i\), a step from the sector to the cap has voltage \(p_i^{-1}\); its reversal has voltage \(p_i\). This expresses both routes through the cap using access paths from the same initial point. Consecutive prefixes differ by the crossed band, and after imposing the entire curve the last prefix is trivial. The new face boundaries therefore have trivial voltage. At each step the checker tests all these boundaries, every reversal, and the increase of total Euler characteristic by two. The [frontier cost bound](adaptive-compression-cost-on-an-untriangulated-polygon-frontier.md) charges actual crossed bands at each step.

For a doubled order on 15 matched pairs with seed 22, the adaptive verifier eliminates 17 generators using 78 current-band traversals, with a largest single circuit of nine traversals. This checks the signed update on the evolving frontier. The four-colour native checks in the table above instead use a simultaneous collection on the original material surface.
