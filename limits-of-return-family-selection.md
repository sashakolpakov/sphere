# Limits of selecting a family of blue returns

For a full-rank paired planar chart let \(O\) be any subset of its blue return curves. Let \(q\) count the red seams at which at least two of the three crossings belong to curves outside \(O\). Attaching only the disks outside \(O\) gives mod-two first Betti number \(b\). Two existing counts for fixed budgets on \(q,b\) have factors \((q+1)^q(b+1)^b\) and \((g+1)^{12q/25+b}\), respectively, times \(C^g\). Here \(g\) is the number of red seams. We ask how small these particular factors can become when the encoder chooses \(O\) separately for each sphere. [Selected-family counting and inverse](omitted-returns-on-a-fixed-map.md#counting-without-specifying-the-retained-transitions)

## Exact optimum for complete diagrams of bounded blue length

Suppose the blue system is complete, with \(g\) curves. Its \(g\)-column binary matrix is invertible, so \(b=|O|\). If every blue curve has raw length at most \(D\), counting the omitted crossings gives
\[
                      2(g-q)\le D b.
\]
Each seam outside \(q\) needs two omitted occurrences, counted with multiplicity. In particular for \(D\le4\),
\[
             \frac{12}{25}q+b\ \ge\ \frac{12}{25}g+
                       \Big(1-\frac{6D}{25}\Big)b .
\]
The minimum is precisely \(12g/25\), achieved only by \(O=\varnothing\). For the elementary factor, \(q+b\ge 2g/D\) when \(D\ge2\), as follows by minimizing under the crossing inequality. Since \(0\le q,b\le g\) and \(x\log((g+1)/(x+1))=O(g)\) uniformly on this range,
\[
     \log\big((q+1)^q(b+1)^b\big)\ge (2g/D)\log(g+1)-O(g).
\]
In particular the coefficient here is at least \(2/3\) on complete diagrams cubic on both sides. The combined estimate on those diagrams takes its best value \(12g/25\) with no omission. The linear recoverable conversion of all sphere triangulations to such diagrams shows that they retain the full exponential-counting question after a constant rescaling. The binary matrix estimate using both-sided degree three already gives a different bound on this class. These inequalities compare the selected-family estimates and give no lower bound on the number of sphere pairings. [Cubic transfer](cubic-heegaard-count.md#direct-reduction-of-the-original-one-vertex-inputs) · [Two-sided binary estimate](cubic-four-sevenths-minors.md)

The number of pairs actually specified by the elementary decoder also has a linear lower bound. Write \(a\) for the number of distinct unit rows represented by seams with a single retained crossing. The decoder freely mates the other \(g-a\) pairs. The \(a\) distinct unit vectors are independent on the retained columns, giving \(a\le g-b\). Also \(a\le g-q\le Db/2\). Thus \(g-a\ge 2g/(D+2)\), by substituting \(b\le g-a\) in the second bound. On a fully cubic complete chart this means at least \(2g/5\) actual pairs for every omitted family, even when the upper estimate on its recorded pools is loose.

There is also an immediate statement at native tetrahedron size. In a one-vertex sphere record the blue graph is a bouquet and \(b=|O|\). A primal edge of degree at most \(D\) gives a blue return of length at most \(D\), for every dual spanning tree. Thus the full-count sector of one-vertex degree-at-most-24 spheres satisfies \(q+12b\ge g\) and \(g-a\ge g/13\) for every tree and every selection. [Recoverable degree bound](bounded-degree-one-vertex-recoding.md)

## A single native sector defeating both small-parameter tests

There is a constant \(c>0\) and a linear recoverable construction from arbitrary simplicial sphere triangulations to one-vertex sphere triangulations with these properties. In an output of size \(N\), for **every dual spanning tree** and **every omitted family**,
\[
               \lambda_3\ge cN,\qquad q+\tfrac12 b\ge cN .
\]
Here \(\lambda_3\) is the cycle rank of the blue graph on returns with more than three distinct odd-incidence seam rows. In addition the elementary reconstruction which records the multi-dart pairs, zero-dart pairs and duplicate unit rows must specify at least \(cN\) actual pairs in its three pools combined. The maps for this statement are native stacked charts. [Raw decoder and its three pools](omitted-returns-on-a-fixed-map.md#counting-without-specifying-the-retained-transitions)

Use the fixed two one-vertex solid-torus caps and reversible boundary layering of the [linear parity-rank construction](short-blue-return-rank.md#scope-of-the-raw-length-condition). Each interface between successive layering tetrahedra is a two-triangle torus. Each triangle uses the same three distinct physical boundary edges once. The two glued faces between those two tetrahedra are parallel in the dual graph, so at least one face contributes a red seam row for any spanning tree.

Given an input of \(n\) tetrahedra, make \(n\) blocks of flips between the caps. At the start of each block flip away the three physical edges on the starting torus one after the other. The other two old edges remain on the boundary at each flip until their own turn. At the resulting interface \(I_0\) all three edges are freshly created in this block. Once an edge leaves the boundary, no later layer identifies its interior with a fresh edge, even when an old slope is recreated. The triples chosen at the \(n\) interfaces \(I_0\) are consequently pairwise disjoint. Protect one edge of the triple while making four further flips on other edges. Choose the first such flip on one neighbour and the second on the other, so the edge born at the first flip survives the second. The remaining two flips may undo those two in reverse order. The interfaces after the first, second and third of the four flips are all between successive layering tetrahedra; together with \(I_0\) they all still contain the protected edge. Undo the entire sequence with fresh layers, then glue the second cap by the initial boundary identification. The output is a one-vertex sphere, with a fixed number of tetrahedra per block.

Substitute the relative ball from the input in an abstract tetrahedron of a fixed cap, away from all protected interfaces. This ball has \(O(n)\) tetrahedra and its only vertices are the four boundary vertices. Consequently the substituted triangulation still has one vertex. Its tetrahedra, the four seam-face occurrences and the internal arch data can be marked at cost \(\exp(O(n))\) to recover the input. The interfaces and their distinct edge interiors are preserved. This is the [previous relative-ball inverse](quadratic-spine-cylinder-obstruction.md#the-full-sphere-count-in-the-quadratic-sector). The resulting size satisfies \(n\le N\le Cn\).

Fix any dual tree. For each protected edge at least four distinct interface rows see it with odd incidence. The \(n\) protected edges are distinct and the blue graph has one vertex, proving \(\lambda_3\ge n\). Take one non-tree face at each \(I_0\). If its seam lies outside \(q\), at least two of its three distinct blue edges are omitted. The chosen triples from different blocks are disjoint, so there are at least \(2(n-q)\) omitted edges when \(q<n\). Since \(b=|O|\), the second inequality follows.

For the last assertion use one non-tree face from each of \(I_0,I_1,I_2\), where \(I_1,I_2\) follow the first two flips after \(I_0\). Every edge of the middle triple occurs also on its left or right neighbour. An unrecorded one-dart pair in the elementary decoder has precisely one retained crossing, and its retained curve occurs on no other such unrecorded pair: one representative per distinct unit row was kept. If all three seams were unrecorded, the retained curve of the middle one would occur at a neighbour, contradicting this property. The three-row intervals are disjoint over the blocks. Thus at least \(n\) pairs belong to the three recorded pools combined. This is a statement about the specified decoder. Further geometric constraints might allow its recorded pairs to be compressed.

An exponential estimate on the displayed joint sector would give one on all sphere triangulations, by the marked inverse and linear size; the reverse implication follows by taking a subclass, with the standard subdivision comparison for simplicial inputs. Consequently the linear obstructions do not resolve whether the total sphere count is exponential. They rule out proving the requisite small budgets merely by choosing a different dual tree or a different omitted family in the current estimates. [Simplicial and generalized count comparison](sphere-reduction.md)
