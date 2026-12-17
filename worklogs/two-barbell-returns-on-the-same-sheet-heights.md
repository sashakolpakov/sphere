# Two barbell returns on the same sheet heights

Take the target rose on \(x,z,y,y'\). The source has vertices \(0,G,U,V\). Use the following pairs of consecutive darts for the eight directed edges, with the smaller dart first.

| Darts | Start | End | Label |
| --- | --- | --- | --- |
| 0,1 | 0 | 0 | \(x\) |
| 2,3 | 0 | 0 | \(z\) |
| 4,5 | 0 | G | \(y\) |
| 6,7 | 0 | G | \(y'\) |
| 8,9 | U | G | \(x\) |
| 10,11 | V | G | \(z\) |
| 12,13 | U | U | \(y\) |
| 14,15 | V | V | \(y'\) |

Pair identically labelled edges in the same direction. Write \(e\) for dart reversal and \(h\) for the mate of each dart. The vertex rotation
\[
  (0,4,6,2,3,1)(5,9,11,7)(8,13,12)(10,14,15)
\]
has source faces
\[
 (0),\ (1,4,9,13,8,11,14,10,7,2),\ (3),\ (5,6),\ (12),\ (15).
\]
These are the cycles of \(Re\), with function composition from right to left. The track faces are the cycles of \(Rh\), namely
\[
 (0,13,9),\ (1,11),\ (2,14),\ (3,7,10),\ (4,8),\ (5,12,6,15).
\]
The connected source and track each have four vertices, eight edges and six faces. Thus this is an actual [paired plane-edge registration](realizing-any-directed-plane-edge-map-with-visible-guards.md).

## Exact group and source test

Assign sheet permutations \(X,Z,Y,Y\) to \(x,z,y,y'\), respectively, on a set of size \(d\). For \(J=X,Z\) write
\[
     T_J=J^{-1}Y,\qquad Q_J=Y^{-1}JYJ^{-1}Y=T_J^{-1}YT_J.
\]
The lifted track at each sheet is an unchanged copy of the base track. The lifted source is connected exactly when \(\langle X,Z,Q_X,Q_Z\rangle\) is transitive. To see this, delete the parallel copy of the edge from \(0_i\) to \(G_{Yi}\) and contract the disjoint stars with centre \(G_{Yi}\) and leaves \(0_i,U_{X^{-1}Yi},V_{Z^{-1}Yi}\). Reading the four remaining edge types on the contracted vertices labelled by \(i\) gives precisely those four permutations.

The single nonabelian group that must be filled has generators \(h_i\) and exactly the two families
\[
               h_{Q_J i}=h_i h_{T_J i}\qquad(J=X,Z).
\]
Indeed gauge the cone spoke to \(0_i\) at each target sheet. The two loops there kill the voltages of every \(x\)- and \(z\)-edge. The parallel directed edges from \(0_i\) to \(G_{Yi}\) both have voltage \(h_i\), the spoke value at their common endpoint. Hence the spoke at \(U_i\) has value \(h_{Y^{-1}Xi}\), and the one at \(V_i\) has value \(h_{Y^{-1}Zi}\). The two remaining loop comparisons are \(h_{Y^{-1}Ji}h_i=h_{Y^{-1}JYi}\). Renaming their initial index gives the displayed families. Conversely those same expressions assign all four target edge voltages and all source spoke values from the heights, so there are no extra choices in the cone presentation. [Plane edge group criterion](four-positive-comparisons-on-paired-doublets.md#normal-generation-on-a-graph-quotient)

Put \(\delta(P)=d-c(P)\), where \(c(P)\) counts all permutation cycles. In the specified rotation the lifted source is planar, assuming connectedness, precisely when
\[
 \delta(X)+\delta(Z)+2\delta(Y)+
       \delta(ZQ_Z Q_X^{-1}X^{-1})=2(d-1).
\]
The four monogons have the defects of \(X,Z,Y,Y\), the digon has identity monodromy, and the ten-step face reads \(x^{-1}(yx^{-1}yx y^{-1})^{-1}(y'z^{-1}y'z{y'}^{-1})z\) with \(y,y'\) given the same action. In particular, if \(X\) is a full cycle the three factors \(Q_X^{-1},Q_Z,Z\) must successively split cycles of \(X^{-1}\), each attaining its entire possible decrease in transposition length. This follows from subadditivity of \(\delta\) and \(\delta(Q_X)=\delta(Q_Z)=\delta(Y)\).

## What a second clock can read

If \(Y,J\) are involutions, \(Q_J J=(YJ)^3\) exactly. The comparison therefore registers a cube of a product of matchings. If the cube is trivial, \(Q_J=J\), and on each alternating six-cycle of \(Y,J\) the rows give three \(Y\)-edge variables with one oriented triangle relation. Label the six sites \(0,\ldots,5\) with \(Y=(01)(23)(45)\), \(J=(12)(34)(50)\). The equations at \(i,Ji\) imply \(h_{Yj}=h_j^{-1}\) on the component. The even rows all read cyclic permutations of \(h_0 h_2 h_4=1\), and the odd rows give their inverses. The two comparisons supply such triangle laws on exactly the same \(Y\)-edge variables.

Here is a restriction specific to the displayed rotation and the following first-clock stock. Number its main sites along the full \(X\)-cycle as \(B_i,D_i,C_i\) in that order for successive numerical indices \(i\), allowing extra fixed-height sites in the gaps after the \(C_i\). Let \(S\) be numerical successor of the indices. On the main sites put \(Y(B_i)=D_{\pi i}\), \(Y(D_{\pi i})=B_i\), fixing all other sites. Suppose \(R=\pi^2\) has reverse noncrossing cycles in numerical order. The first comparison \(Q_X\) pairs \(B_i\) with \(C_{Ri}\). After its splitting, \(Q_X X^{-1}\) has lower cycles interleaving the \(D,C\) addresses on each \(R\)-cycle. The upper cycles contain the \(B\) addresses on each \(R^{-1}S^{-1}\)-cycle, with the extra sites inserted along them. Each lower index block meets each upper index block in at most one index. Indeed \(R\) and \(SR\) give a connected bipartite incidence graph on their cycles with one edge per index. Its \(d_0\) edges have \(d_0+1\) endpoints counted as vertices by noncrossing, where \(d_0\) is the number of main indices. The incidence graph is a tree, and \(SR\) and \(R^{-1}S^{-1}\) have the same cycles.

Both \(Q_Z\) and \(Z\) must preserve each upper or lower cycle, since both successive operations are splits. For the matched pair \(B_i,D_{\pi i}\), its \(Q_Z\)-edge joins \(Y ZB_i\) to \(YZD_{\pi i}\). If \(Z B_i=B_j\), then \(Z D_{\pi i}=C_l\) for some \(l\), since both endpoints after applying \(Y\) must lie in the same lower block. Thus \(\pi i,\pi j,l\) are in one \(R\)-block. Since \(\pi\) commutes with \(R\), the indices \(i,j\) lie in one lower index block as well as one upper index block. Hence \(i=j\), and the \(Q_Z\)-edge joins \(D_{\pi i}\) directly to \(ZD_{\pi i}\). In the other case \(Z B_i\) is an extra upper site fixed by \(Y\). Then \(Z D_{\pi i}=D_v\) and \(i,\pi^{-1}v\) are again in one upper and one lower index block. Thus \(v=\pi i\), and the \(Q_Z\)-edge joins \(B_i\) directly to \(ZB_i\).

In each case the \(Q_Z\)-transposition splits a cycle and places its two endpoints in different resulting cycles. Further transpositions in that splitting only refine the cycles. The permutation \(Z\) cannot map one of those endpoints to the other while making another split. Thus this pair stock cannot take a second clock in the displayed rotation. The obstruction uses the fixed sites of \(Y\) in the upper gaps and the lower \(C\)-positions. Other actions of \(Y\) still have the exact two-comparison group and planarity test above.
