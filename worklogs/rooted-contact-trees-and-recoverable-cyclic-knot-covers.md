# Rooted contact trees and sphere surgery retaining a cyclic contact graph

In the [fixed six-plat knot construction](positive-genus-sphere-covers-of-one-fixed-hyperbolic-knot.md), allow a connected bipartite contact multigraph with nine cyclically ordered slots per vertex. Each edge occupies a different slot at each end. Distinguish one edge, from source to sink. Write \(c_{m,j}\) for the number of the resulting unbased actions on \(m\) modules with contact cycle rank \(j\). For even \(m\ge4\) these are full symmetric covers of the fixed hyperbolic knot of degree \(26m+4-j\) with total space \(\#^j(S^1\times S^2)\).

The sphere stratum has exactly
\[
 c_{m,0}=\frac{2}{m}\binom{8m}{m-2}.
\]
With \(A=8^8/7^7\), its order is \(A^m m^{-3/2}\). The whole one-handle stratum has \(c_{m,1}\sim A^m/4\). Every member of that stratum admits a surgery to an actual sphere of size \(O(m)\) retaining its decorated contact graph. The same construction applies simultaneously to edge-disjoint contact cycles. At sparse positive surplus the full contact inventory before surgery satisfies
\[
 \log c_{m,j}=m\log A+j\log m+
 O\!\left(\log(m+1)+j\log\frac{em}{j}\right)
 \qquad (1\le j\le (m-5)/4).
\]
In particular the error is \(o(m)\) when \(j=o(m)\). This identifies the entropy requiring cancellation in the factorial examples.

## Recovering all nine slots and the root

The single extra tripod of the knot construction is recognizable. Its centre is the unique sheet outside the eighteen-edge \(AB\) cycles incident to all three colours. From this centre follow \(B,C,B\) to the distinguished joint in its sink, then \(C\) to the distinguished source. The eighteen-cycles are the modules. The \(C\)-edges directly between them are exactly the contacts. The rooted bipartition gives the source and sink roles everywhere. Read the contact slots in the cyclic order given by \(BA\) on the centres of a source or on the joints of a sink. A slot origin can be changed only by a rotation. Conversely every isomorphism of these rooted bipartite slot graphs extends over the cycles, unused leaves and marked tripod. A slot-graph automorphism fixing the distinguished edge is the identity. Its fixed end slots determine all slots of the two incident vertices, and this propagates across the connected graph.

Degree up to nine and parallel contacts preserve the cover proof. In the \(BC\) graph the two-edge path at a source is used only at its leaf end and the path at a sink only at its joint end. Each weld therefore connects two previously distinct paths and no constituent participates twice. The tripod extends only the selected path to length six. The \(AB\) cycles, isolated tripod \(A\)-leaf and seven-cycle argument are as in the fixed-knot proof. After pruning, all contacts on an eighteen-cycle lie at the same parity, so its intervening parallel meridian twists cancel. Cutting the co-cores at the non-tree contacts leaves all the original module twists. One \(A\) co-core per cycle cancels these after cutting. These arguments use distinct sites and bipartiteness, allowing repeated pairs of modules. The even parity of \(m\) is needed for full symmetric monodromy.

## Exact inventories

Cut the distinguished edge of a contact tree. Each of the two rooted endpoints has eight remaining individually ordered slots, each empty or occupied by one rooted subtree. Rooting an incoming edge chooses the origin at every new vertex. If \(T=z(1+T)^8\), the ordered source and sink halves have series \(T^2\). Lagrange inversion gives the sphere count above. A fixed triangulation of the knot pair with \(q\) tetrahedra lifts to size \(q(26m+4)\), and propagation from one flag bounds the number of inequivalent sphere covers over a single unmarked triangulation by \(24q\).

More generally set
\[
 Z(x,y,t)=\sum_{a,b,e\ge0}
   \binom{9a}{e}\binom{9b}{e}e!\,\frac{x^a y^b}{a!b!}t^e,
 \qquad e_0=m-1+j .
\]
Label the vertices on the two shores and give every vertex an absolute slot zero. The summand chooses and matches the occupied slots. Connected components give the logarithm by the labelled exponential formula. Pointing any of the \(e_0\) edges kills all automorphisms after forgetting labels and absolute slot origins, as proved above. Thus
\[
 c_{m,j}=\frac{e_0}{9^m}\sum_{a+b=m}[x^ay^bt^{e_0}]\log Z(x,y,t).
\]
The formula counts the indicated family. The fixed knot may have additional actions.

For one handle the core has even length \(k\ge2\), including a double edge when \(k=2\). With an oriented incoming cycle edge as origin there are eight choices of outgoing slot and seven other slots for trees. One traversed cycle vertex contributes \(U=8z(1+T)^7=8T/(1+T)\). A source start and direction give \(k\) traversals. Counting with reciprocal automorphism weight first gives \(U^k/k\), since fixing this traversal trivializes automorphisms, also on a double edge. Pointing one of the \(m\) graph edges now gives the rooted count. Lagrange inversion yields
\[
 c_{m,1}(k)=\frac{m}{k}[z^m]U^k
       =8^k\binom{8m-k-1}{m-k}.
\]
In particular there are already \(64\binom{8m-3}{m-2}\) records needing surgery around just two adjacent modules. Summing over positive even \(k\) gives \(c_{m,1}\). To see the asymptotic, divide each summand by \(w_0=\binom{8m-1}{m}\). The ratio is \(8^k(m)_k/(8m-1)_k\) with falling factorials. For \(k/\sqrt m\to x\) its logarithm tends to \(-7x^2/16\) by expanding the factors. For \(i\ge1\) each factor \(8(m-i)/(8m-1-i)\le\exp(-(7i-1)/(8m))\), giving a summable Gaussian tail after rescaling. The even-index Riemann sum is asymptotic to \(\sqrt{\pi m/7}\), and Stirling gives \(w_0\sim A^m\sqrt{7/(16\pi m)}\). Their product is \(A^m/4\).

For the sparse estimate, delete \(j\) edges outside a spanning tree containing the root. The rooted tree determines all candidate slots. The deleted edges have at most \(\binom{9m}{j}^2 j!\) reconstructions per tree. For the lower estimate take the path gadget of the fixed-knot proof on \(4j+4\) modules. Match its first \(j\) internal sources to its last \(j\) internal sinks, reserving slots 0 and 1 for the path and slot 4 for the extra contact at each trivalent module. Attach the first path endpoint, a source, to any rooted tree on the remaining \(m-4j-4\) vertices. Make this joining edge the distinguished contact. Deleting it identifies the path gadget on the source side. Its unique adjacent pair of slots at every trivalent node identifies the path contacts, and its first endpoint is fixed. This recovers the permutation and the entire rooted tree independently. Hence \(c_{m,j}\ge j![z^{m-4j-4}]T\). The two bounds, Stirling and \([z^t]T=\binom{8t}{t-1}/t\) imply the stated uniform error.

## A sphere carrying the complete one-handle record

Keep a marked copy of the three-coloured sheet spine in the top tangle handlebody of the covered manifold. The spine has constant-size sheet-ball and transposition-tube templates, with one of finitely many configurations at each sheet. The braid is fixed. Cutting the base into fixed tangle and braid pieces and lifting their charts therefore gives \(O(m)\) tetrahedra, including the marked spine and the whole other handlebody. These charts need not equal the initially chosen \(q\)-tetrahedron mesh.

Choose one contact on the unique cycle of the contact graph. Its top co-core doubles to a nonseparating sphere; after cutting and capping, the old proof identifies the result as \(S^3\). In the top handlebody, follow the cycle once along its \(C\)-contacts, taking a simple segment of the eighteen-cycle inside each visited module between the designated sites. This gives an embedded loop in the spine. Choose a parallel loop disjoint from the entire marked spine, using one parallel lane in each tube and small off-spine arcs inside the sheet balls. It crosses the specified co-core once and hence its doubled sphere once. The loop and its tube use \(O(k)\) additional local cells. The output markings keep the original spine, including the distinguished tripod.

In the exterior of that loop its meridian bounds the punctured belt sphere. Filling back with the original solid torus thus preserves the exterior fundamental group, which is infinite cyclic. A push-off of the loop maps to a generator because the algebraic intersection with the belt is one. Filling with this push-off as meridian kills the group, so the result is \(S^3\) by Poincaré. The push-off may use the framing of the parallel lane. A longitudinal product chart on the tube with one bounded-size cross section per visited template has \(O(k)\) cells on its boundary. To fill along the push-off, attach a two-handle along its charted annulus using a coned \(O(k)\)-gon times an interval. Cap the resulting triangulated sphere by coning. The surgery has additive size \(O(k)\) and preserves the entire marked sheet graph. Bounded edge-role marks recover it. If unmarked outputs with an exact inverse are desired, use the [finite-colour subdivision of the matching surgery](expanding-matchings-and-recoverable-sphere-surgery.md#recovering-the-action-after-surgery), at a uniform constant-factor total cost.

More generally, suppose \(G\) is a cactus, so its \(j\) simple cycles are edge-disjoint, with parallel-edge cycles allowed. Delete one edge of each cycle to get a spanning tree, giving \(j\) disjoint doubled co-core spheres with simply connected cut complement. Take a loop for each cycle as above. At a shared module only boundedly many visits are possible because it has nine slots. Use disjoint parallel lanes through each sheet tube and resolve all arcs disjointly inside its sheet balls, away from the protected graph. In a three-ball this is possible by general position, with a bounded list of local port pairings and hence bounded local chart cost. No loop visits a selected contact belonging to another cycle. Every belt punctures once and bounds its meridian in the link exterior. The longitudinal push-offs normally generate its free group because the cut complement is simply connected and each crosses just its own belt. Filling them all gives an actual sphere retaining the whole contact graph; its size is \(O(m)\) since cycle lengths sum to at most the number of edges. Overlapping cycles in the general factorial stratum need a new cost or cancellation argument.

[Independent labelled-component arithmetic check](verify_fixed_knot_contact_inventory.py)
