# Sparse book pages on a shared ordered binding

This gives an actual sphere host for an ordered book of noncrossing matchings.
The support of a page is paid for only where that page is used. In particular,
one does not subdivide all binding sites separately on every page. The bound
still has the scale of the information in arbitrary sparse page supports; it
does not prove a superexponential sphere lower bound.

## Statement

Let B be an oriented, rooted circle with m distinct ordered sites, m at least
three. On page j of its standard disk open book, prescribe a matching M_j
of k_j pairs on 2k_j distinct sites. The matching is noncrossing in their
inherited circular order. Different pages may use the same sites and the
same pairs. Empty pages can be omitted; if their positions matter, add their
number to the bound below.

There is a triangulated PL three-sphere containing a subdivision of this
spatial book graph with

    N = O(m + sum_j k_j log(1 + m/k_j)).                       (1)

The constant is absolute. A fixed finite palette of edge and vertex roles,
two rooted oriented circles, and connected page-marker trees recover all
the ordered matchings. The total size of this additional material is within
(1). Thus the inverse does not require numerical page names or one name per
binding site. The theorem retains the book embedding, not merely its
abstract incidence graph. Graph edges can have subdivisions.

If there are t nonempty pages and M arcs in total, concavity of
k log(1 + m/k) also gives the coarser uniform bound

    N = O(m + M log(1 + mt/M)).

More generally, take any fixed bounded-degree triangulated page disk with
s triangles and an interior port for each binding site. Let F_j be a mesh
tree containing the selected ports. With cyclic subscripts the cost is

    O(s + m + number of pages + sum_j (|E(F_j)| + k_j)
      + sum_j d(F_j, F_(j+1))).                             (2)

Here d is mesh-edge distance between the vertex sets. If all trees contain
one fixed root, there is no inter-page travel charge. This special case
proves (1). The general form can be smaller for clustered successive pages.

## A sparse page is one disk replacement

Use the sparse angular-prism mesh from
[trees in successive pages](trees-in-successive-pages-of-a-sparse-circle-join.md#the-mesh-and-the-hopf-cores).
Keep the trees rather than contracting them. A fixed bounded-degree collar
joins each selected interior port to its actual binding site. Put each
tree at its own angle. Add one small private angular slab around that
angle, with horizontal cuts only in a fixed neighbourhood of its tree.
All these slabs are disjoint. In the fixed-root case its vertical line
becomes a one-strand Hopf core A. In general use the nearest inter-tree
walks and the entry-to-exit path inside each tree, exactly as in the cited
construction. This costs the last sum in (2); the core meets each page
neighbourhood in one connected path.

In a fixed derived refinement, a small disk neighbourhood D_j of F_j is
interior to the page. Its selected exit tips have the circular order of
the selected binding sites. Its product with the private angular interval
is a ball. The ball has O(|E(F_j)| + k_j + 1) boundary triangles. This is
an aggregate incidence estimate: different slabs are disjoint, and every
requested cut is propagated only across a bounded spatial star. There is
no cut at another page's time inside this slab. The construction does not
require a horizontal cut across the entire page disk.

Keep the top and bottom of this product ball and its exact side chart.
Replace its middle disk by a disk D'_j with the same triangulated boundary
and the selected matching as disjoint proper arcs. This needs
O(|boundary D_j| + k_j) triangles. Draw the noncrossing arcs in a disk,
give an arc between adjacent boundary tips a private interior vertex if
needed to distinguish it from the boundary edge, and triangulate the
complementary polygons. All new vertices and arc interiors are private
to this page.

Fill the upper and lower disk-prisms by coning their triangulated boundary
spheres, including the new middle disk. These two balls have the same
outer boundary as the old product ball and cost
O(|E(F_j)| + k_j + 1). No common refinement of the old and new middle
disk triangulations is needed. Each boundary disk identification extends
over a ball, so the replacement is relative to the exact outer frontier.
The central disk is a standard properly embedded separating disk in that
ball. Consequently the matching is isotopic, relative to its exit tips,
to a matching in the original page. The unchanged stubs lead to B.

At a binding site, selected pages use distinct angular rays of its meridian
disk. Triangulating this fan costs its actual number of visits. The
binding solid torus is filled as in the cited sparse-prism construction;
there is no product of the number of sites and the number of pages.
This proves (2).

## A fixed balanced tree supplies the support bound

Choose a plane binary tree with m ordered leaves, logarithmic depth, and
all root-to-leaf depths differing by at most one. Its fixed thickening and
an outer port collar have a bounded-degree disk triangulation with O(m)
triangles. Include the tree edges as mesh edges. Such a mesh can also be
obtained by the dyadic-ring construction in the cited page note.

For a selected set of a leaves, use the union of their root paths. At
depth l there are at most min(2^l, a) selected tree vertices. Summing over
the O(log m) levels gives

    |E(F)| = O(a [1 + log(m/a)]).

Set a = 2k_j. Uniformly for 1 <= k_j <= m/2, this is
O(k_j log(1 + m/k_j)). The selected tips occur around the neighbourhood
disk in the inherited leaf order. Formula (1) now follows from (2).

## Reading the pages without numerical labels

In each new matching disk add a connected marker tree, with its own finite
edge role, joining the complementary regions. One can take the dual tree
of the noncrossing arcs: put one point in each complementary region and
join adjacent regions through a private midpoint of their common matching
arc. At that midpoint the two matching germs and the two marker germs
have different roles. A finite number of additional branches puts a root
r_j on this tree. The whole marked disk has linear size.

Choose r_j in the middle disk on the new Hopf-core passage. In the two coned
half-balls choose the cone points on that passage, and retain their edges
to r_j and to the old top or bottom core point. This is a standard single
radius in each half-ball. It preserves the Hopf core relative to the
outer ball boundary. Other than r_j, the page-marker tree misses A and B.

The rooted orientation of B names the sites in sequence. Delete the
matching edges, binding edges, and core edges from the marked one-skeleton:
the remaining page-marker components group the matching midpoints. Their
unique attachment points r_j on rooted oriented A order the pages. The
matching role tells how to continue through each midpoint. Following each
matching arc to B reads its endpoint pair. Subdivision vertices have no
independent names and cause no ambiguity. The marker components and both
core circles use a constant palette. Forgetting roots and orientations
costs only the corresponding cyclic or dihedral choices; forgetting the
whole palette has at most exp(O(N)) possible decorations.

## What high arity would have to improve

For fixed page sizes the number of possible books is

    product_j binom(m, 2k_j) Cat_(k_j).

Its logarithm is O(sum_j k_j log(1 + m/k_j)). Thus (1) is a genuine
componentwise geometry improvement, but not a subentropy construction.
For one arc per page it recovers the O(m + t log m) scale; for dense
pages it improves that separate-arc charge to O(m + sum_j k_j).

Replacing the binary selector by a q-arm hub does not automatically divide
the cost by log q. If all q original radial curtain disks remain material,
every new row vertex on the central vertical line lies on all q curtains.
Those q incident sectors require Omega(q) local incidence at that row,
regardless of how few arms are selected. This is only an obstruction with
the curtains retained. If the curtains may be erased while the ordered
outer ports and the order of the core rows remain, the problem is instead
to fill a sparse selected circle join with an economical relative chart.
The preceding incidence argument gives no lower bound for that relaxation.

The standard definition of an arc presentation requires one arc per page;
allowing several disjoint arcs per page is a separate book-presentation
model. In particular, the existence of three-page presentations for every
link is not a bound on the number of arcs or the cost of their common
registration. See the [KnotInfo account of arc presentations](https://knotinfo.org/descriptions/arc_index.html).
Dynnikov's original [three-page representation note](https://www.mathnet.ru/links/9749b3dc0eab4253decd8b65ed8a4cd1/rm79_eng.pdf)
encodes a normalized three-page diagram by one symbol from a twelve-letter
alphabet per binding intersection. The pagewise noncrossing stacks recover
the arch pairing from those symbols. Hence at most 12^n such codes have n
binding intersections. The reduction to three pages therefore cannot
preserve factorially many distinct inputs with only a linear number of
binding intersections. This concerns that representation complexity, not
arbitrary triangulations of their link exteriors.

## Independent audit

The receipts agent independently checked the selected-leaf contour order,
the fixed product-ball frontier and the two coned half-ball replacements.
The disk charts need no overlay. The marker tree recovers exactly one page,
and its unique root on the transported Hopf core recovers the page order.
The core passage is one cone radius in each half-ball. The aggregate size
uses the bounded-spatial-star sparse-prism construction cited above, which
was also reviewed. This audit adds no entropy claim beyond the stated bound.
