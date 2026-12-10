# Shared-alphabet two-bank catalogues in quadratic sphere stock

This is an all-size initializer and a conditional ternary-write compiler.
It supplies the simultaneous physical catalogues at the claimed cost.
It does not supply independent repeated permutation reads from them.

## The actual sphere and its row banks

Fix q>=3. Start with the ordinary join of two 2q-cycles. Write the
first cycle as

    U_1,V_1,U_2,V_2,...,U_q,V_q

and the second as

    Z_1,...,Z_q,W_1,...,W_q.

There is one tetrahedron per pair of cycle edges, so this is an S^3
with 4q^2 tetrahedra. All names in the two displayed cycles are distinct.
The q selected helper edges U_iV_i are pairwise vertex-disjoint.

For each i, in lk(U_i) slit the full star centred at its V_i direction
with all 2q site directions as leaves. This is an embedded 2q-edge
tree. Its slit costs 4q tetrahedra and creates a fresh row vertex Y_i.
The selected faces and their incident tetrahedra for different rows
are disjoint. In particular no previously constructed row bank is
opened while making another row.

The [exact star edge-link update](transverse-edge-links-and-batched-permutation-reads.md)
gives one physical U_iY_i and one physical V_iY_i. Their cyclic words
are respectively

    V_i,Z_1,V_i,Z_2,...,V_i,W_q,
    U_i,Z_1,U_i,Z_2,...,U_i,W_q,

up to reversal and cyclic origin. Thus both banks contain every member
of the same global Z/W alphabet. These are physical edges, not merely
sets of true endpoint names. All q rows coexist in an actual sphere of
exactly

    N_0 = 8q^2

tetrahedra.

The old U_iV_i edge has become 2q physical daughters. The daughter for
the old cyclic gap from site s to its successor s' has word s,s',Y_i.
Choose one daughter as row i's pocket rail. It already contains a Y_i
page and a fixed site page at which fresh private pockets can be born.
The unused daughters need not be fused. The signed-pocket operation
must follow this particular physical rail, not assume that U_iV_i is
the unique edge with those true endpoints.

The original site cycle is unchanged, and no new site-to-site edges
have been added. Finite roles may distinguish U, V, Y, Z and W. No
individual row or alphabet names need be included in the final record.

## Ternary writes once the actual transverse pages are available

Use the signed disposable-pocket transfer of
[verify_moving_bracketed_pockets.py](verify_moving_bracketed_pockets.py)
on the chosen row-i rail: a single-face birth creates a private pivot,
a second creates its cargo t, and the signed transfer moves t to Y_i
while restoring the chosen rail. The cost is six tetrahedra. The cargo
is adjacent to Y_i and to no other Z/W/Y data value. Its remaining
neighbours are auxiliary U_i,V_i and the private inner pivot.

Suppose its actual U_iY_i direction has a selected Z_j page, and its
actual V_iY_i direction has a selected W_k page. Pillow on the first
axis at t,Z_j, then on the second at t,W_k. Each costs two tetrahedra.
The first does not open a face or split an edge containing V_i; hence
it leaves the required second axis and its t page literal. The new
token has exactly the three data neighbours

    {Y_i,Z_j,W_k}.

The complete write therefore costs ten tetrahedra. All four corners
of either pillow are distinct by the finite roles. Later queries use
fresh private pivots and do not split an old token or a data value.
The old token-data edges consequently survive.

After m successful writes the chart has 8q^2+10m tetrahedra and retains
the exact multiset of triples as the data neighbourhoods of token
vertices. A fixed finite palette distinguishes tokens, data classes
and auxiliary vertices, with only exponential marking loss in the
total chart size. No birth chronology is required by this inverse.

The physical U_iY_i and V_iY_i axes are split by their reads. Continued
signed-pocket access on the selected U_iV_i rail is available, but the
arrival face selects particular daughter directions. Thus the next
Z_j and W_k must be present on those actual daughters. This is the
remaining simultaneous-access hypothesis, not a consequence of the
two full initial catalogues. An all-size family meeting it with
superlinear entropy per total cell remains to be established.

## Six-tetrahedron direct-token refinement

For this conditional ternary write the signed transfer is unnecessary.
Choose an actual U_iV_iY_i face on the retained row rail and make the
single-face insertion there. Its two new tetrahedra create t with
neighbours exactly U_i,V_i,Y_i. All three old physical face edges remain
unsplit. In particular the insertion supplies a t page on the actual
U_iY_i and V_iY_i edges of that chosen face.

If those two directions have the required Z_j and W_k pages, perform
the same two transverse pillows as above. The first preserves the
second edge and its V_iY_it face: its new tetrahedra and opened faces
omit V_i, and its only split edge is U_iY_i.
The token again has exactly the data neighbourhood {Y_i,Z_j,W_k}, now
at the exact cost 2+2+2=6 tetrahedra. Hence m eligible direct writes
give 8q^2+6m tetrahedra with the same finite-role inverse.

The U_iV_i rail remains one physical edge: the insertion replaces its
chosen Y_i occurrence by Y_i,t,Y_i, and neither transverse pillow has
both U_i and V_i among its corners. Thus later direct births remain
available on its Y_i pages. Their particular transverse daughters
still have to contain the next two requested values; this refinement
does not restore the split banks. The ten-tetrahedron signed method
above remains an alternative when an independently born cargo is
required.

For scale, q freely chosen permutation rows would give (q!)^q tables
of q^2 triples. Even after independent permutations of the three data
classes the count would be at least (q!)^(q-3), with logarithm
q^2 log q-O(q^2). The preceding initializer and compiler would then
be sufficient at O(q^2) cells. No such free-row conclusion is asserted.
