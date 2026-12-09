# Repeatable diamond welds priced by their unequal hub visits

Consider any balanced binary history of fresh-station cyclic diamond
welds, with seed period p0>=4, k station alternatives per block, depth
J, and B=2^J seed balls. At a hub occurrence in a weld, read the two directions of
the selected boundary path in its positive disk. Call the occurrence
matched if they are the same station index in its two adjacent blocks.
Call every other occurrence defective; this includes a pole end of the
path. Let D be the total number of defective occurrences over the
history, counted once for the donor pair. Then there is an actual
sphere realization of the history, retaining its station-pair register,
with

    O(B p0 k + k D)

tetrahedra. The constant is absolute. In particular the donors may be
independently produced and need not have the same previous choices.
This is a repeatable relative construction. It is not a subentropy
estimate for the unrestricted history, where D can have order B p0 J.

## The maintained sector

Use the standard sectors from
[the synchronized filling](synchronized-hub-fillings.md#the-hub-adjacent-to-the-south-exit)
at every positive disk of every hub. With

    C = X * [N,U1,...,Uk,S],
    A = [N,X] union [X,S],

the sector is (C times I) with the fibres over A collapsed. Its exposed
disk consists of two copies of C joined on A. Its inner interface is
the station chain times I, with its end fibres collapsed. The sector
has O(k) cells. Compatible prism subdivisions carry every radial
station curtain as an actual union of faces. Seed sectors supply the
invariant, at O(p0 k) cost per seed.

Maintain disjoint sector interiors, with the exact positive disks
exposed and with the product fibre of every still-fresh station
available. Different positive disks may touch at their rim vertices,
but do not share open rim edges. The ambient old core beyond the inner
interfaces is retained. This is the same invariant used at the
south-exit hub in the cited construction; it does not depend on that
hub's position in the block circle.

## Matched and unmatched updates

At a matched visit, the selected trace is the double of one radial
edge [X,Uj]. Cut both donor sectors on the corresponding collapsed
product disk and exchange opposite pieces. This gives two standard
sectors with their native new positive disks and original meshes. The
face exchange introduces no tetrahedra. The used inner fibres may
coincide afterwards, but freshness ensures that no later request needs
one of those spent fibres. All unselected product fibres remain
available in their new sectors.

At a defective visit the trace still has the form

    left rim point -- X -- right rim point.

It is a simple two-edge path in the exposed disk. Its endpoints are
distinct: the two station directions belong to different projected
blocks, and a pole endpoint has a different projected edge type.
Both endpoints lie on the disk rim. No assumption that one endpoint
is a pole was used in the pillow construction.

Abandon the current sector to the old core. Attach the collapsed
interval thickening V(D) of its exposed disk D along one copy of D.
The product on the displayed path, with the endpoint fibres collapsed,
is an actual boundary-parallel curtain. Cross-sew the two donors along
these curtains. The two resulting positive disks have precisely the
native face assignments of the cyclic weld.

For each resulting positive disk D', attach a ball with boundary D'
and the desired standard inner-interface disk T, joined along their
common rim. Cone this prescribed boundary. Attach the fresh standard
sector along T. These are attachments along embedded boundary disks;
they preserve the handlebody and its boundary marking. The two added
balls and the two fresh sectors use O(k) cells per defective donor
pair. The entire construction takes place inside the hub regions.

The sector interiors at simultaneous visits are disjoint. In the
unmatched case attachments can be made one disk at a time, retaining
their shared rim vertices. Freshness provides distinct station ends
for the actual global curtain. Thus the usual cut-and-cross-sew
argument continues to give a ball at every node, with the handlebody
fillings belonging to that same ball embedding. No independent choice
of a possibly incorrect meridian slope is being made.

## Cost and inverse

Only the defective visits add cells after the seed sectors. Previous
cores are retained, and matched operations are face re-pairings of the
existing sectors. Therefore the additions total O(kD). The seed stock
and final outer cap contribute O(Bp0k).

The repairs are relative to the hub interfaces. They keep an exterior
collar containing the prepared station readout tetrahedra and their
radial paths. They do not identify distinct station bottoms. A newly
selected fresh station still has exactly the pair of upper fibres
created by its weld, and later fresh curtains avoid that recorded
station. The cyclic-distance decoder in
[the register note](cyclic-diamond-weld-decoder.md) therefore applies
unchanged, with its finite marking and chart flags. The result is a
bound on genuine sphere hosts retaining the full history register,
not only on abstract handlebody fillings.

For synchronized groups, all ordinary hubs have matched visits and
only O(B) exit defects remain. This recovers the proved O(Bk) stock
away from the northern seam. The northern discrepancies are included
literally in D; no cyclic shift of their two registries is treated as
free.

Routing independently checked the local extension. The pillow repair
requires a simple proper two-edge arc in the exposed disk, not a pole
endpoint. Rebuilding on the same prescribed rim introduces no station
permutation. Distinct endpoint projections, disjoint sector interiors,
and retention of the external witness collar are the required custody
conditions. This review does not assert a small bound on D.
