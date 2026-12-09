# A nine-tetrahedron parent attaining the subnormal one-boundary growth rate

There is a fixed eligible one-boundary sphere subgroup \(K\) of index \(108\) in \(G_{180}=[3,3,180]^+\) for which the number \(s_K(n)\) of actual torsion-generated one-boundary subnormal subgroups of index \(n\) satisfies
\[
 s_K(2^k)\ \ge\ \prod_{i=0}^{k-1}(2+2^i).
\]
Together with the one-boundary upper bound this gives
\[
 \limsup_{n\to\infty}\frac{\log(1+s_K(n))}{(\log n)^2}
     =\frac{1}{2\log 2}.
\]
This counts subnormal endpoints in a single fixed parent. [Upper bound and free-product count](one-boundary-normal-sphere-covers.md)

## The two solid tori

Start with the one-tetrahedron solid torus identifying \(012\) to \(123\) in the indicated order. Its boundary consists of two triangles with one vertex. Its edges \(A=(01=12=23)\), \(B=(02=13)\), \(C=(03)\) have degrees \(3,2,1\) and absolute longitudinal coefficients \(1,2,3\), respectively. The latter are the intersection numbers with the meridian. For instance the oriented triangle boundaries give \(B=2A,\ C=A+B\) in the solid torus. The two-triangle torus is represented by the usual integral parallelogram with diagonal. Layering a tetrahedron over an edge flips that diagonal and leaves the underlying solid torus unchanged. The flipped edge becomes interior with its degree increased by one, the two other boundary degrees each increase by two, and the new diagonal has degree one. These rules count the six edge occurrences of the new tetrahedron. [Jaco–Rubinstein, *Layered-triangulations of 3-manifolds*, §4 and Figures 3–5](https://arxiv.org/pdf/math/0603601#page=12)

First flip the edge with longitudinal coefficient three, then the edge with coefficient two. The first new coefficient is \(|2-1|=1\), the second is \(|1-1|=0\), as the two diagonals in a lattice parallelogram have slopes represented by the sum and the difference of adjacent primitive vectors. Now the two interior edges have degrees \(2,5\). The boundary has a meridian \(M\) of degree one and longitudinal edges \(A,C'\) of degrees seven and three. Write \(V_*\) for this three-tetrahedron solid torus.

* In a first copy \(V_1\) of \(V_*\), flip \(M\), then immediately flip the newly created diagonal back. The old meridian \(M\) and temporary diagonal become interior of degree two each. The boundary contains the recreated meridian \(M'\) of degree one and the old \(A,C'\) of degrees eleven and seven. This uses five tetrahedra in all.
* In a second copy \(V_2\) of \(V_*\), flip \(C'\) only. This makes another interior edge of degree four. The boundary degrees are three at its meridian \(M_2\), nine at its untouched longitudinal edge, and one at the new longitudinal edge. This uses four tetrahedra in all.

Glue the boundaries by the degree correspondence \(1\leftrightarrow9,\ 7\leftrightarrow3,\ 11\leftrightarrow1\). Any bijection of the three edge slopes of the standard two-triangle torus is induced by a simplicial isomorphism, as follows from the linear symmetries of the triangular lattice. Give the two solid tori compatible ambient orientations. Their meridians are distinct slopes of one Farey triangle, hence have algebraic intersection of absolute value one. This genus-one Heegaard gluing gives \(S^3\).

There is one vertex, nine tetrahedra, and the edge degrees, with repetitions, are
\[
 \underbrace{2,5,2,2}_{V_1\ {\rm interior}},\qquad
 \underbrace{2,5,4}_{V_2\ {\rm interior}},\qquad
 \underbrace{10,10,12}_{\rm interface}.
\]
All divide 180. The orientation therefore defines the required eligible subgroup of index \(12\cdot9\), whose underlying truncated orbifold is a ball with one singular arc per edge. [Coxeter subgroup realization from widths](sphere-coxeter-quotient.md)

## Three marked arcs

Mark \(M,M',M_2\). These are distinct edges of widths \(2,10,10\), so their residual orbifold orders are \(90,18,18\). After removal of a small open vertex ball, the three proper arcs admit pairwise disjoint bridge disks. Here a bridge disk meets the marked arc along one boundary subarc and the vertex sphere along the complementary one.

To check the parallelism of \(M\) and \(M'\) with the side identifications in place, take the abstract quadrilateral used for the flip of \(M\). Before its sides are identified in the torus, the flip/backflip pillow is a ball consisting of two tetrahedra glued along the two triangular faces containing the temporary diagonal. Those faces form a disk. Its bottom and top each have the same diagonal between the same two abstract opposite vertices, represented by the distinct edges \(M\) and \(M'\). Their union is a simple closed curve on the boundary of the abstract ball. Span it by a PL disk with its interior in the open ball. The only identifications made on this disk when passing to the layered torus occur at its two opposite vertices, which become the common vertex. The edge interiors are distinct in the completed triangulation. Truncating the corners thus gives an **embedded rectangle**, running between \(M,M'\) with its two other sides on the vertex sphere.

Before the flip pair, \(M\) bounds a meridian disk inside \(V_*\). Its truncation is a bridge disk below the pillow; it meets the rectangle just along \(M\). The union of this disk and the rectangle is again a disk, with marked boundary arc \(M'\). Choose disjoint parallel copies on the two sides of their common disk portion to obtain a bridge disk for each of \(M,M'\). Explicitly a thin two-sided regular neighbourhood of the union disk gives a parallel copy with boundary on \(M'\) and on the vertex sphere, pushed off the original bridge disk for \(M\); along \(M\) it runs on the pillow side of the original disk, and the push tapers to zero along \(M'\) to keep that interface arc fixed. The closing arcs may be pushed into the first solid torus sector of the vertex sphere, meeting the sector boundary only at endpoints of \(M'\). The third bridge disk is a meridian disk in \(V_2\), truncated at the vertex. Its interior and closing arc lie on the second side, and its endpoints at \(M_2\) are different from those of \(M'\). This gives simultaneous disjointness, even though the two interface slopes intersect at the former vertex.

Consequently the three marked arcs, after forgetting the other arcs, are a trivial three-string tangle. Push along the bridge disks into a collar of three disjoint arcs on the boundary sphere; a homeomorphism of that sphere carrying the arcs to the standard matching extends over the ball. Set the three residual orders to two and forget the other orders. Van Kampen gives a surjection
\[
 K\twoheadrightarrow \pi_1^{\rm orb}\big(D^2(2,2,2)\times I\big)=C_2*C_2*C_2 .
\]
For each subgroup in an index-\(2^k\) subnormal tower from the three vertical arcs, the full inverse image in \(K\) has the same index and subnormal chain. Its underlying compact space is still a ball: on the arc exterior it is the pullback of the disk cover times \(I\); the omitted arcs have identity meridian monodromy, and raising the cone orders over the three named arcs leaves each branched completion unchanged as a topological space. Hence its boundary is connected and its orbifold fundamental group is generated by torsion. Surjectivity distinguishes the actual inverse images. The product lower bound follows from the free-product formula.

## Finite verification of the triangulation

[verify_subnormal_parent.py](verify_subnormal_parent.py) constructs these two layered solid tori and their specified boundary gluing in Regina 7.4.1. It verifies the degree lists, one vertex, orientability and sphere recognition. The resulting isomorphism signature is `jLAMzMPbcbdefghiiahkaaqxxaj`. The distinct marked edges have incidence counts \((2,0),(1,9),(7,3)\) from the two sides. This check verifies the triangulation and the marked occurrences; simultaneous bridge disks are established by the geometric proof above.
