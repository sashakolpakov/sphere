# Reusable vertex labels in two entirely crossed banks

Let \(L,R\) be two connected, directed bipartite plane graphs with \(m\) edges in each. All edges are oriented from black to white. Number their edges independently. Match each edge of \(L\) to an edge of \(R\) by a bijection \(\sigma\) preserving its direction. Write \(Q\) for the common edge quotient. A separate length-two path between two already identified ends, paired to itself, can join the banks without changing the cone group. This is the [one-separator construction](a-universal-paired-edge-map-with-one-separator.md) with no internal pairs left in either bank. Assume that both endpoint track maps are planar and that
\[
              H_1(L;\mathbb F_2)\oplus H_1(R;\mathbb F_2)
                        \longrightarrow H_1(Q;\mathbb F_2)
\]
is onto. These are necessary conditions for a successful sphere registration.

Put \(g=\#\{\text{black vertices of }L\}\) and \(h=\#\{\text{white vertices of }R\}\). Then the number of named registrations passing the two conditions is at most
\[
                         e^{O(m)}\,g!h!,
\]
with an absolute constant independent of all degrees. One may instead use the number of white vertices of \(L\) and black vertices of \(R\). In particular, even a growing collection of reusable hubs costs only an exponential count when \((g+h)\log(g+h+1)=O(m)\).

### Transitivity across the opposite endpoints

Make a second bipartite graph \(K\) whose vertices are the **white vertices of \(L\)** and **black vertices of \(R\)**. Each matched pair supplies an edge between its two specified endpoints. This differs from the two track maps, which connect vertices of the same original colour across the two banks. The graph \(K\) must be connected.

Indeed, for a component \(C\) of \(K\) put \(u_C=1\) on its matched edges and zero elsewhere, as a cochain on \(Q\). Its pullback to \(L\) is exact: take zero at every black vertex, and one at the white vertices of \(C\). On \(R\) instead take zero at every white vertex, and one at the black vertices of \(C\). By the assumed homology surjection there is a potential on \(Q\) inducing \(u_C\). Connectedness of \(L\) makes its pulled-back potential unique up to a single additive constant, so it is constant on all black vertices. Connectedness of \(R\) forces the corresponding constant on all white vertices. Every quotient vertex has representatives in both banks. Thus \(u_C\) is constant on all edges, which forces \(C=K\). Exchanging both endpoint colours proves transitivity of the other opposite-endpoint graph too.

### Counting

Record the black endpoint track, a planar ribbon graph on the \(g\) black vertices of \(L\) and the black vertices of \(R\), with matched pairs as edges. Its unlabelled oriented rooted component list has exponential inventory on \(m\) edges, including vertex-side marks and component sizes. Assign to its \(g\) left vertices their names from \(L\), at cost at most \(g!\), and select a cyclic origin on each. The origins cost at most \(\prod\deg(v)\le 2^m\). The known rotation in \(L\) now names every edge in this track. Thus the transported permutation of rotations at the black vertices of \(R\) on the named left edge set has at most \(e^{O(m)}g!\) possibilities. Inversions arising from the endpoint rotation convention are fixed. In the same way the planar white track gives at most \(e^{O(m)}h!\) choices for the transported white rotation of \(L\) on named right edges.

For the two recorded permutations, any remaining \(\sigma\) must simultaneously transport the white rotation of \(L\) and the black rotation of \(R\) between the two named sets, since the original rotations are fixed at their respective shores. Their joint orbits on either set are exactly the edge sets of the components of \(K\). A simultaneous isomorphism of two transitive permutation pairs is determined by one edge image. Hence at most \(m\) registrations remain, giving the stated bound.

### Relevance to the unrestricted count

A dipole-free sphere crystallization has all four vertex links connected as coloured residues. Applying the [two-bank conversion](a-universal-paired-edge-map-with-one-separator.md) directly to that coloured graph leaves just the final bridge pair: both old banks are connected and every other pairing crosses. Its finite tetrahedral signs suffice for recovery even without rank flags, with only exponential marking loss. By the [per-seed dipole expansion bound](../positive-dipole-descendants.md), superexponential growth of all sphere triangulations would force it already among these entirely crossed registrations. A uniform exponential registration bound for the class would give the unrestricted exponential bound because the two plane banks themselves have exponential inventory at linear size. The hub estimate only establishes this in its stated range.
