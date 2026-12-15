# Two writes through one dummy neck

In the [longitudinal annulus model](longitudinal-annuli-and-the-cost-of-preserving-the-donor-order.md), take \(k=2r\) data necks and one dummy neck for each pair. A fixed donor room contains the two data ends and its dummy end. On the host side the \(k\) data feet can occur in arbitrary order. The initial handlebody has genus \(3r\). Two successive primitive two-handle attachments per room would leave genus \(r\). Reading both data feet at each room, up to exchanging its two feet, would retain at least \(k!/2^r\) inputs before forgetting the room order. It suffices to recover a fixed ordering of the rooms, for example from the original donor chain. This last distinction matters. If arbitrary room permutations were also forgotten, the extra divisor would be \(r!\).

The following local calculation supplies a small replacement disk and identifies the particular boundary vertex at which the first read can be lost. It is an oriented incidence model. Its two-write realization on arbitrary host charts and an inverse recovering both data feet have yet to be established.

## The two arcs after a single attachment

Let \(d\) be a boundary vertex, with a distinguished interior edge to \(O\). The link of \(d\) is a disk. Suppose a data mouth \(a\) and a dummy mouth \(b\) each have two different boundary edges from \(d\) to a private \(P_x\), for \(x=a,b\). Their cone triangles share the same actual \(dO\) and \(P_xO\) edges. In the positive boundary order at a mouth, take the five successive germs \(V_x,P_x^{(1)},x,U_x,P_x^{(2)}\). Here \(V_x\) is an externally registered shoulder. A short split along \(V_x,O,U_x\) puts the first \(P_x\) germ with the arm and leaves the second outside. Call the two isolated arm tips \(A,B\), and the remaining tip \(M\). Write \(\delta_a=MA, \delta_b=MB\) for the two boundary edges created by the splits.

Attach a two-handle on the boundary loop from \(M\) through \(\delta_a\), the \(a\) arm, the bounded donor path, the \(b\) arm, and \(\delta_b\) back to \(M\). Take the two \(M\) corners through the genuine \(O\) direction. The seams on the two spacers use their \(O\) triangles at both ends. Write \(M_1\) for the positive sector from \(\delta_a\) to \(\delta_b\), and \(M_2\) for the other sector. Label \(A_2,B_1\) by the daughters holding the first \(P_a,P_b\) germs. With the same local orientation at both mouths, the two boundary paths are

\[
 \rho_a=M_1 P_a A_2 M_2,\qquad
 \rho_b=M_2 P_b B_1 M_1.
\]

The last edge in the first path is \(\delta_a^-\), and that in the second is \(\delta_b^+\). Each path has a genuine cone fan from \(O\). For example the two \(P_a\) edges have the same \(P_aO\) spoke. At \(A_2\), the \(P_a\) and \(\delta_a^-\) faces use the same daughter of \(AO\). The two ends of the fan use \(M_1O\) and \(M_2O\). This describes the sectors required when selecting an embedded instance of the chart.

Here is a check of the boundary orientations. In the loop \(L=M_1P_aA_2M_2P_bB_1M_1\), look from the incoming edge to the outgoing edge at each \(M\). At \(M_1\) the positive interval goes from \(\delta_b^+\) through the positive cap \(C_+,\delta_a^+,U_a\) to the second \(P_a\) germ. At \(M_2\) it goes from \(\delta_a^-\) through the negative cap \(C_-,\delta_b^-,U_b\) to the second \(P_b\) germ. Both short intervals are on the same side of \(L\). This side is the inner-lobe side at \(P_a\) and \(P_b\).

Suppose the first reset contracts \(\rho_b\) on the boundary and flattens its \(O\) fan, retaining the rest of the displayed cells. Then \(M_1,M_2,B_1\) become \(d\), and the two \(M_iO\) spokes become the same true edge. The other path \(\rho_a\) becomes a three-edge boundary circle \(dP_aA_2d\). Its three \(O\) triangles form a disk with that rim. A second dummy arm placed between \(P_b^{(1)}\) and \(b\) on \(B_1\) ends up inside this new pocket. Alternatively a dummy arm on the opposite bank stays at the separate \(B_2\), which is adjacent to the first negative cap centre \(C_-\).

## Keeping the first printed edge and changing the disk rim

The numerical shoulder \(V=V_a\) and the negative cap centre \(C=C_-\) are the tips of the two boundary triangles on the **same spacer** \(\delta=\delta_a^-=dA_2\) that occurs in the new disk. Layer a tetrahedron over the two triangles to create \(VC\). This puts \(\delta\) in the interior. The other spacer carries the inner shoulder. The signs follow from the order \(M_2,V,P_a^{(1)},a,C\) at \(A_2\).

There is an exact local remedy for the changed rim. In an embedded parameter star write the star of the new interior edge as \(\delta*L\), where \(L\) is its cyclic link. The face \(\delta O\) puts \(O\) on \(L\), and the layered tetrahedron puts the edge \(VC\) on \(L\). Choose a triangulated polygon disk \(K\) with rim \(L\), containing the edge \(CO\). A boundary edge suffices when \(C,O\) are consecutive. Replace \(\delta*L\) by \(\partial\delta*K\). Both are balls with the same triangulated boundary \(\partial\delta*L\). The replacement has \(2(|L|-2)\) tetrahedra when \(K\) uses only polygon vertices. The true \(VC\) edge stays on that boundary. The two new triangles \(dCO,A_2CO\) share the same true \(CO\). The replacement disk now has the genuine boundary rim

\[
                  dP_aA_2Cd.
\]

The updated boundary contains \(dVC,A_2VC\), so both new rim edges are boundary edges. This exchange needs the displayed edge ball. For a generalized triangulation an occurrence of the same material label elsewhere does not certify that its parameter boundary has the required attachments. The bounded-star argument applies directly to embedded copies. The operation replaces one edge star independent of the degrees of \(d\) and \(O\).

## The outstanding second read

Let \(W\) be a private first-loop vertex in the donor room on the negative cap. The real edges \(VC,CW\) read the first numerical shoulder if \(C\) is retained. A second reset through the replacement rim can contract \(C\). Obtaining a real four-edge rim alone therefore does not prove that the first read survives.

One second attaching path uses \(d,C,B_2\) and a spare arm from \(B_2\) into the same room. Around the boundary of the disk \(\operatorname{lk}(C)\) the relevant order is \(d,V,A_2,W,\ldots,B_2,d\). The last consecutive pair bounds the old spare \(\delta_b^-\) triangle on the first cap. The two actual faces \(dCO,A_2CO\) give the proper two-edge arc \(d,O,A_2\) in this link. The boundary directions \(V,W\) are on opposite sides. A retriangulation of the local link joining those two directions while preserving that arc must leave this disk or meet the arc. A proposed inverse via the other daughter of \(C\) has to specify the surviving true faces after the second reset.

The shared edge \(dC\) also gives a precise candidate for a reverse construction. Suppose the long \(C\) daughter has the old \(V\)-side triangle on its copy \(e\) of this edge and the new cap with centre \(C_2\) on the other side. The interval \(\operatorname{lk}(e)\) has endpoints \(V,C_2\) and contains \(O\). A legal boundary-edge contraction leaves the interval as a seam in the link of the merged vertex. The two registered portions of this seam run to the common \(dO\) direction. Distinct cuts can visit that direction.

Here is the local order calculation for this proposed inverse. In \(\operatorname{lk}(O)\) the opening gives a transverse edge \(E\) between the two copies of the main direction. Up to reversal, let their two rotations be
\[
              (E_+,a_+,I,p,J,e^-),\qquad
              (E_-,e^+,I',a_-).
\]
The \(a_\pm\) flank the second data mouth, \(p\) is the other rim edge at \(d\), and \(e^+\) is the copy of \(dC\) to be contracted. The intervals \(I,I'\) lead to the other stock. Contract the path starting with \(p\) at the first copy and ending with \(e^+\) at the second. Its two sides contribute lists \(U,U'\) of the intervening corner germs. Reading the boundary of a neighbourhood of the path gives the rotation
\[
               (a_+,I,U,I',a_-,E_-,U',J,e^-,E_+).
\]
In particular the two appearances of the same face \(EO\) locate the second data mouth. To reverse this splice one must also distinguish the join \(I,U,I'\) near the first data mouth. The endpoint calculation alone supplies one of these two locations.

The ordinary tube picture also gives a useful check. Two transit tubes and one two-handle joining their core paths have one residual transit tube. A meridian disk in that tube separates a host-side point from a room-side point within the tube. A proposed protected connection between the two sides must use another tube, cross the meridian with recoverable data, or use a different support. Adding a second data tube to the room makes the first possibility topologically available. The size and marked incidences of such a connection remain to be proved.
