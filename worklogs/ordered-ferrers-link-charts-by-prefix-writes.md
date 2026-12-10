# Ordered Ferrers link charts from a permanent native bank

Let \(q\ge1\) and fix an ordered list \(0\le r_1,\ldots,r_p\le q\).
There is an actual triangulated S^3 hosting the bipartite graph

    W_i -- v_j  iff  1<=j<=r_i,

with columns in order \(v_1,\ldots,v_q\) and rows in their given order. At
the foot of \(W_i\) the incident graph arcs have increasing column order. At
the foot of \(v_j\) they have increasing row order. Empty feet are allowed.
The two orders are also retained by material clocks. Before bounded
port preparation the native tetrahedron count is exactly

    4(q+2) + 2(E+z),    E=sum_i r_i,   z=#{i:r_i=0}.     (1)

Disjoint vertex spots, edge tubes and their ordered foot circles can
be prepared with O(q+p+E) tetrahedra. The constant in this latter bound
is absolute; (1) is the exact count for the raw native sphere, not an
assertion of that same constant after the port refinements.

Each occupied entry has a physical edge in the triangulation. The two endpoints carry the indicated strand orders.

## The reusable bank and its exact native cost

Use the join C_4*C_(q+2). Its helper cycle is U,A,V,B; its other cycle
has the sentinel v_0, the q columns v_1,...,v_q, and one unused closing
vertex v_(q+1). Both circles are genuine simplicial cycles, including
q=1. The sphere has exactly 4(q+2) tetrahedra.

For a nonempty row of width r, apply the native tree-write lemma at U
to the path v_0--v_1--...--v_r in lk(U). Always use the faces
U v_(j-1) v_j on their original A-side banks. The write adds one fresh
true vertex W and exactly 2r tetrahedra. Its new graph edges are Wv_j
for 0<=j<=r, together with UW, each a single physical edge. Designate
only Wv_1,...,Wv_r as graph arcs.

Every old tetrahedron A U v_j v_(j+1) is retained. Its faces containing
A never change, because every selected face omits A. Hence the entire
old A link is literal, and the original A-cone half of lk(U) provides
one coherent copy of the full source path after every write. The next
row can have any width, independently of all earlier widths. The V
link also stays literal. The argument uses the selected physical
old-bank occurrences, not an arbitrary face with the same true names.

For r_i=0 perform a width-one write, mark W_i as an empty row, and
leave its mesh edge W_i v_1 undesignated. It has no graph-arc port.
This costs two tetrahedra and retains its place in the row clock. This
fixed extra role handles zero widths without changing the live bank.
The case p=0 is simply the initial join sphere with empty row lists.

The [native tree-write lemma](receipt-writes-along-trees-in-a-single-vertex-link.md)
certifies the topology and the two-tetrahedra-per-path-edge count.
Future selected faces omit every old W_i. Thus the complete link of
each existing receipt also remains literal. No later row can change
its existing graph arcs or row-foot chart.

## Both foot orders are actual

Fix a column v_j. The old physical transverse edge

    e_j = v_(j-1) v_j

is selected exactly by the nonempty rows whose width is at least j,
with the harmless empty-row writes additionally selecting e_1. This
edge is never split. Each write inserts its W_i once in its cyclic
link word, at the same original A-bank occurrence. Orient the word
by the untouched consecutive old sector A followed by V. After
discarding helper directions and the empty rows, the word is exactly
the chronological subsequence

    W_i with r_i>=j, in increasing i.

The triangle W_i v_(j-1) v_j is an actual single physical face. In
lk(v_j), the direction v_(j-1) therefore has one disjoint radial spoke
to each required W_i direction, in exactly that order. Take a small
disk neighbourhood of this spoke tree and indent its boundary through
the leaf spots. Its boundary circle supplies the required ordered
column foot. Its mesh cost is linear in the actual e_j link, hence
O(1+#{i:r_i>=j}) apart from the z harmless extra entries at j=1.

At W_i, the actual faces W_i v_(j-1) v_j give a simple path through
the distinct directions v_0,...,v_r in its sphere link. A parallel
return and small leaf indents give a foot circle visiting v_1,...,v_r
in that order. The sentinel and U are not graph-arc ports. The whole
W_i link has 2r triangles, so this preparation costs O(r+1). An empty
row uses a fixed empty-foot template.

These are circles on separate vertex-link spheres. Choose small
disjoint vertex balls and retain the indicated circles on their
boundaries. Fixed derived refinements and the described local indents
make their foot charts material. Every designated edge W_i v_j has
bounded native degree: it is created by at most the two path edges
incident with v_j, and future writes omit W_i. Its tube therefore has
a bounded chart. Summing the column, row and tube incidences gives
O(q+p+E), including the actual surrounding sphere mesh. Circle
orientations may be reflected in a foot parametrization; this does
not change the specified linear order after its chosen gap is opened.

The column clock is the original cycle in the unchanged V link, cut
at the distinguished sentinel and closing dummy. The row clock is
the e_1 link: it sees every W_i once, including EMPTY rows, in birth
order when oriented by A followed by V. A fixed palette distinguishes
helpers, columns, the sentinel/dummy, rows and empty rows. One old
sector flag fixes the clock origin. Thus the ordered row-width list
and all designated graph arcs are recovered without supplying a
chronological move history.

## Cost of the ordered chart

The direct join completion C_p*C_q pays O(pq) even when many corners
are absent. This native construction pays O(E+p+q) for prefix supports
while retaining both foot orders, and the row widths need not be
monotone in their prescribed row order. It is a possible local
replacement for sparse compatible links in a four-dimensional handle
construction. Any other edge-cylinder correspondences still have to
be checked and paid there.

The [nested-torus Ferrers construction](nested-tori-realize-ferrers-linking-with-ordered-ports.md)
instead represents a dense matrix by linking numbers of O(p+q)
components; it does not provide one actual graph arc per occupied
cell. The [archive Ferrers transpose](archive-ports-and-handlebodies.md)
uses monotone row lengths in a planar polyomino. The present chart
allows arbitrary chronological row lengths and supplies their common
physical clock and the corresponding vertex-link feet directly.

The [circular-interval extension](circular-interval-links-in-tree-products.md) applies these local foot orders in a compatible square-complex thickening. The common first column in the prefix case also gives the full physical row clock.

## Reproducible native checks

[verify_ordered_ferrers_link_charts.py](verify_ordered_ferrers_link_charts.py)
checks every step against the independently implemented Regina
occurrence slit. It asserts literal persistence of A, V and all old
receipt links; exact physical edge multiplicities; both link-foot
path/spoke incidences; every column's chronological cyclic word; the
global row clock; the exact size (1); and native sphere recognition.
Assertions produce a nonzero exit on failure. Default cases include
p=0 and interleaved empty rows. The four default cases passed in under
one second in the repository's Regina runtime, with

    (q,p,E,z,N) = (1,0,0,0,12), (1,5,3,2,22),
                  (6,12,35,2,106), (8,14,56,1,154).

The saved [results](ordered-ferrers-link-charts-verification.json) include
the complete width lists and witness signatures. Run from the repo root:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/tmp/tetra-regina-runtime:worklogs \
  /opt/homebrew/bin/python3.14 worklogs/verify_ordered_ferrers_link_charts.py \
  --output worklogs/ordered-ferrers-link-charts-verification.json
```

Optional larger positive-width cases have (q,p,E,N) equal to

    (6,16,61,154), (12,30,201,458), (24,50,652,1408).

The initial larger run checked each native slit comparison, exact edge
multiplicities, all column-word orders, size and sphere recognition.
The maintained --large option also applies the added literal-link and
foot-spoke assertions to them. These are finite verification of the
formulas and physical occurrences; the all-size statement follows from
the old-bank preservation and native tree-write proof above.
