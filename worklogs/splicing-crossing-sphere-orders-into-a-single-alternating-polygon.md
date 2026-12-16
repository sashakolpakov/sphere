# Crossing sphere orders in one alternating polygon

On \(2m\) sites \(O_i,E_i\) fix \(V:O_i\leftrightarrow E_i\) and \(R:O_i\leftrightarrow E_{ri}\) for the named full cycle \(r\). Set \(X|_O=a, X|_E=b\) and use the four native rows \(I,V,X,D=XR\). Define \(Q=br\) and \(d=ar^{-1}\); \(D\) sends \(O_i\) to \(E_{Qi}\) and \(E_i\) to \(O_{di}\). Write \(H_m\) for the number of successful named pairs \((a,b)\) on this fixed rim. The two independent noncrossing orders give \(\operatorname{Cat}_m^2\) pairs. The explicit crossing constructions below give
\[
 \limsup_m H_m^{1/m}\ge 1/z_0>16,\qquad
               16 z_0(1+5z_0^4+z_0^5)^{7/16}=1.
\]
Also \(S_{4m}\ge H_m/(96m)\): there are at most 48 choices of colours and shore and at most \(2m\) identifications of the fixed alternating polygon, where a single dart determines the map. This improves the growth rate of this particular named family. The count supplies a finite exponential rate.

## Noncrossing orders

For completeness take \(a\) noncrossing in the order of \(r\) and \(b\) noncrossing in the reverse order. In the native presentation collapse each \((I,V)\)-disk at the pair \(O_i,E_i\). The other edges become the four arrows indexed by \(a,b,Q,d\) on the \(m\) disk sites. Pure cycles of \(a,b\) bound disks from the \((I,X)\) returns and cycles of \(Q,d\) from \((V,D)\). The mixed \((X,D)\) disk at the transposition \(O_i,E_{ri}\) reads
\[
                       Q_i b_{ri}^{-1}d_{ri}a_i^{-1}.
\]
Introduce a common arrow \(h_i:i\to ri\) equal to both \(a_i d_{ri}^{-1}\) and \(Q_i b_{ri}^{-1}\). This merely splits a defining square into two triangles. The two resulting banks meet on the connected \(r\)-circle. On one bank \(a=dr\) and on the other \(Q=br\). In general the bank associated to \(u=vr\) has a connected capped orientable map with Euler characteristic \(c(u)+c(v)+1-m\); it is the native three-colour surface for the permutations \(u,v\) with their third return \(r\). Removing that single return disk and adding its subdividing triangles to the common arrows gives the bank group. Thus the bank is simply connected when \(c(u)+c(v)=m+1\). This equality holds on both banks by the noncrossing interval in transposition distance. Their union is simply connected, so the remaining \((I,D)\) and \((V,X)\) disks give the trivial group and the [full return criterion](two-planar-permutation-maps-and-the-remaining-sphere-relators.md) gives a sphere. For arbitrary orders refer to \((m+1-c(a)-c(d))/2\) and \((m+1-c(b)-c(Q))/2\) as the two bank genera.

## Splicing a crossing block

Given two successful charts on disjoint cycles of \(r_{\rm old}\), choose anchors \(i,j\), one on each, such that \(O_i,E_{r_{\rm old}i}\) lie on the same \(D\)-cycle and likewise at \(j\). It suffices at an anchor to have \(a(i)=i\) or \(b(r_{\rm old}i)=r_{\rm old}i\). Keep \(a,b\) on their separate intervals and assign \(r=r_{\rm old}(i\ j)\). The result is again a sphere on one full rim. Both bank genera add: the two separate \(d\)-cycles involved in left multiplication by \((ai\ aj)\) merge, and so do the two \(Q\)-cycles involved in right multiplication by \((i\ j)\).

Indeed the new fourth row is \(D(O_i\ O_j)(E_{r_{\rm old}i}\ E_{r_{\rm old}j})\). The first switch joins different connected sphere tables. Here is a direct check on the group. Cutting the chosen \(D\)-edge and omitting its three incident disks leaves three complementary paths across the same two terminals, from the three former disk boundaries. Any two paths are already homotopic in this cut complex: in the sphere residue on their two fixed colours and \(D\), erasing the edge merges its two incident faces, leaving a connected plane map with every face except the merged one filled. These faces are distinct because they have different colours. The edge is a nonbridge since it lies on a bicoloured circuit. Thus cutting that edge and the incident disks leaves the old group, the edge having had one common defining path. After cross-joining, contract one of the two crossing edges in a spanning tree. Each of the three new joined disks expresses the other crossing edge by the same concatenation of paths in the two old pieces. Hence the new group is the free product of the old groups. The three-colour residues involving the switched colour stay planar, since the affected components are merged pairwise and their total Euler characteristic falls by two (the two affected bicoloured cycle counts each fall by one). This first switch gives a sphere.

After the first switch the two remaining selected \(E\)-edges share the \((I,D)\) circuit, by the anchor condition, and the \((X,D)\) circuit, by the old \(R\)-pairs. They belong to different \((V,D)\) circuits: before the switch these circuits preserve each layer, and the changed \(O\)-edges only joined the old \(O\)-circuits. The second switch is consequently a [sphere-preserving two-circuit switch](one-colour-sphere-switch-action.md). This argument puts no noncrossing hypothesis on either chart being spliced.

## Markers and their exact recognition

For \(r=(0123)\), take \(a=(132)\) and any of
\[
 b=(23),\ (01)(23),\ (021),\ (031),\ (03)(12).
\]
For \(r=(01234)\), take \(a=(1423),\ b=a^{-1}\). All six charts are spheres with anchor 0. The four-site chart has bank genera one and zero; the five-site chart has bank genera one and one. To check the certificates, take the orbit partitions of \((a,b)\) and \((Q,d)\) on the indices. These correspond to the two marginals with common pair \((I,V)\); the Euler count on each component is the sum of its two cycle counts and their product's cycle count minus its index cardinality. All these characteristics are two. Form the graph of those components with one edge \(x_i\) per index. Kill a spanning tree thereof. The mixed word for each \(i\) is
\[
                         x_{ai} x_i^{-1} x_{bri} x_{ri}^{-1}.
\]
This follows by reading the two steps on the \(R\)-pair. In the listed order the tree indices and one valid succession of unit eliminations of the remaining indices are:

| Chart | Tree indices | Successively killed indices |
| --- | --- | --- |
| Four, first | 0, 1 | 3, 2 |
| Four, second | 0 | 1, 3, 2 |
| Four, third | 0 | 1, 2, 3 |
| Four, fourth | 0 | 1, 3, 2 |
| Four, fifth | 0 | 2, 1, 3 |
| Five | 0, 1 | 3, 4, 2 |

The five-site chart can be successively joined to itself, giving positive charts with both bank genera arbitrarily large.

Start with an independent noncrossing pair on a rooted \(m\)-circle. At each anchor satisfying either fixed-point condition, independently insert no marker, any one of the five four-site markers, or the five-site marker. Splicing after an anchor places the marker's nonzero indices in order around the rim, then its fixed index zero and the old successor. The other undecorated base anchors keep their original successors until their own insertion. The final positive order reveals all markers. Every original \(a\)-cycle is oriented forwards on its support, and the marker's nontrivial \(a\)-cycle is not. Its entire support consists of three or four consecutive sites, with the following site the marker's zero. Deleting the identified marker intervals and reading \(a,b\) recovers the old chart and the marker choices. Name position zero at the original root throughout.

For a uniform noncrossing order the probability of fixing a given site is \(p_m=\operatorname{Cat}_{m-1}/\operatorname{Cat}_m\ge1/4\), by deleting its singleton. Independence of the two orders gives mean anchor count \(m(2p_m-p_m^2)\ge7m/16\). At any \(z>0\), summing weights for the decorations at all anchors and applying Jensen's inequality shows
\[
             \sum_{M\ge1}H_M z^M\ge
        \sum_{m\ge1}\operatorname{Cat}_m^2 z^m(1+5z^4+z^5)^{7m/16}.
\]
For any \(z>z_0\) the right hand series diverges, giving the claimed strict growth gain. The [checker](verify_splicing_crossing_sphere_orders.py) verifies the unit eliminations and the two switch circuit signatures, also on repeatedly spliced examples.
