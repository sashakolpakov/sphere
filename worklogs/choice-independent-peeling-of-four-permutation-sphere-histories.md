# Choice-independent recognition of four-permutation sphere histories

Let a tuple on a finite sheet set consist of four permutations, with fixed colour names. Start with the singleton and use the [two-colour insertion rule](recovering-paired-insertions-from-four-permutations.md). Call a tuple **reachable** if at least one such history produces it. Each reachable tuple gives a four-vertex triangulation of the 3-sphere, and simultaneous-conjugacy classes transfer to unmarked spheres up to an exponential factor. The following recognition theorem removes the search over histories.

## Every available deletion succeeds on a reachable tuple

For each pair \(a,b\), the bipartite graph has the cycles of \(\sigma_a,\sigma_b\) as vertices and one edge for each sheet. The vertex rotations are \(\sigma_a,\sigma_b^{-1}\). In a tuple with all six pair maps planar, call a sheet \(z\) **eligible** if precisely two colours \(a,b\) move it and its edge is a nonbridge in that pair graph. Erasing a sheet from a permutation means skipping it in its cycle and dropping an empty cycle. Erasures of distinct sheets commute.

**Theorem.** On a reachable tuple with at least two sheets, every sheet moved in precisely two colours is eligible. Erasing any such sheet gives another reachable tuple. Thus one can test reachability of any tuple by checking planarity of the six maps and repeatedly erasing any eligible sheet. Acceptance means reaching the singleton. All choices give the same acceptance decision.

To prove this, fix an accepting history and keep the sheet names. At each insertion an old sheet can gain active colours, and every colour that already moves it continues to do so. A sheet \(z\) with exactly two final active colours \(a,b\) therefore had this same mask from birth onward. If \(z\) is the seed, designate the other sheet in the first two-sheet tuple as seed instead. Either gives exactly those four permutations after the first move. This makes \(z\) an ordinary newborn throughout the argument.

At birth its \(a,b\) edge is inserted between old vertices in the same component, so it is a nonbridge. Later steps keep the old vertices and edges in the \(a,b\) graph. They add an edge between existing vertices, attach a pendant edge, or create an isolated edge component. Consequently \(z\) remains a nonbridge at every subsequent stage.

Erase \(z\) throughout the history following its birth. At a later step let \(w\) be the newborn and let \(i,j\) be its active pair. If \(\{i,j\}\ne\{a,b\}\), then \(z\) is pendant or isolated in the \(i,j\) graph since at least one of these colours fixes \(z\). Removing it preserves a cycle containing \(w\). If the pairs coincide, removing \(w\) first restores the preceding graph, in which \(z\) is a nonbridge. Thus deleting both edges keeps every vertex and every connected component. In particular \(w\) belongs to a cycle after removal of \(z\). In both cases the two colours still move \(w\), since its remaining edge is a nonbridge.

Deletion restricts each planar ribbon map, preserving planarity. A nonbridge \(w\) in its active plane map has two different incident faces. Erasing it merges these faces, making its two old attachment corners incident with a single face, exactly the inverse insertion test. The other two colours fix \(w\). Thus each stage in the restricted history is an allowed insertion of \(w\), with predecessor given by commuting the two sheet erasures. The birth of \(z\) itself disappears, proving the theorem. If an arbitrary tuple reaches the seed, the reverse moves are a history by the same local test. This also proves the rejection direction. Directly recomputing bridges and cycle partitions after every erasure takes \(O(m^2)\) time on \(m\) sheets.

## An integral lattice condition

Write \(L=\{v\in\mathbb Z^m:\sum v_z=0\}\), with standard coordinate vectors \(e_z\). For each colour let
\[
       U_i=\langle e_z-e_{\sigma_i(z)}:z\text{ a sheet}\rangle_{\mathbb Z}.
\]
Equivalently, the coordinate sums on the individual \(i\)-cycles must be zero. Every reachable tuple satisfies both internal direct-sum identities
\[
    L=\bigoplus_{i<j}(U_i\cap U_j),\qquad
    U_i=\bigoplus_{j\ne i}(U_i\cap U_j).
\]

Both hold on the singleton. Extend old vectors by zero at the newborn \(z\). In an insertion at old attachment sheets \(x,y\) of colours \(a,b\), the only changes are
\[
    U'_a=U_a+\mathbb Z(e_z-e_x),\qquad
    U'_b=U_b+\mathbb Z(e_z-e_y).
\]
The old \(a,b\) graph connects \(x\) to \(y\). Summing differences along a path gives \(e_x-e_y\in U_a+U_b\) over the integers. This produces a common vector \(v\in U'_a\cap U'_b\) with coordinate \(1\) at \(z\). Every other vector in that intersection reduces to \(U_a\cap U_b\) on subtracting its \(z\)-coordinate times \(v\). Every other pair intersection is unchanged, as its elements have zero \(z\)-coordinate. The new zero-sum lattice and each of the two active colour lattices are therefore obtained from their respective old lattices by adjoining the same direct summand \(\mathbb Zv\). This proves both assertions inductively.

For example, writing \(c_i\) for the number of \(i\)-cycles and \(h_{ij}\) for the number of pair components gives
\[
     \operatorname{rank}(U_i\cap U_j)=m-c_i-c_j+h_{ij},\qquad
     \sum_i c_i=2m+2,\qquad c_i=\sum_{j\ne i}h_{ij}-2.
\]
The rank formula follows since \(U_i+U_j\) is the full zero-sum lattice on each pair component. The other identities follow by taking ranks in the two direct sums.

Planarity and these numerical identities alone do not certify reachability. On four sheets take \((12)(34),(13)(24),(14)(23),1\). Each pair of active colours gives a square, and the remaining maps are unions of stars. Every sheet moves in three colours. The pair intersections have primitive generators \((1,-1,-1,1),(1,-1,1,-1),(1,1,-1,-1)\) for the three active pairs. They have the required ranks but together span a sublattice of index four in \(L\), as their first three coordinates have determinant of magnitude four.

There are at most \(C^m\) reachable simultaneous-conjugacy classes. Indeed all the native moves are proper 2-dipole additions from a single coloured seed, so their final coloured graphs number at most exponentially many by the [positive dipole descendant theorem](../positive-dipole-descendants.md). The [local bracket inverse](recovering-paired-insertions-from-four-permutations.md#local-data-recover-every-birth-pair) bounds the number of reachable reference matchings per graph by another exponential. The unrestricted sphere question therefore requires a family outside these single-seed positive histories.
