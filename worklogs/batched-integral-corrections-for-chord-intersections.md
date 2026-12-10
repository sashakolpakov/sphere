# An integral correction for every signed chord diagram below the sorting scale

Let \(K\) be the signed intersection matrix of \(g\) oriented chords with distinct endpoints on one circle. There is an integral matrix \(C\) satisfying

\[
C-C^{\mathsf T}=K
\]

such that applying \(C\) to \(g\) independent formal inputs takes \(O(g\log g/\log\log g)\) additions and subtractions for sufficiently large \(g\). The circuit is chosen for the given chord diagram. Copying a wire and choosing its input index are free in this arithmetic model. In addition, an explicit family with \(\exp(\Theta(g\log\log g))\) distinct rooted diagrams admits \(O(g)\) circuits. These assertions concern the intersection form on the complementary generators in the [doubled-leaf construction](linear-first-disk-system-for-doubled-leaf-matchings.md).

## Sharing an expensive half across occurrences

Let \(L\) be an integral skew matrix of size \(s\), and fix \(T\) with \(T-T^{\mathsf T}=L\). Suppose \(A_1,\ldots,A_t\) each extract an ordered list of \(s\) coordinates from the global input. Different lists may overlap. Put \(D=\sum_i A_i\). Then

\[
 C_L=D^{\mathsf T}TD-\sum_{i<j} A_i^{\mathsf T} L A_j,
 \qquad
 C_L-C_L^{\mathsf T}=\sum_i A_i^{\mathsf T} L A_i.
\]

Indeed, expanding \(D^{\mathsf T}LD\) produces both ordered cross terms for each pair. Since \(L^{\mathsf T}=-L\), taking the skew part of the subtracted term removes exactly those two terms. This also proves the diagonal identity when coordinates occur in several lists.

To evaluate the correction, compute \(z_i=A_i x\) and \(w=T\sum_i z_i\). Visit the lists backwards, accumulating the suffix \(v_i=\sum_{j>i}z_j\). Add \(w-Lv_i\) to the output at the coordinates of list \(i\). The inputs remain independent throughout. If \(L\) acts in \(O(s)\) additions, this costs \(O(ts)\) plus **one** application of \(T\). On disjoint copies the correction has block \(T\) on and below its diagonal and \(T^{\mathsf T}\) above it. Its cross-block entries are the freedom that makes sharing possible.

## The permutation form

Order the openings by \(1,\ldots,g\) and let \(p_i\) be the closing rank of chord \(i\). For now put all openings before all closings. For \(i<j\), \(K_{ij}=1\) when \(p_i<p_j\), and \(K_{ij}=0\) otherwise. Below the diagonal use skew symmetry. Write \(U_{ij}=\mathbf1_{i<j}\) and \(V_{ij}=\mathbf1_{p_i<p_j}\). Then \(K=V-U^{\mathsf T}\) and applying the full \(K\) costs \(O(g)\) by suffix and prefix scans in the two orders. For a local permutation of size \(s\), its strictly upper triangular part is one possible integral half and costs at most \(O(s^2)\) additions.

Fix an integer \(h\ge2\). At any node take the \(m\) points in their inherited opening order. If \(m\le h\), record this permutation as a small occurrence and stop. Otherwise partition closing ranks into \(h\) consecutive slabs of sizes differing by at most one, and partition opening positions into consecutive batches of at most \(h\), using \(\lceil m/h\rceil\) batches. Resolve the pairs as follows.

1. For points in **different batches and different slabs**, use the usual upper triangular half. Its action at a point is the sum of the input weights in cells with strictly greater batch and strictly greater slab. Aggregate weights by cell, do one suffix sum in each direction on the rectangular grid, and copy the appropriate strict suffix to each point. The grid has \(h\lceil m/h\rceil\le m+h\) cells. This costs \(O(m)\), including addition to the global output.
2. For points in the **same closing slab**, recurse on that slab.
3. In each **opening batch**, record a local permutation by sorting first by closing slab and then, within a tie, by *decreasing* opening position. Its skew form gives the correct entry for two points in different slabs of this batch. Two points in the same slab and batch contribute zero to this local form, since their two orders disagree. Step 2 handles that pair in full.

For each pair in opening order, the first step contributes precisely its ordered comparison if both coordinates separate. Otherwise the recursion or the small occurrence contributes the comparison exactly once. At a leaf the direct local permutation accounts for all remaining pairs. Thus the sum of the grid skew parts and the pulled-back small skew forms is the required \(K\).

At each recursion depth the node sizes sum to at most \(g\). After \(d\) balanced splits each node has at most \(\lceil g/h^d\rceil\) points. The total size of the grids and the total length of all occurrence lists are each \(O(g(1+\log_h g))\). Group the small occurrences across **all** nodes by their literal local permutation, including its size. There are at most \(\sum_{s=1}^h s!\le 2h!\) types. Apply the sharing identity once per type. The cost for the entire correction is

\[
 O\bigl(g(1+\log_h g)+h!\,h^2\bigr).
\]

Take \(h=\max(2,\lfloor\sqrt{\log g}\rfloor)\) for large \(g\). Then \(h!h^2=g^{o(1)}\) and \(\log h=\Theta(\log\log g)\). This proves the asserted bound. The computed matrix can have entries outside the triangular comparison relation. Its skew part is prescribed. A query for the ordinary dominance sums of formal weights would prescribe the entire matrix and is a different operation.

For interspersed endpoints, orient each chord from its first position \(a_i\) to its last \(b_i\), and set \(X_{ij}=\mathbf1_{a_i<b_j}\). The full signed chord matrix is \(V-U^{\mathsf T}+X^{\mathsf T}-X\). Subtract \(X\) from the permutation correction, at a cost of one further linear scan. Other chord orientations conjugate both forms by the same diagonal sign matrix. [Endpoint calculation](integral-skew-corrections-and-permutation-prefixes.md)

## Independent blocks at linear arithmetic cost

Use \(b\) consecutive groups of \(2h\) endpoints each. Within each group put all \(h\) openings before the closings and choose their permutation independently. The actual chord matrix is block diagonal, since different groups have disjoint intervals. From the rooted endpoint order one reads every chosen permutation. There are exactly \((h!)^b\) diagrams at \(g=bh\). With \(b\ge h!h\), the same sharing identity gives \(O(bh+h!h^2)=O(g)\) operations. For example, taking \(b=h!h\) gives \(\log((h!)^b)=\Theta(g\log h)=\Theta(g\log\log g)\). Forgetting an origin and direction on the endpoint circle costs at most \(4g\) readings.

## Which geometric step remains

For the [doubled source](linear-first-disk-system-for-doubled-leaf-matchings.md) the short disjoint curves \(x_i\) already give one handlebody. In the convention \(x_i\cdot y_j=\delta_{ij}\) and \(y_i\cdot y_j=K_{ij}\), the corrected classes \(y'_i=y_i-\sum_j C_{ij}x_j\) have zero mutual intersection and still pair with the \(x_i\) by the identity. The change of integral basis is unitriangular.

One can also bound the number of elementary integral basis additions, allowing stabilization. For a size-\(L\) addition/subtraction circuit for \(C\), introduce one auxiliary coordinate per gate. In forward gate order add the two signed operands to the gate coordinate, leaving its old value present. On the vector of auxiliaries this implements \(z\mapsto Uz+Bx\), where \(U\) is unitriangular and \(B\) records the gate values on zero auxiliaries. With the input contributions suppressed the same operations implement \(z\mapsto Uz\). First run the full circuit, subtract its auxiliary outputs from \(y\), then reverse the circuit. Next run the input-suppressed circuit, add the same auxiliary outputs to \(y\), and reverse it. Subtract outputs read directly from \(x\) separately. The two runs cancel every dependence on the initial \(z\), restore every auxiliary, and implement \((x,y,z)\mapsto(x,y-Cx,z)\) in \(O(L+g)\) elementary additions. If an even number of auxiliary classes is desired, add an unused class. This is an integral basis-change count on the enlarged lattice.

The size estimates count formal additions. In particular the circuit reaches equal local types at arbitrary, interleaved physical sites. The construction gives neither an embedded path for such a wire nor disjoint complementary compressing disks. Even the resulting unimodular pairing on homology does not decide the fundamental group of a Heegaard gluing.

For consecutive copies of the same chart, [tubing parallel closed Heegaard surfaces](tubed-copies-of-closed-heegaard-charts.md) does share both end handlebodies in an actual sphere and retains the ordered block graphs. That construction pays once per run of equal types. Here the arithmetic pays once per type independently of its runs.

The repeated block matrix itself also occurs as the Seifert pairing of parallel equally oriented surface copies. If the master has Seifert matrix \(T\), a curve pushed off one level links a curve on another by \(T\) or \(T^{\mathsf T}\) according to their height order. The satellite surface formula of Feller, Miller and Pinzón-Caicedo gives precisely these blocks, up to reversing the copy order. The [word construction](reading-interleaved-words-from-linking-modulo-four.md) uses this distinction to recover arbitrary interleavings from a link without marking a chronological path. The parallel-copy formula concerns actual disjoint copies; the overlapping coordinate lists in the circuit lemma still have only an arithmetic realization. [Satellite formula, proof of Proposition 2.4](https://arxiv.org/pdf/1908.03760#page=7)

A geometric implementation of the universal construction with \(O(g\log g/\log\log g)\) tetrahedra, a sphere certificate, and at most exponentially many readings per tetrahedron would yield a superexponential sphere count. Indeed the \((2g-1)!!\) rooted endpoint matchings have logarithmic count \(g\log g+O(g)\). Dividing by the exponential reading loss and pigeonholing the possible tetrahedron counts still gives an unbounded logarithmic count per tetrahedron. For the independent-block construction a linear geometric implementation would suffice by its own count above. Both geometric estimates remain open.

The [exact verifier](verify_batched_chord_corrections.py) applies the grid and suffix algorithms to independent basis inputs and compares the resulting skew part with signed endpoint interlacing. It exhausts the two specified fanouts through seven permutation points, checks all matchings through five chords and checks larger interspersed diagrams.
