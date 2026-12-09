# Registering old guards without another generation of reference switches

This is a conditional program-level reduction. The required relative geometric pocket and bypass have not yet been constructed. It isolates a possible repair of the [delayed decoder's scheduling gap](ordered-delayed-cap-decoder.md#a-scheduling-gap-in-the-freeforced-proposal).

## Data routing with a disposable pocket

An ordinary temporal split assigns successive fine intervals to two child classes, toggling at its selected data cuts and packet boundaries. Suppose an old witness Q is attached to a distinct guard g inside a run of one class epsilon. Insert fresh guards l,r on the two sides of g, with no data station between them, and assign the temporary interval l--g--r to class 1-epsilon. Make l,g,r coarse checkpoints. Then l and r are genuine toggles, while g is a non-toggle checkpoint. The new temporal archive records g.

The epsilon child should rejoin its two data arms across this bounded pocket. The other child should retire the unused pocket instead of carrying it as a new active packet. The old Q--g incidence and the new archive-to-g incidence must remain in that retired material. Crucially, the cleanup cuts at l and r must avoid every retained reference track and old event core. They then need no source-switch witness or inverse. The fact that the cuts are at dummy stations alone does not prove this geometric avoidance.

If g already lies at a genuine class toggle, an ordinary coarse checkpoint suffices. When several guards are adjacent, subdivide their separating fine edges a bounded number of times to give each guard a separate constant-size pocket. This is only a combinatorial preparation; the actual two-sheet chart must admit the corresponding local subdivisions and disjoint relative supports.

Deleting the temporary pockets and the fresh guards from the output data lists gives exactly the original two child lists. In particular the positions and heights of every data query are unchanged. No forced data level or restriction on free pivot offsets is required.

## Why this would not proliferate the work

Suppose a depth-h complementary program has B=2^h initial bases, n=Theta(Bh), O(B) new reference events over all prefixes at each level, and O(B) temporal nodes in total. Register each old guard at the immediately following temporal split, then retire its pocket permanently. Each event creates one guard and each guard is processed once. Consequently the total number of new pockets, extra coarse checkpoints, local cleanup moves and retained archive flags is O(n), provided each relative module costs O(1).

This conclusion requires complete retirement: leaving every dummy pocket as a new active packet would change both the branching count and the interface budget. A proof must describe the common main-child strip and the opposite child's bypass, with all old exterior face maps fixed. The current same-class table by itself supplies neither. Flattening its two caps restores the live rail but deletes the archive incidence at g.

## Conditional counting consequence

Assume the relative pocket/bypass module has the properties above and both spatial parities have reusable marked source charts. Assume also the stated two physical orders and noncrossing seam correspondence for each level. Then every nonterminal source event, including one created after an earlier registration step, has its guard archived at the next split. The cleanup introduces no additional reference events. Thus the specific free/forced scheduling problem disappears.

One may apply the original complementary clock family, or its fixed-forest bounded-fragment subfamily, without changing its data lists. The additional geometric cost is O(n). The final-level event pairings, temporal-node registrations and bounded-port reference inverses cost exp(O(n)) ambiguity when the total sphere size N is polynomially bounded in n and the marked reference network has O(N) flags. Fixed-palette erasure costs exp(O(N)).

Therefore an input family of size exp(c n log h), together with the remaining carrier cost bound N=o(n log h), would still give superexponentially many uncoloured spheres. In the proposed linear-cost case N=O(n), it would give log S_N=Omega(N log log N) along an unbounded sequence, up to the usual size pigeonhole. This paragraph is an implication with unproved geometric hypotheses, not a sphere-counting theorem.

The unresolved local issue is specifically the bypass: on one sheet restore the intended live strip across the pocket, and on the opposite sheet omit the unused pocket, while retaining Q--g and its archive incidence in the exterior and avoiding all reference tracks at the disposable cuts.

## A direct marker inside an ordinary short pocket

There is a simpler local way to archive g without making it a non-toggle coarse station. Use an ordinary opposite-class pocket l--g--r with g as its first fine interior station. Write V for its active child hub and O for its opposite outer pole. Its left cap and first fine cell include

    T O V l,    O V l g.

Their union is a two-tetrahedron ball with shared face OVl. Replace it by

    T g O V,    T g O l,    T g V l.

This is the ordinary boundary-fixed two-to-three replacement, adding one tetrahedron. The five local vertices are distinct. It creates the edge Tg. In the physical TV link, the old edge O--l is replaced by O--g--l. Therefore applying this move in disjoint short pockets places their g markers around the same archive edge in the order of those pockets. The same link substitution holds at TO. Any old Qg edge has exterior occurrences: Q is not one of the five local vertices, so this replacement removes no tetrahedron containing that edge.

The move modifies one fine quadrant of the pocket, which is intended to be retired. It does not by itself supply either child's bypass. The conditional count above is unchanged if this marker move replaces the non-toggle checkpoint; all extra vertices and moves still have bounded cost per processed guard.

## Locally paired cleanup events are also sufficient

Avoiding every reference crossing at a dummy cleanup is stronger than necessary. It is enough that each pocket creates at most a fixed number of extra reference events, and that both half-cores of each such event have a retained physical pairing inside its bounded retired chart. All these local event cores must stay outside later working supports. The [bounded-port inverse](bounded-port-reference-network-inverse.md) then pays only C_R^O(n) further choices. Smooth these known local events to restore the Q/guard/archive associations, and use the delayed order decoder only for the original source events. No new generation of guards is needed for the local cleanup events.

This matters for a pocket placed in the fresh connector edge of a clean front. Its underside has path A--U_small--B_small--V_small--C, and an old witness can reach g through U_small. In that passive ball, a common two-page disk ACl union ACr separates g from U_small when l<g<r. Therefore keeping the whole U_small--g path inside the passive bank while inserting that disk is impossible. The residual cap pairs in the direct AC-flip attempt express this separation.

The separator does not rule out a locally paired correction: the new dummy AC and station stars have bounded size before the long working rails are merged. A short connector between the two new cap banks might be installed in that bounded chart, then retained in the retired material. Its existence and compatibility with the working strips remain to be proved. This alternative must not be confused with the original long-rail pairing problem, whose connecting route was not of bounded cost.

The [joint-strip bypass](relative-joint-strip-bypass.md) supplies a boundary-exact ball replacement for retiring opposite-child pockets once the prepared portal path is present. It is independent of whether the local reference is preserved directly or restored through these paired cleanup events.
