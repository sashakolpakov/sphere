# How many extra tetrahedra can a matching record spend?

Use a matching of \(j\) pairs in the [fixed-knot cover construction](positive-genus-sphere-covers-of-one-fixed-hyperbolic-knot.md). The two balanced prefix trees use \(m=4j-2\) modules at \(j=2^h\). Extra pendant modules, when needed, cost a bounded number of cells each. The initial number of index assignments is \(j!\), all distinguished by the two ordered trees. To retain a gain of order \(N\log^*N\) on the sphere, the output may have **more than linearly many tetrahedra** in \(j\).

Suppose a construction on \(P_j\) of the matchings gives uncoloured spheres with at most \(T_j\) tetrahedra, with at most \(F_j\) of the inputs reading as any one uncoloured output. Then
\[
 \max_{1\le n\le T_j}\log S_n\ \ge\ \log P_j-\log F_j-\log T_j .
\]
If the inverse uses a fixed palette of simplex roles instead, the last bound loses a further \(O(T_j)\), which can be absorbed when targeting \(T_j\log^* T_j\). In particular it suffices that
\[
              \log(P_j/F_j)\ge c j\log j,\qquad
              T_j\le C\,j\log j/\log^* j
\]
for positive absolute \(c,C\). These two bounds imply a subsequence with \(\log S_n=\Omega(n\log^* n)\), since \(n\le T_j\) and \(\log^* T_j\le\log^*j+O(1)\). For any superexponential gain, the weaker \(T_j=o(j\log j)\) suffices under the same first condition. In the original sparser choice \(j\asymp m\log^*m/\log m\), the original \(\log(j!)\) is only \(\Theta(m\log^*m)\), so total size \(O(m)\) budgets that same gain. Starting with linearly many extra contacts gives the larger marking budget.

If the two bounds hold for every sufficiently large power of two \(j\), the conclusion extends to **every large output size \(N\)**. Take the greatest power of two \(j\le\sqrt N\). Pigeonhole as above at some \(n\le T_j=o(N)\), obtaining \(\log S_n\ge c'j\log j\). Thus \(\log S_n/(n+4)\ge c''\log^*N\). Choose one full flag on a representative of each of those sphere types. Use \(k=\lfloor(N-20)/(n+4)\rfloor\) independent letters from this stock in the recoverable sphere word. The remaining size is between 20 and \(n+23\); it is a sum of 5s and 6s, supplied by fixed flagged letters of sizes one and two with their four-tetrahedron preparation. The prefix of \(k\) chosen letters is recoverable for these fixed parameters, and forgetting the single output flag costs at most \(24N\). Hence \(\log S_N\ge k\log S_n-\log(24N)=\Omega(N\log^*N)\). This padding argument only uses the size and inverse estimates on the proposed markings. [Exact sphere-word construction](two-pillows-for-flagged-sphere-words.md)

Complete reconstruction of a matching is optional. Partition the source leaves into \(B=j/w\) fixed groups of equal size \(w\). Reading only the source group of each ordered target loses precisely \((w!)^B\) of the \(j!\) inputs per compatible record. There are \(j!/(w!)^B\) group records, with logarithm \(j\log B+O(j)\) uniformly in \(1\le w\le j\), by elementary factorial bounds. In particular one may take \(w\) of order \(\sqrt j\), giving about half the original log multiplicity while discarding all suffixes of the individual addresses. A marking with the indicated tetrahedron budget that recovers just those group assignments for the whole family would already suffice.

There is a geometric version that restores even the suffixes. Group the two banks into consecutive blocks of \(b\asymp\log j\) terminals and let \(G\) be their bipartite incidence multigraph, with no names within either shore. Define \(J(G)\) as the least size of a triangulated sphere carrying this graph as a minor. One can realize **every** permutation producing \(G\) as actual disjoint matched arcs on an ordered rim in
\[
                         O\!\left(J(G)+j\log\log j\right)
\]
tetrahedra. One auxiliary tree in the graph exterior collects the ends by hub. A permutation tangle reorders the hub packets, with all its strands cabled at once, then each packet receives its local order. Thus the full registration overhead is already \(o(j\log j/\log^*j)\). It would suffice to place the unnamed incidence graphs in spheres at the larger budget on a family with \(\Omega(j\log j)\) log multiplicity. [Hub construction, inverse and cost](unordered-contact-blocks-to-a-physical-permutation-tangle.md)

## What has been built at these budgets

* The [shared address tree on a cap reader](shared-prefix-scars-on-the-fixed-knot-contact-backbone.md) is an actual marked subcomplex of a sphere. Its size depends on longest common prefixes of successive addresses. Every matching can be read at worst-case size \(O(m+j\log j)\). For independent permutations inside consecutive groups of size \(w\), its size is \(O(m+j\log w)\) and their log multiplicity is \(j\log w+O(j)\).
* A separate [longitudinal surgery](routing-fixed-knot-surgery-loops-through-a-spanning-tree.md) keeps the actual matched edges in the marked graph of a sphere. It allows arbitrarily overlapping cancelling circuits and costs the sum of their lengths, in addition to the original linear size. On two balanced trees the proved worst-case cost is \(O(j\log j)\). For graphs admitting short successive insertion paths it can remove linearly many handles at linear cost.
* The [two surviving prefix trees](prefix-matchings-recovered-after-unwelding-fixed-knot-covers.md) encode matchings in the slots of the original knot-cover modules. An auxiliary eight-slot tree can record every one of the \(j!\) matches with \(m\sim j\log j/\log(8^8/7^7)\) modules. The [exact count](rooted-contact-trees-and-recoverable-cyclic-knot-covers.md) proves this leading price is optimal if the output must itself be one of these rooted contact-tree covers.
* A [single binary tree with its leaves on the boundary of a ball](one-unordered-binary-prefix-tree-carries-the-sphere-count.md) supplies a different reservoir of addresses. With \(j\) leaves, there are \(\exp(\Theta(j\log\log j))\) distinct boundary orders having at most \(5j/2\) consecutive runs summed over the locally filtered lists. These are combinatorial possibilities. Subfamilies of this logarithmic size would retain an iterated-log gain even at cost \(O(j\log\log j/\log^*j)\). The local run bound does not price the junctions needed to embed the tree with those particular boundary orders.

For the physical prefix reader its capacity at \(B=\lfloor j\log_2j/\log^*j\rfloor\) nodes is known sharply. The base-two logarithm of the number of records is \((1+o(1))B\), even when both banks optimize a shared binary dictionary. [Proof of the marking capacity](sharp-matching-count-at-the-iterated-log-prefix-budget.md)

The tested markings recover the complete matching, and reducing it to group assignments enlarges the allowable inverse fibres explicitly. Achieving the smaller cost on a family of the stated logarithmic size is the outstanding geometric estimate.
