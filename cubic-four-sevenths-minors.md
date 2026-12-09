# A four-sevenths selection for binary cubic incidence matrices

Every nonsingular binary matrix of order \(r\) with at most three ones in every row and column has a block-triangular submatrix of order at least \(4r/7\), with nonsingular diagonal blocks of order at most three. This requires no connectedness or geometric assumption. Combining the result with the cubic-amalgam presentation gives \(C^a(a+1)^{3a/7}\) for the number of actual sphere subgroups of index \(6a\), including nonnormal ones.

## Overlapping four-cycles

Work on the simple bipartite support graph of the current nonsingular binary matrix. Suppose two distinct four-cycles share a vertex. Their sets of incident edges there meet, since its degree is at most three. If they share a two-edge path, its two ends have three common neighbours: the midpoint and the two distinct vertices completing the cycles. Both degrees are at most three, so those row or column supports are identical, contradicting binary nonsingularity. Sharing two disjoint edges is impossible for distinct bipartite four-cycles, since each would occupy the same two rows and two columns and use all four entries. The cycles consequently meet in exactly one edge and form two squares on three rows and three columns. The shared row is saturated inside the union, and each other row has at most one neighbour outside. The three independent rows thus have \(u\le5\) columns in their collective support.

Select three of these columns giving an invertible three-by-three block. Discard the other \(u-3\) columns in this neighbourhood. The remaining columns vanish on the three selected rows and retain independence on the other rows. Choose an equally large square nonsingular restriction there. Its certificate extends by placing the new block first in a lower triangular order. This retains three units for the \(u\) units removed, hence at least \(3u/5\). Repeat until all remaining four-cycles are vertex-disjoint, allowing components to split.

## Disjoint four-cycles and matching parity

A nonempty binary nonsingular residual matrix has an odd number of perfect matchings in its support, by expansion of the determinant modulo two. Order its four-cycles in any fixed way. Pair every perfect matching possessing an alternating four-cycle with the result of flipping its first such cycle. After the flip, that same cycle is still alternating. Every other four-cycle is vertex-disjoint from it and keeps its status. This fixed-point-free involution pairs all matchings having an alternating four-cycle. Hence some perfect matching has none.

Contract its matched pairs and direct each off-matching entry from its row's pair to its column's pair. There are no loops or parallel arcs. Opposite arcs would give an alternating four-cycle. Each vertex has indegree and outdegree at most two, so the resulting oriented graph has maximum *total* degree at most four. Ai, Gutin, Liu, Yeo and Zhou prove that such a graph on \(s\) vertices has a feedback vertex set of size at most \(3s/7\). Their corollary permits disconnected graphs. Its complementary induced acyclic set has size at least \(4s/7\). A reverse topological order of these pairs gives a lower triangular submatrix with ones on the diagonal. Combining with the earlier blocks, each retaining \(3/5>4/7\) of the order removed, proves the theorem. [Ai–Gutin–Liu–Yeo–Zhou, *Feedback vertex sets of digraphs with bounded maximum degree*, Theorem 2.1 and Corollary 2.2](https://arxiv.org/pdf/2512.01676#page=3)

## Counts at the subgroup index

For an actual torsion-free index-\(6a\) subgroup of \(\Lambda=S_3*_{C_2}S_3\), the signed cotree crossing matrix has at most three raw incidences per row and per column. If \(b_1(H/R_H;\mathbb F_2)\le b\), the matrix has a nonsingular binary minor of order \(r\ge(h-b)_+\), where \(h\le a\) is the chosen cut-component graph's cycle rank. The ranks agree over all fields of characteristic two since the entries lie in their prime field. The four-sevenths theorem and the parity port decoder recover at least \(4(h-b)_+/7\) pairs, with search radius at most five. A repeated occurrence may disappear from the binary support, and the decoder accounts for this by pairing ends of the same circuit at a port. The lesser total genus \(q_0\) of the two cut-surface families satisfies \(2q_0\le b\).

The number is therefore bounded by
\[
 C^a(a+1)^{2q_0+h-(4/7)(h-b)_+}
 \ \le\ C^a(a+1)^{(3a+11b)/7}
\]
for \(b\le a\), with the ambient bound available for larger budgets. When \(b=0\), the sewn genus is \(g=h\) and \(q_0=0\). This gives \(C^a(a+1)^{3g/7}\) for the mod-two homology-sphere count at fixed sewn genus and \(C^a(a+1)^{3a/7}\) in total. Every sphere subgroup is included. For \(q\) a power of two with \(q\ge(a+1)^{11/7}\), summing exact Betti strata bounds the full reciprocal additive-representation sum by \(C^a(a+1)^{3a/7}\). The separate \(4a/9\) exponent applies over every field, including the whole rational homology sphere class, in which two-torsion may occur. These bounds remain superexponential. [Graph presentation and parity decoder](cubic-spot-pairing-count.md) · [Every-field comparison](cubic-five-ninths-minors.md)
