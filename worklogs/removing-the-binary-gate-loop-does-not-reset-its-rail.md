# Removing the binary-gate loop does not reset its rail

This records a targeted native test of an auxiliary-collapse proposal for
the [two-rail logical inputs](logical-receipt-dags-and-persistent-two-rail-unary-inputs.md).
The auxiliary loop is removable. Its removal does not coalesce the split
physical lookup edges. This is a limitation of this particular repair,
not a prohibition on other binary protocols.

Start from `C4*C_q`, with helper poles `u,v,V,x` in that cyclic order.
The physical rails `uv` and `ux` contain every source `a`. A pillow on
the source radial `ua`, between `uav` and `uax`, installs a private
physical edge `vx_a`. It has the two pages `vx_a u` and `vx_a a`.
The original rails stay unsplit. Installing these for all sources costs
`2q`, so the initialized sphere has `6q` tetrahedra.

For two different sources `a,b`, the candidate has four stages.

1. At `v`, slit the two-edge path `x_a—u—x_b`, using the two private
   directions. This adds four tetrahedra and an auxiliary receipt `g`.
   The old `uv` rail has two daughters.
2. Pillow each private `vx_a,vx_b` between its source page and its new
   `g` page. This adds four tetrahedra and the actual edges `ga,gb`.
3. At `g`, slit the path `a—v—b`. This adds four tetrahedra and the
   logical output `w`, whose only old source neighbours are `a,b`.
4. Collapse one physical `gv` daughter. In the checked chart this is
   legal, removes six tetrahedra, preserves `w`, and produces a genuine
   `v`-loop of degree six. The total surplus is now six tetrahedra.

The loop's actual cyclic word is

    u, x, a, w, b, x.

The two `x` occurrences are different stations. Flip the two loop pages
at these stations by `2→3` moves, then the loop page at `u`. Their
supports omit `w`. The loop degrees become `5,4,3`, and its final word
is `a,w,b`. A legal `3→2` at the loop then deletes it. This last move
meets `w` but preserves the vertex and both parent incidences. All four
moves preserve the sphere. Their net cost is two tetrahedra, giving
surplus eight after initialization.

The continuing `uv` edges are still **two distinct physical edges**.
At the third flip, the two old sectors at `u` are replaced by separate
tetrahedra with parameter corners `v_0,u,a,b` and `v_1,u,a,b`.
The corners `v_0,v_1` have the same true name but the two `uv` boundary
edges stay distinct. The final loop removal omits `u` and cannot change
those identities. The `ux` rail remains one physical edge with all old
source lookups. The repaired output has not gained a lookup on `ux`.

The [verifier](verify_off_pole_binary_loop_repair.py) reconstructs every
pillow independently with Regina, checks the first tree slit against the
native occurrence routine, and checks spherehood, all four repair
predicates, the exact loop word, the surviving parent set, both physical
rail counts, and the old `ux` contacts. Its
[saved result](off-pole-binary-loop-repair-verification.json) uses eight
sources and finishes at 56 tetrahedra. This finite native check establishes
the stated chart calculation; it is not a new asymptotic source or an
arbitrary-exterior collapse theorem.
