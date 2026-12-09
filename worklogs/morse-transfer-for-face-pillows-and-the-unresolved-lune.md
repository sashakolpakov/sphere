# Face pillows and matched lunes preserve a Morse vector

This is a viability audit of the pure-insertion sphere construction. It is
not an assertion about all sphere triangulations. There is an exact native
Morse transfer for the single-face, fresh-vertex pillow and for a
two-face lune whose central edge is matched to one selected face. The
analogous claim for an arbitrary two-face 0-to-2 lune has not been proved here.
Consequently this audit does not place the full multipole construction
inside LC, 2-LC, or the endo-collapsible class.

## Single-face pillow: the matching

Work with the regular CW face poset of a generalized triangulation whose
tetrahedra have four distinct true vertices. Let F=abc be an actual
triangle between two tetrahedra. Open F and insert two tetrahedra P,Q
with vertices a,b,c,w, where w is new. The three faces wab,wac,wbc are
paired between P and Q. Their remaining faces F0,F1 are the two banks
of the original triangle. This is the two-tetrahedron single-face pillow,
not the four-tetrahedron stellar subdivision of F.

Given any acyclic matching M on the old face poset, it extends to an
acyclic matching with exactly the same number of critical cells in each
dimension. Choose F0 to be the bank adjacent to the old tetrahedron
matched with F, if there is such a tetrahedron. Otherwise choose either
bank. Represent the old cell F by F0 and keep every old matching pair.
The new pairs are

    (w,wa), (wb,wab), (wc,wac), (wbc,P), (F1,Q).

Here P is the new tetrahedron adjacent to F0, and Q is adjacent to F1.
All ten additional cells are accounted for: one vertex, three edges,
four faces, and two tetrahedra. Every displayed incidence is an actual
face incidence. The old cell F has merely been represented by one bank;
all old edges, vertices and tetrahedra retain their identities.

Check acyclicity separately in each pair of adjacent dimensions.

* A new 0/1 gradient path can leave w along wa and enter the old vertex
  a. No old matched edge can lead back to w.
* The only new 1/2 upward pairs are wb-to-wab and wc-to-wac. Their next
  edges are wa or old edges. No old matched face contains wb or wc, so
  a path that leaves these new pairs cannot return to them. Old paths
  see precisely the old triangle F when they pass through F0.
* A 2/3 path entering F1 follows Q and, if it continues through another
  upward pair, follows wbc-to-P and then exits at F0. Exits through wab
  or wac terminate at this dimension, since these faces are matched
  downward. Thus the only new passage between old parts is

        F1 -> Q -> wbc -> P -> F0.

  If F was matched with an old tetrahedron, F0 is on that tetrahedron's
  side, and this passage reproduces the old directed transition across
  F. If F was critical or matched downward, it stops at F0. Every cycle
  using old cells would therefore project to an old gradient cycle;
  the displayed new passage has no cycle by itself.

There are no other dimensions. This proves the transfer for an arbitrary
old Morse vector, not just a perfect one. It can be iterated without
changing the critical-cell inventory.

There is a header variant when an old edge ab is matched with F=abc.
One can instead replace that pair and use

    (w,wc), (wa,wac), (wb,wbc), (ab,wab), (F0,P), (F1,Q).

The old edge ab is now matched to its new w face. Every new 1/2 passage
from ab through wab, and then through wa or wb, either stops at wc or
exits along ac or bc. A continuing path projects to the old ab-to-abc
passage. The other new 1/2 pairs have
no old entry except through that passage. Both 2/3 pairs stop at faces
matched downward. This proves the same-vector claim for this variant
as well.

## Consequence for histories using only these pillows

A perfect native matching has one critical vertex and one critical
tetrahedron. It gives cellular collapsibility after removal of that
tetrahedron. Cellular collapses of these regular simplex cells pass to
their barycentric subdivisions; each old tetrahedron contributes 24
tetrahedra. Thus a sphere with a perfect native matching has a
corresponding collapsible punctured simplicial subdivision.

In particular a shellable seed such as C4*C_m stays in this class under
any sequence consisting only of the single-face pillows. This restricted
source cannot yield superexponential growth by those moves alone. This
consequence concerns the final structures, not a count of insertion
chronologies.

For the standard relation between LC and collapse of a punctured sphere,
see [Benedetti--Ziegler](https://arxiv.org/pdf/0902.0436).
Regular CW collapses and their passage to subdivisions are treated in
[Benedetti's discrete Morse paper](https://arxiv.org/pdf/1007.3175),
Section 2.4 and the subdivision discussion. Its bounded-critical-cell
enumeration theorem applies to the resulting simplicial structures.
The published exponential enumeration of 2-LC manifolds is a different
statement, due to
[Benedetti--Pavelka](https://arxiv.org/pdf/2106.12136); it is not a closure
theorem for the moves considered below.

## A matching-compatible two-face lune

Suppose a 0-to-2 move uses F=uvx and G=uvy, where u,v,x,y are distinct,
and the old matching contains (e,F) for the actual central edge e=uv.
Then the same Morse vector is again available after the move.

Write e0,e1 for the two uv daughters; Fi,Gi are their respective banks
of the two cut triangles. The new tetrahedra P,Q have faces

    P: F0,G0,H,I;       Q: F1,G1,H,I,
    H=uxy;             I=vxy.

Their common internal faces H,I use the new physical edge f=xy. Choose
the P/G0 side to be adjacent to the old tetrahedron matched with G, if
there is one. If G is not matched upward, either side can be chosen.
Retain all old pairs, representing e,F,G by e0,F0,G0. Add

    (e1,F1), (f,H), (I,P), (G1,Q).

These are the four additional pairs required by the changes of two edges,
four faces and two tetrahedra. Every old matching incidence remains
valid. In particular the only old pair using e was (e,F); incident old
faces other than F can be distributed between e0 and e1 without changing
their own matching partners.

There are no new 0/1 pairs. In dimension 1/2, both e0-to-F0 and
e1-to-F1 project to the old e-to-F step. A path leaves Fi along ux or
vx, never along the other uv daughter, so a closed path involving old
edges would project to a nontrivial old gradient cycle. The only other
new upward pair is f-to-H. No old face contains f, and I is paired
upward with P; therefore a 1/2 path leaving f cannot return to it.

In dimension 2/3, the only new passage connecting old portions is

    G1 -> Q -> I -> P -> G0.

Exits at either Fi or H stop at that dimension because those faces are
matched downward. The choice of G0 makes the displayed passage reproduce
the old G transition when G was matched upward. Otherwise it ends there.
Thus it cannot introduce a gradient cycle. This proves the conditional
transfer.

Both daughters are now matched with their respective F banks. Hence a
fixed-header sequence of pair pillows can retain this certificate:
whenever one selected face is the header mate of the chosen physical
central edge, the new daughters inherit header mates. This is a genuine
all-stage invariant for that restricted protocol.

Combining this with the header variant of the face pillow proves a
multi-face version. If one selected face of a star slit is the Morse
mate of its central physical edge, first insert the face pillow there,
making the new receipt w the header. Add the other selected star faces
one at a time by lunes between their lookups and the current w header.
Every actual daughter has that header as its mate. Thus the full star
slit preserves the Morse vector and ends with every central-edge
daughter matched to its w face. This uses the actual native
[star factorization](two-cell-class-tethers-and-tree-slit-successors.md),
not an assumed collapse of an abstract cut disk.

## A matched directory can transport its header

There is a useful variant involving two old matching pairs. Suppose the
physical lookup rail AG is matched with F=AGM and a destination rail AH
is matched with G=AGH. All four true names A,G,H,M are distinct, and the
two selected faces use that same physical AG. The ordinary lookup pillow
creates HM and its AHM face, using the unchanged AM and AH directions.
It admits the matching

    (AG0,F0), (AG1,F1), (AH,AHM), (HM,GHM),
    (G0,P), (G1,Q),

in place of the two old pairs, while all other old pairs stay fixed.
Here the banks with index i belong to the corresponding new tetrahedron.
The increase of four pairs is again the correct cell inventory.

The destination AH is now matched with its new M lookup, not its former
parent junction. This is precisely the header update needed by a
directory whose parent junctions are actually part of its Morse matching.

The new 1/2 paths from the AG daughters project to AG-to-AGM. From AH,
the path through AHM either exits along AM or continues through HM-to-GHM
and exits at GH or GM. These possibilities project to old paths from
AH through AGH, optionally continuing through AG-to-AGM. The new HM
edge can be entered only through this new AH passage, so a new cycle
would project to an old one. In dimension 2/3, both G banks are paired
with their respective new tetrahedra and all their other faces are
matched downward. There is no new continuation into another old part.
No 0/1 pair changes. The Morse vector is therefore preserved.

This variant was proposed by the words agent and independently checked
by the routing agent. It proves repeated header propagation in a
Morse-compatible directory. It does not make an arbitrary pair of
input lookups compatible with a prescribed matching.

## Why this does not yet cover an arbitrary two-face move

For a lune at actual triangles uvx and uvy, with u,v,x,y distinct,
the old physical uv edge is replaced by two different physical uv
edges. Each cut triangle also acquires two banks. The new tetrahedra
are uvxy, paired along uxy and vxy, and the new core is xy. Old
tetrahedra remain, but they can now meet different uv daughters.

This destroys the key simplification in the single-face proof: there is
no unchanged old edge poset with just one old triangle represented by
a bank. An old matching using uv or either selected triangle must be
replaced compatibly with the assignments of all incident old faces to
the two daughters. Merely declaring one daughter to be the old edge
does not retain all those incidences.

The matching-compatible proof above resolves this when the central edge
is paired with a selected face; it does not supply such a pair for an
arbitrary chosen lookup. Nor can one coarsen uvx union uvy to one quadrilateral as a global cell
operation: the central edge uv has other incident triangles. Its removal
would change their boundaries. Such a coarsening could be legitimate at
a particular collapse stage after the required side sectors have gone,
but that requires a verified collapse order. No unconditional choice of
a matching with the required pair is claimed here.

The relative-ball proof of a lune certifies the underlying manifold.
It does not itself produce a collapse, an LC opening, or a 2-LC opening.
Likewise a common refinement between the two local balls is not by
itself a uniform bounded-subdivision theorem for an arbitrarily long
history. Those are distinct obligations.

The remaining precise question is whether every such lune starting from
a perfect native matching admits some perfect matching after the move,
or whether a uniform subdivision or a 2-LC construction supplies a
weaker substitute. Neither a general proof nor a counterexample has
been established in this audit. In particular stronger operations or
contractions have not been proved necessary for the multipole route.

The words agent independently checked the matching-compatible lune,
including the choice of the G0 bank and projection of paths in all
three adjacent dimensions. No claim here relies on a numerical search
for a low Morse vector.

## Native incidence verification

[verify_morse_transfer_for_pillows.py](verify_morse_transfer_for_pillows.py)
checks the displayed matchings against actual Regina face tables. Its
seed is the simplicial boundary of a 4-simplex, with perfect matchings
rooted at each of its five vertices. It also makes selected faces critical
to test the alternate bank cases. For the two-old-pair transport it builds
the specified rooted edge tree, a literal triangle-propagation matching,
and a complementary dual-tree matching.

The run checked 100 single-face cases, 120 matched-lune cases, 30
new-header face cases, and 120 directory-transport cases. In all 370 cases
every matching incidence was valid, the entire directed Hasse graph was
acyclic, the critical vector was unchanged, and the resulting native table
was valid and recognized as S^3. These tests verify the claimed local
transfers, not all matchings on the seed and not arbitrary unmatched
lune moves.

    PYTHONPATH=/tmp/tetra-regina-runtime python3 \
        worklogs/verify_morse_transfer_for_pillows.py
