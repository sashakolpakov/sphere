# Two mirrored copies of the block graph with identity paths in every gap

In the [multi-bank doubled stock](simultaneous-pair-cancellation-on-doubled-partner-orders.md#several-pairs-of-banks-and-the-exact-block-graph), each directed block edge \(e:b\to a\) has two internally disjoint four-band paths of voltage \(u_e\). One joins the upper hub disks of \(b,a\), the other their lower hub disks. The two cyclic port orders are opposite. In every gap between consecutive edge ports, a two-band path of voltage one joins that gap to its mirror. These statements hold simultaneously over all blocks after the six-band pair cancellations. One can also impose two more words per bank in the complement of all these paths. The remaining native group is
\[
                            \pi_1(G)*F_h,
\]
where \(G\) is the connected directed block graph and \(h\) its number of vertices. The [directed-dart constructor](verify_mirror_block_graph_routes.py) exposes both graph copies, every gap path and both bank seals.

## Directed paths

Use the earlier layout and old/new layer superscripts \(-,+\). In one block let \(i\) be its first opening, \(j=i+1\) its second, \(c=\pi(i)\), \(c'=\pi(j)\), and \(l_s\) the dummy at opening \(s\). The following list gives departing darts. Its last column gives the four or two individual free-coordinate words after the pair batch and before the block-tree gauge. Here \(u=u_e\).

| Path | Directed darts | Words |
| --- | --- | --- |
| Upper edge | \(T^-_{C_i,2}, B^-_{B_j,1}, B^+_{C_j,0}, B^+_{D_j,0}\) | \(u,1,u^{-1},u\) |
| Lower edge | \(B^-_{D_{l_i},2}, B^-_{D_c,1}, T^+_{A_i,0}, T^+_{D_{l_i},0}\) | \(1,u,u^{-1},u\) |
| Rung after the opening port | \(T^-_{C_j,2}, T^+_{B_{\rho j},0}\) | \(1,1\) |
| Rung after the closing port | \(T^-_{D_j,2}, T^-_{A_{c'},0}\) | \(u,u^{-1}\) |

For clarity about the cut, each dart denotes its surviving copy along that path. The only split bands used here belong to the last two steps of the lower edge. Their common internal disk is the six-corner piece of the old \((C_i,D_{l_i})\) octagon that contains \(T^+_{C_i,1}\). This picks their sides uniquely. The words follow by substituting the reduced bank coordinates in the signs at the displayed darts.

The internal disks can be checked locally using the recurrences for \(F=EK\) and \(Q=K^{-1}P\). A label in the table identifies a disk by a dart it contains. The three entries in an edge row are in traversal order.

| Path | Darts identifying its private internal disks |
| --- | --- |
| Upper edge | \(B^-_{B_j,1}\) in the opening-secondary disk, \(T^+_{C_j,1}\) in the remaining six-corner piece, \(T^-_{A_j,0}\) in its eight-corner disk |
| Lower edge | \(T^-_{C_{l_i},1}\) in the dummy square, \(T^-_{A_i,0}\) in its eight-corner disk, \(T^+_{C_i,1}\) in the remaining six-corner piece |
| Opening rung | \(T^+_{B_{\rho j},0}\) in the opening-secondary disk |
| Closing rung | \(T^-_{A_{c'},0}\) in its eight-corner disk |

The secondary disk containing \(B^-_{B_s,1}\) also contains \(T^+_{B_s,0}\). This follows by following the incoming upper pivot, then the rung and the bank arc at that site. For the root \(s\), the missing root pivot gives the shorter eight-dart sector containing \(T^+_{B_s,0}\). Thus the upper paths use secondary disks indexed by even nonroots, the opening rungs use the next odd site or the root. The other rows use distinct role or parity classes. This separates all internal disks and all traversed bands across the whole table.

Here are the exact port orders. On the upper hub of a bank, first list the arriving closing sites in increasing closing-block order (the starting ports of the edge paths). Then list the opening sites in increasing opening-block order (their terminal ports). After each port put its correspondingly named rung. On the lower hub, reverse this entire circular list, including the rungs. To verify the orders, the upper start and terminal darts of an edge are \(T^-_{C_i,2}\) and \(T^-_{D_{l_j},2}\); the lower ones are \(B^-_{D_{l_i},2}\) and \(B^-_{D_i,2}\). The opening rung has upper and lower ends \(T^-_{C_j,2},B^-_{A_{\rho j},2}\). The closing rung has ends \(T^-_{D_j,2},B^+_{C_{c'},2}\). On the lower rail the steps through \(C_s,D_{\tau^{-1}s},A_{\tau^{-1}s},C_{\rho^{-1}\tau^{-1}s}\) give the two descending bank orders. After each pair cut its two intervals between consecutive selected endpoints are excised; the selected endpoint copies on the other side retain the former circular order. On the upper pole the same rail runs in reverse, and that pole was untouched by the pair cuts. Substituting the eight listed endpoints gives the claimed port-rung interleaving, including the two breaks at the roots.

In particular each hub now has the two oriented disk regions and the interstitial edges of a sphere with one hole per graph-edge incidence: two disks joined by \(2d\) identically matched interstitial strips have \(2d\) boundary circles. The two edge bands at a port follow the same true transport in either copy. A family of normal curves in this explicitly specified ribbon subgraph incurs four original band traversals per edge-path use and two per rung use. Multiplicities count on each use.

## Root seals

Write \(r\) for one opening root, \(c\) for its matched closing root, and \(c^-\) for its closing predecessor. Two additional four-band curves are
\[
\begin{split}
 &(T^-_{A_c,2}, T^-_{D_r,0}, B^-_{C_{c^-},2}, B^-_{D_{c^-},0}),\\
 &(B^-_{D_r,0}, T^-_{C_r,2}, B^+_{B_r,1}, B^+_{C_r,0}).
\end{split}
\]
Their words are respectively \(y_r\) and \(z_r^{-1}a_r^{-1}\). Their internal turns lie in the root sectors. Checking the cyclic positions amounts to the following test on each visited disk: on at least one of the two intervals between the turn endpoints there is no port, rung end or internal path endpoint. This can be read on the rail by using that \(r,c\) have no intervening block before their first nonroot sites; on a secondary disk the two deleted root pivots furnish the unused sectors. In particular the small interval can be cut off while preserving the full hub and all its labelled slots. The two seals use different bands and their turns have disjoint or nested endpoints. The verifier checks these interval statements on the actual cut disks and applies the full simultaneous cut. Reversible elimination kills \(y_r\), expresses \(a_r=z_r^{-1}\), and leaves a single free root generator per bank. These local operations require \(8h\) band traversals.

## Boundary genus when one free letter survives

Before the root seals, the boundary homology surjects onto the entire first homology of the core. The graph cycles are represented in the upper copy. For the three free letters at an opening root \(r\), the first seal represents \(y_r\); the following additional boundary curves represent \(z_r\) and \(a_r\) respectively. Joint disjointness is unnecessary for computing this image:
\[
 (T^-_{C_{c^-},2}, T^+_{B_c,1}, B^+_{D_c,0}),\qquad
 (T^-_{A_r,2}, B^-_{A_{\rho r},0}, B^+_{B_r,0}).
\]
The cyclic endpoint and sign checks are direct from the three displayed darts. By half-lives/half-dies, total boundary genus therefore equals the native free rank before sealing. Each later compression whose attaching curve kills an independent rational homology direction lowers that total genus by exactly one: the curve has nonzero boundary homology, so it is nonseparating on its own boundary component. In particular a sequence of independent compressions ending in the infinite cyclic group has one torus boundary after capping all spheres. The [rank-one sphere transfer](fixed-closed-manifold-groups-in-the-six-return-count.md#a-second-group-that-suffices-for-the-sphere-question-alone) then applies.
