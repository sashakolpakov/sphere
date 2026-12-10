# Reading an interleaved word from an unlabelled linking matrix modulo four

Take an edge link in an oriented triangulated three-sphere. Assign each pair of distinct components one of three values according as its linking number is odd, zero modulo four, or two modulo four. These values survive reversing any component or the ambient orientation. The resulting complete edge-coloured graph has no component names.

There is an injective word encoding in these graphs. It reads arbitrary interleavings, including repeated letters. A second construction converts **any** registered permutation tangle to its graph in linear additional size, even when its strands are knotted. Thus a sphere lower bound can be obtained by constructing the graphs as linking residues alone. The clock, block charts and their complementary disk systems can all be omitted from such a construction.

## The graph and its intrinsic decoder

For a chronological list of letters use an odd edge for equal letters. For two different letters in positions \(i<j\), use residue two when the earlier letter is smaller, and residue zero when the earlier letter is larger. To encode a word \(w\) on \(1,\ldots,p\), use the list

\[
(1,\ldots,p),\quad 0,\quad w,\quad (1,\ldots,p).
\]

The final list can be omitted when every letter occurs in \(w\), in particular for a permutation. Use one of these conventions for a given family.

* The odd-edge graph consists of cliques for the letters. Every positive letter occurs at least twice. The unique isolated vertex is the separator \(0\).
* The separator has residue zero to the prefix and two to everything after the separator. This identifies the single prefix member, or anchor, of every positive clique.
* Compare the anchor of clique \(A\) with any post-separator member of a different clique \(B\). The residue is two exactly when \(A<B\). This names the alphabet in its original order.
* Between different post-separator classes, their labels and their residue now give the chronological order of the two occurrences. Same-type occurrences require no comparison. A topological sort gives the type sequence: all linear extensions give the same sequence since any two incomparable occurrences have the same type. Remove the fixed trailer when used.

The decoder needs no chosen vertex, orientation, knot type, or outside indexing. In particular on \(2p+1\) components the permutation version has exactly \(p!\) different unlabelled graphs.

A separate construction records pairs of permutations up to simultaneous conjugation using only the intersection circles of two embedded spheres. Its four region-incidence graphs give a size estimate for independent complementary fillings. [Paired sphere trees and chamber fillings](paired-sphere-trees-and-independent-chamber-fillings.md)

The [integer verifier](verify_word_linking_modulo_four.py) checks the decoder after relabelling all vertices. It tests the signed four-pass formula with randomized order within each packet and even perturbations of the input crossing sums, exhaustively over the specified small words and permutations. It checks the run ranks proved below and separately follows the physical strand swaps through 200 four-pass braid diagrams, including the packet twists, to compute the closure linking numbers. The sphere and size assertions use the constructions below.

## Four passes through a registered tangle

Use a disk times an interval as a ball, with the sites on one diameter of each end disk in the same left-to-right convention. Let \(T\) be any spatial tangle joining the chronological sites of a list to the sites grouped by **decreasing** letter on its output. The order within a letter packet is arbitrary. Let \(R\) rotate the ball by a half turn about the direction of the port diameter through its midpoint. In coordinates this reverses height and the transverse disk coordinate and preserves the diameter coordinate. Traverse the rotated tangle from its new bottom to its new top. Then \(Q=T\,R(T)\) is pure.

Project generically to the plane of the diameter and height, keeping the endpoints fixed. For a pair of strands let \(k\) be the signed sum of their crossings in \(T\). The rotation reverses the projected plane orientation and exchanges over and under. The two changes preserve crossing signs, as does reversing both strand orientations for traversal. Hence the signed sum in \(Q\) is \(2k\). Use the ordinary pure closure with disjoint nested return arcs in the outside of the projection rectangle. The linking number of the pair is \(k\). Modulo two, \(k\) is exactly the endpoint inversion bit: two proper projected arcs in a disk have odd mutual intersection precisely when their ends alternate on the rim. This argument also works for projected arcs with self-crossings and with height reversals.

Stack two copies of \(Q\). At the midpoint of the **first** copy, insert one positive full twist within each output packet, with different packets in disjoint cylinders. The second copy of \(Q\) is untwisted. Each pair in one packet acquires one additional unit of linking. A cross-packet pair acquires none. The final linking number is therefore

\[
2k+\mathbf1_{\text{same packet}}.
\]

Same-letter choices inside the packet always give an odd value. For different letters the inversion against decreasing output order is exactly the required comparison, giving residue zero or two. The four-pass construction works with arbitrary knots in the input. If \(T\) is the positive permutation braid for the stable grouping, cross pairs cross at most once and same-type pairs never cross. This realizes the graph by absolute linking numbers exactly \(1,0,2\) and each component of the pure braid closure is an unknot.

All four ball meshes and the outer closure cost \(O(t+m)\) for an \(m\)-site tangle of size \(t\), including its registered end charts. A chart and its transverse reflection agree along the marked diameter. Keep the site transports in the diameter rectangle and cone the two half-disk prisms to match their remaining triangulations at linear cost. In a packet disk with \(d\) sites use an inner disk with bounded rim, triangulated in \(O(d)\) cells. Rotate that whole disk once in the product while interpolating to the fixed outer boundary across an annulus. The rotating inner disk carries the product of its site chart, and the surrounding annular shell is the same fixed one-turn template for every \(d\). This gives the full twist relative to its exterior in \(O(d+1)\) tetrahedra. Consecutive packet apertures can be installed in the diameter chart in \(O(m)\): use a top and a bottom half-disk with the packet subdivisions along the diameter and cone the relative disk-prism transitions on either side. The closure likewise uses the fixed nested return matching outside the port rectangle, with linear boundary and disk charts. [Ordered port and collar constructions](expanding-theta-port-reduction.md)

For a supplied \(p\)-strand permutation tangle, add an adjacent identity tangle for \(p\) anchors and one separator. Its input can read the anchors, separator and original inputs consecutively. At the output put one anchor with each datum and the singleton separator last, in decreasing type order. This requires only fixed reversals, a merge of two ordered lists and the singleton move. Each reversal fits in a half-turn packet, and the merge is an inverse stable binary partition, all in \(O(p)\). The anchors are assigned the increasing input labels, while a data label is its original output position. The composite tangle gives the graph for the original permutation with no trailer. [Linear binary partitions on a port](../fixed-scaffold-word-enrichment.md)

## Consequence for the sphere count

Let \(S(N)\) count unlabelled generalized sphere triangulations with at most \(N\) tetrahedra and let \(W(N)\) count the different **permutation** graphs just specified (the anchored residue matrices) occurring on edge links in such spheres, over all \(p\). There are absolute constants with

\[
S(N)\le e^{cN}W(CN),\qquad W(N)\le 2^{6N}S(N).
\]

For the first inequality, the Euler circuit of a sphere's quartic dual gives a \(2n\)-site involution port in \(O(n)\) tetrahedra; the matching recovers the dual, and at most \(24^n6^{2n}\) original face tables over that dual need be considered. Apply the four-pass construction. The graph recovers the precise involution, and its order determines \(n\). For the reverse inequality choose any edge subset of a triangulation that is a link. Each such subset yields just one residue matrix. [Euler port and face-table count](sphere-growth-from-permutation-graphs-of-linking-parity.md)

The first inequality transfers size bounds from sphere tables to the matrices. The reverse inequality uses the edge link in its existing sphere and requires no reconstruction of a tangle ball from an arbitrary link. Likewise, on the full word family there are \(p^b\) different matrices for words of length \(b\). Realizing these by edge links in spheres of size \(B(p)+bA(p)\), with \(A(p)=o(\log p)\) and arbitrary finite setup \(B(p)\), would imply superexponential sphere growth by letting \(b\) dominate the setup. The same inference holds for any subfamily with log count \(\Omega(b\log p)\).

## A surface on which chronology itself supplies the comparisons

Here is a second realization with exact absolute linking numbers \(1,0,2\). It allows the alphabet used in a long interval to be much smaller than the total alphabet. On a flat disk put \(p+1\) diameters with distinct directions. Complete each diameter to a rectangular loop \(e_a\) in its vertical plane by a high bridge over that diameter, with the bridge heights strictly increasing in \(a\). Thicken the bridge arcs to disjoint orientable bands attached to the rim. Orient the resulting disk-and-bands surface upward on the disk. For its form \(V_{ab}=\operatorname{lk}(e_a^+,e_b)\), one has \(|V_{ab}|=1\) when \(b<a\), and zero when \(b>a\). Before any framing changes a positive push-off can use a slightly inset rectangle in its vertical plane. Its bottom edge rises and its top edge drops. Its spanning rectangle misses the other bottom diameters and is pierced only by the upper bridge of a lower-height band. Distinct piercing heights remove any issue at the common projected centre. Private full twists on a bridge change only its diagonal entry. [Seifert pairing by positive push-off](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/88889B75383321C36F969638D4189B39/S0008439500008638a.pdf/linking_number_of_singular_links_and_the_seifert_matrix.pdf)

Take two identically oriented copies in disjoint balls with identical curve orientations. On the first use diagonal zero and on the second diagonal one. Join the surfaces by one narrow orientable band per type at private boundary intervals beside its bridge. Such strips can run along disjoint arcs in three-space, extending outward from the private intervals. To form the type curve \(f_a\), band-sum its two old curves along the joining strip for \(a\), using a short access across the width of each old band in its private portion. Choose the attachments for the oriented sum. In homology \([f_a]=[e_a^{(1)}]+[e_a^{(2)}]\); this follows from the pair of pants defining the band sum. The cross terms between the two original balls vanish, so the resulting positive push-off form on the \(f_a\) has diagonal one and doubles every off-diagonal entry. All these curves and their page live in a fixed actual sphere depending only on \(p\).

Put one copy of \(f_a\) on its own collar level for every occurrence of \(a\), in chronological order. For an earlier occurrence of \(a\) and a later one of \(b\), the linking is \(V_{ba}\) for the new page. This follows by moving the lower level onto the page and the higher one to the positive side without exchanging them. Thus the link alone has exactly the declared absolute values. No path between successive levels is part of the inverse. In particular, the same type comparison works between two separated active intervals in the collar.

## Exact genus for grouping the occurrences of one type

For an encoded list on \(p\ge2\) positive letters let \(r_a\) be the number of maximal runs of the positive type \(a\) **in the whole list including the header**. In every realization of its three-value residue graph, any connected closed orientable surface separating all components of type \(a\) from all other components has genus at least \(r_a\). In the page construction all the types can simultaneously be placed in pairwise disjoint handlebodies of exactly their respective genera \(r_a\).

For the lower estimate orient the components arbitrarily and let \(M\) be the integer cross-linking matrix from the type \(a\) to its complement. Its entries are even. The matrix \(M/2\) modulo two is determined by the signature, independently of all orientation choices. Its rows are constant within a run. Take one row from each run in chronological order. The difference modulo two between two successive such rows is exactly the characteristic vector of the nonempty gap of other occurrences between them. Indeed comparison with an occurrence flips precisely when it lies between the two rows. The \(r_a-1\) gap vectors have disjoint supports.

The first row is independent of the gap vectors. For \(a>1\), the prefix occurrence of letter 1 precedes the first \(a\), and its column entry is one in every row, outside all gaps. For \(a=1\), the anchor of 2 and the separator 0 are both in the first gap: the header contains them after the first 1 and there is a later 1. On those two columns the first row has entries one and zero, while every combination of gap vectors is constant on that gap. Thus the binary rank is exactly \(r_a\), and a nonzero minor gives \(\operatorname{rank}_{\mathbb Q}M\ge r_a\).

If a genus-\(d\) closed surface separates the two sublinks, linking between them factors through rational first homology of the two complementary regions. Changing a cycle by a boundary on its side does not affect its linking on the other side. Both regions have first Betti number \(d\), by Alexander duality and Mayer–Vietoris in the sphere. Hence the cross rank is at most \(d\).

For attainment, enclose each run in a small solid torus inside its own collar-height interval. The curves are parallels of one loop there. An annular neighbourhood of that loop times the run interval supplies the torus. All such tori are disjoint. In their connected exterior join the tori of each type by a tree of arcs between their boundaries. The arcs for all types may be chosen disjoint by general position in three dimensions, with distinct attaching disks. Thickening the trees joins the solid tori by boundary connected sums, giving the claimed disjoint handlebodies. The proof prices genus. There is no corresponding bound here on the mesh needed for these connecting trees.

## Reading inversions from disjoint genus-two handlebodies

For a permutation with no trailer each positive type has two runs, one on each side of the separator. There is a direct way to build all its genus-two handlebodies from the four-pass construction. At a grouped midpoint, in a fresh product slice, join the two strands of each positive packet by a short edge. The packets are consecutive and disjoint. Upon closure each pair of circles and its joining edge form a handcuff graph. Its regular neighbourhood is a genus-two handlebody. The linking construction gives these disjoint spines, and a common triangulation of their neighbourhoods and exterior, in \(O(t+p)\) tetrahedra for an original \(p\)-strand port of size \(t\). The bridges cost \(O(p)\) in the already grouped slice. A fixed number of derived subdivisions exhibits regular neighbourhoods of the entire union; it increases the total sphere size by an absolute factor.

Discard the separator. For different handlebodies \(H_i,H_j\), the cross-linking pairing on their integral first homologies is even since it is even on the two core circles on each side. Divide by two and reduce modulo two. For \(i<j\), using the anchor then the datum as the basis on each side gives the matrix

\[
\begin{pmatrix}
1&1\\
0&\mathbf1_{\text{datum }i\text{ precedes datum }j}
\end{pmatrix}.
\]

The first row records comparisons made by anchor \(i\); the first entry of the second row comes from anchor \(j\) preceding datum \(i\). The rank is one precisely for an inversion and two otherwise. Rank survives independent changes of integral basis on either side, interchanging the sides, and reversing the ambient orientation. The abstract graph on the handlebodies with rank-one pairs as edges is therefore the inversion graph. Even the choice of which core represents the anchor can be forgotten.

Arbitrary permutations can have isomorphic inversion graphs. Using the [two ordered lists with a selector and anchors](sphere-growth-from-permutation-graphs-of-linking-parity.md) gives at least \(n!/(2n)\) distinct inversion graphs on \(2n\) handlebodies. A choice of selector determines both original orders. For a lower bound it suffices to realize that many distinct rank graphs by disjoint handcuff edge subcomplexes of spheres with \(o(n\log n)\) tetrahedra. Each edge subset specifies its connected spines, hence its single rank graph, and there are at most \(2^{6N}\) subsets in an \(N\)-tetrahedron host. This criterion permits arbitrary knotting of the spines and arbitrary bases on each handlebody. The port construction above still pays for the original routing.

### Entropy after forgetting every internal basis

Keeping the full binary pairings instead of just their ranks handles repeated letters as well. Fix \(p\ge2\) and let each positive type occur exactly \(d\ge1\) times in the word. Use the header and omit the trailer. Join the \(k=d+1\) circles of each positive packet by \(k-1\) consecutive bridges at the grouped slice. Their regular neighbourhood is a genus-\(k\) handlebody. Discard the separator and record only the family of \(p\) binary first homology spaces with the pairings obtained from integral linking by dividing by two and reducing modulo two. Allow arbitrary permutations of the spaces and arbitrary changes of basis in each space.

One isomorphism class of these systems comes from at most \(\lvert\mathrm{GL}(k,2)\rvert^p\) words. To see this, choose a representative and try an ordered basis in each of its spaces. Treat its first vector as the anchor and the remaining \(d\) as occurrences. For distinct spaces \(A,B\), the pairing of the anchor of \(A\) with any occurrence of \(B\) must be one precisely when \(A<B\). Thus a valid basis assignment already determines the names of all the spaces by their order. Given these names, pairings between occurrence vectors of different types specify their chronological comparisons. All linear extensions give the same word as in the decoder above. An invalid assignment gives no word, and transporting any original set of core bases to the fixed representative gives a valid assignment. There is no separate factorial charge for permuting the spaces.

Consequently the number of distinct systems realized is at least
\[
\frac{(dp)!}{(d!)^p\,\lvert\mathrm{GL}(d+1,2)\rvert^p}.
\]
For \(d=1\) this gives \(p!/6^p\) systems on \(p\) genus-two handlebodies with no selector. More generally its logarithm is at least \(dp\log p-O(p(d+1)^2)\), by the factorial bounds and \(\lvert\mathrm{GL}(k,2)\rvert<2^{k^2}\). Thus even growing multiplicities \(d=o(\log p)\) retain \((1-o(1))dp\log p\) of log count as \(p\) tends to infinity. These estimates control collisions after forgetting bases. The general tetrahedron cost for realizing the family still includes the routing to its packets.

## Geometric cost for intervals with different active alphabets

Partition the chronological list into consecutive intervals \(I\), with length \(\ell_I\) and \(s_I\ge1\) distinct types. Put \(q=p+1\) including the separator. There is a sphere host with

\[
O\!\left(B(p)+\sum_I\left[s_I\log(1+q/s_I)+\ell_I\log(1+s_I)\right]\right)
\]

tetrahedra for the surface-link construction, for an absolute implied constant and finite setup \(B(p)\). The setup includes the actual marked page in the sphere and a compatible exterior. One may first take a regular neighbourhood of the embedded page, equip its two page sides and boundary annulus with the chosen abstract product chart, and triangulate the compact exterior relative to that boundary. All choices in this one-time triangulation depend only on \(p\).

On each of the two master disks use a bounded-valence balanced plane tree with the feet in rim order, thickened into a triangulation with \(O(q)\) faces and bounded-length passages per tree edge. The remaining strips are constant-size per type in the intrinsic page chart. In interval \(I\) the subtree from the root to the \(2s_I\) selected feet has \(O(s_I\log(1+q/s_I))\) edges: at depth \(d\) there are at most \(\min(2^d,2s_I)\) active nodes. A disk neighbourhood of the subtree with its selected foot corridors has the same order of boundary and interior inventory. Keep the selected bands and bridges with that neighbourhood in their actual registrations, on both master copies.

During this time interval rechart the two neighbourhood disks. Place a balanced disk on their active feet, with bounded-length corridors to the protected foot intervals in their inherited order. The inner chart costs \(O(s_I)\). In the outer annulus match the active sites by disjoint short strips; the gaps absorb the long old rim. In each such gap use a rim-side fan behind a bounded-width buffer on the inner chart and corridors. The high-valence fan vertex lies off all triangles visited by the curves, including their incident vertex stars. This takes linear cost in the old rim and active sites. The boundary-fixed change of a disk chart at either end of the interval is a ball between two triangulated disks with corresponding rims and can be filled by coning its boundary. The selected bands and joining strips stay literal. A requested curve can now use \(O(\log(1+s_I))\) triangles on its level, following a tree path on each disk. Its arc between assigned feet is isotopic in that disk to the original diameter.

For the time mesh use the triangle prisms of the page collar. Mark cuts for an interval only on the bounded-star spatial subcomplex supporting its change and on its side incidences. Along each original triangle make local horizontal cuts at the endpoints of intervals that use that triangle. Subdivide its vertical sides at times requested by either incident prism, using a common subdivision of their vertical edges. Fill each resulting time segment by coning its boundary when no inside pattern is needed. The original bounded stars charge this stock to the sum of support sizes. Inside the active disks use the same sparse-prism construction for the individual curves, now charging only bounded stars on their routes. The inactive fans can take prescribed side subdivisions without being cut throughout at each event time. No cut across an entire unused page or travel between intervals is needed. [Sparse prism and support-tree construction](sparse-book-pages-on-a-shared-ordered-binding.md)

For example, intervals of length at least \(\log q\) each using at most two arbitrarily chosen types cost \(O(B(p)+\sum_I\ell_I)\), even when the word changes letter at every position. For unrestricted interleavings the bound obtained by using one interval is \(O(B(p)+b\log(p+1))\), absorbing the fixed header and trailer into setup. A construction beating that scale for a sufficiently large family of residue matrices is still needed.
