# Physical partial wall rungs: cost and retained order

This audits the repair which keeps selected monotone identity rungs,
or selects boundedly many diagonal/port positions, in fused wall balls.
It is not a bound on arbitrary ball fillings or sphere triangulations.

For a wall (lr)*C of boundary length q, select h original identity
chords. Its equatorial disk has h+1 complementary polygons. Fan each
from a fresh red center, then cone the disk from l and r. This is the
relative exchange in equatorial-identity-chords-after-wall-fusion.md,
with exactly 2(q+2h) tetrahedra and 2(h+1) mixed rows. The whole exterior
table is unchanged, and the selected chords remain actual marked blue
identity edges. Across all walls, H chosen rungs add O(H) rows and
compatible bank runs. The component-preserving shortening lemma
preserves the source relations of this partial graph; it supplies
none of the omitted relations.

With Q total raw traffic, the generic geometric charge for this
particular repair is therefore

    O((m+H) [1+log(2+Q/(m+H))]),

apart from fixed scaffold cost.

Condition now on the actual ordered boundary table of each wall.
If its two long sides have a,b available stations, h monotone rungs
have at most binomial(a,h) binomial(b,h) endpoint choices. Their
pairing is forced by order. Across all walls the number of choices
with H rungs is at most

    exp(O(H log(2+Q/H))).

One can select all 2H endpoint occurrences globally; pairing within
each wall is then determined. Allowing general noncrossing diagonals
adds only a Catalan factor exp(O(H)). If endpoint occurrences may
repeat, binomial(Q+2H,2H) gives the same bound. Thus O(1) diagonal or
rung choices per wall carry only O(m log(2+Q/m)) bits. On the harmonic
family this is O(m log log g). Increasing H does not create a
superexponential margin through the generic charge above: the
retained port-order entropy has that same scale.

Varying the boundary lengths also takes only
O(m log(2+Q/m)) bits, by counting compositions into O(m) slots. This
does not classify any other boundary identifications: the endpoint
count is explicitly conditional on their actual face table.

For comparison, r permutation blocks on g bins, with the first block
fixed to name bins and m=rg, have (g!)^(r-1) source words and logarithmic
entropy of order (m-g) log g. Bounded local wall-port information alone
does not retain that order. A useful positive repair must retain an
additional shared relation across walls, or exploit a stronger shared
cost estimate or other already retained boundary data. The calculation
does not constrain such a mechanism, and does not bound modifications
whose outputs record more than these chosen endpoint ports.
