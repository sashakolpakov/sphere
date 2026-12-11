# A region graph that detects the full sphere group

Take the [paired blocks](geometric-normal-generation-for-paired-block-registers.md) with one root and \(d-1\) even blocks. Write \(A,B\) for the cyclic orders on the \(d\) block names including the root, and \(\gamma=B^{-1}A\). The mixed surface \(N\) is nonorientable of genus \(2h+1\), where \(2h=d-c(\gamma)\). Its primary axes \(R,G\) are characteristic and one-sided. Consider the core with two stations per even block. Its positive mixed disk is unique. In a negative disk corresponding to a \(\gamma\)-cycle the terminal side occurrences appear, in cyclic order, as
\[
                 u_i,\ t_i,\ u_{\gamma i},\ t_{\gamma i},\ldots .
\]
Here \(t_i\) is a red terminal side and \(u_i\) a green terminal side. The signs on the \(u\)'s are suppressed for this cyclic-order statement.

Choose \(h\) disjoint green repair loops by matching pairs of \(t\)-slots within individual \(\gamma\)-cycles. Join the midpoints of each pair by a chord in its negative disk and a chord in the positive disk. The matching must be noncrossing in \(A\) and within each \(\gamma\)-cycle. Use \(h\) red repair loops on the \(u\)-slots in the same way, requiring noncrossing in \(B\) and in each \(\gamma\)-cycle. The two systems in the positive disk may occupy disjoint parts, since its \(t\)-slots and \(u\)-slots form two successive runs after skipping internal block edges.

In each negative disk \(D\), cut along its green chords. Form a graph \(H_D\) on the resulting regions, with one edge per red chord joining the regions containing its endpoints. Loops and repeated edges are allowed. Then
\[
  \pi_1(N)/\langle\!\langle R^2,G^2,\text{all chosen loops}\rangle\!\rangle=C_2
  \quad\Longleftrightarrow\quad
  H_D\text{ is connected in every disk}.
\]
All connected \(H_D\) are then trees. This certifies an actual sphere of size \(O(d)\) via [separate disk fillings](separate-disk-fillings-of-one-face-maps.md), regardless of the number of red–green intersections in those disks.

## From intersections to group relations

The regions cut out by the green chords in any disk form the vertices of a tree \(T_D\), with one dual edge per green chord. A red chord crosses exactly the tree path between its endpoint regions when drawn without bigons. Thus its intersection vector modulo two is the path vector in the edge basis of \(T_D\). The boundary operator on a tree identifies its edge space with the even vertex subsets. Consequently the rank of these vectors in \(D\) is \(|V(H_D)|-c(H_D)\).

All \(2h\) repair classes have zero orientation character. Inside \(H_1(N;\mathbb F_2)\) the subspace of such classes is a nonsingular symplectic space of dimension \(2h\). Indeed the characteristic axis has self-intersection one and splits off an orthogonal line. The two old squares vanish in mod-two homology, and each colour family is isotropic. Therefore a quotient of mod-two dimension one requires the matrix pairing the two \(h\)-tuples to be invertible. The rank calculation gives the stated necessity and, under the connectivity hypothesis, independence of the green curves.

For sufficiency, cut along all the green repair curves and cap the new boundary circles. Independence modulo two gives a connected cut surface, since the boundary of a proper union of cut components would give a nonempty dependence. The capped surface has Euler characteristic one and is \(\mathbb {RP}^2\). Killing the green curves in \(\pi_1(N)\) therefore leaves \(C_2*F_h\). Van Kampen gives one free letter per pair of capped boundaries. Write \(c\) for the crosscap generator.

In each negative disk choose a root region, a point in each region, and paths from a common basepoint to those points in the cut surface. There are two ways to reach a point in region \(v\). One uses its chosen cut-surface path. The other uses the path to the root followed by a path in the original uncut disk. Their difference gives a group element \(X_v\), with \(X_{\rm root}=1\). Paths inside one region can be used consistently to reach any chord terminal in it. The nonroot \(X_v\)'s, over all disks, freely generate the free part relative to \(C_2\). Along a path in \(T_D\) each new edge introduces its own stable letter exactly once, with possible factors in \(C_2\) and earlier letters. Rooting the trees gives an invertible change of generators by induction.

A red loop runs between regions \(v,w\) in the disk and returns by the positive chord disjoint from all green curves. Conjugate its word by the two chosen paths. The relation has the form \(X_w c^\epsilon X_v^{-1}=1\), up to orientation and conjugacy. The exponent occurs because its return path, together with the chosen cut-surface paths, lies in the capped projective plane. Tree edges now successively eliminate all the \(X_v\)'s. Orientation still surjects onto \(C_2\) because all added curves are two-sided. The old squares already hold. This proves the nonabelian assertion without any triangular hypothesis on the original intersection matrix.

## Longer return paths with the same certificate

The group argument also prices a wider class of repairs. Keep \(h\) disjoint green curves with the same disk chords. In each disk choose disjoint **red arcs** with endpoints in the regions. Close each arc by a path on \(N\) that misses the green curves. Require the resulting red loops to be two-sided and pairwise disjoint. The return paths may traverse several old faces and may revisit regions of a negative disk. Each return path is required to avoid every green curve, and the red loops as drawn must be embedded. The same connectivity test suffices. Their mod-two intersection vectors still come solely from their distinguished disk arcs. The preceding change of free generators and tree elimination apply verbatim. One can also use more red loops if a subset supplies a spanning tree in every disk.

Even the old axes may be kept solely as marked curves in the equator for this direction. The green system and the selected red loops already leave \(C_2\) via orientation before imposing the two old squares. Lift the two systems to the orientation double, attach their disks on opposite sides and cap the spherical boundaries. The cost is \(O(d+w)\) where \(w\) counts all passages of the new curves across the old axes. This allows a return path to cross either old axis, with every such passage charged. A system with \(\exp(\Omega(d\log d))\) different registered inputs and \(w=o(d\log d)\) would give a superexponential sphere lower bound. There is presently no such estimate for the longer paths.

## Partial trees and several excursions

Suppose that the \(h\) green curves are already known to be independent. This is available on the [factorial family with one complete cut system](paired-registers-with-a-planar-portal-model-for-the-second-cut.md), after exchanging the colour names. Choose any collection of two-sided red loops of the single-disk-arc type, with exterior paths as above. If \(H_D\) has \(c_D\) components, then before imposing the old axis squares, the exact remaining group is
\[
                        C_2*F_{\sum_D(c_D-1)} .
\]
Choose a spanning forest in each \(H_D\). Along its edges, express each \(X_v\) as the component representative multiplied on the right by a power of \(c\). The root component has representative 1. A redundant edge becomes a conjugate of a power of \(c\). Its exponent must be even, since orientation survives and detects \(c\). Thus those edges impose no further relation. This identifies exactly which generators remain after a partial geometric repair.

A red loop may now have several distinguished arcs, even in different negative disks. Assume every portion between successive arcs misses the green curves. An arc from region \(v_i\) to \(w_i\), based using the chosen cut-surface paths, reads \(X_{v_i}^{-1}X_{w_i}\). The following exterior path, based the same way, reads \(c^{\epsilon_i}\); its exponent is given by orientation transport around that based path in the cut surface. Therefore the cyclic relator is
\[
                 \prod_i X_{v_i}^{-1}X_{w_i} c^{\epsilon_i}.
\]
Inserting the forest substitutions gives explicit words only in the residual component generators and \(c\). In particular, if the remaining words successively eliminate a generator that appears exactly once, with just earlier eliminated generators and \(c\) elsewhere, and all the loops are two-sided, the final group is \(C_2\). All the red loops together must be disjoint for the separate filling, but intersections with the green loops inside the distinguished disks carry no tetrahedron charge. This gives an algebraic test for repairs which one chord in each disk cannot express.

For the original short chords there is a [reversible plane-map construction](plane-bipartite-maps-for-short-chord-registers.md). The region group test extends beyond that construction because its exterior return path need not be one positive chord. The finite verification uses the independently traced signed mixed face words, retracts each chord to its characteristic polygon boundary and calculates the resulting group presentation on the old arrows. It tests every choice in full negative faces on three and five block names against both integral group simplification in the successful cases and mod-two rank in all cases. [Verifier](verify_paired_block_region_graphs.py)
