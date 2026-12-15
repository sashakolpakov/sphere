# Sphere-producing leaf permutations on an arbitrary connected plane map

Fix a connected directed bipartite plane map with rotations \(R,V^{-1}\) on a set of \(p\) edges. Use this same map on both shores. Pin the colour-2 matching to the identity and take the four matchings in order to be
\[
                       (R,\ TV,\ 1,\ T),\qquad TV=VT .
\]
These conditions leave both prescribed maps intact. When \(\langle R,V\rangle=S_p\), \(p\ge3\), every different \(T\) gives a different named, shore-designated triangulation. The formulas below count permutations even without this rigidity assumption. [Two-shore transport coordinates](two-planar-shore-maps-for-the-sphere-count.md)

## Exact count for permutations of the leaves

Let \(Y=\mathrm{Fix}(V)\). These are the sites whose \(V^{-1}\)-vertex has valence one. Restrict \(T\) to permutations of \(Y\), acting identically elsewhere. Each leaf occurs in a unique face of the original plane map. Let \(\ell_F\) count the leaves in face \(F\). Then the number of \(T\)'s producing \(S^3\) is exactly
\[
                         \prod_F {\rm Cat}_{\ell_F},
             \qquad {\rm Cat}_k=\frac{1}{k+1}\binom{2k}{k}.
\]
Here each successful permutation specifies a different bijection between valence-one vertices. There are no cyclic phase choices at those vertices. Summing \(\ell_F\) gives \(|Y|\), so the count is at most \(4^{|Y|}\). If all leaves lie in one face, it attains \({\rm Cat}_{|Y|}\).

**Sphere criterion.** With colours \(0,1,2\) the associated surface is the bipartite map with rotations \(R,(TV)^{-1}\), viewed up to subdivision. It is connected. On each original nontrivial \(V\)-cycle, \(TV\) agrees with \(V\), and on \(Y\), \(V\) is the identity. Hence every old \(R,V\)-orbit is contained in an \(R,TV\)-orbit. The \(0,1,2\) surface is a vertex link of the four-colour space. Therefore it must be a sphere in a sphere triangulation.

Conversely, collapse the colour-2 matching in the dual polygon complex. Its 1-skeleton now has the arrows of \(R,TV,T\). The \(0,1,2\) surface uses the \(R,TV\) arrows and the relators of their three colour pairs. At every site of \(Y\), the colours 1 and 3 reach the same white chamber, so their two-edge polygon identifies the \(T\)-arrow with the \(TV\)-arrow up to homotopy. Off \(Y\), colour 3 agrees with colour 2 and its arrow is killed by the corresponding two-edge polygon. Thus the fundamental group of the \(0,1,2\) surface surjects onto the full filled group. If the surface is planar, that group is trivial and the resulting triangulation is \(S^3\). [Dual polygons and the exact sphere criterion](a-single-imprimitive-target-for-sphere-triangulations.md#counting-on-one-block-with-six-words)

**Counting the planar choices.** Replacing each \(T\)-cycle on \(Y\) by separate singleton vertices splits its star into leaves, leaving the rotation at every \(R\)-vertex fixed. A planar candidate thereby recovers the given map, including its oriented facial orders. In the converse direction, remove the tips of the original leaves and keep the attachment positions at their original \(R\)-corners. The remaining graph is connected. If it has no edges it is a single \(R\)-vertex with all leaf positions in its cyclic order. The complement of a small regular neighbourhood consists of disks. In each such disk the positions belonging to one new star must be connected to a single vertex, disjointly from the other stars. This is possible exactly for a noncrossing partition of the boundary positions. Each block has one forced cyclic order, read with the map orientation. Stars in different faces cannot be joined across the retained map. This gives the product formula, including empty faces and repeated occurrences of an old vertex on a face boundary.

## A local test when the transport also moves larger stars

For general \(T\in C(V)\), consider one orbit of \(r\) valence-\(j\) vertices of \(V\) under the induced action of \(T\). Number the sites in each of these \(V\)-cycles cyclically in the \(V\) direction. After \(r\) steps of \(T\), a site returns to its starting star with some shift \(s\pmod j\). The \(1,2,3\) surface on these \(rj\) sites is connected, and its Euler characteristic is
\[
                   \gcd(j,s)+\gcd(j,s+r)-r(j-1).
\]
Indeed its three pair returns have the cycle counts of \(T,TV,V\). These are \(\gcd(j,s),\gcd(j,s+r),r\), respectively. The underlying triangulated surface has \(2rj\) triangles and \(3rj\) edges. It is orientable from the two shores. Thus this link is a sphere exactly in the following cases.

* For \(j=1\), any \(r\) works.
* For \(j\ge2\) and \(r=1\), either \(s=0\) or \(s=-1\pmod j\). If neither shift is \(0\pmod j\) in the two gcd terms, both are proper divisors and their sum is at most \(j\).
* For \(j=2\) and \(r=2\), both shifts around the pair sum to \(0\pmod2\). Either individual alignment can be used if the other is its inverse.

For \(j\ge2\) the equality \(\chi=2\) gives \(r(j-1)\le2j-2\), hence \(r\le2\). Equality at \(r=2\) forces both gcds to equal \(j\), which also forces \(j\mid 2\). These are necessary restrictions on every successful global transport in the pinned, commuting family.

## Exact commuting count when \(R\) is a single cycle

Suppose \(R\) is a \(p\)-cycle. Then planarity of the original map means \(V\) is the permutation of a noncrossing partition in the cyclic order of \(R\), with each cycle written in the induced order. Let \(m_2\) count its two-element blocks. Allow \(T\) to range over the entire centralizer \(C(V)\). The number of successful \(T\)'s is
\[
                     2^{m_2}\prod_F{\rm Cat}_{\ell_F}.
\]
Only \(\prod_F{\rm Cat}_{\ell_F}\) different vertex bijections occur. The factor \(2^{m_2}\) comes from rotations at stars fixed as sets.

The common-cycle sphere criterion requires exactly that both \(T\) and \(TV\) be noncrossing in the cyclic order of \(R\). It follows by considering the two three-colour surfaces with pairs of rotations \(R,T^{-1}\) and \(R,(TV)^{-1}\). If both are planar, their intersection in the collapsed dual complex is the disk for the single \(R\)-cycle, and their union is simply connected and contains its 1-skeleton. [Common-cycle proof](two-planar-permutation-maps-and-the-remaining-sphere-relators.md#the-common-disk)

The local test has already fixed every \(V\)-star of valence at least three as a set. There \(T=1\) is necessary because \(V^{-1}\) would reverse the cyclic order on a block of at least three sites. Two noncrossing two-element \(V\)-blocks cannot be interchanged. Such an interchange would give, for \(T\) and \(TV\), the other two perfect matchings of their four endpoints. One of the three possible matchings crosses in any given circular order, and the \(V\)-matching does not. On each fixed two-element block either \(T\) or \(TV\) contains its transposition. These choices are independent. The remaining \(T\)-cycles lie on \(Y\) and must be noncrossing with each other and with every nontrivial block of \(V\), since \(T\) and \(TV\) coincide on \(Y\). They are precisely the choices of the face product above. Every listed choice therefore gives a sphere.

The verifier compared all 585 leaf transports on all 364 labelled connected plane permutation pairs through four sites with independent Regina 7.4 sphere recognition. It also checked the full-cycle commuting formula on all 625 noncrossing permutations through seven sites against the common-cycle sphere criterion. [Leaf and commuting checks](verify_leaf_star_transports.py)
