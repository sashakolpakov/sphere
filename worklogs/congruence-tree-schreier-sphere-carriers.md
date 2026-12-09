# Expanding actions on congruence trees and collapsible sphere carriers

Let T be the complete rooted D-ary tree of height h, with n=Dʰ leaves. Let B be a fixed connected simple graph of rank k with a named maximal tree and k oriented, named chords. Over each vertex of B put one copy of T and over each edge put its square cylinder T × [0,1]. Identify one cylinder end by the identity and the other by the desired rooted-tree automorphism for a chord, using identity on all tree edges of B. The common root section is a copy of B. Add its cone with a new apex P. This finite two-dimensional carrier has O_k(n) cells, independently of h and D.

A transported edge between fibre leaves is the free face of the unique square toward its parent. Remove this pair for each such edge over every base edge. Every fibre leaf is now free on its parent edge and can be pruned. Iterate at each height, leaving the cone on B, which collapses to P. If B is chosen as a bouquet of k triangles sharing one vertex with otherwise distinct vertices, the base is simple and all the attaching polygons are embedded. Parallelities or coincidences of the induced leaf permutations present no issue.

## Cost and inverse for the sphere

Fix an order on the D children at each nonterminal fibre node. A source node v and a generator a have a child permutation σₐ,ᵥ when the native children of v and a(v) are put in those orders. Write p_D(σ) for the cost of a relative ordered disk tangle. There is an uncoloured sphere with a recoverable copy of the entire leaf action and with tetrahedron count

    O_k(n + ∑_{a,v} p_D(σₐ,ᵥ)),

where v ranges over internal tree nodes and a over the k generators. An identity port of D sites costs O(D), whose sum is already O_k(n).

Indeed the link at a vertex of the bundle is the complete bipartite graph of its base directions and tree directions. At a root include P as one extra tree direction joined to every base direction. At P itself the link is the fixed graph B. The rectangular transpose realizes these links with O_k(D) tetrahedra and fixed rim lists at both sets of feet. Keep the base directions in a common order in each fibre. A fibre edge has matching lists at its two ends. A transported edge has a base-independent parent slot, if present, and its D child slots are matched by precisely σₐ,ᵥ. Put the relative port into that edge cylinder, reserving a separate straight strand for the parent. Leaf cylinders have just one tree direction. The cone spokes and root-section cap corners have bounded base valence. All chart costs have been counted at their two actual feet. [Rectangular charts and ordered disk ports](product-star-matching-spheres.md#a-single-chart-for-all-rows)

Use a level-monotone braid representative for each cylinder where it is needed for a cancellation, or put an arbitrary completed tangle only in the child subdisk, away from a separate level-monotone parent strand. In the latter case, which permits arbitrary tangle types in the cost p_D, the only strand of this cylinder needed as a free-face belt crossing is its parent strand. All child squares have already been cancelled at that stage. At a root transported edge there is a dedicated straight cap strand instead. The handle cancellations therefore give a four-ball. Fixed base, dimension, leaf and generator roles on its three-dimensional boundary recover the incidences of all handles. Each square runs around the four distinct edges in its specified tree-edge cylinder, which identify it uniquely. Each triangle has the apex and one base edge. Contracting the transported leaf edges of the fixed base spanning tree yields the k individually named permutations up to simultaneous relabelling. Encoding the fixed palette by bounded facet subdivisions retains this inverse in an ordinary uncoloured, unoriented sphere. [Handle cancellations and reconstruction](cube-square-sphere-thickenings.md#boundary-of-a-four-dimensional-handle-construction) · [Facet-colour encoding, Theorem 33](https://arxiv.org/pdf/2509.06275#page=23)

## Uniform expansion with all native digit ports linear

Fix q≥2, put D=q², and at level t use the residues (x,y) modulo qᵗ. Reduction of both residues modulo qᵗ⁻¹ is the parent map. These levels form the rooted D-ary tree. On every level take the four compatible generators

    (x,y) ↦ (x+2y,y),       (x,y) ↦ (x+2y+1,y),
    (x,y) ↦ (x,y+2x),       (x,y) ↦ (x,y+2x+1).

Together with their inverse edges these give the undirected 8-regular Margulis–Gabber–Galil multigraph. For every q and h its second adjacency eigenvalue is at most 5√2, so expansion is uniform on the n=q²ʰ leaves and at each earlier nontrivial level. This is one fixed four-generator action on the whole congruence tower. [Gabber–Galil bound, Theorem 8.2 in Hoory–Linial–Wigderson](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=69)

Write children over a level-t residue as (x+qᵗi,y+qᵗj) with 0≤x,y<qᵗ. For one of the horizontal shears the child action is

    (i,j) ↦ (i+2j+c mod q, j),     c = floor((x+2y+δ)/qᵗ),    δ∈{0,1}.

For each j this is one cyclic shift of the i-list. Group the q-by-q grid by j with one fixed transpose if necessary, rotate each q-site packet and undo the transpose. Each rotation is a stable swap of two consecutive blocks. The cost is O(q²)=O(D) including both end meshes. Vertical shears have the same bound with the two indices exchanged. Thus all four fixed generators together cost O(n), including their carries.

## A fifth generator at every vertex of the tree

Every independent assignment of a permutation of D children at each of I=(n−1)/(D−1) internal vertices specifies a different rooted-tree automorphism τ. The fifth generator given by τ preserves the uniform lower bound on edge expansion. The four fixed named generators already act transitively on the leaves. A simultaneous conjugacy preserving them is determined by the image of one chosen leaf, hence has at most n choices. The named leaf action therefore gives at least (D!)ᴵ/n different unrestricted carriers and at least that many uncoloured spheres at O(n log(D+1)) tetrahedra. The recovered Schreier graph alone, with its five generator names, suffices for this denominator.

For a class that has genuinely subgeneric cost in all these ports, take an integer b dividing D and allow every child permutation to permute each of its D/b consecutive b-site blocks independently. Route those blocks in parallel at O(D(1+log b)) per tree vertex. There are at least

    (b!)^(I D/b) / n

distinct uncoloured spheres at O(n(1+log b)) tetrahedra, all with a recoverable uniformly expanding action from this same congruence tower. If log b tends to infinity and log b=o(log D), the mean price in the D-site child ports is sublogarithmic in D, with logarithmic multiplicity Θ(n log b). Even h=1 gives the one-level action; larger h gives consistent actions at every congruence level with the same size and cost estimates.

More generally the geometric bound is additive over the actual sections of τ, so different nodes can use different allowable permutation libraries. The product of the library sizes divided by n is a lower bound with the sum of their actual disk-port costs. A family with entropy exceeding that geometric cost would give the corresponding stronger sphere bound. The congruence action, its ancestral bookkeeping and its growing-valence vertex links already have linear total cost.

A sparse choice can use all D digit names at each node without routing all of them generically. Prescribe an integer mᵥ between 2 and D, choose any mᵥ positions and choose an arbitrary derangement on them, fixing the other digits. A stable binary partition extracts the occupied positions in their original order at O(D) cost. Insert the mᵥ-site port beside the fixed strands and undo the partition. The whole sphere has size

    O(n + ∑ᵥ mᵥ log(mᵥ+1))

and the count is at least the product of binomial(D,mᵥ) times the derangement number of mᵥ, divided by n. The support and derangement are both identifiable from the resulting section. For uniform m around D/log D this gives exponentially many spheres with size O(n) and genuinely arbitrary locations for the moved children at every vertex. The four expanding generators still use all D directions at each nonterminal vertex.
