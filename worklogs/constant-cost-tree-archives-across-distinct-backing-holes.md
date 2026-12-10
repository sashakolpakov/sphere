# Constant-cost tree archives across distinct backing holes

This is a repeatable, conditional access lemma for the native
[tree-slit register](two-cell-class-tethers-and-tree-slit-successors.md).
It uses the receipt-backed polygon archive derived there. It supplies
constant cost per fixed-arity request when the requested ports lie on
different boundary components of one homogeneous backing region. It
does not construct new independently registered holes after this supply
is exhausted.

## The relative region and its allowed recharting

Let R be a connected, triangulated, genus-zero surface with h boundary
components, embedded in the actual working link lk(U). The working
tetrahedra and their backing tetrahedra must be
the actual two parameter cones

    U*R union_R z*R.

Their internal face maps are the cone maps. All boundary face
occurrences and their outside identifications are fixed. Boundary
occurrences are allowed to have inherited identifications, including
identifications between two backing boundary faces. This is a
parameter-complex assertion, not an inference from equal true names of
the backing tips. The cones need not form an embedded ball when R has
holes. No arbitrary U-side boundary aliases are allowed: the embedded
working-link chart is what makes different hole boundaries physically
disjoint. The generated charts below retain this property; their
additional self-pairings are on the backing side.

There is no protected data in the interior of this parameter region.
The marked slot edges, their helper faces, and all previous receipt
faces under discussion are on its fixed boundary or outside it.

Any replacement triangulation of R, with the same triangulated boundary
and the same number of unmarked interior vertices, gives a relative PL
replacement of the two-cone complex. A boundary-fixed homeomorphism of
R extends conically on each side, so it descends through every unchanged
boundary identification. Consequently the ambient S^3 is unchanged.
The number of triangles is also unchanged: if b is the total number of
boundary edge occurrences and v is the number of interior vertices,

    f_2(R) = 2v + b + 2h - 4.

Thus the replacement has zero net tetrahedron cost. Interior diagonals
and interior vertex positions are not retained data. If a required
helper occupies an interior face of this two-cone complex, this lemma
does not permit erasing it.

## One request on distinct holes

Suppose r >= 2 requested private-needle edges e_i=K_i m_i lie on
distinct boundary components of R. The m_i are distinct private true
vertices. The K_i may have the same true name but are different working
directions because the boundary components of R are disjoint. Each
needle has its actual fixed helper and slot readout as in the preceding
note.

There are r-1 pairwise interior-disjoint arcs in R joining m_1 to the
other m_i, with no other boundary contacts. Choose them successively.
Cutting an arc joining two different boundary components leaves a
connected genus-zero surface and merges those components. At the next
step the as-yet unvisited boundary component is still different from
the merged root component. A fresh germ at m_1 therefore extends the
star without crossing its previous arcs. The other h-r boundary
components are avoided.

Include these arcs as single edges in a new triangulation of R. A
triangulation extending these noncrossing arcs and the old boundary
exists without new interior vertices; any already present unmarked
interior vertices can be placed in complementary triangles. The
zero-net two-cone replacement supplies this actual chart, not merely a
combinatorial drawing of it.

The r needles and r-1 new arc edges form a tree F with

    s = 2r-1

edges. The new arc edges have true endpoints m_1,m_i, so their selected
working faces have three distinct true corners. They are distinct
fresh physical edges in the relative region. The needle edges are
distinct by their private m_i. Thus this particular F also supplies the
distinct-opposite-edge condition of the material tree-slit theorem;
no arbitrary forest-extension argument is needed.

Perform the s-edge U-tree slit, adding 2s tetrahedra and one fresh
receipt w. Mark precisely the r needle cap faces as DATA. The cap faces
at the r-1 connecting arcs have a different role, so they cannot be
decoded as additional class incidences.

## Archiving the new route

The 2s new cap tetrahedra are the entire parameter star

    (Uw) * C_(2s),

where the rim circle records the two banks of each tree edge. Replace
this ball, relative all its boundary face occurrences, by

    U*D union_D w*D,

where D is any triangulated 2s-gon. The old and new parameter boundaries
are U*C_(2s) union w*C_(2s). In particular every rim receipt face w*e_i
retains its exact boundary pairing, and the old helper faces remain
outside the replaced cap interior. The new polygon is an actual
working region uniformly backed by the receipt w. It can subsequently
be re-triangulated by the same relative two-cone rule.

The cap replacement changes 2s tetrahedra to 2(2s-2). Combined with the
write, its exact net addition is

    4s-4 = 8r-8.

This calculation is for r >= 2. It does not try to triangulate a
two-edge rim as a polygon without interior vertices.

## What remains available for the next request

The original U*R tetrahedra and their z-backed partners were not
deleted. Viewed in the new working link, R has been cut along the
r-1 connecting arcs. It is a connected genus-zero surface R' with

    h' = h-r+1.

The selected boundary needle edges remain boundary occurrences of R'.
All other ports remain there as well. The new arc banks are also
boundary occurrences. Their backing z-cone faces retain their actual
old pairings to one another; these are now fixed boundary
identifications for the next relative rechart. They are not erased or
mistaken for internal cone adjacencies. The retained backing cells
therefore supply precisely the relative two-cone chart required above
for R'.

We may repeat the construction whenever the next requested ports lie
on distinct current boundary components. For requests of arities r_j,
the total added size is exactly

    sum_j (8r_j-8),

apart from any separately paid needle initialization, and the old
backing region has h-sum_j(r_j-1) boundary components. The DATA/helper
physical-edge decoder survives every step. The source arcs and
connecting arcs are geometrically supplied by this proof, not charged
only by an abstract graph distance.

## Remaining issue for the lower bound

The theorem consumes boundary components. It gives no unlimited reset:
ports joined by an earlier request now lie on the same old-region
boundary component, and connecting them again can separate that
region. Preparing a new hole is not enough by itself; its port must
carry a paid, recoverable class identity. A protected identity path
from an old class port to a new hole may cut the very homogeneous
region whose free recharting was used above. Such paths cannot be
silently discarded as unmarked diagonals.

This is therefore a constant-cost batch construction under an actual
distinct-hole condition, not a superexponential sphere count or a
general constant-cost selector. The independently derived archive
removes one local obstruction: receipts can be retained while a fresh
uniformly backed access polygon is created. A sufficiently rich,
cheaply registered supply of holes remains unproved.

## Independent check

The receipts agent independently checked the relative two-cone
homeomorphism for multiply connected R, the embedded connector tree,
and the change h to h-r+1. That check explicitly distinguishes this
parameter-complex replacement from a claim that the two cones form an
embedded ball, and retains the requirement that the ports belong to
actual different boundary components.

The words agent independently checked the repeated R' chart and exact
8r-8 cost, and identified the working-link embedding hypothesis made
explicit above. An abstract surface with arbitrarily aliased U-side
boundaries would not suffice.

## Two holes per anonymous component suffice for a subgroup source

Take an even \(r\ge4\). In the two-cone chart on a sphere with \(2r\) holes, suppose the holes come in pairs \((A_i,B_i)\). Give \(A_i\) two distinguishable boundary ports \(a_i^-,a_i^+\) and \(B_i\) one port \(b_i\). Use distinct true port vertices. No numbering of the \(r\) pairs is needed. The needed registration is the ability to recover which \(A\) goes with which \(B\) and the two ports of each \(A\) after the interior has been recharted. A finite palette on retained cells with these properties suffices. One can also charge a bounded list of possible registrations in the count below.

Choose an \(r\)-cycle \(\pi\) on the pairs and a fixed-point-free involution \(\tau\). Request the edges
\[
     a_i^- b_{\pi(i)}\quad(1\le i\le r),\qquad
     a_i^+ a_{\tau(i)}^+\quad(i<\tau(i)).
\]
On the actual boundary components the requests are disjoint four-vertex paths
\[
             B_{\pi(i)}-A_i-A_{\tau(i)}-B_{\pi(\tau(i))}.
\]
Thus a request always joins two different current boundary components when one cuts along the previous arcs. In particular the receipt version above costs exactly \(12r\) added tetrahedra when specified needle receipts are desired.

**No added cells are needed for the edges themselves.** Draw the arcs in the connected planar region, one at a time, with the indicated fixed endpoints. Cutting along a proper arc between distinct boundary components leaves the region connected and merges those two components. Because the request graph is a forest, the next endpoints still lie on different components. The arcs can all be included as edges of one triangulation of the original region. For example, triangulate the cut surface relative to its boundary and reglue its paired arc sides. Each boundary circle starts with at least three edges, and each cut joins two circles, so the cut surface admits a polygonal triangulation with the prescribed boundary vertices. One can cut it the rest of the way to a polygon along additional arcs to triangulate it with no interior vertices, then insert the original number of unmarked interior vertices by face subdivisions. Generalized triangle tables allow the prescribed edge identifications on regluing. With its boundary and number of interior vertices fixed, the triangulated region has the original number of triangles by Euler's formula. Apply this triangulation to both parameter cones. The relative two-cone homeomorphism preserves the sphere and all exterior attachments. The selected physical port-to-port edges in the common base can now be marked directly. This simultaneous construction has **zero net tetrahedra over the prepared input** and uses no intermediate receipts.

Following the first kind of edge, using the retained hole pairing, reads \(\pi\). The second kind reads \(\tau\). These give a transitive action of \(\langle t,s\mid s^2=1\rangle=\mathbb Z*C_2\), with \(t\) acting by \(\pi\) and \(s\) by \(\tau\). Conjugacy of index-\(r\) stabilizers is isomorphism of these actions with both generators distinguished. Fixing the cycle leaves only its \(r\) rotations to identify the \((r-1)!!\) possible matchings. Hence the number of classes is at least \((r-1)!!/r\), of logarithm \(\tfrac12 r\log r-O(r)\). The count requires neither a root nor a name for one of the pairs.

An absolute positive fraction of the matchings may also be required to give simple uniformly expanding cubic Schreier graphs. For a fixed cycle the probability that a uniform matching avoids its edges tends to \(e^{-1}\), by the factorial moments of the number of hits. Conditional on avoidance, the cycle-plus-matching model is contiguous for relabelling-invariant events to the uniform simple cubic model, whose edge expansion is bounded below with probability tending to one. Dividing this restricted count by the same \(r\) rotations preserves the leading logarithm. [Robinson and Wormald, Theorem 4](https://users.monash.edu.au/~nwormald/papers/hamedges.pdf#page=4) · [Kolesnik and Wormald](https://doi.org/10.1137/120891265)

Let \(N_r\) be the full tetrahedron count of such a sphere initializer, including its port data. Suppose each output with its finite role markings admits at most \(D_r\) candidate associations, including any ambiguity recovering the three port roles. Applying the construction to one initial pairing gives
\[
  \log S_{N_r}\ \ge\ \log((r-1)!!/r)-\log D_r-O(N_r).
\]
The deduction is at the original exact size. For example \(N_r=O(r)\) and \(D_r\le (r-1)!!\exp(-r u_r)\), with \(u_r\to\infty\), suffice. Pairwise distinct binary tags repeated in the two cap balls of each pair give a concrete initializer of size \(O(r\log r)\). Tags can be chains of constant-size distinguished zero and one cells installed inside the caps, with a marked start and a connection to the local port frame. This names each pair at the same asymptotic scale as the counting gain. The desired cheaper association remains open.

**Where a shared identity can run.** In the embedded two-cone model with distinct tips, shrink the planar region a little into its interior, keeping the same number of holes. Its suspension is embedded. The same shrink is available when the parameter chart has only boundary aliases: choose the shrunken rim in the collar interior, where all incident open sectors are the actual cone sectors. At each of the two tips thicken by a small vertex ball. The two balls are joined along a thickened copy of the shrunken planar region. On each vertex sphere the complement of that connected planar region consists of one disk per hole. Each pair of corresponding disks and the annulus along its rim form a boundary two-sphere of the thickened core. In \(S^3\) these \(2r\) disjoint boundary spheres separate the complementary components into one ball per hole. A port just outside each corresponding rim lies in its own component. A path between ports in different holes must therefore cross the thickened core. This is the geometric restriction on supplying the missing pairing by protected exterior arcs. It permits a registration read through another part of the triangulation, through the tip neighbourhoods, or from repeated private tags, provided the cost and persistence are checked.

## Pairing the holes by an interval bundle

Let \(F\) be \(\mathbb{RP}^2\) punctured by \(r\) disks. Its orientable interval bundle has connected horizontal boundary \(R\), the sphere with \(2r\) holes given by the orientation double cover of \(F\). The vertical annulus over each cuff joins exactly the two associated holes. A triangulation of \(F\) with \(O(r)\) triangles gives a bundle triangulation of the same order by subdividing the prisms compatibly. Attach a ball along \(R\), leaving its \(2r\) complementary disks on the boundary. The two disks meeting a vertical annulus form a sphere with it. Capping these \(r\) spheres extends the bundle over the missing disks of \(\mathbb{RP}^2\). The original ball now caps the orientable interval bundle over closed \(\mathbb{RP}^2\), giving \(\mathbb{RP}^3\). Its double cover gives a sphere. The annuli register all pairs without private names. This supplies a single cone chart on \(R\); changing its base triangulation must also be paid for on the bundle side.

Write \(j\) for the horizontal deck involution and \(A\) for the disjoint requested arcs drawn in \(R\). Use distinct boundary ports for the arcs and their translates. If \(A\) and \(j(A)\) have \(I\) transverse intersections, their union descends to an embedded graph with the crossings made vertices on \(F\). Triangulate that graph and its complement in \(O(r+I)\) triangles, lift the chart, and use bundle prisms and the caps as above. Mark the paths of \(A\) and their continuations across crossings. The paired holes, generator roles and paths recover the Schreier action. The total tetrahedron count in the double cover is \(O(r+I)\), and the possible deck involutions of an \(m\)-tetrahedron table are bounded by \(24m\).

The crossing cost of this particular common refinement cannot be paid from a small exceptional fraction of actions. In fact the number of Schreier isomorphism classes admitting such a drawing with \(I\le k\) is at most \(\exp(O(r+k))\). Cap the \(2r\) lifted cuffs by disks, extending \(j\) across each exchanged disk pair. The lifted triangulated, capped chart is a triangulated sphere of \(O(r+k)\) triangles. Its rooted chart costs \(O(r+k)\) bits by the [plane spanning-tree encoding](single-pole-folds-and-ordered-receipts.md#encoding-the-folds). The cap disks, arc traces, crossing continuations and port roles take finite cell markings. One oriented triangle image specifies \(j\). These data reconstruct the class. Thus an improvement through this bundle requires a smaller three-dimensional extension of the end chart than its surface common refinement, or another way of retaining the pairing.
