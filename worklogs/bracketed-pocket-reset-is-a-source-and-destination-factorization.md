# The bracketed pocket reset factors into independent source and destination pillows

This is an exact local face-table identity for the signed reset in
[the moving-pocket verifier](verify_moving_bracketed_pockets.py). It proves
what the reset retains and isolates the missing source custody. It is not
a restriction on other signed resets or on arbitrary sphere constructions.

Let one physical `UV` edge have distinct selected faces `UVf` and `UVy`,
where `U,V,f,y` are distinct. Insert a single-face pillow at `UVf` with
fresh vertex `c`, then at its new `UVc` face with fresh vertex `t`. The
angular segment is now

    f, c, t, c, f.

Read `t,y` by the ordinary two-tetrahedron pillow at `UV`. The two old
`UVc` banks lie on the two UV daughters and use the same physical `Uc,Vc`.
Split `c` along their link bigon and flatten the resulting degree-two
bridge. Denote its two descendants by `c_out,c_in`, with `c_out` on the
original-f side.

Relative to every old tetrahedron and its unchanged corner names, the
result is exactly this three-pillow construction:

1. Insert `c_out` as a single-face pillow at the original `UVf`.
2. Insert `t` as a single-face pillow at the original `UVy`.
3. Insert `c_in` as a single-face pillow at the resulting `UVt`.

In particular it has six extra tetrahedra. It has one full UV rail and
retains the new `ty` edge, but the original source and the cargo have
separated completely at the level of this local table.

## Direct face verification

The two original c-birth tetrahedra have corner set `UVfc_out`. Their
`UVf` faces retain the old exterior attachments. Their `Ufc_out,Vfc_out`
faces were never opened, and the bridge flattening joins their two
`UVc_out` faces. They are precisely the first single-face pillow above.

The two t-birth tetrahedra have corner set `UVtc_in`. Their
`Utc_in,Vtc_in` faces remain paired. The bridge flattening pairs their
two `UVc_in` faces. Their two `UVt` faces remain attached to the two
query tetrahedra.

Those query tetrahedra have corner set `UVty`. Their `Uty,Vty` faces
remain paired; their `UVy` faces retain the two old target banks.
Together with the t-birth pair this is exactly a single-face t pillow
at `UVy` followed by a single-face c_in pillow at `UVt`.

These statements list every face of the six retained tetrahedra. No
ambient isotopy, unnamed edge identification, or inferred face type is
used. The two split-and-flatten cap tetrahedra have disappeared. In
particular there is no surviving dual face between the source pair and
either of the two destination pairs.

## A concrete factorial fibre

Choose r distinct source faces and r distinct destination faces on the
initial UV rail, with disjoint source and destination tip sets. At source
i create its fresh c_i,t_i pocket and send it to destination pi(i), for
an arbitrary permutation pi. Require no additional retained passage
linking that pocket to its source.

The final table is just one c_out pillow at each source face and the
same two nested pillows at each destination face. Insertions on distinct
physical faces commute, even when those faces share old edges. Thus all
r! permutations have the same final marked table up to names of the
new vertices. This remains true with the original indexed seed fixed
pointwise and with separate finite roles for source dummy, cargo, and
inner dummy. The old association between c_out and c_in is not a
retained cell relation.

Therefore an outside source contact cannot be credited merely because
it existed before c split. A useful extension must retain an additional
physical passage through the splitting support, or supply a different
recoverable association. The opposite-rail contact of a pre-existing
grid token is such data only if the actual reset preserves its attachment
to the output side.

## Independent check

The local identity was compared against the entire named face table in
four source/target placements in `C4*C8`. The comparison fixed every old
tetrahedron and every old vertex, identified c_out,t,c_in separately,
and tried only the two-bank exchanges in each of the three new pairs.
All four tables matched the three-pillow construction exactly. The
argument above supplies the all-size identity; the native comparison
checks its implementation independently of isomorphism signatures.
