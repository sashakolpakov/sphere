# Pricing a sufficient set of face pairs by its crossing number

Let U be a spanning tree of the dual graph of a closed orientable
manifold triangulation with N tetrahedra. A set S of additional face
pairs is sufficient if, after installing their corner bands, the
remaining face pairs admit an order in which at least one matching
corner already lies in a connected link ribbon component at each
step. Partition S into P and E, with r=|E|. If the abstract dual
subgraph Q=U union P admits a drawing with q crossings, the number
of uncoloured triangulations admitting such data is at most

    exp(C(N+q)) r!

for an absolute C. The drawing need not respect predetermined
rotations at tetrahedra.

Planarize a drawing in general position with at most q crossings.
It is a connected plane map of maximum degree four with O(N+q) edges.
Record which vertices are crossings, their through-strands, the
tree, the tetrahedron face ports and all edge gluing maps.
A flag on each original edge chain can store its tree role and
gluing. This uses a fixed palette on the rooted plane map,
giving exp(O(N+q)) possibilities. Smoothing recovers Q, and its
rooted port-labelled tree names each tetrahedron. This encodes the
actual paired face ports on Q, including loops or parallel edges.

Among the 2N+2 exposed faces choose the 2r additional endpoints,
pair them, and choose their affine maps. The subset costs exp(O(N)),
and (2r-1)!! <= 2^r r!. Apply the
[vertex-link decoder with unordered seeds](vertex-link-seam-code-for-handlebody-completions.md)
to recover all other pairs with exp(O(N)) possibilities.

In particular a linear-size sufficient list can have exponential
description cost when it admits a linear-crossing drawing with U.
A sufficient upper-bound target is a choice on every sphere
with q+log(r!)=O(N). This condition has not been derived from
simple connectivity. The proof was proposed by the headless upper
search and checked against the unordered-seed decoder.
