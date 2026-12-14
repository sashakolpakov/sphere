# Reading a radial splice history at two opposite edges

A closed sphere can store a numerical position and a chronological position in the **same tetrahedron**. The inverse uses two distinguished true edges and a starting tetrahedron. The following native model also gives a way to measure the remaining cost on actual vertex links.

## The piece and the two readings

Join the circle \(C=(u,v,m,w,t,k)\) to the circle \(R=(a,b,x_0,\ldots,x_{D-1})\). The result is \(S^3\). Stellar subdivide \(tkab\) at \(h\). There are \(6D+15\) tetrahedra. In the resulting tetrahedron \(tkah\) the edges \(e=tk\) and \(f=ah\) are opposite. Use this tetrahedron as the starting occurrence in both cyclic links.

For a still unused \(s=x_i\) take the disk \(s*C\) and attach \(mva,mab,mwb\) along the path \(v,m,w\), followed by \(abh\) along \(ab\). Use the indicated true edges of these faces. The angular triangle at \(e\) is \(tks\). The angular triangle at \(f\) is \(abh\). Make the same disk in the constant donor with circular order \((a,b,D',s',E')\) and its own stellar subdivision. Cut both spheres on their disks and sew the doubled disks crosswise. Both opened manifolds are balls, so each such splice gives a sphere. The donor's \(tkah\) is a new tetrahedron on **both** reading edges. In the link of each edge the cross-sewing inserts the donor's entire angular interval at the chosen triangle. Every other true angular occurrence keeps its relative order.

For iteration, the disk and the following interfaces must be present at each step.

* The unused numerical pages still meet the same \(tk\), at their original positions. The protected host face \(vab\) still has \(vmab\) on its downstream side.
* The repairs leave both reading edges and their common tetrahedra in place, and the only added common tetrahedron is the donor's. The new ear uses the copy of \(mab\) containing the true \(ab\) of the protected host wedge.

Here is why the second condition selects the clock bank geometrically. In the oriented disk the triangles \(mab\) and \(bah\) induce opposite orientations on the shared edge \(ab\). Cutting splits that interior edge. The oriented host tetrahedron on \(mab\) specifies which copy contains its \(vab\) edge. The \(abh\) triangle attached to this same copy is consequently on a fixed old bank. The ambient orientation on the old part survives cross-sewing. Keeping the same host wedge selects the same old bank at every insertion, so traversing the link of \(ah\) from the guard in the calibrated direction reads successive writes. This argument requires preservation of the **face germ** of \(vab\); material vertex names alone do not determine it.

Suppose each initial slot is written once. In the final unlabelled triangulation, flag the ordered pair of oriented edge links and the starting common tetrahedron. Enumerate all the tetrahedra on both edges by their order at \(tk\), starting after that tetrahedron, and read the resulting numbers around \(ah\). This recovers the whole permutation. Neither the old slot names nor the donor identities need to be supplied to this decoding. The construction uses disjoint edge endpoints, so that each common tetrahedron has a unique occurrence at each reading edge. At size \(N\) there are polynomially many choices for the two true edges, their directions of angular reading and the starting tetrahedron. For incomplete histories without extra marks this reads the relative order of the spent slots.

## The price that matters

The [native replay](verify_repeated_radial_splices.py) cuts on true face incidences. It locates a path from the specified \(wt\) direction to the specified \(wb\) direction in the material link of \(w\), avoiding the intervening numerical directions and the protected page. Let \(\ell\) be its length. Combining this path with a one-edge donor path gives the simple separator used to split \(w\). The donor bypass flip, two bounded edge subdivisions, and the two [cone replacements](a-relative-reset-of-two-radial-receivers.md) restore the fan over the true numerical sectors in the checked histories. The program checks their interfaces and the sphere topology, the exact increment \(42+\ell\), and both cyclic readings after each write. It uses birth tags to compare those readings with the *input* as a test. The inverse just given uses the actual shared tetrahedra.

For any class of full permutations passing these native steps and cost checks, put \(L_D=\max\sum_{s}\ell_s\) over the class and let \(M_D\) be its cardinality. At some common size \(N\le 48D+15+L_D\),
\[
                     \log S_N\ \ge\ \log M_D-O(\log(D+L_D+2)).
\]
Here \(S_N\) counts unlabelled generalized triangulations. This follows by summing over the possible sizes and the polynomially many flags above each output. A fixed derived subdivision and a [stellar encoding of the dimension types](repairing-cycles-in-the-two-end-sphere-filling.md#actual-sphere-family-with-quasi-linear-size) also transfer an unbounded rate to simplicial spheres at a constant volume factor.

For example, the seven writes \(2,4,1,6,0,5,3\) from eight slots have bypass lengths \(1,2,1,2,1,2,3\). A complete twenty-slot input also passes. These replays verify actual disk incidences and opposite-edge readings. The asymptotic issue is to exhibit enough input permutations for which the repairs apply and the sum of the bypass lengths is small. A factorial-scale family with \(L_D=o(D\log D)\) would suffice; a uniform bound for every permutation is unnecessary.

## Paying for restrictions on the next choice

One can restrict the choices **at every junction** along a route. At a prefix with \(u\) unused slots, take any rooted tree with those slots as leaves. The mass of a vertex is its number of descendant leaves. At each junction allow a set of children whose masses sum to at least \(1/c\) of the parent's mass, for one absolute \(c\ge1\). Choose among the allowed children in proportion to their masses. The tree and the permitted children can depend on the entire prefix. Require that every permitted write gives the sphere, repairs and two readings above.

For a particular permitted leaf at depth \(d\), the probability of selecting it is at most \(c^d/u\). Indeed each chosen edge has conditional probability at most \(c\) times the ratio of child to parent mass, and the ratios telescope. Hence the probability of a full permutation \(\pi\) under this policy is at most
\[
                     \frac{c^{J(\pi)}}{D!},\qquad J(\pi)=\sum_{\rm writes}d.
\]
Leaves sharing one true terminal direction may be made children of that direction; this adds only one junction per write. Write \(L(\pi)=\sum\ell_s\) for the actual mesh price. If \(\mathbb E[J+L]=E_D\), the event \(J+L\le 2E_D\) has probability at least one half. Each of its outcomes has probability at most \(c^{2E_D}/D!\). At least \(D!/(2c^{2E_D})\) distinct readable permutations therefore cost at most \(48D+15+2E_D\) tetrahedra. In particular it suffices to prove \(E_D=o(D\log D)\) under the restricted policy itself. No lower bound on the number of surviving leaves at an individual prefix is needed beyond the local mass condition. The [post-splice shortcut on both banks](a-relative-reset-of-two-radial-receivers.md#the-two-new-connector-directions) gives a length-four route for a direction on the most recent cut; an estimate for the sum of depths over later accesses is still required.
