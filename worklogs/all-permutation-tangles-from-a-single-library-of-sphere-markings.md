# Realizing every matching from a library that realizes only some permutations

Let \(t_m(\pi)\) be the minimum size of a triangulated ball with two marked ordered banks and disjoint strands carrying \(\pi\), in the [registered port convention](prepared-strands-for-composition-and-cabling.md). The cost includes the ambient ball. Put \(W(m)=\max_{\pi\in S_m}t_m(\pi)\).

Suppose that at one width \(s\ge5\), a library of \(K\ge4\) **distinct permutations** has ports costing at most \(h\) each. No condition on its generators, parity, conjugacy types, or fraction of the symmetric group is needed. For **every** \(n\ge 2s\log(2s)\),
\[
                    W(n)\ \le\ C\, n\log n\,\frac{s+h}{\log K}.       \tag{1}
\]
Here and below \(C\) denotes an absolute constant. The output consists of actual disjoint strands for the specified input matching. All choices of local chart changes are charged. In particular a sequence of single-width libraries with \(\log K/(s+h)\to\infty\) gives \(W(n)=o(n\log n)\) at **all** large widths.

## Using the same conjugations in independent packets

Take the larger parity class of the library. If it is odd, multiply all its permutations on the same side by the fixed transposition of the first two stations. Its port, the identity port and their end charts cost \(O(s)\). The resulting \(A\subseteq\operatorname{Alt}(s)\) has \(|A|\ge K/2\). Each of its elements has a prepared port of size \(O(s+h)\) by the one-time preparation theorem. The group is nonabelian simple for \(s\ge5\). Lifshitz's product theorem supplies fixed \(g_1,\ldots,g_q\in\operatorname{Alt}(s)\) with
\[
 \operatorname{Alt}(s)= A^{g_1}\cdots A^{g_q},
 \qquad q\le C\frac{\log(s!)}{\log K}.
\]
Indeed choose the number of factors in Theorem 1.2 so that \(|A|^{cq}\ge|\operatorname{Alt}(s)|\). The choices of \(g_i\) depend only on the library. This is the group-theoretic input to (1). [Lifshitz, *Completing the proof of the Liebeck–Nikolov–Shalev conjecture*, Theorem 1.2](https://arxiv.org/html/2408.10127v1#S1.Thmthm2)

Consider \(b\) consecutive rows of \(s\) wires apiece. In each row request any permutation, independently. Use an optional transposition per row to handle its parity. For the remaining even permutation choose its factor from each of the \(q\) fixed conjugates. At factor \(i\) all rows use the same pre- and post-permutations \(g_i,g_i^{-1}\), while the members of \(A\) between them vary by row.

A binary sorter gives either fixed conjugator a port for \(O(s\log(2s))\) tetrahedra. The cost of applying **the same** conjugator on all \(b\) rows is \(O(s\log(2s)+bs)\). Transpose the \(b\times s\) grid, cable each complete strand of the prepared conjugator to width \(b\), and transpose back. Cabling a complete strand pays for its two apertures and its final cable, once. Each varying middle factor goes in its own row box. These boxes occupy consecutive subintervals of the global end diameters. They can be assembled in a single layer by using the product of the complementary strips and a linear-size boundary chart, for \(O(bs)\) beyond the supplied row costs. Prepare the primitive ports once and use the coefficient-one prepared composition bound across layers. Thus the independent row requests have a common realization for
\[
                     O\bigl(q[b(s+h)+s\log(2s)]\bigr).              \tag{2}
\]
The logarithmic startup in (2) occurs once per factor across *all* rows. Applying generic conjugators separately in each row would lose (1). For a given finite library, exhaustive search in the finite group finds the conjugators and a factorization of each requested even permutation. No running-time estimate is needed here. [Cabling and additive composition, formulas (1)–(4)](prepared-strands-for-composition-and-cabling.md)

## Arbitrary widths and arbitrary requests

Factor a grid size \(n'\) with \(n\le n'\le2n\) as \(s^d a\) where \(d=\lfloor\log_s n\rfloor\) and \(a=\lceil n/s^d\rceil\le s\). Omit the final dimension if \(a=1\). Embed the desired request in \(S_{n'}\) by adding fixed sites at the end.

A grid with side lengths \(k_1,\ldots,k_D\le s\) routes every permutation in at most \(2D-1\) layers of independent line permutations. To prove this, treat the \(k_1\)-site lines in the first coordinate as the rows. Make a bipartite multigraph between the initial and final rows with one edge per wire. It is \(k_1\)-regular, so repeated application of Hall's theorem decomposes its edges into \(k_1\) perfect matchings. First permute each initial row to send its wires to their matching colours. At each colour the desired transfer is a permutation on the remaining coordinates. Route those requests in parallel by induction, then correct the order inside each final row. All choices give actual registered ports when the finite permutations in the layers are implemented.

Each layer can be placed with its active lines consecutive at a cost \(O(n')\) for changing coordinates. In a lexicographic chart with active coordinate between two other groups, transpose that coordinate and the following group inside each prefix block. To undo the chart change use the inverse transpose. Both estimates follow from the linear \((u\times v)\)-transpose for arbitrary rectangular sides. For a layer of width \(k\le s\), put \(\lfloor s/k\rfloor\) consecutive \(k\)-lines in each \(s\)-site row, padding its unoccupied end with fixed sites. Since \(k\lfloor s/k\rfloor\ge s/2\), there are at most \(2n'/s+1\) rows. The last row can be padded too. After (2) is used, forget the dummy strands in that layer and coarsen the end charts, using order-preserving collars linear in the total number of sites. This keeps the paths of the active strands. It permits a different packing in the next layer.

Now \(n'\ge s\log(2s)\) absorbs the conjugator startup in (2). There are \(O(\log n/\log s)\) layers. Their prepared costs add, with at most \(O(n')\) further work per composition. Finally forget the \(n'-n\) outer padding strands. Substitution of \(q\) into (2) gives (1), including when \(n\) is far from a power of \(s\). [Rectangular transpose and relative chart operations](adaptive-routing-of-sparse-catalogue-supports.md#relative-port-operations)

## From sphere enrichments back to the original contacts

Let \(S_m\) count unlabelled \(m\)-tetrahedron spheres. Each such sphere gives a matching on \(s=2m\) numbered cyclic sites from the two visits of an Euler circuit in its tetrahedron dual. At most \(24^m6^{2m}\) face tables give a particular matching, since the matching gives the dual and the port assignments and affine face maps recover the table. The matching seen as a fixed-point-free involution has a two-bank port of size \(O(m)\), by using both directions of each private chord and separating the banks. Consequently at some absolute \(C_0,C_1\) there are at least \(S_m e^{-C_0m}\) distinct permutations at width \(2m\) and cost \(C_1m\). This construction does not use any identification of the old enrichment with the desired contact labels. [Involution construction](expanding-theta-port-reduction.md#from-a-sphere-to-an-involution-port) · [Opening the axial cylinder into a ball](expanding-single-cycle-permutation-ports-for-sphere-counts.md#consequence-for-the-sphere-count)

In particular the following three statements are equivalent.

1. \(\limsup_m m^{-1}\log S_m=\infty\).
2. Single-width registered libraries exist with \(\log K/(s+h)\) unbounded.
3. \(W(n)/(n\log n)\to 0\).

The Euler construction gives \(1\Rightarrow2\). Inequality (1), first fixing a library and then letting \(n\) range over *every* sufficiently large width, gives \(2\Rightarrow3\). To see \(3\Rightarrow1\), close the \(n!\) ports by a cone on their standardized boundaries and mark their strands and rims. At most \(\exp(O(W(n)+n))\) finite markings occur on any uncoloured sphere of that size. Since the port has \(2n\) distinct terminals, \(n=O(W(n))\). Pigeonholing over sizes up to \(O(W(n))\) proves the implication.

There is a quantitative version for the iterated logarithm. If \(\log S_m\ge c m\log^*m\) at every sufficiently large dyadic \(m\), take \(m\) the largest power of two at most \(\sqrt n\). Equation (1) with \(s=2m\) gives \(W(n)=O(n\log n/\log^*n)\) for every large \(n\). Conversely this worst-case cost on all large dyadic widths supplies \(n!\) matchings and hence the all-size sphere rate by the [word-padding argument](marking-budget-for-iterated-log-sphere-growth.md). Thus even a gain proved by an enrichment whose own spheres forget their original contact partners can be converted to **all** the physical matchings at the corresponding scale.

The finite-scale input still sought is a library with growing \(\log K/(h+s)\). The group theorem gives the conversion from any such input without needing the input family itself to realize an arbitrary permutation.
