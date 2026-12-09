# Exact sphere probability for a uniformly matched Euler tour

Take 2N stations on an oriented circle with fixed origin. Choose a uniform perfect matching τ. Contract its pairs to make the quartic graph D, retaining loops and all incidence flags. At the tetrahedron corresponding to {i,j} with i<j, name its four facets by incoming at i, outgoing at i, incoming at j, outgoing at j, in that order. The outgoing facet at station i pairs with the incoming facet at i+1 cyclically. This fixes the entire dual pairing.

In these local frames choose coherently orientable face maps uniformly. Choose a sign for each tetrahedron, fix the sign at the tetrahedron through station 1, and at each of the 2N face pairs choose one of the three affine bijections reversing the induced oriented face orientations. Opposite signs on all tetrahedra give the same face choices. Connectivity of D implies that a compatible sign vector is unique up to that common flip. This holds for loops and repeated dual edges. Thus the size of the ensemble is exactly

    Ω_N = (2N−1)!! 2^(N−1) 3^(2N).

Let e(D) count choices of one of the three unoriented transitions on four distinct incident half-edges at each vertex for which the circuit partition has one circuit. For each unlabelled geometric face table T let Aut(T) include orientation reversals. If p_N is the probability of S³ in this uniform ensemble, then

    Ω_N p_N = Σ_{[T] an N-tetrahedron sphere} 4N e(D_T)/|Aut(T)|.

A selected transition system with one circuit gives 2N possible first edges and two traversal directions for them, distinguishing the ends of a loop. Its traversal specifies both a matching and the canonical frames above. Conversely any ensemble record gives a table with that rooted directed traversal. An automorphism preserving the traversal fixes every incidence flag of the dual graph. This fixes all four facets of each tetrahedron, hence every corresponding affine map is the identity. The action on chosen traversals is free. Orbit–stabilizer gives the weight table by table.

Every connected quartic multigraph has an Euler circuit. At any vertex of a single circuit two of its three transitions keep it a single circuit. Choose either and move to the next vertex in a fixed order. The recorded transitions distinguish the leaves, so 2^N≤e(D)≤3^N. Also |Aut(T)|≤24N by propagation from one framed tetrahedron. Consequently

    (2^N/6) S_N ≤ Ω_N p_N ≤ 4N 3^N S_N.

Stirling's formula gives log Ω_N = N log N + O(N). In particular

    (log S_N)/N = log N + (log p_N)/N + O(1)

with bounded error uniform in N. A superexponential sphere count is equivalent to unbounded N p_N^(1/N). A uniform bound on that quantity proves an exponential upper bound. For the lower direction it suffices to prove p_N ≥ (a_N/N)^N along a sequence with a_N tending to infinity.

There is a version that tests just the random matching. Write q_N for the probability that at least one assignment of compatible face maps makes a sphere. Then p_N≤q_N≤2^(N−1)3^(2N)p_N since every fixed matching has the same number of affine completions. The same threshold holds for q_N. A face-map search for one fixed matching is over an exponential set, and the superexponential freedom resides in changing the underlying matchings.

The event can be tested by the group of the truncated three-manifold. With the chosen coherent orientations the dual graph has free fundamental group of rank N+1, and adding its edge meridian disks gives the truncated fundamental group. Normal generation kills that group. Vanishing first homology then forces spherical boundary links by duality, and capping gives S³ by Poincaré. Conversely a sphere with vertex balls removed is simply connected. [Native subgroup criterion](../sphere-subgroup-upper-bound.md) Regina recognition supplies a direct topological test as well.

An asymptotic upper estimate for the matching event follows from the repo's [10/33 coefficient for rational homology spheres](first-class-occurrences-in-the-patch-seed-bound.md). In its proved limsup form it implies

    limsup log(q_N)/(N log N) ≤ −23/33,

and the same for p_N. Thus even the probability that some coherent gluing works tends to zero faster than any fixed exponential in N. This upper estimate allows both outcomes for N q_N^(1/N). The 10/33 theorem's error is o(N log N), which matters near the exponential threshold. [Direct enumeration and automorphism audit through three tetrahedra](verify_exact_euler_sphere_probability.py) · [Exact records](exact-euler-sphere-probability-n123.json)

## Exact reweighting of the completed census through seven tetrahedra

For a canonical quartic facet pairing F the number of rooted station matchings it represents is 4N e(F)/|Aut(F)|. If the existing checkpoint stores R_F rooted sphere flags, it contributes exactly e(F) R_F/6 successful face-map records. This uses R_F = sum_T 24N/|Aut(T)| over sphere tables on F. Summing the matching weights on pairings with a sphere gives the numerator of q_N. The sum over all pairings is (2N−1)!! at each of the seven sizes, and the full direct enumeration through N=3 agrees table by table. [Reweighting script](euler_sphere_probabilities_from_checkpoints.py) · [Exact counts and checkpoint hashes](exact-euler-sphere-probabilities-n1-7.csv)

The [size-by-size census](exact-euler-sphere-probabilities-through-seven.md) records both probabilities, their denominators and the unsupported pairings.

At seven tetrahedra 357 of the 359 unrooted dual pairings support spheres. The two failures have orientable closed manifold completions, so testing manifold existence alone would misclassify both. With the rooted Euler weighting, 99.969% of matchings admit a sphere while 0.005636% of uniformly oriented face-map records give one. The rigorous asymptotic upper bound above forces q_N to go to zero. These finite values do not estimate its eventual decay rate.

At N=8 the independent support search has finished. Of 1,635 canonical dual pairings, 1,616 admit at least one verified sphere and 19 have none. The latter represent 6,208 rooted matchings. Thus q_8=2,020,817/2,027,025=0.9969373836040503. The search stops at the first sphere on each successful pairing and exhausts every negative pairing. It computes q_8; measuring p_8 would also require multiplicities of all successful completions. A second program recomputed the 1,635 graph weights with an independent Euler-transition algorithm and recognized all 1,616 saved witnesses. [Exact support summary](euler-matching-support-n8-summary.json) · [Independent audit](euler-matching-support-n8-independent-audit.json)

## What integral homology detects through eight

The existence of a sphere gluing and the existence of an integral homology sphere gluing define exactly the same set of Euler matchings through N=8. Every sphere supplies the forward inclusion. For the converse at these finite sizes, the separate replay exhausted all 10,888 closed orientable gluings on the 23 sphere-negative canonical pairings at sizes six, seven and eight. Each had nonzero integral first homology. At the five smaller sizes every matching already admitted a sphere. This is a statement about existence on the same dual pairing; the face maps producing an integral homology sphere may be different from those producing S³.

The mod-two test accepts an additional six canonical pairings at size eight. They have total matching mass 5,536, giving q_8 over F₂ equal to 2,026,353/2,027,025. A general transfer from integral homology sphere support to sphere support would require a new theorem. [Replay code](classify_sphere_negative_homology.py) · [Complete negative-pairing records](sphere-negative-homology-n6-8-checkpoints.jsonl)

The same rooted-tour identity applies to integral homology spheres by changing the event. A uniform exp(O(N)) upper bound on q_N^Z/q_N would therefore make the exponential-versus-superexponential alternatives identical for the two topological classes. The factor is exactly one at the computed sizes. This comparison requires existence on dual pairings, a weaker demand than recognizing a particular manifold as a sphere from its homology.
