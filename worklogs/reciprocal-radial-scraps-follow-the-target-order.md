# The unpillowed radial sorts source scraps by their destinations

This is a scoped audit of the pending second-chart inverse for the
[private target packets](private-target-packets-and-what-the-reset-forgets.md).
It does not count general sphere triangulations. The fresh packet
construction remains a valid eighteen-tetrahedron operation.

Keep the original parameter tetrahedron on one fixed side of each
source slot, as in `ports` in the native construction. Its old face
through the working hub is an actual face throughout the operations.
At source block `d_i,p_i,t_i,e_i`, select the old faces at `p_i,t_i`.
Also select one such old face at each one-use right target `R_j`.
The paid receipt pillow is on the **KU** radial. Consequently it does
not modify the link of z. All the selected old faces, including faces
at already retired source slots, use one common physical **zU** edge
after each complete reset.

Reading these selected faces around that edge does **not** retain the
initial source order. The local reset performs the following splice:
remove the still-consecutive source pair `p_i,t_i` from the live source
bank, and put `t_i,p_i` immediately after its selected right target.
All previously retired pairs retain their order relative to that right
bank. Orientations are fixed here by the initial ring; reversing the
whole reading reverses this display.

Here is the local cyclic-word substitution, including the guards.
Write `d,p,t,e` for the source block, `a,x,c` for the left packet,
and `y` for the right target. Let A,B,C be arbitrary intervening
words of selected old face occurrences, with their current orders.
The displayed old faces are the fixed parameter-bank occurrences
used in the verifier. New receipt directions are not letters of
these old-face words. With the indicated global orientation,

```
d p t e A a x c B y C  ->  d A a B y t c x e p C.       (1)
d p t e A y B a x c C  ->  d A y e p c x t B a C.       (2)
```

Interchanging the names a and c in both sides gives the two cases
with the opposite local packet orientation. The words A,B,C are
transported without reversal. These are statements about a cyclic
word; its printed starting occurrence is d.

To obtain the substitutions, the first split cuts at p and the later
destination, and the second at t and the earlier destination. An old
face at a cut stays on the daughter containing its preceding interval
in the indicated rotation. The three daughter circles are the outer
interval, the inner interval, and the middle circle made from the
short source interval and the interval between the two targets. Each
has the appropriate new receipt direction closing its cut ends. The
KU pillow leaves this entire z-link calculation unchanged. At each
guard switch, cut the two incident rotations at that guard and
concatenate them using the two banks of the same old Kz guard. First
perform d and e with the source backup, and then a and c with the left
backup. Keeping the old occurrences and deleting the newly inserted
receipt directions gives (1) and (2). Every cut is at one of the eight
displayed old slots, so the same substitution applies to arbitrary
intervening blocks, including blocks containing older retired scraps.
The four finite local checks in the verifier retain two ordered
sentinel occurrences in each block, so they test transport orientation
as well as the distinguished slots.

After the disposable source guards and the selected left packet are
omitted, (1) removes p,t from the source bank and inserts t,p after y.
Case (2) inserts p,t after y instead. This corrects the earlier broader
claim that both local orders give the same orientation.

For the original private-packet initialization, only (1) is needed
inductively. Initially the unspent source blocks precede all left
packets, which precede the right bank. Deleting the completed source
block and selected left packet from (1) leaves every other original
slot in precisely its old cyclic order. The right target itself is
not moved. Thus that same order holds at the next request, regardless
of which unused left packet and right target are selected. In
particular the next selected left packet again precedes the next
right target in the source-rooted orientation. The previously retired
source scraps lie in A,B,C and retain their order.

Thus after requests `(ell_i,r_i)`, for `0 <= i < s`, the filtered cyclic
word is the remaining source pairs in their original order, followed
by

```
R_0 [t_i p_i if r_i = 0]
R_1 [t_i p_i if r_i = 1]
...
R_(m-1) [t_i p_i if r_i = m-1].
```

The right targets in this theorem are used once. In particular the
final common zU rotation orders the anonymous source scraps by their
**outcomes**, not by their original positions. The index i in the
display is an external name used to check the construction; the
finite role palette distinguishes p and t but does not assign i.
Forgetting that external name leaves the same displayed pattern for
every permutation of right requests.

The [native verifier](verify_reciprocal_source_scraps.py) checks both
local substitutions in both packet orientations and checks the original
initialization's identity after every stage, the common physical zU edge, both archived
receipt faces, all live common rails, the complete passive right
bank, and spherehood. Four fixtures exercise identity, reverse, and
interleaved requests, through six writes and 204 tetrahedra. These
checks verify actual face incidences, not an abstract permutation
model; the sector trace above supplies the size-independent splice
calculation. They do not certify a new lower-bound construction.

Exchanging K and z gives the corresponding statement when every paid
pillow is on zU: the common KU scraps are again target-sorted. A mixture
of the two pillow types has neither common unpillowed radial, so this
argument does not classify that construction. No additional order or
physical cross-chart registration has been supplied for the mixed
case.

The consequence for the positive search is precise: reading the
other surviving common radial is insufficient to recover source
chronology. A successful inverse must retain a further registered
incidence across charts, retain source ownership while deferring
pooling, or use a different source such as the fixed-handlebody word
loop. The eighteen-cell access theorem itself is unaffected.

Root independently reviewed the explicit substitutions and reran
the four local orientation checks and all four multi-stage fixtures
successfully. Only the displayed distinguished slots are cut;
the internal faces of A,B,C retain their orientation and adjacency,
so their arbitrary lengths do not change the substitution. In the
original initialization, deleting the consumed source and packet
from (1) preserves all remaining old-slot order. This establishes
the induction needed for the target-sorted scrap statement, while
the corrected opposite-order case (2) is kept distinct.
