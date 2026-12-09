# Recovering crosswired base registers from private switch witnesses

The base registers need not remain connected according to their original partition throughout a sphere construction. It is enough to preserve the following finite-coloured graph and a private witness for each reconnection.

## Reference graph and one switch

Initially take disjoint base paths or cycles. Their slot intervals are red paths, separated by black paths; the black separator ports distinguish consecutive original slots. Base ends or origins can have fixed local role marks. The interiors of the red slot paths are disjoint. Additional decorations needed by the established combinatorial decoder can remain on the black parts.

A switch cuts the interiors of two red arcs, giving four terminal strands, and reconnects those terminals in two new red arcs. Preserve a private green path joining one interior point of each new red arc. Its interior is disjoint from the red graph, the black graph, and every other green witness. The two red/green junctions have degree three. Contracting this private green path and suppressing unneeded subdivision vertices makes one four-valent switch vertex Q. Its four red half-edges are the terminal strands. The two arcs before reconnection specified one of the three pairings of these four half-edges.

Later operations may cut red strands farther along their lengths, including strands created by earlier switches. They must retain the black separator graph and a small marked core around every old green witness and its four ports. They may subdivide the intervening red strands. The resulting graph is a network of four-valent switch vertices between the unchanged black separator ports.

## A simultaneous inverse with only exponential ambiguity

At each Q choose one of its three perfect matchings of the four incident red half-edges. Smooth Q according to that matching, while keeping a formal event mark on the resulting two passages. There are at most 3^q assignments for q switches.

One assignment recovers the original reference graph. To see this, undo the last switch using its actual old terminal pairing, then continue in reverse order. This restores every original red arc and keeps every black separator. Alternatively perform all these smoothings simultaneously: they act in disjoint vertex neighbourhoods of the final network, so their order does not affect its resulting strand connections. No chronological list of switches has to be encoded. A later switch may have subdivided an old strand; this inserts another local smoothing along that strand rather than changing an older switch's four-port pairing.

In the correct smoothing, maximal red paths between black separator ports are the original slots, and the alternating red/black components recover the original bases and their orders, subject only to their original frame symmetries. At a marked event Q, the two smoothed passages identify the two original slots to which its cut locations belonged. Thus the same graph also recovers a switch-incidence graph on the original slots. When those events are the selected complementary pairs this is the required matching. For a different spatial layout, its own proved inverse from that switch-incidence graph is needed.

This statement requires that the cut locations at each forward event have the intended original-slot ancestry. A forward operation on a whole strand that passes through an old witness core is outside the hypothesis. Merely giving two vertices the same source name does not supply the red network.

For any fixed final marked network, enumerating all 3^q smoothings therefore gives at most 3^q candidate original base/slot incidence systems. Invalid smoothings can simply be discarded. The enumeration may overcount; no unique smoothing or efficient recognition rule is needed.

## Sphere counting consequence and material obligation

Suppose such a network is an actual subcomplex of an N-tetrahedron sphere after bounded subdivision, q=O(N), and the witnesses and separator graph use a fixed finite palette. A given uncoloured sphere admits at most exp(O(N)) such coloured subgraphs. Including the 3^q smoothing choices still costs exp(O(N)). Thus a construction retaining exp(Omega(n log h)) different input incidence systems at N=o(n log h) would give superexponentially many uncoloured spheres. One need not reconstruct the base partition from the current red connected components before smoothing.

In the [two-point surgery](two-point-record-through-sphere-surgery.md), its two cap arcs are exactly a candidate pair of replacement red arcs. A short private green connection between their interiors would supply the required Q. The proposed extended switch page adds a private ear vertex to serve this purpose. Its actual existence, disjointness from the protected working strips, and survival under later cuts still require the relative chart proof. Two cap arcs without a retained common witness do not satisfy this inverse: guessing arbitrary pairings of many anonymous caps can have factorial cost.

The lower topology agent independently audited the 3^q simultaneous inverse and the use of permanent separator ports. A pairing obtained from the [conditional delayed order decoder](ordered-delayed-cap-decoder.md) can replace the green connector in the counting argument once it identifies the same two actual cap arcs. Neither audit asserts that the current private-ear geometry supplies those pairings.
