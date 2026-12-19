# Reading dihedral packet registrations from sparse inverse columns

In the [Gram reduction](the-cycle-presentation-and-gram-determinant-in-the-dihedral-action.md#the-determinant-and-deletion-of-surplus-packets), a passing record restricts to \(t\) active eight-site packets on \(t+1\) cycles of \(F\). These cycles are the vertices of two connected plane charts, with matching edges \(P\) and \(L\), respectively. Registering the charts means identifying their vertices and the slots in their cyclic orders. Write \(o\) for the chosen root vertex. The signed incidence matrix \(M\) has the nonroot vertices as rows and the packets as columns. Give alternate sites of each packet signs \(+,-\) and sum those signs at each vertex. The full column, including the root coordinate, has sum zero. Write \(d_f\) for the number of slots at \(f\) *after* restriction to the active sites. Thus \(\sum_f d_f=8t\).

**Theorem.** Fix any field and suppose \(M\) is invertible in it. If every column of \(M^{-1}\) has at most \(B\) nonzero entries, the number of rooted registered chart pairs up to simultaneous renaming is at most \(\exp(O((1+B)t))\). The implicit constant is absolute. In particular the bound is exponential at fixed \(B\), even when the vertex degrees are unbounded. If the original stock has \(k\) packets before taking the active core, the bound for passing records is \(\exp(O(k+Bt))\), by the inverse of the Gram reduction.

### A weighted packet sum gives a path

Keep the two chart copies of each vertex \(f\) separate. An installed registration identifies corresponding slots at the two copies. In a packet, alternate \(P\)-edges in the first chart with \(L\)-edges in the second by using these slot correspondences. Orient the circuit so its \(P\)-edges point from negative to positive slots. Its \(L\)-edges then point from positive to negative. The boundary of the directed chart edges at a vertex, summed on each side independently, is the full signed incidence column on the \(P\) side and its negative on the \(L\) side.

Suppose a weighted sum of \(s\) packet columns is nonzero at the next target \(f\) and zero at every other uninstalled vertex. The currently installed vertices may have any coefficients. On the \(8s\) sites used by the sum form the following finite graph.

* At installed vertex pairs use a separate node for each pair of corresponding slots. A circuit continues between charts at the same slot.
* At every uninstalled vertex keep its two chart copies separate, and merge the slots on each individual copy into one node.
* Retain the directed chart edges, carrying the weights of their packets.

At each slot node of an installed pair the boundary is zero separately. At an uninstalled node the boundary is the corresponding signed coefficient with its chart sign. The only two nodes with nonzero boundary are the copies of \(f\). They lie in the same connected component since the sum of a boundary on any component is zero, over any field. A simple undirected path between them uses at most \(8s\) chart edges. This is the [merged-circulation port argument](linear-combinations-recover-four-coloured-polygon-ports.md#a-literal-walk-despite-cancellations) with each original circuit of length eight.

### Degree-ordered decoding

Encode the rooted charts separately, mark the root correspondence and install it. Rooted plane maps on \(O(t)\) slots cost \(O(t)\) bits in total. Supply one cyclic offset per source vertex, referred to canonical local slot enumerations in the two rooted maps. The destination vertex will be learned from its program. All offsets together cost \(O(\sum_f\log(2+d_f))=O(t)\) bits. The case \(t=0\) is already covered by the Gram reduction.

Sort the nonroot source vertices by nonincreasing \(d_f\), breaking ties in the rooted first chart. For \(f\), the packet support of \(M^{-1}e_f\) gives the required path. Store this path as instructions on its first-chart vertex \(f\). Select the starting slot, follow the indicated chart edges and distinguish two types of transition. An installed crossing uses the stored offset at the current slot. A local switch stays on the same chart copy and selects an outgoing slot there by its local index. At a port of degree \(a\) such an index costs \(O(\log(2+a))\) bits. Every local switch of this path is at a vertex which, when the path was chosen, had degree at most \(d_f\). The last chart edge reaches the true other copy of \(f\). Install the new correspondence and its stored offset.

Writing \(\ell_f=|\operatorname{supp}(M^{-1}e_f)|\), this code costs
\[
                 O\!\left(t+\sum_{f\ne o}\ell_f\log(2+d_f)\right)
\]
bits, including program lengths. Lengths and instruction boundaries can be given with unary step counts and self-delimiting slot indices. In particular the sum is \(O(Bt)\) under the hypothesis, since \(\sum_f d_f=8t\). No packet names, field coefficients, or inverse matrix entries are part of the encoding.

### Dense inverses with reusable earlier coordinates

One can reuse previously obtained coordinate vectors. Take any successful order starting with the root and put \(D_f=\max\{d_j:j\text{ is still uninstalled just before }f\}\). Suppose each \(e_f\), **modulo earlier nonroot coordinates**, is a linear combination of at most \(s_f\) original packet columns. Equivalently a straight-line program may produce \(e_f\) using fresh packet terms and any linear combination of earlier outputs \(e_j\). Then the bound is
\[
                 O\!\left(t+\sum_{f\ne o} s_f\log(2+D_f)\right)
\]
bits. In particular a linear value of the sum gives an exponential count even for a dense inverse. Only terms present modulo the earlier coordinates are charged. Each contributes one occurrence to \(s_f\), regardless of its coefficient.

The path proof uses exactly the required vanishing at other uninstalled vertices. The order need not be encoded. Store a program at each source and try the programs in a fixed repeated scan. A crossing instruction must wait for its named port's registration. A local switch always uses the indicated slot on its own chart, including if the port has subsequently been registered. Each completed program therefore has the same endpoint as in its construction. At a stall the first remaining program of the successful order would be executable. A self-delimiting local index is priced at the degree of the actual switch vertex, which stays fixed during these scans. Relations involving arbitrary intermediate vectors in an arithmetic circuit require a separate way to turn those vectors into registered ports or reusable paths.

For instance, take columns \(m_1=e_1\) and \(m_i=e_i-e_{i-1}\) for \(i>1\). The literal inverse columns have support sizes \(1,\ldots,t\), while \(e_i=m_i+e_{i-1}\) uses one fresh term per step. The ordered bound is linear when the vertex degrees are bounded. This example illustrates the matrix criterion without requiring realization of a particular chart.
