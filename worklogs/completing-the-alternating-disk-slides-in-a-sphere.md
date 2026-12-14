# Completing the alternating disk slides in a sphere

The sphere recognition and the counting problem can be separated after just one disk per alternating circuit is left uncut. The following argument assumes the disjoint disk, framed knot and relative triangulation hypotheses of the mirrored-ear construction. It also applies to any compact exterior with the full-cut sphere property below. [Full-cut construction](mirrored-sentinel-ears-have-a-dual-unlink.md#conditional-sphere-reconstruction-by-doubling-a-cut-exterior) · [The two systems of bands](paired-height-bands-on-the-mirrored-ear-interface.md)

## Cutting and filling

Let \(E\) be a connected orientable three-manifold with boundary and let \(D_1,\ldots,D_b\) be disjoint properly embedded two-sided disks. Suppose the manifold obtained by cutting all these disks is connected. Keep a framed link \(K\) in the interior away from the disks and their boundary collars. Assume that the double of the full cut manifold, with surgery on the back copy of \(K\), is a three-sphere. The boundary gluing in a double is the identity.

On each component of the union of the time and height matchings omit one band. The remaining bands are paths, including a path of one edge if the two matchings joined the same two vertices. For each retained band use the boundary band sum of parallel copies of its two incident disks. Assume the band interiors are disjoint from every old rim and from one another, with adjacent bands using opposite shores of their common disk. Retain an original disk at one endpoint of each path as a root, displaced away from its unique band. Write \(c\) for the number of roots.

The roots and the \(b-c\) band sums form a slid version of the original disk system. Direct each path away from its root and work from its far endpoint back to the root. Slide the current child's disk over the still unused copy of its parent's disk, using their assigned band. At the next slide the parallel copy already used lies on the opposite shore. All slides take place in a neighbourhood of the disks, bands and boundary disjoint from \(K\). For a single slide the two ways to cut both disks give homeomorphic manifolds. In the cut along the parent, sliding the child's boundary across a disk scar is a boundary isotopy extended over a collar. Equivalently both systems have the same regular neighbourhood together with the boundary, up to isotopy away from the link. Iteration identifies the full cut manifolds with their framed interior links.

Let \(F\) be obtained by cutting just the band sums. In the double of \(F\), perform the prescribed surgeries on the back copy of \(K\). The doubled roots give \(c\) disjoint embedded two-spheres. Cutting these spheres and capping every resulting spherical boundary gives the surgered double of the full cut manifold. To see this at a single root, the front and back cut each have a disk scar on either side of the root. A corresponding front and back scar meet on their circle to make each boundary sphere. Filling this sphere by a ball is equivalent to gluing the two scars by the identity, using the product thickening of a disk. The full cut manifold is connected and the two copies meet along the old boundary outside the disk collars. The capped result is therefore connected and is the assumed three-sphere. Reversing the sphere cuts identifies the partially surgered double with \(\#^c(S^1\times S^2)\), equipped with the displayed sphere system.

If there are disjoint framed curves in the back meeting the doubled roots geometrically by the identity matrix, surgery on them gives a three-sphere. Cut and cap the root spheres to display the zero-handle and \(c\) four-dimensional one-handles whose boundary is the partially surgered double. Each new two-handle goes geometrically once through its assigned one-handle and misses every other one. The handle cancellation theorem cancels all pairs for any integral framings. In the paired construction one can use the centre curve of each whole alternating circuit, pushed into the back collar, when its disjoint chart is retained. Each centre curve crosses its own root boundary once and avoids all other roots and the cuts.

For \(c=1\) there is also a size bound independent of finding this particular curve. Suppose the triangulated back after the prescribed surgeries, with the root disk included as a subcomplex, has size \(t\). Cut it along that disk. The result is connected because the full cut was connected and interior link surgery preserves connectedness. Join corresponding face interiors of the two scars by an arc in a simple path of its tetrahedral dual graph. The arc passes through each visited tetrahedron once and closes across the root disk after regluing. If both ends lie in one tetrahedron they can be joined inside it. A fixed subdivision or a relative prism subdivision along the passages carries a tube of the resulting curve in \(O(t)\) tetrahedra. Choose a section of its normal circle bundle along the path and close it in the last prism, giving an integral framing with the same cost. Gluing a solid torus with that surgery slope takes \(O(t)\) tetrahedra by extending the rectangular tube chart as a product. This produces an actual sphere containing the first copy of \(F\). Identifying its *embedding* with the original embedding of \(F\) requires additional data.

## What an orbit would measure

Use the height convention in the paired-band note. In the pair of time slots indexed by \(a\) the positive slot has height \(2\pi(a)-1\) and the negative slot height \(2a\). Each orbit \(O\) of \(\pi\) uses both heights \(2r-1,2r\) for every \(r\in O\). Write \(T_O\) for its surface centre curve and \(B_O\) for its signed aggregate of rear bigons in the original sphere. Orient the circuit up the positive columns and write \(s_j\) for the sign of slot \(j\).

Suppose \(B_O\) can be carried as a first-copy integral cycle across the cuts by repairing its opposite crossings on each band-sum disk. Such a repair adds the boundary of a strip on the disk, so it preserves linking with every disjoint \(K_i\) in the original sphere. Its residual intersection with the root disks agrees with that of \(T_O\), with orientations chosen alike. Assume the \(K_i\) freely generate the full-cut homology, as in the mirrored meridian construction. Cutting or restoring the roots adds one independent handle generator per root, so the \(K_i,T_O\) form an integral basis for the partial exterior. Perform the zero-framed back surgeries on the \(K_i\) and use the \(T_O\) as the other back surgery components.

In this basis \([B_O]-[T_O]\) belongs to the span of the \([K_i]\). The original framed linking matrix vanishes on that span, since \(K\) is a zero-framed unlink. The double-surgery formula gives

\[
\operatorname{lk}_{\rm new}(K_i,B_O)=
\operatorname{lk}_{\rm old}(K_i,B_O)-
\operatorname{lk}_{\rm old}(K_i,T_O).
\]

This equality is independent of how the residual surgery curves link each other. [Surgery calculation](linking-in-a-double-after-surgery-on-a-homology-basis.md)

If the calibrated outer-to-target bigon contributes \(-s_j\) for a later smaller slot \(j\in O\), and zero otherwise, the surface formula for the past smaller slots gives

\[
\operatorname{lk}_{\rm new}(K_i,B_O)
=-\sum_{j\in O,\ H_j\le H_i}s_j.
\]

Here membership of a slot means that its height belongs to an orbit pair. The sum over a complete adjacent height pair vanishes. Thus the right side is \(-1\) precisely at the odd heights \(2r-1\) with \(r\in O\), and zero at all other heights. An unordered collection of these column vectors recovers the orbit partition. Even restricting to fixed-point-free involutions of an even number \(k\) of time pairs would give \((k-1)!!\) different partitions. This is a conditional count. The earlier small chart verifies the relative sign at qualifying pairs, and its uniform geometric calibration is part of applying the formula.

An essential marking issue is present even for those involutions. Repairing two crossings of a disk may split one oriented circuit into a satellite and the remaining circuit. The union of all repaired curves with a common colour gives just their sum. The sum of the displayed vectors has entry \(-1\) at every odd height for every partition. Independently specifying the orbit for each separated piece can consume the entire logarithm of the proposed count. A lower bound from this formula requires a way to read the individual vectors or equivalent supports from the final triangulation within the size and marking budget.
