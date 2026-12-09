# Primitive cyclic promotion of registered sphere chains

There is an explicit transfer from ordered chains of suitable two-port sphere
blocks to primitive contracted spheres. The size doubles, up to a fixed
additive term and the chambers already removed by vertex sums. The ordered
chain survives with only polynomial ambiguity in the uncoloured output.
This supplies a primitive realization of the chain data; it does not by itself
make a fixed block stock superexponential.

Here a primitive block is a simple contracted coloured `S^3` whose only
four-edge cuts isolate a chamber. A two-port block has distinct designated
chambers `x,y` sharing the same three **physical** edges

```
12, 23, 30.
```

The ports may be adjacent. A diagonal is transmitted through the block if
the corresponding `02`, respectively `13`, edge of `x` equals that of `y`.
The chain includes one fixed block that does not transmit `02` and one that
does not transmit `13`.

## An all-degree source of literal ports and end disks

Let `B_d` be the `20d`-tetrahedron primitive sphere of
[the cyclic seed theorem](primitive-cyclic-unknot-lifts-and-the-four-cut-test.md),
for `d>=2`. Use its black chamber `(0,0)` and white chamber `(0,0)` as `x,y`.
They are adjacent in colour zero. They share exactly the primal edges

```
02, 12, 13, 23,
```

and have distinct `01` and `03` edges. This holds in every degree. On the
twenty-chamber base the relevant dual-circuit information is:

| Dual palette | Primal edge | Relation between black 0 and white 0 |
|---|---|---|
| 01 | 23 | same circuit, zero transport; cycle voltage generates `Z` |
| 02 | 13 | same circuit, zero transport; cycle voltage zero |
| 03 | 12 | same circuit, zero transport; cycle voltage zero |
| 12 | 03 | different base circuits |
| 13 | 02 | same circuit, zero transport; cycle voltage zero |
| 23 | 01 | different base circuits |

Relabel the path `0--2--1--3` as `1--2--3--0`. This gives the required common
path and transmits `02` but not `13`. Relabel the reversed path instead to
transmit `13` but not `02`. Two copies of `B_2` in these two orientations are
the fixed diagonal breakers. Explicit maps from old to new vertex colours are
`(1,3,2,0)` and `(0,2,3,1)`.

The same witness provides an end gadget. The distinct `023` facets of `x,y`
share the physical two-edge path `0--2--3`. Their remaining `03` edges differ.
Thus the union of the two facets is an embedded disk bounded by those two
`03` edges. It has one interior vertex, of colour 2; its link is a two-edge
circle. Distinct vertex colours, distinct face interiors, and the distinct
boundary edges ensure this is a disk in the actual manifold, not merely its
parameter complex.

Remove the open chamber `x`. The remaining space is a ball. The `03` edge of
`y` has its open edge inside this ball: it is different from the cap's `03`
edge, and hence cannot lie on the tetrahedral cap boundary. The two-face disk
lies in the closed ball. Push its interior inward near its contacts with the
cap boundary, fixing its two boundary arcs. This is the elementary relative
collar push of an embedded disk contained in a ball; it also removes the
disk's interior contact at vertex 2. The resulting bridge disk has interior
in the open ball and avoids all other cap edges. Consequently the interior
`03` arc is boundary-parallel to the cap's `03` edge.

Relabel this construction to give a left end arc of colour pair `01` and a
right end arc of pair `23`. For example, the old-to-new maps
`(0,2,3,1)` and `(2,0,1,3)` do this. Both end gadgets can be fixed copies of
`B_2`; no unverified four-cuts are introduced inside them.

## Vertex sums, including adjacent ports

Join the punctured blocks successively by ordinary colour-preserving
tetrahedral vertex sums. At a step delete the selected chamber from each of
two disjoint spheres, then match their four cap faces. This is a sphere
connected sum, retains exactly four true vertices, and removes two chambers.

If the entry and exit chambers of an intermediate block are adjacent, their
closed tetrahedra meet in a face. This causes no illegal simultaneous-ball
operation: the sums are sequential. After the entry sum the exit chamber is
still an embedded tetrahedron and can be removed next. In the final graph
two consecutive seam cuts can share an edge. They need not be represented
by disjoint native facet spheres. The argument below uses their actual
nested chamber shores and treats such shared edges explicitly.

For any fixed primal colour pair, identifications across seams join the one
cap edge on one side to the one cap edge on the other side. Their incidence
graph follows the linear chain of blocks. Thus an edge propagates from one
end to the other precisely when every intermediate block transmits it.
There is no alternate path outside the chain identifying two different
edges within a block. The three designated path edges propagate, while the
two fixed breakers prevent either diagonal from propagating end-to-end.

## There are no unaccounted four-cuts

The following graph lemma handles the registration at nearby seams. Let a
four-edge-connected four-regular graph be vertex-summed to a primitive simple
block. Consider a cut that partially meets both vertex-deleted inputs. In
the first input let `k` count edges between its two nonempty remaining
parts, and let `a` count deleted-port edges into one part. Four-edge
connectivity gives `k+a>=4` and `k+4-a>=4`, hence `k>=2`.

In the primitive simple input the same argument gives `k>=3`. Otherwise
`k=2,a=2` and both corresponding original shores have boundary four.
Primitivity forces either remaining part to be a singleton, but simplicity
allows only one edge from that singleton to the deleted port, contradicting
`a=2`. The prospective assembled cut therefore has at least five edges,
and hence at least six by even degree.

A cut of size at most four must consequently contain all or none of one
vertex-deleted input. It is an inherited cut, the new seam, or a singleton
cut. This also proves four-edge connectivity of the sum. Inducting along
the chain shows that its nontrivial four-cuts are **exactly the seams**.
Their shores are strictly nested; every block retains at least two chambers.
Every seam is a rainbow cut, so its actual facets form an embedded sphere
and its shores are balls.

## The four-edge unknot and primitive lifts

Take the polygon consisting of the left interior `01` arc, the common `12`
edge, the right interior `23` arc, and the common `30` edge. Its four vertices
have distinct colours. Push the right arc to its cap's `23` edge using the
end bridge disk. This is the same physical `23` edge as on the left cap.
Then use the left bridge disk to push the left arc onto its cap's `01` edge.
The polygon is now a quadrilateral on the left cap sphere, so it is an
unknot. The disk interiors used in the pushes lie inside the end balls;
the other knot legs lie on their cap boundaries or outside them. The
possible shared seam facets therefore do not obstruct either push.

Each nontrivial seam shore contains one of the interior end branch edges,
with its entire dual meridian circuit. For a singleton cut, its large shore
contains at least one entire end-edge star: no chamber is incident to both
end arcs. Thus every nonsingleton shore of every base four-cut has a unit
integer voltage cycle.

The polygon cannot bound a two-triangle disk. Such a disk must divide the
four polygon edges into two pairs of consecutive edges. One of its faces
contains the left end arc and belongs to the left end gadget; the other
contains the right end arc and belongs to the right end gadget. Their common
physical diagonal must be `02` or `13`. Either possibility would transmit
that diagonal from end to end, contrary to the breakers.

Apply the coarea proof from the cyclic seed theorem directly. Unequal fibre
sizes at a lifted cut of size at most four produce a base four-cut; its
nonsingleton shores have full cyclic monodromy, leaving only a lifted
singleton. Equal fibre sizes would make the voltage exact off at most two
dual edges modulo a prime. The four-edge polygon would then bound a
two-triangle disk, which has just been excluded. Therefore every cyclic
degree `d>=2` gives a primitive contracted sphere. The sphere assertion uses
the actual unknot, and contractedness uses its two branch directions at
each of the four true vertices.

## Recovering the ordered chain

In the base quotient all nontrivial four-cuts are the intrinsic seam cuts.
Their strictly nested shores recover the chain order up to reversal. Deleting
their union separates the residual block vertex sets. A primitive block
minus its two ports is connected: otherwise its components would have total
boundary at most eight, forcing two four-cut singleton components, impossible
in a simple four-regular block of this size.

Cap each residual block with its one or two missing chamber vertices.
An edge shared by several seam cuts is a literal record of a run of
adjacent port chambers. Expand it through those ordered caps, keeping its
colour. This recovers the original same-colour port-to-port edges as well
as the two endpoint edges. Thus even overlapping seam facets retain the
exact marked blocks; forgetting them is unnecessary. The two fixed breakers
are placed next to the two ends and can be removed from the decoded list.

For a double cover with `N` chambers, there are at most `N` candidate
colour-preserving deck involutions. Indeed, an automorphism of a connected
coloured graph is determined by the image of one chamber: every neighbour
in every named colour is then determined. Each candidate determines one
quotient table. Forgetting colours costs at most 24, because a proper
four-colouring is determined by its restriction to one tetrahedron.
Accounting for chain reversal gives at most `48N` ordered-chain decodings
of an uncoloured output. No arbitrary permutation of the blocks is lost.
If the source convention independently names its bipartition, allow an
additional factor two; the inverse is still polynomial.

With `r` variable blocks of sizes `n_i`, two fixed 40-tetrahedron breakers,
and two fixed 40-tetrahedron end gadgets, the base size and double-cover size
are respectively

```
154 + sum_i (n_i - 2),
308 + 2 sum_i (n_i - 2).
```

This is a concrete primitive-promotion theorem with a polynomial inverse.
In particular take an even number k of variable blocks and assign exactly
k/2 of them size 40 and the remainder size 60. Their different sizes
distinguish the two letters after capping each seam. This gives at least
binomial(k,k/2)/(48N) uncoloured primitive spheres at the single size
N=308+96k. Thus the primitive stock has positive exponential growth along
this progression.
Using only finitely many block types gives a finite exponential rate. The
all-degree witnesses `B_d` provide genuine ports at unbounded sizes but only
one block per degree; they alone supply no factorial parameter. A stronger
lower count needs a richer stock of admissible blocks or a cheaper way to
combine their independent registrations.

## Native check

With no variable blocks, the four fixed witnesses assemble to 154
tetrahedra. A binary spanning chain can be marked on six actual triangle
occurrences: the two end bigon disks and two left-cap triangles. When a
vertex sum identifies two marked facets, their marks combine modulo two.
Its curvature is supported on exactly the four claimed branch edges. Their
dual-circuit lengths are `4,42,42,4`. The resulting 308-tetrahedron double is
contracted, valid, closed and orientable; Regina independently recognizes
`S^3`. The construction is implemented in
[the chain verifier](verify_primitive_registered_sphere_chains.py).

Words independently checked the end-disk collar push, the `k>=3` primitive
cut lemma, the reconstruction through overlapping seam cuts, and the fact
that each end-arc star remains entirely in its end block.
