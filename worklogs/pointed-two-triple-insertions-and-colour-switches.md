# A recoverable two-triple insertion at two contour gaps

Use named pure-triple records \(y\) on the contour
\(\gamma=(0,\ldots,3m-1)\) and put \(x=\gamma y^{-1}\). In a
phase-compatible record \(y\) advances position modulo three. Its
four-colour table has reference matching \(I\) and matchings
\(P_0,P_1,P_2\) given by \(x\) on the three phases, with columns indexed
by the triples of \(y\). A sphere record is one whose table represents
\(S^3\). [Four-colour model and unmarking](recoverable-mergers-and-the-pure-triple-sphere-fraction.md#the-exact-fraction-in-two-independent-permutations)

Fix the first gap immediately before old site \(0\), and take any other
gap immediately before an old site \(t\equiv0\bmod3\). Insert
\(u_0,u_1,u_2\) in order in the first gap and \(v_0,v_1,v_2\) in the
second. Keep all old triples and add precisely
\[
                 (u_0\,v_1\,u_2),\qquad (v_0\,u_1\,v_2).
\]
Number the new contour from \(u_0\). This costs two triples, or four
tetrahedra in the direct table. The construction has a unique inverse
on named outputs. The triples containing sites \(0,1,2\) are the two
new triples. Erase them. The first retained site is the old zero and the
other run of three erased sites gives the old gap \(t\). Repeated
insertions with the newest first site as the next root can therefore be
undone in their order with a single final root.

Two triples are minimal for this kind of crossing extension. In a
phase-compatible circle delete a single triple and close up the contour,
retaining the orientations of all remaining triples. Up to an overall
shift, the three open arcs between the deleted sites receive three
different shifts of their positions modulo three. A surviving triple
continues to advance the phase exactly when its three sites receive
the same shift. This holds for all surviving triples exactly when the
deleted triple is isolated in the crossing graph. Thus single-triple
deletion from an atom with at least two triples cannot give a sphere
record, by the necessary phase condition.

## Exact topology of the modification

More generally the two gaps may have any common phase \(c\). Denote the
other two nonreference colours by \(d,e\). Let the old \(c\)-arrows
entering the selected sites be \(a\longmapsto A\) and
\(b\longmapsto B\) in column indices. Call the new columns \(U,V\) in
the order of the two displayed triples. Then \(I\) remains the identity,
\(d,e\) both act by \((U\,V)\) on their new columns, and the only changes
in \(P_c\) are the subdivisions
\[
                   a\to U\to A,\qquad b\to V\to B .
\]
Indeed \(x\) sends the \(y\)-successor of any site to its next contour
site. Applying this to the two old gap predecessors, the ends of the
two new runs and their four internal transitions gives these arrows.

**Suppose \(a,b\) lie in distinct cycles of \(P_c\).** The new table
represents the same truncated manifold as the old table with the single
replacement \(P_c\mapsto P_c(a\,b)\). To see this, the new black \(U\)
and white \(V\) are joined by colours \(d,e\). They are in different
complementary \(I,c\) circuits because subdivisions left the two old
\(P_c\)-cycles separate. Cancel this two-dipole. The \(c\)-arrow
from \(b\) now ends at \(A\), and the reference joins black \(V\) to
white \(U\). That latter pair is now a three-dipole on \(I,d,e\).
Its cancellation leaves \(a\to B\). These two moves preserve the
manifold including in the presence of nonspherical vertex links.
[Cristofori–Mulazzani, Proposition 3](https://arxiv.org/pdf/1304.5070#page=8)

This gives an explicit positive test. In a sphere input, suppose the
selected arrows lie in the same \(c,d\) circuit and in the same \(c,e\)
circuit, as well as in distinct \(I,c\) circuits. Their switch is then
a bipartite \(\rho_2\)-switch and preserves the sphere. In particular
every such partner gives a sphere by the two-triple insertion. The
conditions can be tested on the black source columns using the cycles
of \(P_d^{-1}P_c,P_e^{-1}P_c,P_c\), respectively.
[Bipartite switch theorem and circuit conventions](one-colour-sphere-switch-action.md)

Both added triangles meet both chosen gaps and cross one another. If the
old crossing graph was connected, the two gaps cannot bound a proper
interval of whole old triples. Some old triangle has a site on each
open side between the gaps and crosses a new triangle. Therefore the
new crossing graph is connected. Write \(c_m\) for the named
crossing-connected sphere records and \(b(y)\) for the number of partners
of the root passing the three circuit tests above. The pointed inverse
gives the lower recurrence
\[
                  c_{m+2}\ \ge\ \sum_{y} b(y),
\]
where the sum is over those \(c_m\) named records. One may count any
additional partners for which the exact switched table above is a
sphere. The inverse still has multiplicity one.
[Crossing components and the strict radius gap](noncrossing-factorization-of-pure-triple-sphere-records.md)

For every odd \(m\ge3\) there is a connected example with \(m-1\)
root partners. On \(m\) columns take \((I,I,T,T)\), where \(T\) is
an \(m\)-cycle, and use the nonreference identity as the root phase.
The three-step contour return on that phase is \(T^2\), hence full. The
two identity edges at any one column form a two-dipole whose cancellation
shortens the doubled cycle. This reduces to the double of one
tetrahedron and proves spherehood. The doubled cycle has no two-edge
cut, so its contour record is crossing-connected. The root has a private
\(I,c\) circuit and shares both remaining circuits with every other
column. The first insertion splits both shared circuits. Establishing
an unbounded average branching factor over enough subsequent insertions
would give an unbounded exponential rate.

## Several switches in one contour

The same topology test applies to simultaneous insertions without any
sphere assumption on the initial table. In each colour \(c\), choose
disjoint pairs of old arrow sources. Form the multigraph whose vertices
are the cycles of \(P_c\) and whose edges are the chosen pairs, joining
the cycles containing their sources. Suppose it is a forest in each
colour, so in particular it has no loops or parallel-edge cycles.
For each pair insert the two runs at its two target gaps. All target
gaps are distinct since the pairs in a colour are disjoint and the
colours are different phases. Every insertion contributes the same
private transpositions and subdivisions displayed above.

Eliminating one pair of new columns implements its old switch and
preserves the private transpositions for every other pair. The completed
switches in each colour merge precisely the old cycles joined by their
forest edges. Endpoints of every unprocessed edge therefore still lie in
different \(I,c\) circuits. Induction permits any order of elimination.
For \(k\) switches the result on \(m+2k\) columns is spherical exactly
when the original \(m\)-column table with all the indicated switches is
spherical. Its contour stays one cycle by construction. If the old
columns are marked, deleting the new ones recovers the old contour and
the new triple orientations pair its used gaps. Binary marks on
\(m+2k\) columns thus suffice to recover an entire simultaneous batch.

The companion checker constructs the enlarged and switched tetrahedron
tables independently. Through four old triples it checks all 5,352
choices of a phase-compatible named record and a same-phase pair with
the required distinct \(I,c\) circuits. Sphere recognition and integral
homology agree in every case. This includes 603 forward sphere
\(\rho_2\)-switches, 264 insertions taking a nonsphere to a sphere, and
1,473 taking a sphere to a nonsphere. It checks the pointed inverse and
crossing-connectedness directly on the contour permutations. Two-pair
batches also agree in 432 tests using one colour and 972 using two
different colours.
[Native verifier](verify_pointed_pure_triple_packets.py)
