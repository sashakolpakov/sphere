# Simultaneous geodesic height relations on one register

Let \(m\) be the number of height generators. Any permutation \(\pi\) of those generators and any geodesic of the absolute order from the identity to the inverse numerical cycle give simultaneous private orbit relators on **the same** \(m\) generators. If the geodesic has \(s+1\) specified stages, the material chart has size \(O((s+1)m)\). The choices of \(\pi\) cost no extra stages. Below we compute the group on the heights after these relators and distinguish it from the group on the full set of states.

## Two noncrossing permutations suffice

Use the fifteen-square height chart, with permutations acting on the right. Write \(|P|=n-c(P)\) for transposition length on \(n\) letters and take \(F\) to be the full numerical cycle. Choose permutations \(K,V,D\) with \(D^2=VF\), and put \(A=DV^{-1}K^{-1},\ B=1\). Set \(E=D^{-1}A\) and \(K'=V^{-1}KV\). The native presentation is
\[
 \langle h_i,z_i\mid h_{iK}=h_i,\ z_i^{-1}=h_{iD}z_{iD}\rangle .
\]
The base side fragments are trees and one unicyclic fragment on each relevant side with all its ports on the same face. Their lifts satisfy the individual plane tests. In the main joint component the loop group contains \(EKD^2=F\), so acts transitively. The lifted Euler deficit from a sphere is
\[
  \bigl(|K|+|FK^{-1}|-(n-1)\bigr)
       +\bigl(|K'|+|F K'^{-1}|-(n-1)\bigr).
\]
Indeed the four potentially nonidentity face permutations over the base joint sphere have types \(K^{-1},FK^{-1},K,(ED^2)^{-1}\). Since \(EKE^{-1}=K'\), we have \(ED^2=K'^{-1}F\). The second, isolated base component lifts to \(n\) isolated copies. Each term in parentheses is nonnegative by the triangle inequality in transposition length. Thus the whole joint test passes exactly when both \(K\) and \(K'\) are oriented noncrossing permutations in the \(F\) order. The based generators in the main joint table evaluate to \(K,K'^{-1},F\), so those three permutations also suffice for identifying the main joint port chart across inputs. [Base return words and native substitutions](a-hidden-full-root-with-one-height-per-clock-cycle.md)

Write \(M=KV\), \(J=FK^{-1}\). In the height ribbon use the signs of the first and second chart, so that traversing from \(-_x\) reads positive \(h_x\). The first-return steps are
\[
 R(-_x)=+_{x M^{-1}},\qquad R(+_x)=-_{x M J}.
\]
The original traces, in raw sheets, are \(AD^{-1}\) and \(AKD^2K^{-1}A^{-1}\); conjugating to the height address yields the displayed formulas without commuting \(K,V\). The disk of a positive band starts at the \(J\)-cycle of \(x\) and ends at the \(J\)-cycle of \(xM\). Consequently an \(M\)-orbit consisting entirely of fixed sites of \(J\) supplies the relator \(\prod_{x\text{ around the orbit}}h_x\). Every turn is on its own two-port disk in this ribbon and the selected orbits are disjoint in the whole chart. [Literal height-band traces](the-height-ribbon-and-private-three-cycle-returns.md)

## Arbitrary interpolation at private phases

Index \(n=mq\) sheets by blocks \(i\) and phases \(0\le f<q\), in lexicographic order. Let \(C:i\mapsto i+1\bmod m\), and let \(K\) rotate the \(q\) phases positively within each block. Put \((i,f)M=(i m_f,f)\) for permutations \(m_0,\dots,m_{q-1}\) of the blocks, and define \(V=K^{-1}M\). Directly, \(K'=M^{-1}KM\). All sites are fixed by \(J\) except on phase \(q-1\); there they form one numerical cycle. Hence every \(m_f\)-cycle at \(f<q-1\) gives a simultaneous private relator on the common generators \(h_i\).

The restriction of \(FK'^{-1}\) to internal phase \(f\) is \(m_{f+1}^{-1}m_f\), and the last-phase restriction is \(C m_0^{-1}m_{q-1}\). Since \(|K|=n-m\), the necessary and sufficient joint planarity test becomes
\[
  \sum_{f=0}^{q-2}|m_{f+1}^{-1}m_f|+|C m_0^{-1}m_{q-1}| =m-1 .
\]
Write \(\delta_0=1,\ldots,\delta_s=C^{-1}\) for an arbitrary geodesic with possible jumps of length greater than one. Start the list \(m_f\) with \(\pi\), append **two copies** of \(\pi\delta_j\) for each \(j=1,\ldots,s\), and append a final \(\pi C^{-1}\). The test holds, and the \(K'\) permutation, as a permutation of the actual sheets, is independent of \(\pi\). Thus all these choices share the same based port chart. If there are multiple copies of a word one may retain only one.

To see square-root existence, \(VF=K^{-1}MF\) fixes the phases and acts on them by \(m_0,\ldots,m_{q-2},m_{q-1}C\), in a cyclic order. The last entry equals \(\pi\), so each listed permutation occurs with even multiplicity. Interleaving equal cycles in pairs gives an explicit \(D\). Other square roots, including internal roots on odd cycles, are allowed. The role-marked ordinary table recovers \(K,A,D\) and hence \(V,M,F\). An origin in the \(F\) order identifies its sheet addresses and reads \(\pi\).

There is additional freedom beyond unshifted layers. Let \(S\) be any permutation adding \(r_i\) modulo \(q\) to the phase at block \(i\), and replace \(M\) by \(SM\). Since \(S\) centralizes \(K\), the actual \(K'\) and all three based joint generators are unchanged. The positive band successor on sites now has the explicit form
\[
  (i,f)\longmapsto(i m_{f+r_i},f+r_i).
\]
Every orbit avoiding phase \(q-1\) is again private. Square-root existence must be checked for the changed \(VF\). The cycle criterion is even multiplicity of every even cycle length.

## Group on the heights of an unshifted geodesic

Let \(W(\rho)\) denote the set of cyclic products of the \(h_i\) on the cycles of \(\rho\). For a full geodesic through all \(m-1\) elementary transpositions, the group on the heights after the private relations just constructed is free of rank
\[
       g=\frac{m+1-c(\pi)-c(\pi C^{-1})}{2}.
\]
For a geodesic with jumps there is an exact component formula. Set \(a_j=\pi\delta_j\), \(t_j=\delta_{j-1}^{-1}\delta_j\) for \(j\ge1\). Form a graph with bottom vertices for cycles of \(a_0\), top vertices for cycles of \(a_s\), and at stage \(j\) a vertex for each orbit \(B\) of \(\langle a_{j-1},t_j\rangle\). Each cycle of \(a_j\) connects its two incident stages or end disks. At \((j,B)\) set
\[
  2g_{j,B}=2+|B|-c_B(a_{j-1})-c_B(t_j)-c_B(a_j).
\]
Here the restricted cycle counts include fixed points. The height group is the free product of the closed orientable surface groups of genera \(g_{j,B}\) and the free group of rank \(b_1\) of this connected incidence graph.

A direct way to verify the formula uses the permutation surface. Take the connected sphere cover with branch tuple \(a_0,t_1,\ldots,t_s,a_s^{-1}\). Its transitivity follows from the full product \(t_1\cdots t_s=C^{-1}\). The disk containing just the \(t_j\) values lifts to a connected surface with Euler characteristic \(m-\sum |t_j|=1\) and one boundary circle, hence a disk. Collapse this lifted disk to a point. In the complementary base disk, cut along an arc between the other two branch values. The lifted dual graph has a single vertex and one oriented edge for each strand of this arc. Call the edge generators \(h_i\). The endpoint relations read \(W(a_0), W(a_s)\), using consistent orientation or its inverse. A loop around the first endpoint and the first \(j\) interior branch values crosses the arc once per lap and its sheet return is \(a_j\). Its lifted circles consequently read \(W(a_j)\). These loops can be taken nested. This identifies the presentation \(\langle h_i\mid W(a_j)\ (0\le j\le s)\rangle\) with the surface group modulo the indicated level circles.

Between adjacent circles the base annulus contains a single branch value with permutation \(t_j\). A component over this annulus has sheets \(B\), Euler characteristic \(-(|B|-c_B(t_j))\), and \(c_B(a_{j-1})+c_B(a_j)\) boundary components. Capping them gives exactly \(g_{j,B}\) above. Killing all level circles gives the asserted free product by van Kampen. If \(t_j\) is a transposition, each nontrivial annular component affected by it is a pair of pants and the remaining components are annuli. All the \(g_{j,B}\) then vanish. The total closed genus is \(g\) by the branch cycle count, hence the graph has rank \(g\). This computes only the group on the height letters.

## Exact contribution of the states

In the doubled unshifted construction each \(D^2\)-orbit projects, in order with its full multiplicity, to a cycle of one of \(a_0,\dots,a_s\). The additional last-phase term \(m_{q-1}C\) is \(a_0\). Thus the positive product of the heights on every such orbit has already been set to one. Within the height group choose a prefix \(L_i\) at each site so that \(L_{iD^2}=L_i h_{iD^2}\). This is consistent independently on each orbit. Replace the native state by
\[
               Z_i=L_i z_i L_{iD^{-1}}^{-1}.
\]
Then \(L_{iD}=L_{iD^{-1}}h_{iD}\) turns the native recurrence exactly into \(Z_{iD}=Z_i^{-1}\). The substitution is reversible over the height group. Each even \(D\)-cycle now gives an independent infinite cyclic factor and each odd \(D\)-cycle an independent factor of order two. Their free product with the computed height group is the **full native group after the private caps**. This holds for any chosen square root \(D\), including square roots pairing arbitrary cycles of the same length.

## Two independent chains and sparse realization

There is a way to place two independently chosen geodesic families, and to charge only for the selected words. Let \(u_f,v_f\) specify two simultaneous paths, each monotone from \(1\) to \(C^{-1}\), allowing repeated stages. The source block \(i\) occupies position \((i u_f,f)\) in phase \(f\), while target block \(j\) occupies \((j v_f,f)\). Let \(K\) advance phases within source blocks and let \(M\) carry each \((i u_f,f)\) to \((i\pi v_f,f)\). Its conjugate \(K'=M^{-1}KM\) advances phases within target blocks. Each is oriented noncrossing by the same single-chain length calculation. On successive equal source stages \(u_f=u_{f+1}\), all sites on phase \(f\) are fixed by \(J\). The private relators on that phase are exactly
\[
                     W(\pi v_f u_f^{-1})
\]
in source-block names. In particular one may first run a complete target chain with \(u=1\) and then a complete source chain with \(v=C^{-1}\). The second sequence of relative positions, read backwards, is any prescribed second geodesic from \(1\) to \(C^{-1}\): the change \(u\mapsto C^{-1}u^{-1}\) is an isometry reversing the endpoints on the interval. More general interleavings change either side at intermediate stages.

Here is an explicit material cost bound. At each chosen stage put two consecutive copies with the same \(u,v\). Retain a selection of cycles of \(\pi v u^{-1}\) on both copies, at matching numerical addresses. Take a full marked double stage at \(u=v=1\) to name every block and read the source-to-target permutation. This selects an \(M\)-invariant set \(S\). Restrict \(M\) to \(S\), and in \(F,K,K'\) delete the omitted sites from the cyclic orders of their cycles. The identity \(K'|_S=(M|_S)^{-1}(K|_S)(M|_S)\) holds because deletion commutes with conjugation by a permutation preserving \(S\). Each induced partition is still noncrossing in the induced numerical order. At a kept site of a first copy, the common numerical and source-block successor is its retained adjacent duplicate. Its \(J\)-cycle therefore remains a singleton. Its \(M\)-orbit and all the selected height names persist. After this deletion the raw square-root condition need not hold.

To repair it, put two identical copies of the retained chart in consecutive intervals of a new numerical circle and append one singleton site. Give that site trivial \(K,M,V\), and use the disjoint copies of those permutations elsewhere. Both source and target partitions stay noncrossing. Start with the two old numerical cycles and the isolated numerical singleton. Joining them end to end in this order merges two copies of the same \(VF\)-cycle of length \(l\), together with the singleton, into one cycle of length \(2l+1\). Every other old \(VF\)-cycle occurs twice. The square-root criterion now always holds. The common successors of the first-copy sites remain unchanged, including at the last block, since the duplicate immediately follows its first copy. Hence all the retained curves still occupy two-port disks. Each disjoint copy has its own heights.

If the total length of the desired occurrence lists is \(L\), the native material chart including a full landmark phase and the selected caps has size \(O(m+L)\), independently of the number and spacing of intermediate stages in the unsparsified paths. One may leave out all unselected cap curves even on the full landmark phase. For counting rooted charts after deletion the two induced noncrossing partitions and all finite-palette marks account for at most \(\exp(O(m+L))\) choices. This accounts for differing numerical sheet layouts across inputs. Solving the full native presentation after sparse deletion still requires checking the \(VF\)-cycle products of the resulting chart; the unconditional state splitting in the preceding section was for the complete doubled, unshifted family.

There is a direct restriction on using only very short comparisons. A fixed site of \(M\) witnesses the intersection of its source block with its designated target block. Marking such sites therefore reveals every corresponding pair from the two noncrossing partitions. For private bigons mark the union \(S_2\) of their sites. On \(S_2\), \(M^2=1\), so \(M\) interchanges both induced rotations \(K|_{S_2},K'|_{S_2}\) by conjugation. On a connected component of those two rotations its target and the image of one site determine the whole action, by following rotation words. Thus factorial freedom in the bigon subsystem requires permuting disconnected components. In two components exchanged by \(M\), assign \(+1\) to all source-block heights on the first and \(-1\) to those on the second. Every selected bigon from that pair sums to zero. No source cycle meets two components of these restricted rotations: its selected sites are together in one induced cycle. These independent integer characters survive the bigon relations. Longer private words and actual native state equations can couple the components.

[Verifier for the joint Euler count, square roots, and simultaneous positive orbit turns](verify_geodesic_height_layers.py)
