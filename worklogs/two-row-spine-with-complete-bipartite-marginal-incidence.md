# A two-row Schreier spine with complete bipartite component incidence

For \(k\ge2\) take old white vertices \(x_{a,i}\) with \(a=0,1\) and \(0\le i<k\). Between successive columns insert edges \((a,i)\)--\((1-a,i+1)\) for both \(a\). Join the initial vertices of the resulting two disjoint paths by a vertical edge in column 0 and put the distinguished fixed black halfedge at one terminal vertex. This gives the black involution \(S_0\) of a comparison tree.

Let \(d^+_{a,i}\) be the outgoing halfedge at column \(i\) and \(d^-_{a,i+1}\) the incoming halfedge at the indicated row of column \(i+1\). Interchange \(d^+_{a,i},d^-_{a,i+1}\) in \(P_0\), preserving the row \(a\). Fix both vertical sites and the distinguished site. In the \(P_0,R_0\) marginal one obtains two row paths with possible fixed tips. In the \(F_0,R_0\) marginal for \(F_0=S_0P_0\) the components are the \(k\) columns: the two corresponding incoming halves exchange and the two corresponding outgoing halves exchange. In the first column the vertical pair also exchanges. Both marginals are planar, since a column has at most two parallel edges and fixed tips. The connected incidence of the two kinds of components is \(K_{2,k}\).

The two diagonal [square words](the-white-vertex-square-presentation-for-the-universal-involutive-comparison.md) between successive columns agree up to cyclic origin and inversion with
\[
 X_{0,i}^{-1}X_{1,i}X_{1,i+1}^{-1}X_{0,i+1}.
\]
The vertical and fixed words are tautologies. Hence the original square group is free, with \(X_{0,i}=H_i,\ X_{1,i}=H_i Z\) for independent \(H_0,\ldots,H_{k-1},Z\). Its stable free rank makes the old coset group trivial. The spine therefore supplies \(k-1\) actual independent cycle relations of its component incidence.

## Exact two-clock extension

Add a leaf and a stem coset at every old white vertex as in the [independent permutation extension](two-independent-permutation-orders-on-the-leaf-and-stem-cosets.md). On the stems choose full row clocks \(q_0=A,\ q_1=B\). On the leaves take the involution \(p\) pairing \((0,i)\) with \((1,\pi i)\). On each old \(P\)-row path the new full stem cycle can be placed in its planar contour face. Choose a corner at every vertex and give the stem star the cyclic order opposite to the selected boundary marks. The rows can use independent corner choices. On a path each resulting cyclic order runs along one side and back on the other. The other marginal has an additional corner test.

The effective stem permutation \(d=pq\) swaps rows, acting \(0\to1\) by \(X=\pi A\) and \(1\to0\) by \(Y=\pi^{-1}B\). The second marginal has \(\eta=o(X,Y)\) components. Leaf elimination contributes \(k\) free roots, and the old relative row root \(Z\) remains free. The remaining group is
\[
 J=\left\langle H_i \ \middle|\
 H_i H_{A^{-1}i}^{-1}\,H_{\pi i}H_{B^{-1}\pi i}^{-1}\quad(0\le i<k)\right\rangle .
\]
Indeed the relative row root cancels in \(X_{1,i}X_{1,B^{-1}i}^{-1}\). After both marginal planarities hold, the stable presentation gives \(G*F_{k+2+\eta}\cong F_{k+2}*J\), so success is equivalent to \(J\) free of rank \(\eta\).

Planarity of the second marginal necessitates planarity of \((X,Y)\). After suppressing the leaf tips, expose the two stem attachment corners in each old column. The corresponding old-face permutation \(\alpha\) swaps a column pair when both corners lie on the same face, and fixes both when they lie on different faces. Adding the stem stars changes the face count by \(c(\alpha d)-c(\alpha)\). Euler's formula for the \(k\) old components and the \(\eta\) new ones therefore requires \(c(d)+c(\alpha d)=c(\alpha)+2\eta\). If \(j\) pairs are fixed, then \(c(\alpha)=k+j\). For \(\alpha_*\) swapping all pairs one has \(c(\alpha_* d)=c(X)+c(Y)\). Since \(c(\alpha d)\le c(\alpha_*d)+j\) and \(c(d)=c(YX)\), the Euler inequality for \((X,Y)\) must be equality.

## All equal-clock registrations

If \(A=B\), set \(D_i=H_i H_{A^{-1}i}^{-1}\). This leaves one free root and one product relation on the increments in \(A^{-1}\)-order. The mixed relations become \(D_{\pi i}=D_i^{-1}\). An even \(\pi\)-cycle gives one ordinary increment with alternating signs and an odd one gives an involution. If \(e,o\) count the two kinds of cycles, then the product relation has exponent zero on every even cycle and odd exponent on every odd cycle. The rational and binary abelian ranks of \(J\) are respectively \(1+e\) and \(1+e+o-\mathbf1_{o>0}\). A successful chart must therefore satisfy
\[
                      o\le1,\qquad \eta=1+e .
\]

The planar pair \((X,Y)\) gives \(XY^{-1}=\pi^2\). Each even \(\pi\)-cycle exchanges two equal-length \(\pi^2\)-cycles, and each odd \(\pi\)-cycle is the unique square root preserving its own support. Link the two ports of each exchange on the \(\eta\) planar components. This graph is connected since \(\langle X,\pi\rangle\) contains the full cycle \(A=\pi^{-1}X\). It has \(e=\eta-1\) edges and is therefore a tree. Store the rooted planar components down this tree, flagging parent and child ports. Once a cycle pair has been matched, one origin choice determines the interleaving. All such choices require \(O(k)\) bits. One now reads \(\pi\) and \(A\) in common names. To restore the numerical path coordinates in a row, supply the assignment to the two path sides and the cyclic origin; the order along either side is fixed by the path. Equivalently mark the side of each named vertex in both the contour order and the numerical order, a total of \(O(k)\) bits. These codes bound the entire equal-clock stock by \(\exp(O(k))\). In the unequal case the residual group above still applies and \(XY^{-1}=\pi AB^{-1}\pi\).
