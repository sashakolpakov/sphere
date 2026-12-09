# Forward radial paths do not give globally directed blue words

Forward copying preserves the order of the old **radial directions** on a target route. It does not imply that a physical blue edge has one traversal direction throughout the fan archive. A direction assignment to physical blue edges therefore cannot be assumed to orient every whole historical row, even after its birth-owner sectors are retained as fixed material.

This fails in the ordinary sparse sentinel policy without any GROUP insertions. Use `sparse_sentinel_routes.audit(12, 23, small_degree=1, dual_rank=False)` and replay its schedule with `maintained_owner_routes.forward_write` on `Carrier.initial(24)`. The ordinary target order, before adding the offset 12, is

    9, 5, 8, 2, 7, 6, 3, 10, 0, 1, 4, 11.

The internal anchor lists are

    [], [], [], [], [5], [1], [1,2,3], [], [], [], [4,5,6,7], [].

For each nonprotected `chord-stage|j` cell retain it in the proposed archive only when none of its corners is the true owner vertex for stage j. This fixes the native closing cells and the stage's new chord sectors, leaving historical path sectors. Extract actual open rows with `filling_interface_cycle_integral.bank_run_system`.

In the resulting final table the four cells 262, 263, 264, 265 form one stage-2 row piece. In the transported chart their true blue-vertex word is

    5 -> 3 -> 48 -> 3 -> 5,

and their physical blue-edge indices are respectively

    11, 374, 374, 11.

The edge at index 374 is traversed once from 3 to 48 and once in the reverse direction; edge 11 has the same reversal. Reversing the entire row cannot correct either conflict. These are actual edge classes in the final triangulation, not just equal endpoint names. This rules out the proposed automatic directed-interface reduction. It does not rule out a separately priced subdivision into directed pieces, nor does it invalidate the occurrence-level interval matching and bounded-multiplicity arguments.

The distinction also matters when comparing this final archive with a local calculation at a freshly created bridge: physical classes and occurrence conventions must be checked in the same table. No conclusion about a new bridge's collapse eligibility follows from this orientation counterexample.
