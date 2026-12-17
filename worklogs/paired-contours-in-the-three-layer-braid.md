# Roots that exchange contours in the three-layer braid

Let the named permutation \(R\) be a cycle on \(m\) indices. In the [three-layer equations](three-layer-factorial-inverses-of-a-planar-braid-comparison.md), put
\[
 F=KR^{-1},\quad \delta=\mu F,\quad \tau=R\pi R^{-1},\quad
 \xi=R\mu R^{-1},\quad \nu=\tau\xi\tau^{-1}.
\]
Then \(\tau^2=\delta\). Allow every square root, including arbitrary exchanges of equal-length contours. The comparison requires the \(K,F\) incidence graph to be a tree and the chords of \(\nu\) to be noncrossing within individual \(F\)-cycles. We show that at most exponentially many isomorphism classes in this sector can have finite group.

## A necessary quotient before sewing

Use the literal [native return presentation](cotree-relations-for-odd-full-cycles-in-the-three-layer-braid.md)
\[
 s_j=q_{\tau^{-1}j}q_{\delta^{-1}j}=q_{Rj}^{-1}q_{R\mu j}.
\]
Take one oriented \(s\) per transposition with \(s_{\mu j}=s_j^{-1}\), and \(s_j=1\) at a fixed site. These conventions already follow from the second equality.

Write \(T=\langle F,\mu,\tau\rangle\). First kill the \(s\)'s and send all \(q_i\) on each \(T\)-component to its own involution. This surjects onto a free product: both \(Rj,R\mu j\) are in the same component since \(\tau Rj,\tau R\mu j\) lie on one \(F\)-cycle. Thus finiteness requires transitive \(T\). Give its \(F,\mu\) transitions charge zero and each \(\tau^{\pm1}\) transition charge one modulo two. If all loops had charge zero, colour the sites by charge from a fixed root. Sending \(q_i\) to the signed generator of \(\mathbb Z\) according to this colour obeys the same equations with \(s=1\): the two \(R\)-sites have a path of charge zero via the common \(F\)-cycle. Thus finiteness requires an odd-charge loop.

Introduce potentials \(w_j\) constant on \(F\)-cycles, with the root potential one, and set \(v_j=w_{Kj}^{-1}w_j\). The \(K,F\) incidence tree shows that the potentials are equivalent to all the \(v_j\) subject just to one reverse-ordered product per \(K\)-cycle. Indeed, deleting one arrow from each cyclic polygon on its incident \(F\)-vertices gives a tree. Add \(v_j=v_{\mu j}\), giving the positive-word group \(D(K,\mu)\) in the [forest test](cotree-relations-for-odd-full-cycles-in-the-three-layer-braid.md). The assignment to \(C_2*D\), with \(z^2=1\), is
\[
             q_i=w_{\tau i} z w_i^{-1},\qquad s_j=w_j w_{\mu j}^{-1}.
\]
Substitution in the first formula uses \(F^{-1}\mu j=\delta^{-1}j\). Substitution in the second uses the common \(F\)-cycle of \(\tau Rj,\tau R\mu j\) and equality of the two \(v\)'s. For a path from site \(a\) to site \(b\), the image contains \(w_b z^p w_a^{-1}\), where \(p\) is the charge of the path. This follows by multiplying on the left by an image generator (or its inverse) at each step; the \(F\)-step contributes the identity. Transporting an odd loop to the root gives \(z\), and paths from the root give all the potentials. Thus the assignment is surjective. Finiteness requires \(D=1\). Equivalently, each \((K,\mu)\)-component is a tree on the \(K\)-vertices, with either one \(\mu\)-fixed leg or no leg.

## The rank test with all face exchanges allowed

Under these necessary conditions define the closed surface \(X\) combinatorially. The \(F\)-vertices and \(\mu\)-bands give oriented ribbon components. Fixed sites provide boundary slots just as ordinary unpaired darts do. On their \(\delta\)-contours place midpoint slot \(M_j\) and its following corner slot \(U_j\), in order \(M_j,U_j,M_{\delta j}\). Pair
\[
                        M_j\longleftrightarrow U_{\tau^{-1}j}.
\]
This extends order-preservingly on the slots and the intervals between them, since \(\tau^2=\delta\). Each self-paired contour has an antipodal identification, while each exchanged pair identifies two distinct contours. The quotient \(X\) is connected by transitivity of \(T\), and every odd-charge closed path reverses orientation. Its Euler genus is \(e_X=2+|\mu|-c(F)\), where \(|\mu|\) counts transpositions: sewing contour circles preserves the Euler characteristic \(c(F)-|\mu|\).

For clarity, the cellular presentation over \(\mathbb F_2\) has vertices the \(F\)-cycles, edges \(s_j\) (one per band) and \(q_i\) (one per site), and triangles
\[
                   s_j+q_{\tau^{-1}j}+q_{\delta^{-1}j}=0 .
\]
Here \(s_j\) goes from vertex \([\mu j]\) to \([j]\), and \(q_i\) goes from \([i]\) to \([\tau i]\), writing brackets for \(F\)-cycles. To see the triangles, split each ribbon band along its core and join each vertex centre to its boundary corners. The arc \(q_i\) starts through incoming band port \(Fi\), meets side midpoint \(M_{\mu Fi}=M_{\delta i}\) and continues from its identified corner \(U_{\tau i}\) to that vertex centre. The consecutive two such arcs from \([\mu j]\) to \([j]\) bound the corner-and-half-band region along side \(j\), with third side the band core \(s_j\). At a fixed site the core is contracted and the region is a bigon. This also gives the cell structure by gluing triangular or bigonal disks along like sides. The link around each \(F\)-vertex follows the cyclic order \(F\).

Let \(L\) be the edge space modulo these triangle boundaries, prior to requiring chains to close. Then \(H_1(X;\mathbb F_2)=\ker(\partial:L\to C_0)\). Computing native first homology instead means quotienting \(L\) by the additional rows
\[
               h_j=s_j+q_{Rj}+q_{R\mu j}
\]
(one per transposition). Their boundaries are the sums of the four vertices \([j],[Kj],[\mu j],[K\mu j]\), by planar comparison. The transpose of this boundary map on vertex potentials gives \((w_j+w_{Kj})+(w_{\mu j}+w_{K\mu j})\). Its kernel consists of the constant potentials, since after deleting that constant its kernel is the binary character group of \(D=1\). The boundaries therefore span the full augmentation-zero space of vertices. It follows that native first homology is precisely \(H_1(X;\mathbb F_2)\) modulo the closed row combinations.

Each legless tree \(C\) in \((K,\mu)\) supplies one closed combination \(\Gamma_C=\sum_{e\subset C}h_e\): its dart set is invariant under both permutations. These are all the dependencies on row boundaries. Indeed they have disjoint nonempty supports, and there are \(|\mu|-c(F)+1\) legless trees by summing vertices minus edges minus legs, exactly the kernel dimension.

For distinct trees the classes \(\Gamma_C\) have disjoint representatives. Each whole row sum has zero mod-two self-intersection. For every \(j\in C\), the source of \(q_{Rj}\) lies at port \(FRj=Kj\). These ports run through \(C\) once. Joining each band core to the two adjacent half-band paths to side midpoints gives a single transverse arc across the band. At the opposite ends, join the corners \(U_{\tau Rj}, U_{\tau R\mu j}\) by the local comparison chords. They are disjoint in all the \(F\)-disks and miss the transverse band arcs. All endpoints match at the seams because \(\tau R(C)=\tau^{-1}C\). This constructs the representative of the stated row sum. Its mod-two self-intersection is zero: each crossed seam reverses orientation relative to the chosen orientations of the ribbon pieces, and the union has \(|C|\) seam traversals, an even number. Equivalently the self-intersection is evaluation of the orientation character on this union. Thus their total span is isotropic in the nondegenerate mod-two intersection pairing on the closed surface \(X\). Consequently
\[
    \dim H_1(G;\mathbb F_2)
       = e_X-\dim\langle[\Gamma_C]\rangle
       \ \ge\ \lceil e_X/2\rceil .
\]
This homology statement needs no identification of the full nonabelian group with a surface quotient.

## Inventory

A [finite spherical native group has binary rank at most two](isotropic-binary-constraints-in-the-odd-cycle-braid-packet.md), so \(e_X\le4\); exact \(C_2\) gives \(e_X\le2\). The cellular map just constructed has at most \(2m\) edges. It recovers \((F,\mu,\tau)\) at exponential cost: distinguish band and \(q\) edges, orient each \(q\), and mark the triangle carrying each side of a band (also mark the bigons). In the triangle for \(j\), distinguish its \(q_{\tau^{-1}j}\) and \(q_{\delta^{-1}j}\) occurrences. The adjacency across their shared \(q\) sides recovers \(j\mapsto\tau j\); across a band side it gives \(\mu\); hence \(F=\mu\tau^2\). These choices of marks use a fixed number of bits per dart.

For completeness, bounded-Euler-genus rooted cellular maps with \(O(m)\) darts have exponential inventory in either orientability. In a map choose disjoint primal and dual spanning trees. Delete the dual-tree edges to leave a single face. Its primal tree has at most \(e_X\) additional edges. The plane or signed rotations along the tree and the endpoints, signs and pairings of those few edges use \(C^m m^{O(e_X)}\) choices. Restore the deleted edges as noncrossing arcs in the remaining face after marking their boundary slots. The tree-cotree choices need not be unique to give this upper bound. Given a normalized reading of \((F,\mu,\tau)\), the allowed \(\nu\) has only exponentially many readings on its known \(F\)-cycles. Recover \(\eta=K\mu K^{-1}=F\tau^{-1}\nu\tau F^{-1}\). The [tree alignment](cotree-relations-for-odd-full-cycles-in-the-three-layer-braid.md) now has only exponentially many possible \(K\)'s; these determine \(R\) and \(\pi\). This proves the sector bound.

The [independent binary checker](verify_exchanged_contour_rank.py) enumerates every pair of an index permutation and an involution through six indices, including even degrees and exchanged contours. For each planar comparison it uses the original four-term rows to check the bounds from the component quotient, the polygon quotient when the charge test passes, and the Euler genus when the forest test passes. At six indices 178 inputs pass all the hypotheses of the genus bound.
