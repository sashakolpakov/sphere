# A fixed carried tip can make arbitrarily many native grid handoffs

Start with the simplicial sphere `C_q*C_q`, `q>=5`. Write its tetrahedra as

    T(i,j) = a_i a_(i+1) b_j b_(j+1),

with indices modulo q. Fix the carried tip `b_k`. All original tetrahedra
remain throughout. An original face **bank** means a specified face of a
specified original tetrahedron, even if its old mate has been replaced.

This gives an all-size legal clock walk. It does not yet supply a growing
entropy-to-size ratio: the choices on high rails remain constrained by their
actual physical fragments.

## One round and its exact physical compatibility

Suppose a current physical `a_i a_(i+1)` rail has a carried-tip face and the
original face bank `a_i a_(i+1) b_j` of `T(i,j)`. Require
`j != k,k-1`, so `b_k,b_j,b_(j+1)` are distinct.

1. Pillow on this rail between those faces. It creates `b_k b_j` and a new
   internal face `a_i b_j b_k`.
2. On the physical `a_i b_j` in that new face, pillow between it and the
   original bank `a_i b_j b_(j+1)` of the **same** `T(i,j)`. It creates
   `b_k b_(j+1)` and a new internal face `b_j b_(j+1) b_k`.
3. Choose an original bank `a_l b_j b_(j+1)` of `T(l,j)` on that actual high
   `b_j b_(j+1)` rail. Pillow between it and the new carried-tip face. This
   creates a new physical `b_k a_l` and internal face `b_j b_k a_l`.
4. On its physical `b_j a_l`, pillow between it and the original bank
   `b_j a_l a_(l+1)` of the **same** `T(l,j)`. It creates `b_k a_(l+1)` and
   internal face `a_l a_(l+1) b_k`, the entrance for the next round.

Each operation has four distinct true vertices and adds two tetrahedra.
The contacts in steps 2 and 4 are not consequences of equality of true
vertex names. In step 1 the selected original face and the next original
face share their `a_i b_j` edge inside the unchanged tetrahedron `T(i,j)`.
The pillow retains that transverse edge. Its new internal face uses exactly
that physical edge. The next old bank is therefore on the required rail,
even after earlier splitting. Step 4 has the identical justification in
`T(l,j)`.

All high-rail choices must still be checked on the current physical edge.
For example, an original bank with the right true names on another daughter
is not eligible.

## Indefinite continuation and clock custody

The chosen seed bank from step 2 remains on the unchanged high B rail, so
`l=i` is always an available step-3 choice. More generally any eligible `l`
may be used. The seed bank selected in step 4 remains on the unchanged high
A rail. Thus the next round can always reuse its value `j`. This proves
indefinite continuation, without claiming that all old choices remain.

After the initial setup, the first selected face of every pillow is one
of the two internal faces of the immediately preceding pillow pair. Its
second face has a bank in an original seed tetrahedron. The two faces are
distinct: the first is paired between the two newest tetrahedra and has no
original bank.

The unused internal face of the preceding pair is never opened again.
Opening its other internal face produces two old-packet/new-packet dual
adjacencies, which also remain forever. A later first face belongs to the
then-newest packet, and a later second face has an original bank; neither
can be any of these protected packet-to-packet faces. This supplies the
literal face chain required by the finite-annotation chronological decoder.
No assertion of an unmarked chronology inverse is derived here solely
from repeated true triangle types.

After r complete rounds the actual sphere has exactly

    q^2 + 8r

tetrahedra and the same 2q true vertices. Repeated true adjacencies are
allowed; every created edge and every selected bank is treated physically.

## The remaining choice process has a fixed incidence stock

There is an exact graph model for the remaining access question. Give every
physical high A rail and every physical high B rail a vertex. Every original
tetrahedron `T(i,j)` is an edge between the physical high A and B directions
inside that tetrahedron. Initially this graph is `K_(q,q)`.

A cross handoff, step 2 or 4, does not split a high rail, so it leaves this
incidence graph unchanged. A high selection, step 1 or 3, splits one of its
vertices and partitions its original-tetrahedron incidences between the two
daughters. No original-tetrahedron incidence is created or copied. The two
parts inherit the angular order around the old physical rail. The next
handoff travels along the selected original-tetrahedron edge to the other
high rail.

This model does permit access to an older fragment through its incident
seed tetrahedra; it is outside the
[disjoint-home two-shelf restriction](chronological-two-shelf-handoffs-follow-one-fragment-chain.md).
It does not make arbitrary fragment jumps free. A superexponential source
would require sufficiently many distinguishable long walks with a proved
choice count at the displayed cost. No such count is asserted here.

## Native verification

[The verifier](verify_fixed_tip_grid_handoffs.py) stores every tetrahedron
and face mate. It selects high choices by physical edge components, uses
the same-seed-tetra rule for cross steps, and checks the preserved clock
faces after every move. It also compares each of the first 200 moves to
Regina's independently implemented native `zeroTwoMove`.

The completed runs have 20 rounds at q=5, 30 at q=7, and 100 at q=11: 600
pillows altogether. The final 185-, 289-, and 921-tetrahedron tables are
valid closed orientable triangulations, independently recognized by Regina
as S3. All retain four distinct true corners in every tetrahedron and all
claimed packet-face incidences. Exact traces and choice counts are in
[the result file](fixed-tip-grid-handoff-verification.json). These finite
checks test the native implementation; the same-seed-tetra argument proves
the all-size legality statement.
