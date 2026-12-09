# A compatible cap priced by ribbon defect

For the `P=id`, full-cycle `Q,R` source in
[the branch compression-body construction](the-planar-branch-graph-and-its-compression-body-covers.md),
put

```
f = c(Q R^{-1}),          h = (d-f)/2.
```

The marked two-ball handlebody has a compatible sphere host of size

```
O(d + h log(h+1)).
```

Here the entire two-ball decomposition, its `d` joining handles, the actual
two cyclic port orders, and the handle cocores can be retained. The
complement is another genus-`d-1` handlebody. Thus this is a cap for the
prescribed handlebody, rather than only a sphere containing its abstract
graph. It improves the `O(d log d)` estimate when the relative ribbon defect
is small; no superexponential count follows from this refinement alone.

## The surface and both three-dimensional sides

Form the oriented ribbon dipole with two vertex disks, `d` edge bands, and
rotations `Q,R^{-1}`. Its boundary has `f` components. Cap them in their
characteristic disks to obtain a closed genus-`h` surface with a cellular
two-vertex graph and `O(d)` total chart size. The Euler equation is

```
2-2h = 2-d+f.
```

Apply the existing
[surface-map Heegaard embedding construction](../surface-map-heegaard-embedding-cost.md)
to this **whole** cellular map. It realizes the map on a standard genus-`h`
Heegaard surface in `S^3`, with both sides meshed, at the claimed size.
Insert a fresh collar of the final map chart at `O(d)` additional cost.
Inside the collar the regular neighbourhood of the graph consists of its
two vertex balls and the `d` band tubes. Its induced port orders are exactly
`Q,R`, with the second boundary orientation reversed in the ribbon notation.
Its cocore disks are the actual transverse disks of these tubes.

The complement is explicit. Start with the two genus-`h` Heegaard
handlebodies and join them through the `f` complementary face-disk products.
The first joins the two components; each later disk product adds a handle.
Consequently the complementary genus is

```
2h+f-1 = d-1.
```

No disk is being attached to a possibly knotted ribbon boundary. Both sides
already lie in the sphere supplied by the Heegaard construction, and the
face disks are its actual cellular complementary disks.

## Relative port charts and the old native body

The construction directly retains the reduced two-ball record. It can also
keep the original capped tripod balls of this particular source. A
full-cycle two-point branched sphere cover has a repeated cyclic chart; its
`d` unbranched disk ports, their order, and their product collars have
`O(d)` cells. These are the fixed marked port balls in the source, rather
than arbitrary unmeshed boundary identifications.

Replace each coarse vertex ball by its supplied native ball. Match the
ports in their common cyclic order and use the actual marked cyclic strip
between them. Cutting the remaining sphere chart along this strip leaves
disk patches. A disk-product transition between each old and new patch
costs the sum of their boundary-chart sizes, using common side maps.
Hence both ball replacements cost `O(d)`, without an overlay of unrelated
port orders. Each singly covered joining handle has a fixed product chart;
its bounded end-face maps and transverse cocore can likewise be retained
at constant cost. Internal marks of the native balls are retained inside
the replacement balls. This relative argument uses the source's repeated
port chart; it is not a free reparametrization theorem for arbitrary marked
handlebodies.

## What this accomplishes and what remains

For the ternary relative permutations in
[the active-support construction](ternary-relative-orders-in-the-branch-compression-body.md),
the ribbon defect is exactly the number of nontrivial three-cycles. The
estimate above is therefore an actual compatible cap, including the
cocores, at the expression previously treated there as hypothetical.
Their count has logarithm at most `O(d+h log(h+1))`, so sparse support still
does not yield an unbounded entropy-to-size ratio. On a factorial family
with linear defect, the unresolved geometric term is `h log h`.

I also checked the proposed convex-prismatoid shortcut against a primary
meshing result: Palios gives linear tetrahedralizations for the region
between two disjoint convex polyhedra, compatible with their supplied
boundaries. That theorem does not prescribe the interior matching arcs or
the tube cocores required here. Consequently it does not supply the missing
registered cap without a further relative construction.
[Palios, *Optimal tetrahedralization of the 3D-region between a convex
polyhedron and a convex polygon*](https://www.cs.uoi.gr/~palios/pubs/A10.pdf).

Receipts independently checked both the complementary-handlebody
calculation and the relative replacement of the two native balls. The
repeated cyclic strip is essential: it supplies common boundary maps for
the disk collars and prevents an unpriced port permutation. The internal
native marks stay inside their replacement balls.
