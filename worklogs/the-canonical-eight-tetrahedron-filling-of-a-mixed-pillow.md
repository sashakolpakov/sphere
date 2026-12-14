# The canonical eight-tetrahedron filling of a mixed pillow

Two triangular faces of an orientable closed face-pairing table have formal corners
\(F_i=(O_i,S,D)\). They share the physical edge \(SD\). The three formal
vertices \(O_0,O_1,S\) have material vertex \(X\), distinct from \(D\).
Suppose the two carrier edges \(O_iS\), the two outer arms \(O_iD\), and
\(SD\) are five distinct true edges, and the four banks of the two faces are
distinct facet occurrences. Choose their signs so that one interval of the
oriented edge link of \(SD\) runs from bank \(0+\) to \(1-\), the other from
\(0-\) to \(1+\). Require also that the three formal vertex sectors at
\(X\) have disjoint embedded images in its sphere link. These are the two
single-edge arcs at the \(O_i\) and the two-edge arc at \(S\) through
the shared \(SD\) direction. At \(D\) the two faces give an embedded
two-edge arc. These conditions allow corner pinches while keeping the formal
quadrilateral locally two-sided.

**Relative filling lemma.** The mixed pillow has an eight-tetrahedron canonical
closure that preserves the ambient PL manifold. Both old true carrier loops and
both outer arms retain all their old occurrences. The shared edge \(SD\) splits
along the two indicated angular intervals. The two raw pillow tetrahedra still
share the new true loop \(DD\).

**Proof.** Label each of the two raw tetrahedra \((O,S,D_0,D_1)\),
numbered \(0,1,2,3\) within each tetrahedron. Glue the two copies identically
on facets 0 and 1. On facet 3 match copies 0 and 1 to \(F_0^+,F_0^-\),
respectively. On facet 2 match them to \(F_1^-,F_1^+\), with their three
formal corners in the stated order. In the link of \(X\) take the single
sector on facet 0 at corner 1, directed from 2 to 3. It closes because the
two \(SD\) arms agree. Fill it with the two cones on a one-edge fan disk.
Next fill the two-sector contour lying on facets 2 of copies 0 and 1,
respectively, at corner 0, with directions \(1\to3\) and \(3\to1\).
The resulting patch uses two raw tetrahedra and six filling tetrahedra.
Every gluing specified in these two fillings depends only on the four named
banks. Reversing ambient orientation interchanges the two sides of each fan
disk and amounts to relabelling its cone tetrahedra.

Here is the full relative boundary certificate. Edge numbers are local to the
eight-cell patch. The second and third columns determine its entire attaching
map, including which copy of the diagonal each bank uses.

| Original bank | Vertex numbers in order \((O_i,S,D)\) | Edge numbers in order \((O_iS,O_iD,SD)\) |
| --- | --- | --- |
| \(0+\) | 0, 1, 2 | 0, 1, 3 |
| \(0-\) | 0, 1, 2 | 0, 1, 5 |
| \(1+\) | 5, 1, 2 | 12, 13, 5 |
| \(1-\) | 5, 1, 2 | 12, 13, 3 |

The relative patch, with the four banks left unglued, has isomorphism
signature `iHrMHrQbddfghhaaaagag`. In the numbering of the replay the
following six internal moves reduce it to the two-tetrahedron ball `cHaba`
while preserving its four boundary facets. Apply 2–3 at triangle 2, 3–2 at
edge 2, vertex 2–0 at vertex 5, edge 2–0 at edge 10, 2–3 at triangle 3,
and 4–1 at vertex 3, taking the current index at each step. The table
exhibits two copies of the formal quadrilateral with their boundary circles
identified. Relative to these marked hemispheres, the ball therefore
thickens the original disk. At repeated material corners the disjoint link
sectors permit simultaneous small collars, which gives the same PL insertion
after the corners are identified. The displayed edge numbers give the claimed
statements about the old edges. ∎

The local new edge is a loop based at a single material vertex \(D\).
Publishing independently readable endpoints requires an additional operation
that separates the two occurrences of \(D\). Such an operation can also
split an old working edge. The relative lemma gives the exact boundary
data against which a proposed publication operation can be tested.

There is a restriction on lifting the next fold through the interior of this ball.
The two boundary copies of $SD$ form a circle. A properly embedded disk spanning
that circle separates the ball. The open $DD$ edge lies entirely in the interior
of the ball. If it misses the disk, it lies in one component of the complement,
so its two germs at $D$ approach the same side of the disk. Consequently, if a
proposed fold meets the ball only in such a proper disk and misses the open
$DD$ edge, splitting $D$ along that fold leaves both ends of this edge on one
daughter. Producing an edge between daughters requires a different intersection
with the ball or an additional change to the recorded path.

The replay reconstructs the patch from the mixed pillow and the two actual
fan fillings, validates the relative move certificate, and independently checks
every old edge and vertex occurrence in a closed sphere containing the chart.
[Verifier](verify_canonical_mixed_pillow.py)

## The closure that preserves all working edges

In the publication fixture there is a second pair of fillings after the
four-face fold. For clarity, write \(O,S,D\) for the three corner positions of
an old stamped bank, and write \((c;a,b)\) for the sector at corner \(c\)
directed from \(a\) to \(b\). The first cap has the three sectors
\((1;0,2)\) on raw copy 1, facet 3;
\((1;2,3)\) on raw copy 0, facet 0; and
\((S;D,O)\) on old bank \(1-\).
The second cap has \((O;S,D)\) on old bank \(0-\) and
\((0;2,1)\) on raw copy 0, facet 3.
These two charts avoid \(q\). On the 351 original tetrahedra the resulting
equivalence relations on all vertex corners and edge occurrences are exactly
those obtained by the four-face fold alone.

The twelve tetrahedra of the raw pillow and both caps, with their four
exterior facets detached, have signature `mHrMvLAPIibddhijkilllaaacfaabafb`.
They form a connected orientable 3-manifold with two spherical two-triangle
boundary components and a fundamental-group presentation with zero generators.
Capping the two spheres gives a simply connected closed 3-manifold.
Poincaré and Schoenflies identify the original relative patch as
\(S^2\times I\). The closed fixture has the single prime summand
\(S^1\times S^2\).

The two ends of the new physical \(D_0D_1\) edge belong to different
boundary spheres of this patch. Its interior is internal to the patch.
Consequently the mid-sphere evaluates to \(\pm1\) on any cycle that uses
this edge once and closes entirely outside the patch. In particular this
applies when the edges from the two numbered guards to the two published
vertices were printed before insertion and the return path runs in the old
register. Such a cycle cannot be disjoint from any representative of the
waist class.
