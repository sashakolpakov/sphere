# Persistent source trees through a complete temporal split

The repeatable twelve-cell split in
[distributed source fans](distributed-source-fans-through-a-temporal-graft.md)
admits a complete temporal transport theorem, even when its existing
source owners already have exterior ancestry records. This strengthens
the earlier uncut-chip calculation. It does not perform the subsequent
spatial rejoining of the two temporal classes.

## Hypotheses and cost

Start with an open two-sheet working chart on an embedded fine interval
I, with transverse paths A--W+--B and C--W---B. On disjoint chip
intervals J=[x,y], replace the B-side base disk by

    D_J = m_J*J union B m_J x union B m_J y.

Use the persistent two-bank state: the banks have the same actual fine
faces m_J*J, while their cap faces may meet earlier fixed archives.
Their Bm_J or Bz rays need not be the same physical edges. On each
individual bank the working cap and fine triangles form an embedded
disk D with the boundary of B*I. Prior owner-tree records lie outside
the working tip cones or on their explicit boundary. Distinct pole,
owner and fine-station roles and the open-chart endpoint hypotheses
are required.

Choose q>=1 consecutive nonempty coarse intervals in I for the
[ordinary alternating temporal split](open-strip-alternating-hub-split.md).
Let s count their interior boundaries strictly inside current chips.
Then s<=q-1. First split at these sites by the twelve-cell operation.
Every resulting chip is contained in one coarse interval.

There is a temporal replacement on both banks preserving the old
archive, every old physical source-tree and pivot edge, and the fine
order, with tetrahedron surplus

    12s + 8q + 16.

The second term is exactly the ordinary two-bank temporal cost. No
term depends on the number of uncut chips, their widths, or their
number of ancestors. Each output chip has the same owner and fine
disk, with its working tip changed to the appropriate new temporal
class. Its bank-private B cap maps retain their old exterior faces.

## The per-bank disk and relative conjugation

Initially each D_J is a disk triangulation of B*J with unchanged
boundary. Different chip interiors are disjoint; they adjoin along
the old Bx or By seam occurrences. A source split replaces one such
disk by its two child fans and B caps on each bank. The children
share Bz within that bank, and retain the old Bx and By seams.
The old owner leaves the disk interior and lies in the exterior
archive. Induction gives an embedded D on each bank, without
identifying the banks' separate Bz diagonals.

For each chip choose a PL disk homeomorphism f_J:B*J -> D_J fixing
the boundary pointwise. The map need not be simplicial on the initial
triangulations; it certifies the topology of the explicit input and
output triangulations. On the ordinary input, extend f_J over the
old tip cone W*(B*J), fixing its lateral boundary. The resulting map
identifies the ordinary input ball with the chip-augmented input.
Different chip cones have disjoint tetrahedron interiors and agree
on shared boundary sides.

On the ordinary output, every fine triangle of B*J is coned from
the one new class tip of its coarse interval. Extra temporal cap
cells meet interval ends, not the interior of the B-side base.
Extend the same f_J over this new tip cone. The lateral boundary
maps agree with the unchanged temporal cap cells, so this gives
the corresponding augmented output ball.

The ordinary input and output balls have a homeomorphism relative
to their entire boundary, including B*I. Conjugating it by these
cone extensions gives a homeomorphism of the augmented balls which
is the identity on each actual D_J and on the rest of the exterior
boundary. In particular it fixes the attachment maps of old archive
tetrahedra, including ones containing an owner-tree edge.

Apply this separately to the two banks. Their intersections need
contain only the base faces and edge germs that are actually shared.
Both relative homeomorphisms fix their respective complete base
disks, so they agree on every such intersection. No new identification
of Bz rays is used. All old exterior maps can therefore be reinstated,
proving sphere preservation in an exterior satisfying the hypotheses.

## Accounting and source inverse

For c chips after the preliminary splits, inserting all D_J adds
2c tip-cone tetrahedra per bank, on both input and output. These
surpluses cancel. The ordinary per-bank cost is 4q+8, hence 8q+16
for both banks. Preliminary splits cost 12s. Earlier archive cells
are identical on both sides and likewise cancel.

The [inorder source decoder](distributed-source-fans-through-a-temporal-graft.md)
still applies: tree edges and pivot witnesses are fixed, and every
terminal chip retains its fine chain and end roles. Finite marks can
follow those same occurrences. Independently named original roots
remain explicitly priced. The new ordinary temporal archive incidences
at coarse stations also survive the cone substitution, which fixes
the chip boundary.

An event attached to a source pivot can thus still be located in its
original root and source order after this temporal step. This does not
assign a clock depth to every event or verify the full clock program's
additional readout hypotheses. The next spatial merger requires common
physical backing rays; constructing that interface while retaining
the source records remains open.

Root derived the conjugation and cost calculation. The geometry agent
independently audited the per-bank disk induction, exterior ancestry
custody, cancellation of 2c cells per bank, and agreement on the banks'
actual shared faces. This is an all-size relative construction proof;
no finite growth experiment is used.
