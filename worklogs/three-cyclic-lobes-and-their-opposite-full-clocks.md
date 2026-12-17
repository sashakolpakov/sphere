# Three cyclic lobes and their opposite full clocks

Let \(B=1\), and let \(A,C\) preserve each of \(t\) blocks of size \(m>1\), acting jointly transitively there. Suppose colour 0 moves through the blocks in one cyclic order, with arbitrary sheet transport on every transition. Planarity of the four three-colour residues forces **\(t\le3\)**.

Indeed every interblock permutation \(0^{-1}B,0^{-1}A,0^{-1}C\) has at most \(m\) cycles. Euler's formula for each of the three residues containing 0 bounds the sum over blocks of the transposition lengths of \(A_i\), \(C_i\), and \(A_i^{-1}C_i\), respectively, by \(2m-2\) for each of the three sums. A connected planar \(ABC\) residue in a single block contributes exactly \(2(m-1)\) to their aggregate. At equality \(t=3\), all three interblock returns consist entirely of 3-cycles and their three pair residues are connected. Deduce this from equality in each Euler bound. In particular names can be chosen so that 0 advances one block without changing the site.

Suppose \(P=A_0\) and \(Q=C_1\) are full numerical clocks. Write \(U=A_1,V=C_0\). The 3-cycle returns force
\[
     (A_0,A_1,A_2)=(P,U,(PU)^{-1}),\qquad
     (C_0,C_1,C_2)=(V,Q,(VQ)^{-1}).
\]
Here the starting positions on a return are read right to left. Set \(a=|U|\), \(b=|V|\) in transposition length. The just-proved equalities imply \(|PU|=m-1-a\) and \(|VQ|=m-1-b\). The first two lobe Euler equations also put \(V\) on a geodesic to \(P\) and \(U\) on a geodesic to \(Q\). Thus \(U,V\) are noncrossing in both numerical orders, with the appropriate block orientations.

The incidence graph of the \(U,V\) cycles, one edge per site, must be a **forest** on every sphere. More precisely, setting \(r=o(U,V)\), the binary first Betti number of the native group is at least \(r-m+a+b\). To prove this, collapse the 0 edges and the \(U,V\) edges of the six-word complex. The surviving sites are the \(r\) orbits. Every 3-step \(0A\) return eliminates its own separate \(A_2\) arrow in terms of one \(P\) arrow, and the \(0C\) returns similarly eliminate \(C_2\) in terms of \(Q\). The only words now involving both \(P,Q\) are the mixed returns of the third lobe. Without these, the \(P\) complex and the \(Q\) complex are both connected and meet at exactly \(r\) vertices, giving a quotient \(F_{r-1}\). The third lobe has exactly \(m-a-b\) mixed faces by its planar Euler equation. One is redundant in its connected sphere after keeping the pure faces. Hence at most \(m-a-b-1\) binary equations cut down the new quotient. Finally \(r-m+a+b\) is exactly the cycle rank of the stated incidence graph.

More explicitly, collapse the two separate complexes to two points after replacing each of their \(r\) common vertices by a connecting segment. Call the segments \(z_j\), indexed by \(U,V\) orbit. In a mixed third-lobe face record the segment at every change between the \(P\)-only and \(Q\)-only transport. These are just the edge names along that face of the \((A_2,C_2)\) bipartite rotation map, read with alternating signs and replacing each site by its \(U,V\) orbit. In particular any binary choice of heights on the \(r\) segments summing to zero along each such face gives a character, modulo the common constant. This quotient retains the coupling missed when the two full clocks are placed in only two lobes. [Two-lobe theorem](opposite-full-clocks-on-two-crossed-lobes.md)

## Compression to a sphere on one third of the sheets

Every sphere in this two-full-clock three-lobe family yields an actual four-vertex coloured sphere table on \(m\) sheets. For each compressed table there are at most \(4^m\) possible labelled algebraic extensions, with the layer roles fixed. This includes all choices of the numerical orders and of the two local perturbations.

Set
\[
                T=U^{-1}V^{-1},\qquad X=(PU)^{-1},\qquad Y=(VQ)^{-1}.
\]
The \(U,V\) incidence is a forest. In each of its components the ribbon graph with the \(U\)-rotation and the inverse \(V\)-rotation is again a tree and therefore has one face. Thus each \(T\)-cycle is precisely a whole \(U,V\) orbit; its order may differ from either numerical order. In particular \(c(T)=r=m-a-b\).

In the new table \((1,T,X,Y)\), the \(X,Y\) pair is the actual connected planar third lobe. The \(T,X\) pair is transitive since every \(T\)-invariant set is \(U\)-invariant and \(\langle U,X\rangle\) contains the full cycle \(P\). Likewise \(T,Y\) is transitive using \(V,Q\). The numerical identities
\[
     T^{-1}X=VP^{-1},\qquad T^{-1}Y=VUQ^{-1}V^{-1}
\]
give \(c(T^{-1}X)=b+1\) and \(c(T^{-1}Y)=a+1\) by the planar zeroth and first lobes. As \(c(X)=a+1,c(Y)=b+1\), each pair has total cycle count \(m+2\) and is planar.

Here the group comparison is exact. For any table with three planar reference-containing pairs, make the following triangle complex. Take one vertex for each component of a pair, one edge for each pure row cycle joining the two relevant component vertices, and one triangle for every sheet, attached around its three cycle edges. Its fundamental group is the native group. Indeed cover the six-word complex by the three pair subcomplexes. Each pair component is simply connected, as are the pairwise overlaps, which are pure cycle disks. The triple overlaps are the individual sites. Replacing each component by a point and its overlaps by incidence intervals and triangles preserves the fundamental group by the van Kampen groupoid presentation. Equivalently, choose paths inside each pair component from its basepoint to every overlap; the loop words comparing these paths give exactly the cycle edges and the indicated triangle relations.

Use reference \(B\) before compression. There is one vertex for each of the connected \(0A,0C\) pairs, and three more for the three \(AC\) lobes. Orient the 0-cycle edges, one per address, from the \(0A\) vertex to the \(0C\) vertex. Write these as \(z_i\). Orient the \(A\)- and \(C\)-cycle edges from their lobe vertex to the corresponding other vertex. Every site equation is \(a_{[i]_A}z_i=c_{[i]_C}\). Use the single \(P\) edge in lobe zero and the single \(Q\) edge in lobe one as tree edges. The lobe-zero equations eliminate its \(C\) edges, identifying \(z_i\) on each \(V\)-cycle. The lobe-one equations eliminate its \(A\) edges, identifying \(z_i\) on each \(U\)-cycle. What remains is exactly the three-vertex triangle complex of \((1,T,X,Y)\): the \(z\) edges are its \(T\)-cycles, the lobe-two \(A,C\) edges are its \(X,Y\)-cycles, and the remaining relation at each site is \(x_{[i]_X}z_{[i]_T}=y_{[i]_Y}\). A tree on the remaining three vertices may be collapsed identically in both presentations.

The new table is transitive and its native group is trivial. The six-word sphere criterion gives a sphere. Its fourth residue also has Euler characteristic two since \(c(X^{-1}Y)=r\) and the other two mixed counts are \(a+1,b+1\). All its components being spherical, this residue is connected, so the coloured sphere has exactly four vertices. [Sphere criterion](a-single-imprimitive-target-for-sphere-triangulations.md#counting-on-one-block-with-six-words)

Finally \(|T|=a+b\), so \(T=U^{-1}V^{-1}\) is an additive transposition factorization. The number of possible ordered factors for prescribed \(T\) is the product of the Catalan numbers of its cycle sizes, at most \(4^m\). For each choice \(P=X^{-1}U^{-1}\), \(Q=V^{-1}Y^{-1}\) restore all three blocks. The same upper bound holds modulo simultaneous relabelling since each extension of an isomorphism class can be labelled using any fixed representative of the compressed table. The [nested three-bank analysis](a-bounded-defect-braid-in-three-nested-clock-banks.md) gives a stronger bound for that particular subfamily.

With \(Q\) fixed numerically, the independent checker constructs both actual tetrahedral gluings for every degree through \(m=4\) satisfying the factor-length conditions, the local sphere-map conditions and the forest test. It compares integral homology and full sphere recognition on all 357 instances; 339 of them are spheres. This includes 18 nonspheres at degree four. [Recognition verifier](verify_three_lobe_sphere_compression.py)
