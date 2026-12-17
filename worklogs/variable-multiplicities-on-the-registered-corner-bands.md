# A native signed return for every circuit in a disjoint corner diagram

Let \(a\) rotate the old sides at each site, let \(b\) be its physical comparison, and let \(p\) pair different sites while reversing their cyclic order. Choose opposite letters at paired sites. The ordinary \((a,b)\)-map is planar on each component. Suppose for simplicity that \(b\) pairs all old sides. Put
\[
                   F=ba,\qquad q=a^{-1}p.
\]
Use one disk per cycle of \(F\), with the intervening corners in their cyclic order, and one untwisted rectangular band per transposition of \(q\), joining the named corners. The resulting orientable ribbon may have positive genus. The equality \(Fq=bp\) identifies its boundary circuits with the primary signed returns.

Take any collection of disjoint closed curves in this ribbon in normal form. In each band the curves run along its length. In each disk they comprise noncrossing arcs between band ends. Let \(L\) be the total number of band traversals, with multiplicity. There is a native reversing registration of size \(O(|a|+L)\), where \(|a|\) denotes the number of original sides. Its new signed presentation contains the old \(bp\) returns and exactly the words along the specified closed curves. The word along an oriented curve records the letter at the start of every crossed band. This works with arbitrary multiplicities on individual bands. The maximum multiplicity does not multiply the size of the rest of the table.

For the construction, at each old side \(i\) insert \(t_e\) extra slots between \(i\) and \(ai\), where \(e=\{i,qi\}\) and \(t_e\) is its number of traversals. Order these slots \((i,1),\ldots,(i,t_e)\). Denote the enlarged site rotation by \(K\). Set \(P(i)=pi\) on old slots and
\[
                   P(i,s)=(qi,t_e+1-s).
\]
The positively ordered interval from \(i\) to \(ai\) maps in reverse to the interval from \(p ai=qi\) to \(pi=a qi\). Thus \(P^2=1\) and \(PKP=K^{-1}\), including at zero-width intervals and the old-slot boundaries. The matched sites keep equal total valence and one common letter pair.

Set \(E=b\) on old slots. On the extra slots let \(E\) be the disk-arc pairing of the specified curves. Traversing a face after the gap at \(i\) takes the side \(ai\) and then the edge \(bai=Fi\). Thus the actual physical disk contains the extra slots in the prescribed order. The ribbon attached to two oriented disks has opposite positive orders across its band, as used in the definition of \(P\). All new physical comparisons lie in the old faces without crossings. The ordinary components are preserved, since all their old edges remain. The native registration has the same component graph and the same component tree choices as before. The signed returns of \(EP\) restrict to the old rows on old slots and the curve words on new slots. Reading the other side of a circuit contributes only the inverse word with a changed starting point. There are exactly \(|a|+2L\) slots. If a marked recovery of the old table is needed, mark old slots and read the restricted \(p,b\) and the first return of \(K\) to them. Forgetting these binary marks costs at most exponential in the new degree. [Signed group presentation](reversing-cycle-registrations-and-the-remaining-signed-words.md) · [Two uniform layers](two-interleaved-return-families-on-one-planar-map.md)

For example, take any subset \(H\) of the bands, with the cyclic orders induced at incident disks, and choose the boundary of its ribbon neighborhood. Every band in \(H\) is traversed twice, so \(L=2|E(H)|\). In each component of ribbon genus zero the boundary words normally generate the image of \(\pi_1(H)\). This follows by filling its boundary disks, which gives the sphere. In particular the native rows on a planar \(H\) impose precisely the existence of a face potential on each of its components. The statement keeps the full group words. On a component of genus \(h>0\), the quotient of its graph group by the boundary words is the closed surface group of genus \(h\), so this operation tests only the indicated boundary words there.

In the [shifted two-rim family](a-bounded-face-potential-quotient-on-factorially-many-shifted-rims.md), write the upper and lower physical sites as \(T_i,B_i\), each with slots \(0,1,2\). The rotation \(F\) follows a square as
\[
 (T_i,1)\longrightarrow(T_{Ri},0)\longrightarrow(B_{Ri},1)
       \longrightarrow(B_i,0)\longrightarrow(T_i,1).
\]
At the upper rim \(F(T_i,2)=(T_{R^{-1}i},2)\), and at the lower rim \(F(B_i,2)=(B_{Ri},2)\). The old comparison is \(p(T_{s,t})=B_{\sigma s,\phi_s-t}\), and the band pairing is \(q(T_{s,t})=B_{\sigma s,\phi_s-t-1}\), with second coordinates modulo three. Consequently these disk and band orders need no drawing or sign convention supplied by a diagram. The full stock transfers to a superexponential sphere bound if a factorial substock admits disjoint finite-group fillings of total normal length \(o(k\log k)\). The [finite-group transfer](sphere-growth-from-triangulations-with-finite-fundamental-group.md) is uniform in the group order. The face-potential presentation by itself allows arbitrary intersections and does not provide these fillings.

There is also an integral test before choosing the curves. Let \(W\) be the compact orientable three-dimensional truncation of the old gluing. The corner ribbon is its vertex-link cellulation with its open face disks removed; its signs give precisely the boundary inclusion into the old group after the component tree is contracted. Attach two-handles along the disjoint chosen curves. If the resulting group is finite, the remaining boundary components are spheres by the half-lives-half-dies formula. Capping them produces a closed orientable manifold \(M\) with the same finite group. In the decomposition between \(W\) and the attached part, Mayer–Vietoris gives
\[
   0=H_2(M;\mathbb Z)\longrightarrow H_1(\partial W;\mathbb Z)
   \longrightarrow H_1(W;\mathbb Z)\oplus H_1(\overline{M\setminus W};\mathbb Z)
   \longrightarrow H_1(M;\mathbb Z).
\]
The first map into the direct sum is injective and has free abelian image. Thus the torsion subgroup of \(H_1(W;\mathbb Z)\) injects into \(H_1(M;\mathbb Z)\). In particular a literal sphere filling requires the old homology to be torsion-free. If an odd-primary torsion subgroup is noncyclic, no finite target is possible: a finite group acting freely on a three-sphere has cyclic odd Sylow subgroups, and its odd-primary abelian quotients are therefore cyclic. [Hambleton, *Topological Spherical Space Forms*](https://ms.mcmaster.ca/ian/papers/space_forms2.pdf)

The [variable-width checker](verify_variable_corner_band_multiplicities.py) verifies the reversing law, ordinary Euler equality and exact signed returns on 112 registrations with widths up to seven.
