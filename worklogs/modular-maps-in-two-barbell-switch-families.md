# Modular maps in two barbell switch families

For a fixed full \(d\)-cycle \(X\), each of the following sets of sphere extensions of the [six-edge barbell](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md) has size at most \(C^d\) for an absolute constant \(C\).

* All extensions whose prescribed second permutation \(Z\) is a reflection of \(X\), allowing every extension image in \(S_d\).
* All extensions in which \(T=X^{-1}Y\) has order dividing three, allowing arbitrary reverse noncrossing \(Z\).

In both cases a permutation square root can have factorially many candidates before testing the native height group. An additional map of bounded genus recovers the surviving permutations. Functions are composed rightmost first. We use the native presentation
\[
       Z=T^{-1}YT,\qquad h_{Zi}=h_i h_{Ti}.
\]
For a sphere every quotient of this group has zero binary first Betti number.

## A reflection as the prescribed second permutation

Write \(X(i)=i+1\), \(Z(i)=a-i\) on \(\mathbb Z/d\), so \(Y\) is conjugate to an involution and \(Y^2=1\). The permutation equation is \(Y Z Y^{-1}=X Y X^{-1}\). With \(A=YZ\), we have \(Z A Z=A^{-1}\) and \(Y=A Z\). Multiplying the equation on the right by \(Z\) gives \(A^2=X A X\). Set \(U=X A\). Then
\[
                    U^2=A^3=D,\qquad X=U A^{-1}.
\]
The common power commutes with \(X\), hence \(D=X^s\) for some \(s\). Both \(A,U\) preserve the orbits of \(D\), and \(Z\) and \(Y\) do too since they invert \(D\). On the \(q\) orbits, \(X\) is the standard full \(q\)-cycle and \(Z\) the induced reflection. This quotient has trivial height group whenever the lift does: sending each height to its block height defines a surjection of the two presentations. Use the same letters for the induced permutations for the next two paragraphs, so \(U^2=A^3=1\).

The rows for \(i,Zi\) give \(h_{Yj}=h_j^{-1}\) by taking \(j=Ti\). Since \(Z=YA\), this reads \(h_{Zi}=h_{Ai}^{-1}\). Also \(ZUZ=A U^{-1} A^{-1}\), so \(T=X^{-1}Y=Z U A^{-2}=Z U A\). Thus the native rows are equivalent, with these inverse identifications, to \(h_{A U A i}=h_{Ai}h_i\). At each \(Y\)-fixed point the original equations give \(h_i=1\) as well. Add triangular rows \(h_{A^2i}h_{Ai}h_i=1\) and abelianize over \(\mathbb F_2\). The conditions become
\[
        h_{Yi}=h_i,\qquad h_{Vi}=h_i,\qquad
        h_{A^2i}+h_{Ai}+h_i=0,\qquad V=A U A^{-1}.
\]
At a \(Y\)-fixed site the last equation gives \(h_i=0\) already, since \(Y\) exchanges \(Ai,A^2i\). The relations are sufficient for a quotient because they imply the original rows. The involutions \(Y,V\) commute: their product is \(ZX\), which is an involution. Since \(Y\) inverts \(A\), one triangular row per orbit of \(\langle Y,A\rangle\) suffices. Thus the quotient has binary first Betti number at least \(c(Y,V)-c(Y,A)\), writing \(c(\cdot,\cdot)\) for the number of joint orbits.

Write \(f_P\) for the number of fixed sites of \(P\). The abstract Klein four-group acting by \(Y,V\) and the group \(S_3\) acting by \(Y,A\) give by orbit counting
\[
 c(Y,V)=\frac{q+f_Y+f_U+f_{ZX}}4,\qquad
 c(Y,A)=\frac{q+2f_A+3f_Y}6.
\]
The formulas allow nonfaithful actions. The oriented bipartite map with rotations \(A^{-1},U\) is connected and has one face since \(U A^{-1}=X\). Its genus \(g\) satisfies \(2-2g=c(A)+c(U)+1-q\). Substitution of \(c(A)=(q+2f_A)/3\), \(c(U)=(q+f_U)/2\), and \(f_Y=f_Z\) gives
\[
          c(Y,V)-c(Y,A)=g-\tfrac12+\tfrac12 f_U
                              +\tfrac14(f_{ZX}-f_Z).
\]
For odd \(q\) the reflections have one fixed site apiece and \(f_U\ge1\). For even \(q\) their fixed counts are 0 and 2 in either order. Spherehood therefore forces \(g=0\) in odd degree and when \(Z\) is fixed-point-free in even degree. In the remaining even case it forces \(g+f_U/2\le1\).

For completeness, a one-face orientable map of genus at most one has an exponential inventory by elementary cutting. Mark a spanning tree. It is a plane tree with at most \(q\) edges. There are exactly \(2g\le2\) other edges by Euler. Record their at most four ends in the corners of the tree, their order if some corners coincide, and the pairing. The numerical full face order is recovered from a starting site in at most \(q\) ways. For our bipartite map each face step on named edge labels is \(U A^{-1}\) up to cyclic starting convention. The two vertex colours cost at most a factor of two. Thus there are \(C^q\) possible induced \(A,U\) in the prescribed numerical order. Choose \(s\) and the reflection in at most \(d^2\) ways. To restore \(A,U\) commuting with \(D\), select an offset for the image of one site of each \(D\)-orbit under each map. This contributes at most \((d/q)^{2q}=\exp(O(d))\) choices. The original \(Y=A Z\) is now known.

## An order-three transition

Assume \(T^3=1\), with \(Z\) arbitrary and reverse noncrossing in the full \(X\)-order. Put \(P=TZ\). Then \(X=T Z T\), so \(XZ=P^2\). Write \(e,o\) for the even- and odd-length cycle counts of \(P\). The plane page condition \(c(Z)+c(XZ)=d+1\) and \(c(P^2)=c(P)+e\) give \(c(Z)+c(P)+e=d+1\). The connected oriented map with rotations \(P,Z^{-1}\) has faces counted by \(c(T)\) since \(P Z^{-1}=T\), so its genus \(g\) satisfies
\[
                       c(T)=1+e-2g .
\]
Add the rows \(h_{T^2i}h_i h_{Ti}=1\) to the native group and pass to binary first homology. Values then coincide on \(ZT\)-cycles by the old rows; this permutation is conjugate to \(P\). Conversely, identifying these heights and imposing just the sum over each \(T\)-triangle (one row for a fixed site as well) implies every old row. Therefore
\[
            b_1(\mathrm{native};\mathbb F_2)\ \ge\ c(P)-c(T)
                          =2g+o-1.
\]
A sphere forces \(g=0\) and \(o\le1\). A rooted connected planar map on \(d\) edges has exponentially many possibilities: choose its plane spanning tree, put the remaining incidences in its cyclic corners, and record the noncrossing pairing in the complementary disk. The map with its two vertex colours determines \(P,Z\), then \(T,X,Y\), and the starting site determines the numerical labelling along \(X\). All successful extensions in this family are thus counted by \(C^d\).

## Finite native groups

The same exponential estimates hold for both families if spherehood is replaced by finite native fundamental group, with arbitrary finite order. Under the page planarity test, capping the spherical boundary gives a closed orientable manifold with that group. Its elementary abelian 2-quotient has rank at most two, since a Sylow 2-subgroup is cyclic or generalized quaternion. This standard [finite-group rank argument](isotropic-binary-constraints-in-the-odd-cycle-braid-packet.md) also bounds the binary rank after passing to the central orbit quotient, by the surjection of the height presentations. The reflection calculation thus permits genus at most three, and the order-three calculation permits genus at most one. There are exponentially many rooted maps of any fixed bounded genus on \(d\) edges. To see this with many faces, delete a primal edge for every edge of a dual spanning tree, merging the faces to one. The remaining graph is connected (a cut of deleted edges would give a dual cycle). Record the one-face map by its plane spanning tree and its \(2g\) remaining edges as above. Record the deleted incidences in the corners of the one face and their noncrossing pairing. This adds only \(O(d)\) bits.

The [identity checker](verify_modular_barbell_switch_identities.py) compares the native binary matrix to both bounds, including reflection quotients with nontrivial central power. The counting arguments are independent of its finite checks.
