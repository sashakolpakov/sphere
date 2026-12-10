# Sphere triangulation count research checkpoint

The superexponential lower bound and the unrestricted exponential upper bound both remain open.

### Edge triples, nonabelian face relations and sphere completions

Every one-vertex \(n\)-tetrahedron sphere has an intrinsic encoding on one cubic plane map with \(6n\) edges, partitioned into \(n-1\) path triples and \(n+1\) cycle triples. The edge signs give the group relators by facial walks. Group triviality already forces the second map to be connected; one cycle-count equality then detects a native sphere. Native flag recovery and Regina recognition passed 146 checks. An independent signed-word calculation distinguishes the Poincaré homology sphere from \(S^3\) by an index-five subgroup. [Proof and quantitative equivalence](cubic-plane-edge-triples-and-the-sphere-group.md).

Truncating \(n+1\) prism vertices yields one fixed simple cubic map with \(\exp(4n\log n+O(n))\) different partitions whose facial group is trivial, all with actual handlebody completions to \(S^3\). Their truncated cores cost \(O(n)\) tetrahedra. Triangular faces give a simultaneous geometric handle cancellation. They also force the paired centres to be locally recoverable in the second map, leaving only exponentially many planar instances inside this construction. To use the entire factorial family, it would suffice to bound the size of compatible complete sphere meshes by \(o(n\log n)\) on \(\exp(\Omega(n\log n))\) of the inputs. This cost remains open. [Exact factorial count, genus and mesh threshold](factorial-trivial-face-presentations-on-a-fixed-cubic-plane-map.md) · [Complementary meridian disks and sphere completion](pivot-triangles-give-relative-compression-bodies.md).

The abstract incidence graph retains the factorial count up to \(\exp(O(n))\) fibres, and the unrestricted surface-map construction already places each graph in a marked sphere of \(O(n\log n)\) tetrahedra. For the upper-bound direction, on the universal source family the last ribbon surface consists of \(n+1\) components pairing the \(2n+2\) old face directions. A specified pairing leaves at most \(2^{18n}\) tables on a fixed cubic map. The genus balance follows by attaching actual bands to face disks, counting when a band merges two boundary components. Independent reruns checked the identities on 63,796 tables and the face pairing on 154 native outputs, including eight Poincaré homology-sphere controls. [Band surfaces, genus balance and the face matching](face-band-genus-and-the-missing-pair-chord-test.md).

The filling construction now retains the complete marked truncated core in \(O(n\log(n+1))\) tetrahedra, with the initial handle cancellations meshed in \(O(n)\). Sixteen independent Regina checks on the prism cores verified the predicted torsion-free homology through \(n=16\). The counting gain still requires saving an unbounded factor in mesh size relative to the logarithm of the number of records used. [Relative cancellation and compatible caps](linear-pivot-cancellations-and-compatible-multicurve-caps.md) · [Prism check](verify_truncated_prism_compression_bodies.py). The number of actual cut-and-reglued charts at each refined cost is at most exponential in that cost. [Independent count](multicurve-piece-registration-and-the-refined-genus-budget.md).

### A fixed expanding Schreier family with an exact sphere test

For the four-corner transports P,P,S,Q, three conditions are equivalent. The Borromean cover fills to S³; its full peripheral quotient is trivial; the native face table with matchings I,P,Q,S is a sphere. Every positive filling costs O(s) tetrahedra at degree 16s. A six-cusped partial filling of the degree-16 base identifies with the native two-chamber hyperbolic double with all six required meridian slopes. Among the 64 direct combinatorial isomorphisms of the 16-tetrahedron comparison tables, 32 preserve all six slopes. The identification lifts to arbitrary transitive triples. Expanding sphere enrichment transfers every sphere table to this fixed family, and at a given degree the full peripheral lattice profiles cost only exp(o(s)) possibilities. [All-degree proof and expander transfer](expanding-sphere-fillable-borromean-schreier-covers.md) · [Exact base marking](exact-borromean-441-cover-and-rectangle-slope-transfer.md) · [Recorded computation](native-two-chamber-shadow-transfer-certificate.json).

At native size 2s, fixing one relative face matching to be a full cycle gives exactly Cat(s)² labelled successful pairs for the other two orders. This yields at least Cat(s)²/(48s) distinct unlabelled generalized sphere triangulations. More generally the planar three-colour components intersect in k disks and define an incidence graph J. The remaining mixed return words must normally generate the free group of rank b₁(J). For expanding sources this rank is linear in s, by the bounded-genus separator bound for the jacket surface. The independent noncrossing orders prove an exponential count; the missing step is a superexponential number of successful relative orders with many common disks. [Count, exact residual group and expansion](two-planar-permutation-maps-and-the-remaining-sphere-relators.md) · [Independent geometric filling for two planar orders](two-independent-planar-banks-in-four-corner-covers.md).

Inserting recoverable chains of two-tetrahedron pillows on either independent set of edges and applying a single tetrahedron subdivision for odd sizes give liminf S_N^(1/N) ≥ 2+√5 for unlabelled generalized sphere tables. The added disks are leaves in J. For the universal two-vertex square presentation, individually shortened bigon relators determine a graph on the common disks. With u components in that graph, at most exp(O(k)) u! registrations survive the common-graph inverse. The remaining squares must normally generate a free group of rank u−1. [Native enrichment count](audit-of-two-planar-banks-and-an-intrinsic-melon-enrichment.md) · [Shortened-square estimate](shortened-square-relators-in-planar-map-registrations.md) · [Exact marked PL audit](exact-pl-transfer-from-borromean-six-cusp-to-native-shadow.md).

### Which two-permutation Schreier covers actually fill to the sphere?

In the index-16 free subgroup of \(C_4*C_4\), put permutations \(P,Q\) on opposite corners of the \(K_{4,4}\) covering chart. For transitive pairs on \(s\) letters the degree-\(16s\) Borromean cover admits an \(S^3\) filling exactly when \(c(P)+c(Q)+c(PQ)=s+2\), counting fixed points as cycles. In genus zero a spanning tree and its planar dual tree select \(8s+1\) actual attaching curves which cancel all handles with total longitude itinerary at most \(40s\). In positive genus the group of the closed dessin surface is a quotient killing every peripheral subgroup, so it survives every filling. [Proof of both directions](opposite-borromean-voltages-and-planar-dessin-sphere-fillings.md).

Already the plane-tree subclass gives at least \(\operatorname{Cat}_s/(32s\,p(s)^2)=\exp(s\log 4-o(s))\) subgroup conjugacy classes on one common complete cusp profile, each with \(20s+4\) cusps and linear geometric filling cost. Finite decorations recover the individual covers from uncoloured sphere witnesses. Even the unmarked hyperbolic link exteriors retain this exponential rate. The Borromean arithmetic lattice has at most \(O(d^2)\) degree-\(d\) covering classes per unoriented homeomorphism type by a Gaussian lattice count. [Sphere construction and subgroup count](rectangle-peeling-sphere-fillings-in-the-borromean-commutator-cover.md) · [Arithmetic projection count](forgetting-the-borromean-cover-map-costs-quadratically.md).

### Encoding a whole sphere triangulation in one hyperbolic knot

Let \(H(N)\) count hyperbolic knot types represented by an edge knot in a sphere mesh with at most \(N\) tetrahedra, identifying mirrors. There is a fixed \(A\) with \(S(N)\le H(AN)\) and \(H(N)\le 2^{6N}S(N)\). Flag subdivision and the sheet-switching double of the tetrahedral dual give a hyperbolic piece with a cusp for every derived tetrahedron. Replacing each four-valent vertex by a strongly invertible knot tangle gives one knot in the original sphere. The exact JSJ star in its double branched cover recovers a finite palette of labels on the dual; these recover even the original generalized face gluings. Direct Regina checks gave 16 and 120 torus cusps on the two test inputs, and six blocks at every dual edge. [Angle and counting proof](flag-dual-angled-cores-and-hyperbolic-knot-encodings.md) · [Exact decoder](hyperbolic-tangle-markers-recover-a-tetrahedron-dual.md) · [Verification](flag-dual-branched-core-verification.md).

Separately a two-meridian deletion graph detects filling point-push words. For simple permutations the seventh power yields a hyperbolic sphere link; nonsplit triples recover the permutation graph. This gives at least \((1-o(1))n!/(4e^2)\) unlabelled hyperbolic links on \(n+1\) components in whole sphere meshes of \(O(n\log n)\) tetrahedra. The same budget suffices for prime satellite knots with the prescribed hyperbolic root. [Point-push and filling proof](filling-point-pushes-from-two-meridian-deletions.md).

### Sphere growth is equivalent to counting permutation graphs of odd linking numbers

The Borromean covers with meridian types (all four-cycles, all four-cycles, identity) show why the cusp threshold alone fails. They include factorially many primitive Schreier actions with at least d/2 cusp tori. Nevertheless every primitive member of degree d>16 has a quotient (C4)² killing all its peripheral groups. This survives every Dehn filling and rules out even embedding the exterior in the sphere by van Kampen. The necessary commutator-subgroup filter still leaves factorially many imprimitive candidates, with their sphere status undetermined by this filter. [Proof and precise scope](peripheral-schreier-orbit-integral-for-linking-patterns.md).

The group-theoretic record inside the hyperbolic piece is the kernel of the mod-two boundary homology map, with its torus summands. A piece with b cusps gives at most 6^b connected graphs of the kind in the ladder theorem over all sphere embeddings and active subsets. Its cusp count is O(N) for an edge-link witness of size N. Thus the number of distinct such peripheral kernels arising from hyperbolic pieces of edge-link exteriors also has the same exponential-versus-superexponential answer as sphere tables, up to linear size rescaling. In reverse each sphere has at most 2^(6N) edge subsets; simplicial volume bounds the number of hyperbolic pieces of any one exterior by O(N). [Peripheral homology proof](hyperbolic-piece-peripheral-homology-controls-parity-graphs.md).

For a fixed cusped base and degree-d Schreier action the cusp count b is the sum of the numbers of peripheral orbits. Equivalently b/d is a sum of expectations of reciprocal orbit lengths, with an exact discrete integral of their distribution functions. Across all conjugacy classes with b=O(d/log d), only exp(O(d)) distinct permutation graphs can occur when the given cover is the central piece. [Orbit integral and quantitative threshold](peripheral-schreier-orbit-integral-for-linking-patterns.md).

The strongest version recovers every input permutation uniquely, without names, and applies to both bounds. A two-row ladder on the auxiliary strands forces the entire permutation into one hyperbolic piece of the link exterior: for n data strands it has at least 3n+8 distinct boundary tori, in every realization of the same graph. An edge of the torus decomposition can only give a binary cut of rank at most one. The ladder removes every such cut with two vertices on each side. All n! input permutations produce distinct graphs in actual spheres at O(n log(n+1)) tetrahedra. The verifier decoded all 46,233 permutations through length eight after vertex relabelling and checked all 410,474 nontrivial cuts through length three. [Construction and geometric consequence](ladder-guards-concentrate-sphere-linking-patterns-in-one-hyperbolic-piece.md) · [Executable checker](verify_ladder_parity_decoder.py).

For links with graph-manifold exteriors the classification is exact. Their possible odd-linking graphs are precisely the distance-hereditary graphs, with only exponentially many unlabelled types in the number of components. Conversely, every such graph has a linear-size sphere realization by unknots. This bounds link records in this entire sector. [Torus decomposition and entropy bound](torus-decompositions-bound-linking-pattern-entropy.md) · [Converse with fixed gluing charts](distance-hereditary-parity-links-with-linear-graph-manifold-meshes.md).

Let P(N) count the distinct unlabelled permutation graphs obtained by joining pairs of edge-link components with odd linking number in a sphere of at most N tetrahedra. For cumulative sphere counts S, we obtain S(N) ≤ exp(cN) P(CN) and P(N) ≤ 2^(6N) S(N). In the double cover branched over the unknot through all tangle endpoints, the mod-two linking of two lifts records endpoint alternation even for knotted strands. Noncrossing auxiliary strands and one additional vertex recover the two bank orders with at most 2n possible readings. All permutations are realizable at O(n log(n+1)) tetrahedra, yielding at least n!/(2n) graph types on 2n components. Superexponential growth per tetrahedron remains open. [Counting theorem](sphere-growth-from-permutation-graphs-of-linking-parity.md) · [Selector proof](selector-guards-for-unlabelled-permutation-parity-links.md) · [Cyclic-matching alternative](guarded-circle-graphs-recover-linear-cost-sphere-matchings.md).

Nested free-group commutators also distinguish factorially many unlabelled links by which four-component sublinks split, with every three-component sublink an unlink. The same principle works for any fixed first nontrivial sublink size. Parallel stationary strands realize all pq four-component tests of a complete bipartite graph in O(p+q) tetrahedra. For exact arithmetic great-circle links an infinite sequence requires Ω(n log n) tetrahedra by hyperbolic volume. Other link types with the same graphs remain available. [Brunnian family](zero-framed-permutation-links-with-arbitrary-brunnian-test-order.md) · [Four-component equivalence](sphere-dual-graphs-as-four-component-brunnian-splitting-patterns.md) · [Branched-cover calculation](double-branched-cover-turns-permutation-tests-into-linking-parity.md) · [Biclique construction](linear-cables-for-brunnian-biclique-patterns.md) · [Volume calculation](spindle-volume-obstruction-and-heegaard-interface-cost.md).

Independent review confirmed the exhaustive local census through seven tetrahedra, including all 359 pairings at seven and zero unresolved recognitions. There are 247,644 unoriented classes there, of which 169,077 have one vertex. The power-prefactor exponential trained at sizes two through nine underpredicted the held-out one-vertex count at ten by 0.612%. [Census and fits](sphere-census-growth-fit.md).

### Every cyclic matching reaches a linear-size sphere; its surgery inverse is a tree

For every perfect matching on \(2s\) cyclic sites there is now an explicit uncoloured generalized \(S^3\) table with \(32s-2\) tetrahedra produced from its suspension. The source remembers the whole matching. In the first stage the face tests for joint cuts see the square \(T^2\), while the group relations identify each generator with the inverse of its predecessor under \(T\). All matchings square to the identity. This gives \(3s\) independent rank-lowering cuts, then a closed triangulation of \(\#^s(S^2\times S^1)\) with the matching recoverable upon making all the joint cuts. [Squared-permutation theorem](star-permutations-square-controls-the-joint-compressions.md) · [Verifier for 50,362 selected subsets](verify_star_permutation_square.py).

One proper dipole cancellation opens the cyclic order into a path. Each specified \(\rho_3\) switch deletes a path edge. Connectivity survives exactly when the edge is not a bridge in the graph of the surviving path and matching edges. Extending the matching to a spanning tree gives the \(s\) handle removals required for \(S^3\). [Sphere construction and bicoloured cycles](rho-three-switches-are-rim-deletions-in-the-closed-star.md).

The output determines its surviving directed edges and matching intrinsically once its global colours and shore are chosen. Conversely the directed tree data and dipole end ports determine its table. The spanning-tree images include at least \(\binom{2s}{s}/(96(s+1))\) distinct raw uncoloured generalized spheres at the same size \(32s-2\), via ordered binary trees, and there are only exponentially many such image types. The erased information is the order of the \(s+1\) path fragments. An explicit family of \((s-1)!\) rooted matchings yields the same colour-preserving sphere table. Each native endpoint has dual treewidth at most 31; expanding sphere duals preclude universality for this local representation. [Raw decoder and count](the-tree-image-and-the-erased-order-of-star-sphere-surgery.md) · [Factorial fibre](factorial-fibres-after-sentinel-rho3-handle-removal.md) · [Treewidth audit](bounded-treewidth-and-the-limit-of-the-star-tree-record.md).

A separate, faithful construction on two-page matchings uses \(32s\) native tetrahedra. The minimum cost of completing the whole marked star chart is comparable to \(2s+B(M)\), where \(B(M)\) is the cost of the ordered chord tangle in a ball. Deleting a two-page subsystem changes the formula to \(2s+B(R)\) for the remaining chords. [Independent two-page cuts](star-sentinel-residual-two-page-sphere-certificates.md) · [Ball comparison](ordered-chord-ball-cost-of-a-closed-star-sentinel-surface.md).

On a fixed Heegaard torus, two integral shears and selected crossings realize every balanced stable grouping. An efficient relative mesh on opposite levels would already expose the required ordered ball. A separate branched-cover construction supplies a free group of braid words whose lifts preserve the sphere. At fixed degree the cost of forgetting an existing simplicial cover projection is polynomial even when the base varies. The cheap geometric encoding in each case remains open. [Two torus shears](two-torus-twists-and-selected-crossings-for-ordered-ball-matchings.md) · [Degree-three sphere family](free-point-push-words-in-a-degree-three-sphere-cover-kernel.md) · [Covering inverse](variable-base-branched-cover-inverse-by-chamber-blocks.md).

### A factorial family with one side of the sphere filling paid for

The expander construction can be restricted to a single permutation
cycle type. On interleaved stations A_i,B_i set rho(A_i)=B_sigma(i)
and rho(B_j)=A_{c(sigma^-1(j))}. Then rho is one full cycle. Its
ordered tangle has comparable size to the original tangle, and its
three-matching graph retains uniform expansion because contracting
the adjacent pairs recovers every old successor and transport edge.
There are at least S_N/C^N such expanding single-cycle inputs on a
common linear sphere budget. Simultaneous generator conjugacy loses
at most a cyclic root factor. [Expanding single-cycle theorem](expanding-single-cycle-permutation-ports-for-sphere-counts.md).
An elementary run count shows that a uniform original permutation
gives expansion with probability tending to one. Thus a factorial
number of the constructed expanding actions have faithful actual
uncoloured sphere realizations at O(g log(g+1)) tetrahedra.
Their log-count has the same order as that guaranteed size.

For each permutation of g letters, two explicitly specified rotations
of a dipole with 2g+1 edges give a one-face genus-g surface chart. The
first g triangular cuts work for every permutation, in any order.
They give a genuine handlebody and leave exactly the free group F_g.
The least total sphere extension cost for the original chart is
comparable to g plus the least triangulated ball size of a tangle
realizing the permutation between two ordered sets of terminals.
Both comparisons include the ambient triangulation and terminal order.
Together with the native port reduction this shows that this restricted
family detects the growth question for all sphere tables.
[Closed dipole realization and inverse](hamiltonian-dipole-surfaces-as-boundaries-of-theta-neighbourhoods.md)
and [first bank and remaining free words](paired-block-dipoles-with-one-explicit-handlebody-bank.md).

On the second bank one specific generator-kill rule succeeds on
exactly the increasing subsequences. Its full words alone accept
every input if the test on the face order is dropped. More general
triangular cuts exceed this limit. Certified input permutations can
be composed using one separator handle; their rooted counts obey
A_(s+t+1) >= A_s A_t. The log-count per handle therefore has a limit
equal to its supremum, which could be infinite. No divergent lower
estimate for it is proved.
[Subsequence calculation and the cost of deleting an increasing subsequence](increasing-subsequences-and-second-bank-generator-kills.md),
[composition theorem](composing-certified-paired-dipoles-at-one-separator.md),
and [independent proof audit with direct Regina verification](audit-of-second-bank-separator-composition.md).
Intrinsic tetrahedron decorations of a common size preserve every
distinct certified word as a distinct uncoloured simplicial sphere.
In particular the separator family gives at least the coefficient
of x^g in (1+x^4)/(1-x-x^5) distinct spheres at exactly B(12g+4)
tetrahedra, with B fixed. [Equal-size construction and inverse](equal-size-uncoloured-spheres-from-certified-dipoles.md).

There are only exp(O(g)) histories for the rooted induction that
introduces the next handle in the fixed first rotation, lifts all old
cuts with their old corners, and then performs ANY one successful
terminal triangular cut. The second rotation's insertion gap and
all terminal corners are unrestricted. Three ordered trees record
the splitting of the two vertex orders and the face order. Their
daughter sizes and the exact last free-generator relation recover
the second insertion gap with bounded ambiguity per handle. General
simultaneous schedules may change earlier cuts when a later handle
is introduced. [Full chronological count](three-return-trees-bound-all-rooted-terminal-dipole-cuts.md).
The [degree potential](mixed-rooted-dipole-extension-histories-have-exponential-count.md)
and [two-tree exceptional-cut count](exceptional-cuts-in-rooted-paired-dipole-enrichments.md)
give intermediate estimates without the third tree.
When both insertion orders vary, the sum over all input permutations
of the number of successful handle birth orders is at most g! C^g.
Thus the class admitting an exp(-O(g)) fraction of all birth orders
still contains only exponentially many input permutations. [Density
bound and its forest criterion](birth-order-density-for-dipole-enrichment.md).

There is also a closed modular-subgroup construction from two independent
tangle fillings. Given a rooted trivalent one-face map H, connect it to
its mirror by a bridge between the two subdivided root edges. The
resulting one-cusp subgroup has index 24g-6, and the extension cost is
comparable to g plus the two tangle costs for any partition of the dual
chords of H after contraction of a spanning tree. A regular neighbourhood
of the punctured ribbon surface supplies the closed chart even when its
boundary knot is nontrivial. Deleting the chords dual to a spanning tree
on each page reduces its tangle cost to the number of stations plus the
cost of that page's maximal-genus core. Copies of an identical core
can share its construction, with only exponentially many choices in
the independent planar decorations.
[Mirror-bridge proof](mirror-bridge-modular-subgroups-and-registered-tangle-cost.md),
[independent audit](audit-of-the-mirror-bridge-stabilization.md),
and [relative core and copies](relative-tangle-cost-of-a-maximal-genus-core.md).

On any number of signed copies of a genus-g surface, if both meridian
kernels are invariant under the full diagonal mod-two symplectic
action, the glued manifold has mod-two first Betti number at least 2g.
In general their codimensions over their respective invariant cores
must sum to at least 2g for a homology sphere. This identifies a
specific symmetry that any successful copy construction has to break.
[Homology calculation](diagonal-symplectic-obstruction-to-filling-signed-surface-copies.md).

### From subgroup conjugacy to sphere extension cost

For one-cusp torsion-free index-(12g−6) subgroups of PSL(2,Z), the
unrestricted conjugacy class count is exp(2g log g+O(g)). A class is a
trivalent one-face map, equivalently a fixed-point-free involution pi
with R pi a product of triples, modulo rotations of the long cycle R.
Every class admits a spherical marked first-return extension at
O(g log(g+1)) cost. Exponential boundedness of the number with cost
at most Kg, for a suitable absolute K, is equivalent to exponential
boundedness of unrestricted S³ triangulations. The reduction starts
from the native Heegaard map, with only exponential inverse ambiguity.
[Subgroup theorem](trivalent-one-face-universality-and-modular-subgroup-classes.md)
and [geometric construction](universal-involution-first-return-sphere-extensions.md).

For the broader n! source, the minimum auxiliary budget is at least
twice the surface genus. Regina recognized endpoints meeting this bound
for every one of the 46,233 labelled input permutations through n=8.
[Exact finite census and checker](minimum-triangular-extension-census.md).
A cofacial insertion kills a specific equality between two interval
words. Its singleton specialization, even iterated adaptively, reaches
only exponentially many original permutations. [Interval surgery](one-slot-insertion-as-a-boundary-compression.md)
and [singleton theorem](adaptive-singleton-marks-on-the-factorial-ribbon-source.md).

In the trivalent modular subfamily an arbitrary extension attains the
minimum 2g extra slots exactly when the edges outside one spanning
tree can be assigned to two banks, each noncrossing in the face order.
At most exp(O(g)) classes attain it among exp(2g log g+O(g)) classes.
This limits what the small census can predict. [Optimal-budget theorem](optimal-slot-extensions-of-cubic-modular-subgroups.md).

With k slots available above that minimum an arbitrary spherical
extension can realize at most C^g (12g)^(26k) of the modular classes.
At excess O(g/log g) their count remains exponential. Almost all
classes require at least (1/13−epsilon)g extra slots beyond the
surface-group minimum, for each fixed positive epsilon. The proof
tracks bounded-degree ancestors across exceptional insertions, then
bounds the genus of two chord diagrams in the original face order.
[Near-minimum bound](subgroup-count-with-excess-sphere-extension-slots.md).

For the fixed planar dictionary, two-vertex components with exactly
two cross edges give a forest criterion for the full group. Allowing t
components with more cross edges gives an upper bound of C^d t! on
that stratum. [Restricted upper count](two-vertex-components-and-paired-return-paths.md).

### New results from the parallel bound search

For a fixed connected planar anchor on q slots, every subgroup K whose entire fourth-matching coset produces spheres satisfies log|K|<=5q. Every alternating section of degree m>=12 requires more than m(m-11)/5 slots. The first-return rank condition supplies this support cost and a square-root potential on group orbits pays for every primitive quotient. Arbitrary spherical sets can extend across many cosets. [The subgroup theorem and proofs](exponential-order-of-every-spherical-fourth-matching-coset.md)

The whole-coset conclusion also has a [density version](density-amplification-for-spherical-fourth-matching-cosets.md). If a fraction delta of a coset is spherical, log|K| is at most q times 7+log(2+log(1/delta)). [Colouring moments](colouring-character-test-for-spherical-density.md) give a factorial penalty for thin block actions. For arbitrary sets the numerical return test alone provably fails: at one connected planar anchor n! matchings satisfy it on every subset, while exactly Catalan(n) give spheres. The [explicit family and the exact row-rank identity](factorial-family-passing-every-first-return-cycle-count.md) separate the information in the words from their numerical cycle counts.

For arbitrary fourth-matching fibres, two planar first-return families present a free group of rank h=k-s, where k counts the fixed relative cycles and s the map components. The remaining words must normally generate that free group in the full-slot construction. One Hamiltonian bicoloured circuit gives exactly Catalan(q) sphere-producing matchings at a fixed q-slot anchor, for every permissible third colour. The third-family relations are cyclic products of fixed directed-edge words on a single planar graph. Their abelian rank drops one unit at a time. The full nonlinear SL(2,C) equations have a unique normalized solution exactly for spheres. Actual singleton relations contract a known forest and reduce the remaining factorial count to a Stirling number on its components. [Free group, counting and sphere construction](first-return-free-group-and-hamiltonian-anchor-count.md)

Any endpoint decoded by alternating loop deletions in the planar pair graph and completion of a third-colour path to its own start has exponential count, even when both degrees and the number of alternations are unbounded. Allowing r freely registered exceptions gives exp(O(d))r! on d slots. The plane map uses the known cyclic flag orders, and the path's missing edge is queried only at path creation. This bounds an iterated sphere-producing cancellation procedure in the new dictionary. [Decoder and independent audit](iterated-loop-and-path-closure-in-the-return-dictionary.md)

Deleting t auxiliary slots, taking first returns of A,B,D separately, raises the normal-generator requirement by at most t. The loss is sharp on actual spheres with a reduced free group of rank t. If every permutation on m retained slots can be realized, even with the outside assignments depending on the permutation, at least 2m+2-3H_m total slots are needed. [Deletion theorem and all-size sharpness](normal-generators-lost-on-deleting-auxiliary-slots.md)

For unlabelled generalized rational homology spheres the native-scale factorial coefficient improves from 34/111 to 10/33. A repeated local bundle class cannot contribute the first witness for an active component. The finite corrected bound for the required registrations is (10g+23b)/33. [Proof](first-class-occurrences-in-the-patch-seed-bound.md) · [Independent optimization](first-class-witness-correction-to-the-bundle-seed-bound.md)

On the lower side the entire sparse-family decoder fits in one marked ball. Its log count is g log h+g+o(g), where g=2^h-1. For a uniformly selected family member, the probability of any collapsible simplicial realization of size at most t is bounded by exp(Ct) divided by the family count. In particular a subentropy realization for an equally rich subfamily must use unrestricted meshes. The fixed-preorder tree with arbitrary leaf ranks provides a separate catalogue equivalent to unrestricted sphere counting up to exponential factors and linear size changes. [Lower counting argument](terminal-working-trees-inside-one-readout-ball.md#collapsibility-and-the-exact-sparse-family-entropy) · [Equivalence](ranked-tree-ball-catalogue-and-sphere-growth.md)

The good patch triangles have fundamental group normally generated by loops carried on the bad bundles. Even when these triangles are simply connected and the bad edges form a spanning tree, an actual connected family of sphere diagrams needs (b-1)/3 additional registrations under ordinary triangle propagation. A separate upper estimate prices sufficient face registrations by crossings of the seeds together with the opening tree. [Nonabelian support](nonabelian-support-of-bad-patch-bundles.md) · [Sphere diagram family](simply-connected-patch-block-with-stalled-triangle-registration.md) · [Crossing estimate](crossing-cost-of-sufficient-face-registrations.md)

### December 9 continuation on both bounds

The [terminal working trees](terminal-working-trees-inside-one-readout-ball.md)
give a decoder entirely inside one three-ball. Each private node
retains a physical edge to its last bin. Mark the tree edges with
left/right roles and mark the original oriented bin path. One block
then suffices to read the whole heap labelling. The [direct incidence audit](private-working-tree-ports-and-last-bin-readout.md)
also permits ordered multiple blocks without using the old passive
source register. Adding the terminal wall disks to the embedded
internal-gap complex gives an elementary expansion for every
working tree edge. Doubling any small ball containing this marked
graph would give a sphere with the same readout. The old exterior
and its boundary matching can be discarded.

Forcing the first and last two assignments at every split to
alternate keeps O(g) adjacency births, Omega(g log log g) input
entropy, and gives terminal disks of at most five sides. Following
all their birth-disk dependencies still reaches every between-bin
edge and pays Theta(g log g) perimeter. The [monotone height map](tree-fibres-of-the-monotone-cohort-disk-complex.md)
on the internal-gap complex has tree fibres with O(g) births and
deaths. The cost of realizing the marked graph across these events
remains open.

## Latest status update: the two active lower-bound routes

At the preceding checkpoint the upper-bound search was stopped. The two lower-bound routes
are geometric routing of the fixed-handlebody word source and deferred
bin pooling in the enrichment construction. Neither yet supplies the
required sublogarithmic total cost with a surviving counted inverse.

### December 9 update on input entropy and geometric cost

On the [Schreier side](mother-group-permutation-coordinates.md), unrooted
isomorphism preserving the directed generator labels gives precisely
conjugacy of the point stabilizers. The [common expanding construction](simultaneous-expanding-schreier-completions.md)
already gives exponentially many pairwise non-isomorphic sphere
triangulations. If p_q is the proportion of fourth matchings giving
spheres for one fixed q-slot anchor, the construction carries its
q! p_q sphere-producing matchings to expanding sphere triangulations
at linear cost. The required lower estimate for p_q remains open.

The [sparse-run construction](sparse-run-permutation-source-with-linear-cohort-edges.md)
now gives a family with three simultaneous properties. For `g=2^h-1`
bins, `r` blocks and `m=rg` ordinary sources, it has at least
`exp(c(r-1)g log h)` distinct indexed partitions for an absolute
`c>0`. The number of distinct between-bin edges is `O(m+g)`.
Each source is written on the last visit to its working node, so the
two parallel proxy edges at that source receive zero later visits.
At a split with two children of size a, prescribe k alternating
runs of each child, with k approximately a/h in the large subtrees.
The split permits `binom(a-1,k-1)^2` allocations and creates exactly
`2k-2` new child adjacencies. Root independently checked the
level sums, binomial lower estimate and reference-block counting.

The remaining wall rows are linear in number, but their raw sector
count can be of order `m log g`. The logarithmic row estimate alone
would cost order `m log log g`, the entropy scale of this restricted
family. A size bound of `o(m log log g)+B(g)` retaining the indexed
bin readout would suffice here. The [ordered disk construction](sparse-run-cohort-disks-as-free-expansions.md)
exhibits one embedded disk and one fresh edge per internal gap.
In the private-proxy schedule the only identifications of completed
between-bin edges come from trivial wall deletions, so the disk
complex embeds and collapses onto the initial bin path in reverse
order while fixing every bin vertex. Its regular neighbourhood is
a PL three-ball. Bounding the cost of replacing that ball with its
source attachments intact is open. The same note gives a direct
run-length code explaining why charging each gap logarithmically
uses this family's available entropy.

For the fixed-handlebody construction the hub has
`k!/(r!)^g` anchored cyclic words at `k=gr`. All the geometry outside
that hub costs `O(k)+B_g`. Realizing enough of its distinct word
orbits inside the hub with `o(k log g)+B_g` tetrahedra remains open.
The [word-orbit calculation](parallel-transition-relabeling-for-the-word-source.md)
accounts for permutations of the parallel copies.

In the enrichment construction, the [fibre calculation](extremal-bin-order-and-factorial-wall-exchange-fibres.md)
identifies exactly where one proposed injection loses its information.
Fix the first of `r` permutation blocks and a perfect min-Cartesian
tree on the other `g-1` positions in each block, with `g` a power
of two. Put `H_g=(g-1)! / product_v |T_v|`. At least
`H_g^(r-1)` distinct partitions of the ordered source positions
give one finite-marked face table after wall exchange in increasing
bin order. The estimate `H_g >= (g-1)!/4^g` gives lost entropy
`log g-O(1)` per source in the iterated limit. Even an input-specific
bin order yields at most `g 4^(gr)` distinct marked tables on this
family. A decoder transferred through every shortening of these
tables cannot achieve the proposed small integer-weight budget across
the whole family. This collision applies to the specified exchange.

An input-dependent construction now [records the selected bin in the actual source vertex](private-proxy-detaches-a-source-at-its-selected-bin.md).
Synchronizing the bin visits gives [one physical blue edge per consecutive pair of bins](synchronized-full-pooling-has-one-physical-cohort-path.md),
shared by all ordinary working nodes. The [forward zipper](no-owner-source-ladder-prefix-zipper.md)
removes exactly two source tetrahedra per earlier bin.
The local proxy operation then costs two additional tetrahedra and
leaves the permanent bin in the source's ordered passive corner.
A native replay checked all 36 passive face maps and the next clone.
The [completion audit](completion-audit-of-synchronized-source-proxies.md)
identifies exactly two physical edges joining each private proxy to
its archive. Both carry the subsequent bins. Contracting one leaves
the other as a loop. The [red path and passive source register](synchronized-singleton-red-path-and-passive-readout.md)
are established; the cost of eliminating this remaining suffix while
retaining its independently readable bin is open.

### Latest continuation: complete geometry and the remaining chord inverse

This continuation is progress: it supplies a complete geometric row
certificate, a simpler material starting construction, and explicit
integer-enrichment accounting. The full lower-bound goal remains active
and unproved. There is no external blocker.

* Root's [uncontracted shadow construction](uncontracted-shadow-forests-and-monotone-wall-disks.md)
  is independently audited. Clone the selected radials but retain the
  old S_b edges as a marked identity forest; merge each archive into its
  OWN node's old tip. Spherehood, the A-link and the indexed partition
  survive at raw cost `R_initial+2M`. Every wall is now paired cones on
  ONE monotone polygon disk, with the identity rungs as interior chords.
  This avoids the earlier pinched-wall construction entirely as a starting
  model. Its volume alone is still O(m log g).
* The [complete row certificate](complete-row-certificate-after-uncontracted-wall-exchange.md)
  is independently reviewed by words, receipts and root. Exchanging each
  paired-cone wall for one axis gives O(m) actual mixed rows, fixed cells
  and bank runs, D=1 on separated pieces, and Q=O(m log g). The previously
  missing wall/wall matches are literal original AU_vx adjacencies. The
  existing shared-turn theorem therefore gives an ORDINARY sphere mesh
  of O(m(1+log log(g+4))) cells. This exchange deletes the interior identity
  rungs, and the subsequent shortening has NOT been proved to preserve
  their virtual chord decoder. This is not yet a counting lower bound.
* The [equatorial chord construction](equatorial-identity-chords-after-wall-fusion.md)
  restores actual marked identity edges relative to the old wall banks.
  Its exact cost is 2(q+2h) cells and 2(h+1) rows for h chords. Root audited
  the noncrossing disk induction and the three-ball exchange. Paying one
  region per chord still misses the desired asymptotic saving.
* Root proved, and receipts independently audited, [balanced disk charts](balanced-disk-charts-for-equatorial-identity-arcs.md).
  A canonical balanced-dual triangulation makes each initial identity
  chord cross O(log q) chart triangles. This supplies local initial
  weight O(Q log g)=O(m log^2 g), without extra sphere cores. It does not
  supply the simultaneous surface carrier or its matching maps.
* The [integer-enrichment budget](integer-enrichment-bit-budget-for-the-sphere-lower-bound.md)
  is proved and independently audited: cN integer slots with total
  `sum log2(1+w_i)<=K` contribute at most exp(O(N+K)) decorations. Thus
  K=O(m(log log g)^2) would be affordable alongside the new geometric
  size. A genuine carrier must determine connectivity with its counted
  data. Unspecified page permutations or 3D tangle information are not
  free integer coordinates.
* Routing identified a source-compatible stable shuffle at a working
  node: parent visits with child membership L,R,L,R are allowed even in
  one common processing order. Aggregate page counts do not determine
  this assignment. The current normal-arc investigation must establish
  a source-specific simultaneous surface/order invariant or explicitly
  price those matchings. A material path-stack helper does not alone
  prove that invariant. Words is writing a CONDITIONAL transport lemma
  for an already supplied canonical interface surface; root has not yet
  audited it.

Additional root-audited structure: [the cut-dual tree is the original S_b](cut-dual-tree-as-the-original-bin-connector.md),
and [packet companionship](source-free-bin-annuli-have-only-blue-bin-corners.md)
uses the actual `a_s--(TA)_left--s--(TA)_right--b_s` link path. It implies
that source-free regions contain no own-bin archive/fine red cores.
The earlier annular route remains available, but its joint relative
support and core count are still unproved. A brief literature refresh
revisited already documented 2025/2026 sources and supplied no replacement
for the missing inverse argument; no upper-bound task was resumed.

### New continuation: independent order and bin-fragment identity

This continuation made concrete progress; there is no external blocker.
The full superexponential lower-bound goal remains active and unproved.

* [Arbitrary bin order](arbitrary-bin-order-in-clone-first-pooling.md) is now
  proved and independently audited. Extraction priorities and later pooling
  order can be chosen separately. Fixing the at most two sectors incident
  to an archive's own-bin station retains O(m) non-wall rows/runs in any
  order; the original radial charge is unchanged.
* Root derived the independently audited [wall-transition functional](bin-order-wall-transition-functional.md).
  With rooted connectors, a parent-only block followed by a full visit
  creates exactly one nontrivial closed row. Its count is
  `B(pi)=sum_p sum_(a,b consecutive in pi|C_p) |J_p(b)\J_p(a)|`.
  This exposes a genuine independent order choice, but no sufficient
  small-B order or complete bank-interface estimate has been proved.
* The [preconverted wall proof](preconverted-wall-fusion-and-trivial-row-deletion.md)
  now includes a root-audited simultaneous collapse of all final ACTIVE
  guard axes, in any forest order, with no extra cells. Remaining axes
  become loops. It does not delete the nontrivial closed stock.
* A [zero-net-cost wall fusion](wall-axis-fusion-by-splitting-the-bin-vertex.md)
  is proved locally: split the common bin vertex along the two-face link
  bigon and flatten the new degree-two bridge. The old and new physical
  red axes fuse, but the bin has TWO true daughter vertices. Root read
  and replayed the verifier to exit zero, confirming both the fusion and
  the extra true vertex. This changes the old endpoint-equality decoder.
* Root proved conditional [non-wall custody under these splits](nonwall-row-custody-under-bin-splitting.md):
  before guards are identified, their packet owners are absent from the
  child bin set, so the split directions cannot be archive-fine cores.
  Existing non-wall cells and face maps survive; the words agent has
  independently approved the proof. A global scheme must retain trivial rows
  or transport their deleted station faces; eager trivial-row deletion
  can erase a future fusion bigon.
* [Blue identity components survive shared-turn shortening](shared-turn-shortening-preserves-blue-identity-components.md)
  with one finite edge-mark bit and no additional geometric charge.
  Root independently audited path helpers and closed-star deletion.
  This requires an actual material identity graph; the free wall fusion
  itself deletes its new identity bridge.
* The current collective target is a cut-dual tree of bin fragments,
  retaining identity bridges only where needed to connect source-bearing
  regions. The [simultaneous cut-tree argument](laminar-wall-fusion-cuts-in-bin-links.md)
  is now proved and root-audited: guard-forest pairs make the link bigons
  noncrossing, and cuts remain available in daughter links. The tree has
  O(m) essential vertices after suppressing source-free degree-two chains,
  but those chains can still be long. Their actual annular mesh is the
  next geometric target. Declining every source-separating fusion does
  NOT yield an O(m) count of declined operations.

The parallel cap route supplied the root-audited [disk-marked unlink inverse](unlink-scaffold-from-the-full-bridge-boundaries.md)
and [marked boundary-forest repair](marked-boundary-forest-repair-for-bridge-disks.md).
The full disks, rather than the unlink alone, recover the cyclic word.
The outside arcs can be selected along with the stationary rails, leaving
one idle edge per disk. Conditional on an actual mixed mesh with p marked
triangles and r opposite physical cores, the repair costs O(h+r+p) and
preserves the disks and signed knot crossings. The original selected
outside stock is O(m+g), and fixed idle collars cost B_g. Constructing
the simultaneous mesh with p,r=O(m) remains unproved. Routing is temporarily
helping audit the bin-link annular target; no upper-bound work was resumed.

The latest user-requested status check confirms the following additions.
The independent words audit of the fixed fine-core rows passes, including
D=1, the final TWO exceptional type-II sectors, and the actual non-wall
facet matches. The precise [local-corner-role extension](local-corner-roles-in-shared-turn-shortening.md)
of shortening has been saved: globally coloured true vertices are not
required, but role-preserving physical facet maps are required. This does
not certify the remaining wall interfaces.

Root independently replayed `verify_preconverted_wall_updates.py` to
exit zero. Partial visits create distinct physical red axes and then
legally identify them through the degree-two old-shadow removal. Full
visits legally collapse the degree-three shadow. An immediate full visit
leaves a removable degree-two closed row; two intervening partial visits
leave a degree-four closed row which is NOT removable by that move.
The later full visit deletes only its own trivial row. The finite replay
checks these native moves and sphere invariants; the parameter proof and
the cost of larger closed components remain separate obligations.

The [guard-wall forest and source-custody note](guard-wall-forest-and-source-index-custody.md)
also passed independent review. One selected guard-pair edge per visited
interval forms a forest. Under the stated legal-collapse and support
conditions, the passive source order and marked source-bin spokes survive.
Selecting all parallel wall axes does not satisfy that forest statement,
and their legality and total traffic have not been inferred from it.

On the geometric route, root has read the complete Cartesian disk-system
and nonclass-traffic notes, including their independent reviews. They
explicitly retain the unmatched class-rank intervals as unpriced. A new
candidate uses stationary strand segments with one retained bridge-disk
page and an idle gap; its global registration is under investigation,
not a proved inexpensive cap.

The next continuation made the following additional progress:

* A further simplification, [clone-first shadow pooling](cloned-shadow-tree-pooling-with-clean-edge-stars.md), now has a root-audited all-stage parameter proof for the NO-EXPORT extraction initializer. Each working edge has a clean four-cell star with six distinct true names. Clone selected A-radials individually, collapse their old shadow tree by ordinary native moves, then pool archives outside A. The A-link never changes. Exact cost is `sum d_v-4|E(S)|+2r`, without working-owner helpers or four-face restoration. Root replayed the separate two-bin join probe (49/60 cells), while keeping its degree-three first stars distinct from the four-cell proof for the actual initializer.
* Exports can be omitted completely: the original AUT and AWU pages already supply every access. The passive AB source-order interval and fine names then remain literal, with no repaired-interface decoder.
* The geometry agent supplied [fixed fine-core rows](fixed-fine-core-rows-in-cloned-shadow-pooling.md): with decreasing bin order, Type I/II deposited cells lie in O(m) literal rows on original fine edges or archive-fine spokes, with D=1 and O(m) matching runs away from working-edge caps. Fixing the last TWO type-II sectors handles the own-bin true-name coincidence. The words agent is independently auditing this certificate and a local-role version of turn shortening; global edge-colour disjointness alone does not imply role-preserving facet maps.
* The [two-edge retiring packet](two-edge-retiring-packets-with-guard-wall-tips.md), proposed and independently audited by root, makes every working-wall endpoint a disposable guard. Adjacent class-one coarse edges are valid, the distinguished source remains an interior coarse station with an actual archive spoke, extraction surplus stays <=24m, and `degree(AU_v)<= (L+6)(c_v+1)`. Root replayed the 53-cell native template. A later guard identification still must preserve the passive source inverse.
* The routing/words line now has a [complete Cartesian disk-slide system](cartesian-disk-slides-through-nested-prefix-caps.md) using actual nested prefix caps and disjoint connector rectangles. They independently reviewed the topology and the temporal-span estimate `<=2Q0+O(m)`. Their [nonclass chart accounting](nonclass-chart-traffic-of-the-cartesian-disk-system.md) is O(m log g) on the rich family. Unmatched class-rank intervals and physical cuff/multiplicity certification remain open.

The current enrichment bottleneck is narrower than the earlier whole
history problem: working-edge cap tetrahedra occur as paired fine-tip
cones on blue triangles. Their chronological disks can pinch at a bin
vertex, producing separate physical cores if exchanged independently.
Root proposed preconverted back caps with 2-to-3 / 2-to-0 updates to
coalesce cores on one-endpoint visits and delete trivial closed
components; the geometry agent is auditing the actual moves. Larger
closed pieces and their interfaces remain unpriced.

* The [stellar-router reset](stellar-router-reset-with-permanent-bin-vertices.md) now has a root-audited all-stage proof for the simple join initializer, with total cost `O(m+sum_b Q_b)`, bounded generally by `O(mg)`. The fixed-pole midpoint replacement handles repeated physical-edge occurrences. Root replayed both native fixtures to 801 and 817 tetrahedra with the full indexed partition retained. The audit corrected the initial scope: contracting the extraction working tree can create repeated W corners, so that initializer is not automatically eligible for this fixed-W theorem.
* Root strengthened the harmonic lemma to [degree-weighted original connector volume](degree-weighted-volume-of-bin-connector-trees.md), including unused branches incident to a connector. For a visit retiring c_v sources and descendant label set C_v, the key weight is `Z=sum c_v |C_v|`, with expectation `O(m log g)`. The words agent independently audited it. A separate parent-shifted weight has expectation `O(m log^2 g)`, also independently audited.
* The [actual initial radial inventory](initial-radial-degrees-in-the-extraction-tree.md) is stronger than the abstract degree estimate needed: `degree(AU_v)=I_v+2c_v+2+2d_v=O(c_v)` under fixed source padding. Direct child visits REMOVE the long old fine strip and leave only two old-hub endpoint caps. Exports preserve these degrees. Root independently checked the literal sector and cap tables. Combined with Z, at least half the balanced words have both original path traffic and total INITIAL physical-radial connector debt `O(m log g)`. Later history is still unpriced.
* The [four-face restoration and exact working-link reset](four-face-restoration-and-exact-working-link-reset.md) is now proved and independently audited. Contract a working connector, subdivide its common radial, and pool its selected archives outside A. Noncrossing helper bigons in `lk(R)` supply four-face router splits. Two legal degree-two At removals per helper then restore the LITERAL original A-link table; the faces opposite A keep the deposited history. Both path/fork fixtures pass the complete three-face neighbor/permutation comparison and source-parent checks, with six sequential sphere-preserving removals, at 150/158 tetrahedra. Root read and replayed the final verifier and checked the general parameter argument.
* Consequently the [all-stage pooling cost](pooling-cost-from-an-exact-working-link-reset.md) is at most `N_initial+72 R_initial+2M`, where M<=m is the number of local archives and R_initial uses only original physical radial degrees. At least half the balanced assignments now have an ACTUAL complete indexed-partition sphere realization of raw size `O(m log g)`. Historical degree at A has been eliminated. This does not beat entropy: a joint remeshing of the OFF-A deposited cells with O(m) mixed rows/runs and bounded multiplicity is still missing.
* The routing agent proved [linear class-disk registration](linear-class-disks-in-the-point-push-exterior.md) at `O(m+g)` cost, leaving a genus-b relative handlebody. Its [sphere-cap freedom certificate](sphere-cap-freedom-with-retained-bridge-disks.md), independently audited by root, retains full bridge disks and the marked mobile knot. ANY actual cap giving S3 then preserves the free-word readout. Reproducing the original exterior map is no longer a requirement; a cheap certified cap is still missing.
* The words agent supplied an [actual horizontal meridian basis](horizontal-disk-basis-after-the-class-cuts.md) for that genus-b remainder, independently checked by routing. One disk per request run has a geometric diagonal dual-loop matrix; cutting all b disks leaves a ball. Its raw class-bank boundary inventory can be `O(bg)`, so this is not yet the desired cheap filling. Actual disk slides or a different cap must reduce that cost while controlling bank matches.

All three agents remain directed to the lower bound. This is progress
through proved and audited geometric/probabilistic lemmas, not an
external wait or a blocked condition. The goal remains active.

* The [permutation-level normal form](permutation-level-normal-form-for-a-rich-hub-family.md) supplies an exact rich hub family with `(g!)^r/g` words. Its single return packet and anchor now have a separately priced `O(gr)+B_g` relative construction, including annular chart normalization. Root and the words agent audited it.
* The [inverse-paired subfamily](inverse-paired-levels-with-retained-middle-visits.md) retains exactly `(g!)^s` words in `k=g(2s+1)` leaf visits. The middle leaf visits survive the formal cancellation of each permutation with its inverse. A constant run of length ell has an actual relative port of size `O(F_A+g ell)`, where `F_A=O(g log(g+1))`. Root audited the cabling, middle-bank registration, slanted interfaces and return. Joint compression of different pairs remains open.
* The [local corridor construction](two-strand-corridors-with-constant-fan-row-count.md) has a constant number of physical fan cores per outward-and-return passage, irrespective of its length, while retaining its marked strands. Root audited this local result. The routing agent has now supplied [coherent fans inside the full support union](coherent-fans-inside-rooted-support-boxes.md), with `O(m)` internal rows and matching runs and `O(m log g)` sectors. Its exposed banks still need a priced exterior; this is not a global compression theorem.
* The routing agent's [support-topology proof](rooted-support-boxes-and-their-marked-exterior.md) identifies the unmarked exterior as a solid torus and, with stationary strands retained, the relevant exterior as a handlebody. Its inductive boundary-parallelism disks may meet later fingers. Thus no short simultaneous marked disk system follows from this topology alone.
* Root proved, and the words agent independently audited, the [harmonic extraction-tree estimate](logarithmic-depth-in-the-bin-extraction-tree.md): at least half the balanced `m=gr` words have initial source-to-archive tree traffic `Q_0=O(m log g)`. They retain count at least `m!/(2(r!)^g)`. Joining each bin's archives to a minimum-depth representative along the ORIGINAL tree has total length at most `2Q_0`. Losing bin names costs at most `g!`. These are actual initial-tree statements, not a bound on routes after subsequent pooling changes the geometry.
* The earlier eager terminal reset had general cost O(mg). It is superseded for the active construction by the proved exact-link and clone-first operations above, which give raw O(m log g) on a rich family. Their remaining target is the cap-wall compression certificate, not the previously missing all-stage access invariant.
* The [second-radial readout note](reciprocal-radial-scraps-follow-the-target-order.md) now distinguishes the two local cyclic-order substitutions. Only one recurs under its stated initialized source order. Root checked the arbitrary-block argument and replayed the corrected fixtures; the resulting radial remains sorted by target rather than by source chronology.

The quantitative bridge is unchanged: `exp(Theta(m log g))` distinguishable
inputs and `a_g m+B_g` tetrahedra with `a_g=o(log g)` would suffice. The
proved shared-fan theorem would give `O(m(1+log log(g+4)))` from
`O(m)` fixed stock, rows and ACTUAL compatible bank runs, bounded physical
edge multiplicity, and `O(m log g)` traffic. Establishing those hypotheses
for a complete sphere with a surviving inverse is the missing theorem.

## New lower-side results

Latest continuation:

* The [linear hierarchy ball](linear-ball-for-a-hierarchy-of-contour-intervals.md) now attaches all local interval libraries into ONE O(K)-tetrahedron ball. Lower cyclic balls have unused root-face ports; a child meets the older interval complex only in its root edge. Monotone interval paths have O(log log K) edges, and individual shortcuts have embedded comparison disks, with disjoint interiors on disjoint intervals. Root proved the construction and the routing agent independently audited it. Overlapping query banks remain uninstalled.
* The [coarse moment-chord box](coarse-moment-chords-with-parallel-lanes.md) has an independently audited O(g²+m) exterior and parallel-lane inventory. Actual within-pair braids move into blue endpoint boxes; those boxes receive global source order restricted to their target block. Red boxes must perform stable grouping. With priced root charts the static whole-product route bypasses historical birth/expiry filtering. Its [quantitative junction target](stable-grouping-cost-target-for-chord-compression.md), also independently audited, permits arbitrarily large finite setup B_g and requires only a per-lane coefficient a_g=o(log g).
* The [fixed-scaffold word source](../fixed-scaffold-word-enrichment.md) was rediscovered in the existing repository and is being reused, not claimed as new. It already supplies q^s/(4s) marked cyclic words at C s log(q+1)+B(q) cells. For its central ball, arbitrary internal knotting and framing are allowed; only the proper-strand endpoint matching affects the word. The static agent is developing a shared grid-disk/strip-handle implementation to try to improve this coefficient.
* The [private target-packet recurrence](private-target-packets-and-what-the-reset-forgets.md) genuinely handles every sequence of fresh left/right choices at eighteen cells per request, retaining the full right order and every receipt. Root audited the induction and replayed 80→170 cells. Left ordinals and repeated-target cohort equality are still absent. The [one-pole inverse and separator checks](one-pole-link-ceiling-for-material-inverses.md), independently audited, rule out the proposed witnesses supported in one pole link and the stated off-separator early pooling. New work concerns actual registration across links, deferred pooling, and a moving word-loop head.
* The [static interval grammar](high-arity-grammars-for-static-contour-intervals.md#linear-stock-with-doubly-logarithmic-query-length) now has O(K + q log log(K+4)) nodes. Cube-root branching gives O(K) total local interval-library stock by a telescoping s^(2/3) potential, and O(log log K) query depth. Root proved this refinement and the routing agent independently audited it. Lifetime filtering and actual junction attachments remain open.
* The [chronological chord tangle](shared-vertical-walls-for-annular-exchanges.md#relative-unframed-hole-tangle-for-the-double-star) now has an independently audited comparison of its product longitude with its left blackboard longitude. A marked annulus collar costs O(s+t), conditional on the actual routed tube and its marked end data. This removes an unspecified framing twist; it does not order interleaved fine ports at a coarse junction.
* The [lower cyclic ball](singleton-chord-tangle-in-the-lower-cyclic-ball.md) supplies a direct native carrier for that framed tangle: tetrahedra are the pairs of ordinary consecutive edges, every padded selected chord has a disjoint four-cell star, and normalizing after deletion drills its proper tube. The frontier and marked tube charts have O(h) size; the carrier still has O(h^2) cells. Root audited the facets and slit links, including the necessary socket-gap correction from three to four. Empty product-region compression remains the task.
* Root constructed a [one-face sphere seed with sparse dual ports](sparse-dual-port-seed-for-two-lane-enrichment.md): M=I+A with A^2=0 on an alternating chain, a direct sphere cancellation, and actual segment-side chord matrix -J^{-1}. Every selected port pair interlaces at most three others. An innermost pair in either family has at most three intervening selected endpoints. The diagram agent independently audited these statements and identified the actual doubled-segment flags.
* The first [opposite-signed twin selector](opposite-signed-twin-insertions-on-a-one-face-seed.md#the-fixed-seed-selector-reduces-to-a-planar-matching) has a valid group-plus-genus sphere certificate, but its admissible fixed-seed pairings are only exponential. Expanding its white vertices reveals a fixed unimodular bouquet; preserving its genus forces the new connecting bands to form a planar matching. Root independently audited this scoped diagnosis. Work has moved to a [crossed-row variant](crossed-row-twin-enrichment-candidate.md): parity-preserving permutations give factorially many trivial presentations, and the new exact candidate genus test is c(pi)+cycles(p t)=2h+1. The geometric sign audit and existence of a sufficiently large family passing this test are unproved.
* The older [paired-receipt operation](nested-pair-receipts-with-a-failed-fixed-bank-reset.md) failed its fixed destination-bank successor. The private-packet recurrence above overcomes that access-order failure for fresh targets. It does not supply the missing cohort equality or left index. Anonymous bounded-degree target graphs remain a sufficient counting target if their repeated incidences can actually be retained.

The broader construction record is as follows. The
static matching route has factorial input entropy, a protected private
cubic graph at linear surplus, and an intrinsic subgroup-core inverse
that also permits finite covers and partial readout. The source/clock
route has a linear source initializer and a private two-ended arm
archive at one spatial merger. The ordered-lookup pieces are planar
surface products with mixed cut systems and a joint compression of
their vertical walls. A new independently audited forest-contraction
theorem removes all ordinary sectors on a selected working forest at
linear exceptional cost. None yet beats the input-entropy scale in a
complete sphere construction. General upper-bound work remains stopped.

The static bottleneck is still the relative cost of the complementary
filling, or of the physical cotree sectors after working contractions.
Short homology loops are not a substitute for compatible complementary
disks. The source bottleneck is root connectivity and correct role
transport through every later spatial move. For the routing products,
the long cut-side sectors can now be removed with linear overhead;
repeated visits to the remaining binding circles still lack a
subentropy total cost. These are construction gaps, not proved
obstructions to the desired lower bound.

* [Subgroup cores and partial readout](subgroup-cores-and-partial-cycle-addresses-for-matchings.md): the directed cycle-and-matching graph is an unbased folded core in the free group on two generators. Its unique transition from matching-head to matching-tail along the cycle fixes the indexed origin, so it distinguishes all the clean matching inputs. A material carrier with finite-index loop image also suffices: its folded core is a finite cover, and the periodic word recording availability of the matching generator recovers the original cycle phase and every matching pair. Root independently audited the group and decoder. Mere edge coverage is insufficient. Partial recovery of q matching pairs on s open cycle walks has multiplicity exp(O(N)+(s+L/(2m)) log(2m)) (m-q)!, for total walk length L; this allows explicit tradeoffs between lost connectivity and retained entropy. The geometry must still supply the carrier map and recorded walk continuations.
* [Partial matching entropy margin](partial-matching-entropy-margin.md): root sharpened that inverse to log(number of outputs of size at most N) >= (q-s) log m-O(m+N) when L=O(N) and s<=m. It is enough that (q-s) log m/(m+N) tends to infinity; s need not be sublinear. Keeping all matching edges but only three-vertex pieces of the source cycle has s=2m/3 and retains (m/3) log m-O(m+N), even after forgetting the order of those pieces. This frees a proposed construction from maintaining the entire indexed cycle. A subentropy sphere realization remains necessary.
* [Direct cubic multigraph readout](cubic-multigraphs-from-merged-matching-blocks.md): contracting consecutive three-vertex red blocks in the wholly mixed chord sphere gives the same factorial-scale graph information without the full private-graph duplication. A single stellar guard on each genuine matching chord keeps it through both colour-forest passes. The actual parallel edges recover the unindexed bipartite cubic multigraph, with input fibre at most ((m/3)!)^2 6^(2m/3). Root independently audited the two passes, exact chord custody and configuration count. Larger blocks permit more working contractions but require paying their internal port permutations. Long surviving block-boundary rows still lack a subentropy cost.
* [Ribbon surfaces and complementary handlebodies](ribbon-surface-and-the-two-complementary-handlebodies.md): a degree-at-most-two bipartite graph cover with alternating rotations makes every ribbon boundary an edge-simple bicoloured cycle. The finite-cover inverse retains the matching information. For an actual genus-p Heegaard placement of the capped ribbon surface, p disks on each side and d-1 boundary-tube cocores give the complementary handlebody for its product thickening. The annular part has linear total edge crossings. Root independently audited both assertions. Cheap compatible interior disks remain missing; short homology bases alone do not supply them.
* [Linear forest collar](linear-collar-for-boundary-forest-contractions.md): disjoint disk neighborhoods of a boundary forest can be replaced by cone disks across a collar with O(K) tetrahedra for K original boundary triangles. Original outer faces and all nonforest middle arcs and endpoint ports remain distinct, including the two ports of a new loop. Root proved the construction; the static agent independently audited its relative mapping class and linear count. This frees working vertices without discarding cotree peripheral data.
* [Joint vertical-wall compression](shared-vertical-walls-for-annular-exchanges.md): successive mixed cut systems reduce each switch to an annulus. One bridging disk per switch gives a cut-open ball. All panels of one persistent vertical wall can then be replaced together by a single blue edge with two chronological bank lists, eliminating intermediate panel axes. There are O(k) fixed cells, rows and compatible runs, multiplicity at most two, and O(k+sum lambda_i) ordinary sectors. Root independently audited and replayed the exact boundary-preserving panel replacement. A native end 2-to-0 move puts the shared edge on the actual short marked end arc; the full four-flank argument includes red-loop axes. Existing shortening alone still costs O(k[1+log(2+sum lambda_i/k)]).
* [Working-forest contraction with linear exceptions](contracting-a-working-colour-forest-with-linear-exceptions.md): with h exceptional cells and r actual red edges, a physical blue forest F can be contracted after only O(h+r) subdivisions, leaving T-sum(e in F) q_e+O(h+r) cells. Link-sphere regions bound the radial feedback set, and at most one selected circular flank row per red edge needs opening. The refined combined radial and flank graphs are forests, so sequential native contractions are legal even when edges of F meet. Root independently audited this all-size argument and replayed the targeted repair certificate: one genuine radial cycle prevents the initial native collapse, while one starred page and its two neighbours permit it with final surcharge eight, independent of the selected edge's degree. The private exterior and regular exceptional occurrences remain hypotheses. In the joint-wall construction the cut arcs form a matching, so this removes their long sectors at O(k) overhead. Binding cotree sectors remain.
* [One master contour](shared-vertical-walls-for-annular-exchanges.md#one-master-contour-for-all-exchanges): every large exchange contour is a filtered interval in one O(k)-letter cyclic occurrence word. The full red tree and separate blue leaves give its two roles for each hole; red-role occurrences have suffix lifetimes and blue-role occurrences have prefix lifetimes. Ancestor-closed filtering preserves the actual socket order, and a transverse half-disk gives the chronological bank order at every binding edge. Root independently audited this all-size description. It is an ordered incidence model, not yet a physical shortcut. A rectangle replacement's new red helper is a true loop when its chronological row ends name the same cone vertex, so the working-forest theorem alone cannot delete it. Also, birth inserts a whole based hole excursion, not an ordinary vertex-subdivision ear that could be filled by one triangle.
* [Static interval grammar](high-arity-grammars-for-static-contour-intervals.md): root proved that q intervals of a fixed K-occurrence word admit O(Kg+q[1+log_g K]) binary concatenation nodes. Precompute every consecutive child-block interval at each node of a balanced g-ary hierarchy; total child incidences are O(K), so this costs O(Kg), while each query follows two boundary paths. For q=O(K), g of order sqrt(log K) gives O(K log K/log log K) nodes. The master word's lifetime filtering and a physical implementation of shared uses remain separate problems.
* [Cyclic-polytope interval library](cyclic-polytope-library-for-contour-intervals.md): root constructed a genuine O(g²)-tetrahedron sphere containing all shortcut edges (i,j) of a g-edge path and all right-extension triangles (i,j-1,j). A direct moment-curve facet calculation gives the embedding. This complex collapses to the original path, so its derived regular neighbourhood is an O(g²)-cell ball, with constant-length representatives for all shortcuts. The routing agent independently audited the facet calculation, collapse and ball. This supplies simultaneous local interval libraries at the grammar's O(Kg) stock cost. Their overlapping fan disks are not disjoint query supports; the relative query-bank attachment is still missing.
* [Two stars and moving separators](shared-vertical-walls-for-annular-exchanges.md#a-factorial-family-with-two-cut-stars-at-the-same-outer-boundary): a fixed minimum/even prephase followed by any permutation of the odd ranks retains m! inputs on 2m+1 slots and makes both proper-arc cut systems stars on the same outer boundary. A separator with fixed outer endpoints persists across every exchange whose two sockets lie on its same side. When they lie on opposite sides, the old and new separator enclose a punctured bigon containing just the exchanged hole. Root independently audited the specialization and these individual embedded walls. Each socket transfer crosses only O(log_g k) separators of a g-ary interval hierarchy, but simultaneous junctions and the g-port chamber cost remain unproved.
* [One-step inversion reduction](shared-vertical-walls-for-annular-exchanges.md#the-outer-socket-orders-and-the-inversion-table): in that factorial family the physical red sockets form a rank-ordered outer block and the blue sockets a time-ordered block. Choosing the northwest bridging disk visits exactly earlier higher hole representatives. A single actual blue tree includes the opened outer ring, both cut edges at every hole, and both inner-circle arcs minus one edge each. Buffered contraction therefore leaves at most two sectors per inversion of the representative permutation, plus O(k) exceptions. Root independently audited the orders, tree, and survivor count. The displayed matrix becomes a singleton non-inversion table under time = decreasing old rank and rank = old time, but an iterative invariant for the exceptional pieces and a sufficient size decrease remain missing.
* [Pure-blue helper complex](shared-vertical-walls-for-annular-exchanges.md#the-blue-triangular-pages-left-by-a-path-turn): a path-turn's three mixed helpers have a relative 3-to-2 replacement by the two red cones on one blue triangle. Its fresh shortcut is a free side after later triangles are removed. Root independently checked that the resulting blue two-complex collapses to the original blue graph plus the helper-free closed-stack edges. This does not remove the final mixed attachments to terminal shortcuts, and adjacent triangles may have different physical red cone germs. Those are the precise relative requirements for any grammar reassociation.
* [Short triangular cylinder diagrams](triangular-cylinder-origamis-give-linear-sphere-records.md): a transitive pair P,Q defines a square-tiled surface with genus 1+(d-c([P,Q]))/2. A triangular unit geometric intersection submatrix of horizontal/vertical cylinder curves supplies complete sphere-complementary systems and a linear-size sphere retaining the permutation action. Root audited this construction. The subsequently audited planar seam decoder reconstructs every such short triangular diagram without a seam-pairing permutation, so this particular family has only exponential size and is closed as a lower-bound target. This scoped check does not treat nontriangular sphere systems or diagrams with longer raw geometry that might be compressed. The static agent has redirected to those possibilities.
* [Private two-ended arm archives](private-two-ended-arm-archives-at-a-spatial-merge.md): clone each retained arm across a four-sided backing-link disk after all adjacent gap inflations. Its old private owner keeps both historical endpoints; its fresh owner carries the entire live interval and both switch pages. Final switches merge the working poles while preserving each degree-four private core. The surcharge is four cells per arm, independent of its width. Root independently audited the actual support and replayed the certificate checking both historical endpoint occurrences, all cores and the two common working rails. This is proved for the stated merger stage. Later spatial recloning can separate the historical face from live daughter copies; no all-stage source inverse follows yet.

* [Source-address bigon unzipping](source-address-path-bigon-unzipping.md): source-only disk folds identify the two backing rays at a requested original leaf without adding tetrahedra. Every used original edge is replaced by two resolved copies; untouched descendant components keep one shared-ray attachment. Thus the sum of all processed path lengths is at most the initial source-edge count. Fixed directed L/P/R roles recover the original tree by deterministic/Stallings folding. Root independently reviewed the geometry and inverse. The native checker resolves all original leaves in the 102-cell initializer, with ball cuts and sphere outputs throughout. The all-size contour interpretation and initial working-face repair are now proved in the following result; later spatial source transport remains open.
* [Full source contour and ordinary stock](full-source-contour-pockets-and-ordinary-stock.md): one-bank archive polygons partition the fully resolved stock into disjoint two-face-boundary balls, each containing one boundary-parallel source-contour segment. Their paths concatenate to the full ordered tree contour. For one-edge terminal chips, combine the two pockets, all six working cells, and three untouched transverse sectors; this is an actual ball with boundary C5*{p,q} and an unknotted marked source path w. Replacement by C5*w restores literal ordinary common working stock while retaining the exact labelled source quotient. Over M original fine edges in b bases the refined source axis has 6(M-b)+2b edges. Root independently audited the all-size proof and supplied both passing native certificates. This closes the initial cap-face compatibility problem, not preservation through the later clock.
* [Addresses from a connected labelled carrier](tree-addresses-from-connected-labelled-carriers.md): root proved and the source agent independently audited that any root-connected finite-role carrier mapping correctly to the fixed deterministic source tree reads each query's original address by free reduction of a root path. No chronological history or full-tree survival is needed. If the image is all of T, its saturated deterministic quotient is exactly T because a graph immersion into a tree is injective. Historical/live daughters can both be read without identifying them physically, provided both have correct labelled paths to a known root. Epsilon links are allowed only between equal original images. Root connectivity, role transport, and the number of separately named components remain geometric obligations.
* [Private copy of the whole matching graph](private-copy-of-the-indexed-cubic-matching-graph.md): zero-surplus core flips give literal matching chords; disjoint six-boundary clone disks and guarded pillows then duplicate the full cubic graph at surplus 27m. Every protected graph-edge cell has only one original red vertex and no original blue vertex, so legal contractions within either old colour retain it. Root independently read and replayed the eight-vertex/twelve-edge 188-cell certificate. The copied graph has a proposed handlebody-exterior isotopy and a bounded-size regular neighbourhood; the relative complementary filling cost is still open. The subgroup model is Z*C2 with one cyclic generator and one fixed-point-free involution, so only cyclic relabelling remains after fixing the source cycle. The clean bipartite matching subfamily still has at least m!/2 inputs before that linear quotient.
* [Compatible complementary disks](compatible-complementary-disks-for-a-private-cubic-spine.md): an actual sphere-complementary disk system of total red-cuff crossings Q, per-curve edge multiplicity D and the stated edge-simple banks gives a sphere retaining the marked cubic graph at O(D² m[1+log(2+Q/m)]) cells. Red pairs of pants have only O(m) total parallel-band interruptions. Root independently audited cellularity, the physical mixed-row construction and the shortening hypotheses. A factorial family with bounded D and Q=m^(1+o(1)) would suffice. Short abstract fundamental cycles do not supply such a compatible disk system; the scoped normal-arc count in the note excludes that particular shortcut at polylogarithmic average length. General complementary systems remain the positive target.
* [Planar gap lifelines](planar-gap-lifelines-in-the-bare-lookup-archive.md): in the bare policy a variable cell (i,j) occurs exactly when p(i)<j<i and q_j<q_i. Physical row and column facet maps realize the resulting planar drawing. Time blocks of length g yield O(k) disjoint material rectangles and residual widths O(g+k/g), hence only O(k log k) by current shortening. Root independently reviewed and replayed the occurrence checker. The note now also proves that every full parameter component is a planar-surface product handlebody: free end extensions locate an event in each hole; selected columns connect holes to the outer face, while earliest-event rows connect them to strictly earlier faces. Both are complete disjoint cut systems, forcing both vertex-fiber families to be trees. Root independently audited this all-size proof. A disk component can be coned with its actual boundary, and removing T sectors to leave only disks gives O(k+T) cells. Positive-genus components still require the correct relative meridians; their cost is not yet subentropy.

* [Perfect matchings in four-cell stars](perfect-matchings-in-private-four-cell-stars.md): an actual degree-four edge link records each pair of indexed column vertices. Both working row halves can be deleted by relative-ball replacements while keeping those stars, yielding m*t+8m cells for t=2m. Root's complement-clone/collapse replay preserves all exact witnesses and column edges. After protecting t column-cycle sectors, the normal form has O(m) rows and compatible bank runs, giving only O(m log m) by existing shortening. The required new estimate is o(m log m); row-owner identities are no longer part of the protected data.
* [One source interval in the layered archive](one-source-interval-in-a-layered-backing-link.md): the two source-bank address trees give one disk with boundary O(1+d_a+d_b), after a bounded archive refinement and with the stated compatible live-sector attachments. Root independently audited the construction and preservation of semantic edges under B-face and B-tetrahedron stellars. This does not coalesce the two endpoint rays or establish a cheap simultaneous family of disks.
* [Young routing words on an epoch](one-working-root-slot-by-adjacent-attachments.md): for H writes of the unmarked one-slot policy without dominant lifts, the route below the current root edge and before the first pre-epoch edge takes at most 1+3H distinct consecutive rank cells. Root independently audited the fresh-prefix/old-suffix induction and retained-root exception. Word lengths, overlapping lifetime stacks and the global auxiliary-cell cost remain unbounded at the required scale.
* [Whole-lifetime unary rectangles](online-rectangle-shortcut-hubs.md): under the one-slot policy without lifts or internal anchors, a certified physically simple, payload-free strict interval stays intact in every used daughter. All its later whole traversals form one actual P*I stack. The relative complement replaces s*d cells by s+d+1, with one auxiliary row and one cap. Root audited the argument after explicit radial-occurrence and parameter-boundary conditions were added. No affordable disjoint cover of all long unary words has been proved.
* [Balanced original-source initialization](one-source-interval-in-a-layered-backing-link.md): prepare the source tree by median splits before the input program. For b base intervals with M fine edges, exact surplus is 12M-8b, and each original station has depth O(log W) for maximum base width W. Root independently checked this and the original-ordinal decoder. With b=O(B), M=O(Bh), W=O(h), B=2^h, named roots cost O(Bh) bits and one original base interval has O(log h) extraction boundary. Fragmented packets, later guards, shared spatial rays and compatible shortening of all collars remain open.

* [Complete cap normal form](paired-record-fans-and-the-baseline-row-polygon.md): in the single-mark, distance-three family, all modified caps partition into O(m+g+t) actual suspension fans and exceptional pairs. Baseline caps group into P equal-interval subpolygon patches. Both kinds exchange to mixed rows with simple rims, and their actual bank matches admit O(P+m+g+t) compatible runs. Root independently audited this joint count and previously replayed the entire material substitution. If Q is the raw cap length and A=P+m+g+t, relative shortening gives N=O(A log(2+Q/A)). No sufficiently rich family with a subentropy bound on this expression has been proved. Monotone priority can reduce P while making Q large; random priority controls Q without the required control on P.
* [Private working rows](private-working-rows-with-retained-index-cores.md): every original row can acquire a fresh working vertex linked to its original indexed vertex by a private degree-two core, at exactly six additional tetrahedra per row. Root proved the sequential construction; the source/inverse agent independently audited it. Root's native full-sequence checker follows the same marked tetrahedron-corner occurrences through all eleven clones and retains all eighteen selected incidences. Parallel edges must be tracked by occurrence, not endpoint names. This retains an inverse under enrichment; it is not a cheap global selector.
* [Branching visits under imports](frozen-inner-slot-blocks-at-median-imports.md): immutable inner slot blocks give a record charge of O(log k) expected visits per online-born binary separator. With O(k) separator births, the far-median policy has O(k log k) expected branching visits. The one-root, dominant-child and anchored variants satisfy the same invariant and give O((k+E[S]) log(k+1)) with S anchors. Root independently audited the record proof and distinction between an old inner block and new exterior imports. Unary corridor traffic is not included.
* [Two-ended native source choice](two-ended-source-choice-for-the-native-bank.md): choosing either endpoint of the remaining source interval realizes either rank bank without losing the source/target inverse; at most one endpoint bit per write is needed. Root audited the contour argument and independently replayed mixed endpoint choices. The bare no-import policy still has the exact skip-cost formula in the note. The positive construction permits adaptive banks inside the richer routing policies; no improved global cost is claimed from it alone.
* [Distributed source-tree splits](distributed-source-fans-through-a-temporal-graft.md): a repeatable relative-ball split of a source fan costs twelve additional cells, retaining earlier source-tree edges and an actual edge to the pivot. Root has now independently audited the two replacements and exterior custody induction. Root also supplied the finite-mark inorder decoder for original source ordinals in this repeated-split state, with independently named roots explicitly priced. The two working banks still have distinct physical backing rays behind the archive; compatibility with spatial rejoining remains open. This is not a completed clock-depth inverse or reusable selector.
* [Persistent sources through temporal splits](persistent-source-trees-through-temporal-splits.md): root proved and the geometry agent independently audited the full temporal extension. On each bank the working chip fans and caps form a disk; conjugating the ordinary relative temporal move by the same boundary-disk replacement on input and output fixes all actual archive attachments. For q coarse intervals and s<=q-1 necessary chip splits, surplus is 12s+8q+16. All earlier tree/pivot edges and source ordinals survive. Separate physical Bz rays on the two banks cause no temporal problem, but remain a missing interface for spatial rejoining. This advances one entire stage of the clock construction, not the final counting theorem.
* [Whole source archive in one backing-link disk](whole-source-archive-in-a-backing-link-disk.md): root proved and the geometry agent independently audited that every source split replaces two triangles by eight on each B-link bank, with the same four-edge boundary. Thus an entire original source interval, including its arbitrarily large archive, still occupies a quadrilateral B-link disk. It can move to a fresh backing pole at surplus four, or six with a retained old/new core, while preserving all source-tree and pivot edges in the fixed base quotient. Root's new native checker performs four splits and the whole clone, preserving all twelve record edges and sixteen base self-pairings, with sphere topology throughout. This concerns the whole interval; selecting proper temporal/spatial subintervals still needs an aggregate boundary-cost estimate.
* [Monotone cap bars](time-slices-and-horizontal-cuts-in-a-bar-contact-graph.md): increasing row priority gives O(m+g+t) interval bars with original blue row coordinates and actual vertical bank overlaps. A generic height slice is a path, but this does not by itself make global forest reconstruction cheap. The note's independently reviewed two-storey example requires quadratically many horizontal cuts to eliminate all cycles. The active target remains weighted surviving contacts or a relative filling for an entire region, rather than the unsupported blanket forest conversion. No sphere-enumeration upper bound is asserted.

Earlier in this continuation, root derived the terminal-subtree
promotion credit, and the geometry agent constructed a single-root-slot
normalization at O(k+S) fixed cost. Root independently reviewed and
replayed its unmarked implementation. The singleton-leaf quadratic
calculation applies only to the stated unmarked rule without the new
dominant lift, not to the main initialization or sphere enumeration.

* [Terminal promotion credit](terminal-promotion-credit-in-median-routing.md): with native terminal depth D and complete terminal subtree mass m, total pending depth changes by at most -1-(D-1)m+A, where A is the weighted depth added by the median join. This retains shortening of every surviving terminal descendant. A fixed balanced Cartesian shape retains (k-1)! exp(-O(k)) query orders and has the exact conditional next-gap probability g/n. These give a precise drift expression, not a global traffic estimate.
* [One working-root slot](one-working-root-slot-by-adjacent-attachments.md): consecutive exposed root pieces can be joined across their actual empty-of-ports angle, keeping all future source pages on the exterior working radial. Median and heaviest-piece variants cost O(k+S) fixed cells. Root's independent nine-query replay retains native matches and S3. The note includes the independently checked singleton-leaf quadratic-traffic calculation, and explicitly separates the unmarked replay from the general anchored port-order argument.
* [Sparse incidence pruning](pruning-a-sparse-incidence-join-by-random-row-priority.md): a t-by-g matrix with m marked entries has a sphere construction of size O((m+g+t) log(2+gt/(m+g+t))) with actual marked cross edges and both indexed core cycles. A common random row priority permits native relative-ball deletions; interface mismatches are bounded by harmonic last-priority events. Root independently audited the all-size gluing and probability proof and read and replayed the verifier. This improves the earlier square-root sparsity dependence but still reaches only the input entropy scale. The surviving caps occur in remotely joined pairs; shortening one end without its mate is not justified.

Current theoretical targets are a subentropy patch/length bound for
the complete static cap normal form, and a unary-traffic estimate for
the routing policy with dominant lifts and economical anchors. The
geometry agent separately studies source custody through spatial
folds. A plain chart fold splits the old U and coalesces private B
names, losing the previous cheap source association. Initial order
along a common binding alone does not restore terminal source custody.

* [Rooted caps and a fixed-root tree batch](refunded-digon-hub-mergers.md): a length-d slit has balanced caps of at most 2d triangles each, all within distance two of its chosen boundary root. Every surviving old direction satisfies both d_new(x',R)<=d_old(x,R) and d_new(x',R)<=d_old(x,slit)+2. Root proved these statements and the inverse agent independently audited them. One group can consequently consume a connector tree S at total path cost at most |E(S)|+2t for t required mergers. This is a bound for one fixed root, not for successive different bins. The native rooted replay checks all old direction flags and all cap directions, not only the selected contacts.
* [Direct mirror slits](direct-mirror-slits-and-a-persistent-receipt-edge.md): in the standard coloured initializer the refunded three-stage write is exactly the direct slit at U, with identical old and new face tables. Root's independent nine-write comparison verifies that identity. Terminal grouping may therefore use any simple path in the full U link, including the former K directions. The passive V readout remains outside the support. Applying this relaxation to a different initializer's special source witnesses still requires its own custody proof. A selected-only common receipt edge and an exact six-cell source initializer offer further local constructions; full reuse and source custody remain open.
* [Partial equality forests](partial-same-bin-forests-suffice.md): for g^q source assignments, an output-decodable candidate graph of E edges containing r independent correct equalities has fibre at most binom(E,r) g^(q-r), before the explicitly exponential marking allowance. Root independently audited this counting lemma. At N=O(m), E=O(m), even r=o(m) suffices if r log(g)/m tends to infinity. With r=Theta(m), lists of g/f(g) candidates suffice for any f(g) tending to infinity. The geometric construction of such lists on an entropy-rich input family is still missing.
* [Weighted-median consolidation](weighted-median-consolidation-of-the-newborn-far-list.md): a newborn payload-free far list can be replaced by one weighted-median tree on its old child roots. Every local reroot uses at most three pillows; the root-degree ledger bounds the sum of newborn list degrees by O(k), hence all these fixed cells cost O(k). Unlike full detachment, visited subtrees and internal native payloads remain. The resulting size estimate is N=O(k[1+log(2+Q/k)]). Q=k^(1+o(1)) on a sufficiently rich permutation family would suffice. Root read the construction and ledger and independently replayed the physical verifier: 18 writes, 64 ordinary sectors, 28 median pillows, 904 cells, with all native matches and S3 checked. These finite values verify the local invariants and supply no asymptotic traffic estimate. The localized depth inequality in the note identifies root-slot shrink factors as the remaining cost to control.

The clock route need only recover a slowly growing number g of depth
bins. An arbitrary-assignment reusable selector would even bypass the
clock machinery: m indexed proxies with g seeded groups encode
g^(m-g) partitions. A construction of size C m+F(g) with absolute C and
exponential marking ambiguity would suffice, taking m much larger than
F(g)+g. A single reusable survivor register is no longer needed:
independent surviving intervals suffice. The remaining geometric gap is
observable pooling of local receipts belonging to the same global bin,
with per-proxy cost o(log g), while retaining the static source inverse.

* [Independent surviving intervals and common-edge exports](one-sided-subregister-extraction-and-late-bin-pooling.md): root independently checked the literal complete-strip induction and the total 20m-cell extraction surplus. Every visit retires at least one proxy. A further eight cells per visit export its archive onto the same original physical AB edge; the old source-to-archive spoke survives. The source order is recoverable through marked private owner helpers even after disposable guards merge with B. Root independently replayed the exact export, 96 to 104 cells. Total surplus is at most 28m. This encodes local groups; their global bin-equivalence relation is still missing.
* [Exterior tree and two common directions](one-sided-subregister-extraction-and-late-bin-pooling.md#a-surviving-exterior-tree-connecting-all-local-receipts): each visit retains actual AWU and AUT faces in lk(A), making a rooted tree with one working node and one archive leaf per visit. Root derived and the geometry agent independently checked its physical incidences and custody. The working-node tree can be merged into one AW using two cells per visit, keeping every archive AT and ABT. Thus extraction plus export plus this initial consolidation has surplus at most 30m. Later pooling can split the common directions; this initial tree does not by itself price all subsequent separators.
* [Refunded digon mergers](refunded-digon-hub-mergers.md): the fresh centre-to-middle edge of a two-edge link merger has a four-cell star and forest bigon and pillow graphs. Its immediate collapse removes all four helper cells, retains the true endpoint merger, and joins the corresponding exterior physical edges. Applying this to the first and last digons of a hub write closes the old exterior path into a separating cycle; only its caps remain paid, at most 2d cells for a length-d path. Root's new native verifier carries nine crossing and shared-class writes from 96 to 178 cells, preserving the passive readout and one working hub after every step. The inverse agent independently audited the all-size collapse conditions, colour preservation, and the separating-cycle argument including d=2. No asymptotic distance estimate is inferred from the fixture.
* [Normalized ordered lookup and logarithmic row cost](b-only-ordered-lookup-after-header-removal.md): all three fresh headers can be removed after each write at total fixed cost O(k+S), preserving native payloads and allowing genuine physical bb loops. The geometry agent checked the actual final row interfaces and obtained N=O((k+S)[1+log(2+Q/(k+S))]), where Q is total ordinary fan length and S the number of paid interior marks. Thus S=O(k) and Q=k^(1+o(1)) on an entropy-rich permutation family would suffice. Root independently replayed the normalization and audited its recurrence. Root's singleton-gap argument, independently checked by the geometry agent, gives E Q=Theta(k^2) and expected logarithmic row sum Omega(k log k) for the bare unmarked uniform rule. Sparse anchors or a different entropy-rich policy remain necessary for this route.

The [periodic true-seed stock](periodic-true-seeds-on-an-open-binding-rail.md)
now has root's independent review of its relative coalescing, collar,
linear size and constant-factor simplicial conversion. It supplies a
clean unbroken span of repeated true bin names; repeated alphabets
already had an earlier branched-cover initializer in the repository.
The reviewed physical-spoke bound is at least gt-t+1 distinct spokes
at either endpoint over gt ports. Repeated true names therefore do
not automatically provide shared physical spokes or arbitrary
proxy-to-bin access. This remains a supply construction, not a
pooling theorem.

* [Coarse bins and anonymous groups](coarse-clock-bins-and-anonymous-proxy-groups.md): root independently audited the causal inverse with at most ceil(h/g) choices per report, and the O(B log h) group count for polynomially many nonempty groups per birth node. This removes the requirement to encode each full temporal name. The per-proxy geometric cost must be o(log g), with uniform inverse constants.
* [Direct seeded-partition reduction](reusable-selector-direct-set-partition-reduction.md): root proved and the inverse agent independently audited the sufficient arbitrary-assignment criterion g^(m-g) at size C m+F(g), including the exponential finite-marking loss and size pigeonhole. More generally per-proxy cost C(g)=o(log g) suffices. It yields an unbounded exponential rate if the selector exists; it does not assert that construction or every-exact-size padding.
* [A paired single-sector lift](lifting-an-internal-pending-sector-with-its-placeholder.md): a two-cell pillow isolates one passive marker and leaves a literal paired placeholder at its old position. Root independently read the table and replayed all seven neighboring lifts, 35 to 49 cells, checking the private circles, cores and retained order. Future enriched transport and a retirement label still require proof.
* [Blue-loop lookup pages and retained payloads](blue-loop-lookups-and-retained-native-payloads.md): true equality of the two blue endpoints does not obstruct a two-cell radial transfer when the actual radial sides differ. Root independently replayed eight later writes to a 347-cell sphere, including an ordinary meridian using the new Vbb page and promotion that leaves a native payload on its exact old bank. This removes a modeling restriction; it does not bound total transfers.
* [Pinned cuts under imports](fixed-cut-records-under-imports.md): root independently checked the online fixed-cut record argument. Previously unpinned separators can enter a sealed list without invalidating its high-degree expected-visit bound O(T log k/H), provided a pinned token's supporting intervals never enlarge. Promoting an already sealed branching child would reset that support and remains outside the bound.

Cost caution: an O(n log h) bound on wrapper traversals cannot be
converted to O(n log log h) total size by ordinary-row compression if
each traversal adds a fixed chord or merger. Those helper cells would
already contribute O(n log h). No such improvement is claimed.

Current next checks: fixed dirty phases and fixed arm reversals preserve
the clock entropy, but making a report readable still needs an actual
internal-release construction and a causal selection argument. An O(n)
total observed-contact bound does NOT supply the needed probability of
surviving all contacts. Keeping a report forever at a favorable arm end
also prevents it from becoming a central clean pivot. The previous
interior data-witness construction remains useful, with event-age
recovery through its reused H source still open.

On the integral side, a fresh far owner radial now has a verified stellar
subdivision into a genuinely new true owner at cost 10+2s, where s is
the number of fresh chords. Root independently replayed all subsequent
routes and matching. The intended application is retiring a lazy interval
wrapper at its first entry; the changed near-bank policy, multiple
simultaneous wrappers and global traffic bound remain unproved. The
earlier all-cap forest application is still REDUNDANT with the existing
arbitrary-forest theorem and supplies no new saving.

* [Fixed dirty phases preserve clock entropy](fixed-dirty-phases-preserve-clock-entropy.md): the fixed-table Gaussian argument, packet counts and original-slot inverse retain h^M exp(-O(n)) programs, including a prescribed phase per old packet. A preselected ensemble of L tables has a common valid offset set of size at least h^M exp(-O(Ln)); choosing a table independently then avoids validity-induced phase bias. Root and the inverse agent independently checked the estimates. Arbitrary per-packet native geometry and readable report selection are separate obligations.
* [Adaptive contacts need a counterfactual bound](adaptive-contact-selection-needs-a-counterfactual-bound.md): q=2^h reports can test common bits until their first mismatch, with exactly 2q-2 total contacts in every outcome but only one completely successful report. Thus selecting a mask from short observed runs and assigning each a 2^(-K) success probability is invalid. A sufficient hypothesis controls the length of each all-favorable counterfactual run with requirements fixed before each fresh bit; that hypothesis has not been established for the clock geometry.
* [Reversed phases and escaped bundles](open-dirty-phase-reversal-and-escaped-bundle-anchors.md): a whole-register reversal realizes the alternate global dirty phase. Whole escaped tails, following an extreme arm without interior cuts, can be anchored at O(B log(N+B))=O(n) bits and recovered by an ordered merge forest even with fixed reversals. Root independently checked this conditional inverse. Separately, a tagged site that stays an extreme data position through only interpacket releases cannot reach a Gaussian central clean pivot; a readable internal release is necessary for that strategy.
* [Two relative limits on checkpoints](two-relative-limits-on-opposite-bridge-checkpoints.md): the fixed single-strip boundary leaves no extra interior incidence at a restored literal source vertex, and a retained proper source disk separates the two ends of its passive strip. Root independently checked both relative arguments. They restrict those exact supports; they do not exclude exterior modifications or different source designs.
* [Fresh far-owner proxy replay](verify_fresh_far_owner_proxy.py): root read the literal edge-stellar map and independently reran all 11 writes, including ten subdivisions, to a 642-cell sphere with all future model/material routes and marked pair readouts intact. Every selected fresh radial has 10+2s sectors even after earlier subdivisions. This is a local construction certificate; no subentropy global cost follows from it alone.

* [Interiorizing the tagged data](a-data-station-as-a-clean-boundary-witness.md): the six-sector first-live edge can be refined at e before shielding, leaving w inside the active arm and still on the old first bridge. Root read the table, added physical e--H_x and distinct-vertex assertions, and independently replayed the 804-cell sphere. The e source is an actual three-face disk on the working A/C rays. Its interior H_x is a previously used witness, so the repeated lookup requires a new age/custody inverse; its ordinary pending itinerary is not automatic.
* [Interior radial split and a corrected forest baseline](all-cap-transfers-with-a-triple-forest.md): root independently replayed the 520-cell primitive retaining both ordered L daughters, merging one, then peeling the other when middle and child share a true owner but have distinct V radials. All future routes and matching survive. The all-cap forest has 3B-1 components, independently checked by the inverse agent. Root caught that ordinary whole-owner mergers already realize this forest: the resulting sum of logarithmic leaf-rank weights is an existing bound, not a new improvement. The bulk primitive still needs an application permitting additional compatible compression.

* [A data station as a boundary witness](a-data-station-as-a-clean-boundary-witness.md): root independently checked the modified source disk and pillow table, then replayed both spatial parities and the final shield to a 798-cell sphere. The first-live bridge witness is the actual working data vertex; its unique AC face has the correct working A/C rays. Restoring its ordinary six-cell pickup gives an 802-cell sphere. This verifies a local event-to-data incidence. Keeping that data site available through later compulsory guard cuts is the next unresolved requirement.
* [One charged spoke per cap](cap-spoke-cost-as-packet-start-variation.md): the wrapper can use the immediate next right start r_i as its threshold. Root independently checked that the previous rank donor carries only targets below r_(i-1), while the paid left donor carries only targets above it. Consequently only the left residual survives when r_i rises, and only the right residual when it falls, with support inside the crossed rank interval and O(1) exceptions. The first cap has only bounded fringe. The same compatible merger forest and full-successor readout apply. No bound below the entropy scale is inferred yet.
* [Unmarked initialization](unmarked-native-initialization-for-sparse-parent-reports.md): the inverse agent independently audited the 12M-cell C5*C_M source stock and the fixed collapsed words. Original reference strands are unnecessary for the sparse parent-event inverse; its newly born event tags still need their own full custody proof.

* [Constant-cost external passages and a compatible forest](cap-band-conservation-and-the-upper-cycle-tail.md): external cards passing through a cap can remain behind their old owner for the single intervening query, then move together by one radial peel and one whole-owner merge. Root independently audited the all-size operation and replayed its native checker (516 cells, all target routes and matching preserved). Cap-rank chains, intact leaf chunks and these direct leaf-pair mergers form a compatible forest. Only designated leaf-gap rank transfers and internally supported spoke transfers remain paid. Their raw bound is proved; the spoke sum is O(Bh^2), and no subentropy total follows yet. This is a new geometric alternative to bounding the original weighted-cycle graph.
* [Native deferred refill](deferred-child-refill-on-a-native-fringe.md): root independently audited the relative five-sector refinement with cost 12k+3 and replayed the four-site check, 984 to 1035 cells, retaining the same tag/working Aw and all source germs. The intact-fringe hypothesis is explicit. A later auxiliary buffer or restored descendant can still cut the reference path; the local refill does not settle full lifetime custody.
* [Total contacts of adjacent live fringes](total-contacts-of-adjacent-live-tag-fringes.md): under an actual same-rail, no-other-live-data arc invariant, only the two adjacent data sites can own a tag hit by a guard cut. O(n) coarse cuts therefore give O(n) total active contacts, and a linear fixed mask can have bounded TOTAL contacts. Root and the inverse agent checked the charging. An internal opposite half may still lack its source ordinal; bounded contacts alone do not give a cheap inverse.
* [Favorable-bank decoder audit](favorable-bank-clock-decoder.md): the conditional inverse now explicitly covers the even handed cases, the odd-case native obligation and the measured tag-to-H_v subarcs. It identifies a further lifetime gap: a compulsory buffer t past H_v may later be cut, even after H_v itself has a decorated pending readout. Work now examines terminal absorption of the empty tag corridor and recovery of internal opposite cohorts. The binary-parent entropy reduction remains valid.

* [Binary-parent masks remove the handedness selection gap](binary-parent-masks-remove-the-handedness-selection-gap.md): root derived a linear supply of disjoint bounded binary-parent intervals from the audited leaf count and logarithmic interval budget. Both children are genuine future queries. The geometry agent's index formulas give exactly one favorable semantic side at every interior parent. Choosing that child, omitting the globally rare long binary waits, then fixing the mask, roles and complementary clocks retains h^q exp(-O(n)) records for q=Theta(n). The inverse agent independently audited the counting. This replaces the unsupported favorable-residue assumption for an arbitrary leaf mask. The selected child can have descendants, so its actual geometric source still needs an extension.
* [Deferring a bounded child interval](deferring-a-bounded-child-interval-until-its-root-query.md): at word level, collapse a disjoint chosen child interval to its root x until x is queried, then restore its original ordered slots. Earlier outside pivots cannot divide that interval, and dirty moves carry whole arms. The inverse agent independently checked semantic addresses, positivity and the nonleaf-root causal inverse. The preferred one-sided variant defers only slots between parent and child, leaving the far side intact. Native refill must still preserve the actual data tag, H source, inert flank and later descendant sources.
* [Deliberate crossing and ordinary stock](deliberate-guard-crossing-and-packet-residues.md): root independently replayed the widened source checker to a 979-cell S3 with both next guards' six-cell sources on the first live bridge's actual AC rail. The two tag parts are intended to reach the two banks of a later known guard crossing. The note separates its precise residue conditions from the unproved full custody and readout. Short waiting alone does not imply favorable residue; the binary-parent selection above addresses that counting issue.
* [Private rail births and binding joins](private-rail-joins-and-the-binding-arch.md): root independently checked and replayed the marked-occurrence proof that the two switches and data arch preserve inherited cyclic orders and join free circles at birth. There is no new handle in these local joins. The separate [all-sector unshuffle calculation](genus-of-an-ordinary-rail-unshuffle.md), also audited, has genus at least k-2 for 2k alternating carried sectors. It blocks a blanket planar transport of every old sector, without deciding the genus of the selected output-pair matching.

* [The tag corridor and its source cut](three-cell-tag-corridor-and-a-source-cut.md): root independently replayed the reordered two-switch repair and checked its actual tag stars. Both Cr-opposite tag cells belong to the b-side AQ edge, so the proposed common-Cr pairing is false. The exact short corridor is AC*path(Q_b,r,w,Q_w). A five-cell triangulation supplies a chord at surplus two but removes its ordinary ACrw source sector. Root proved, and the geometry agent independently checked, that an ordinary ACz source disk in this corridor separates the two tag-edge interiors. An off-binding tether disjoint from that disk cannot repair this support. The next alternatives are an ordered binding-bank inverse or an explicitly cut and recoverable marker; this is not a universal impossibility theorem.

* [Polynomial owner threshold on random balanced priorities](polynomial-owner-threshold-on-random-balanced-priorities.md): root independently audited a high-probability O(n log h) bound on the full geometric cycle cost. For uniform leaf permutations or uniform heap-linear extensions of the fixed balanced Cartesian tree, all cut packets have O(h^2) future-cuttable leaf segments with probability at least 1-n^-2. Exact upper-run localization gives O(h^3) birth inventory at every original leaf query. Every time spoke has a leaf endpoint, so its weight is O(h^3); the other edges are rank-chain forests. This preserves Omega(n log h) input entropy and reaches, but does not beat, that cost scale. The stricter depth-layered priority law is excluded.
* [Remaining cycle-density criterion](sublinear-threshold-cycle-density-suffices.md): root derived a sufficient next estimate using that polynomial cutoff. If E beta(G_{>=ceil(h^epsilon)})=o(n) for every fixed epsilon>0, then E L=o(n log h). A half-size input subfamily, the existing geometric inverse and tetrahedron-count pigeonholing would then yield superexponential uncoloured sphere counts. The criterion is not yet established; the note proves only the implication.

* [Right-spoke internal weights](cap-band-conservation-and-the-upper-cycle-tail.md): a right packet beginning at a fresh optional cut has zero restricted internal paid weight. Original first-cut ages of right starts have an exact geometric distribution, but an audited age-one construction already has exponentially large internal weight. Root independently checked these structural statements. Age by itself therefore cannot supply the needed density estimate; no improvement beyond O(n log h) total cost follows yet.

* [A spent pole keys a first live bridge](spent-backing-pole-identifies-a-first-bridge.md): the b-fan variant uses the registered endpoint a as the second source endpoint. Its actual ACbH_a tetrahedron shares a full ACH_a facet with the first live bridge. Root independently read and replayed the checker to exit zero: 988 cells, bH edge 904, H 188, first bridge 868 on AC rail 350. The data spoke matches both current Aw and H_w through all stages. Passive-support exclusions give conditional custody, but outgoing ordinary source stock and an all-stage construction remain unproved.
* [First-generation batch inverse](first-generation-pending-batch-inverse.md): with that actual tag-to-first-bridge association and ordinary later transport, root independently checked that bounded candidate spines, reverse-retirement concatenation and one subset mask per first-pooling batch recover the source ordinals at O(n) bits. No separate event number per tag or reconstruction of unrelated later generations is needed. A short data-release delay does not bound the pending bridge's lifetime. This is an inverse under geometric custody hypotheses, not their proof.
* [Named forks do not date tips](fork-edges-do-not-date-cohort-tips.md): the inverse agent's abstract ordered-split model admits (h!)^B birth assignments with the same named plane fork forest and terminal data tips, when inserting new tips at arbitrary positions among inherited tips is permitted. Root independently checked this precise abstraction. It proves that fork names alone cannot supply the missing birth information; it is not a counterexample to the native enriched chart with additional bridge incidences.

* [Cap-band conservation and the large-weight tail](cap-band-conservation-and-the-upper-cycle-tail.md): the actual incoming and outgoing card inventories telescope along a full cap band. Disjoint chronological collector windows bound its total spoke weight by O(B). The threshold-cycle increment over its two children is O(min(2^d,B/k)), and is zero when k>2^(d+1)-1. Summing gives beta(k)=O(B^2/k^2) for k>=sqrt(B), so the entire logarithmic cost above sqrt(B) is O(B), uniformly in the leaf priorities. Root independently audited the proof. The intermediate range remains uncontrolled at the required subentropy scale.
* [Internal-target projection](internal-target-projection-for-owner-gates.md): root proved, and the clock agent independently audited, an exact reduction of transfers supported on a rank interval I. Delete queries above I and replace each remaining below-I block by one sentinel. Paid transfers between internal owners, restricted to cards supporting an internal target, are unchanged. For a height-d node with R=2^d leaves there are at most R(1+h-d)+1 sentinels. Every card on the rank-side edge of an internal cycle minimum is internal, so its full weight is preserved. The higher-rank bypass and full cycle rank are not asserted to survive projection.

* [Bounded-genus inverse](bounded-genus-band-inverse-with-few-source-components.md): a specified O(m)-size source with k components and actual completed genus at most g has at most exp(O(m)) k! (2g)! compatible band pairings. The sharpened factorial bound has independent review. For n=Bh, B=2^h, k,g=O(B) cost only exp(O(n)). The missing application is extraction of the source with those genus and component bounds and a valid clock inverse.
* [Compatible enrichment masks](sparse-compatible-enrichment-masks.md): O(n) pairwise conflicts on a fixed linear-size clock mask still leave a fixed linear-size independent mask carrying h^q exp(-O(n)) records. This prices asymmetric local rules requiring an ordinary partner, provided their actual geometric compatibility and deletion rules are proved.
* [Outward source transfer](two-lane-connector-with-a-global-source-rail.md): after the registered rear replacement, a 3-to-2 move, a 2-to-3 move and one pillow create a direct Qw edge past the working guard r while retaining Qr. Net cost is two additional tetrahedra. Root reran the strengthened native checker and checked the relative-ball tables. The replacement ACr page and untouched H_w match the working edge germs.

The next-generation rerail of the outward transfer failed its actual meridian-side test: after repairing the source spokes, the new receipt and w were still in the same link component. The [meridian separation argument](clean-leaf-clock-from-a-terminal-suffix.md) explains why an unchanged private path disjoint from the binding cannot cross the separating pages. Being an interior word position does not release w.

The new [binding-loop attachment](archived-binding-loop-for-an-outward-site.md) instead merges the private Q into the binding while retaining its old AQ edge as a seven-cell loop with r and w ports. A three-facet path links the parent small cap to that loop. Its native 738-cell sphere has been independently rerun and the actual source germs checked. Root then constructed a stronger data-side arch: it makes Qw the SAME physical edge as the working Aw and original H_w spoke, while retaining the loop and distinct AC tag. Both adjacent arch choices pass. Future cuts may turn the loop into an edge between binding daughters.

A [fresh pending marker](replacing-a-clean-birth-pending-marker.md) costs three tetrahedra and is now checked in that chart. Its unique ACZ page is literally between both working l/r source pages on the ordinary global AC. This corrects the earlier unjustified assumption that the OLD bridge must remain in a newly registered reserve. Tag-Qr and Zr meet before the next source cut; restoring their association after that cut remains an explicit readout obligation. The geometry agent has carried the special chart through r, then v, then an actual w query, preserving S³ and the old tag's working A incidence, at 1064 tetrahedra. Root read and independently reran that fixture and the original spatial-bridge baseline after its physical corner-traversal correction. The full two-parity marker itinerary, semantic word routing and reusable all-level support argument are still under audit.

The ordinary [open-end suffix theorem](clean-leaf-clock-from-a-terminal-suffix.md) is now proved from the four-arc AC link tracing and independently audited. The strengthened native replay checks actual AC-H-D pages through unmatched escape and the next split, at 1832 and 1876 tetrahedra. A marker follows t b 0^R 1^S, giving at most four possible clean ancestors.

The [pending merge-forest inverse](pending-cohort-pairing-by-merge-forests.md) then recovers ALL regular pending generations, including dirty first births, at exp(O(n)) ambiguity. Within a spine, terminal words read in decreasing retirement order are the inorder of a plane forest; its heights supply the internal birth times. Historical rail order pairs the actual bridge halves. The clock agent independently audited the forest and native ordinary bridge hypotheses. This avoids a free age label per dirty birth. It does not pair arbitrary opposite records inside clean data arms or validate altered enrichment sources.

The [incidence-budget readout lemma](incidence-budget-for-clock-readout-paths.md) allows high-valence private w/H stations: bounded report multiplicity at distinct private stations still gives total exp(O(N)) path ambiguity. It does not permit arbitrary continuations at an unrecorded shared global pole.

The [ordinary clean-query port theorem](clean-leaf-clock-from-a-terminal-suffix.md) now identifies a same-daughter H/AC incidence after either spatial parity. Root read and reran the 1043-cell full-parity checker. It also checks the first cap-to-bridge routes on both current banks and the inherited enriched source. This theorem assumes the proxy has reached a valid clean query; it does not by itself prove the special attachment's earlier routing. Opposite records at interpacket clean seams can be included as optional satellites of pending forest leaves; arbitrary internal opposite seams still lack that rule.

The next complete interior opposite fold shows that special ACZ moves into the clean child in the tested orientation. Its placement at birth does NOT establish the pending-forest itinerary. The tag-r port does reach the next first source's H/bridge, but a later e-to-v rerail displaces that bridge too. The active repair is to register the working fine edge globally at birth, eliminating the later rerail. A source one level after the parent would then give a bounded-lag causal report if its material association and spatial ordinal survive. Both all-level routing and the corresponding mask remain to be proved.

The lower search now also has an independently audited [bounded first-release delay reduction](bounded-first-release-delay-on-a-linear-mask.md). Every fixed linear parent mask contains a fixed linear submask whose first dirty-to-clean release takes only a constant number of transitions, without assuming favorable packet residues or independence. The [completed-sibling decoder](causal-clock-readout-at-dirty-to-clean-release.md) permits a depth-first information order: finish one sibling, read an individually certified report there, then enter the waiting child. Per-fork majority choices and fixed-mask pigeonholing preserve h^q exp(-O(n)) entropy. Root audited its nested-fork induction. Actual cross-report incidences are still required.

The global guard registration has a valid native implementation in [the guard-rail checker](verify_global_guard_rail.py). Switching at r makes the fine rw diagonal part of the global AC at birth and avoids the later e-to-v rerail. Switching at w had separated the tagged w from its working daughter. In the successful r variant, tag-r becomes dormant while w stays on its working spoke. Its old H_r and old live parent bridge follow the H_w rail; the historical parent mate still has no proved connection to the tag. Root's [direct archive-port probe](probe_parent_archive_pillow.py) found that a Q-to-T pillow on the shared UB rail separates whole working arms. The [bound-H source probe](probe_bound_source_station.py) likewise did not retain a cross-bank pairing: one orientation fails the source sector condition, while the other splits the old HA loop into unrelated first/historical pieces. These are failed repairs, not all-level constructions.

The independently audited [normal-arc inverse](normal-arc-budget-for-material-record-pairing.md) is a further lower-side alternative to explicit per-tag parent paths. On a recovered O(N)-triangle surface, simultaneous disjoint arcs have their full endpoint pairing determined by normal edge counts n_e. Their inverse costs O(N+sum log(1+n_e)) bits. Thus O(n) bounded-load private edges plus O(B) polynomial-load shared edges would be affordable, even if total path length is large. Actual surfaces, arcs and their logarithmic load remain unproved for the enriched clock. The whole ancestor/terminal multiplicity matrix already costs only O(n); its socket shuffles are the missing information. Puncturing one separate hole per half-record does not automatically bound genus.

## Latest lower-side audits

Latest lower-side audit: the [material graph carrier](material-graph-boundaries-as-record-carriers.md) supplies a fixed O(N)-triangle surface from actual marked output incidences. With one port on each separate puncture, any pairing can be represented by disjoint arcs; the issue is their coordinate cost. The normal-coordinate note now also gives the independently audited discrete-difference code. A known forest of coordinate locations with O(B) roots, polynomial root values and O(n) total absolute difference gives exp(O(n)) ambiguity. This is a direct discrete calculation, independent of an interval-pairing potential from the literature.

The ordinary AC rails now have an actual surviving temporal tree of two-triangle passages. Root independently checked the 1876-cell two-generation fixture and its old/fresh physical AC identifications. All rails on a connected witnessed tree share the same true A and C. The clock agent also constructed inexpensive simultaneous fresh pairings at one split, using ordered stacks through its end pillows. Concatenating these through later spatial shuffles is still unresolved. The existing [weighted-track inverse](weighted-reference-track-inverse.md) already prices only independent circulation weights, rather than every repeated load; its latest additions cover signed unoriented switches and a stars-and-bars budget for total cotree load. These are conditional coding criteria, not a completed clock readout.

Root's independent 828/910-cell steering audit found that the refined source is a genuine disk and both outputs are spheres, but the two AQ endpoint germs still lie on the same side after the actual polar switches. The attempted four-face separating-sphere explanation fails because its two native xy edges are different actual edges. The [local linking audit](binding-loop-and-its-one-cell-ball.md) gives a more precise statement for the ordinary first data-side loop: it bounds a one-cell ball and its linking functional only reads the private Cw spoke. A new second retired-side arch is legal and produces a 743-cell sphere with a loop linking an actual two-edge bigon. Root reran both period verifiers. That bigon is presently local; no parent-time recovery has been established.

## Latest lower construction

The lower search has now materialized the ordinary temporal tree and inserted a [complete ancestor register](material-ancestry-register.md). Stellar AC midpoints plus local two-to-three exchanges give distinct time vertices and actual tree edges in a common pole link; root reran the strengthened 2098-cell verifier, including actual C-side H-edge matches. A ball with B(h+1) tetrahedra has all ancestor-to-terminal cables, each of degree at most four. A collar assembled from node disks and edge strips, followed by coning its remaining complementary disk, inserts this ball by a literal relative-ball replacement. Root audited the all-size ball, the linear cost, private node connections and exponential marking inverse. This gives known coarse cables inside the sphere; it does not assign the many individual H ports to those cables or price their ordered turns.

The second retired-loop route has also been independently closed out at its current scope: the full 827-cell opposite-pass replay preserves a local two-edge cycle, with neither spoke star reaching T and with its station distinct from the T-adjacent station. Root added assertions for the previously printed disjointness and sphere checks and reran to exit zero. A different guarded radial modification remains under the geometry agent's investigation.

The ancestor register now also has [ordered individual source sockets](material-ancestry-register.md). Auxiliary interval balls and nested physical pillows allocate one distinct cable per ordered historical source slot, at O(Bh) cost. Root audited the all-size host argument and independently reran the sixteen-chord ball certificate, including both interior time-node boundary orders and retained old edge germs. The native-to-host collar still uses the asserted actual ordered pickup occurrences. Most importantly, the destination of this fixed source assignment has not been identified with the actual later terminal report: a free semantic permutation or arbitrary repeated choice on a split terminal rail is not available. The terminal association remains the lower-bound gap.

Root revisited the older fully geometric owner-cycle route and extended
the heavy-cycle construction to the actual fixed balanced Cartesian
priority family in [the balanced-priority note](balanced-leaf-priority-entropy.md).
The all-size argument gives a rejected weight at least 2^(j−4) at full
height H=4j+3. The structural verifier checks the balanced heap condition
and compares each certified gate weight with an independent full-successor
tree replay. This rules out a pointwise polynomial-in-H gate bound from
balanced priorities. It leaves the needed aggregate/expectation bound on
the logarithmic cycle integral open; one large cycle is not a density
statement. The upper agent independently checked the all-size packet and
witness argument, full-height persistence, and the separate successor-tree
replay of the minimal-base certificate.

## Retained local records and their present scope

The [double-fan clone](private-poles-from-double-fans.md) now has an
independently audited relative-ball version retaining an actual edge
between its old and new poles. A two-cell pillow makes a separate
degree-two core before the ordinary portal flip. The flip removes the
old collar core and leaves the separate record outside the unchanged
fine fan. Total surplus is six tetrahedra, independent of the fan's
length. Repeated cloning of that same fine fan preserves the entire
record chain at six cells per step. Root and the upper agent checked the
all-size disk-attachment proof and both native parameter certificates.
For a general branching construction the support and recoverable undo
order remain additional hypotheses; persistence alone is not a full
clock decoder.

The same note now gives the multi-record variant: insert several
two-triangle bigon disks into the interior of the fine disk, each carrying
one private record tip. Cloning the resulting quadrilateral disk moves
all their incident record edges to the fresh pole for the same total
six-cell surcharge. If the recorded graph is a forest and the only
change is this vertex split plus its connecting edge, it stays a forest.
The conditions exclude additional identifications during later native
mergers; they do not establish source labels or a full history inverse.

The [split-connector verifier](verify_split_connector_temporal_graft.py)
has also passed an independent root replay through a temporal replacement,
both first spatial seams, the opposite fold and its final shield. The
old record survives, although the final shield moves its working endpoint
onto a retired daughter. A two-cell relay then restores an actual
three-vertex chain to the current master pole. The final 936-cell
triangulation is recognised as S3; the checker also asserts the private
Q-to-retired-pole edge and the distinct physical degree-two record edges.
This is a certificate for the stated sequence. The all-level support,
source ordinal and full history inverse are not established by this run.

The [open-extreme clone verifier](verify_open_clone_cohort.py) gives a
second independently replayed 936-cell certificate. The existing record
lies inside even arm two, while one retained parent/child core is placed
at the open extreme of even arm zero. Both first seams, the opposite fold
and its final shield preserve the two record edges and the Q-to-tip
edge; after the first seam the moved record endpoint is the same true
vertex as the retained child endpoint. This placement avoids the
interior portal support that obstructed the opposite fold. The scope is
the checked sequence; the interpretation of the child carrier through
later stages and a repeatable genealogy still need proof.
Root additionally checked that the final Q, retired tip, child and parent
are four distinct true vertices, numbered 184,4,188,5 in this replay;
the surviving incidences therefore form an actual three-edge path.

## Simultaneous data and cohort attachments

Root found and resolved a local overlap between the new cohort pillow
and the older outward data transfer. They both touch the rear Blr
interface, so their separate certificates were insufficient. The new
[six-to-twelve rear replacement](cohort-core-through-a-rear-replacement.md)
has the identical full twelve-triangle boundary, a degree-two cohort
core and separate ACl/ACr pages. The parameter proof and verifier have
independent review. Its native outward extension gives a 742-cell
sphere with an actual path w--Q--B_small--B_big, although its two source
rails remain unregistered.

The geometry agent's [three-subedge birth](verify_dual_register_birth.py)
now combines both attachments with a genuine globally registered source.
It separates the rear registration, cohort pillow and outward-cap trade
onto three consecutive empty subedges. Root independently read and
replayed the entire birth, its data-side binding arch and insertion of
two fresh native guard sources. The final 784-cell sphere retains the
same seven-cell AQ loop on both its data and cohort sides; the original
Q corner specifies an actual edge to the private small backing pole,
which connects by the degree-two record to the working backing pole.
The data spoke is the same physical edge as the active and original
H_w spokes. Both new six-cell guard sources have their true A/C radii
on the two working sheets and share the global source rail with H_w.
This establishes simultaneous birth and source availability. The next
full transition, repeatable source supply and original event/ordinal
readout are not consequences of this birth certificate.

The [joint successor](dual-register-birth-and-successor.md) has since
passed root's independent read and replay through both temporal sheets,
two first spatial folds, the opposite fold and its final shield. Sizes
are 862,910,958,976,984. The original virtual Q corner still determines
the private small-pole incidence in the same physical marked-loop star
as the data footprint; the footprint equals the actual H_w radial and
the cohort core remains degree two. All four printed true vertices are
distinct at every checked stage. This verifies a joint successor with
the fresh guard supplied at birth. A repeatable source-stock rule,
full genealogy and original event ordinal remain open. Naming one
representative per temporal fork has an affordable O(B log N)=O(n)
inverse budget, but does not itself assign the O(n) individual reports
to their births.

The alternate integral search now has an independently reviewed
[cap-seam localization lemma](localizing-cycle-witnesses-at-a-cap-seam.md).
A cycle's first-surviving rank witness T forces its minimum a to be
the maximum query below T before q=a+1. Witnesses in opposite children
of their least common construction node must therefore lie in one
adjacent right-packet/left-packet pair. Restricting balanced leaf
priorities to layer-by-layer orders retains the factorial entropy and
bounds reuse of a fixed T in one source leaf by O(1+h/(d+1)) at
separation height d. This does not yet bound reuse across different
source leaves or the independent cycles needed in the integral.

## Latest upper extensions

The [odd-pivot matching theorem](odd-pivot-matching-with-long-opposite-returns.md)
has now been independently audited by root. If u of the k alpha curves
have two or four flags, set t=min(u,k-1). A nonzero minor of their
mod-two beta-edge coordinates matches them to distinct odd beta
incidences. The conflict graph has outdegree at most three, giving at
least ceil(t/7) simultaneous dual disk pairs, including the triple
incidence case via an explicit returning-arc disk surgery. Their
punctured tori give actual same-sphere destabilizations. Summing the
widths of the distinct assigned beta curves prices the full capped
diagram and inverse at O(N), even with arbitrary individual beta
widths. The result is a bound C^N (k-1-ceil(t/7))! with a smaller-genus
decorated meridian diagram. It does not give a bounded-return output
class or a summable sequence of reductions. This removes the earlier
need for disjoint full beta supports in this short-alpha case.

The [signed row conservation extension](short-row-matching-from-signed-row-conservation.md)
also has root's independent review. For alpha lengths at most six,
available singleton and returning-arc pivots have a matching of size
at least k/7-1, then a simultaneous disjoint set at least one eleventh
as large. Integral primitivity excludes an alternating three-plus-three
column; the native signed row sums pay the unmatched triple deficits.
With u short curves and F total flags on longer curves the matching
bound is (u-F)/7-1. Neither estimate controls F after many rounds.

The [native output theorem](cellular-sphere-core-after-odd-pivot-matching.md)
removes the need to keep only a decorated noncellular diagram. For
positive remaining genus, retain the post-cap old beta traces meeting
red. They include a complete system. The two-ball alpha system's unique
mod-two relation, together with the transverse sphere Lagrangians,
forces their intersection drawing to be connected. Its regular
neighbourhood carries the full surface intersection form, forcing all
complementary regions to be disks. The inherited zero total blue class
gives its checkerboard without adding parallel curves. Thus the output
is already a true cellular sphere chart, with the same surviving alpha
names, O(N) flags and exponential reconstruction ambiguity. Individual
alpha lengths grow by at most five for four-flag pivots, or seven for
six-flag pivots. Root independently checked these arguments. Positive
density of eligible curves and summable total costs remain open.

The [uncontracted-beta extension](keeping-the-uncontracted-beta-side-of-a-sphere-core.md)
has now been independently audited by root. It preserves the two-ball
alpha side and avoids merging beta names between reductions. Choosing
repair arcs in a path through the boundary components gives per-curve
output bounds O(L³) for alpha and O(LD) for beta. The simultaneous delta
cuts use the old neighbourhood/complement incidence tree separately in
each beta ball. These local bounds remove an unnecessary normalization
step; eligibility for another reduction and summable total cost remain
unproved.

The [two-step upper reduction](two-successive-native-core-reductions.md) has also been independently audited. Widely spaced native singleton cancellations leave words of length at most ten, and every new ten-flag word has either a private singleton or support on at most three names. The cancellation-or-longitude theorem therefore applies again to the actual output. Both steps together have linear size and exponential inverse cost. This demonstrates two successive reductions; its numerical fraction is not an improvement over the direct two/four-row macrostep, and arbitrary iteration is still unproved.

The [six-flag extension](six-flag-genus-reduction-and-eight-flag-obstruction.md) gives controlled disk slides and full sphere-core reconstruction when alpha lengths are at most six and beta lengths have a fixed bound D. This adds native geometric cost to the older primitivity-existence lemma. Root supplied the proof and the upper agent independently audited it. Root also constructed a fixed fourteen-tetrahedron S3 whose eight-flag selected component has group <B,C | B^3=C^2>, with abelianization Z and a nonabelian S3 quotient. Both agents independently ran the certificate. This refutes a blanket claim that these compressed pieces themselves remain handlebodies.

The [controlled longitude replacement](longitudinal-filling-of-eight-flag-row-pieces.md) now overcomes that specific obstruction. A nonsingleton word of length at most eight has at most three beta names, so its positive residual frontier has genus at most one. The marked genus-two child computes a homological longitude with O(LD) intersections by oriented parallel meridians and noncrossing cap chords. Replacing the piece by a solid torus with this meridian preserves S3 and the specified boundary. Root independently checked the homology, topology, port geometry and full child-derived inverse. Consequently every contracted input with alpha lengths at most eight and beta lengths at most D admits an actual sphere core with at least ceil(k/(8(D-1)+1)) fewer alpha circles, O_D(N) flags and exponential remaining dictionary/inverse cost. No stable output length bound or unrestricted iteration is established.

The [core-chain cost identity](pricing-the-uncompressed-sphere-core-chain.md) states exactly what iteration would need to pay. Root audited its telescope and the conditional weaker recurrence: a repeatable fixed size multiplier A>1 and name decrease theta<1 would give an exponent O(N(log N)^gamma), gamma=log A/log(A/theta)<1. For A=1 its stated bound is O(N log log N). Repeatability is unproved, so neither is an asserted sphere-count bound.

## Audited two/four-flag reduction and normalization obstruction

The independently audited [macroscopic genus-or-registration reduction](a-macroscopic-genus-or-registration-drop-for-bounded-returns.md) applies to every contracted two/four-row sphere input. Exceptional cyclic words A,B,A,C give a common forest in the two planar charts; many such words reduce the component-matching factorial. If there are few, a fixed fraction of the other rows have disjoint supports and yield genus-zero pieces after compression. Peeling them leaves an actual sphere core with a fixed-fraction decrease in Heegaard curve count, with exponential dictionaries for all removed pieces. Together the alternatives give exp(O(N)) (k-ceil(k/14))! for this normalized input's k. This is a single-step bound, not an improvement claimed in the original arbitrary tetrahedron coefficient or an iterative proof.

The same macrostep note now has a stronger, independently audited topological conclusion. The exceptional A,B,A,C component is a genus-two handlebody with a primitive attaching curve: an explicit co-core slide makes its compressed piece a solid torus. Select ceil(k/13) rows with disjoint supports, allowing all types. Gluing the resulting balls and solid tori leaves an actual sphere core with at least ceil(k/13) fewer α curves, O(N) flags and exp(O(N)) remaining dictionary/inverse cost. A pair of child-computable meridians cuts each punctured-torus interface into planar pieces, so the established whole-patch inverse extends without a mapping-class factor. Root audited the actual disk slide, rank argument and full fixed-genus child maps. A sufficiently weighted N+λk decreases in this one step. The output no longer has bounded returns, so iteration is still unproved.

The independently audited [auxiliary-name transfer](sphere-core-with-only-new-row-names.md) shows why normalization-created rows cannot be discarded from the counting cost. From ANY sphere chart, singleton row splits followed by peeling all original rows leave an actual sphere core whose row names are all newly introduced, while the remaining pieces and inverse cost only exponentially. Thus this subclass can retain the full unknown sphere entropy. The exact all-square pivot calculation also shows that r disjoint (4,4) cancellations followed by immediate two-family normalization change (I,k) to (I+14r,k+5r), reversing the intended decrease.

## Earlier upper-side results

The independently audited [seam code](vertex-link-seam-code-for-handlebody-completions.md) gives exp(O(N)) j! for constructions with j nonlocal facet pairs. Its [row-channel form](simultaneous-planar-band-code-for-native-row-registration.md) now has two additional exact constraints:

* Every nonempty row subfamily U has cycle rank at most |U|-1 in each primal channel. Each individual row is therefore a forest. A nonzero Heegaard cofactor selects a dual spanning tree with one edge per nonomitted row.
* A row is currently local exactly when one of its bands is a bridge of a remaining dual channel. A cycle completed only after several bands of that same row is insufficient.

The [joint opposite-row component theorem](opposite-row-components-cut-out-native-sphere-balls.md) uses the common signed columns in both channels. With p rows omitted, native cuts leave at most p pieces with total connected-frontier genus at most p-1. In S³ every zero-genus piece is a ball. Root audited both the rank argument and the actual cuts, whose crossings are charged at the original native resolution. These pieces depend on the unknown registration; counting arbitrary ball interiors or supplying their unknown labels for free would be circular.

Universal small j is false for the current notions. The new [compulsory-row families](compulsory-row-seeds-in-native-sphere-charts.md) force linearly many row seeds, including for all six colour choices; their native spheres and dual bridge obstructions were checked. More strongly, the existing [knot-rank obstruction](../many-nonlocal-face-pairings.md) forces linearly many nonlocal facet pairs in EVERY tetrahedron-tree opening and order of certain linear-size sphere families. Root and the upper agent independently re-audited that argument. These are obstructions to counting seeds by their number, not superexponential sphere counts: repeated hard modules can have cheap descriptions.

The [positive-genus seam code](local-band-groups-with-genus-defects.md), now independently audited, gives exp(O(m)) j! (m+1)^(O(g)) for fixed sources with total completed genus g and at most j nonlocal groups. Its proof pays for exceptional contour mergers using their actual genus increments and the same logarithmic potential coefficient as in the planar case. The upper search therefore needs a cheap structured seed description or a genuinely different decomposition, rather than a universal sublinear seed count.

The new [connected-interface dictionary](connected-interface-dictionary-for-nonlocal-seeds.md) supplies one such structural code. Cutting along disjoint whole connected cellular boundary surfaces costs exp(O(N)) times the product of piece dictionary sizes and b!, where b is the piece adjacency cycle rank. In S³ every such surface separates, hence b=0. Root independently audited the relative seam code, canonical child ordering and boundary flag registrations. Repeated knot modules now have a linear description despite their globally forced linear nonlocal count. A universal cheap decomposition, especially its unrestricted cores, remains unproved.

The [marked native cap extraction](marked-native-caps-for-opposite-row-components.md) now constructs actual child coloured charts at total size 2s+2T, with all original flags retained and T bounded by twice the excluded arc count. Zero residual-genus components are genuine sphere charts; other children's total singular link genus is at most p-1. Root independently audited the cap colourings, sphere filling and inverse. Its sharper rim code has overhead O(p log(2+s/p)+T)+log(a!), with the exact budget a+sum h_C=p-1. Shrinking children and pricing large cores remain open. The [expansion test](expansion-test-for-native-cap-recursion.md) shows that a balanced split of an expanding input needs T linear in its size; it does not assume that every later normalization preserves expansion.

The [sphere-core extraction](sphere-core-after-peeling-native-row-balls.md) now removes the singular-child issue: peeling any collection of the native zero-residual-genus balls leaves an actual S³ core and actual S³ children, with total size 2s+O(p) and a marked inverse. Root audited the handlebody proof, the actual planar-patch repair and inverse. Its closure theorem restores contracted charts with both opposite row lengths at most four at another O(p) size cost. Sparse [protected dipole contraction](protected-contraction-to-expanding-bounded-crystallizations.md) improves the contraction/normalization inverse to O(p log(2+s/p)) bits; root checked the explicit port gadget and sparse recovery. The [disjoint-finger repair](disjoint-fingers-for-native-core-repair.md) removes the move-order factorial for the cellular repair. More strongly, the now independently audited [child-derived whole-patch correspondence](child-derived-planar-patches-for-a-sparse-cap-inverse.md) reconstructs every rim match from one rooted cellular patch isomorphism per child. It gives O(p log(2+s/p)) bits for the ENTIRE interface inverse, with no rim-pairing factorial. The supplied child dictionaries still pay for their full charts; useful recursive size decrease is not proved.

The same protected contraction preserves dual expansion at fixed linear size and exponential inverse cost. Combined with the existing expanding enrichment, this proves that even the contracted, two/four-row, uniformly expanding subclass can retain the full unknown sphere-count entropy. The earlier scope caveat in the expansion test has therefore been resolved for this explicit normalization. Expansion is an obstruction to an assumed cheap separator, not a count for the remaining cores.

The [native-cut group identity](free-product-group-of-a-native-row-cut.md) identifies the remaining group as the free product of the piece groups and F_a, with abelianization Z^(p-1) and a minimal normal-generating family of p-1 meridians. Positive-boundary-genus factors cannot be replaced by free groups of that genus: the fixed-periphery knot examples have unbounded ordinary group rank. The topological extraction and the group accounting agree on a+sum h_C=p-1.

## Earlier lower-bound task record

At this earlier stage all agents worked on the lower bound. There are two main construction
routes, and neither has its required all-stage cost theorem.

The routing route compresses a family already carrying factorially
many inputs. Its O(K) library stock is now attached into one actual
ball, with monotone O(log log K)-edge interval paths. The marked
chronological chord description, its framing and the coarse bundled
box are independently audited. They isolate stable grouping at the
red junctions and smaller chronological routing at the blue ones.
The static whole-product version can bypass filtered historical
contours if its marked root charts are supplied. The coefficient
target is a_g=o(log g); arbitrary finite arity-dependent setup is
allowed. Correct query-bank attachments and the required coefficient
are still unproved. The older inversion-table reduction remains a
separate option without an iteration invariant.

The new [compatible-turn lemma](compatible-turn-disks-for-interval-library-queries.md)
prices the entire query attachment linearly in stock plus total path
length, PROVIDED actual turn disks and compatible lane orders are
supplied. Root audited the relative coning and product meshes. A
common chronological order does not supply the condition: one common
suffix edge feeding the local shortcut ports already contains an
arbitrary stable-grouping problem. This is a test of that particular
invariant, not a general sphere-count bound.

The enrichment route reduces the information that must survive each
write. Anonymous pairs on a recoverable target circle already have
logarithmic count n log n + O(n). Fresh private target packets now
give an actual eighteen-cell repeated access theorem, but their
left identities are anonymous and do not yet group two exposures.
The checked one-link and separating-sheet restrictions redirect the
inverse toward registered incidences across different links, deferred
pooling after live access is no longer needed, or a moving word-loop
head. The initialized source contour and one-stage two-ended owners
remain available; no complete inverse at subentropy cost is proved.

The proposed [second-radial readout](reciprocal-radial-scraps-follow-the-target-order.md)
was tested directly: the surviving common radial inserts each retired
source pair beside its chosen right target, retaining destination
order rather than source chronology. Root read the verifier and ran
all four fixtures successfully, including all intermediate native
sphere checks in the move helpers, through 204 tetrahedra. The note's
sector argument is recorded separately from those finite checks.
Mixed pole choices and a deferred-pooling inverse remain open.

The static diagram agent retains the crossed-row twin candidate,
whose factorial formal presentations still lack a sufficiently rich
family of genus-correct diagrams. The natural side convention of
the separate two-permutation diagonal-torus construction reduces to
a planar hypermap, as independently audited; that does not close all
crossed-row conventions. Current positive work uses the already
proved fixed-handlebody word source. The new [shared-grid reduction](shared-grid-disk-for-anchored-positive-words.md)
has now been saved and independently audited by root. Its actual
central ball costs O(g²+m); a unique anchor confines the time wrap
to a one-strand handle. A direct last-exit Euler-stack construction
retains exp(m log g-O_g(log m)) words with IDENTICAL central and end
charts, not merely the same point counts.

More strongly, the hub form z h x_(b1) h ... x_(bk) h concentrates
all variable routing in ONE handle. The central ball, leaf packets,
anchor and complementary handlebody cost O(k)+B_g with absolute
linear coefficient. For k=gr the fixed outside and fixed hub end
charts support exactly k!/(r!)^g anchored leaf words. The root-derived
[parallel-copy quotient](parallel-transition-relabeling-for-the-word-source.md),
independently audited by routing, identifies them with full-cycle
pairings modulo product_j S_r conjugation fixing the anchor. This
action is free. One can choose a favorable representative before
meshing; no physical disk permutation is supplied for free. The
remaining positive target is a hub cost a_g k+B_g with
a_g=o(log g) on a sufficiently rich set of these orbits. No such
cost bound is proved. An abstract primitive word or an embedded
interior curve alone is not a short geometric meridian certificate.

The [common-diagonal cell construction](common-diagonal-cells-for-uniform-strip-end-charts.md)
is now proved and independently audited. A cube can expose r vertical
levels on one end and r horizontal levels on the other, pairing their
diagonal occurrence points identically, with O(r) tetrahedra and
literal same-edge side panels. Cut the cube on the diagonal product
rectangle and cone its two triangular-prism halves. Assembling these
cells avoids a quadratic planar overlay. Activating only the hub row
and column gives complete uniform transverse levels on both hub end
strips while retaining O(k)+B_g cost for the entire outside, including
rim and leaf-packet collars. This improves the available relative
boundary convention; it does not solve the variable hub pairing.

No census extension or new general upper-bound enumeration work is in
progress. The older upper reductions do not have a proved unrestricted
iteration. The lower-bound goal is active and incomplete.

## Earlier task record (superseded by current tasks above)

The geometry agent is extending the joint data/cohort construction beyond
its verified first successor and investigating a directly associated
pending marker. The private small pole can be made an AC direction by
changing the rear pentagon fan, but its actual angular position between
the intended guards still needs proof. Merely identifying a new marker
with that pole by an AC pillow can split the two source rails. Root's
stronger successor replay now also asserts four distinct true endpoints
and equality of the data footprint with BOTH the current fine Aw and
H_w's Aw at each stage; it passes through 984 cells.

The endpoint-a first-live-bridge association has now passed root's
independent review and native replay, as recorded above. Rejoining at w
failed its daughter test. The later reordered D14/Q repair restores the
working global rw rail but splits the tag; root collected both that
replay and its actual-corridor probe to exit zero. The proposed Cr
pairing was explicitly falsified. The geometry agent now examines one
deliberately crossed source disk; the inverse agent examines ordered
AC-link bank pairings. Two private AC circles are born by local 2-to-3
moves, and the D14/Q switches merge distinct circles. This favorable
birth-and-join accounting does not yet control the later binding arch
or the many ordinary spatial source surgeries.
The inverse agent is auditing an alternative historical-copy tether;
bounded H-star degree alone is insufficient. In the checked fixture,
the first-live and historical H closed stars have no common true vertex.
This is not a universal distance or impossibility statement.

The clock agent is seeking a summable intermediate-threshold cycle bound
using the new conservation and internal-target projection lemmas. Its
cross-leaf candidate estimate remains distinct from a cycle-rank bound.
The former upper agent is now auditing an all-stage lower inverse and
the new association to an ordinary live bridge. The completed upper-side
[whole-history cost theorem](whole-history-cost-of-native-short-pivots.md)
has now been independently reviewed by root. For a fixed active-row
length bound L, inputs admitting the prescribed native singleton or wave
history from N flags to M flags and positive genus q have at most
exp(O_L(N+M)) q! codes. The crossing inventory pays the bounded-width
grids; the logarithmic beta-row potential pays inverse searches at
two-flag splices. Fixed-history geometric towers implement these searches
with bounded-degree connected reversible edits. Root also checked the
original Sleator–Tarjan–Thurston Theorem 2.3 and its proof: its endpoint
bound allows these general edits, not just monotone additions. No
existence theorem supplies M=O(N) and q=O(N/log N) for every sphere.
Root is auditing actual incidences, all-size arguments and inverse
budgets. New work is directed to the lower goal; neither unrestricted
bound is established. No native command session remains uncollected at this
checkpoint.

## 9 December, four-colour sphere enrichment

The subsequent lower-bound work gives a [primitive sphere at every cyclic degree](primitive-cyclic-unknot-lifts-and-the-four-cut-test.md) and [exponentially many primitive spheres by varying a block chain](primitive-cyclic-promotion-of-registered-sphere-chains.md). Independent native constructions verified the 308- and 500-tetrahedron cases and recovered the block sequences. Root's [independent flow check](verify_primitive_sphere_block_chain.py) tested every nontrivial-cut alternative on the 308-tetrahedron example.

The [two-track sphere construction](two-independent-branch-tracks-after-two-sphere-preparations.md) realizes two independently chosen noncrossing permutations at fixed size. Allowing arbitrary permutations produces a [specific compression body](the-planar-branch-graph-and-its-compression-body-covers.md). In the identity-transport sector with two full cycles all factorially many projected records have a single handlebody boundary to fill. The current relative mesh uses O(d log d) tetrahedra. The full-cycle obstruction to drawing an ordinary tangle cap leaves mixed ramification and direct unprojected fillings as possible avenues for improving that cost.

For variable transports, a connected native table in this family is a sphere exactly when the two collections of three-point branched surfaces are planar and their disk incidence graph is a tree. The factorial full-cycle case has two planar pieces joined by d disks, locating the whole genus d−1 in their incidence graph. A refined host bound uses O(d+g log(g+1)) tetrahedra for relative dipole-map genus g. The [ternary subfamily](ternary-relative-orders-in-the-branch-compression-body.md) retains an arbitrary permutation even with two prescribed adjacencies at every local triple. Its reduced marked host is equivalent at linear overhead to realizing an arbitrary, possibly knotted, permutation of ports in a ball. The [two-involution factorization](two-involution-mixed-controllers-and-the-unpaid-sphere-cap.md) realizes the abstract conjugator but its unlink cover still has d−c(σ) handles. Neither construction supplies the sublogarithmic per-site cost.

The [four-colour count](four-colour-meandric-atom-enrichment.md) gives a lower limit of at least 4.620351020714 per tetrahedron. The [canonical atom decomposition](four-colour-sphere-atom-series-and-the-radius-gap.md) gives a finite-rate pattern theorem and a sufficient recoding that tolerates losing whole melonic decorations. The [two-face splice](two-face-splicing-inside-four-edge-connected-spheres.md) preserves spherehood, size and edge irreducibility; its inverse is established at unused centres. [White-side orbits](white-component-rewiring-and-planar-map-sphere-blocks.md) extend the inverse to directed cactus assemblies and explain why a reciprocal noncactus family has only planar-map entropy. The [rank bounds for the two-bank subgroup construction](two-entropy-bounds-for-planar-bank-registrations.md) exclude both rank extremes. The remaining target is a near-size-preserving encoding on a full-rate family, or a different registration whose logarithmic count outruns its tetrahedron cost. Both unrestricted asymptotic alternatives remain open.

The [general four-edge cut reduction](cyclic-four-edge-cuts-and-the-sphere-registration-clock.md) isolates contracted, cyclically six-edge-connected sphere graphs on both sides of the exponential versus superexponential question. Arbitrary two-colour seams can have remote second sites; the log-cycle potential pays for reaching those sites, with component mergers charged to the smaller assembly subtree. The [size-preserving register for every melon placement on a simple sphere atom](two-two-chamber-cores-and-associative-patch-grammar.md) handles one actual subfamily. Neither step determines the growth rate of the remaining primitive stock.

## 9 December, alternating expanding ports and exact Euler weights

A dual-tree extraction plus a four-track construction gives [free complementary disk systems with three crossings per ordinary strand](free-permutation-tangles-with-three-crossings-per-strand.md). A paired Euler recording and bounded tag give [two full cycles generating the alternating group](alternating-two-full-cycle-actions-with-sparse-sphere-hosts.md), a linear-size host, an intrinsic inverse and expansion in the two-generator Schreier graph. Independent topology and group reviews checked the local substitutions. Exhaustive exact inverse checks through five tetrahedra recovered all 2,141 unlabelled spheres. The [Euler-weighted sampling threshold](euler-tour-sphere-probability-and-automorphism-weights.md) measures the probability needed for either growth rate. The [forest decoder](degree-two-belt-forests-determine-disk-pairings.md) gives an exponential regime for sparse certificates, and the [fully cubic transfer](the-cubic-core-survives-the-two-port-cut.md) leaves genuine sphere inputs outside it. Neither unrestricted bound follows.

Separate lower-bound work gives [a defect-sensitive price for diamond welds](defect-sensitive-repeatable-diamond-welds.md), [the inherited-slot condition for the proposed recursive cap](shifted-weld-recursion-and-its-required-cap-bank.md), and [a classification of products in the unlink disk sector](composition-and-fibre-products-in-the-unlink-disk-sector.md).

[Every finite matching occurs as a deletion pattern of a sphere Euler tour](every-matching-is-a-pattern-of-a-sphere-euler-tour.md), including matchings that cannot be completed to spheres on their original chambers. If the quartic quotient has orientable genus h, a host of size O(n+h log(h+1)) suffices. The missing quantitative issue is how many patterns have substantially cheaper hosts. The [exact Euler census through seven](exact-euler-sphere-probabilities-through-seven.md) gives 135,093 of 135,135 supported matchings at size seven and distinguishes this from the rarer successful face gluing. The [bounded-incidence presentation family](factorial-short-presentations-and-their-planar-euler-registration.md) has factorially many algebraically trivial inputs and an explicit plane-graph criterion determines the geometric realizations.

The same pattern proof now yields a single unlabelled expanding sphere of optimal order Θ(n log n) carrying every rooted n-chord pattern. The subgroup construction also separates the normal kernels themselves: each extends the very same already surjective representation of ⟨x,y⁶⟩ onto A_d. [Universal host](every-matching-is-a-pattern-of-a-sphere-euler-tour.md#one-expanding-sphere-can-carry-all-the-patterns-at-the-logarithmic-cost) · [Kernel inverse](alternating-two-full-cycle-actions-with-sparse-sphere-hosts.md#distinct-normal-kernels-extending-one-fixed-alternating-quotient)

The eight-tetrahedron matching-support census finished with 1,616 successful canonical pairings and 19 exhausted negatives. Their exact matching weights give q_8=2,020,817/2,027,025. All 1,616 witness signatures and all graph weights have independent checks. [Exact search](euler-matching-support-n8-summary.json) · [Independent audit](euler-matching-support-n8-independent-audit.json)

A second exhaustive pass over every sphere-negative dual pairing through eight tested 10,888 closed orientable gluings. All had nontrivial integral H₁. Consequently integral-homology-sphere support and sphere support coincide at these sizes. At size eight mod-two homology accepts an extra 5,536 rooted matchings. [Homology comparison](euler-tour-sphere-probability-and-automorphism-weights.md#what-integral-homology-detects-through-eight)

## 9 December, full symmetric starred duals and the cost of shared generators

The [square-root construction](square-roots-of-the-station-involution-and-sphere-duals.md) makes each supported Euler matching an entire sphere dual for a degree-4n action of the fixed free product Z*C4. For every individual matching, all but an O(2^{-n/2}) fraction of the signs give full symmetric monodromy. Stellar subdivision recovers the parent face table canonically, including all self-gluings. At n=8 exactly 32,326,244 full-image subgroup classes are star-supported out of 32,425,472. They occupy exactly 1,616 different undirected dual graphs. One witness per graph carries all supported classes. [Subgroup census](square-root-subgroup-census-n8.json) · [Independent reconstruction of all 1,616 stars, automorphisms and 413,696 signed dual edge sets](native-square-root-sphere-duals-geometric-check.md)

With both generators fixed, every signed matching action occurs by first return inside one sphere action of optimal quadratic order. Letting the generators vary gives a common expanding underlying sphere of order n log n. The [universal construction](first-return-subgroup-actions-in-one-fixed-sphere.md) distinguishes these two forms of registration. For typical input matchings, the [projected meridian bound](meridian-length-filtration-on-a-matching-quotient.md) forces at least (1/3-o(1))n long-range dual seams whenever all other seams have total projected length o(n log n). Even arbitrarily large connected local vertex replacements, with one seam per old edge, suffice for at most an exp(-n log n/112+O(n)) fraction. The [unmarked relative-ball replacement](euler-pattern-pruning-by-unmarked-ball-replacements.md) remains applicable to distributed hosts, which can have additional long-range connections.

For the upper direction, [descending-degree decoding](global-generator-amalgamation-of-trivial-modules.md) gives an exponential bound for geometrically realized generator identifications of fixed finite trivial modules, even at unbounded multiplicity. The [weighted unit-certificate bound](weighted-unit-certificates-at-unbounded-valence.md) allows more general local rank certificates. The [Farey examples with disjoint supplementary curves](exponential-inverse-coordinates-survive-disjoint-supplementary-relators.md) need linear initial certificate support for linearly many names at linear crossing budget.

The [cut-lattice criterion](cut-lattice-test-for-amalgamating-sphere-presentations.md) characterizes possible exponent matrices at the homology level and applies directly to tests for keeping selected words disjoint. If two bounded-occurrence modules share k names, entries in either inverse column at shared name j are bounded by the product of the other k-1 shared-generator occurrence bounds. Sharing a difficult Farey coordinate forces the same two modules to share linearly many names. The same graph cut lattice bounds registers supplied by one or several integral clocks: p reference relators on which the clocks have support yield O((p+R) log(p+1)) bits for joint address assignments to R other relators. Both unrestricted asymptotic bounds remain open.

## Triangle readouts and repeatable polygon repairs, December 9

* [Three-involution Schreier actions read from actual triangles](schreier-triangles-with-each-coordinate-used-twice.md). Every n-tetrahedron sphere dual, n≥2, maps to an index-4n class realized by 4n edge-disjoint triangles in O(n) tetrahedra. Following the other selected triangle at a given corner applies its named generator. At most 4n input duals can give one action. Conversely every simple bipartite cubic three-involution action on 2m sheets can be read in an ordinary sphere of O(m log m) tetrahedra using three ball sectors of a common disk open book. At least c·m! classes qualify. The [complete graph replay](schreier-latin-triangle-lift-n8.json) produced 1,635 distinct classes on 1,635 input duals, including 1,616 with an eight-tetrahedron sphere witness. Root independently replayed the verifier and matched all non-timing fields.
* [Latin squares as actual triangular faces](latin-squares-as-triangles-in-spheres.md). A linear triple system has comparable sphere cost as a tripod graph and as a triangular subcomplex, via private three-tip balls. All Latin squares of order p occur at O(p² log p) cost. For exp(Ω(p² log p)) of them, drawing each matching together with a common rim in its value link takes Ω(p³) triangles, even when the rim can be chosen after seeing the input. The interior permutation ports avoid that restriction.
* [Sharing routes within one disk page](trees-in-successive-pages-of-a-sparse-circle-join.md). A row tree is paid for once, and its incoming and outgoing gaps can choose independent closest vertices. An ordered word on a g-station circle has actual selected cross edges and both Hopf cores in O(t+g+Σ log(1+cyclic jump)) tetrahedra. The page certificate has only exponential entropy in this budget.
* [Repairs priced by station distance](variation-priced-repeatable-diamond-welds.md) and [canonical polygon restoration](balanced-polygon-access-for-repeatable-diamond-welds.md). The first costs O(1+station distance) per defect. The second costs O(log(k+2)) for every visit while restoring the polygon access in both donor sectors. The relative-ball welds retain the previous readout. The full-period entropy and the proved worst-case logarithmic budget still have the same order.
* [Anonymous triple counts](unordered-receipt-buckets-and-the-startup-threshold.md) and [linked tags in one common register](linked-knot-tags-have-quadratic-load-in-a-common-register.md). A quadratic setup can be amortized by triple buckets at sublogarithmic per-bucket cost. Installing disjoint pairwise linked Farey tags in the common disk book requires quadratic total page load. Shared-tip tags do not satisfy that disjointness hypothesis.

The [Hamiltonian specialization](schreier-triangles-with-each-coordinate-used-twice.md#one-hamiltonian-cycle-suffices-with-an-exact-inverse) encodes an entire unrooted Euler matching in an index-8n subgroup class. The first two named involutions form a Hamiltonian cycle. Only the antipodal matching admits two decoding phases, and these phases give the same diagram. At n=8, 65,103 of the 65,346 matching-diagram classes modulo the full dihedral group have a sphere-supported eight-tetrahedron source. The 243 others account for all 6,208 negative rooted matchings. All 65,346 admit the general, possibly larger, sphere host.
