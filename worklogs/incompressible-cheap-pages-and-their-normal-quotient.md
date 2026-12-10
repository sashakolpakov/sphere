# Incompressible cheap pages and their normal quotient

The incoming and outgoing pages of the literal cheap outer-excursion
construction are pi_1-injective. This includes the
[rotated fixed-power construction](rotated-wall-disks-and-fixed-power-handlebody-sources.md).
Their nonzero homology kernel therefore does not consist of curves
bounding compressing disks. Concatenating such pieces cannot turn those
curves into compressing disks. There is nevertheless a simple exact
nonabelian quotient after *normally killing* the entire incoming image:
for a rotation P with d cycles of common length l, it is

    F_(d-1) * C_l.

Normal killing is an algebraic operation here, not a supplied geometric
cap. The distinction matters for a prospective sphere closure.

## The actual cut chart and its separated slots

Let q=2k+1 and let Y be a full cycle on the isolated k-set X. Take a
minimal transposition word, so each cheap half has k-1 disjoint lifted
bridge co-cores. Cutting a half on all of them gives a ball. The wall
has its two nontrivial disks D_X,D_E and one singleton disk.

Use the literal outer-bridge implementation of
[the wall reflection](two-cheap-braid-halves-have-a-wall-reflection-kernel.md).
On D_X, the A-half's co-core chords have endpoints on the k vertical
T_x rail intervals. Their incidence graph on those intervals is the
minimal-word tree. For the B-half use its k B_(cx) rail intervals.
On D_E use the corresponding opposite rail intervals. Equivalently,
these are the actual branch-cut chords: cutting their active two-sheet
lifts undoes the k-1 tree identifications of the original sheet patches.
The chords are disjoint because the bridge disks occupy disjoint event
slabs. An arbitrary additional winding or a different wall-access
chart is not included in this statement.

Here is a useful elementary disk fact. Suppose k boundary intervals
are joined by k-1 disjoint proper chords whose interval-incidence graph
is a tree. The complement has k regions, each containing exactly one
of the k boundary gaps between consecutive intervals. A region with
no such gap would, after collapsing the intervals, be a bounded face
of a tree, which is impossible. The k regions and k gaps then give
the assertion.

Between consecutive T_x intervals on D_X there is exactly one bottom
slot and one top slot, separated by the other vertical rail. The same
is true with the two rail types exchanged and on D_E. Hence every
chord-complement region contains exactly one bottom slot and exactly
one top slot. Any two distinct bottom slots, or distinct top slots,
are separated by at least one co-core chord. A path between them in
the wall disk has odd mod-2 intersection with that co-core. Closing
the path through the corresponding end disk adds no intersections,
since the end disk misses every co-core. Its element of the half's
free group is therefore nontrivial.

Only this pairwise distinction of slot-access words is needed below.
It is stronger than a count of wall components and weaker than choosing
the slot words as a particular free basis.

## A reduced graph-of-spaces proof of injectivity

The incoming page retracts to the theta graph with two vertices and q
edges, one edge for every bottom slot. Each of its two vertex disks
lies in one cheap half. The whole three-manifold is a graph of spaces
with those two handlebodies as vertex spaces and the three wall disks
as edge spaces. The edge groups are trivial.

Take a nonempty reduced edge loop in the page theta graph. Its image
is a graph-of-spaces word. If consecutive page edges map to different
wall disks, that turn cannot cancel. If they map to the same wall disk,
they use different slots: using the same slot would have been an
immediate cancellation in the original theta loop. The intervening
vertex-group element is the difference of those two slot-access words,
which is nontrivial by the preceding cut-chart argument. Thus this turn
cannot cancel either. The image is a nonempty reduced word with
trivial edge groups, and is not the identity.

This proves injectivity. The identical argument uses the separated TOP
slots for the outgoing page. Rotating a wall disk merely permutes its
slots, so it preserves the hypothesis. In particular both pages of
every rotated fixed-power piece are incompressible: an essential
simple closed curve on either page cannot bound a disk in the piece.

The statement applies to the specified minimal-word outer-bridge
charts and to wall reattachments preserving the bottom/top slot
decomposition. It does not follow merely from the pages' genera or
from their mod-2 incidence matrices.

## An explicit free-group model

There is also a convenient normal form in the oriented reflected
chart. Choose a reference tag 0 in X. Let A_x and B_x be the access
words for the other tags on D_X in the two halves, with A_0=B_0=1.
These can be used as free bases. Indeed the dual graph of the co-core
chords is a tree on the k slot regions. A_x is its root-to-x path word.
For a parent-child edge, its co-core letter is A_parent^-1 A_child,
so successive leaf elimination gives a free basis; the B side is the
same construction.

The reflection reverses the wall-disk orientation. For an oriented
co-core boundary its two wall arcs have the form alpha and
-r(alpha), because the intervening outer strips preserve their endpoint
names. Thus a wall path p and r(p) have the same SIGNED co-core word.
The event slabs preserve the endpoint orders along each rail, so the
whole paired chord systems admit this simultaneous reflected placement.
This proves equality of the access words on D_X and D_E inside each
half. It does not identify the two half groups with one another.

Take the singleton wall edge as the spanning tree of the graph of
spaces, and let s,t be the stable letters for D_X,D_E. After a rotation
P on the E tags, the incoming theta generators have images

    f_x = A_x s B_x^-1,
    g_x = A_x t B_(Px)^-1.                               (1)

The E wall's B-side reference slot is P(0). Its constant access word
is absorbed into t by a Nielsen change of that stable letter. This is
why (1) remains valid even when P does not fix 0.

As an independent algebraic check of injectivity, build a labelled
graph with vertices a_x,b_x, identifying only a_0=b_0. Join the base to
a_x by A_x and to b_x by B_x for x!=0. Add an s-edge a_x->b_x and a
t-edge a_x->b_(Px) for every x. This graph is already folded: each
vertex has at most one outgoing and one incoming edge of each letter,
since P is a permutation. Its A/B edges form a spanning tree. The
remaining 2k edges give exactly the loops in (1), and its rank is 2k.
It therefore immerses in the rose for the ambient free group F_(2k)
and injects on pi_1.

For k≥2 this connected folded graph has 2k−1 vertices and is missing labelled turns. It cannot cover the rose. All its edges lie in reduced based loops (the A/B tree edges occur in the displayed cotree loops), so it is the core graph of the subgroup. The incoming subgroup is proper and has infinite index. The outgoing computation uses the top slot of each wall region and the corresponding top reference paths. These still form access bases and the two sets of stable edges are again matchings, so the same core-graph argument applies there.

For example, when P is the identity, a four-edge page loop representing
one of the earlier homology-kernel classes has image

    f_x g_x^-1 g_0 f_0^-1
      = A_x (s t^-1) A_x^-1 (s t^-1)^-1.

It is a generally nontrivial commutator. Rearranging its homology
calculation into a product of null-homotopic half-loops would discard
these stable-letter conjugations.

## The quotient after normally killing the incoming page

Now impose ALL relations f_x=g_x=1 in (1). These relations are being
added; they were not identities in the original handlebody.

First f_0 gives s=1, and the other f_x identify A_x=B_x. The g_x become

    A_(Px) = A_x t.                                     (2)

For a P-cycle of length l_j, successive applications of (2) express
all its A_x in terms of one representative and t, with sole remaining
relation t^(l_j)=1. Use x=0 as representative of its cycle, so its
representative is already 1. The other d-1 cycle representatives have
no further relations. Therefore

    pi_1(W) / <<image pi_1(F_in)>>
      = F_(d-1) * C_gcd(l_1,...,l_d).                   (3)

Here C_1 is trivial. In particular uniform l-cycles give
F_(d-1)*C_l, independently of which full root Y supplied the source.
This is a genuine normal-generation obstruction for any proposed cap
whose effect is only to kill the incoming image. For l>1 the residual
group can be normally killed by d further algebraic relations, but
their disjoint geometric realization and mesh cost are not supplied
by (3).

## Replacing one generator per orbit suffices algebraically

There is a stronger repair at the level of the actual free group of W. For every P-cycle choose a representative r_j, choosing 0 for its own cycle. Keep all k generators f_x. In each cycle discard one g_x of choice. To the remaining k−d of these g generators, add t and the d−1 elements A_(r_j) from the cycles other than the cycle of 0. These 2k words form a free basis of the ambient group.

Indeed f_0=s, so both s and t are available. Form the bipartite graph with vertices indexed by the symbols A_x and B_x, including their two reference vertices with known value 1. Its f edges join A_x to B_x and its g edges join A_x to B_(Px). Before the deletion, each orbit gives one alternating cycle, allowing the two-edge cycle of parallel edges when P fixes x. The deletion opens each such cycle into a tree. Its root A value is known. Given either endpoint value and the retained edge word in (1), group multiplication and inversion recover the other endpoint. Propagating from all roots therefore gives every original free generator of W. A generating tuple of length 2k in the free group of rank 2k is a basis.

For uniform cycle length l>1, d is also necessary even if the aim is only normal generation. In (3), abelianizing modulo a prime dividing l gives a vector space of dimension d. Each additional element can kill at most one dimension, and discarding old elements cannot improve this bound. The algebraic repair size is thus exactly d=k/l. Realizing the new words as disjoint material bands on a page, and giving that page a common registration for many roots, are separate geometric steps.

The repaired generators do have a linear-size realization as a graph in W. Start with the bottom theta graph drawn by a star of spokes in each end disk. Leave the singleton edge in the graph as its base path between the two centres. Keep the bottom paths for all f and the retained g. At the omitted g slots retain terminal spokes where needed, leaving a gap at the crossing between the two halves. These dangling spokes do not contribute to the rank.

For A_(r_j), draw a fan in D_X from its reference slot to the d−1 nonreference root slots. The loop goes from the A-end centre along a bottom spoke to the reference, along the appropriate fan edge, and back to the centre along the root spoke. This is the defining wall access word (or its inverse upon reversing the fan edge). For t, cross D_E from the slot with A tag 0 to the slot with B tag 0, returning via the singleton base path. Joining the reference slots in the simply connected disk has exactly the effect of the base-frame change preceding (1). When the two slots coincide, take their ordinary crossing, omitted earlier in this singleton orbit. A new fan edge adds one cycle to the graph; the additional D_E path does the same. Coincident endpoint spokes can be shared. After subdividing at these points, the graph therefore has rank 2k. Its displayed loops generate all of π₁(W) by the repair lemma. Its inclusion is a homotopy equivalence since both the graph and the handlebody are aspherical.

The end-disk stars, the one fan on D_X and the single D_E chord each have O(k) cells. To include a fan without overlaying an old wall-disk triangulation, insert a disk-times-interval collar and put the fan in its middle disk. Triangulate each half-collar by coning its boundary, with the slot locations matched along its side. The slots that carry old graph edges use short transverse tracks through this collar. End-disk stars can be supplied in their own disk collars as well. Thus the graph and the original marked incoming and outgoing pages can be retained at O(k) total cost. This constructs a homotopy-equivalent embedded graph, with shared spokes allowed. A complementary ball structure, an embedding on a common primitive boundary page, or a sphere cap would need additional geometric control.

The [free-group verifier](verify_cheap_page_free_basis_repair.py) reconstructs the old generators by propagation, then checks both substitution directions by free reduction. It tests all 873 permutations on one through six sites and all 4,642 possible tuples of orbit-edge deletions. [Verification output](cheap-page-free-basis-repair-verification.json)

## Consequences for composing pieces

Glue a finite chain of these pieces or their reverses along whole
matching pages. Each gluing is an amalgamated product over injective
page groups. The reduced-word theorem preserves the injection of
every piece group, and therefore of each external page group. The
same statement holds for cyclic gluing before any additional annular
fillings, using the corresponding HNN normal form.

Thus time composition alone does not create compressing disks for
the external pages. Moreover a homology class already killed by the
first page inclusion remains zero after further inclusions. If that
first inclusion has a nonzero H_1 kernel, the chain cannot be a homology
product with the unchanged external page. Additional caps, changed
external registration, or genuine surgery can impose new relations;
those operations are exactly what must be priced separately.

Even when the first page has injective first homology, its image remains a proper subgroup in the full chain for k≥2. Any element of the first piece outside its page subgroup remains outside it by injectivity of that piece into the amalgam. A chain of these pieces therefore cannot be a product over the unchanged external page.
