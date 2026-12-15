# All simultaneous transports through complementary red forests

Let the old red rotation \(R\) be a matching and \(V\) its blue partner on \(p\) sites, with black incidence tree. Choose any submatching \(A\) of \(R\). In the [two-block sphere construction](two-return-stars-in-one-imprimitive-parent-suffice.md), use arbitrary \(B\) on the other block. This includes products of any number of interacting crossings, arbitrary supports and cycles of every length. It includes the [three independent choices for one crossing](three-independent-site-choices-for-a-crossing-sphere.md).

Put \(D_1=AV, D_2=RAV\). Write \(o(X,Y)\) for the number of joint orbits, \(c(X)\) for the number of cycles, and
\[
 k_i=o(B,D_i),\quad h=o(B,V),\qquad
 2g_i=2k_i-c(B)-c(D_i)-c(BD_i)+p.
\]
Then the exact sphere criterion is
\[
                    g_1=g_2=0,\qquad h+1=k_1+k_2.                 \tag{1}
\]
Whenever both genera vanish the fundamental group of the vertex-truncated triangulation is free of rank \(h+1-k_1-k_2\). The number of **unmarked sphere triangulations throughout this sector**, even varying all four permutations at fixed \(p\), is at most \(K^p\) for an absolute \(K\).

## The two planar maps

Contract each \(V\)-cycle to a cell. Each transposition of \(R\) joins two distinct such cells. They give a tree \(L\), since contracting each degree-two red vertex and dropping red leaves in the original bipartite tree leaves a connected graph with one fewer edge than vertex. Split its edges into the forest of \(A\) and that of \(RA\). Their components are respectively the vertices \(P\) and \(Q\) of a new bipartite tree \(T\), with one edge per cell \(J\) joining the two components containing \(J\). This graph is connected since every edge of \(L\) has its two ends together in one of the forests. The forest edge counts give \(v(T)=e(T)+1\). Each cycle of \(D_1\) is the set of sites in one \(P\)-component, because multiplication of \(V\) by the transpositions of a forest joins cycles at every step. The same holds for \(D_2\) and \(Q\).

Build the bipartite ribbon map \(\mathcal H\) with site edges and vertex rotations \(V,B\). A ribbon map records the cyclic order of edges at each vertex. Its \(h\) connected components can be found by connecting the cells of each \(B\)-cycle. In the first copy add each red edge from \(A\) between the corresponding cells. For the transposition \((i,j)\), insert its ends in the corners immediately before the site edges \(i,j\) at their cell ends. Contracting the inserted forest gives the bipartite map with rotations \(D_1,B\), since this surgery swaps the successors leading into \(i,j\). Its \(k_1\) components have total genus \(g_1\), by Euler's formula. The second copy, using the remaining transpositions, gives \(D_2,B\) with total genus \(g_2\).

The two maps have the same genera as actual vertex links of the doubled triangulation. Indeed the 013 or 123 table normalized at colour 3 has rows \((U,B^{-1}),V',1\), where \(U=RA\) or \(A\) and \(V'\) alternates the layers with return \(V\). The component count is \(o(U,V,B)=o(UV,B)\), since the \(U\)-forest joins the \(V\)-cycles into exactly the cycles of \(UV\). Its Euler sum is \(c(U)+c(B)+c(V)+c(BUV)-2p=c(B)+c(UV)+c(BUV)-p\). Here the forest identity is \(c(U)+c(V)-p=c(UV)\). Hence every sphere satisfies the two genus conditions. [Link calculation](crossing-sphere-transport-on-the-second-block.md#the-active-block-changes-the-noncrossing-order)

## The remaining fundamental group

All old letters die in the four-family presentation because \(A\) and \(AR^{-1}\) have disjoint supports. On new letters, the remaining relators are the positive cycle words of \(B,BD_1,BD_2\). [Three-family reduction](three-independent-site-choices-for-a-crossing-sphere.md)

For either \(D=D_i\), form a polygon for each \(B\)-cycle and one for each \(BD\)-cycle. Read the latter in the opposite orientation and glue the sides with the same site names. The oriented edge \(y_s\) runs from the \(D\)-cycle containing \(B^{-1}s\) to the one containing \(s\): the two polygon successors at the head of \(y_t\) identify the tails of \(y_{Bt}\) and \(y_{BDt}\). This gives closed surfaces with \(c(D)\) vertices, \(p\) edges, \(c(B)+c(BD)\) faces, and \(o(B,D)\) components. At \(g_i=0\) all components are spheres. In a sphere with those edge arrows, the face relators exactly express that each edge is the difference of potentials at its endpoints. More precisely choose one potential equal to 1 per component, and express \(y_s=x_{D(B^{-1}s)}^{-1}x_{D(s)}\), where the subscript denotes the containing cycle. Conversely a path from the chosen root vertex defines the potential at its target, independently of the path by simple connectivity. This gives inverse Tietze transformations, including for loops and singleton polygons.

Use \(x_P\) as potentials for the first family and \(z_Q\) for the second. Equate their two expressions for every \(y_s\). For a cell \(J\), the quantity \(x_{P(J)}z_{Q(J)}^{-1}\) must then be constant on each \(\mathcal H\)-component. Introduce a generator \(w_H\) for that constant. All relators now have the form
\[
                    x_{P(J)}z_{Q(J)}^{-1}=w_{H(J)}
\]
together with the choice of one potential equal to 1 in each component of each enlarged map. These equations are indexed by edges of the tree \(T\).

Root \(T\) and visit its vertices in any parent-before-child order. Set the root potential equal to 1. With unnormalized potentials the edge equations then express every other potential uniquely as a word in the \(h\) letters \(w_H\). For each of the \(k_1+k_2-1\) enlarged-map components other than the one containing the root, choose its first visited vertex to have potential 1. Its incoming tree edge has a previously unseen label \(H\): every occurrence of that label is incident to the very same pair of enlarged-map components, so an earlier occurrence would have visited the component. The new equation determines this \(w_H\) from earlier labels because it occurs exactly once along the path to that vertex. These are successive free eliminations. The remaining group is free of the claimed rank. The [truncated sphere criterion](positive-cycle-presentations-on-tree-shore-maps.md) now proves (1).

## Counting the matched maps when (1) holds

Make a bipartite graph with the enlarged-map components as vertices and one edge per common \(\mathcal H\)-component joining its containing components. It is connected, being an image of \(T\). At rank zero it is a tree. Each vertex of this tree carries a **connected planar map** with two kinds of edges, the site edges and its own added forest edges. Deleting the latter recovers the individual \(\mathcal H\)-components attached to it. Over all vertices there are \(2p+|R|\le 5p/2\) edges in these planar maps, where \(|R|\) counts transpositions. Each tree edge identifies two readings of one connected common ribbon map. If it has \(m\) site edges this isomorphism has at most \(2m\) choices: the image of a single directed edge determines an orientation-preserving isomorphism. Each component has at least one edge and the sum of these \(m\)'s is \(p\), so all such choices together cost at most \(2^{O(p)}\).

For an explicit decoding order, root the component tree. Root each of its decorated planar maps and order the common components at that vertex by their first appearance in a traversal of the map. Designate one of them as its parent incidence at each nonroot vertex. The remaining slots give the child order. Thus an ordered tree with its planar maps, parent slots and the chosen isomorphisms reconstructs the two enlargements on one common site set. Forgetting the added edges recovers \(V,B\), and the marked attachment corners recover precisely the two sets of transpositions composing \(R,A\). No factorial assignment of unnamed child slots is required. Rooted ordered trees and rooted planar maps of arbitrary genus-zero degree sequence each have at most exponentially many shapes in total edge size. For the latter bound one can mark a plane spanning tree, record the ordered extra half-edges in its corners by unary separators, and recover their pairing as a noncrossing matching in the complementary disk. The edge types, the size composition across vertices, and all parent-slot choices cost \(2^{O(p)}\). This proves the bound.

In particular sphere-producing choices of several crossings in this model can interact, but all the information they retain is encoded by two planar maps per common-component identification, with a tree recording those identifications. Obtaining unbounded logarithmic growth per tetrahedron in the two-block model requires enlarging the class of old actions \((R,A)\).

The [verifier](verify_two_projected_forests.py) enumerates matching \(R\) in standard black face order, all submatchings \(A\), and all \(B\). It compares (1) with native sphere recognition and checks the simplified native group at every planar pair. At six sites all 137,520 tables were tested. The two maps were planar on 29,700 tables, the predicted free rank was positive on 2,634 of these, and the other 27,066 were spheres.
