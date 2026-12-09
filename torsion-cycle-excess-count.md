# Counting subgroups with prescribed permutation indices

Fix an ordered **ordinary generating list** \(g_1,\ldots,g_r\) of a group \(X\), with \(r\ge1\). For an actual index-\(m\) subgroup \(L\), let \(\sigma_i\) act on the cosets of \(L\) by \(g_i\), and let \(c(\sigma)\) count all cycles including fixed letters. Put
\[
 h(L)=1-m+\sum_{i=1}^r\bigl(m-c(\sigma_i)\bigr).
\]
This integer is nonnegative. For each \(h\ge0\) the number of actual subgroups with \(h(L)=h\) is at most
\[
                     (8r)^{m-1}\binom{rm}{h}m^h.                 \tag{1}
\]
The generating list is prescribed for the whole count. Normal generation does not suffice for the transitivity and reconstruction in the proof.

## Encoding a rooted action

For each nontrivial cycle of each permutation delete one of its directed arrows to leave an oriented path of colour \(i\). Fixed points need no arrows. The result is connected on the \(m\) sheets, since its components are the orbits of the generators. It has exactly \(m-1+h\) edges. Each vertex has at most one outgoing edge in each colour. Root the graph at the coset \(L\). Choose and order a rooted spanning tree. There are at most \(4^{m-1}\) rooted plane tree shapes, and at most \((2r)^{m-1}\) ways to orient and colour their edges.

Number the vertices in preorder. For the remaining \(h\) arrows, specify their distinct source-vertex and colour pairs as a subset of the \(rm\) available pairs. In the induced lexicographic order, specify the target vertex of each. Closing each monochromatic path and fixing the isolated vertices of that colour recovers all permutations. These permutations with the root determine an actual subgroup, the root stabilizer in \(X\). Every action has a code and a valid code determines one rooted action, so choices of cuts and trees require no multiplicity correction in the upper bound. This proves (1).

Consequently \(\sum_{[X:L]=m}m^{-h(L)}\le(8r)^{m-1}2^{rm}\). For a sphere parent of index \(a\) with a prescribed list of size \(r\le C_0a\), the subgroups satisfying \(h(L)\log m\le C_1amd\) therefore number at most \(\exp(O_{C_0,C_1}(amd))\) for each \(d\ge1\), including those with natural alternating or symmetric monodromy and \([L:T(L)]=d\). At \(h=0\), (1) needs only \(\log(2r)=O(a)\) for the bound \(\exp(O(am))\). A list of ordinary generators of size \(O(a)\) always exists by Schreier. A list consisting entirely of torsion elements can require exponential length in \(a\). [Sphere counting target](sphere-subgroup-towers.md#the-exact-representation-counting-target) · [Torsion generator ranks](coxeter-torsion-generators.md)

## What the integer detects

If all the \(g_i\) have finite order, there is a surjection \(F_{h(L)}\twoheadrightarrow L/T(L)\). Map the free group on the ordered generators onto \(X\). The inverse image of \(L\) is the fundamental group of the covering graph of the rose. Attach a disk for every generator cycle, including loops of length one. Its boundary represents a conjugate of a power of \(g_i\), so the induced map to \(L/T(L)\) extends over the disk. The disks' boundaries are edge-disjoint. Collapsing one edge and its disk per cycle leaves a connected graph on \(m\) vertices and \(m-1+h(L)\) edges. Its fundamental group surjects onto \(L/T(L)\). In particular \(h(L)=0\) implies \(T(L)=L\), which in the Coxeter model makes the capped underlying manifold a 3-sphere. The converse need not hold for a prescribed list. Repeating the entire list twice replaces \(h\) by \(2h+m-1\) for the very same action.

For any ordinary generating list, the tuple \((\sigma_1,\ldots,\sigma_r,\sigma_r^{-1},\ldots,\sigma_1^{-1})\) is transitive with product one. Its permutation indices sum to \(2(m+h-1)\). Omitting identity entries, Riemann's existence theorem realizes it on a connected genus-\(h\) cover of the sphere. The fixed-genus theorem of Frohardt–Magaard therefore restricts the nonabelian nonalternating composition factors of the entire monodromy group to a finite list for each fixed \(h\). [Frohardt–Guralnick–Magaard, introduction and Theorem 1](https://arxiv.org/pdf/1401.1303#page=2)

For an embedded link in a fixed \(r\)-bridge position in \(S^3\), one meridian for each upper trivial arc gives ordinary generators of the link group. The meridians of the two endpoints of each arc have identical cycle counts independently of the longitude. The preimage of the bridge sphere is connected because its punctured fundamental group maps onto the link group. Riemann–Hurwitz gives Euler characteristic \(2m-2\sum_i(m-c(\sigma_i))=2-2h\). Each trivial tangle lifts to a handlebody: cutting along its bridge disks cuts it into simply connected sheets, which reassemble as a thickened graph. Thus \(h\) is the genus of this particular lifted Heegaard surface. A planar lift gives a sphere cover. Burde proved this bridge-surface criterion, following Fox's analysis of meridional generators. The sphere condition alone gives no bound for the genus of the chosen splitting. [Burde, *On branched coverings of S³*, pp. 84–85](https://doi.org/10.4153/CJM-1971-009-2)
