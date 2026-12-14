# Separating the two numerical intervals of an ear cap

A direct cap on the lower link in the [crossing ear construction](crossing-ear-matchings-with-a-geometric-cost.md) has a material centre \(Z_i\). It costs eight tetrahedra to separate its two routed intervals onto different materials and remove the edge joining those materials. The cost is independent of both interval lengths. Four successive rows give a native example in which the two materials at each of three centres support two disjoint paths after four terminal face moves. The numerical edge retains the four prescribed material pairs in the resulting 534-tetrahedron sphere.

## The four-edge split

Let a closed PL three-manifold contain the full star of a cap centre \(Z\) obtained by coning the double of an abstract polygonal fan. The fan apex on each bank has material \(m\). The two banks give distinct true \(Zm\) edges. In \(\operatorname{lk}(Z)\) write \(m_+,m_-\) for their directions. This link is the suspension of the parameter rim cycle. Distinct rim directions can have the same material name outside the star. Assume no later move modifies a face at \(Z\) or identifies true directions in this link. These conditions hold if the cap is a direct cone, all later ear moves take place at unspent sites, and the subsequent polar routes use numerical boundary faces and the ear connectors, avoiding all old cap centres.

Choose two distinct rim directions \(h,P\), each occurring once in the parameter cycle. For an internal chronological row these are the freshly bisected axis and the preceding numerical pinch used by the route. The circle
\[
                 m_+,h,m_-,P,m_+
\]
uses four distinct true corner flags. Its complementary disks contain the two open intervals of the parameter rim from \(h\) to \(P\). Split \(Z\) along this circle. Concretely, give each disk its own cone point \(Z^A,Z^C\) and insert the join of their connecting edge with the circle between the cones. This replaces the old cone ball relative to its whole boundary and adds four tetrahedra. The new edge has degree four. Bisect it at a private vertex declared outside the set of cap centres, adding four more tetrahedra. The only new tetrahedra containing both daughters before bisection were the four incident to this edge. After bisection the daughters are distinct and have no common edge, provided no outside simplex already contained two occurrences of \(Z\). A direct single-apex cap satisfies that condition.

Each old tetrahedron on one of the open rim intervals now contains the daughter on its own side. The old outer triangular faces keep their identifications. The inserted cells meet old noncentre edges only along the edges specified by the four cut flags, namely the actual \(mh\) and \(mP\) incidences. A later exchange along a long interval still requires that the intermediate spokes have the prescribed full stars. One sufficient check is that neither break is an interior direction of that run and that its old tetrahedra have the two constant daughter names throughout.

In the guarded boundary construction a direct lower cap can be used when the fan from \(m\) over its simple true link cycle has distinct actual rim edges and separated visits at every repeated finite rim material. For the four rows below the base edges on each boundary interval are true numerical edges or private guard diagonals. A repeated numerical material uses distinct true \(m\)-spokes and distinct rim edge germs to its two neighbouring guards at each visit. In its sphere link the two slit arcs have disjoint ends and different centres. This is the separated-rim condition for inserting the cone over the doubled fan. The upper cap in the example uses the private-detour construction on its two seam faces. [Separated-rim cap](shortening-reference-paths-on-a-compressed-permutation-link.md#a-separated-disk-for-the-compression)

## A disk for the two exchanges before splitting

Suppose consecutive lower cap centres \(Z_i,Z_{i+1}\) have two shared runs of the form \(\{Z_i,Z_{i+1}\}*(m*I)\). In each run the old tetrahedra and their interior face identifications must be those of this parameter ball. Replace it by \([Z_i,Z_{i+1}]*\partial(m*I)\) relative to its boundary. For a one-edge interval this is a face 2–3 move. Denote the two resulting true centre edges by \(e_A,e_C\). [Parameter ball for a run exchange](linear-size-sphere-fillings-from-the-retained-connector-cells.md)

The following endpoint flags suffice for a bounded spanning disk. The two runs must reach private guards \(a,b\), one at each of the two sites of row \(i\). Each exchanged end supplies the actual triangle \(Z_i Z_{i+1}g\) at its own centre edge, for \(g=a,b\). On the two rows' respective cap rims the guard \(g\) must be adjacent to \(h_i\) in row \(i\) and to the paired site \(R_i\) in row \(i+1\). Each guard must occur once in each rim. Require the four cap triangles \(Z_i h_i g,\ Z_{i+1}R_i g\), the two ear triangles \(h_iR_i g\), and the following true incidences. At each guard the \(Z_i g\) and \(Z_{i+1}g\) are those on its exchanged end. The corresponding \(h_i g\) and \(R_i g\) agree with the ear triangle. The two \(Z_i h_i\) edges agree, as do the two \(Z_{i+1}R_i\) edges. The two ear triangles use the two different true \(h_iR_i\) edges of the upper seam.

For each guard include the four triangles
\[
       Z_i Z_{i+1}g,\qquad Z_i h_i g,\qquad
       Z_{i+1} R_i g,\qquad h_iR_i g .
\]
Their two inner edges \(h_iR_i\) bound an explicit disk in the upper flag cap. Write \(B_1,B_2\) for its two private face points and \(C_i\) for its cone centre. Use \(h_iB_jR_i\) for \(j=1,2\), and the four triangles joining \(C_i\) to the four edges of the rim \(h_i B_1 R_i B_2 h_i\). These rim edges and spokes are the ones in the upper cone. The resulting fourteen triangles form a disk with the two true edges \(e_A,e_C\) as boundary. The listed faces give the intrinsic edge matches. When the listed materials are distinct and the faces have the specified true edges, their map embeds this disk. If the two ear faces instead use the same true \(h_iR_i\), the first eight triangles already close at that edge, with the analogous embedding check.

The two consecutive disks use disjoint vertices except for the shared cap centre whenever the guards, sites, axis midpoints and upper cap materials are private to their rows. They then meet only at that centre. This gives disks with simultaneously disjoint interiors for any chain satisfying the stated endpoint conditions. They run through their own paired material \(R_i\), a fact relevant to retaining the numerical readout in a complement.

## Four native rows

The test starts with 16 ears on 48 numerical positions and a central polygon fan. The paired roots, in chronological order, are
\[
                 (0,24),\quad(12,36),\quad(3,27),\quad(15,39).
\]
Each site is the rim vertex immediately after its root. The boundary routes of the last three rows use the two fixed interblock gaps near positions 11 and 35. Unspent tips within a route are bypassed through their actual ear diagonals. The first row is the seed. The designated centre set consists of the lower cap centres in rows two through four and, after splitting, their six daughters.

For rows two and three the terminal common faces are \(m\,12\,11\) and \(m\,36\,35\). For rows three and four they are \(m\,5\,6\) and \(m\,29\,30\). The verifier chooses faces by both their corner names and their two actual opposite tetrahedron vertices. In the unsplit test it makes four 2–3 moves, extracts the fourteen faces of each disk and glues them along their actual ambient edges. Both intrinsic surfaces have one boundary component, Euler characteristic one, two boundary edges and an injective material-vertex map. Their material sets intersect only at the middle centre. The resulting sphere has 510 tetrahedra.

Starting again from the same four rows, split and bisect each of the last three lower cap centres. The verifier checks the absence of any edge on the six designated daughters, makes the four exchanges, and checks that the entire edge set on the daughters is now two disjoint paths with three vertices each. It recognizes both final face tables as three-spheres and reads the original material and true-spoke partitions directly around \(mv\). [Native four-row verifier](verify_terminal_ear_centre_split.py)

The two independent paths certify these four exchanges. Extending a bank across a spent ear requires controlling a different incidence. A previous route through an unspent site can use its guard diagonal \(ab\), while a later route uses \(aR_i b\). The last earlier row and the first later row can share an exchange outside that site whose cycle with the pivot-side edges links the numerical bigon at \(R_i\). The split at the two chronological breaks retains the affected bank's guard spokes. The single-bank obstruction therefore survives this local separation of centres. [Terminal-centre linking calculation](linking-of-terminal-ear-centres.md) · [Native linking verifier](verify_linking_of_terminal_ear_centres.py)
