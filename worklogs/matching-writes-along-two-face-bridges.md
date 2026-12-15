# Matching station paths by a routed pair of triangle cuts

The following construction writes a matching into ordinary material edges of
a triangulated 3-sphere. A successful route of length `d` costs exactly
`12 + 4d` tetrahedra. It suffices to find a family of permutations with
unbounded entropy per unit of **total route length plus width**. All station
and receipt identifications used in that statement are recoverable from a
fixed palette of vertex marks.

## Stock and two possible active vertices

Use two copies of the width-`n` [two-rail sphere with its station path](two-active-rails-and-a-material-station-path.md).
In each copy, for each station `W`, select one of its two true `UW` edges.
The `KUW` and `zUW` triangle angles on that edge support a positive 0–2
move. Its two new tetrahedra each have vertices `K,z,U,W`. Reserve one as
the station's lookup tetrahedron. The moves preserve the two material paths.

Make a connected sum through the interior of a triangular pillow on a
`zUb₀` face of each copy, aligning those corners. The copies now have
distinct `K₁,K₂`, common `U,z`, and disjoint station paths. The operation
adds two tetrahedra in total to the disjoint stocks: two pillow cells per
side, less the two cells removed for the sum. The resulting stock has
`24n − 2` tetrahedra.

At any virgin station choose either `U` or `z` as the active vertex. Write
`u` for the active choice and `v` for the other. Its private tetrahedron
gives three actual facets `KᵢWu, vWu, Kᵢvu`. They specify a triangle in
the parameter link of `u`, one of whose vertices is the true `uv` edge at
this station. Distinct stations have distinct private tetrahedra. An earlier
write adds cells and switches facet pairings. These operations retain all
the original corners and all four material vertices of every virgin cell.
This is why the next write can change the active pole.

## A write and its cost

Select one virgin station in each bank. In the link of the active vertex,
take their two triangles. When their `uv` link vertices coincide, their union
is a figure eight. Otherwise connect the two link vertices by a simple path
of the form

```
(uv)₀ — (uX₁) — (uv)₁ — ··· — (uX_d) — (uv)_d
```

with earlier receipt centres `X_j`. Each hop uses two genuine triangles
`uvX_j` sharing the indicated true `uX_j`. The two `vX_j` sides may
differ. Use a path disjoint from the two selected triangles except at its
ends. The implementation selects a simple path in the graph of `uv`
directions with distinct intermediate true helper edges. The resulting
connected link graph consists of two circles and their joining arc. It has
three complementary regions in the link sphere.

To carry out the cut, work first in the parameter ball which cones the
link of `u`. For each component of the sphere cut along the graph take its
normalized closed disk `D`, retaining repeated boundary darts separately.
The cone `X*D` has one new interior vertex `u_D`. Subdivide this ball by
coning its boundary from `u_D`. Old tetrahedra over the triangles of `D`
now have tip `u_D`. Each boundary dart gives one additional tetrahedron.
The adjacent normalized regions meet on the cone faces of corresponding
darts; pair those faces as prescribed by the original graph. The
construction fixes the exterior boundary of the parameter ball and therefore
also respects the original identifications on it. It preserves the
3-sphere and every material vertex other than the active tip. In particular,
when two selected triangles share a true outer edge, the two sides of
**each original triangle** are paired across its own new face opposite
`u_D`. Identifying faces solely by the post-cut outer edge can split an
old receipt.

Finally switch the two faces over the direct guard `Kᵢv` in each selected
lens. They join the donor from the interior of that triangular region to the
exterior donor. Each is the two-triangle disk with common edge `Kᵢv` and
distinct opposite tips. Cutting the disk and matching the two copies of
each shore joins those tips and separates the edge. Equivalently in a
neighbourhood of the disk one collapses the interval between the tips,
passing through the middle of the common edge; a regular neighbourhood of
this interval is a ball. The two switches restore a single active material
vertex and leave all receipt and station vertices intact. The checker also
recognizes the sphere after each switch. The cost is two tetrahedra per
edge of the link graph, hence `12 + 4d`.

The new centre `X` is joined to both selected stations. Its other
neighbours on the cut are active or passive tips, bank poles or old receipt
centres. Later writes add edges incident with a new centre only and use the
private cells of virgin stations. Consequently every receipt retains
exactly one neighbour on each station path. Either pole can supply the
next link graph. Its available bridge directions are determined by the
true edges from that pole to earlier receipts.

## What the unmarked count would inherit

Colour the two station sets and the receipt set, and distinguish the first
vertex of each path. Each path is induced on its own set, so its material
edges give the full linear order. Each receipt's two station neighbours
give the matched positions. A triangulation with `N` tetrahedra permits
at most exponentially many such finite-palette colourings, since it has
at most `4N` material vertices. This includes all contributions from
distinguishing the two starts.

For a run of width `n` with hop counts `d_i`, the resulting size is

```
N = 36n − 2 + 4 Σᵢ d_i .
```

If a collection of permutations has logarithmic cardinality `H_n` and
all its members admit runs with `N ≤ M_n`, then some size `N ≤ M_n` has
at least `exp(H_n − O(M_n))/(M_n + 1)` unmarked spheres. In particular
a factorial-size collection with total hop count `o(n log n)` would give
superexponential growth along a subsequence. The [connectivity theorem](routing-every-matching-through-the-two-pole-links.md)
shows that every permutation can be written, even with the active pole specified
independently at each write. A fixed active pole gives at most `n(n−1)` total hops.
The smaller amortized cost needed for counting still needs proof.

The [native verifier](verify_matching_writes_along_two_face_bridges.py)
extracts both paths from the unordered marked vertex sets, decodes all
writes after every step, and tests the exact size and sphere type. With
width 8 and targets `7,3,1,2,5,0,6,4`, alternating the active pole takes
`0,1,2,2,2,3,2,1` hops in one run and gives a 338-tetrahedron sphere. The verifier
also accepts a prescribed permutation and can choose the shorter of the
two available pole routes at a write.
