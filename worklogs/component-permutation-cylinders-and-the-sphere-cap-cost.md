# Component-permutation cylinders retain factorial entropy in a handlebody

Permuting disconnected pieces really does amortize geometric work. With two independent transports it retains factorially many unlabelled records at linear size. The unresolved cost is the sphere cap, not the names of the sheets. The following construction isolates that cost and relates it to the existing registered-tangle problem.

## A linear, factorial family before capping

Fix one triangulated oriented genus-two handlebody B, described as a vertex ball with four disjoint disk ports and two product tubes. Name and orient its two tubes a,b. For m sheets put

    a=(1 2 ... m),     b in S_m.

Take the actual covering of this fixed ball-and-tube decomposition. It consists of m copies of the vertex ball and 2m fixed tube blocks. Its triangulation has O(m) tetrahedra, with an absolute constant. The core Gamma_b has m vertices and one outgoing and incoming edge of each of the two roles at every vertex. Parallel edges and loops use different physical ports. It is connected because a is a full cycle.

The covering handlebody has genus

    2m - m + 1 = m+1.

This is a genuine three-dimensional manifold construction. No routing of the 2m tubes inside a pre-existing ball is assumed: they are the prescribed handle attachments themselves.

Two such named, oriented covers are isomorphic exactly when their permutation pairs are simultaneously conjugate. Since a is fixed, the remaining relabelling group is its cyclic centralizer of order m. There are consequently at least m!/m different cover classes. Their finite-coloured core graphs also distinguish these classes. Forgetting the finite colours only costs exponentially many possible decorations at this size. Thus the factorial supply survives the sheet gauge; adding separate names to all m sheets is unnecessary.

Doubling these handlebodies costs O(m), but yields the connected sum of m+1 copies of S2 x S1. This operation supplies no sphere cap.

## Exact comparison with the registered permutation-tangle cost

Let t(b) be the least size of a triangulated three-ball containing m disjoint proper arcs from an ordered input bank to an ordered output bank with permutation b. The end banks, their orders, roots and the arc roles are material finite-coloured subcomplex data; arbitrary strand knotting is allowed. All their cells count toward t(b).

Let s(b) be the least size of a triangulated S3 containing a material copy of Gamma_b, possibly subdivided, with the two edge roles and orientations and one root vertex. Subdivision vertices have a separate finite role. Then absolute constants give

    t(b) <= C s(b),
    s(b) <= C (t(b)+m).

For the first inequality, remove the closing a-edge from the selected core, leaving the rooted Hamiltonian a-path P. Take an actual small regular neighbourhood N(P). It is a ball; its complement in S3 is also a ball. A bounded derived refinement of the host gives N(P), its frontier and the complement O(s(b)) cells. Clip each b-edge at its two ends. The remaining b-edges are disjoint proper arcs in the complement, with one positive and one negative foot at each station of P.

The two foot lists have linear registered end charts. In the boundary of a regular neighbourhood of a path, use two longitudinal rails and a private station patch at each vertex. At a station there are only two selected b-feet. Move them to their respective rails by a fixed local two-foot patch, retaining their signs. Along an edge of P use the two corresponding product strips. The station and edge patches form two disjoint ordered banks, with station order given by P. If the host already subdivides the path or its stars, the same relative patches cost their actual total frontier size, which is O(s(b)). The unused closing a-edge is simply omitted from the selected record. This constructs the required tangle with its actual ordered end charts, regardless of knotting of the original graph.

For the converse, attach a second ball along the boundary of the tangle ball. In that second ball draw the ordered station path, with a short input and output stub at each station, and join the two banks in their common station order. This is the fixed ladder wiring, not the permutation b. It has a planar O(m)-cell chart, with only a fixed local port rearrangement at each station. Close the station path through an unused rim gap to obtain the a-cycle. Together with the original tangle strands this gives Gamma_b in the double sphere. Relative empty disk collars reconcile the supplied end meshes at their total size. The total cost is O(t(b)+m).

The inequalities concern the marked core, which already suffices for the inverse. They do not assert that every arbitrary host preserves a chosen extra framing or every boundary face of the covering handlebody for free. Any sphere completion retaining that whole handlebody certainly retains the core and therefore satisfies the first inequality.

Consequently the following is a sufficient positive target. For arbitrarily large m, find a set B_m of exp(c m log m) permutations with

    t(b) <= m a(m),     a(m)=o(log m).

Then the above sphere construction and finite-marking inverse give superexponential sphere growth. Conversely, a sublogarithmic cap of this particular factorial family already supplies such cheap registered tangles. Absorbing b into the unlabelled sheet permutation has not paid this cap cost.

## Why one monodromy and one late marker do not give this source

A mapping torus of m identical disconnected disks, with monodromy only permuting the disks, consists of one solid torus for each permutation cycle. If the slice decomposition is retained, its unlabelled combinatorial datum is the multiset of cycle lengths, an integer partition of m. If that decomposition is also forgotten, even the individual lengths need not remain. Thus a single unregistered transport has no factorial supply. The second monodromy above is essential.

Adding one rigid root marker after a connected object has been constructed can remove its remaining automorphisms cheaply, as in [the logarithmic rigidification construction](asymmetric-sphere-rigidification-at-logarithmic-cost.md). It cannot restore a correspondence already forgotten when the disconnected pieces were identified. In the two-monodromy construction the correspondence is already present, and the remaining obstruction is geometric, not a need for m separate labels.

## Simultaneous symmetry is different from separate extensions

Each permutation of a collection of disk ports can extend to some homeomorphism of a three-ball. This does not give a faithful finite S_m action on the same small connected port object. For a connected N-tetrahedron triangulated manifold, an automorphism is determined by the image of one ordered tetrahedron, so its combinatorial automorphism group has order at most 24N.

Even if the maps need not preserve a common triangulation, a faithful finite orientation-preserving action on a genus-h handlebody, h>1, has order at most 12(h-1); allowing orientation reversal gives 24(h-1). In particular a faithful S_m action requires h-1 >= m!/24. This bound concerns a simultaneous finite action and does not bound the many individual extending homeomorphisms. [Zimmermann, Tetrahedral Coxeter groups, large group-actions on 3-manifolds and equivariant Heegaard splittings](https://arxiv.org/abs/2003.00730).

Disconnected components evade that finite-action restriction. The linear covering-handlebody construction exploits exactly this freedom. Turning their two independent transports into a small sphere while retaining their common station correspondence is the precise remaining task.

The finite-action bound is not an obstruction to an arbitrarily expensive fixed setup B_g amortized over an arbitrarily long input. Such a setup may contain a factorial-size symmetry group. What it does not supply is a relative chart for many independent uses with cost o(log g) per recorded symbol. Copying the setup once per use does not amortize it; sharing it requires material routes to its different ports. The existing [Young-coset selector reduction](independent-catalogue-addresses-and-young-coset-selectors.md) formulates that registration obligation without imposing an unnecessary stable order inside equal-value packets.

One natural shared mapping-cylinder architecture has a rigorous narrower restriction. Let C_g be a fixed finite two-dimensional core, and attach genuinely charted mapping cylinders whose free ends are not subsequently identified. Suppose their actual simplicial product collapses take the union back to C_g, and retain the word only in this discrete thickening-chart record. The [relative-collapse theorem](relative-collapse-entropy-for-three-dimensional-spines.md) bounds size-L outputs by exp(aL)(L+1)^(b|C_g|), with absolute a,b. Recovering exp(c M log g) words forces asymptotic cost per request at least (c/a)log g, even for arbitrarily large fixed setup. This assumes the actual collapse, not merely a homotopy equivalence. Identifying free ends into word-dependent monodromy can invalidate the collapse and remains a possible escape; its new cap is precisely what the covering-handlebody example exposes.

## Independent review

Routing independently checked the core/tangle comparison. The two rail frames are chosen successively along the open Hamiltonian path, so no cyclic framing obstruction occurs. The bounded station patches match both signed feet, including the two physical feet of a loop. Omitting the closing a-edge is essential to that argument. The converse retains the actual paired station stubs. This review makes no whole-handlebody framing assertion.
