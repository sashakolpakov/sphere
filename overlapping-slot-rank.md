# Colour constraints on overlapping dual cycles

Consider a connected subgraph \(F\) of the dual graph using only nonexceptional face pairs for a chosen link-cluster partition. It may have loops, parallel edges and overlapping cycles. Let \(v=|V(F)|\). At each tetrahedron use its four distinct global slot labels. Each face uses three, omitting the top slot of its opposite corner's part. Split each vertex of \(F\) by these parts to obtain \(F_0\), retaining all its edges. For every dual edge join the equal global slot labels in its two incident triples. The resulting graph \(P\) has four vertices per tetrahedron and three edges per dual edge. Its number \(K=b_0(P)\) of components counts the formal local colour variables after imposing all of these equalities.

**Rank inequality.** With \(w=b_1(F)-b_1(F_0)\),
\[
 K\le v+3-\lceil w/3\rceil .
\]
This holds regardless of how the cycles witnessing \(w\) intersect. The factor \(1/3\) is sharp for generalized triangulations of \(S^3\).

Work over \(\mathbb Q\). Give the distinct global slot labels \(s\) vectors \(a_s=(1,x_s,x_s^2)\) for distinct rational \(x_s\). The three vectors on every face form a basis. Send a scalar circulation on \(P\) to a vector-valued circulation on \(F\) by summing the three lifted edge coefficients times their respective vectors on each dual edge. The map is injective by independence at each edge. Summing the local scalar conservation equations weighted by \(a_s\) proves conservation at each tetrahedron. Write \(W\) for its image in \(Z_1(F;\mathbb Q^3)\). Euler's formula gives
\[
 c:=\operatorname{codim}W=3b_1(F)-b_1(P)=v+3-K .
\]

For a fixed vector \(q\in\mathbb Q^3\), send a scalar circulation \(z\in Z_1(F)\) to \(qz\bmod W\). The common kernel of these maps for the three coordinate vectors \(q\) is exactly \(Z_1(F_0)\). To check this, decompose \(qz_e\) in the face basis on each edge. Its uniquely determined coefficients must conserve at each local slot separately.

Number the four slot vectors \(a_1,\ldots,a_4\) at a tetrahedron arbitrarily, and let \(r=(r_1,\ldots,r_4)\) span their unique relation. All \(r_j\) are nonzero. Write \(\lambda^{(j)}(q)\) for the four coordinates representing \(q\) with slot \(j\) omitted, extended by zero in position \(j\). For \(j=1,2,3\),
\[
 \lambda^{(j)}(q)=\lambda^{(4)}(q)-\lambda^{(4)}_j(q)\,r/r_j .
\]
Let \(d_j\) be the signed total divergence of \(z\) on half-edges omitting slot \(j\). It is zero for an unused omitted slot, and \(\sum_j d_j=0\). The four scalar divergences after decomposing \(qz\) are
\[
 \sum_j d_j\lambda^{(j)}(q)=-r\sum_{j=1}^3 d_j\lambda_j^{(4)}(q)/r_j .
\]
Since the functionals \(\lambda_j^{(4)}\) are independent, conservation for every \(q\) forces \(d_1=d_2=d_3=d_4=0\), which conversely suffices. These are exactly the conservation equations at the split part nodes. The argument is linear in \(q\), so it suffices to test the three coordinate vectors. This proves the common-kernel assertion, also for loops using their two signed half-edges. The three maps together inject \(Z_1(F)/Z_1(F_0)\) into three copies of the quotient of dimension \(c\). Hence \(w\le3c\).

For equality, double one tetrahedron across its entire boundary. This triangulates \(S^3\) with two tetrahedra and four distinct vertices. Use their complete vertex links as four clusters. The dual graph is two vertices joined by four parallel edges. Its split graph has four isolated edge segments, \(w=3\), and \(K=4\) gives \(c=1\). Even for a genuine simplicial sphere the proposed coefficient-one bound \(c\ge w\) fails on the boundary of the 4-simplex. Its five tetrahedra and five vertices give \(K=5,\ w=6,\ c=3\) with whole vertex links as clusters.

## Global colour multiplicity and the cost of specifying a skeleton

Take a spanning skeleton and fix its numbering, cluster partition, equality bijections and local slot orders once per unlabelled target table. Let \(s\) be the number of different global slot labels. Give them independent uniform colours from \(q=\lceil N^{1/3}\rceil\) colours. At least half the \(q^s\) assignments give a list of at most \(C_DN\) compatible face pairs, by Markov's inequality at twice the expected bound. Each assignment gives a distinct four-colour-per-tetrahedron array: every allocated global slot appears in at least one tetrahedron. This stays true after recording one colour per formal equality component, which recovers the array. It uses all four local positions; if invisible slots are omitted, the same denominator cannot be used without rechecking which labels are still represented.

Write \(B_N\) for the number of records needed to specify the chosen spanning skeletons with their numbering and gluing data before assigning colours. For connected skeletons using only good faces, in a stratum with \(w\ge w_*\), \(s\ge s_*\) and at most \(b_*\) exceptional pairs, the number of unlabelled tables is at most
\[
  2 B_N C_D^N\,
  q^{\,N+3-\lceil w_*/3\rceil-s_*}\,N^{b_*}.
\]
Indeed the remaining face table is specified by its subset of the compatible list, the exceptional pairs, and boundedly many affine maps per pair. Distinct assignments associated with the same target yield distinct complete codes, while two different targets cannot share a decodable code. The denominator counts assignments for a fixed skeleton of each target and requires no canonical choice invariant under its automorphisms. For a nonconnected good skeleton the componentwise argument gives \(K\le N+3b_0(F)-\lceil w/3\rceil\), provided its component numbering and residual connections are also encoded.

The rank theorem controls the colour-array exponent, while \(B_N\) counts the prior choices of the skeleton itself. Using the full dual graph would place the original face identifications inside \(B_N\). The [strict saving for rational homology spheres](homology-palette-saving.md) chooses vertex-disjoint cycles and a connecting tree to obtain \(B_N\le C^N\). No such encoding is established here for arbitrary overlapping meridian systems, and this inequality supplies no additional unconditional sphere exponent.
