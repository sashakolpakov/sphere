# What the new spanning-tree record does and does not encode

The [closed-star rho-three completion](rho-three-switches-are-rim-deletions-in-the-closed-star.md)
gives a sphere for every perfect matching, but its terminal coloured dual
graphs have treewidth at most 31. The literal output family therefore
cannot be all sphere triangulations. Its finite tree record gives an
exponential upper bound for this construction alone.

## 1. A concrete decomposition of the actual dual graph

Use the station partition from the completion proof. A station contains
at most eight slot names. Each slot represents one black and one white
tetrahedron joined by colour zero, so each station contains at most 16
actual tetrahedra. There is no abstract edge identification in this bound.

At a connected endpoint after all s switches, the station graph H_C is
a tree J: it has m vertices and m-1 edges. Every physical coloured dual
edge lies either inside one station or between two adjacent stations of
J. This follows from the exact typed A,B,D table, not just from the
fundamental-group presentation.

Root J. For each nonroot vertex v make the bag

    B_v = tetrahedra of station v and station parent(v),

and let B_root contain the root station alone. Join B_v to B_parent(v).
Every dual edge has both ends in a bag. For a tetrahedron in station v,
the bags containing it are B_v and the bags of the children of v, which
form a connected star. Thus this is a tree decomposition with bag size
at most 32 and width at most 31.

There is also a smaller direct separator. Give each vertex of J the
weight equal to its station's tetrahedron count. A weighted centroid v
has all components of J-v of weight at most half the total N. Removing
its at most 16 tetrahedra separates the dual into sets of at most N/2.
For N>=32, unions of these components give a set of size between N/4
and N/2. All its boundary dual edges meet the removed station, so there
are at most 4*16=64 of them. In particular the dual edge expansion is
at most 256/N.

## 2. The tree family has only exponentially many finite records

The tree J has degree at most three: its incident roles come from the
incoming rim edge, outgoing rim edge and matching edge. Its stations
have a bounded list of local types, including the single deleted-slot
exception. At each tree edge the complete list of crossing coloured
halfedges has bounded size and hence only finitely many matchings.

Encode a rooted plane tree, a finite local state at each vertex and a
finite gluing choice at each edge. Rooted plane trees have at most 4^m
possibilities, and the remaining choices contribute C^m. This generous
code reconstructs every endpoint in the current family, even without
using all constraints of its native table. Fixed-palette markings change
only the constant. The uncoloured endpoints consequently also have an
exponential upper bound.

The [factorial-fibre example](factorial-fibres-after-sentinel-rho3-handle-removal.md)
locates the lost information explicitly. Across the removed rim edges,
the old origin-to-target registration can vary factorially while this
whole finite station-tree table stays fixed. A list of those deleted
pairings is not part of the finite tree code.

## 3. Why this is not a universal geometric normal form

Sphere triangulations exist with four-regular dual graphs of uniform
positive edge expansion, even with uniformly bounded vertex degrees in
the triangulation. This is Theorem 6 of
[Adiprasito--Lackenby--Souto--Yashfe, On graphs, homology bases, and triangulated homology spheres](https://arxiv.org/html/2509.06275v1).
The repository's [expanding enrichment](expanding-sphere-enrichment.md)
also transfers the full unknown sphere-count problem to expanding duals
with linear cost and a marked inverse.

Those inputs contradict the bounded-separator conclusion for this
literal family at all sufficiently large sizes. The same obstruction
survives replacing each tetrahedron by one of finitely many bounded
templates: each station then still has bounded size. It also survives
a decoder that obtains the desired dual graph by deleting edges or
vertices and contracting disjoint connected branch sets, because these
operations do not increase treewidth.

Thus no universality proof can simply identify arbitrary sphere duals
with these endpoint tables, or recover them through such bounded local
replacements and contractions. A general geometric version must allow
unbounded station charts, genuinely nonlocal cross-tree identifications,
or a different kind of record.

## 4. The exact conditional extension

If every N-tetrahedron sphere admitted a record of O(N) symbols consisting
of one such finite-state bounded-valence tree plus O(N) extra bits, with
at most exp(O(N)) compatible input triangulations per record, then the
same counting argument would prove an exponential upper bound for all
spheres. Neither the rho-three construction nor its inverse establishes
this hypothesis.

Treewidth alone does not disprove an ARBITRARY nonlocal decoder from a
short abstract word: a short algorithmic description can output a graph
of large treewidth. The proven obstruction is to the stated geometric
template/branch-set universality. Bounding a nonlocal decoder's missing
registration information would be new work, and the general exponential
upper bound remains open.
