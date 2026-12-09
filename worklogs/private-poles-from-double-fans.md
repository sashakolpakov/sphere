# Making a backing pole private without paying for its fine fan

This is a relative replacement lemma and a cost criterion. It does not establish the missing spatial mergers in a sphere construction.

## Relative cone replacement

Let v be an interior vertex of a triangulated three-manifold. Suppose R is an actual embedded triangulated disk in its link, and the parameter ball v*R is embedded. Write f for its number of triangles and b for the number of boundary edges. Introduce a new vertex v' and replace

    v*R

by

    (v'*R) union ([v,v']*boundary(R)).

The old ball has boundary R union (v*boundary(R)). The replacement is the cone from v' over exactly this boundary sphere, hence is a ball with the identical triangulated boundary. There are f+b new tetrahedra in place of f old ones: the surplus is exactly b. This creates a genuinely new vertex v', not another germ with the name v. Its link is R union (v*boundary(R)). In the old v-link, R is replaced by the disk v'*boundary(R).

The same argument applies to an embedded parameter ball in a generalized triangulation. Distinct physical edges and faces on that ball must be specified; equality of endpoint names does not establish the hypothesis.

If disks R_i in the same link have disjoint interiors, apply the replacements successively. Shared boundary simplices are unchanged. Every remaining parameter ball is still present, and the total surplus is the sum of their boundary lengths. Give every R_i its own new true vertex.

## The two-sided fan saves the width

Let I=(x=x_0,x_1,...,x_k=y) be a nonempty embedded path. Suppose a and b are distinct vertices outside I, and the actual disk in the link of v is

    R=(a*I) union (b*I),

with the two cones meeting exactly along I. Its boundary is the four-edge cycle x,a,y,b,x. It contains 2k triangles, however long the fine path is. The replacement above transfers both complete fans to a private pole v' and uses

    2k+4 tetrahedra instead of 2k.

Every old triangle in R is fixed on the boundary of the replaced ball. In particular all outside incidences and all marked base edges in R survive. The four collar tetrahedra are [v,v',x,a], [v,v',a,y], [v,v',y,b], [v,v',b,x]. This makes the physical interface explicit.

Privatizing just the one-sided disk a*I costs k+2 instead. The constant cost depends on an actual opposite fan over the same fine path. A second pole with the same printed name, an abstract copy of I, or a different ordering at the far end of an edge cylinder is insufficient.

## A zero-surplus flip exposes a short portal

After the quadrilateral replacement the complete star of the new edge vv' consists of the four collar tetrahedra just listed. Its link is the actual cycle x,a,y,b. Replace this four-tetrahedron octahedron by the other four-tetrahedron triangulation, using the diagonal xy. Its tetrahedra are

    [x,y,v,a], [x,y,a,v'], [x,y,v',b], [x,y,b,v].

All eight outer triangles of this parameter octahedron are identical on the two sides. The new physical xy edge may be parallel to an edge outside the support, but is distinguished by its star. The total surcharge remains four. In particular the new triangle vxy is backed by a and b on its two sides, and the long original fan lies at v'. This is an actual short portal across the removed interval.

If the two cones came from two sheets meeting along the equatorial disk v*I, the first replacement changes that equatorial disk to v'*I together with triangles vv'x and vv'y. The octahedral flip changes those last two triangles to vxy and v'xy. Thus the updated equatorial disk is

    (v'*I) union [v',x,y] union [v,x,y].

It has the old boundary and two more triangles. The tetrahedra on its two sides still have the separate a and b backing vertices. This proves the portal assertion relative to the entire old boundary, without relying on a drawing or on equality of edge names.

## Application to doubled local charts

Doubling a parameter ball can supply the two fans: one sheet contributes a_+*I and the other a_-*I, glued along their actual common boundary path I. If this union is an embedded disk in the true backing vertex link, the lemma produces one private backing vertex serving both sheets at surplus four. A larger doubled disk may include cap sectors as well, provided its entire boundary is still a four-edge cycle. Its interior triangle count does not affect the surplus.

This addresses the distinction between private radial edges and private true poles in the [alternating-rim split](alternating-rim-hub-split.md). It does not license two successive mergers after the first has already identified their true endpoints. The second merger still needs its own physical embedded support; a now-loop edge cannot be passed to the nonloop [selective-collapse lemma](selected-radial-edge-collapse.md).

## What would suffice for the counted families

At height j the original complementary program has B/2^j spatial blocks and 2^j live temporal prefixes. Thus there are B block-prefix pairs at every height. The [shifted-prefix family](shifted-prefix-pivot-banks.md) also has B packet states per depth, despite its child-dependent spatial partitions.

Consequently a construction with only a bounded number of quadrilateral privatizations per state would pay O(Bh) for all such operations. More generally O(g(h)) boundary length per state costs O(Bh g(h)). Against logarithmic family size Omega(Bh log h), every g(h)=o(log h) still leaves a superexponential target, provided all other costs and the loss in recovery satisfy the same budget.

The unresolved condition is maintaining the actual two-sided disks after spatial concatenation and temporal splitting. Opposite sheets can supply a short boundary for one privatization while having incompatible next mergers. The lemma has no amortized conclusion when their boundary lengths grow, when the disks acquire holes, or when previous collars prevent the required simultaneous subcomplexes. These are geometric conditions to check at each induction step, not consequences of the number of packet states.

## Retain an actual edge between the old and new poles

The portal flip need not erase every physical v–v' incidence. There is a
relative version with surplus six, independent of the fine-path length,
that leaves a degree-two v–v' edge outside the new fine fan.

First observe a local three-tetrahedron replacement. On the four distinct
parameter vertices v,w,a,x, replace one tetrahedron K by three copies
K,P,Q. Glue K to P on the two faces vax and wax. Glue P to Q on its other
two faces vwa and vwx. Do not make any further identifications merely
because the vertex names agree. Each attachment is along a two-triangle
disk in the boundary of a ball, so their union is a ball. Its four outer
faces are K's vwa,vwx and Q's vax,wax, with exactly the old tetrahedron's
boundary edge and corner identifications. Restore the original four
outside face maps on these respective occurrences.

The physical vw edge of K stays on this boundary, while P,Q have a
different, interior vw edge of degree two. Likewise K,P share an interior
ax distinct from the boundary ax in Q. This operation costs two cells.
It is also the 0→2 pillow at ax between the two faces vax,wax. The
three-cell description proves the relative-ball statement even when one
of those faces was an outer boundary face of the surrounding chart.

Apply this to the collar tetrahedron K=[v,v',x,a] after the ordinary
quadrilateral clone, putting w=v'. The original vv' edge still has its
four collar cells and all faces containing it are unchanged. Its star
is still the same embedded parameter octahedron, now with two of its
boundary faces meeting P. Perform the usual four-to-four replacement
of that star using the xy diagonal. The old core disappears, while the
separate degree-two core in P,Q survives. All outer boundary faces of
the whole fan replacement have their original maps. The ordinary portal
triangles vxy and v'xy still have a and b as their two backing directions.

The fine cells v'*(a*I union b*I) are untouched by both the extra pillow
and the portal flip. The recording edge has only P,Q in its star, so is
outside these fine cells. The new recording edge and its two endpoint
germs are actual incidences, with no choice of a turn at a common hub.
For a path of k edges the replacement has exactly 2k+6 tetrahedra.

### A repeated-fan invariant

If the next operation clones the very same fine disk at its new pole,
every earlier recording edge lies outside the next replaced ball. Its
boundary is fixed, so these earlier edges persist. Repeating with fresh
poles v_0,v_1,...,v_s therefore gives an actual chain

    v_0 -- v_1 -- ... -- v_s

of distinct degree-two recording edges, at total surplus 6s. The current
fine fan is still the literal two-fan disk on I. More generally an
existing recording tree persists when selected fan balls have interiors
disjoint from its edges, creating one fresh leaf edge per clone. To
retain the degree-two pocket description, keep the whole old pockets
outside those balls. These are persistence statements; a tree inverse
also needs the support condition stated below. Arbitrary later spatial
mergers or cutting sheets have not been shown to satisfy these hypotheses.

[The parameter verifier](verify_retained_clone_core.py) checks the
physical parallel cores before the flip, selects the actual xy portal
axis, checks both portal face identifications and the exact labelled
exterior boundary, and repeats the relative replacement three times.
A three-edge fine path gives 24 cells, ten boundary triangles, and all
three degree-two recording edges. The one-edge case, where some interior
vertex sets repeat, also passes two rounds with fourteen cells and six
boundary triangles. These are ball verifications; the all-size proof is
the relative disk-attachment argument above.

Finite cell/face marks specify the three-cell pocket and its adjacent
portal support. Reversing that marked local replacement recovers the
ordinary clone, and reversing the latter recovers the old fan. In the
marked repeated same-fan chain, undo the newest leaf operation first.
For a general marked tree this leaf procedure additionally requires
disjoint relative supports for incomparable operations, or a separately
recoverable valid undo order. Avoiding the recording edges alone does
not ensure that later balls miss earlier portal undo-patches. Under
the stated support condition no ordering of independent leaves is
needed. This prices the specified local enrichment exponentially in its
total cell count, without supplying a decoder for an unspecified native
clock history.

The upper-bound agent independently audited the two disk attachments,
the old and new core edge occurrences, the xy portal, the unchanged fine
fan and the leaf-first same-fan inverse. It separately reran both the
three-edge/three-round and one-edge/two-round parameter checks with the
same results. Its review supplied the explicit extra support requirement
for the general-tree inverse above.

## Several interior records can move in one constant-cost clone

The retained-core argument uses the quadrilateral boundary of R, not a
bound on its interior triangulation. It therefore applies to any embedded
triangulated disk R with the same four distinct boundary vertices
x,a,y,b, provided the old selected ball is the actual cone v*R and w is
fresh. Replace v*R by w*R together with [v,w]*boundary(R), install the
two-cell core pocket in the collar cell [v,w,x,a], and flip the original
collar core. The surcharge is six, regardless of the number of triangles
or vertices inside R. Every old occurrence in the base disk R and every
outer boundary map is fixed. These assertions include parallel interior
edges distinguished by their physical occurrences.

A useful explicit disk is obtained from the ordinary two-fan disk as
follows. At any selected fine edge lr, separate its two incident fan
triangles along that edge. Between the resulting distinct lr occurrences
insert two triangles [s,l,r], glued on sl and sr, with a fresh interior
vertex s. These two triangles form a disk with a two-edge boundary, so
this insertion leaves the whole object a disk with the same outer
quadrilateral. It can be repeated at several fine edges, using distinct
interior vertices and disjoint inserted disk interiors. Adjacent selected
fine edges may share an old endpoint. This is an operation on physical
triangle occurrences, not a rule identifying all equal vertex sets.

In v*R each inserted disk supplies two tetrahedra [v,s,l,r]. They form
the complete degree-two star of the actual record edge vs. Cloning the
whole disk replaces these two cells by [w,s,l,r], so the record becomes
ws. A previously attached exterior edge, for example Qs, is fixed:
s and all the base disk R belong to the boundary of the replaced ball.
The retained collar core supplies the additional edge vw. Consequently
the old relation Q--s--v becomes Q--s--w--v, with no surcharge per moved
record. For m such records the source has 2k+2m cells and the replacement
has 2k+2m+6. The earlier statement keeping old pockets outside the
selected ball is one persistence option; moving their complete stars
inside this enlarged disk is a different, explicitly described option.

There is a simple graph invariant. Suppose the recorded incidences form
a forest, every record at v is either wholly outside the replacement or
has its complete star among the specified interior pockets, and the
replacement has no other identifications of record vertices or edges.
Moving any subset of these incident edges from v to fresh w and adding
vw splits one vertex of that forest. Its component stays connected, its
vertex and edge counts each increase by one, and no other component
changes. Thus it remains a forest. The material paths to old record tips
are unique. This conclusion concerns graph incidences only: it neither
identifies an original source ordinal nor proves that arbitrary later
native spatial moves meet the replacement hypotheses. A decoder for a
history of such splits still needs its actual source marks and an
affordable valid inverse order.

For a batch of clones at one old pole, this graph statement also has a
quotient version. Suppose disjoint selected disks move disjoint sets of
incident records to fresh poles w_1,...,w_q. Retain just one parent edge
v--w_i. If a later geometric merger identifies precisely these fresh
poles to one w, and makes no other identifications among record vertices
or edges, the net recorded graph is exactly the single vertex split
described above. Retaining a parent edge for every w_i instead would
produce parallel edges after that merger and would not preserve the
forest invariant. The precise quotient must be verified in the native
construction before applying this observation.

The upper-bound agent independently audited this multi-pocket extension
and its batch quotient. In particular an inflated fine edge may have
outer boundary endpoints, and adjacent inflated edges may share an old
endpoint: each inserted two-triangle disk still preserves the link-disk
topology. The interior position of each fresh s gives exactly the claimed
two-cell record star; an exterior Qs incidence uses the fixed base disk.
The review confirms the constant total surplus and forest statements
under their stated hypotheses, without inferring a native all-level
quotient or the missing source readout.
