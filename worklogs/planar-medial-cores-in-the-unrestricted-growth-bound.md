# Planar medial cores raise the unrestricted sphere growth rate

Let \(S_N\) count unlabelled generalized triangulations of \(S^3\) with \(N\) tetrahedra. Then
\[
                         \lim_{N\to\infty} S_N^{1/N}>9.40949348 .
\]
The previous certificate gave \(9.40015720\). The additional triangulations come from nonseparable planar maps whose vertices and faces all have even degree. The proof uses one tetrahedron per input edge and counts isomorphism classes after decoration. [Previous certificate](reusing-lune-tetrahedra-and-folded-face-channels.md) · [Exact verifier](verify_planar_medial_core_rate.py)

## A rooted map gives a distinct flagged sphere core

Let \(P\) be such a map on the oriented sphere with \(n\ge4\) edges, rooted at an oriented edge. Its medial map \(D\) has \(n\) vertices of degree four. The faces of \(D\) surround either a vertex or a face of \(P\), so all have even degree and \(D\) is bipartite. The boundary of every face of the nonseparable bipartite map \(P\) is a simple cycle, including a digon when there are parallel edges. A vertex and face of \(P\) thus meet in at most one corner. The dual of \(D\) is their incidence graph, with one edge per corner, so it has no parallel edges. A bridge of \(D\) is impossible by even valence, and a minimal two-edge cut would be a two-edge cycle in this dual. Hence \(D\) is four-edge-connected.

Apply the planar sphere construction to \(D\). Each tetrahedron has four distinct true vertices. If two triangular faces had the same three physical edges, their union would be an embedded sphere. The tetrahedra on its two sides would be separated by the two corresponding dual edges. Thus each of the \(2n\) physical faces has its own triangular boundary, as required by the closed-sphere core identity. [Planar construction and recovery of the rotations](all-k-looped-cuts-planar-bipartite-spheres-and-crown-obstruction.md) · [Closed-sphere core identity](closed-sphere-cores-and-unrestricted-triangular-insertions.md)

Root \(D\) at the midpoint of the root edge of \(P\). Choose the outgoing medial dart that keeps the region of the original tail vertex on its left. Order the corners of the corresponding tetrahedron by their opposite darts in clockwise order, beginning with this dart. Fix the shore and face-colour conventions at the root. The flag recovers the dart and clockwise order. The extended face bijections then propagate the order throughout the dual as proved in the planar construction. The checkerboard colour to the left of the root dart identifies the vertex regions of \(P\) and hence the original rooted map. This gives one distinct tetrahedron flag per rooted input without dividing by an automorphism bound.

## Recovery after stellar subdivisions

Each original vertex has even corner degree since its link is a triangulated sphere. Degree two would place it in two distinct tetrahedra, with all three incident faces of one paired to the other. This would give a two-edge cut around those tetrahedra, since \(n>2\) and the dual has no loops. The original degrees are therefore at least four.

Subdivide any tetrahedron by a stellar \(1\)-to-\(4\) move, recursively to depth eight. All tetrahedra retain four distinct corners. Each new internal face is identified by its fresh centre and the two old corners on that face. It cannot duplicate an old rim. The old faces retain their rims.

An incident subdivision increases the corner degree of an original vertex by two. An original vertex of degree four at any stage of reversing the subdivisions therefore still has all its native incident tetrahedra at that stage. Their adjacencies cannot contain a \(K_4\), since the native dual is bipartite. In contrast, a stellar centre of degree four has no surviving subdivision of any of its four original children. Its four incident tetrahedra form the stellar ball with dual \(K_4\). Removing those balls therefore recognizes precisely the current leaves. Distinct leaves have disjoint tetrahedron interiors, so successive removals recover the base and its four-slot subdivision trees. The native face-insertion inverse first removes balls inserted into the final faces. [Substitution and flag weights](multivertex-cores-in-the-sphere-growth-certificate.md)

These decorated bases are disjoint from the terms in the preceding certificate. An old one- or two-vertex base has a loop edge that survives stellar subdivisions. A final pillow on a face with at most two true vertices has a tetrahedron with repeated corners. Our tables have four distinct vertices in every tetrahedron. In the remaining multi-vertex census stocks, the original degrees are at least six, so the stellar inverse recovers their bases as well. That census ends at seven tetrahedra. At size four our bases have at least four vertices of total degree sixteen, which precludes minimum degree six. The earlier isolated bases of sizes two and five enter only as bare tables. The new stock uses size four and even sizes from eight to eighty. Its proper stellar descendants have at least seven tetrahedra.

## Counting the extra terms

Write \(b_h\) and \(c_h\) for the counts of all and nonseparable rooted maps of the specified type with \(2h\) edges. Put \(b(t)=1+\sum_{h\ge1}b_ht^h\). The enumeration and the decomposition at the block containing the root edge give
\[
 b_h=\frac{3^{h-1}}{h(2h+1)}\binom{3h}{h+1},
 \qquad b(t)=1+\sum_{h\ge1}c_h\bigl(t b(t)^4\bigr)^h .
\]
A block of \(2h\) edges has \(4h\) corners in which to insert rooted maps. Both the Eulerian and the bipartite conditions pass to the blocks and are preserved by corner insertion. The second equation determines the \(c_h\) successively in integers. The values for \(2h=4,8,10,12,14,16\) are \(2,54,442,4032,39706,413358\). [Liskovets and Walsh, equations (4.3) and (4.4)](https://www.info2.uqam.ca/~walsh_t/papers/UNICURS.pdf#page=8)

Use the native operator's variable \(u\) for a framed slit sphere and set \(e=1+u\). A stellar move adds three tetrahedra and six eligible internal faces. The four children have the same four-distinct-corner type. Thus \(F_0=1\) and \(F_{j+1}=1+z^3e^6 F_j^4\). The extra mass in the native fixed-point operator is
\[
 \frac e2\,\partial_e
 \sum_{n\in\{4,8,10,\ldots,80\}}\frac{c_{n/2}}{n}\,
                  z^n e^{2n}F_8^n .
\]
The factor \(1/n\) converts root-flag counts to the base weights used by the operator. The derivative marks an eligible face with its bank and corner order. Any additional flags on the same unmarked bases only increase the true weight.

At \(z=1/9.40949348\), outward rational evaluation at \(u=0.45904459+j(0.0000015)\), \(j=-2,-1,1,2\), gives a uniform positive lower margin exceeding \(7.88\cdot10^{-9}\) for the operator minus \(u\), by the two exterior secants and convexity. The finite-witness and flag-forgetting arguments give the strict bound at all sizes. [Rational calculation](verify_planar_medial_core_rate.py) · [Transfer to the unrestricted growth rate](multivertex-cores-in-the-sphere-growth-certificate.md)
