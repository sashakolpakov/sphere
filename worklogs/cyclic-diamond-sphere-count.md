# Counting uncoloured spheres from cyclic boundary welds

Let \(S_N\) count uncoloured, unoriented generalized triangulations of \(S^3\) with \(N\) tetrahedra. Use the cyclic boundary sphere \(P_p\) with \(p\ge3\) blocks and \(k\ge9\) station alternatives per block. Its poles are \(N_0,S_0\), and its \(i\)-th block has paths \(H_i,U_{i,j},H_{i+1}\). The \(U_{i,j}\) increase in the transverse path from \(N_0\) to \(S_0\). In a rooted chart the chosen path traverses blocks \(0,\ldots,p-2\), in this order.

## One weld with an intrinsic inverse

The [interval joins and polygon construction](four-lune-boundary-weld.md#a-simultaneous-first-weld-across-the-diamond-blocks) gives
\[
          S_{(10k+30)p-16}\ \ge\
          \frac{k^{p-1}}{96\,((10k+30)p-16)\,p(k+1)} .
\]
Use two identical prepared balls. Each has \(3p(k+1)\) join tetrahedra. Its polygon has \(3p\) vertices, so the suspension contributes \(6p-4\) tetrahedra. Subdividing one interior station face in each traversed block adds four tetrahedra per block per ball. The crosswise gluing changes only face partners. This gives a ball on \((6k+26)p-16\) tetrahedra, with boundary \(P_{2p}\). Coning its \(4p(k+1)\) boundary triangles gives the indicated exact size. Every vector in \([k]^{p-1}\) gives a three-sphere.

To decode a closed table, specify the vertex used to cap the ball. Discard its incident tetrahedra to recover the ball with its boundary. Specify an isomorphism of this boundary with the chart \(P_{2p}\), which includes the projection of its block indices modulo \(p\). There are at most \(4((10k+30)p-16)\) vertex choices and \(6\cdot4p(k+1)\) boundary chart choices, since the image of one ordered boundary triangle propagates over the whole connected surface.

In the ball the subdivision vertices \(c_i\) are exactly the interior vertices with eight vertices in their links. Before the weld the link of \(c_i\) has five vertices, in the directions of \(L_i,R_i,U_{i,j}\) and its two transverse neighbours. Its spherical link doubles with simple branching in directions \(L_i,R_i\), giving eight. This counts edge germs even at the ends of the station range. The only other interior vertices are the work vertices \(L_i,R_i\). Each already has at least \(k\) distinct station directions before the weld. Its link is either unchanged or doubles with simple branching, giving more than eight in both cases. For each \(c_i\) the projected boundary neighbours are exactly the three consecutive stations \(j-1,j,j+1\) in block \(i\), with \(0,k+1\) interpreted as the poles. Its middle entry recovers the choice. This proves the uncoloured bound without assigning colours to the tetrahedra. Each distinct sphere supplies a separate class of flag stabilizers in the tetrahedral group. [Flag dictionary](native-symmetric-anchor.md#passing-to-the-actual-mother-group)

The [Regina generator](verify_diamond_branch_weld.py) builds the face tables directly, checks the ball, caps and recognizes the sphere, and reads the choices using only the boundary chart and interior links. It accepts arbitrary \(p,k\) and choices in the stated range.

## An unconditional construction at arbitrary depth

The [four-disk weld](four-lune-boundary-weld.md) works on every input ball with boundary \(P_p\), and can retain complete histories at arbitrary depth. Use the vertical path through the stations of the omitted block as a second path \(\delta\) from \(N_0\) to \(S_0\). It is disjoint from the chosen path \(\gamma\) away from the poles. Their union is a Jordan curve. Use either consistently specified side disk \(D\), of at most \(2p(k+1)\) triangles. The output boundary doubles cyclically. Indeed the complement of the poles in the base chart is an annulus. Crossing the slit exchanges sheets, so a loop around one pole acts by a transposition, determining the connected cover of the annulus and its compactification. The boundary can therefore be identified with \(P_{2p}\) after choosing one lifted flag. The two old balls are retained in full. The new cone has \(4|D|\) tetrahedra.

Start with period \(p_0\ge3\) and one fixed ball of size \(O(p_0k)\) with this boundary. Perform binary welds to depth \(J\), independently choosing a path at every internal node. Put \(B=2^J\) and \(p=Bp_0\). At each smaller period \(q\), some disk area occurs for at least \(k^{q-1}/[2q(k+1)]\) choices. Restrict to one such area depending only on \(q,k\), so all terminal balls have the same size. The total unrestricted number of path choices is
\[
          k^{\,pJ/2-(B-1)}.
\]
The area restriction costs \(O(B\log(2p_0k))\) in its logarithm. The ball sizes satisfy \(T_{s+1}\le2T_s+8(2^s p_0)(k+1)\). Capping at the last level gives a common \(N_J=O(pk(1+J))\).

The inverse uses no chronological colours. After specifying the cap vertex at the root, give the interior apex of the most recent four-disk cone. All of its incident tetrahedra belong to that cone. Removing those tetrahedra leaves the tetrahedra of the two parents as separate face-adjacency components. They meet at most at the two old poles, so their original ball tables are obtained by restoring their boundary faces. The attaching disk in either parent is known from its adjacencies to the removed tetrahedra. Supply a boundary flag and orientation to identify the first parent's rooted chart. Removing the prescribed \(\delta\) from the disk rim recovers \(\gamma\), up to the already fixed direction between poles. Name the two parents in their original order and recurse. This inverse also applies to generalized triangulations using facet occurrences.

The vertex, flag, parent-order and area choices cost a polynomial in \(2^s p_0 k(1+s)\) at a node of height \(s\). Summing their logarithms over \(B/2^s\) nodes bounds the total loss by \(O(B\log(2p_0k))\), including the final cap choice. We obtain
\[
         \log S_{N_J}
           \ \ge\ \bigl(pJ/2-(B-1)\bigr)\log k
                      -O(B\log(2p_0k)).
\]
This proves that arbitrary depth, independent inputs and forgetting all chronological labels are compatible. The full side disk can cost \(O(qk)\) at a merge with smaller period \(q\).

## Cost needed to improve the rate

The less expensive local construction at a merge with smaller period \(q\) adds \(8(q-1)\) tetrahedra on its prepared inputs. If the private marked paths and future station faces can be preserved, the [cyclic-distance inverse](cyclic-diamond-weld-decoder.md) counts \(\exp(\Omega(pJ\log k)-O(p))\) registers for \(J\le k/32\). Write \(a_s q\) for the cost above the two actual input sizes at height \(s\), including all repairs. A seed of \(O(p_0k)\) and the terminal cap give
\[
              N=O\!\left(p\left(k+\sum_{s<J}a_s\right)\right).
\]
For \(J=\lfloor k/32\rfloor\) the sufficient estimate is therefore \(\sum_{s<J}a_s=o(J\log k)\). The fixed palette for the registers costs \(O(N)\) in logarithmic multiplicity, which this estimate absorbs. Individual expensive levels are permissible. The one-layer strip supplies the cheap increment on its prepared inputs. The arbitrary-depth disk construction gives \(a_s=O(k)\). The missing geometric estimate concerns the accumulated repair cost while preserving the private paths.
