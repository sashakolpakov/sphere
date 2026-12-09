# Extending a tetrahedral coset action across cut face pairs

For arbitrarily large \(D\) there is a sphere action of \(\Gamma=A_4*_{C_3}S_3\) with \(O(D)\) tetrahedra from which adding one regular \(A_4\)-orbit gives \(\Omega(D^2)\) distinct **uncoloured** sphere triangulations. The operation cuts two old \(S_3\)-orbits at well-separated visits to one parabolic return. Three specified first returns generate the entire remaining free group as an ordinary subgroup. All output edge degrees are at least three.

Use \(p=b^{-1}t\) as the cusp word in the [original subgroup correspondence](filtered-subgroups.md#the-marked-coset-statistic). A connected orientable table on \(12N\) flags gives a torsion-free point stabilizer \(H\) of index \(12N\). Write \(R_H\) for the normal closure in \(H\) of the based first returns of \(p\), equivalently the meridians of its physical primal edges. The dual graph with these meridian disks attached has group \(H/R_H\). Triviality implies spherical vertex links by duality for the vertex-truncated manifold, then \(S^3\) by capping and Poincaré. [Group and manifold criterion](sphere-subgroup-upper-bound.md)

## The free quotient and a positive folding test

Open \(m\ge1\) distinct paired faces, splitting their \(S_3\)-orbits into \(2m\) individual \(C_3\)-orbits. Let \(s\) count the components of the old dual graph after this cut. The old edge-return circuits that meet the cuts break into paths pairing the three side flags of each of the \(2m\) exposed faces. Let \(L\) be the cubic multigraph with the exposed faces as vertices and one edge for each path. Put \(c=|\pi_0 L|\). Each component of \(L\) lies in one old dual component, and every old dual component has a port.

Insert any connected packet of tetrahedra with \(2m\) exposed faces, using orientation-reversing affine identifications with the old ports. The packet has its own matching of the same side flags. The alternating circuits of the two matchings are the new mixed edge returns. For the resulting point stabilizer \(H'\) there is a surjection
\[
 H'/R_{H'}\twoheadrightarrow F_{c-s}.
\]
Collapse each old dual component and the packet's dual component to a vertex. The \(2m\) bridge edges point from the packet to the old components. Identify the bridges in each \(L\)-component. They have identical endpoints, so these maps remain surjective on fundamental groups. An old excursion in any mixed return now enters and exits over the same bridge in opposite directions. All internal returns map trivially as well. The connected quotient graph has \(c\) edges and \(s+1\) vertices.

Suppose that in each old component and in the packet the wholly internal return disks kill its dual graph group. Mark a chord when the two side-flag matchings pair the exact same two flags. If the common chords span each component of \(L\), the displayed map is an **isomorphism**. After imposing internal relations and contracting trees the bridge graph gives the full remaining group. A common chord between ports \(i,j\) supplies the actual based bigon \(e_i e_j^{-1}\). A spanning tree of these chords in each \(L\)-component identifies precisely the bridges used in the quotient. All remaining returns then vanish. More explicitly, choose one bridge per old component for the dual spanning tree, root each corresponding chord tree there and the others at any port. Replacing each nonroot bridge letter by its difference with its parent and keeping the remaining root letters is a triangular Nielsen change of basis. In particular, when \(c=s\) the chosen based returns generate the full bridge group before normal closure. The labelled loops for them fold to its full Stallings rose. The statement uses specified basings after the internal quotient.

For two old cuts \(X,Y\) and a single fresh tetrahedron, a sphere output requires that \(X,Y\) share an old physical primal edge. Otherwise all old excursions stay within the two ports of the same cut. If the old cut graph stays connected, \(c\ge2>s=1\). If it disconnects, restoring both edges gives a connected Eulerian graph of components with just two edges, so there are two components, each with one port of each type. Again \(c>s\).

## The one-tetrahedron disk replacement

Take two embedded triangular faces \(X=(p,q,i)\) and \(Y=(p,q,j)\) of a sphere action which intersect precisely along \(pq\), with these four vertices distinct. Here \(p\) is a vertex name. Their union is an embedded disk with a ball neighbourhood. The cut dual graph with the wholly uncut edge disks is simply connected: adjoining the 3-handles of vertices outside \(X\cup Y\) gives the dual-block model of the complement of a regular neighbourhood of this disk, a ball. Omitting these 3-handles preserves its group.

Name the ports \(0=X^+,1=X^-,2=Y^+,3=Y^-\), with the plus sides bounding the same interval around \(pq\). The two \(X\)-spokes give two old chords \(01\), the two \(Y\)-spokes give two chords \(23\), and the \(pq\) intervals give chords \(02,13\). For a fresh tetrahedron let \(F_k\) be its facet opposite \(k\). Attach it by the following maps.

| Fresh facet in vertex order | Old port | Corresponding old vertices |
|---|---|---|
| \(F_0=(1,2,3)\) | \(X^+\) | \(p,i,q\) |
| \(F_1=(0,2,3)\) | \(X^-\) | \(p,i,q\) |
| \(F_2=(0,1,3)\) | \(Y^+\) | \(j,p,q\) |
| \(F_3=(0,1,2)\) | \(Y^-\) | \(j,p,q\) |

The two plus sides induce opposite signs relative to \((p,q,i)\) and \((p,q,j)\) because the boundary incidences of their shared interval at \(pq\) cancel. The fresh \(F_0,F_2\) likewise have opposite signs in those orders. Choose the fresh orientation to reverse both gluings; the opposite sides at \(F_1,F_3\) then reverse orientation as well.

Write \(K_{uv}\) for the fresh wedge between facets \(F_u,F_v\). The common chords are \(K_{01}\) at \(qi\), \(K_{02}\) on the plus \(pq\)-interval and \(K_{23}\) at \(pj\). They span the four ports. With \(e_0=1\) the based bigon words are \(e_1^{-1},e_2^{-1},e_2e_3^{-1}\) up to inversion. Their fold identifies every bridge generator. Thus \(H'/R_{H'}=1\) at native index \(12(N+1)\).

The remaining circuit goes from \(F_0\) along the old \(pi\)-spoke to \(F_1\), across \(K_{13}\), along the old \(qj\)-spoke to \(F_2\), across \(K_{12}\), along the complementary \(pq\)-interval to \(F_3\), and across \(K_{03}\) to \(F_0\). For \(D=\deg(pq)\) and \(h\) old wedges in the plus interval, the four affected output degrees are
\[
 \deg(qi)+1,\quad h+1,\quad \deg(pj)+1,\quad
 D-h+\deg(pi)+\deg(qj)+3 .
\]
All other edge classes persist. The five old affected edges have become four. The vertex maps identify \(i=q,\ j=p\), decreasing the number of true vertices by two while increasing the tetrahedron count by one.

## A quadratic number of distinct sphere outputs from one parent

Use the simplicial join \(C_3*C_D\) of two polygonal circles, \(D\ge5\), with \(p,q\) consecutive on \(C_3\). Its \(3D\) tetrahedra give \(S^3\). The edge \(pq\) has degree \(D\), a mixed edge has degree four and a pure edge on \(C_D\) degree three. Stellar-subdivide one tetrahedron missing \(pq\). Its new vertex is the unique vertex incident to four tetrahedra, since the original incidences were six or \(2D\). Hence the parent has at most \(24\) automorphisms, determined by the image of one of its four incident tetrahedra and the ordering of the other three corners. All new radial edges have degree three.

Choose distinct nonadjacent \(i,j\) on \(C_D\), avoiding the two stations of the starred tetrahedron. There are \(\Omega(D^2)\) pairs. Both \(pq\)-intervals have length at least two; the four affected output degrees are \(5,h+1,5,D-h+11\). The whole output has minimum edge degree at least three. The fresh tetrahedron has three occurrences of the last edge class. An old tetrahedron could have three occurrences of a common class only by containing \(pq,pi,qj\): every old tetrahedron was simplicial and this is the only merger of different old edge types. Nonadjacent \(i,j\) belong to no such tetrahedron. Thus the fresh tetrahedron is intrinsic.

On an oriented output removal of the fresh tetrahedron gives at most \(3\cdot3^2=27\) inverse records: partition the four ports into two old pairs and supply the two orientation-reversing offsets. Forgetting orientation costs at most two. Together with the bounded parent automorphism group this gives \(\Omega(D^2)\) distinct uncoloured sphere outputs of size \(3D+4\) from a single parent of size \(3D+3\). Each gives a conjugacy class of actual torsion-free sphere subgroups after choosing orientation; rooting chooses an actual subgroup.

In general let \(E(H)\) count all successful two-cut insertions on a rooted oriented sphere action, modulo orientation-preserving renumberings of the fresh tetrahedron. Without an intrinsic fresh tetrahedron a rooted child admits at most \(27(N+1)\) inverse records. For \(A_N\) the number of actual sphere subgroups of index \(12N\), this gives
\[
 A_{N+1}\ge\frac{1}{27(N+1)}\sum_H E(H),\qquad
 E(H)\le C\sum_{\text{old primal edges }e}\binom{\deg(e)}2
\]
with the sum on the left numerator over those actual index-\(12N\) subgroups. The shared-return condition gives the upper bound since the remaining port assignments have bounded multiplicity.

## Counting all repetitions of the disk replacement

There is an absolute \(C\) such that from any given seed with at most \(N\) tetrahedra, the disk replacement above reaches at most \(C^N\) face tables of size at most \(N\), over all choices of supports and all orders. Every step uses two faces whose union is the specified disk on four distinct true vertices. The common edge and both faces can be chosen anew after every step. The same bound permits interleaved ordinary positive \(0\to2\) lunes and legal positive \(1\to4\) and \(2\to3\) Pachner moves. Consequently exponentially many seeds still yield only exponentially many endpoints by these operations. The quadratic one-step enrichment and the bound on all its repetitions hold simultaneously.

Let \(W_v\) be three times the number of tetrahedron corners at the true vertex \(v\), counted with multiplicity. An edge \(e\) incident to \(v\) has \(d_e=\deg(e)\le W_v\), since each corner has three incident formal edges. Put \(L(x)=\log(1+x)\), \(U=\sum_e L(d_e)\) and \(V_0=\sum_v L(W_v)\). With \(n\) tetrahedra, \(\sum_e d_e=6n\) and \(\sum_v W_v=12n\), so \(|U-2V_0|=O(n)\).

Write \(y=D-h\), \(a=\deg(pi)\), and \(b=\deg(qj)\). Define
\[
 S=L(\min(h,y)),\qquad M=L(\min(y,a))+L(\min(y+a,b)).
\]
Splitting the degree \(D\) into \(h,y\) raises \(U\) by at least \(S-\log 2\). Joining \(y,a,b\) into a single length reduces it by at most \(M\). The extra fresh slots in the degree formula above only increase \(U\). Thus \(\Delta U\ge S-M-O(1)\). The two vertex mergers give \(W'_q=W_q+W_i+6\) and \(W'_p=W_p+W_j+6\). Each merger of weights \(w,w'\) with this increment decreases \(V_0\) by at least \(L(\min(w,w'))-O(1)\). Since
\[
 \min(y,a)\le\min(W_q,W_i),\qquad
 \min(y+a,b)\le 2\min(W_p,W_j),
\]
we get \(-\Delta V_0\ge M-O(1)\). The potential \(U-2V_0\) therefore increases by at least \(S+M-O(1)\). There are at most \(N\) positive steps, giving total \(O(N)\) for \(1+S+M\) over all disk replacements.

For the count, encode the actual table with a cyclic list of wedge slots for each true edge. At a selected first face, reach and hold the second by moving along the shorter interval of their shared edge. The independent-height cyclic list representation charges expected \(O(1+S)\) steps to reach it and split the list. The remaining splice gaps are all at the two held faces. Open the cycles for \(a,b\) at those gaps and join them in turn to the \(y\) interval, at expected cost \(O(1+M)\). The splices can reverse intervals since list adjacencies at each height are unoriented. A bounded connected rewrite attaches the four actual facets, inserts the six new wedges and releases the pointers. For a fixed physical history the heights are sampled independently afterwards. Some assignment has total initial tower size plus rewrite count \(O(N)\). Initial heights of this total size have \(C^N\) unary encodings. The endpoint bound for a finite connected graph grammar gives \(C^N\) possible decoded tables, uniformly in the seed. [Cyclic lists, splices and grammar bound](normal-generation-lower-bound-programme.md#two-flattenings-of-a-two-tetrahedron-ball)

For the additional positive moves, a Pachner step has bounded local rewrite cost and reduces \(U\) by at most an absolute constant. An ordinary lune has its split/access cost paid by the increase of \(U\) up to an absolute constant, including for repeated selected face occurrences. Each of these moves increases \(V_0\) by at most an absolute constant: existing true vertices persist, an affected old weight changes by a bounded amount, and the one new Pachner vertex has bounded initial weight. Thus the same potential and total-size argument applies. The remaining lower-bound target is a repeatable enrichment through singular cuts, a different packet, or operations which replenish the potential at sufficient rate while retaining the choices in the uncoloured table.

For singular supports, a triangular disk clasp can split both true vertices and a six-port packet can kill a genuine knot meridian while retaining two long edge classes. [Singular face cuts in the native action](native-singular-packet-extensions.md)

## Parity rank across the old cut pairs

Let a connected old native table have \(m\ge1\) distinct opened face pairings. Attach a connected packet as above. Define a matrix \(A\) over \(\mathbb F_2\), indexed by the new mixed edge returns and the old cut pairs. Its entry \(A_{eX}\) is the total number modulo two of side flags of the two old ports \(X^+,X^-\) encountered in the alternating circuit \(e\). A side flag is counted at its port, so an old excursion with both ends on \(X^\pm\) contributes twice. For a sphere output one necessarily has
\[
                 \operatorname{rank}_{\mathbb F_2}A=m-1 .
\]
More precisely \(\ker A/\langle{\bf1}\rangle\) injects into \(H^1(H'/R_{H'};\mathbb F_2)\).

Given \(t\in\mathbb F_2^m\), weight the bridges at both \(X\)-ports by \(t_X\) and all old and packet dual edges by zero. This evaluates to the row of \(At\) on each mixed return and to zero on wholly internal returns. A vector in the kernel therefore gives a character of the actual peripheral quotient. For it to be a coboundary, the corresponding vertex potential must be constant on the packet and on each old component. The two bridges of every cut have equal weights, so their incident old components have equal potentials. Restoring all the old face pairings connects those components, hence all old potentials coincide. This gives precisely the constant vectors, which are coboundaries for the connected two-sided assembly. The assertion also holds when the cut old graph has multiple components.

In particular consider one target face using two active rails \(W,B\) and a third side on a private rim. If the two \(W\)-flags of its banks lie in one new return and the two \(B\)-flags likewise, its column is zero: the private rim excursion connects the two remaining flags. With other cut pairs present the resulting table has a nontrivial character. More generally assign weight one to an entire proper nonempty target cluster of cuts. Any old excursion wholly in the cluster or wholly outside contributes zero to this character. If the returning circuits each use an even number of excursions crossing the cluster boundary, a mod-two quotient survives, however the packet rearranges the private facets. Thus a proposed enrichment with several remote target sites must supply \(m-1\) independent parity relations. A shared carrier between source and target cuts, or a controlled division of active return classes, can contribute such relations. Passing the test leaves the full normal-generation and endpoint counts to be proved.

