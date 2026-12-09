# Tree addresses from a connected labelled carrier

Let T be the fixed rooted source tree of a base interval. Give each edge its directed child role L, P, or R. At a vertex there is at most one outgoing incidence of each of the six oriented letters L, P, R and their inverses. Thus T is an immersion into the three-petal rose. Its root-to-vertex words are positive words, and the original inorder of the tree gives the source ordinal from such a word.

Let G be any finite labelled graph actually retained in the output, with one marked root flag. Assume the construction supplies a label-preserving graph map pi from its root component to T, taking that flag to the original root. Edges map to single edges with the indicated orientation; an optional extra role epsilon may instead designate edges mapping to one vertex, and these edges may be contracted first. The map pi is required in the proof, but is not supplied to the decoder. No chronological splitting history is assumed. The carrier need not be a tree, and the image need not be all of T.

For any queried vertex v in this root component, choose an arbitrary path from the root flag to v. Read its oriented letters and freely cancel consecutive inverse pairs. The resulting word is independent of that path and is exactly the original source address pi(v).

Indeed the image of the path is a walk in T between its root and pi(v). Removing immediate reversals in this walk leaves the unique simple path between those vertices. The label word of a simple path in T is already freely reduced: otherwise the two different incidences at a turn would have the same oriented letter, contradicting determinism. Thus free reduction yields precisely the root-to-pi(v) word. The same argument applies to every choice of path. Epsilon edges make no contribution.

This is a direct decoder for a proper surviving subtree. It does not require preserving every original source edge. Historical and live daughters of the same original station obtain the same address whenever both lie in this root component and the proved map sends them to that station. The query edge need only select the appropriate current vertex; a literal historical-to-live identification is unnecessary under these conditions.

## Exact deterministic quotient without a reverse history

If pi is surjective onto T, then the saturated deterministic/Stallings quotient of G is exactly T. Every elementary fold respects pi, since T is deterministic. Consequently the quotient H still maps to T and is deterministic itself. The induced map H to T is locally injective on oriented incidences. A nontrivial reduced path in H therefore maps to a nontrivial reduced path in T. In particular two distinct vertices of H cannot have the same image: a reduced path between them would map to a nonempty reduced closed path in a tree. Nor can two distinct edges have the same image once their endpoints agree, by local injectivity. The map is injective; surjectivity makes it an isomorphism.

For a nonsurjective carrier, the same proof identifies its deterministic quotient with its image subtree. Root words still locate this subtree in the fixed initial T. The earlier [source-bigon inverse](source-address-path-bigon-unzipping.md) is a special case: its retained semantic graph is connected and projects onto T. Reversing the individual unzips remains an explicit witness, but is not a necessary hypothesis for subsequent geometric operations.

## The remaining geometric obligation and its price

This criterion permits later source moves more general than path unzips. It requires an actual carrier component connecting every report to a known source root, and a correct role-preserving projection after each change. It does not infer either condition from the separate survival of edges. In particular, an unlabelled passage through a shared high-valence working pole gives no address. Adding an edge between different original source stations cannot be declared epsilon; it must carry their actual tree path, whose geometric realization must be paid for.

One root flag per original base costs O(b log(2+N)) bits on an N-tetrahedron output with b bases. A fixed palette of edge-incidence roles costs O(N) bits. If a carrier fragments, the same decoder can use one named flag and a specified original address in each component, but these extra names must be counted. For r such components and initial source size M, the additional budget is O(r[log(2+N)+log(2+M)]); a linear number of components is not automatically affordable for a superexponential lower bound. On the clock scale b=O(B), n=Bh, B=2^h, polynomial N and M give an O(n) budget for O(B) components. No bound on the number of fragments after the full spatial clock is proved here.

This statement reduces the remaining source inverse to connectivity and correct transport of a finite set of roles. It does not establish a complete sphere construction or a superexponential count.

The source-geometry agent independently audited the path-independence proof, inverse-letter determinism, and the immersion-to-tree argument. It also checked that epsilon contractions require equal original images and that the root-name budget is explicit. This criterion can be used with the [ordinary contour stock](full-source-contour-pockets-and-ordinary-stock.md); preserving its hypotheses through the spatial clock remains open.
