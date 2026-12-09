# Two actual cyclic orders survive an open temporal split

Consider the [open-strip replacement](open-strip-alternating-hub-split.md) on the embedded ball [A,W,B]*I, where I has ordered coarse stations z_0=l,z_1,...,z_q=r and arbitrary positive fine widths between them. Its old WB rail is on the boundary of this ball. The tetrahedra inside the ball give one consecutive interval I in its physical circular link. Write R for the complementary link path contributed by the old exterior. R is a word of actual face occurrences; true vertex names may repeat in it.

## The old exterior order is literally unchanged

The replacement fixes the entire labelled boundary of the input ball. In its explicit table, the only new tetrahedra containing the old W and B are

    W V B l,   W V B r.

Here V is one of the two fresh temporal hubs. Neither the alternating flips nor the subsequent UV subdivision changes these two cells. The part of the WB link previously occupied by the whole fine interval I is consequently replaced by l--V--r. The complementary old path R and all of its actual face identifications remain unchanged.

In particular any marked cap ports in R keep their exact cyclic order on the same physical WB edge. The analogue for WA replaces its fine interval by l--U--r. This conclusion is relative to the whole old ball; it does not assume a bound on the length or valence of the old fan.

## The new archive reads the coarse order

Immediately before subdivision, the new UV edge has the augmented coarse link

    z_0, beta_0, z_1, beta_1, ..., beta_(q-1), z_q, W,

cyclically, where each beta_i is the actual A or B direction supplied by its alternating coarse sector. Subdividing UV at T gives this same physical circular link on TU and on TV. Thus the selected coarse stations appear in their original order. Repeated occurrences of A or B in that word do not conflate the stations or the link positions.

The old W occurs once in that link. The new TW edge exists and has the four-sector link U--l--V--r. It supplies a material incidence relating this split's archive T to its old working hub W. One can instead select and name these archive/old-rail pairs as part of the O(B)-node auxiliary information in the [delayed decoder](ordered-delayed-cap-decoder.md).

## Private station flags on the archive edge

For every selected guard g=z_i choose the outgoing link edge g--beta_i, using g--W at the final endpoint if it is needed. This selects distinct tetrahedra T U g beta_i. Stellar-subdivide each selected tetrahedron at a private point m_g. This costs three tetrahedra per flag and keeps every old exterior facet of those tetrahedra.

The physical TU edge is unchanged. Its link edge g--beta_i is replaced by g--m_g--beta_i. Consequently the private m_g points occur around TU in the same order as the selected guards, and each m_g has an actual edge to its guard. No naming of a repeated true pole is used. The choices cost O(q) tetrahedra in total.

These flags can support a reference strand from an older witness Q through its designated guard to m_g. If a later source operation splits that guard, the strand or its whole bounded-valence reference graph must be retained by the source-switch mechanism; adjacency to g before that operation alone does not prove later adjacency.

## Scope of the transfer

The two preserved lists can recover a cap pairing if the old dormant ports in R and the designated guards in I are opposite ends of noncrossing seam chords. When each list occupies one arc, their two orders determine the pairing. The [forest trace](noncrossing-recovery-of-spatial-switches.md) proves this for a sequence of genuine circle mergers; a clean-front substitution preserves it if its deleted interval contains only the one intended seam marker.

All calculations above are consequences of the explicit relative open-strip table. Applying them to the full lower construction still requires that the old cap ports are outside the actual strip support, that both spatial parity chains supply the stated common rail and single fine interval, and that subsequent source surgeries retain the flags and restored-slot associations. The permanent order claim must be checked on those actual edges, not inferred from the names W,B,T,U.

The marked five-switch replay now also installs the five private flags by the stated tetrahedron stars. Root read the occurrence bookkeeping and independently reran `verify_forced_switch_port_order.py --marked`: the old cap order, the new guard order and the private flag order are all [1,3,5,7,9], all 30 red edges retain exterior occurrences, and each Q--g--m path consists of actual edges. The two temporal grafts and five flags change 1140 tetrahedra to 1219. This extends the former 1140→1204 replay, which had no flags. It still covers one spatial parity followed by registration, not the later pocket cleanup or both-parity induction.

The [marked five-seam verifier](verify_forced_switch_port_order.py) accepts `--marked`. It uses the stellar two-bank source fold at all five events and transports exterior representatives of thirty actual red edges, five small-cap/ear edges, and five ear/guard edges across both next sheet grafts. The grafts take 1140 tetrahedra to 1204. Five private flag stars take this to 1219. The old large-cap triangle order, the new guard order, and the private flag order are all 1,3,5,7,9 up to cyclic reversal. This checks subsequent temporal transport on the first spatial parity. A repeated marked spatial induction remains a separate requirement.

## The companion radial in the opposite birth

For a triangular first-parity birth the ordered exterior ports are on the common U+–B edge. For a quadrangular second-parity birth they are on the working V−–C edge. The latter assertion follows from the two pages of the [actual quadrangular fold](verify_refined_opposite_page.py). Before the merge the poles c,d are distinct and belong to the two adjacent odd-arm components. The page pairs are (V+ac,V+bd) and (V+cV−,V+dV−). Of these only the second contains V−c or V−d. Thus the two radial link circles are cut once each, at the occurrences pointing toward V+. Bankwise identification joins them crosswise into one circle on V−C. The actual section at one splice is between the live daughters of the two tips, and the section at the other is between their archive daughters. Starring each V+C V− page replaces its V+ occurrence by the private cap direction on that bank. It preserves the two neighboring tip corners and their order. The additional guard pillow splits Cs on the live bank and adds no V−C face.

Successive spatial mergers adjoin the next previously separate odd arm. Their untouched radial components remain distinct until their prescribed merge. This gives the same disk-gluing induction as for the triangular parity: pair the two splice occurrences at each merge, retaining the older paired occurrences, and the chord system is noncrossing. Each buffered shield cuts the actual working radial at its two fringe occurrences. Its working daughter keeps the exterior arc and replaces its local live tips and live splice by the single new fine connector interval gh. The archived daughter carries the removed live splice and its small core. No earlier reserved connector or exterior cap lies in this discarded short arc. A chosen endpoint of gh can mark the former live splice in the fine order. On a spanning path with disjoint buffers, the final working fine interval contains these connectors in their joined rim order, and its complement contains all the marked large-bank splices. The two orders agree up to reversal and starting point because the paired chords do not cross. Both children are open registers, so their external endpoints give origins when those endpoints are distinguished.

For this second parity apply the relative open temporal split to the C-side sheet [C,V−,B]*I. Its old outer radial CV− is on the boundary, in the role AW from the first section. Its old fine subword I becomes the two-edge end word through the new temporal hub. The complementary subword, including every old V−C-largecap facet, is literally unchanged. The other sheet has no interior occurrence of this radial. Either new temporal archive reads the selected coarse guards on its own TU or TV edge by the explicit augmented link calculation. Subsequent ordinary folds use fresh working hubs; they never cut an old CV−-largecap face or a retained old temporal archive–flag face. This is a local link-word induction for both kinds of birth, subject to the ordinary relative supports, reserved fringe and marked-face preservation hypotheses. It supplies no schedule for converting arbitrary data cuts into receipt pairs.

The [inherited toggle verifier](verify_inherited_paired_toggles.py) identifies the large cap by its actual direction at the old T-side tips, finds the two tetrahedral occurrences of its unique marked face on U+B or V−C, and transports the old representatives across the next two-sheet temporal graft. In both four-receipt tests the old port order and the new archive's guard order agree up to cyclic reversal. The [two-generation verification](verify_both_inherited_paired_toggles.py) then follows the actual old Q and T strands across the next two spatial polarities and their shields.

Root independently checked the opposite-page face table. Only the second paired page contains the C/V− radial, and its crosswise bank gluing joins the two old circle links. The face star replaces one V+ link occurrence by its cap while leaving both adjacent tip occurrences fixed. The guard pillow omits V−C. The shield removes the short live interval and retains the complementary marked arc, so the ordinary circle-merger/noncrossing induction applies to this actual second birth rail. The subsequent C-side relative temporal table fixes that arc. Root read and reran both integrated birth cases with the cap-face and guard-order checks enabled. This audits both birth orders subject to the reserved supports stated above; it does not supply the blank-guard initializer.
