# Every matching occurs as a deletion pattern of a sphere Euler tour

For a matching τ of 2n rooted cyclic stations, contract its pairs on the station circle to form its quartic multigraph D. Its edges are the cyclic successor steps, with their endpoints distinguished even for loops. The circle supplies a specified Euler circuit in D. Write μ(τ) for the minimum tetrahedron count of a sphere with an Euler circuit whose restriction to n selected tetrahedra gives τ. Restriction deletes both visits to each unselected tetrahedron and reads the remaining order, with a chosen starting point and direction.

Every τ, including those for which no gluing at size n yields a sphere, has

    μ(τ) ≤ C [n + h log(h+1)],

where h is the minimum genus of an orientable cellular embedding of D. Thus every finite matching occurs as a deletion pattern of a sphere-supported matching. Since the census already has unsupported matchings at n=6, exact sphere support is not hereditary under deleting chords.

## Routing a quartic minor as a prescribed Euler subtrail

Use a cellular embedding of D realizing h. The [surface-map construction](../surface-map-heegaard-embedding-cost.md) gives a sphere of size O(n+h log(h+1)) whose dual contains D as a minor. For loops and parallel edges one can first subdivide each edge by two private vertices, without changing the genus or the order bound. The model of the subdivided graph has separate internal branch sets on each old edge. Combining them along each edge gives distinct corridors joining the branch sets of its ends.

In each disjoint vertex branch set select a host vertex as centre, and route its four incident guest ends to their exits along a tree in its set. There are only four ends, so at most four paths use any one tree edge. The edge corridors outside these sets are disjoint and carry one path each. All of this takes place in a quartic host dual.

Replace each host tetrahedron by a relative triangulated ball. Give each old facet a common fixed triangulation with at least four disjoint triangular ports in its interior. Use a symmetric subdivision so the old affine gluing takes ports to ports, and assign the used slots consistently on the two ends of each paired facet. A local type specifies which incoming ports connect in pairs. At a centre it also specifies four routes to the four faces of a single new marked tetrahedron. Multiple provisional routes on an old edge receive distinct ports. A path starting at its exit vertex uses its outgoing port directly. The list of possible local types is finite.

These relative ball types exist. Finitely many paired boundary ports can be joined by disjoint polygonal arcs in a ball, by general position in dimension three. For a centre, begin with a small tetrahedron and stack successive simplices on each of its four faces until each finger has a private terminal triangle with three private vertices. Join those terminal triangles to the prescribed outer boundary ports in the surrounding collar by disjoint arcs. Thicken the arcs to disjoint triangular prisms, triangulated with a dual path between their end triangles. Triangulate the remaining compact PL manifold relative to the prescribed boundary, inserting a boundary collar where needed. The chosen paths use distinct tetrahedra except at the designated centre. The outer boundary and its facet ports are preserved. The finitely many local types have one absolute maximum size.

Run the specified Euler circuit on the resulting subdivision of D in the refined dual. It is a closed trail using all four half-edges at each marked tetrahedron. In the unused graph every degree is even. Every nontrivial unused connected component meets the trail at an unmarked vertex because the full dual is connected and all marked half-edges have been used. Insert an Euler circuit of each component at one such vertex. The result is an Euler circuit of the entire dual. Its visits to marked tetrahedra have exactly the initial order. Choosing the first marked visit fixes the origin.

## What this allows in a lower-bound construction

Let B_n(L) count numbered 2n-station matchings with μ≤L. For a sphere with M tetrahedra there are at most 4M·3^M rooted directed Euler traversals and at most 2^M choices of a subset of tetrahedra. The root of a restricted word can be encoded by starting the host traversal at that visit. Consequently

    B_n(L) ≤ sum_(M≤L) 4M 6^M S_M.

A family with log B_n(L)/L unbounded proves superexponential sphere growth. The host may contain extra tetrahedra and the matching by itself may have no sphere realization. Conversely the [exact Euler counting identity](euler-tour-sphere-probability-and-automorphism-weights.md) recovers S_n up to an exponential factor from B_n(n). The universal O(n log(n+1)) ambient cost matches the logarithm of the full number of matchings. Realizing a factorial subfamily at o(n log n) would cross the threshold. A finite list of forbidden deletion patterns cannot distinguish sphere-supported matchings from the rest.

There is a quantitative lower obstruction on μ for a typical matching. For any fixed a≥1 the repo's [rational-homology-sphere coefficient](first-class-occurrences-in-the-patch-seed-bound.md) and the displayed subset count give

    limsup log B_n(floor(a n))/(n log n) ≤ min(1,10a/33).

For M≤a n each sphere count is at most exp((10/33+o(1)) a n log n), uniformly after absorbing finitely many small M, and the markings add O(n) to the logarithm. There are (2n−1)!! matchings in total. For every fixed a<33/10, the probability that a uniform matching occurs even as a pattern in a sphere through a n tetrahedra is at most exp(−(1−10a/33−o(1)) n log n). This uses the existing coefficient and leaves larger linear overheads open.

## One expanding sphere can carry all the patterns at the logarithmic cost

For each n there is a single sphere triangulation with O(n log(n+1)) tetrahedra whose Euler tours, allowing the tour and the selected chambers to vary, contain all (2n−1)!! rooted matchings. One may require its dual to have uniform edge expansion. This strengthens the individual-host statement in a different direction. It builds on the repo's [common host for cubic graphs with a specified perfect matching](../matching-minors-of-sphere-graphs.md).

Choose an expanding simplicial sphere dual with size within constant factors of K n log(n+1) for a sufficiently large constant K. The expanding sphere construction supplies bounded successive size ratios. For bounded degree and fixed expansion, the expander minor theorem makes this one graph minor-universal for graphs with O(n) edges and vertices, including all the needed privately subdivided quartic guests. [Adiprasito, Lackenby, Souto and Yashfe](https://arxiv.org/abs/2509.06275) · [Bounded-ratio seed deduction](../conformal-volume-sphere-covers.md#the-sphere-problem-at-linear-conformal-volume) · [Chuzhoy and Nimavat](https://arxiv.org/abs/1901.09349)

Use a single local ball replacement for every routing type. In constructing the finite list above keep the same triangulated outer sphere and the same central tetrahedron in every template. Even a template without an active centre can reserve this tetrahedron and route all its arcs around it. Place the finite PL triangulations in one fixed ball and take a common subdivision relative to the outer sphere and the central tetrahedron. It has absolute constant size. A route in an old template lifts through the new tetrahedra in each old tetrahedron by connectedness of its dual inside that tetrahedron. Choose one crossing subface at each previously used face. Distinct routes use disjoint old tetrahedra, except for an active central tetrahedron, which has been retained exactly. Hence the lifts still form the required subdivision. The fixed outer chart allows the same rule in every host tetrahedron, independently of the guest. The refined dual replaces each host vertex by a bounded connected cluster retaining the old adjacencies, hence is still an expander. The Euler extension proof now applies separately to all guests inside this one mesh.

This order of growth is optimal for one unlabelled host. A sphere of size M has at most 4M·3^M rooted traversals, each yielding at most binom(M,n) rooted patterns when the traversal begins at the distinguished selected visit. Universality requires

    (2n−1)!! ≤ 4M·3^M binom(M,n).

If M=O(n log n), the binomial factor has logarithm at most n log(e M/n)=O(n log log n). Therefore M ≥ (1/log 3−o(1)) n log n. A smaller universal host is impossible even if the original sphere count is superexponential. A family of different hosts can share the patterns among them. The [matching-level reverse inequality](euler-support-recursions-and-the-smoothing-threshold.md) quantifies that distinction.
