# Two dihedral reflections in a nine-site barbell fibre

There are nine-role lifts in which arbitrary permutations act inside independently numbered polygons and the common interface contains two reflections. For the three placements below the exact local group test reduces to an extended trefoil group with a prescribed parabolic power. Within their polygonal families the number of finite native fillings is at most exponential, uniformly in the polygon size and the number of polygons. This includes every local permutation image, even a full alternating or symmetric group.

## The actual relative rows

Take the first [nine-site barbell](exponentially-many-sphere-extensions-of-one-barbell-action.md), with the two endpoint roles fixed. Refine its sheets using a fibre of size \(n\). The numerical \(X\) advances the nine roles in order, with fibre arrow \(C\) only on the wrap. Give the fixed endpoint roles 0 and 8 identity \(Y\)-arrows, and write \(a,b,c,d,w,f,g\) for the remaining seven arrows in role order. Read products in the order of crossing (right actions). The based \(z\)-arrows, before substituting their values, are
\[
 d_1=afw^{-1},\quad d_2=bca^{-1},\quad d_3=cwb^{-1},\quad
 d_4=d^2c^{-1},\quad d_5=wbd^{-1},\quad d_6=fa,
 \quad d_8=gf^{-1}.
\]
The other two are identity. This follows from \(d_i=y_i y_{T_0i}y_{Z_0i}^{-1}\) on noninitial sites; the initial arrow uses the two fixed endpoints on opposite sides of the wrap. The group product symbols for the fibre need no numerical convention beyond associativity; all subsequent identities use these written products.

Choose \(j\in\{3,4,5\}\) and set \(d_1=d_j=s,\ d_6=e\) for involutions \(s,e\). Give the remaining arrows value one. In the restricted page the nontrivial secondary face values, up to a change of origin, are \(e,s,seC\). Indeed \(Z_0\) has cycles \((1,5,4,3,2),(6,8)\) and two fixed sites. The two \(s\)'s cancel on the first cycle. The cycles of \(X_0 Z_0\) include \((0,1,6)\), which sees both the seam and \(d_1,d_6\), and the singleton containing \(j\).

For instance, put the same two polygonal reflections on \(m\) disjoint odd \(t\)-gons, with \(es\) rotating each polygon by one site. Take \(C=(se)^{-1}L\), where the \(m\)-cycle \(L\) contains one marked site of each polygon. It joins the \(m\) cycles to a full \(mt\)-cycle. The three secondary defects sum to \(m(t-1)+(m-1)=mt-1\), giving the required planar lift. In particular all the polygon labels can be kept in a fixed numerical clock. We consider completions in which the seven listed fibre arrows preserve each polygon.

The abstract reduced mother is \(\widehat B=\langle C\rangle*\Gamma\), where \(\Gamma\) is presented by the seven arrow equations with the prescribed involutions as above. The restricted group in this reduction is \(\widehat M=\langle C\rangle*D\) with \(D=\langle s,e\rangle\le\Gamma\). Both reductions preserve the actual filled group. To see this, take the original index-nine mother subgroup with free basis \(C=x^9\) and the nine relative \(Y\)-arrows. The endpoint arrows and all their lifts die in the native presentation because every corresponding \(Y\)-site is fixed. The additional relations identifying the \(d_i\), imposing their squares or setting them to one are words of its restricted subgroup \(M\) acting trivially on the whole fibre. Their full mother normal closure is already killed in the point stabilizer: every mother element is in \(KM\) by transitivity of \(M\), and each \(M\)-conjugate of such a relation is in \(K\cap M\).

Use the splitting \(\widehat B=\widehat M*_D\Gamma\). Over the root vertex there is one point-stabilizer orbit since \(C\) is full. Over the other vertex and over the edge there is one orbit per polygon in both cases, since \(es\) is full on each and \(\Gamma\) preserves it. The stabilizer graph is therefore a star. Killing its root group leaves exactly the free product of
\[
                       \Gamma_x/\langle\!\langle D_x\rangle\!\rangle_{\Gamma_x}
\]
over single representatives \(x\) of the polygons. Here the subscript is the stabilizer in the abstract group acting on that polygon. This computation keeps the kernels of the permutation maps. Testing normal generation only in their finite images can give a weaker condition.

## One group and three peripheral words

In each placement the abstract leaf has a presentation
\[
                  \Gamma=\langle u,k\mid k^2=1,\ (u^{-2}k u k)^2=1\rangle .
\]
For \(j=5\), the equations give \(k=sw=aea^{-1}\), \(u=d=kb\), and \(s=u^{-2}k u k\). The other arrows are recovered by \(w=sk,\ b=ku,\ c=bw^{-1},\ a=bc,\ e=a^{-1}ka,\ f=ea^{-1},\ g=f\). For \(j=3,4\), put \(u=d=wb\) and \(k=ws\), an involution since \(sw=aea^{-1}\). In both cases \(u^2=sbw^{-1}\) gives \(s=k u^{-2} k u\). Its square relation is conjugate by \(k\) to the displayed one. Recover \(w=ks,\ b=w^{-1}u\). Put \(c=sbw^{-1}\) for \(j=3\), and \(c=bw^{-1}\) for \(j=4\); finally \(a=bc,\ e=a^{-1}sw a,\ f=ea^{-1},\ g=f\). Substitution in both directions recovers all the original rows.

The index-two parity kernel with \(u,k\) odd has basis generators \(p=(uk)^{-1}, q=ku\) and defining relation \(p q p=q p q\). Indeed, with \(v=uk\), conjugation by \(k\) exchanges \(v,q\). Rewriting the square relation gives \(q^{-1}v^{-1}q v^{-1}q^{-1}v=1\), equivalent to the braid relation for \(p=v^{-1},q\). The conjugate rewrite is redundant because the square of the odd relator base has conjugate cyclic rewrites. Equivalently the braid relation is preserved by \(kpk=q^{-1},\ kqk=p^{-1}\). Thus \(\Gamma=B_3\rtimes\langle k\rangle\).

Use the usual modular quotient of the braid group, with central kernel generated by \(\zeta=(pq)^3\). Indeed the braid presentation also reads \(\langle pq,pqp\mid (pq)^3=(pqp)^2\rangle\), and killing the common power gives \(C_3*C_2\). With standard matrices take
\[
 p=\begin{pmatrix}1&1\\0&1\end{pmatrix},\quad
 q=\begin{pmatrix}1&0\\-1&1\end{pmatrix},\quad
 k=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
Substituting \(u=p^{-1}k\) in the preceding expressions for \(es\) gives, respectively for \(j=3,4,5\),
\[
  \begin{pmatrix}4&-5\\5&-6\end{pmatrix},\qquad
  \begin{pmatrix}6&-7\\7&-8\end{pmatrix},\qquad
  \begin{pmatrix}2&-3\\3&-4\end{pmatrix}.
\]
Each is a parabolic power of width \(5,7,3\), respectively: its negative differs from the identity by the width times a primitive integral nilpotent of rank one. In particular \(D\) is infinite dihedral in the abstract leaf.

## Finite filling forces a plane modular map

Fix one odd polygon of size \(t\) and put \(r=es\). The braid subgroup is transitive because it contains the full cycle \(r\). Its central \(\zeta\) is a power of this cycle in the permutation action. Pass to the \(v\) orbits of \(\zeta\). The polygon stabilizer maps onto the stabilizer of its orbit in \(\Gamma/\langle\zeta\rangle\): adjust a lift by a central power in the braid kernel to return to the chosen site. The dihedral stabilizer maps into the orbit stabilizer of the dihedral subgroup. The native leaf group consequently surjects onto the analogous quotient on orbits of the centre.

In the modular subgroup the induced \(r\) is a power of a conjugate of the standard cusp generator and acts as a full \(v\)-cycle. Hence the primitive cusp generator, too, acts as one cycle. The corresponding connected modular map has a single cusp. After killing all elliptic stabilizers and the full cusp loop, the modular point stabilizer is the fundamental group of the compact oriented surface of this map. This also follows by filling the cycles of the order-two and order-three permutations and the face in the usual bipartite map. A reflection in \(D\) fixing the chosen orbit supplies the other coset of the modular subgroup and acts on the resulting surface with reversed orientation, since its modular matrix has negative determinant. The target kills this reflection and the cusp relation already kills its cyclic partner in the dihedral stabilizer. Thus the native leaf group surjects, after abelianization, onto the integral surface homology modulo \(s_0 v-v\), where \(s_0\) is that reflection acting on homology. Over the rationals an antisymplectic involution has equal-sized positive and negative eigenspaces (the intersection pairing identifies each as the dual of the other). If the genus is \(g\), the quotient has dimension \(g\). A finite native group forces genus zero on every polygon.

A rooted plane modular map on \(v\) sheets has exponential inventory. Its rotations determine the prescribed modular word for \(r\), whose full cycle recovers numerical labelling up to the initial sheet. Restoring each of two braid generators commuting with \(\zeta\) takes at most one offset in \(t/v\) per central orbit. There are at most \(t\) possible central shifts and at most \(t\) choices for the semidirect reflection because the braid subgroup is transitive and its conjugation rule is fixed. This gives \(C^v(t/v)^{2v}\operatorname{poly}(t)\le C_1^t\) choices on a named polygon with its two numerical reflections. Taking the product for all \(m\) polygons bounds the entire reading by \(C_1^{mt}\). This estimate concerns the stated three marked placements within the nine-role mother.

The [verifier](verify_nine_role_dihedral_portals.py) computes the three peripheral matrices and checks the literal barbell arrows and the plane-page identity on three 297-sheet inputs.
