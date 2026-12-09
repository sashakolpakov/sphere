# A strict factorial-exponent saving for rational homology spheres

Let \(R_N\) count connected orientable closed rational homology 3-sphere triangulations with \(N\) tetrahedra. Allow arbitrary affine pairings of distinct face occurrences, including faces of one tetrahedron. For an absolute constant \(C\),
\[
                 R_N\le C^N N^{(1/3-1/990)N}.
\]
The same estimate holds for \(S^3\); replacing \(1/990\) by \(1/1000\) gives a simpler weaker constant. More generally, for every \(0\le\theta<1/3\), the number of connected closed 3-manifold triangulations satisfying \(b_1(M;\mathbb Q)\le\theta N\) is at most \(C_\theta^N N^{(1/3-\delta_\theta)N}\), where one may take \(\delta_\theta=(1/3-\theta)^2/110\). In particular \(\delta_{1/12}\ge1/2000\). Counts are unlabelled, use the original tetrahedron number, and the general low-Betti statement permits either orientability. The bound also applies with any fixed field in the Betti restriction, since rational first Betti number is no larger. These are strict improvements on the leading coefficient \(1/3\) for all closed 3-manifolds. The exponential sphere bound remains open. [All-manifold estimate](planar-link-growth.md)

The zero-Betti estimate also applies to the number of actual free subgroups giving rational homology spheres and to the unrestricted sum of \(\det(DD^{\mathsf T})\) over all actual free index-\(12N\) subgroups of the mother group. Each oriented triangulation gives at most \(12N\) such subgroups. The determinant vanishes off the rational homology spheres and is at most \(9^{N+1}\) on them. These factors are absorbed in \(C^N\). [Determinant identity and normalization](homology-projector-estimates.md)

A subsequent count of the low-rank incidence graphs improves the zero-Betti saving from $1/990$ to $1/396$. It uses the cycle packing and high-rank colour estimate proved below. [Improved bound and proof](signed-port-count.md) The subsequent cactus packing gives a saving of \(1/198\) at zero Betti number and \((1/3-\theta)^2/22\) throughout the stated lower tail. [Cactus proof](cactus-meridian-packing.md) Allowing shared dual edges gives \(1/126\) and \((1/3-\theta)^2/14\), respectively. [Current bound](shared-edge-meridian-packing.md)

## Splitting the dual graph

Choose a fixed large integer \(D\). Partition all spherical vertex links into clusters of at most \(D\) corner triangles, such that at most \(b\le C_0N/\sqrt D\) paired faces are exceptional. A face is exceptional when at least one of its three matched link sides crosses between clusters. The constant \(C_0\) is absolute. Each tetrahedron's corners are partitioned by their clusters. If a cluster \(A\) occurs \(j\) times, allocate positions for global slots \((A,1),\ldots,(A,j)\) in that tetrahedron. On a face containing \(i\) corners of \(A\), use the first \(i\) slots. Every face uses three different slots. It omits the last local position of the part of its opposite corner. Faces opposite corners in different parts omit different positions. Every nonexceptional paired face has the same set of three global slots on its two sides. [Planar separator and slot construction](planar-link-growth.md)

Let \(G\) be the dual 4-regular multigraph. Identify its four half-edges at tetrahedron \(T\) with their opposite corners. Split \(T\) into nodes for the parts of its corner partition, distributing half-edges by these opposite corners. Keep all resulting nodes and delete the \(b\) exceptional dual edges. Write \(G_0\) for this graph and \(p_0,c_0\) for its numbers of nodes and components. The map \(H_1(G_0;\mathbb Q)\to H_1(G;\mathbb Q)\) is injective because a nonzero circulation retains its edge coordinates. Set
\[
 h=\dim H_1(G;\mathbb Q)/H_1(G_0;\mathbb Q)=p_0+b-N-c_0+1 .
\]

Every face at a fixed part node omits a corner in that part, so the multiset of three clusters on its incident faces is constant. It agrees across every retained dual edge, hence throughout each nonisolated component of \(G_0\). Choose any cluster \(A\) in this multiset. At most \(3D\) face occurrences in the whole input touch \(A\), since each of its at most \(D\) corner triangles has three sides. Every nonisolated node in this component has at least one such incident occurrence, and a face occurrence has exactly one part node. Each component thus has at most \(3D\) nodes.

## Encoding at small quotient rank

Build a multigraph \(I\) with a vertex for each physical tetrahedron and one for each component of \(G_0\). For every part of \(T\) in a component \(B\), include an edge \(TB\). For each exceptional face pair include a direct edge between the two physical tetrahedra. This graph is connected, has maximum degree at most \(\max(8,3D)\), and has excess \((p_0+b)-(N+c_0)+1=h\).

The face table is recovered with bounded information per vertex and incidence. At each \(B\) give its graph on at most \(3D\) nodes and assign its nodes to the incident \(TB\) occurrences. At each tetrahedron give its partition, the corresponding part nodes and the assignments of its four faces to the retained graph half-edges or the exceptional incidences. Supply the affine map of every pair. All these choices cost \(C_D^N\), since \(I\) has at most \(5N\) vertices and the local patterns have bounded size. The decoder needs no global cluster names.

A connected multigraph of this size and excess \(h\) has at most \(C^N N^h\) codes. Give its spanning tree a rooted plane order to number the vertices, then select a multiset of \(h\) additional endpoint pairs among at most \((5N)^2\) types, loops allowed. As \(h=O(N)\), the number of these multisets is at most \((C N^2)^h/h!\le C'{}^N N^h\). Mark the vertex types. This proves the bound \(C_D^N N^h\) at fixed \(h\), or \(C_D'{}^N N^{h_*}\) for \(h\le h_*\).

## Finding cycles at large quotient rank

Write \(t=b_1(M;\mathbb Q)\). The meridian walks around all primal edges span a subspace of \(H_1(G;\mathbb Q)\) of codimension \(t\), because their dual 2-cells impose all the relations on first homology. Their images in \(H_1(G)/H_1(G_0)\) therefore span at least \(h-t\) dimensions. The walks make \(6N\) visits to tetrahedra, exactly six at each tetrahedron, one per local edge. Every dual graph edge is traversed exactly three times in total, one per side of its triangle.

Choose original meridian walks with independent images, discarding those which use an exceptional edge. There are \(m\ge h-t-3b\) remaining, with \(m\le N+1\). From each, take one simple graph cycle with nonzero image by cutting the walk at repeated vertices and discarding backtracking. Loops and two-edge cycles on parallel edges are allowed. Each chosen cycle has a passage between different corner parts of a tetrahedron, since otherwise it is a cycle of \(G_0\). Keep the \(m\) cycles indexed by their original walks even if some coincide. In their intersection graph a cycle of length \(\ell_i\) has at most \(5\ell_i\) neighbours since at most six indexed meridians visit a tetrahedron. Also \(\sum_i\ell_i\le6N\). Place the cycles in a random order and select those preceding all their neighbours. These cycles are pairwise vertex-disjoint, and some order selects a number \(p\) satisfying
\[
 p\ \ge\ \sum_i\frac1{\deg(i)+1}\ \ge\ \frac{m^2}{m+30N}
           \ \ge\ \frac{m^2}{31N+1}.
\]

Use the packed cycles as blocks, with one singleton block for each remaining tetrahedron. Join them by a spanning tree of the contracted dual graph. Encode a rooted plane tree of blocks and a composition of \(N\) into their sizes. In each cycle block start at any tetrahedron and go around in either direction, assigning consecutive numbers while recording the entering and exiting faces and gluing maps. A loop block uses two distinct faces in one tetrahedron and is distinguished from a singleton with no internal gluing. In each block of size \(a\) distinguish its parent port when present and choose its subset of child ports among at most \(4a\) face occurrences. The parent's port numbers order its children. The choices cost at most \((4a+1)2^{4a}\) per block, altogether \(\exp(O(N))\), and determine all tree attachments without a port permutation. This skeleton directly numbers the tetrahedra at exponential cost, including all gluing maps and corner partitions.

## Colour equalities around the packed cycles

For each nonexceptional skeleton gluing record the bijection of its three slot positions induced by equality of the global slot labels, at most six choices. Initially each tetrahedron has four formal slot variables. A nonexceptional gluing imposes three equalities. In a cycle block of size \(a\) the equality graph has \(4a\) vertices and \(3a\) edges. Direct the equalities around the dual cycle. Each variable has at most one incoming and one outgoing equality. Each circuit component travels around the entire base cycle. At a passage between different parts, the two faces omit different local positions, so at most two positions can participate in a circuit at that tetrahedron. There are at most two circuit components. Thus the equality graph, including isolated variables, has at most \(4a-3a+2=a+2\) components. The calculation includes loops and parallel equalities.

Join these cycle blocks and singleton blocks along their tree. At every nonexceptional tree attachment the three slots on each individual face occupy three distinct formal components even after all earlier equalities: every imposed equality respects an actual global slot label, and a face's three labels are distinct. Joining previously disjoint subassemblies therefore reduces the number of components by exactly three. Invalid skeleton records can be discarded. Ignore the equalities on the \(b'\le b\) exceptional tree edges. With four variables on a singleton and at most \(a+2\) per cycle block, the total number of free variables is at most \(N+3-p+3b'\).

Give each global slot label an independent uniform colour among \(q=\lceil N^{1/3}\rceil\) colours. There exists a colouring for which \(O_D(N)\) unordered pairs of face occurrences have the same multiset of three colours. Indeed a fixed face shares a cluster with at most \(9D\) other faces, and two disjoint cluster triples agree in colours with probability at most \(6/q^3\). Store a colour for each of the formal components, at most \(q^{N+3-p+3b'}\) choices. This is an upper bound on local records; existence of one suitable global colouring per input suffices.

The remaining nonexceptional face pairs are a subset of the computable \(O_D(N)\) candidate list, costing \(C_D^N\) including their affine maps. Mark and pair the remaining \(2(b-b')\) exceptional faces arbitrarily in \(C^N N^{b-b'}\) ways. This completes the face table. Absorbing polynomial factors and the palette rounding, the full high-rank code count is at most
\[
                 C_D^N N^{(N-p)/3+b}.
\]

## Constants and the distribution of first Betti numbers

Set \(s=1/3-\theta>0\), \(\delta_\theta=s^2/110\), and \(\epsilon=1/3-\delta_\theta\). Choose fixed \(D\) sufficiently large that \(b/N\le \delta_\theta/100\). For \(h<\epsilon N\) the small-rank estimate gives the claim. Otherwise, if \(t\le\theta N\),
\[
       m\ge(s-1.03\delta_\theta)N\ge0.996sN,
\]
since \(s\le1/3\). As \(31N+1\le32N\), the high-rank saving satisfies
\[
       p/3-b \ \ge\ \bigl(0.996^2/96-1/11000\bigr)s^2N
                  \ \ge\ \delta_\theta N .
\]
This proves the stated bounds, with \(\delta_0=1/990>1/1000\) and \(\delta_{1/12}=1/1760>1/2000\).

The all-size lower bound \(N^{N/3}\exp(-O(N))\) for orientable manifold triangulations now shows that the fraction of triangulations with \(b_1(M;\mathbb Q)\le\theta N\) is at most \(C_\theta^N N^{-\delta_\theta N}\) for each fixed \(\theta<1/3\). This holds for either the orientable or the full closed-manifold ensemble. Thus for every fixed \(\varepsilon>0\), the probability that \(b_1\ge(1/3-\varepsilon)N\) tends to one. No upper-tail bound or convergence to \(1/3\) is claimed. [All-size lower construction](branched-lower-bound.md) · [Comparison with earlier results and the \(3/8\) examples](rational-homology-subgroups.md#comparison-with-the-strict-bound-on-the-original-tetrahedron-count)
