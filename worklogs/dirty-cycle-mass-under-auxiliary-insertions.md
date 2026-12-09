# Dirty-cycle mass under auxiliary insertions

This is a verified auxiliary invariant for the cubic modular source.
It does not assume that deleting helper slots preserves old charts.

An extension with r=2g+k auxiliary slots starts with formal mod-two
Betti number 2g and ends with zero. Let t count births where D
fixes the new slot, let f count A/B singleton births at steps where
D inserts it, and let J=J_u+J_v count joins of u=A^(-1)D and
v=B^(-1)D. The local row calculation in the
[bounded-excess theorem](subgroup-count-with-excess-sphere-extension-slots.md)
gives the more specific budget

    t+f+J <= k.

Indeed a D-singleton birth preserves the old group. Otherwise use
y_d=x_d+x_z: a split supplies at most one extra row, a join supplies
only the sum of two old rows, and fixing the other named row gives
an old row. Relative to the maximal Betti drop of one, each join
or fixed-row event consumes one unit of the displayed budget.

Track either relative permutation separately. Give initial cycles
their original ancestor labels; split children inherit the parent
set, joins union sets, one-cycle growth preserves its set, and a
new isolated singleton gets an auxiliary ancestor. Mark an original
ancestor dirty if a descendant undergoes a join or growth. With J_f
joins and G_f growths, at most 2J_f+G_f original ancestors become
dirty. A current cycle with multiple ancestors already required a
join, which previously dirtied all of them.

For a cycle of length L use mass L-1. A split gives lengths p and
L+1-p and preserves the total mass. A join of lengths L1,L2 gives
length L1+L2+1 and adds two mass units. Growth adds one, and a
singleton birth adds zero. Since initial u-cycles have length two
and v-cycles length three, the total dirty masses satisfy

    M_u <= 4J_u+2G_u,       M_v <= 6J_v+3G_v.

For a nonsingleton L<=2(L-1). Also G_u+G_v<=2t+f. Consequently

    dirty current NONSINGLETON slots, both families <=12k;
    dirty original slots, both families             <= 6k.

The latter count allows double-counting a physical original slot.
An initial u-ancestor corresponds to one original H-edge and a
v-ancestor to a trivalent vertex's three edge ends, yielding the
compatible O(k) original-edge quarantine used in the count.

Arbitrarily many dirty singleton helpers may still be present:
repeated pure splits can peel singletons from a dirty nonsingleton
without changing its mass. Therefore this result bounds the
nonsingleton inventory and original ancestry, not the full physical
support or boundary complexity of all historical modifications.
