# Interleaved register resets and private r-way writes

The slots and their physical face occurrences are those of
[the opposite-edge register](opposite-edge-subset-registers.md). A common
working chart means the same actual KU and zU edges, and likewise the
same actual Kb and zb edges. Equality of true endpoint names alone is
not this invariant.

## An all-size write retaining one receipt

Reserve disjoint consecutive triples (d_i^-, p_i, d_i^+) in the live
material circle. Their middle slots are fresh sources and their outer
slots are expendable guards. Fix one destination q outside these triples;
q can have been used by earlier writes. For any r >= 2 choose r-1 fresh
source triples. There is a sphere-preserving write that adds exactly

    2r + 4(r-1) = 6r-4

tetrahedra. It creates one true receipt w with faces Kzw on all r selected
physical edges p_1,...,p_(r-1),q. All these incidences survive the reset.
The destination and every untouched triple again have both common working
charts. Each used source lies on its own detached material circle; the
live circle retains the original cyclic order of its remaining slots.

Here is the complete reset induction. Split U on the r selected slot
occurrences, adding 2r tetrahedra. Their cyclic order divides U into r
sector hubs. Regard these hubs as the vertices of a cycle whose edges
are the r selected slots: a slot separates its two adjacent sector hubs.
The r-1 source slots, with q omitted, are a spanning tree of this cycle
(for r=2 the two cycle edges are parallel).

For each source p_i, split the current working b on its two guards,
adding four tetrahedra. Keep the long-side b daughter as the working b;
its other daughter owns the short interval containing p_i. The fresh
opposite centre v_i has a face on each actual guard edge. Switch these
two faces with the old U faces on those same guard edges. Before this
pair of switches, the two old U tips belong to the components at the
ends of the still-unprocessed source edge in the above tree. They are
different true vertices: a forest contraction cannot have identified
the endpoints of an unused tree edge. The first switch merges v_i with
one endpoint and the second with the other. Both switches therefore
have distinct tips and are the complementary disk identifications of
[the native local lemma](simultaneous-station-stars.md#a-complementary-disk-identification).
Each switch identifies both corresponding radial pairs, not merely the
true U names. After all source edges have been processed, every old U
sector has one common KU edge and one common zU edge.

The same two-switch material table as in the two-source write closes
the old short interval through p_i by the new short-side opposite edge
v_i b_i. The long-side opposite edge closes its complement. Unused
triples remain intact, q remains on the long circle, and the next guard
pair still has the required b chart. No operation opens a Kzw face:
all opened faces are at fresh guards, whereas w uses selected middles
and q. Previous receipt incidences likewise survive. This proves the
claim for arbitrarily many such writes, at total added cost
sum_j (6r_j-4). It supplies no original ordinal or external class name
for the detached sources.

The tree argument also explains a bookkeeping issue in a native
implementation. Fix a guard's old U incidence before merging. After a
merge, a previously merged donor can appear at a later guard through
the new centre's face; searching by true name then need not select a
unique old occurrence.

## A complete reset consumes the receipt

There is a different legal operation in the pure doubled ring. In cyclic
order write the selected q slots and interleaved guards as

    q_i, A_i, g_i, B_i, q_(i+1),

where A_i and B_i are arbitrary intervening blocks and indices are cyclic.
Split U at all q_i, producing sector hubs U_i and centre w. Independently
split b at all g_i, producing sector hubs b_i and centre v. Each guard
belongs to one distinct U sector. Switching v with that sector at every
g_i merges all U sectors and both of their working radials. Only the
guard edges split. Each q_i still carries both its Kzw face and the
face at its distinct b-sector. Switching those two faces at every q_i
then merges w with all b sectors and both b radials. The q switches
split only q edges. Every tip pair is distinct when used.

Consequently the bare operation introduces no genus and restores both
working charts. Starting with n slots, its result is precisely a doubled
ring with n+2r slots and 2n+4r tetrahedra. The selected receipt has become
the working b vertex and no longer records a separate subset.

There is an explicit physical order calculation. Denote by q_i^R the
daughter adjacent to A_i and by q_i^L the daughter adjacent to B_(i-1);
define g_i^L and g_i^R analogously. The original intervals persist as

    q_i^R -- A_i -- g_i^L,
    g_i^R -- B_i -- q_(i+1)^L.

The new U-cone opposite edges join q_i^R to q_(i+1)^L. The new b-cone
opposite edges join g_(i-1)^R to g_i^L. One resulting circle therefore
reads

    q_i^R, A_i, g_i^L, g_(i-1)^R, B_(i-1),
    q_i^L, q_(i-1)^R, A_(i-1), ... .

The index decreases on each step of this substitution, so it visits
every interval block and gives one circle. It generally changes the
old material order. The native check below verifies the sphere moves
and the resulting doubled-ring isomorphism, not just endpoint names.

## The elementary stellar copy restores only one radial

After the guard switches, stellar-subdivide the common Kw edge at a
fresh vertex t. In the pure r-way chart its degree is 2r, so the extra
cost is 2r. Each receipt face K z_i w becomes K z_i t and t z_i w. Use
t, instead of w, for the q switches against the b sectors.

All q switches are legal and the true receipt w survives. The Kt edge
is common, so the switches reunite all Kb radials. There are, however,
r different physical zt edges: these are the r z stations on the old
link of Kw. The q_i switch merges its zt edge with the zb edge of just
one b sector. Those sectors were distinct and no other move joins the
different zt edges. Thus the final working vertex has one K radial and
exactly r z radials on the surviving interval blocks. The common U
chart survives. This copy is not a complete two-sided reset.

A narrower planar restriction explains why simply duplicating the old
receipt at the same pole cannot fix this. If distinct true hubs U,w,t
each had a common physical edge to K and a face on each of r distinct
Kz slots, lk(K) would contain K_(3,r). For r>=3 this is impossible in a
two-sphere. The stellar copy removes Kw, so it does not violate this
restriction. A receipt kept outside both lookup poles is not excluded
by this observation and remains a separate constructive question.

## Reproducible local check

[verify_interleaved_two_hub_reset.py](verify_interleaved_two_hub_reset.py)
checks arities 2, 3, and 4 with unequal intervening block lengths, with
and without the stellar copy. It requires validity and exact sphere
recognition after every switch, checks actual radial edge identities,
and compares the bare result with the corresponding doubled ring by
isomorphism signature. All six fixtures pass. This is a check of the
displayed local templates; the arbitrary-arity and repeated-write
claims use the parameter arguments above.
