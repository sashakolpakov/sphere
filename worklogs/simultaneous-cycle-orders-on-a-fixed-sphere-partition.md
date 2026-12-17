# Simultaneous changes of arbitrarily many cycles on fixed supports

Fix two permutations \(A,C\) on \(n\) sheets. Choose \(k\ge1\) disjoint nonempty sets \(D_i\), with union \(D\) of size \(h\). Freeze \(B\) outside \(D\) and require precisely one \(B\)-cycle on each \(D_i\). Assume one choice gives a connected sphere. Write \(B_0\) for the exterior row fixing \(D\). On \(D\) take the inverse first returns of \(A^{-1}B_0,C^{-1}B_0\), denoted by \(\alpha,\gamma\).

**Exact simultaneous test.** For any allowed product of cycles \(\rho\) on \(D\), completing \(B=B_0\rho\) gives a sphere if and only if both permutation maps \((\alpha,\rho),(\gamma,\rho)\) are planar on every component. The tests use only the exposed sheets.

**Fixed-partition bound.** For any fixed retained pair and fixed partition of all third-row sheets into cycles, the number of inequivalent spherical completions is at most
\[
                  \exp\!\big(O(n\log\log(4+n))\big).
\]
All cyclic orders can change simultaneously. For \(k\) variable parts in a connected exterior the sharper bound is \(\exp(O(h+k\log(2+k)))\). These are per fixed datum. The partition of the moving row must still be chosen in the full symmetric sum.

## Boundary faces

In the \(A,B_0\) pair map write \(v\) for the number of components meeting \(D\), and \(l=c(\alpha)\) for the number of faces meeting \(D\). This exterior map is planar by splitting the marked vertices of a witness into individual leaves. After completing the cycles let \(v'\) be the number of affected components. It depends only on the supports. Write \(o\) for the number of orbits of \(\langle\alpha,\rho\rangle\), also independent of the orders. Identifying each occupied face node with its old component node in the boundary incidence map merges its \(o\) components down to \(v'\), so \(o-v'\le l-v\).

The changes in vertex and mixed-face counts are \(k-h\) and \(c(\alpha^{-1}\rho)-l\), respectively. The second identity uses first return after right multiplication on \(D\), which leaves the unoccupied mixed cycles intact. Planarity asks for
\[
             c(\alpha^{-1}\rho)=h-k+l+2(v'-v).
\]
Euler's inequality for the boundary map gives \(c(\alpha^{-1}\rho)\le h+2o-l-k\). A witness therefore forces \(l-v=o-v'\) and forces its boundary map planar. Now all order-independent terms are fixed, so a new order satisfies the completed-chart Euler equality exactly when its boundary map is planar. Also \(0\le l-v=o-v'\le k-1\). The same applies at \(C\). The \(A,C\) map and the [triangle presentation](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md) stay fixed.

## The boundary centralizer

Make the bipartite graph on cycles of \(\alpha,\gamma\) with one edge for each sheet of \(D\). Its component count \(b\) is the number of orbits of the boundary pair. In the exterior triangle complex \(K_0\) the \(h\) marked singleton \(B_0\)-edges form a subgraph \(L\) with their endpoints. Its vertex classes are the occupied \(AB_0,CB_0\) components. Identifying each occupied face with its component gives \(b-\kappa(L)\le 2(k-1)\).

The image \(Y\) of \(L\) after the \(k\) prescribed identifications is a graph with \(k\) edges. The full triangle complex is the pushout \(K_0\cup_L Y\). Every component of \(K_0\) meets \(L\) by transitivity. As \(L\) is a subcomplex, use the mapping cylinder to compute the pushout's group. Killing all vertex-space groups gives the free group of the connected incidence graph of the components of \(K_0,L,Y\), with one edge per component of \(L\). Thus spherehood implies
\[
          \kappa(L)=\kappa(K_0)+\kappa(Y)-1,\qquad
          r:= b-\kappa(K_0)\le 3(k-1).                              \tag{1}
\]
Every boundary orbit lies in a unique exterior component.

## Counting coupled choices

Distinguish the \(k\) parts for an upper bound. Put \(P=\prod_i S_{D_i}\), \(Z=C_P(\alpha,\gamma)\), and \(H=\operatorname{Aut}(A,B_0,C;D_1,\ldots,D_k)\). Restriction embeds \(H\) into \(Z\), since every exterior component meets \(D\). Fix numerical cycles \(\rho_*\) on the parts, and let \(m\) count the \(P\)-conjugates of \((\alpha,\gamma)\) whose two maps with \(\rho_*\) are planar. The number of good named orders is \(m|Z|/\prod_i |D_i|\). Each choice of the orders has precisely \(\prod_i |D_i|\) conjugators to \(\rho_*\) in \(P\). Dividing by \(|H|\) gives the exact number of part-distinguished classes if all completed triples have trivial centralizer. In general an extra factor \(n\) gives an upper bound by transitivity.

We have \(m\le \exp(O(h+k\log(2+k)))\). To bound one of the two conjugated rows, list the rooted connected bipartite plane maps of all its components with \(\rho_*\), of total size \(h\). This costs \(O(h)\) bits by rooted plane map enumeration and size compositions. Name their \(k\) vertices on the \(\rho_*\) side in at most \(k!\) ways. Give each such vertex one starting dart to align its prescribed rotation, at cost \(\prod_i |D_i|\le2^h\). This recovers the entire named row. Do this for both rows. With a connected exterior, (1) gives \(b\le3k-2\). A boundary automorphism chooses a permutation of its \(b\) transitive orbits and a root image in each, giving \(|Z|\le b!2^h\). This proves the connected-exterior bound even for named completions.

In general group the \(b\) boundary orbits by exterior component. Let \(Z'\le Z\) preserve this grouping without naming the components. Its index is at most \(b^{2r}\), since any grouping with \(b-r\) classes is obtained by \(r\) pair merges. Its logarithm is \(O(h+k\log(2+k))\), using \(r=O(k)\), \(b\le h\), and \(\log b\le\log(2+k)+b/k\). Use the part number as a colour on each boundary sheet. As in the [one-cycle index](exact-symmetry-index-for-one-variable-sphere-cycle.md#the-only-factorial-factor), the index \([Z':H]\) is a multinomial \(M\) times internal automorphism ratios. Here \(M\) permutes the different exterior types within each identical coloured boundary type, respecting repetitions. A component with \(b_j\) boundary orbits contributes at most \(b_j!\) times the product of those orbit sizes to its internal ratio. Since \(\sum_j(b_j-1)=r\), all internal factors together have logarithm \(O(h+k\log(2+k))\).

Within each given coloured boundary type record the ordered list of exterior types. At size \(s>\lceil\log(2+n)\rceil\) a type can be named by its index among at most \(n\) types in the datum, costing \(O(s)\). At smaller \(s\), specify three permutations on \(s\) local sites and identify the coloured boundary template's sites injectively with local sites. This costs \(O(s\log(2+s))\), independent of the size of the part names, which the template already supplies. The sum of the exterior sizes is \(n\). Thus the general bound is \(\exp(O(n\log\log(4+n)+k\log(2+k)))\).

Finally freeze all cycles of length at most \(t=\lceil\log(2+n)\rceil\) by enumerating their named orders, in at most \(t^n\) ways. At most \(n/t\) large parts remain. For each choice admitting a witness, the \(k\log(2+k)\) term is now \(O(n)\). This proves the fixed-partition result. If no large parts remain the direct count suffices.

For a transitive retained pair the exterior remains connected under every freezing. If the moving parts have equal size \(d\) and occupy all \(n=kd\) sheets, there are at most
\[
   \exp\!\left(O(n)+O\!\left(n\min\{\log(2+d),\log(2+k)/d\}\right)\right)
\]
named successful orders, using the better of the direct and connected-exterior counts. Thus an equal-part superexponential example would need \(d\to\infty\) and \(d=o(\log k)\) along a subsequence of unbounded rates.

The [finite check](verify_simultaneous_sphere_cycle_orders.py) compares the two tests directly with native sphere recognition and verifies both component relations. At four sheets it exhausts 14,670 witnessed data with two or more marked parts, including 1,056 with positive boundary surplus. A separate six-sheet run covers 10,908 simultaneous order choices for two triples of sheets and involutive retained rows, with 522 nonspheres detected.
