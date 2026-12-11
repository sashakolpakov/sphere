# The four triangular mouths admit two sphere-preserving pairings

Cut the two old face pairs at a registered gate. The relevant local hypothesis is a boundary component of the cut three-manifold homeomorphic to the following four-triangle two-sphere. Two distinct vertices \(u,v\) are joined by parallel edges \(e_L,e_R\), forming a circle. Cap this circle by cones from two further distinct vertices \(g,r\). Write
\[
 A=g*e_L,\quad B=g*e_R,\quad C=r*e_L,\quad D=r*e_R .
\]
All four triangles have distinct corners. The two spokes at each cap are shared by its two triangles. The two rim edges have the indicated separate physical incidences.

In the original pairing glue \(A\) to \(C\) and \(B\) to \(D\), matching the cone points and fixing the corresponding rim edges. The two disks are the cap from \(g\) and the cap from \(r\). The face maps make one homeomorphism between them fixing their boundary pointwise.

In the switched pairing glue \(A\) to \(B\) and \(C\) to \(D\), matching \(e_L\) to \(e_R\) and fixing all four named vertices. The two disks now are \(A\cup C\) and \(B\cup D\), meeting along the four-edge circle \(u,g,v,r,u\). The two maps agree on the common rim edge of their source and again give a homeomorphism fixing the boundary circle pointwise. The second face map is forced by this hemisphere identification and the first face map.

For either hemisphere pairing, the quotient of a three-ball by the prescribed identification of its boundary disks is a three-sphere. To see this explicitly, split the three-ball into an upper and a lower ball along a disk spanning the common boundary circle, one hemisphere on each side. After the identification these two balls are glued along their entire boundary spheres. The boundary homeomorphism extends over a ball, giving the ordinary double.

This calculation holds **relative to any exterior**. Take a collar of the indicated four-mouth boundary component in the cut manifold. Its quotient under either pairing on its outer end is a ball: cap its inner end, apply the hemisphere calculation, and remove the interior of the cap from this sphere. The two ball plugs are homeomorphic relative to their inner boundary, so changing the pairing preserves the PL type of the entire three-manifold. For several gates the same proof applies to disjoint four-mouth boundary components, even when original mouths used some of the same vertex names before cutting. For sequential switches, check this actual boundary pattern at each step. Pairings between different boundary components fall outside the conclusion. In particular, gluing the ends of a sphere collar to one another can introduce a sphere bundle over a circle.

The height-three switched-corridor fixture has the four native face vertex lists \((10,56,3),(10,3,56),(37,10,3),(37,3,10)\) in the order \(A,B,C,D\), so \(u=10,v=3,g=56,r=37\). Its six unpaired boundary edge incidences and both pairs of face maps are included in the [four-tetrahedron template check](verify_four_mouth_hemisphere_switch.py). The checker cones just these four triangles, verifies that either first pairing leaves a ball with two boundary triangles, and checks the two closed quotients.

Only \(A,B\) contain \(g\). Once their required bank gluing fixes \(g\), no choice of the remaining \(C,D\) pairing can identify \(r\) with it. A chronological path ending at \(r\) still needs an independent connection to the public green station \(g\) if it is to read that station.
