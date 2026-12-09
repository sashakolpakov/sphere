# A fixed planar companion for a cyclic graph with an arbitrary matching

Let \(n\) be odd, index sites modulo \(n\), and let \(P\) be any involution with one fixed point. At site \(i\) give \(g\) the cycle \((x_i,S_i,y_i,X_i,T_i,Y_i)\). Give \(h\) the transpositions \((y_i,x_{i+1}),(Y_i,X_{P i})\) and the stem permutation \(\eta(S_i)=T_{P(i-1)},\ \eta(T_i)=S_{P i-1}\). Since \(\eta^2(S_i)=S_{i-2}\), the stems form one cycle. In the incidence graph of \(g,h\), the first transpositions subdivide the cycle of sites, and the second subdivide the directed matching edges, including the loop at the fixed point. The stems join the sites to a common vertex, two per site.

Put \(\tau=hg\) and \(k=\tau h\tau^{-1}\). The six images under \(\tau\), in the displayed order at \(i\), are \(T_{P(i-1)},x_{i+1},Y_{P i},S_{P i-1},X_{P i},y_{i-1}\). Thus \(k\) pairs \((S_i,y_i),(T_i,Y_i)\) at each site. Its remaining root cycle has successors \(x_i\mapsto X_{i-2}\), \(X_i\mapsto x_i\), independent of \(P\). In the companion incidence dessin each site has two spokes \(X_i,x_i\) consecutive at the common root, and two private digons with consecutive ends at that site. Draw each pair of spokes in its own root sector and each private digon in its site sector. This realizes the rotations \(g,k^{-1}\). One common noncrossing reference circle now works for every \(P\).

There are \(n(n-2)!!\) based extensions of the indicated form on the same \(6n\) slots. Indeed \(\tau(y_i)=Y_{P i}\) recovers the matching. The fixed pair \(g,k\) is jointly transitive, so its centralizer has at most \(6n\) elements. Forgetting the frame costs at most exponentially many choices and the six-layer construction has linear size. The full native group is \(C_2*C_2*F_{(n-1)/2}\), as proved below. Thus the factorial stock gives compatible planar links and a known full group. A sphere lower bound still requires changing that group while retaining countable terminal records. [Six-layer frame and exact quotient](fixed-link-dihedral-alignments.md)

## Arbitrary local continuations and their group

Take directed edges \(e\) in a graph with equal in- and outdegree at every vertex. Choose two permutations \(a,b\) of the edge slots, each sending an incoming edge to an outgoing edge at its head. Require the orbits of \(a^{-1}b\) to be the incoming stars of the vertices. Put \(x_e\) at the head and \(S_e,y_e\) at the tail. Define
\[
 g(x_e)=S_{be},\qquad g(S_e)=y_e,\qquad g(y_e)=x_{a^{-1}e}.
\]
Let \(h\) exchange \(x_e,y_e\) and act on the stems by any edge permutation \(\eta\). For \(\Delta=\eta b a\), the companion pairs \(y_e\) with \(S_{\Delta e}\), and its remaining rotation on the \(x\)-slots is \(\eta\). Indeed \(\tau(x_e)=S_{\eta b e},\tau(S_e)=x_e,\tau(y_e)=y_{a^{-1}e}\).

Write \(x_e,s_e,y_e\) also for the generators in the full presentation. Its three rows per edge read
\[
 s_{be}=s_{\eta b e}x_e,\qquad y_e=x_e s_e,\qquad
 x_{a^{-1}e}=y_{a^{-1}e}y_e .
\]
The last two give \(y_e=s_{a^{-1}e}^{-1}\) and \(x_e=s_{a^{-1}e}^{-1}s_e^{-1}\), with no further relations on the stems from these rows. Thus the exact remaining group whenever the companion rotations are admissible is
\[
 \left\langle s_e\ \middle|\ 
 s_{be}s_e=s_{\Delta a^{-1}e}s_{a^{-1}e}^{-1}
 \quad\text{for all }e\right\rangle .
\]
It maps onto \(C_2\) for every nonempty edge set by sending all stems to its nonidentity element.

For \(\eta=a^{-1}b^{-1}\) all companion pairs have adjacent ends \(S_e,y_e\). Deleting their private digons leaves two positive permutations \(a^{-1}b\) and \(a^{-1}b^{-1}\) on the \(x\)-indices; their difference is \(b^{-2}\). The group reduces to \(s_{be}=s_e^{-1}\). Each even cycle of \(b\) contributes an infinite cyclic free factor and each odd cycle contributes \(C_2\). In the cyclic graph above, \(b\) continues an original edge into the next edge of its own type, either around the site cycle or along the matching. This gives the stated full group.

With a cyclic list of directed permutations \(P_j\) on the same sites, the same rule applies when the three slots of each type follow their predecessor type at the black vertex. In this notation the root successor sends the incoming slot of type \(j\) at \(i\) to the incoming slot of type \(j+1\) at \(P_j^{-2}(i)\). This formula supplies the actual test on the common cyclic orders; arbitrary payload permutations need not pass it.

## Both vertex links of the covering manifold

In the [trefoil tunnel cover](trefoil-tunnel-permutation-covers.md) the vertex at the second closure arc has peripheral pair \(a,\Phi^3(a)^{-1}\). Here \(a=g^{-1},\ b=h^{-1},\ ab=\tau^{-1}\) and \(\Phi^3(a)=(ab)(aba^{-1})(ab)^{-1}\). Its sheet orbits are consequently those of \(g, v h v^{-1}\), where \(v=(g\tau)^{-1}\). Both original vertex links have total Euler characteristic \(c(g)+c(h)+c(g^{-1}k)-d\), where \(d\) is the number of sheets. Indeed the three branch edge germs at either vertex use the three edge meridians, up to conjugacy or inversion. This characteristic equals two when the first link is one sphere.

For the local-digon construction \(\eta=a^{-1}b^{-1}\), now writing \(a,b\) for the directed edge continuations above, the other incidence can be read at the original black sites. Since \(v=g^{-1}h^{-1}g^{-1}\) and \(g^{-1}\) preserves each black site, the new black site of an old white dart \(e'\) is the site of \(h^{-1}g^{-1}e'\). For \(x_e\) this is the head of \(ae\). For \(y_e\) it is the tail of \(\eta^{-1}e=ba e\), also the head of \(ae\). Hence each white transposition has both ends at one site. For \(S_e\) the new site is the tail of \(b^{-1}e\), the head of \(\eta e\). Each white stem cycle therefore reaches exactly the same set of black sites as its original companion cycle on the \(x\)-indices. This proves that the two endpoint links have the same component count whenever \(\Delta=1\).

In particular the six-slot factorial family has one sphere over each graph vertex. Capping gives a closed orientable three-manifold with the computed group \(C_2*C_2*F_{(n-1)/2}\). Prime decomposition, the free-product decomposition of its fundamental group, and geometrization identify it as two copies of \(\mathbb{RP}^3\) and \((n-1)/2\) copies of \(S^1\times S^2\) in connected sum. The tetrahedra of this actual branched cover still carry the matching via the fixed base-simplex marks used in the covering construction.
