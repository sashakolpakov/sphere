# Single-letter eliminations and four-step bridges between the new cap disks

Take a single bank pair with any permutation of its \(m\) doubled blocks. After the [six-band cancellations, mirrored paths, and two root seals](mirrored-block-graph-ports-with-a-zero-rung-in-every-gap.md), the native group is
\[
                          F(u_1,\ldots,u_m)*\langle z\rangle.
\]
There is a uniform termination theorem for this entire factorial stock. Choose any order on the \(m\) letters. At each step take either copy of the current letter edge and close it by a simple path consisting only of edges with empty word. Such a path always exists. Impose the resulting single-letter relator and use the two genuine new cap disks in later steps. This leaves exactly \(\langle z\rangle\), with total boundary genus one.

Let \(L\) count the total number of traversed edges of the reduced ribbon in these steps. The marked input extends to an unmarked sphere of size \(O(m+L)\), including recovery at an exponential marking cost in that size. This formulation leaves a metric problem on two explicitly ordered disks rather than a group recognition test. In particular, a family \(\mathcal P_m\) with
\[
                \frac{\log|\mathcal P_m|}{m+\max_{p\in\mathcal P_m}L(p)}
                    \longrightarrow\infty
\]
suffices. The existence theorem does not bound these path lengths by \(o(\log m)\) on average. [Zero-path constructor and cap-distance check](verify_zero_path_pivots_in_the_mirror_bouquet.py)

## The reduced ribbon

Start with upper and lower disks with opposite port orders. There is one port for each opening and closing occurrence. At each occurrence its edge dart lies between two consecutive rung darts. The corresponding two rungs connect that upper interval to its reversed lower interval. Each block has one upper edge and one lower edge, both directed from its closing to its opening port and both carrying the word \(u_e\). Every rung is zero. The opening order is fixed and the closing order is the input permutation. This is the actual subribbon given by the four-path table; the disk interiors and all edge strips are mutually disjoint apart from their intended incidences.

Use the polygon cap fans of the [adaptive construction](adaptive-compression-cost-on-an-untriangulated-polygon-frontier.md). A simple path in the zero-edge graph plus one live edge is a simple normal circuit, including the single-band case where the two ends already belong to the same disk. It reads exactly \(u_e\) or its inverse. After killing this letter each edge of this circuit and each prefix along it has empty word. Thus all radial spokes of both caps are zero. The other copy of the chosen letter also becomes zero. Every remaining live symbol still occurs on just its original two edge strips.

## A short route from one cap to the other

Consider one untouched incidence of a live block edge. Around this port the two neighbouring rungs give a meridian with two band traversals. It goes down one rung, joins the two rungs on the lower side by crossing the port sector, goes up the other, and returns through the upper port sector. These sectors are the narrow intervals containing the relevant live dart on each side. Because the two disk orders are reversed, a facing side of a rung is the same physical side at its two ends.

This two-band meridian persists through every earlier single-letter step. The earlier circuit avoids both live edge copies. In the disks one can keep the meridional arcs along the intervals occupied only by those live dart ends. If the earlier circuit traverses an adjacent rung, take the retained parallel side facing the live port. This choice works at both ends by the reversed orders. In the permutation version of the cut, the facing copy is adjacent to the untouched live dart. New cap spokes appear in the sectors of the used turns. Induction preserves both portal intervals and the two facing rungs of each untouched incidence.

Now use one live edge in a single-letter circuit and cut it. At one end of that edge the short port meridian meets the circuit exactly once. To see this, take it across the used edge close to that end and then through the narrow sectors and facing rung sides just described. The zero return path can be drawn away from those sectors; it uses no live edge. The two ends of the cut meridian are accessible at the two cap corners corresponding to this turn. Traversing one cap spoke, the at most two rungs of the meridian, and one cap spoke gives an empty-word route of length at most four between the two cap disks.

Initially the zero graph is connected. A cut along the simple circuit splits each visited disk into its two sectors. Each sector meets a spoke of one of the two caps, so all copies of all visited disks are mutually at zero-edge distance at most six. Outside the visited disks and traversed bands the graph is unchanged. Every old zero edge retains a representative, and at any formerly traversed disk the cap connection lets one switch between its surviving copies using zero edges. Hence the new zero graph is connected. This proves termination by induction for every prescribed partner permutation and every elimination order. It also proves a metric update: an old route whose first and last contacts with the chosen circuit are known can replace the entire intervening section by at most six zero steps in the new ribbon.

## Size and the remaining genus

Each edge of the initial reduced ribbon represents at most four actual old bands. After cutting along a circuit, the retained copies of an old edge use the corresponding parallel sides along its old private chain. Each new fan spoke at a reduced turn is a spoke of the actual cap at the corresponding actual turn. These observations extend the reduction to every stage with the same factor four. The adaptive polygon incidence estimate therefore charges \(O(m+L)\) in all. Every step imposes an independent free generator. The boundary-image calculation for the bank roots and the graph cycles shows that total boundary genus ends at one. The [infinite cyclic transfer](fixed-closed-manifold-groups-in-the-six-return-count.md#a-second-group-that-suffices-for-the-sphere-question-alone) supplies the stated sphere extension with a uniform constant.
