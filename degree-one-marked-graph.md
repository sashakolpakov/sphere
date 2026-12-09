# Preserving a graph on degree-one edges of a 3-manifold triangulation

Let \(K\) be a finite graph embedded as a subcomplex of an honest simplicial triangulation of a closed oriented 3-manifold. There is a generalized triangulation of the same manifold in which \(K\), up to subdivision and ambient isotopy, consists entirely of edges of degree one. Every other edge has degree in \(\{3,4,5,6,9\}\). All edge degrees therefore divide 180. Degree counts local tetrahedron-edge occurrences, including repeated occurrences in one tetrahedron; loops and distinct edges with the same endpoints are allowed.

## Preparing distinct tetrahedra

Take one barycentric subdivision of the input. Write \(M\) for its number of tetrahedra and \(l\) for the number of subdivided marked segments. A flag tetrahedron contains at most one edge of the subdivided graph, its rank-zero/rank-one edge. For each marked segment \(e=vw\), choose a tetrahedron containing it. These are distinct. Stellarly subdivide the interior of each chosen tetrahedron, introducing \(p_e\); pick a child containing \(v,w,p_e\), and stellarly subdivide that child's interior at \(q_e\). The tetrahedron \(\tau_e=[v,w,p_e,q_e]\) now exists. The private vertices \(p_e,q_e\) are distinct for every segment. Distinct \(\tau_e\)'s have at most one old graph endpoint in common, and in particular share no primal edge. The prepared simplicial triangulation has \(M+6l\) tetrahedra.

Perform the [dual-polygon construction with an inner polygon](bounded-edge-retriangulation.md#a-smaller-fixed-quotient-and-preservation-of-a-knot), choosing the inner zigzags as specified below. The preliminary result has at most \(32(M+6l)\) tetrahedra and degrees \(4,5,6,9\). Replace each \(e\) by the two radial edges \([v,t],[w,t]\), where \(t=t_e\) is the dual vertex of \(\tau_e\). The disk of this isotopy lies in \(\tau_e\); disks for different old \(e\)'s meet only at common graph endpoints. Both radial edges initially have degree nine.

## The nine positions

The edge \([v,t]\) is in the cone on the boundary of the dual ball at \(v\), and its link is an honest nine-cycle. Three of its vertices are the old dual neighbours of \(t\) in this ball boundary. Between consecutive old neighbours are two vertices of the inner ring of one dual polygon. The three polygons are dual to \(vw,vp_e,vq_e\), as follows from the triangles \((a_i,a_{i+1},b_i)\) and \((a_i,b_i,b_{i-1})\) of the polygon construction. All nine link edges are interior to polygons, with preliminary degree four.

Number these positions cyclically \(0,\ldots,8\), with old neighbours at \(0,3,6\) and the two vertices in the polygon for \(vw\) at \(1,2\). Mark positions \(4,8\). They are inner-ring vertices in the two different polygons for \(vp_e,vq_e\), at distances four and five along the nine-cycle. Request that each be an ear of its inner polygon. For \([w,t]\) similarly use the polygons for \(wp_e,wq_e\); avoid the common polygon for \(vw\). Distinct \(\tau_e\)'s share no primal edge, so each polygon in the entire construction receives at most one ear request. A zigzag can have a prescribed ear by cyclic reindexing. At a marked link vertex \(b\), both tip edges \([v,b],[t,b]\) consequently have degree four: the radial degree at \(b\) is four plus its number of inner diagonals, zero at an ear, and \([t,b]\) is interior to a polygon.

## The replacement ball and its edges

Write \(x,y\) for the two tips of a reserved radial edge, and \(C_j\) for a circle having \(j\) edges, allowing a digon and a loop. The old star is \([x,y]*C_9\), a ball bounded by \(x*C_9\) and \(y*C_9\). Form an annulus \(P\) from \(C_9\) to \(C_1\) with an intermediate \(C_2\). Triangulate each band by a cyclic staircase: maintain an edge from the current outer vertex to the current inner one; advancing one edge on either circle gives a triangle. After one turn on both boundaries identify the last and first cross-edges. Constructing first in a strip and dividing by the period gives a triangulated annulus even when an inner boundary is a loop.

* From \(C_9\) to \(C_2\), advance four outer edges at the first middle vertex, one inner edge, five outer edges at the second middle vertex, and one inner edge. The inner steps occur at the two selected ears.
* From \(C_2\) to \(C_1\), take two outer steps and one inner step, the inner step at the middle vertex to which the first band allocated four outer edges.

Replace the old ball, relative to its entire boundary, by
\[
                (x*P)\ \cup\ (y*P)\ \cup\bigl([x,y]*C_1\bigr).
\]
The cones meet along \(P\); their inner cone disks are glued to the boundary of the central join. To see the underlying pair explicitly, subdivide \([x,y]\) temporarily at its midpoint \(o\). The new ball is the suspension with tips \(x,y\) of the disk \(P\cup(o*C_1)\), with the two subarcs from \(x,y\) to \(o\). The old ball is the suspension with those tips of the disk \(o*C_9\) with the same two subarcs. The disks are PL homeomorphic relative to their outer boundary with \(o\) corresponding to \(o\). Their suspensions identify both the balls and the marked arcs. In the final triangulation the central edge is unsubdivided. The annulus uses \(11+3=14\) triangles; 29 tetrahedra replace nine.

The following valences count occurrences over the whole replacement.

* The marked core \([x,y]\) has just one incident tetrahedron. The inner loop of \(C_1\) has one occurrence in the core tetrahedron and one in each cone on the innermost boundary triangle, giving degree three.
* The inner vertex of \(C_1\) occurs four times in the second band's triangles: once per outer step and twice for the inner loop step. Each edge from a tip to this vertex has four such occurrences and two in the core tetrahedron, giving degree six.
* At the two middle vertices, the numbers of first-band triangle corners are \(2+4\) and \(2+5\). The numbers of second-band triangle corners there are \(2+1\) and \(2\). Thus each middle-vertex-to-tip edge has degree nine.
* Each edge interior to \(P\), including either middle digon edge, has two incident triangle sides and a tetrahedron above each side from each tip, giving degree four.
* Each of the nine outer link edges used to have one occurrence in this star; it now has two, one from each tip. Each boundary edge from a tip to an outer vertex used to have two occurrences. It again has two, plus one exactly when that vertex was a selected ear (one inner staircase step).

## Simultaneous replacements

Each old star is the cone from its old primal vertex \(v\) over the closed triangular star of \(t_e\) on that dual-ball boundary. Stars in different dual balls have disjoint interiors. Two chosen dual centres on one ball boundary belong to different private tetrahedra meeting only at \(v\). The two triangular stars there have no common polygon vertex: an inner-ring vertex in both would lie on a dual polygon for a primal edge in both tetrahedra. They have no common old dual vertex either: the private tetrahedra cannot coincide or share a face, and a common old dual neighbour would give a tetrahedron sharing two distinct faces with them. Those faces intersect in an edge, contrary to privacy. Thus all stars have disjoint interiors; multiple replacements agree on their unchanged boundaries.

Only two kinds of existing edges acquire any extra occurrences, as in the last item above. A degree-four outer link edge in a given polygon can be charged only by \(\tau_e\)'s incident to the primal edge of that polygon. There is at most one such private \(\tau_e\); it has just two selected spokes. Thus such a degree-four edge ends with degree five or six. At a chosen ear, the radial tip edge \([v,b]\) is internal to its dual ball and cannot be an outer link edge, and only one selected star on that ball boundary reaches \(b\). The other tip edge \([t_e,b]\) lies in the polygon itself. Its polygon has no other private tetrahedron incident to its primal edge, and the other selected spoke at \(t_e\) is in the ball at \(w\), whose boundary does not contain this polygon (the polygon is for \(vp_e\) or \(vq_e\)). Thus this edge is never charged by another star. Within its own star it is a tip edge, not an outer link edge. The seam edges therefore increase from four to five. This verifies the global degree list even when two old segment endpoints coincide. Fresh annular vertices and edges are separate for each new ball.

The two replacements per original subdivided marked segment add \(40l\) tetrahedra. The size bound is
\[
                  32(M+6l)+40l=32M+232l .
\]
The old manifold and marked graph were preserved as a pair at each step.

## A fixed parent in the original order-180 Coxeter group

Use the graph of the [fixed-parent sphere-count reduction](fixed-parent-sphere-count.md): the planar tetrahedral graph \(K_4\) and split unknot \(O\) in \(\partial\Delta^4\). Start with the second barycentric subdivision, with the unknot bounding an interior triangular face in an original open facet as constructed there. For the preparatory third barycentric subdivision \(M=5\cdot24^3=69\,120\), and \(l=6\cdot 2^3+3\cdot2=54\): the six original edges have been subdivided three times and the three unknot edges once. Thus the resulting sphere has \(t_0\le2\,224\,368\) tetrahedra, all degrees dividing 180. Its eligible parent \(X_0\) lies in the **original** group \(G=[3,3,180]^+\), with index \(12t_0\). The marked edges have residual rotation order 180 because their degrees are one.

The proof for the order-1620 parent applies verbatim to the orbifold group after reducing the order on each edge of \(K_4\) to its complementary Coxeter label, on the unknot to ten, and off the marked graph to one. It gives \(X_0\twoheadrightarrow G*C_{10}\), with kernel normally generated by torsion in \(X_0\) and with torsion lifts for every torsion element of the target. Hence the same comparisons hold for this one fixed eligible parent **inside \(G\)**. For all \(n\ge7\),
\[
 t_G(n)\le F_0^S(n+1),\qquad t_G(n)\le F_0^A(2n+3),\qquad
 F_0^P(m)\le12t_0m\,s(t_0m)\quad(P=S,A).
\]
Here \(F_0^P(m)\) counts actual torsion-generated subgroups of \(X_0\) with natural monodromy \(P_m\). Thus the full exponential sphere bound is equivalent to either natural-monodromy estimate at this one parent with \(d=1\), without changing the Coxeter parameter. The construction gives the comparison, not the exponential estimate itself.

One can restrict the counting target further. Fix the epimorphism \(\eta:X_0\to G*C_{10}\) above and fix an edge meridian \(z\) along the split unknot, mapping to a generator of \(C_{10}\) up to conjugacy and inversion. In the symmetric target require that the action factor through \(\eta\) and that \(z\) have cycle type \((2,1^{m-2})\). In the alternating target require the same factorization and cycle type \((5,1^{m-5})\). Each restricted target **separately** remains equivalent, for exponential upper bounds, to all sphere triangulations: the based injections realize those exact cycle types at \(m=n+1\) and \(m=2n+3\), respectively, and the converse bound by \(12t_0m\,s(t_0m)\) holds by inclusion. Thus movement of at most five sheets by one specified meridian can coexist with the entire sphere-count problem at this fixed parent.
