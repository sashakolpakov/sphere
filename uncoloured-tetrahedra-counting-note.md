# An upper bound for uncoloured tetrahedral manifold gluings

The sharp bound for the same face-pairing model is \(\log U_N=(N/3)\log N+O(N)\), with \(U_{N,V}\le C^N N^{(N-V)/3}\) at prescribed vertex count. The elementary cycle-packing proof below gives an earlier, coarser estimate. [Sharp all-manifold count](sharp-multiscale-planar-links.md)

Let \(U_N\) count connected, unlabelled triangulations of closed 3-manifolds formed by pairing all triangular faces of \(N\) abstract tetrahedra. The two face occurrences of each pair are distinct and the gluing is any affine bijection. Distinct faces of the same tetrahedron may be paired. We allow either orientability and take combinatorial isomorphism as the equivalence.

The following argument gives
\[
 U_N\le \exp(O(N))\,N^{12N/13}.
\]
The constant arises from a coarse packing estimate. The historical priority of this packing argument has not been established. Chapuy and Perarnau explicitly discuss seeking a saving of the form \(N^{(1-\epsilon)N}\) for uncoloured triangulations, following a short-cycle argument of Dunfield and Thurston. [Chapuy–Perarnau, §1.2](https://arxiv.org/pdf/1807.01022#page=3) · [Dunfield–Thurston, §2](https://arxiv.org/pdf/math/0502567#page=8)

## A necessary condition on the dual multigraph

Write \(E,V\) for the numbers of edges and vertices. Euler characteristic gives \(E=N+V\ge N\). Form a simple graph on these \(E\) edge classes by joining distinct classes that lie in a common triangular face. Each of the \(2N\) faces contributes at most three pairs. A graph on \(v\) vertices with \(e\) edges has an independent set of size at least \(v^2/(v+2e)\). To see this, order the vertices randomly and keep each vertex preceding all of its neighbours. Its chance of being kept is \(1/(1+\deg v)\), and Cauchy–Schwarz gives the claim.

Here we obtain at least \(E^2/(E+12N)\ge N/13\) selected primal edge classes. Walk around each selected edge in the dual graph. This gives a closed nonbacktracking walk because entry and exit in each tetrahedron use different face occurrences. Its support contains a simple cycle, allowing a loop or a two-edge cycle. The selected edge classes have no triangular face in common. Hence their dual cycles are edge-disjoint, even when they share dual vertices.

## Counting witnesses in a random pairing

Give each of \(N\) labelled vertices four labelled slots and pair the \(4N\) slots uniformly. Put \(k=\lceil N/13\rceil\). An ordered list of \(k\) edge-disjoint cycles uses \(L\le2N\) edges. Encode their lengths, a starting point and traversal for each cycle, and hence a sequence of \(L\) vertices with an ordered pair of distinct slots at each visit. For a fixed length list there are at most \((12N)^L\) choices of the vertex and slot data. Over all \(L\) there are at most \(2^{O(N)}\) length lists. Discard encodings reusing a slot.

The probability of \(L\) prescribed matching pairs is
\[
 \left(\prod_{j=0}^{L-1}(4N-2j-1)\right)^{-1}
 \le (e/(2N))^L .
\]
Indeed, the geometric mean of the first \(L\) descending factors is at least that of all \(2N\), whose product is at least \((2N)!\). Summing gives at most \(\exp(O(N))\) expected ordered encodings. Each unordered witness has at least \(k!\) encodings from the cycle orderings alone. The probability that the dual graph admits a witness is therefore at most \(\exp(O(N))/k!\).

## Forgetting labels

The number of fully labelled pairings including face maps is \((4N-1)!!\,6^{2N}\). The witness condition is independent of the six choices of each face map. Multiply the labelled count by the probability bound. The group of relabellings has order \(24^N N!\). An automorphism of a connected gluing fixing a complete flag fixes its entire framed tetrahedron and then propagates across all faces. Hence the automorphism group has order at most \(24N\). Each class contributes at least \(24^N N!/(24N)\) labelled gluings. Consequently
\[
 U_N\le
 \frac{24N(4N-1)!!\,6^{2N}}{24^N N!}
 \frac{\exp(O(N))}{\lceil N/13\rceil!}
 =\exp(O(N))\,N^{12N/13}.
\]

More generally \(E\ge\delta N\) forces at least \(\delta^2N/(\delta+12)\) edge-disjoint cycles. For orientable gluings the identity \(\sum_v g(L_v)=N+V-E\), where \(L_v\) is the compact vertex link, relates this estimate to enumeration by singularity type.
