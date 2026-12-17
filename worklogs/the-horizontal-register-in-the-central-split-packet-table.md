# The central coordinate remembers the entire packet permutation

The cyclic packet table has native group \(F_n\times\mathbb Z\) for every permutation \(\sigma\in S_n\). A regular level of its central coordinate contains a connected graph with \(2n\) vertices and \(3n-1\) edges. Three edge marks and one end of a path recover \(\sigma\) from this graph. Consequently at most \(C^n\) input permutations can give the planar orientable circle-product case, allowing arbitrary compatible rotations.

## The signed equations

Take \(n\ge2\), read station subscripts modulo \(2n\), and set \(\pi(2r)=2r\), \(\pi(2r+1)=2\sigma(r)+1\). Use the two squares
\[
   (L_{i+t},U_i,V_{\pi(i)+t},D_{i,t}),\qquad t=0,1,
\]
where \(D_{i,t}=P_{i+t}\) for even \(i\) and \(D_{i,t}=O_i\) for odd \(i\). Add the following digons.

- Consecutive even \(U\)'s in linear numerical order.
- \(P_{e+1},P_{e+2}\) for each even \(e\), including the pair at the cyclic seam.
- \(V_{e+1},U_e\) for each even \(e\).
- Consecutive even \(V\)'s in linear numerical order.

The first pole joins slots \(0,1\) and \(2,3\). The second joins \(1,2\) and \(3,0\). At a digon both poles exchange its sites. There is one first-pole component. Its \(L,U\) circle contains all \(L,U\), and the odd \(V\)'s meet it through the digons. Each even \(V\) meets its preceding odd \(V\) through an odd \(O\). The \(P\)'s are incident to \(V\)'s. The second pole has one \(U,V\) component and one other component for each odd \(i\), containing \(L_i,L_{i+1},O_i,P_i,P_{i+1}\).

Contract the material spanning tree formed by \(U_0\) and all odd \(L_i\). Orient material edges from the first pole to the second. The square equation is
\[
   D_{i,t}=L_{i+t}U_i^{-1}V_{\pi(i)+t}.
\]
The digons put \(U_{\rm even}=V_{\rm odd}=1\) and \(V_{\rm even}=H\). The even square rows put \(P_e=L_e H\) and \(P_{e+1}=1\). The cyclic \(P\)-digons then give \(P_{\rm even}=1\) and \(L_{\rm even}=H^{-1}\). The two odd rows give
\[
  O_i=U_i^{-1}=H^{-1}U_i^{-1}H.
\]
All eliminated symbols were defined by the displayed equations, and the remaining relations are precisely these \(n\) commutators. The native presentation is the direct product of the free group on the odd \(U_i\) with the infinite cyclic group on \(H\).

Marking the original square turns at each pole distinguishes the numerical \(L,U\) and \(V,U\) circles from the digons. A based direction at each gives its indices. The same material \(U_{2r+1}\) has its two incidences at positions \(2r+1\) and \(2\sigma(r)+1\). This gives an inverse in the full material table. [The corresponding open-table calculation](the-group-and-two-numbered-paths-of-the-split-odd-table.md)

## A regular level with three edge types

Take the circle coordinate \(\alpha\) sending every odd \(U_i\) to zero and \(H\) to one. Map all vertex balls to \(0\in\mathbb R/\mathbb Z\), every \(L_e\)-tube once negatively around the circle for even \(e\), and every \(V_e\)-tube once positively. All remaining tubes are constant. Every nonconstant relator disk has exactly two unit changes, of opposite sign around its boundary. Lift that boundary map into a unit interval, connect its two half-integral points by one arc and extend across the disk with this arc as regular level. Use the same map in the normal direction across the thickened disk. Before filling any boundary components, the half-integral level is a compact properly embedded surface consisting of a transverse disk for each nonconstant tube and a band for each nonconstant relator.

Write \(\ell_r,v_r\) for the level disks on \(L_{2r},V_{2r}\), with \(r\) modulo \(n\). The bands are exactly

| Original source | End disks | Number |
| --- | --- | ---: |
| Even station \(2r\), first square | \(\ell_r,v_r\) | \(n\) |
| Odd station \(2r+1\), second square | \(\ell_{r+1},v_{\sigma(r)+1}\) | \(n\) |
| Digon comparing consecutive even \(V\)'s | \(v_r,v_{r+1}\), \(0\le r<n-1\) | \(n-1\) |

The graph is connected. The marked path numbers the \(v\)'s from one end, the even square bands number all \(\ell\)'s, and the odd square bands read \(\sigma\), including the cyclic offset of one. Parallel bands carry their original type. This inverse uses the graph alone. Its rank is \(n\). Its level surface \(S\) is orientable in any orientable material thickening because a regular circle level is two-sided. Thus
\[
                       2g(S)+|\partial S|=n+1.
\]

Suppose the material manifold, after any spherical boundary caps, is the product of a connected planar surface with \(n+1\) boundary circles and a circle. For \(n\ge2\) the centre of its group is exactly the primitive circle factor. Each boundary torus therefore contains a loop evaluating to \(1\) or \(-1\) under \(\alpha\). Its map to the circle hits the half-integral value. Thus \(S\) has at least one boundary circle on each of those \(n+1\) tori. Spherical boundary components could only increase its number of boundary circles. The rank identity forces \(S\) to have genus zero.

The three-coloured graph and its path start then belong to a connected plane map with \(3n-1\) edges. Rooted plane maps with \(e\) edges have an exponential bound, also after assigning a bounded number of edge colours and choosing a path end. The inverse bounds the number of different permutations admitting this planar-product case by \(C^n\), uniformly over all local rotations. The same argument works whenever at least \(n+1\) boundary components have nonzero restricted \(\alpha\).
