# Sphere dual graphs from four-component Brunnian splitting patterns

Let \(S(n)\) count unlabelled sphere face tables with at most \(n\) tetrahedra. Count graph isomorphism types \(B(N)\) witnessed as follows. A link in a triangulated \(S^3\) of size at most \(N\) is an edge subcomplex and every sublink of at most three components is an unlink. The common intersection of all its nonsplit four-component subsets is a pair. On the components outside that pair, form the graph whose edges are obtained by deleting the pair from these nonsplit subsets. With absolute constants,

\[
 S(n)\le 6^{2n}B(Cn), \qquad B(N)\le \exp(cN)S(N).
\]

All components in the construction are unknotted. The decoder forgets their names, orientations, spanning disks and corridors. A fixed derived subdivision permits honest simplicial link pairs at linear size rescaling.

## One local ball

Start with four parallel strands \(K,P,U,V\) in a product ball. Keep the last three vertical. Move the first around them by the point-push \([u,[v,p]]\), using positive based meridians and the convention \([a,b]=aba^{-1}b^{-1}\). The graph of this moving point in the time coordinate is a fixed finite tangle relative to its boundary. Forgetting any strand restores a trivial tangle by an isotopy relative to the boundary. Without \(K\) the others never moved; without a stationary strand the commutator is trivial in the punctured disk group, and a based null homotopy lifts to an isotopy of the section.

## Building all the test balls inside an existing triangulation

In a sphere table of \(t\) tetrahedra take its embedded tetrahedral dual and subdivide every edge twice with two private vertices. The resulting graph \(G\) is simple, with \(5t\) vertices, \(6t\) edges and degree at most four. Degree-four vertices identify the old tetrahedra and suppression recovers the old edges, including loops. Use bounded vertex balls and edge tubes in the barycentric charts of the input sphere. Place a test ball near the midpoint of each tube \(uv\).

Build disjoint trees for station components \(C_v\), and two more for global components \(K,P\). At \(v\) use a star, with one leaf reaching each of its incident edge boxes. For each global tree take a separate copy of a subdivided spanning tree of \(G\); for each non-tree edge add only one half-edge to reach its midpoint. Add a short private bud to every test ball. Let any through lanes bypass that ball. In a vertex ball or edge tube only a bounded number of lanes or branches meet. The finitely many required disjoint trees with prescribed ends in a local ball can be embedded by general position in dimension three. Consequently all templates, including their mesh transitions to the outside, have bounded size per original vertex and edge.

Thicken each tree in its own regular neighbourhood to a ribbon disk. There is no cycle obstruction to the choice of strips on a tree. Extend and round the four relevant leaf tips in separate sectors in each edge ball. Its intersection with the disk boundaries consists of four boundary-parallel arcs with disjoint local bridge disks. Parametrize this trivial tangle by the four product strands. The resulting link of disk boundaries is initially a trivial unlink, since its disks are pairwise disjoint. Apply the fixed replacement independently in every test ball, using \(C_u,C_v\) for \(U,V\). All proper sublinks of a local replacement can be returned to the original tangle independently of the outside. Thus every sublink on at most three components is an unlink.

## Detecting each edge in the closed link

Only quadruples of the form \(K,P,C_u,C_v\) can retain a modification. When \(uv\) is absent they return to the original unlink. When \(uv\) is present exactly one box survives, by simplicity of \(G\). Its three stationary components form an unlink, whose exterior group is free on their meridians. Initially \(K\) bounds a disk in that exterior. The replacement of one subarc now gives the conjugacy class of the nested commutator of the three local meridians. Each local meridian is a conjugate, up to sign, of its global counterpart. In the Magnus expansion the first nonzero term of this commutator has degree three and equals

\[
 \pm(UVP-UPV-VPU+PVU).
\]

This follows by taking the bracket of the leading linear terms. Conjugating the meridians or the entire word preserves this term. The four-component link is therefore nontrivial. Since all its proper sublinks are unlinks, any splitting sphere would express it as a split union of two unlinks, making it an unlink. Hence it is nonsplit.

The nonsplit four-element subsets are exactly \(\{K,P,C_u,C_v\}\) with \(uv\in E(G)\). Their intersection is \(\{K,P\}\), since no station belongs to every edge of even a single twice-subdivided old edge (including an old loop). Using the other components as vertices, delete the two common elements from each nonsplit subset to recover \(G\). This uses only Boolean split decisions, which survive mirrors.

## The counting inequalities

From \(G\) recover the old dual by suppression. At each tetrahedron identify the four incidence flags with its faces; every such choice differs by a tetrahedron relabelling. For each of \(2t\) dual edges there are at most six affine triangular gluing maps. Thus at most \(6^{2t}\) input tables produce any one graph. For the reverse inequality each sphere with at most \(N\) tetrahedra supplies at most \(2^{6N}\) subsets of its edges; every link subset accepted by the rule gives a unique graph. These prove the bounds with sizes at most the stated budgets.

It would suffice to realize superexponentially many different such patterns efficiently, even if the link as a whole is quite different from this disk-and-box model. Applying the construction only to graphs already supplied by sphere triangulations leaves their number undetermined. The [Hopf construction](permutation-graphs-from-four-component-hopf-sublinks.md) realizes factorially many four-component tests at logarithmic overhead under different three-component sublink conditions.
