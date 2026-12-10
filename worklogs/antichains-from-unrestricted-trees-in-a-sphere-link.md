# An arbitrary tree meeting a set of sites suffices to record it exactly

Fix m≥5 cyclic sites in C4*C_m as in the [direct partition construction](unrooted-partition-writes-without-archiving.md). Let A be a nonempty antichain of nonempty subsets of those sites. The sets may intersect and may have different sizes. Graphs with distinct unordered pairs as edges form a special case.

For each S in A, choose any nonempty s-edge tree T embedded in the current link of U that contains at least one direction to every true site in S. Unrequested sites can occur anywhere on T. Requested sites can be internal or repeated there. One or two bare tree slits record S at cost **at most 2s+2|S|**, with no condition on the cyclic order of the selected occurrences.

Slit along T to obtain a new true vertex w and one new U-link direction W pointing to it. The true sites adjacent to w are exactly those whose names occur on T. Every boundary occurrence of T, including every sector copy of an internal vertex, is joined to W by a fan edge. If w already sees exactly S, finish the write. Otherwise take the star at W with one such edge to a chosen occurrence for each distinct name in S. It is an actual embedded tree with |S| edges. Slitting along it produces a second vertex whose true site neighbours are exactly S. Its only non-site tree vertex has true name w.

All later bare slits preserve every adjacency between old nonworking vertices, and add no new one. This follows because every old opposite edge is on the retained star boundary and the only new cells have a fresh receipt, U, and the two endpoints of an existing opposite edge. Each auxiliary receipt therefore retains a superset of its own requested S forever. Each S has at least one exact witness.

Given V, recover the sites and their cycle. Form the distinct nonempty site-neighbour sets of the true vertices outside V and its neighbours. These vertices are U, whose set is the entire rim, and the receipts. Take the inclusion-minimal sets. Every candidate contains an actual member of A, and every member occurs. Since A is an antichain, the resulting family is exactly A. This decoder needs no receipt roles or edge marks. Its only initial choice is V, with at most 4N possibilities. The site cycle is determined up to dihedral order.

This allows trees chosen for cheap access in the full working link without paying to avoid bystanders, and allows reuse of true sites in arbitrarily many different records. Its cost bound concerns the successive actual links after the optional second slits. If, for example, enough cyclically indexed graphs with Θ(m) edges have schedules with total tree size o(m log m), their spheres give a superexponential lower bound. A family and a cost estimate achieving this remain necessary.

## Explicit lower bound from permutations of one generator

For n≥3, use 2n sites in alternating cyclic order a_0,b_0,a_1,b_1,... . For a permutation π on n letters, request the n pairs {a_i,b_{π(i)}}. At each write take a shortest actual working-link path between the two sets of endpoint directions. Write L(π) for the sum of these lengths in the successive actual links of a chosen schedule, including the changes from any second stars. One may minimize over schedules and tie choices. The initial sphere has 8n cells, and the second stars together cost at most 4n. Thus every permutation produces a sphere of size at most 12n+2L(π).

If X permutations admit L(π)≤L and M=12n+2L, then the number of unmarked sphere types with at most M tetrahedra is at least

    X / (16 n M).

There are at most 4M guesses for V. Then there are 2n choices of starting site a_0 and two orientations. The recorded pairs determine one π after those choices. No construction order is guessed. Dividing by a further factor M gives a bound at some exact size ≤M.

The two named generators of F_2 act by r=(0 1 ... n−1) and π. The action is transitive. Forgetting the basepoint gives the conjugacy class of its index-n stabilizer. Two such actions are isomorphic exactly when their second permutations are conjugate by a power of r, since the centralizer of r is its cyclic group. Hence all n! permutations contribute at least (n−1)! subgroup conjugacy classes. The bound above accounts separately for what the unmarked sphere forgets. It suffices to show L=o(n log n) for exp(Ω(n log n)) permutations; sphere recognition is already guaranteed for every input.

The [native verifier](verify_unrestricted_tree_antichain.py) forces a bystander in every first slit and checks overlapping sets of unequal sizes. It reconstructs the antichain from the isomorphism signature of a 110-tetrahedron sphere, using three different working poles and checking that its original index link survives.

## The working pole can change for free

Each primary write can choose a different nonsource true vertex p other than V. Require that the selected tree in lk(p) has no corner pointing to V. The continuing p keeps every old true neighbour: each old link triangle reappears and every old direction has at least one sector copy. Its only new neighbour is the fresh receipt. Together with preservation of old opposite edges this shows that every old–old adjacency survives unchanged, including the source-neighbour set of p if p was itself an exact or auxiliary receipt. The second, selecting star can still be made at p. All old tetrahedra have four distinct true names initially and the bare moves retain this property: a new cell contains p, a fresh vertex, and the two distinct other true names of an old face through p.

Only faces through p corresponding to selected tree edges are opened. With no V on the tree, no new tetrahedron contains V and no gluing through a V corner changes. Thus the V index remains valid even if p was an original neighbour of V. The chosen p must have directions to all requested sites. The initial U is always one option. An earlier receipt is an additional option whenever its saved set contains them. At its birth its link is the folded tree contour coned from a single direction to its former working pole. This gives a two-edge route between any two of its source directions at that moment. Its actual link may change at later writes.

For the permutation bound one may minimize L over choices of eligible poles as well as schedules, taking each distance in the actual link with the V direction forbidden. The cell count and the 16nM fibre bound stay the same.

For an explicit lookup in a second chart, suppose a p-link star has one non-site centre h different from V and distinct true site leaves Q. A slit of that star costs 2|Q| and produces w. In lk(w) the folded copy of the original star still has one h direction with all those spokes; the direction to p is also adjacent to all the leaves. A subquery S⊆Q now costs 2|S| by slitting at w on the h-spokes to S. None of its selected w-h-site faces contains p. Hence the entire p-link, including its one w direction with spokes to all of Q, remains intact. The new receipt at w has exact source set S. In using this as an antichain construction, an auxiliary neighbourhood Q must contain a desired member so it disappears under the minimal-set decoder. The h direction in lk(w) may split on this subquery, so repetition still needs an access analysis.

## Ordinary simplicial triangulations

All tetrahedra in this construction have four distinct true vertices, including after changes of working pole. Therefore no two faces of any one closed simplex are identified, and each closed simplex embeds. The resulting finite cell structure is regular. Its order complex is an ordinary simplicial triangulation of the same sphere. It has exactly 24 tetrahedra per old tetrahedron and at most 15M vertices for a native input of at most M tetrahedra.

Colour each new vertex by the dimension of its old cell. From the coloured simplicial complex, orient its edges by increasing dimension to recover the old face poset and its simplicial attaching data. The absence of self-identifications makes each incidence between comparable cells unique. Thus forgetting these four colours has multiplicity at most 4^(15M). In particular the permutation inequality implies at least

    X / (16 n M · 4^(15M))

ordinary unmarked simplicial sphere types with at most 24M tetrahedra. This accounts explicitly for the conversion when testing a superexponential lower bound.

## Measurements on this permutation source

The [full-link router](route_material_matchings_in_link.py) has a single-pole implementation of the two-slit rule. Run it with --antichain --permutation --policy cheapest --sites 64 128 256 512 --seeds 8 --check. It samples a uniform permutation on half as many letters as sites. Across eight seeds the mean total path lengths at n=32,64,128,256 letters were 110.5, 274, 694.125, 1666. Mean native tetrahedron counts were 544.5, 1214.5, 2778.75, 6179. These are costs computed from the evolving link, with a second star charged only when a bystander occurs. The runs do not establish the required lower-tail estimate.
