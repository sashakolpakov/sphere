# Local phases over paired positions on a path

Order \(m\) red vertices along a black path, with \(m\) even and two sites at each red vertex. Pair the red vertices by an arbitrary fixed-point-free involution \(\sigma\). For each paired pair of red vertices, the four sites form a quartet. The old transport \(A\) exchanges the two red vertices of every quartet, carrying their respective slots to the same offsets or both to opposite offsets. The new transport \(B\) can be *any* of the 24 permutations on each quartet, independently. The size of the [doubled table](two-return-stars-in-one-imprimitive-parent-suffice.md) is \(8m\) tetrahedra. Its black and white shapes are fixed throughout, since \(A\) commutes with \(R\).

At \(m=8\) **all 105 pairings have an actual sphere registration** with these local choices. One particular choice per pairing gives 94 different unmarked Regina isomorphism signatures. The 105 presentations also reduce to the trivial group independently by signed substitutions and group simplification. The [105 certificates and verifier](verify_quartet_local_sphere_phases.py) are explicit. The four sign changes used among these certificates repair four pairings on which every quartet-local \(B\) fails when \(A\) carries slots to the same offset.

## An exact algebraic phase test

Number sites \(0,\ldots,2m-1\), with red vertex \(r(s)=\lfloor s/2\rfloor\). The involution \(R\) exchanges both sites at each red vertex. The involution \(V\) fixes the endpoints and pairs the internal sites across successive red vertices. Write \(q(s)\) for the quartet of \(s\), and \(\epsilon(s)=1\) if its red vertex is the smaller member of its paired pair and \(-1\) otherwise. Put \(P=BA\), a permutation preserving each quartet.

The old-letter relations from \(A,AR^{-1}\) make the letter at \(s\) equal to \(h_{q(s)}^{\epsilon(s)}\), with one free generator per quartet. Indeed \(A\) and \(AR^{-1}\) are the two distinct exchanges between the two two-site red vertices, so either source letter is inverse to each target letter. The surviving old rank is exactly \(m/2\), which is linear. [General old-rank estimate](old-surviving-rank-and-simultaneous-two-block-transports.md)

Write \(y_s\) for the new-letter names and put \(z_s=y_s h_{q(Vs)}^{-\epsilon(Vs)}\). From a new site \(s\), either cross-layer word next visits old \(AVs\), then returns to new \(PVs\) or \(PRVs\), respectively. The full presentation therefore has the two positive cycle families of \(PV,PRV\) in the \(z_s\), and the cycle words of \(B\) in the \(y_s\).

The two \(z\)-families are obtained by oriented polygon gluing with vertices indexed by the cycles of \((PV)^{-1}PRV=V^{-1}RV\), hence by the red vertices. This surface is planar componentwise on every sphere: its Euler sum is \(c(R)+c(PV)+c(PRV)-2m\), that of the actual 012 links after deleting the pendant new red vertices, and its component count is also the same. For the latter, the 012 link has the old first-return pair \(R,AVB\). Conjugate that pair by \(A^{-1}\), using commutation with \(R\), then by \(V^{-1}=V\), to obtain \(V^{-1}RV,PV\). Thus planarity here is necessary and testable before the group simplification.

When planar, the two families allow one potential \(g_i\) per red vertex, normalized at one vertex per surface component. The tail of \(z_s\) is the cycle of \(V^{-1}RV\) through \((PV)^{-1}s\) and its head is the cycle through \(s\). The resulting complete group has precisely the cycle relations of \(B\) on the substituted letters
\[
       y_s=g_{r(P^{-1}s)}^{-1}\ g_{r(Vs)}\ h_{q(Vs)}^{\epsilon(Vs)}.
\]
To justify the substitution, the edge differences shown are flat around every polygon. Conversely the faces on each connected sphere force path independence, which recovers all the vertex potentials from the edges. After the one-vertex identification the remaining group of the polygon families alone is free on the nonnormalized potentials. Therefore planarity followed by triviality of this displayed presentation is equivalent to spherehood, by the [truncated group criterion](positive-cycle-presentations-on-tree-shore-maps.md). Every relator has at most four substituted letters.

There is an independent switch on the old offsets. Let \(F\) act by \(R\) throughout any selected quartets and by identity elsewhere. Replacing \(A,B\) by \(FA,BF\) leaves \(P\), the planar surface, its potentials and every displayed substituted letter unchanged. Only their partition and their order in the final cycle words now come from \(BF\). This is a direct way to vary the last relations after fixing the crossed paths.

## Exact finite counts

With all old offsets preserved, we ranged \(B\) over \(24^{m/2}\) choices independently for every pairing. The two necessary planar tests for the new maps, the native positive presentation and Regina recognition give the following totals. “Registrations” retains the named path, layers and slots.

| Red positions | Pairings | Candidates | Sphere registrations | Pairings admitting a sphere |
|---:|---:|---:|---:|---:|
| 6 | 15 | 207,360 | 1,750 | 15 |
| 8 | 105 | 34,836,480 | 29,896 | 101 |

At eight positions the four misses in zero-based image lists are \(27056341,35706142,53617024,63412705\). They form two pairs under path reversal. Every unsigned choice at each of these four fails either a planar-link test or mod-two independence of the group relations. Flipping the first quartet of each of the first two representatives and choosing its other phases gives spheres, and reversing the path handles both remaining lists. The certificates verify this directly by sphere recognition.

The finite result permits one to retain all pairings through eight positions. Extending this to a family of \(\exp(m f(m))\) pairings with unbounded \(f\) would suffice. Indeed \(R',V'\) distinguish the old layer via the moved sites of the red rotation. On that layer the red-blue path has at most two automorphisms. There are at most 48 readings of names and shore on the eventual unmarked output.

## A restriction on large pairings

Let \(Q_\sigma\) have one vertex per quartet and one edge for each of the \(m-1\) internal \(V\)-swaps, from the quartet containing the site before that gap to the quartet after it. Loops and parallel edges may occur. It is the quotient of the red path under \(\sigma\), a connected graph with first Betti number \(m/2\). For any local \(A,B\) producing a sphere, \(Q_\sigma\) has a mod-two cycle-space basis of total length at most $4(m-1)$ in its original edge metric. Consequently at least $m/4$ independent cycles have length at most 16.

Indeed map the coloured dual graph to \(Q_\sigma\), sending both sites and both layers of a quartet to its vertex. All faces other than the new-black to old-white colour-1 faces stay inside quartets. Faces corresponding to the two directions of a \(V\)-swap traverse its edge oppositely. The same rule applies to loops at a single quartet; the two fixed endpoints collapse. After deleting these traversals the remaining graph in each quartet is connected: the old 023 rows connect its four sites using \(A,R\), and each new 023 component reaches them by an old-black to new-white colour-1 face. The dual graph therefore surjects on graph fundamental groups. Upon attaching its two-colour disks the actual truncated group is trivial, hence the disk boundaries map to a spanning set of the target cycle space. Only the 01 and 12 disks can contribute: the 13 circuits on a two-step blue return follow a single $V$-orbit, so each projected 13 path is a backtrack or is constant. For each of the two contributing families, each internal gap is traversed twice in total, once on each colour-1 face from that gap. This gives the total bound $4(m-1)$. Choosing independent cycles from the decompositions of the projected closed walks proves the basis claim. Since its rank is $m/2$, fewer than $m/4$ basis cycles can have length greater than 16. The argument gives a necessary condition on the underlying pairing even when all local phases can vary, and the finite coverage supplies no asymptotic count of pairings satisfying the full group test.
