# Two recoverable cyclic orders and their sphere test

Two cyclic registers can retain an arbitrary permutation in an unmarked return diagram at linear cost. In the family below there is an exact test for which permutations give spheres. It identifies where the available sphere multiplicity is lost even though the permutation itself is recovered.

Take even \(m\ge2\), any permutation \(\pi\) on \(1,\ldots,m\), and sheets \(o,a_i,b_i,c_i\). Use permutations
\[
 r=(o\ a_1\ \cdots\ a_m)\prod_i(b_{\pi(i)}\ c_i),
 \qquad
 g=(o\ b_1\ \cdots\ b_m)\prod_i(a_i\ c_i).
\]
The two odd returns intersect just at \(o\), which is intrinsic. Following their directed cycles gives both ordered lists. The green transposition on \(a_i\) followed by the red transposition on \(c_i\) leads to \(b_{\pi(i)}\). Thus all \(m!\) inputs give different simultaneous conjugacy classes, without a root or a sheet naming. The native parity double uses \(6m+2\) tetrahedra. Forgetting all its colours and its involution costs at most polynomial multiplicity by the [finite-group criterion](two-odd-returns-and-a-finite-group-test-for-sphere-doubles.md).

Contract each path \(a_i,c_i,b_{\pi(i)}\) to a station \(i\), retaining \(o=0\). Write \(s=m+1\), \(\alpha=(0\ 1\ \cdots\ m)\), and let \(\beta\) be the green long cycle in the contracted names. The sphere test is
\[
         c(\alpha\beta)+c(\alpha\beta^{-1})=s+1,
\]
where \(c\) includes fixed points. It decides the topology for every size without sphere recognition.

In the signed graph presentation the two opposing arrows in each internal transposition form an ordinary bigon. Eliminating one arrow with each bigon leaves the tree \(a_i-c_i-b_{\pi(i)}\) at each station. The two mixed walks follow this tree to connect red to green or green to red. Contracting the trees gives precisely the two mixed return systems for \(\alpha,\beta\). The two odd monochromatic attaching words retain their squares, since their oriented loops traverse only their respective outer station lists. Consequently the squared-relator group is the same before and after contraction.

On the \(s\) contracted sheets let \(\Sigma\) be the surface consisting of just the two mixed disk families. Each old graph edge occurs in both families, and the link at every sheet is a four-cycle. It has Euler characteristic \(c(\alpha\beta)+c(\alpha\beta^{-1})-s\). If this is one, \(\Sigma\) is a projective plane. The parity double of \(\Sigma\) is connected (either odd cycle witnesses this) and has Euler characteristic two. It is therefore a sphere. Adding the lifted single-colour disks keeps its group trivial, proving sufficiency for the native sphere double.

For necessity observe that both remaining relators on the contracted sheets are squares, so they vanish on abelianizing modulo two. Thus \(\dim H_1(Q;\mathbb F_2)=\dim H_1(\Sigma;\mathbb F_2)=2-\chi(\Sigma)\). A sphere double has \(Q=C_2\), forcing \(\chi(\Sigma)=1\).

This criterion is a geodesic equality for transposition distance on \(S_s\). Writing \(d(\sigma,\rho)=s-c(\sigma^{-1}\rho)\), it says that \(\beta\) lies on a shortest path between \(\alpha\) and \(\alpha^{-1}\), since \(\alpha^{-2}\) is a full cycle for odd \(s\). It also gives a direct planar construction of the successful inputs. On \(\Sigma=\mathbb{RP}^2\), the red and green walks are simple curves meeting transversely at the \(s\) stations, once at each station. Both are one-sided: two closed curves having odd mod-two intersection on the projective plane both represent its nonzero homology class. Cutting the red curve gives a disk with \(2s\) boundary stations in two copies of the same cyclic order, paired at opposite positions. The green curve becomes a noncrossing perfect matching of their occurrences. Its union with the opposite-position pairing is connected because the green curve had one component. A matching, a starting occurrence and a green traversal direction recover \(\beta\), by reading the green order after the boundary identification. Thus the successful registered sector is at most exponential (even a bound \(4s\,\mathrm{Cat}_s\) suffices). This loss is a topological restriction on the two orders. It persists when their entire relative permutation is archived in physical paths.

For a local implementation start with \(m=0\). Inserting a pair of consecutive red stations and a pair of consecutive green stations, with the two new matching paths either parallel or reversed in these orders, uses the [odd-core joining operation](two-odd-returns-and-a-finite-group-test-for-sphere-doubles.md#reusing-an-old-overlap) with a seven-sheet donor. The donor is the displayed diagram at \(m=2\), which satisfies the sphere test in both orders. At coincident positive and negative mixed labels the new diagram is a sphere record. Later insertions on the two principal cycles preserve all previous transverse matching paths. This gives an all-depth register that retains the two orders and their pointwise correspondence. Further freedom would need a construction whose sphere test permits more such correspondences.

## A superexponential supply with a sublinear number of missing relations

For the two registers define the excess
\[
 b=s+1-c(\alpha\beta)-c(\alpha\beta^{-1})
   =d(\alpha,\beta)+d(\beta,\alpha^{-1})-d(\alpha,\alpha^{-1}).
\]
This is the **exact minimum number of extra group relators** required to give the quotient \(C_2\) while preserving arrow parity. The lower bound follows since the mod-two abelianization has rank \(b+1\) and each relator removes at most one dimension. For the upper bound, \(b\) is even by the parity of transposition distance. The surface has Euler characteristic \(1-b\) and is nonorientable, since this characteristic is odd. It is a projective plane with \(b/2\) orientable handles. Its orientation character agrees with arrow parity: give the four directed germs at every vertex the reference cyclic order (red out, green out, red in, green in); following a positive mixed face, its two turn types alternate their agreement with this reference, across every physical edge. This computes the orientation character on the whole graph. [Detailed orientation calculation](mixed-corner-and-parallel-edge-repairs-of-return-dessins.md#a-separate-case-covered-by-the-orientation-double)

In the usual surface presentation the crosscap generator has odd parity, the two generators on each orientable handle have even parity, and the relator is the crosscap square times the product of the handle commutators. Kill the two generators on each handle. This leaves \(C_2\); the two old odd-return squares automatically hold in that quotient. This proves sufficiency with exactly \(b\) relations. These are abstract words in the old graph. Realizing them by sphere-producing modifications with controlled size and a counting inverse is an additional geometric problem.

In this diagram each individual axis is characteristic. Orient the positive mixed disks by their walks in \(r,g\), and the negative ones by their walks in \(r,g^{-1}\). Along every green edge the two induced boundary orientations cancel; they agree along every red edge. Hence cutting the red axis gives an orientable surface. Reversing all negative disk orientations exchanges the roles of the axes. Each axis is one-sided (its arrow length is odd), so each cut surface is connected of genus \(b/2\) with one boundary circle. The other axis becomes disjoint proper arcs cutting that surface into disks. This identifies the two surfaces in which extra same-colour curves would have to be routed.

Fix any slowly divergent \(f(s)=o(\log s)\), on odd sizes \(s\). Cut the cyclic order of \(\alpha\) into \(k=\lceil s f(s)/\log s\rceil\) prescribed nonempty consecutive blocks. Keep the order inside each block and take any cyclic order of the blocks as the new cycle \(\beta\). This gives exactly \((k-1)!\) different registered diagrams. Only block-ending arrows can differ between \(\alpha\) and \(\beta\), so \(d(\alpha,\beta)\le k-1\), and the triangle inequality gives \(b\le2(k-1)=o(s)\). Stirling gives
\[
 \log((k-1)!)=(1+o(1))s f(s).
\]
Thus an iterated-log surplus already occurs in **distinct** diagrams, with a sublinear number of missing normal relations and linear native size. The sphere members are precisely the zero-excess sector, already bounded by the disk-matching argument. A geometric repair costing \(O(s)+o(k\log k)\) in total, from which the block order is recoverable with at most exponentially many readings in the final size, would transfer this surplus to unmarked spheres. For example an additional cost \(k\,o(\log k)\) meets the threshold. The abstract count of relators alone gives no such cost.

## A sphere certificate with handles on the mixed surface

For a general odd diagram an even monochrome cycle can do more than subdivide a register. With \(E\) the span in \(H_1(\Sigma;\mathbb F_2)\) of the even monochromatic returns, the same calculation gives \(\dim H_1(Q;\mathbb F_2)=2-\chi(\Sigma)-\dim E\). Large genus is possible in a finite-group diagram if those even returns kill the additional classes. The following geometric sufficient condition tests the actual group.

Suppose some two-sided even red curves \(\rho_1,\ldots,\rho_h\) cut the mixed surface to a **connected** projective plane with \(2h\) open disks removed. Suppose there are even green returns \(\eta_1,\ldots,\eta_h\) for which \(\eta_i\) meets \(\rho_i\) transversely exactly once and is disjoint from \(\rho_j\) for \(j>i\). Then the parity double is \(S^3\). This allows arbitrary intersections with the earlier red curves and arbitrary further monochromatic returns.

Indeed, kill the red curves first. Van Kampen on the cut surface caps its \(2h\) boundary circles and gives one free stable letter \(t_j\) for each pair of reglued boundaries. Thus the group after these relations is \(C_2*F_h\). Crossing \(\rho_j\) in a based word uses \(t_j\) or its inverse, with paths on the connected cut surface used for basing. Each \(\eta_i\) eliminates \(t_i\) because it uses that letter exactly once and uses no later letter. The resulting group is \(C_2\), and the parity surjection ensures that imposing all remaining relators leaves \(C_2\). This gives a way to retain registrations on a mixed surface of arbitrarily large genus if the additional cancelling curves can be supplied within the tetrahedron budget. Their number and geometry are genuine costs in the registered family.

[Permutation and native sphere checks](verify_two_registered_cycle_doubles.py)
