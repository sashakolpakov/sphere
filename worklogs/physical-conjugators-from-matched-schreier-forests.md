# Physical partner strands from several partially agreeing Schreier motions

Write \(p(f)\) for the size of a prepared, two-ended permutation ball on a specified numerical order of sites. Fix \(r\) pairs of permutations \(g_a,h_a\) on two banks of \(j\) sites and a matching \(\pi\) between the banks. The total supplied size of the \(2r\) generator ports is \(T\). For any edge \(v\to g_av\) satisfying
\[
                 \pi(g_av)=h_a\pi(v)
\]
we may select that directed edge with its generator label. Choose any collection that forms an undirected forest, including all remaining sites as singletons. On the target use the image forest, with the same edge directions and labels. Pick one root per component, with its matched root on the other shore. The plane rooted type of a component includes the signs and labels of the incident edges, ordered by a fixed order on signed labels.

Order the components on each shore first by rooted type, then by increasing numerical root within type. Let \(\rho\) be the permutation between these two lists induced by \(\pi\). It permutes only components of the same type. There are absolute constants depending only on \(r\) such that
\[
     p(\pi)\ \le\ C_r\big(j+T+p(\rho)\big),
     \qquad p(\rho)\ \le\ C_r\big(j+p(\pi)\big).
\]
All \(j\) original pairs occur as disjoint strands in the first bound. In particular, a connected agreement forest needs no residual permutation. Different forests, roots and generator charts may be chosen for different inputs. In the construction an encoder knows the matching; its recovery from the resulting physical port is just strand tracing.

## An ordered port for the full traversal of a generator forest

Use \(K=2r+1\) slots per vertex, ordered as one distinguished slot \(*\) and one slot for each signed generator. Use the following permutations on these \(Kj\) positions:

* \(S\) interchanges \((v,+a)\) and \((v,-a)\) for the selected outgoing edges of label \(a\) at \(v\). It fixes all other positions.
* \(U\) acts on slot \(-a\) by \((v,-a)\mapsto(g_av,-a)\) and fixes the positive and distinguished slots.
* \(R\) rotates the \(K\) slots cyclically at every vertex.

In vertex-major order, all the independent local permutations in \(S\) and \(R\) have ports of total size \(O_r(j)\). To implement \(U\), transpose the \(j\)-by-\(K\) array into slot-major order, use the supplied \(g_a\) ports in separate blocks, and transpose back. The two rectangular transposes cost \(O_r(j)\), including end collars. Thus \(A=USU^{-1}\) is a port for the simultaneous disjoint exchanges of the two slots at the ends of each selected forest edge. Repeated occurrences of a numerical vertex in different edges use distinct signed slots. This remains true for an incoming and an outgoing edge of the same generator.

The cycles of \(D=RA\) are exactly the components of the forest with all their slots. Initially \(R\) has one cycle per vertex. Multiplying by the transposition of any selected edge splices the two cycles containing its endpoints, since the edges used so far are a subforest. At the end each component gives one cycle. A matching of the rooted signed-labelled trees intertwines both \(A\) and \(R\), so taking the orbit from the distinguished slot of the root lists all the slots in corresponding orders on paired components.

The [orbit-list port](reading-the-orbit-of-a-prepared-permutation-port.md) puts the vertices of each \(D\)-cycle into just this order as actual strands. Across components it concatenates the lists in increasing numerical order of their representatives. Use \((v,*)\) at each chosen root; their order is numerical root order. Restrict the port to distinguished slots at **all** vertices, keeping their two induced orders. This yields one disk tangle between the numerical bank and its concatenated component traversals with total size \(O_r(j+\sum_a p(g_a))\). The component lists are consecutive, and each vertex occurs once. Apply the same construction with the \(h_a\) on the opposite shore. This argument requires no bound on the diameters of the components and no generator that traverses an entire component by itself. [Composition, cabling and rectangular transpose](prepared-strands-for-composition-and-cabling.md) · [Restriction to selected strands](matching-conjugator-cost.md)

## Sorting component types costs linear total size

Use a self-delimiting binary description of a rooted forest component. A depth-first list of opening and closing brackets and fixed-length signed edge labels, in the deterministic child order, gives a prefix code of length \(O_r(v)\) on types of components with \(v\) vertices. The closing bracket of the root terminates the record. Sort the *component representatives*, one per component, stably by this code. In each current code prefix, a stable binary partition of its remaining records costs at most a constant per record in that packet plus a constant per nonempty packet. Stop at complete words. Each representative passes through at most its code length many partitions; the number of nonempty packets is bounded by the same sum plus one. Composing recursively in the two output disks, as in [entropy-adaptive routing](a-surgery-clock-with-fixed-exterior-sites.md#access-and-registration), costs \(O_r(j)\) in total. Single-child prefixes may also simply be skipped. By stability, roots of the same type remain in their original increasing order.

Prepare this one macro port and cable each component strand by its number of vertices. The extra cost is linear in the sum of these widths. Thus the full list can be put in type-then-root order at \(O_r(j)\) additional total size, even if components of many different types are interleaved on the original numerical bank. The macro port for \(\rho\) can also be cabled once by these widths. Corresponding traversals in matched components agree term by term. Between the two traversal changes of coordinates the cabled \(\rho\)-port consequently joins exactly the partners prescribed by \(\pi\).

Conversely restrict a supplied \(\pi\)-port to the chosen roots and their images and sort the two lists of representatives stably by the same type codes. This directly gives the claimed bound for \(p(\rho)\). The types, the forest and the roots may be supplied to this reverse construction by the encoder; the bound is an existence statement for these specified choices. In particular \(\rho\) can be supplied by any joint direct-sum port for its within-type permutations, potentially cheaper than making them separately.

## A transitive action, and its application to the contact spheres

If \(g_1,\ldots,g_r\) act transitively and all \(h_a=\pi g_a\pi^{-1}\), take any spanning tree of the source Schreier graph. For fixed \(r\) and a source with \(\sum_a p(g_a)=O_r(j)\) one has
\[
       j+p(\pi)\ \asymp_r\ j+\sum_a p(\pi g_a\pi^{-1}),
\]
where the constants also incorporate the supplied linear source bound. One direction is the forest theorem; the converse composes \(\pi,g_a,\pi^{-1}\) for each \(a\). Every simultaneous conjugator enjoys the first bound, including the distinct possible images of one root. More generally one can omit any incompatible generator edges and apply the component-permutation bounds to the remaining trees. This gives a geometric extension of the earlier [partial-motion decoder](marking-budget-for-iterated-log-sphere-growth.md#recovering-partners-by-following-several-bank-motions), which yielded a closed description from combinatorially readable motions alone. Here the hypotheses price the motions as actual ports and the conclusion gives actual individual partner strands.

In particular, take \(j\) contacts in the original hyperbolic-knot cover with \(m\) sheet modules. Use the constructed \(\pi\)-port as the exact return tangle in the [simultaneous longitudinal surgeries](longitudinal-surgery-with-a-different-return-matching.md). Each relative cycle is then a singleton. The resulting triangulated \(S^3\) keeps the entire original coloured sheet graph and costs
\[
                         O_r\big(m+j+T+p(\rho)\big).
\]
This proof applies even if the two chosen sets of motions generate different orbits away from the selected edges. For example, if their compatible edges include a spanning tree after the deletion of at most \(s\) of that tree's edges, there are at most \(s+1\) components, and the ordinary sorting bound prices the residual at \(O((s+1)\log(2+s))\). The type grouping gives linear cost for the entire residual when there are boundedly many components of each rooted type, however many different types occur. If \(m=O(j)\), an iterated-log lower bound would follow from \(\exp(\Omega(j\log j))\) input matchings with \(T+p(\rho)=O(j\log j/\log^*j)\) on all large dyadic widths, by the existing fixed-knot count and padding argument. The construction gives the price for any such supplied family; multiplicity at that price remains to be established.

## Independent translations of interleaved connected tiles

Let \(G\) be a finite group with \(r\) ordered generators, in the [common linear-size port order for finite groups](two-sided-group-actions-and-schreier-fibres-in-linear-sphere-charts.md). Use their right multiplications as the motions on both shores. Partition each of two copies of \(G\) into arbitrary nonempty connected tiles in its Cayley graph. Suppose \(\pi\) sends each source tile onto a target tile by left multiplication by an element depending on that tile. There is no requirement that the tiles form intervals in the numerical order, be cosets, or have small diameter. Let \(\rho\) match the two lists of tiles, sorted by shape up to left translation, then by numerical root among the copies of one shape as specified below. At \(j=|G|\) the matching itself and this repeated-shape permutation have comparable costs:
\[
                    j+p(\pi)\ \asymp_r\ j+p(\rho).
\]

In fact a rooted signed generator tree determines its whole embedded tile relative to its root. Multiply the signed generator steps down each root path to recover every group element of the tile in coordinates translated by the inverse of the root. For each shape take the minimum tree code among all choices of root and labelled spanning tree; the length-first lexicographic order suffices. Equal minima are equivalent to translation of the two tiles, since one such rooted embedding determines the whole vertex set, and translations preserve all labelled right steps. On each source tile choose a minimizing rooted tree, resolving ties by its numerical bank. Transport it by the given \(\pi\) on that tile. The target root is thus specified even when the shape has translational symmetries. Apply the theorem to these trees. The motions cost \(O_r(j)\), and sorting by the full translation shape is already included. Every such rearrangement has a linear-size physical port whenever each shape has bounded multiplicity. To make the macroordering canonical even for symmetric shapes, break shape ties on each shore by the least numerical site of the tile.

Specifically, the traversal port between numerical sites and consecutive tile lists has size \(O_r(j)\) before type sorting. Restricting it to one independently chosen site per tile gives a port between numerical order of those sites and the existing tile-block order. Reflect and cable it by tile widths to put the whole blocks in the new representative order, preserving their internal traversals. The cables on the two shores need not use the same representative inside a tile. Type sorting now breaks ties by least numerical site on each shore, independently of \(\pi\). The reverse estimate with this alternative convention uses the same transfer on representatives: first restrict \(\pi\) to the actual matched roots, then change both root orders to least-site order with the traversal ports. Hence the displayed equivalence also holds for the canonical lists of tiles given just their two partitions.

For a square grid use either two modular coordinate increments on a torus, or place ordinary polyominoes in a rectangular subgrid of such a torus and retain only their nonwrapping edges. No cut follows a long row to deposit its partner on a differently placed tile. The full knot contact record therefore has an actual closed sphere realisation in \(O(m+j+p(\rho))\) tetrahedra for every such pair of tiled banks.

The [finite permutation check](verify_physical_schreier_forest_lists.py) compared the slot-contour and cabled reconstruction with the intended partners on 28,368 forests. They included 13,229 cases in which the two motion tuples disagreed away from the selected edges, and all 720 relabellings of the two coordinate increments on a six-site grid. The size and topology bounds use the relative port constructions proved above.
