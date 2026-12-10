# Linear sphere fillings from planar matching covers of the one-sided block

This gives a geometric sufficient condition for the one-block seed in
[the asymmetric-slope note](one-asymmetric-slope-on-a-nonorientable-mirrored-handlebody.md).
It allows arbitrary numbers of orbits of the second generator and a
linear surplus of graph edges over a tree. Its source consists of planar
maps, so it supplies no superexponential count.

Use the seed face maps \((01)\) on faces \(0,1\) and \((01)(23)\) on
faces \(2,3\). The dual generators are \(a,b\), with orientation
characters zero and one. Its seams have words

\[
                    a,\qquad b,\qquad w=ab^{-1}ab.
\]

Let \(A,B\) be a transitive action on \(d=2e\) sheets, with \(A\) a
fixed-point-free involution. Products below act right to left. The
permutation of the mixed seam, read as a path from left to right, is

\[
                    W=BAB^{-1}A.
\]

Form the signed ribbon graph \(G\) whose vertices are the cycles of
\(B\), whose incident dart order is their \(B\)-order, and whose edges
are the pairs of \(A\). Give every edge band a twist. Suppose capping
its boundary circles produces a sphere.

Then the cover table has an \(O(d)\)-tetrahedron sphere filling with a
finite-palette record of the table. If \(o\) is the number of odd
\(B\)-cycles, the construction leaves exactly these \(o\) one-sided
cusps for asymmetric filling. The integer \(o\) is even. On these
specified cusps all \(2^o\) choices of their two canonical asymmetric
slopes give a sphere. For \(o=0\) every filling used is invariant and
the covered half is orientable.

## The face walks and their physical handles

The graph is connected by transitivity. Write \(v=c(B)\). To compute
its faces, use oriented dart states \((i,+),(i,-)\). Crossing an edge
applies \(A\) and reverses the sign. Turning at a vertex applies \(B\)
or \(B^{-1}\), according to that sign. Two successive boundary steps
on the positive states act by \(W\). The two orientations of each
actual boundary circle correspond to two \(W\)-orbits, exchanged by
\(A\). Consequently

\[
              f=\frac{c(W)}2,\qquad v-e+f=2.             \tag{1}
\]

For an orbit of \(W\), its literal mixed-seam word contains, for every
visited sheet \(i\), the two \(a\)-handles indexed by
\(i\) and \(B^{-1}Ai\). These are exactly the successive edges of
the corresponding signed face walk. Its intervening passages are
\(b\)-handles in the corresponding vertex cycles.

Every lifted \(a\)-seam runs once through the two different directed
handles belonging to one pair \(\{i,Ai\}\). Its ordinary 2-handle
cancels one of them. The other becomes a single edge handle of \(G\).
This local bigon cancellation replaces an occurrence of the deleted
handle by the inverse passage through the retained one. It introduces
no passage through a different edge handle. All \(b\)-handles remain
material. Thus the face-edge incidences just described hold on the
post-cancellation physical chart.

Choose a spanning tree \(T\) in \(G\). In the original dual graph,
open each \(B\)-cycle at one of its handles and use the remaining
cycle paths together with one retained \(a\)-handle for each edge of
\(T\) as the 0/1-handle spanning tree. After the bigon cancellations
the remaining 1-handles are:

* one \(b\)-pivot for each vertex of \(G\)
* one \(a\)-pivot for each edge outside \(T\)

Each \(b\)-seam crosses its own \(b\)-pivot once, no other
\(b\)-pivot, and no \(a\)-pivot. Its orientation character is the
parity of the length of its original \(B\)-cycle.

## A literal triangular cancellation

Since the signed map is a sphere, the edges outside \(T\) form a
spanning tree in its dual face graph. Root that tree at one omitted
face. For every other face choose either of its two mixed-seam
orientations and pair that seam with the edge towards its parent face.
Process these faces outward from the root.

The selected seam crosses its paired physical \(a\)-pivot exactly
once. Every later selected seam avoids this pivot. Indeed its only
other face incidence belongs to the already processed parent, or to
the omitted root. All \(b\)-seams avoid the pivot as well. Ordinary
1/2-handle cancellation therefore applies successively, without any
free reduction of the incidence words and without sliding a later
attaching curve over a cancelled handle. The same literal criterion
is used in the
[rectangle-peeling construction](rectangle-peeling-sphere-fillings-in-the-borromean-commutator-cover.md#a-geometric-triangular-basis-criterion).

There are \(f-1=e-v+1\) such cancellations. The surviving half is a
handlebody with the \(v\) separate \(b\)-pivots. The disjoint seam
curves still cross their respective pivots once and avoid all others.
Their arcs in the remaining 0-ball can be straightened while retaining
these disjoint passages. This is a boundary connected sum of \(v\)
disk bundles over circles, with the marked \(b\)-seam in each summand.
A summand is twisted exactly when its \(B\)-cycle has odd length.

Cancel the even \(b\)-pivots by their ordinary two-sided seam
2-handles. The remaining half is a boundary connected sum of \(o\)
twisted disk bundles. When \(o=0\) it is a ball. There have been

\[
                  e+(f-1)+(v-o)=d+1-o
\]

ordinary 1/2 cancellations. The parity statement for \(o\) follows
also from the sum \(d\) of all \(B\)-cycle lengths being even.

## Mirroring, slopes and cost

In the oriented mirror, a separating disk of a boundary connected sum
has two orientation-cover lifts. Their boundary circles are identified
in the regular mirror patch, producing a separating sphere. Its two
sides are the mirrors of the two summands, with a ball removed from
each. The partial mirror is therefore the connected sum of \(o\)
solid tori when \(o>0\). Each has one remaining one-sided cusp. For
\(o=0\) the mirror of the ball is already \(S^3\).

On each of these solid tori either of the two common distance-one
neighbours of the mirror eigen-slopes gives \(S^3\), by the
[one-sided cusp calculation](one-asymmetric-slope-on-a-nonorientable-mirrored-handlebody.md#the-symmetry-and-the-last-solid-torus).
These choices are independent on the connected-sum factors. Every
unselected mixed seam is restored by its transverse invariant filling.

All chosen ordinary compressions use longitudinal eigen-slopes on
the original lifted seam grids. All other invariant fillings and all
canonical asymmetric fillings are short in those same grids. Their
total grid size is \(O(d)\), since the sum of lifted edge degrees is
\(6d\). The resulting sphere triangulation costs \(O(d)\). The
handle cancellations certify topology and do not require meshing their
intermediate states.

## Source record and scope

The action up to simultaneous sheet relabelling is exactly the graph
with its edge pairing and its cyclic \(B\)-orders. In the planar
case the underlying graph is bipartite. Reversing the cyclic orders
at one vertex colour turns the signed map into an ordinary oriented
plane bipartite map. The choice of the two vertex colours is global.
Conversely such a map gives the action. Root choices cost at most
\(d\) if a rooted source is used.

Even without base-face roles, a simplicial face covering of a connected
table to this fixed one-tetrahedron seed is determined by the image of
one ordered tetrahedron. There are at most 24 such images, and all
other images propagate uniquely across paired faces. Thus forgetting
the covering map loses at most a factor 24. Marking filling cores
recovers the unlabelled table by the CFMP inverse cited in the main
note. The core marking is a linear-size record.
The \(2^o\) slope choices above are choices on specified cusps. They
are not asserted to give \(2^o\) unmarked manifolds or different
unmarked sphere triangulations.

This source includes planar graphs with a linear number of cotree
edges, beyond a tree of cyclic covers. Its map count remains
exponential. The outstanding enrichment is to replace the matching
action \(A\) while retaining a comparably short literal cancellation
certificate.

## A precise extension beyond involutions

There is a useful exact cut-and-join operation on arbitrary actions,
with a permanent sufficient condition for several operations. Choose
an old sheet \(x\), add a fresh sheet \(z\), replace the \(A\)-arrow
\(x\longmapsto Ax\) by \(x\longmapsto z\longmapsto Ax\), and fix \(z\)
under \(B\). Set \(u=A^{-1}Bx\). If \(u\ne x\), the mixed return changes
only as follows:

\[
 W'(x)=W(u),\qquad W'(u)=z,\qquad W'(z)=W(x).
\]

If \(u=x\), the old \(W\) remains unchanged and \(z\) is a new fixed
point. Thus a pair \(x,u\) on the same old \(W\)-cycle splits that
cycle. A pair on different cycles joins them. This follows directly
by substitution in \(W'=B'A'B'^{-1}A'\).

For the cut surface let \(C=BAB^{-1}\), and let \(h\) be the number
of \(\langle A,C\rangle\)-orbits. Its total genus is

\[
 G=h+\frac{d-c(W)}2-c(A).
\]

The new \(C'\) inserts the same sheet \(z\) into the arrow
\(Bx\longmapsto BAx\). Hence the old cut components either remain
separate or the components containing \(x\) and \(Bx\) merge. Write
\(m=1\) in the latter case and \(m=0\) otherwise. If
\(\delta=c(W')-c(W)\), then

\[
                  G'=G-m+\frac{1-\delta}{2}.             \tag{2}
\]

In particular a splitting insertion never raises \(G\). Starting
with \(G=0\), every splitting insertion preserves \(G=0\) and preserves
the rank of the free quotient obtained by killing the \(a,w\) seams.
It adds one one-sided \(b\)-cusp. This is a statement about the actual
cut surfaces and their group quotient. It does not certify a sphere
filling after an arbitrary insertion.

Here is a simultaneous condition which is unaffected by processing
order. Choose old sites \(x\) such that all endpoints of the pairs
\(\{x,A^{-1}Bx\}\) are distinct. Put each pair on its original
\(W\)-cycle, and require that the resulting chords are noncrossing on
each cycle. Insert one new \(B\)-fixed sheet at each chosen \(x\).
Every operation splits in every processing order. Indeed none of the
other operations changes \(A^{-1}Bx\), since its old preimage is not
another chosen site. Cutting a circle at a noncrossing chord leaves
the two endpoints of every remaining chord together on one daughter
circle. Induction proves the claim. The endpoint actions themselves
are independent of processing order.

If the original \(B\) has no fixed points, its old and inserted sheets
are distinguished by this property, and suppressing the inserted
sheets from the \(A\)-cycles recovers the original action. This gives
a precise data-preserving extension beyond matching \(A\). The
missing additional condition is a simultaneous geometric primitive
system among the new and old \(b\)-seams. Initial eligibility of many
separate splits is insufficient for that condition. No growing
entropy gain from these insertions is claimed.

## Check

Run:

```sh
python3 -B worklogs/verify_planar_matching_shadow_fillings.py
```

The standard-library checker uses the actual seam words, checks the
signed-map face pairing, and verifies the triangular pivots after the
literal bigon cancellations. It exhausts the fixed matching and all
second permutations through degree six, then uses fixed samples in
degrees eight, ten and twelve. It also checks the distinct remaining
\(b\)-pivots and odd-cusp count. This passes on 117 planar actions
among 870 transitive actions. A separate test passes 2,717 insertion
identities and genus changes, and 271 noncrossing batches in all
774 processing orders. It checks suppression of the new fixed sheets
when the source \(B\) has no fixed points.

The checker does not run a Dehn-filling or sphere-recognition census.
The physical handle-incidence argument and the mirror splitting-sphere
argument were independently reviewed by Words.
