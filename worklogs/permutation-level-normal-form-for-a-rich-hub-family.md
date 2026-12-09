# A permutation-level normal form for a rich hub family

The balanced one-hub word source has an explicit large subfamily
whose occurrence representatives send each transverse level to
the next by a permutation of the g leaf letters. This is a
combinatorial normal form for the matching to be meshed, not a
claim that arbitrary permutation layers already have linear cost.

Let k=gr and arrange a leaf word in a g-by-r array A, read row by
row. Require each column to be a permutation of the g letters,
and fix the upper-left entry to be 1. Every letter then occurs
r times. There are exactly

    (g!)^r/g = (g-1)! (g!)^(r-1)

arrays, and they give distinct anchored words in the hub source.
In particular their logarithmic count is at least

    k(log g-1) - log g,

using log(g!) >= g log g-g. Thus this restriction retains a
positive absolute fraction of the k log g source entropy for
all sufficiently large g, uniformly in r.

Choose the occurrence label of a letter to be its column, not its
chronological occurrence number in the row-major word. This is
exactly a permitted simultaneous relabelling in product_j S_r.
It is chosen before constructing the geometry.

Write A_t for the permutation taking a row index to its letter
in column t, and let R be the cyclic successor on row indices.
Before inserting the unique anchor, the hub successor is

    P(i,t) = (pi_t(i),t+1),                 0 <= t < r-1,
    P(i,r-1) = (pi_(r-1)(i),0),

where

    pi_t = A_(t+1) A_t^(-1),               0 <= t < r-1,
    pi_(r-1) = A_0 R A_(r-1)^(-1).

Their product, in chronological composition order, is

    pi_(r-1) ... pi_0 = A_0 R A_0^(-1),

a full g-cycle. Hence P is a full gr-cycle. Insert the anchor
immediately before (1,0), replacing the one arrow entering that
site by two arrows through the anchor. This gives the actual
(k+1)-cycle of the one-hub construction.

Conversely, any r permutations whose displayed product is a full
g-cycle determine one such array. Starting at colour 1, the product
orders its g rows; the successive partial products determine all
other columns. Thus the count is also immediate by choosing the
first r-1 permutations arbitrarily and then choosing their final
product to be any of the (g-1)! full cycles.

The existing uniform hub end charts therefore support r-1 ordinary
g-strand matchings between consecutive transverse levels, one
g-strand return matching from the last level to the first, and the
single anchor insertion. In a geometric realization, the ordinary
matchings can be confined to their consecutive-level slabs. They
need not preserve colour order inside such a slab; supplying that
relative tangle mesh is still necessary. A return packet routed
outside the ordinary slabs also needs its actual boundary charts.

Only g! local permutation types occur at fixed g. Prebuilding a
finite collection of templates does not by itself amortize their
copies: copying a template at each level pays for every copy, and
grouping equal types requires a physical registration of the level
sequence. Retaining only their multiplicities would leave at most
(r+1)^(g!) possibilities at fixed g, which loses the required
exponential growth in r. The positive task is simultaneous reuse
which retains the ordered permutation sequence at a sublogarithmic
cost per strand.

This normal form is complementary to the routing agent's block
family, in which a word is a concatenation of r permutations and
the hub successor is mostly within each level. Here all ordinary
transitions are between consecutive levels and the full-cycle
condition is an explicit product condition.

## The one return packet need not be charged at every level

Suppose the ordinary consecutive-level pieces have been supplied in
their disjoint clock slabs, with the prescribed grid on the two hub
end faces and fixed side charts of O(g) size per slab. Their union
is a rectangular ball with boundary size O(gr+g^2). The single
g-strand return packet, and the anchor insertion in one of its
strands, can then be supplied at additional cost O(gr)+B_g. This
does not price any of the ordinary permutation pieces.

Leave small empty collars beyond the first and last clock levels.
At one end of the clock interval only the outgoing return sites
need to be moved off their hub end face; at the other, only the
incoming return sites do. On each clock-end cap use disjoint short
spokes to carry that ordered g-site block to a narrow strip on a
lateral face. All other endpoints are on the two hub end faces
away from these strips. Join the two strips along the lateral face
by an ordered bundle of g parallel arcs. Its band crosses O(r)
clock panels. Choose a band-compatible lateral-annulus chart with
a g-by-r rectangular mesh there, and linear cap charts. This chosen
chart, its rims and its cap spokes have size O(gr+g^2).

First normalize the supplied lateral annulus to that chosen chart.
Use the proved additive disk/annular collar, with both end-rim maps
and a common longitudinal seam retained. The seam may follow a
fixed hub-basis longitude, or a disjoint parallel, in the supplied
frame, of length at most its O(gr+g^2) inventory. Retain the marked
rose when the collar is installed. Cutting at that seam gives the two disk charts
used by the collar construction. Its cost is linear in the two
actual chart sizes, hence O(gr+g^2). This does not overlay every
parallel return lane with every old side triangle. The normalization
is a boundary collar of the existing ball; the corresponding end-rim
collars contain no ordinary strand endpoints.

Use an exterior product collar of the WHOLE boundary of the
ordinary-piece ball. Mesh the chosen band and cap spokes on an
intermediate boundary sphere, triangulating the remaining side
panels with the inherited boundary mesh. Its total size is still
O(gr+g^2). The collar has a linear product triangulation. The
return arcs lie on the intermediate sphere and reach their actual
end sites through short end collars. They miss the ordinary end
extensions, which remain on the other, disjoint marked patches.
This is a collar added to a ball, not a separate tube attached at
two disks; the ambient piece is again a ball.

The band preserves the order of the g strands. Put the specified
return permutation in one reserved cap ball. At fixed g any fully
marked relative permutation tangle there has some finite cost B_g;
one may use the existing binary routing construction. The anchor
insertion uses a fixed local extension of its selected strand and
the reserved anchor ports. These cap choices are made once for
the entire level sequence, not once per level. Their end charts
have O(g) size and the collars above pay their connection to the
actual grid. Thus the wrap and anchor introduce an absolute linear
cost in k=gr, plus fixed-g setup.

Root derived this return construction. Its hypothesis includes the
actual fixed side charts on all ordinary pieces; a large or
unpriced lateral mesh cannot be substituted into the argument.
The word agent independently checked the topology, ordinary-end
extensions, cap and anchor pairings, and pointed out the required
annular normalization above. Thus an arbitrary O(g) side chart is
not silently assumed to be compatible with all g parallel lanes.
