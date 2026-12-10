# Recovering a cubic graph from two crosscap systems that fill to a sphere

For every simple cubic graph \(G\) on \(h\) vertices there is a pair of crosscap systems on the two pages of \(N\times I\), where \(N\) has nonorientable genus \(2h\) and one boundary component. Specified short slopes fill its oriented mirror to \(S^3\). The two **unordered, unoriented** systems in the half determine the unlabelled graph. There is no graph labelling or chosen basis correspondence in the inverse.

Bipartite examples give at least \(\exp(\tfrac12 h\log h-O(h))\) distinguishable marked inputs along \(h=6m\). The supplied relative triangulations cost \(O(h\log h)\) tetrahedra. An unbounded saving on this cost, on a family retaining \(\exp(\Omega(h\log h))\) graph types, would give a superexponential sphere lower bound. The following construction proves the sphere and recovery statements at every rank.

## The reference caps

Write \(N\) as a boundary connected sum of \(h\) punctured Klein bottles. Choose consecutive upper generators \(x_i,y_i\) in the \(i\)-th pair, with the same based generators initially on the lower page. The upper signs on the pair are \(+,-\); use the opposite signs on the lower page. Both choices are oriented by the same initial sheet convention. In the [signed seam presentation](signed-seam-differences-in-the-orientation-subgroup.md#two-full-crosscap-systems), the upper relations leave one free generator per crosscap, and the opposite lower choices kill these generators. The reference filling is \(S^3\).

After folding the vertical boundary of the orientation cover of \(N\times I\), its middle level is a closed orientable surface \(S\). It is obtained from the orientation cover of \(N\) by identifying its two outer boundary circles by the deck map. Denote the pieces above and below this surface after filling by the upper and lower caps. Base paths at the folded outer collar using access arcs in the planar part of each page. In the upper cap the plus-start lift of \(x_i\) and the minus-start lift of \(y_i\) individually die: the first is a chosen filled slope, and the second is the reverse of the chosen plus-start lift of \(y_i^{-1}\). The corresponding starting sheets are reversed in the lower cap. Each statement uses only the fillings in that half.

## Twists with lifts on opposite sides

The two-sided curve \(\alpha_i=x_i y_i\) is simple in its punctured Klein bottle. Its lift starting on plus dies in the upper cap. The \(x_i\) passage from plus and the \(y_i\) passage from minus both die there. Its other lift dies in the lower cap. Join annular collars of the \(\alpha_i\) to a disk by a tree of bands, using access arcs in the planar part of the boundary sum. This gives a planar subsurface \(B\subset\operatorname{int}N\) with \(h\) inner cuffs. Choose the band basings so its peripheral generators are the \(\alpha_i\), up to the common access to the disk. This can be arranged separately in the disjoint Klein-bottle summands. The subsurface lifts to disjoint \(B_+,B_-\subset S\). Its plus copy maps trivially on \(\pi_1\) to the upper cap, and its minus copy maps trivially to the lower cap, since the indicated peripheral generators generate \(\pi_1 B\).

**Every mapping class supported on \(B\) and fixing its boundary pointwise preserves the sphere filling** when applied to the lower crosscap system with its signs transported. Its lift on \(S\) factors as two homeomorphisms supported on the disjoint \(B_+\) and \(B_-\). The first preserves the inclusion homomorphism from \(S\) to the upper cap. Indeed, based outside the support, each subarc changed by the homeomorphism differs from its old subarc by a loop in \(B_+\), and every such loop dies in the upper cap. The second preserves the inclusion homomorphism to the lower cap by the same argument. The two supported maps commute. Reparametrizing the gluing by the first on the upper side and the second on the lower side therefore leaves the van Kampen pushout unchanged. The result is a simply connected closed orientable three-manifold and is \(S^3\). The homeomorphism of the lower system acts on the gluing in this way by applying it throughout the lower product before transporting its seam fillings.

## Reading the graph without a register of hole names

For each \(ij\in E(G)\), choose a simple curve in \(B\) bounding a pair of pants there with inner cuffs \(i,j\). Apply one twist in a consistent direction on \(B\) about every such curve to the lower system. The curve may follow any embedded joining arc in the punctured disk. Different choices and orders still give spheres and the following homology record.

Use additive notation in \(H_1(N;\mathbb Z)\). Choose identical conventions on the Klein-bottle summands, and put

\[
 a_i=[x_i]+[y_i],\qquad \ell_i=x_i^*-y_i^* .
\]

A twist on \(\alpha_i\) acts by \(I+a_i\ell_i\), as follows also from \(x_i\mapsto x_i\alpha_i,\ y_i\mapsto\alpha_i^{-1}y_i\). Orient the subsurface and its cuffs consistently, using the same attachment in each summand. For \(ij\) the curve class is \(a_i+a_j\) and its signed crossing functional is \(\ell_i+\ell_j\). The first identity follows by taking the boundary of its pair of pants. For the second, coorient the curves using the orientable subsurface: the signed crossings of the outer cuff along any closed path equal those of the two inner cuffs combined. Equivalently use the pair of pants as a chain with the ambient orientation local system. Cutting a path at each crossing shows that a twist adds its signed crossing number times the curve class.

Since \(\ell_i(a_j)=0\) for every pair \(i,j\), all products of the homology increments vanish, even for twist curves that intersect. Thus for the map \(\phi\) used on the lower page,

\[
 M=\phi_*=I+\sum_{ij\in E(G)}(a_i+a_j)(\ell_i+\ell_j).
\]

The original upper cores are an integral basis for \(H_1(W)\), \(W=N\times I\). The columns are the lower core classes in that basis. Reorienting or relabelling the two sets gives independent signed row and column permutations. Read the **absolute** entries. In aligned pair coordinates, the \(2\times2\) diagonal block has absolute entries

\[
                    \begin{pmatrix}4&3\\3&2\end{pmatrix}.
\]

Every adjacent off-diagonal block consists of four ones and every other block is zero. Therefore the bipartite row-column graph of entries of magnitude at least two consists of \(h\) components \(K_{2,2}\). Each identifies a row pair with its actual column pair. Entries of magnitude one between these components read the edges of \(G\). This inverse survives independent changes of order and orientation on both pages. Reversing all twists also works, since the inverse matrix negates the increment. The [integer matrix checker](verify_crosscap_pair_twist_graphs.py) checks the decoder and rearrangements. The cap argument above establishes the topology.

## Count and tetrahedron cost

For \(h=6m\), take three blocks of \(m\) labelled vertices on each bipartite shore. Between each of the nine block pairs choose a bijection independently. Every resulting graph is simple cubic and its labelled edges determine all nine bijections. Dividing by at most \((6m)!\) labellings leaves at least \((m!)^9/(6m)!=\exp(\tfrac12h\log h-O(h))\) graph types. The three offsets between block indices split the edges into three perfect matchings. For general simple cubic graphs a greedy edge colouring gives at most five matching batches.

Here is an unconditional material chart for one batch. Choose any permutation of the \(h\) holes taking the matched pairs to consecutive sites, perform twists about these adjacent pairs in disjoint constant-size neighbourhoods, and undo the hole permutation. Only the resulting boundary-fixed map of \(B\) is applied. The paths taken by the holes do not affect the matrix calculation. Each forward permutation can be made a geometric braid in \(O(\log(h+1))\) stable binary grouping layers. In one layer, order-preserving strands of each class travel on one of two disks on opposite sides of a common vertical rectangle. Use disks which are graphs over the rectangle and traces monotone in the time coordinate, interpolating linearly between the ordered sites of each class. The two disk charts and the three complementary balls use \(O(h)\) tetrahedra by triangulating the disk strips and coning the ball boundaries. Small tubes about the strands give the mapping cylinder between the holed disk charts at that cost. Track their boundary parametrizations and use the inverse transport on undoing the permutation. The terminal adjacent-pair twists fix these rims pointwise. The complement of \(B\) in \(N\) has a fixed \(O(h)\)-size chart for this model; its product collars match the rim charts for all the layers in \(O(h\log(h+1))\) total cost. [Binary grouping with relative end meshes](../fixed-scaffold-word-enrichment.md)

Start the product with a fixed crosscap chart on one end and use the mapping cylinder to carry the other system on the other end. The seam bands have linear end-chart size. Double, fold and fill using the native Möbius slopes, retaining the interior orientation cover of the triangulated \(W\) in a collar. Two flagged tetrahedra there determine the deck map. In the retained cover mark the preimages of the two seam systems by two roles; no individual seam labels occur. The quotient recovers \(W\) and the two unordered sets of homology classes. These marks cost \(\exp(O(T))\) choices on a sphere of \(T\) tetrahedra, or a fixed-factor subdivision encodes them in an uncoloured sphere. [Linear marked inverse and filling charts](one-asymmetric-slope-on-a-nonorientable-mirrored-handlebody.md#a-transfer-directly-from-subgroup-conjugacy-classes)

In particular the same transfer applies to **any** relative charts for the boundary-fixed maps with this graph record, including ones that realize different twist words. If \(\exp(\Omega(h\log h))\) graph types admit such charts of size \(o(h\log h)\), the logarithm of the cumulative uncoloured sphere count divided by the tetrahedron budget is unbounded. Pigeonholing exact sizes costs only the logarithm of that budget. The binary routing estimate reaches \(O(h\log h)\); it leaves the required saving open.
