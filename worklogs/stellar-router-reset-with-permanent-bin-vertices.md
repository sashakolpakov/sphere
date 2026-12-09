# Terminal bin pooling with a separate disposable router

There is an actual all-stage terminal pooling construction. It keeps the
source-to-bin edges and source index, and renews one common working radial
after every bin. Its present general bound is O(mg), not sublogarithmic per
source. The useful new accounting is that the complete link at one fixed
pole stays linear, and all superlinear cost is an explicit sum of working
radial degrees.

The theorem below uses the simple join initialization described in the
verifier. Write W for its fixed pole, A for the other endpoint of its
common working edge, and T_i for its distinct receipt vertices. There is
a specified WAT_i page for every receipt, a source spoke T_i X_i, and a
protected cyclic source index. Its passive index cells have no W corner.

Assume W has at most one corner in each parameter tetrahedron. The simple
join initialization satisfies this, and all moves below preserve it.
There are M receipts, assigned to g nonempty bins, and n_W initial
tetrahedra incident to W. Both M and n_W are O(m) for that initialization.

The [late-bin extraction and export](one-sided-subregister-extraction-and-late-bin-pooling.md)
is a potential stronger starting structure, but its contracted working
tree does NOT automatically satisfy the one-W-corner hypothesis. Whole-owner
mergers with pole A can identify distinct working tips W,U in an old
AWUl tetrahedron, leaving two W corners. Applying this particular fixed-W
theorem there requires an additional eligibility or replacement proof.
The lazy tree variant instead retains the original pole A and the
uncontracted working tree; A is never identified with a working tip.

## Pooling one bin

Start with its first archive as the accumulator T. To add a different
archive T_j, choose a physical fragment of the current working WA edge
which has both a T page and a T_j page. Insert a 0-to-2 pillow between
those pages. Its fresh T T_j core has degree two. Subdivide that core at
P and use the two-cell whole-owner merges on the actual WPT and WPT_j
pages, with pole W. This costs eight tetrahedra.

The true vertices P,T,T_j merge, and their specified W directions become
one physical WT. No old A direction or source spoke is identified. The
pillow splits the chosen working WA fragment into two physical edges.
Both daughters have a boundary page at the new common WT. Hence every
current WA fragment has a T page. Every other archive retains its
specified working page on some fragment. This proves that the next
archive of the bin can be chosen in any fragment. After r archives have
been collected there are at most r fragments and one common WT.

The source spokes now have exactly the desired common true endpoint T.
They will never again be used as endpoints of a whole-owner merger.

## A midpoint replacement which preserves the fixed-pole link

Subdivide the physical WT edge at a fresh vertex U. This separates the
permanent bin vertex T from the disposable router U. Every WTA page
becomes a WUA page on the W side and a UTA page on the T side. Source
spokes at T survive on the latter side.

For later use, this subdivision must accept an edge which occurs more
than once in a parameter tetrahedron. Here is a relative construction
with cost at most fourteen times its degree and with the link of W
literally unchanged as a triangular face table.

In an affected parameter tetrahedron, W has one corner. Mark each of the
other corners reached by an occurrence of the selected physical edge.
Put its midpoint on every such parameter edge. Keep the tetrahedron
formed by W, these midpoints, and the unselected old corners. If lambda
are barycentric coordinates, this child is the half-space

    lambda_W >= sum_(selected corners j) lambda_j.

The complementary polytope is convex. With one selected corner it is
another tetrahedron. With two or three selected corners, triangulate
its quadrilateral boundary faces through private face centres and cone
its boundary to a private cell centre. Retain every triangular boundary
face, including the triangular interface with the W child. The rule
agrees across old face maps: selected corner occurrences and the W
corner are carried to their counterparts. Restore all external
parameter identifications. The different midpoint occurrences on the
same old physical edge become the same fresh true vertex U.

The complementary pieces contain no W corner. There is exactly one
W-corner child for every old W-corner tetrahedron, with the old corner
maps in its link. Thus the complete triangulated link of W is unchanged,
with the selected radial vertex merely renamed. There are at most
fifteen children per affected tetrahedron, proving the displayed
fourteen-degree surplus bound. Old edges other than the subdivided
edge are retained, including source spokes. This also handles repeated
true endpoints in the other corners; it is a parameter construction,
not an appeal to a simple edge star.

## The complete reset

For each physical fragment e_h of the old working WA:

1. Apply the same midpoint replacement to e_h at its own fresh vertex
   V_h. Its retained WUA page becomes an actual WUV_h page. Every
   archive page WAT_k on that fragment becomes WV_h T_k on the W side.
2. Perform the two-cell whole-owner merger with pole W on this specific
   WUV_h page. It merges the fresh V_h into U and identifies WV_h with
   the already specified common WU. Consequently all those archive
   pages become WUT_k pages on that common physical edge.

These true-vertex mergers form a star with centre U and distinct fresh
leaves V_h. No endpoint test is inferred from equal names: at its turn
V_h has not been merged before and differs from U. After every such
merger the designated WU is retained for the next one. Pages in the
other fragments survive. At the end every remaining archive has an
actual page on the same WU. Take U as the next working router.

Only disposable routers are merged in this reset. The permanent T and
its source spokes remain separate from U. Later bin operations touch
other archive vertices, so previously completed bin vertices stay
pairwise distinct. The source index is unchanged: its non-W passive
cells are outside these supports, and the midpoint replacements retain
the old faces opposite W. The construction therefore realizes the
entire prescribed partition, not just anonymous local receipts.

## The exact remaining degree cost

Let r_b be the number of archives in bin b. Let D_b be the degree of its
pooled WT just before separation, and let

    Q_b = sum_h degree(e_h)

be the total degree of its working WA fragments just before their
midpoint resets. Degrees include parameter multiplicities. One bin
costs at most

    8(r_b-1) + 14 D_b + 14 Q_b + 2r_b.

The factor fourteen is only a coarse bound for the relative midpoint
construction. A simple edge star costs its degree exactly.

An unselected archive's physical WT_i degree does not change under a
midpoint replacement at W: the W-link face table is unchanged. A bin
pillow and its two owner mergers introduce W-corner cells only at the
selected archives and their new helper vertices. Router mergers add
cells containing only routers and a private helper, not an unselected
archive. Thus every archive keeps its initial WT_i degree until its own
bin is processed.

Pooling r_b archives consequently gives

    D_b <= sum_(i in bin b) degree_initial(WT_i) + 24(r_b-1).

This loose bound counts at most three bin corners per new W-corner
cell. The initial degrees sum to at most 3 n_W. Hence sum_b D_b is
O(n_W+M).

Midpoint replacements do not change the number of W-link triangles.
The eight-cell bin addition increases it by at most eight, and each
router merger by two. Throughout the whole construction it is therefore
at most

    n_W + 10 M.

Each tetrahedron at W contributes at most three occurrences to working
radial degrees, so Q_b <= 3(n_W+10M). This proves a total O(mg) bound.
More precisely the size is

    O(m + sum_b Q_b).

No smaller bound on that sum is claimed. A linear W-link budget alone
does not bound the ambient archive: each midpoint reset deposits new
cells outside that link. Nor is a shared-turn compression theorem
applied automatically to those cells. Its physical row and interface
hypotheses would require a separate proof.

## Independent root audit

Root checked the midpoint polytope and the old-face maps. With two
selected corners its complementary polytope has one quadrilateral face;
with three selected corners it has three. Retaining triangular faces,
fanning quadrilaterals and coning gives at most fourteen complementary
tetrahedra, plus the one fixed-pole child. Old faces opposite the pole
are triangles and remain unchanged. This verifies the stated surplus
and the literal fixed-pole link table, including repeated occurrences
of the selected physical edge.

Root also checked that the selected archive spokes are never the
radials identified by the pole-W mergers, and that the passive cyclic
index remains outside every pole-W support. The star of fresh reset
vertices gives distinct true endpoints at each merger. The scope was
corrected during this audit: contraction of the earlier extraction
tree can create two W corners in a tetrahedron, so the theorem is
proved here for the simple join initialization, not automatically for
that contracted tree.

Root read the verifier and independently ran both complete fixtures.
They passed at 801 and 817 tetrahedra, retaining the full indexed
partition and renewed common radial. The geometric parameter argument,
rather than the finite checks, supplies the all-stage claim. No bound
below O(mg) follows from this audit.

## Native check and positive continuation

The [native verifier](verify_stellar_router_pooling.py) starts from the
join of a three-cycle A,W,B with a cycle of receipt vertices T_i. It
subdivides each B T_i edge at X_i. The AB rotation then indexes the X_i,
while the edges X_i T_i record their bins and AW supplies the working
pages. This initialization is linear and is an actual three-sphere.

Two six-source assignments, including adjacent sources in one bin,
complete all three bin resets. The final sizes are 801 and 817
tetrahedra with this deliberately unoptimized clipping template. The
check verifies exact source-to-bin equality, separation of different
bins, the complete cyclic source index, every surviving archive's page
on the renewed common radial, unchanged degrees at unselected WT_i,
one W corner per tetrahedron, and spherehood. W-link triangle counts
are 36,48,60 after the three stages, despite the growing ambient table.

These checks support the stated incidences; the parameter replacement
and fragment induction above supply the all-stage argument. The next
positive target is a lazy schedule which resets only the fragments
actually visited by the reverse extraction-tree traversal, while
retaining concrete access paths to the others. The real extraction tree
has increasing bin labels down its branches. Processing bins in reverse
order can dispose of descendant routing pieces after their bin data
have been frozen. A bound Q=O(m log g), together with a proved linear
row/interface budget for shortening, would be sufficient; neither lazy
access invariant nor that compression budget has been proved here.
