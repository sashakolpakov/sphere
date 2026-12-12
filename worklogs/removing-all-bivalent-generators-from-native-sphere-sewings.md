# Removing all bivalent generators from the native sphere sewing count

Fix a connected bipartite plane map \(G\) with \(g\) trivalent and \(k\) bivalent vertices in each of its two parts. It has \(m=3g+2k>0\) edges. A registration matches each minus vertex with a plus vertex of the same degree and identifies the incident edge ends in opposite cyclic orders. The resulting successor \(s\) on the edges walks a turn edge from plus to minus and takes the registered turn edge leaving its paired plus vertex. Each plus vertex gives one generator, and the cycles of \(s\) give its positive cyclic relators. Write \(K(G)\) for the number of registrations with trivial presented group on this fixed map. They give actual \(m\)-tetrahedron spheres and \(K(G)\le 8m S_m\). Conversely a uniform exponential bound on all these \(K(G)\) implies one on the unrestricted sphere count. [Native construction, inverse and growth equivalence](positive-presentations-and-binary-planar-rotations.md#a-single-permutation-coset-with-one-group-condition)

The exact low-valence Heegaard matching theorem already gives Catalan completion factors, signed reduced words and bivalent chain suppression. The fixed cubic-map growth equivalence and its stacked-ball inverse were also established previously. The positive bipartite convention makes every parity and plus/minus compatibility condition automatic. This gives a positive lift for *every* signed cubic map and a shorter positive realization for the original stacked sphere tables, proved below. [Exact low-valence matching theorem](../low-valence-heegaard-matchings.md) · [Fixed cubic maps and their inverse](../sphere-surface-map-encoding.md#the-remaining-count)

If \(g=0\), the exact answer is \(\mathrm{Cat}_k\). Suppose \(g>0\). Suppress all bivalent vertices in the link \(G\), retaining the plus or minus sign at each remaining vertex and its plane rotation. Denote this trivalent plane graph by \(H\). It may have same-sign edges, multiple edges or loops. There are \(3^g g!\) partial registrations \(\psi\) of just its trivalent vertices. For a fixed \(\psi\), trace circuits in \(G\) by running across each turn edge and then pairing its end as follows.

- At a trivalent spot continue across its registered band to the corresponding end at its paired trivalent spot and record that cubic generator.
- At a bivalent spot pass straight on to its other incident turn edge, recording the spot on the circuit as a terminal.

This is an undirected circuit tracing with each turn edge used once. Choose either orientation per circuit \(C\). Write \(w_C\) for the cyclic word on the \(g\) cubic generators, giving a crossing of a registered band positive exponent when it goes from minus to plus and negative exponent on reversal. Write \(2j_C\) for the number of bivalent terminals on the circuit. Put
\[
  P(H,\psi)=\langle x_1,\ldots,x_g\mid w_C\text{ for all circuits }C\rangle .
\]
Changing starting points or orientations of the circuits preserves its normal relator subgroup. The words can be read directly on \(H\) since suppressing a bivalent path simply omits the terminals on that path.

The exact count, with \(\mathrm{Cat}_0=1\), is
\[
 K(G)=\sum_{\psi:\ P(H,\psi)=1}\ \prod_C\mathrm{Cat}_{j_C},
 \qquad \sum_C j_C=k.                                               \tag{1}
\]
More generally, among completions of any fixed \(\psi\), the ones with vanishing first homology over \(\mathbb F_2\) are precisely the same disk fillings whenever \(H_1(P(H,\psi);\mathbb F_2)=0\), and there are none when that last homology is nonzero. Every one of these fillings has group \(P(H,\psi)\), including when this group is nontrivial.

## Why every Catalan matching respects the two parts

Apply the low-valence theorem after fixing \(\psi\). In its polygon model each frozen circuit is a polygon whose sides are the bivalent terminals; its intervening labels are the cubic crossings. For full binary rank each such polygon must glue separately to a sphere with tree one-skeleton, forcing its side mates to be noncrossing, with the side-end bijections reversing the boundary directions. Conversely each such matching eliminates to the one relator \(w_C\). The two-port bijection contains no independent twist: at one terminal its preceding germ must be matched to the following germ at its partner, and conversely. Reversing the traversal of the whole circle reverses both readings.

It remains to check that the unrestricted matchings in that theorem all pair a *minus* terminal with a *plus* terminal, as required here. Walk a frozen circuit and compare its direction with the plus-to-minus direction of its turn edges. Crossing a fixed cubic band pairs minus to plus and preserves agreement. Passing a bivalent spot connects two ends of the same sign and reverses it. Thus bivalent signs alternate along each circuit, whose number of terminals is even. In a noncrossing perfect matching the two ends of a chord are opposite in parity because the terminals strictly between them must be matched among themselves. Hence every Catalan matching is admissible on this fixed positive map. This proves (1) and its mod-two version. At \(g=0\) the entire connected link is one alternating circle and the reduced presentation is empty.

## Equivalence with signed trivalent maps

Let \(J(H)\) count the \(3^g g!\) possible trivalent registrations of an arbitrary connected oriented plane trivalent graph with \(g\) plus and \(g\) minus spots **for which** \(P(H,\psi)=1\). Here there is no restriction on the signs at the ends of an edge. Equation (1) implies
\[
              J(H)\le K(G)\le 4^k J(H)                              \tag{2}
\]
for any positive refinement \(G\) suppressing to \(H\). Indeed every disk factor is positive and at most \(4^{j_C}\).

Every such \(H\) admits a fixed positive refinement with \(m\le6g\). Subdivide each plus-to-plus edge once by a minus bivalent spot, each minus-to-minus edge once by a plus bivalent spot, and leave opposite-sign edges untouched. This also subdivides a same-sign loop using its two distinct darts. The number of plus-to-plus edges equals the number of minus-to-minus edges, since the two parts each have total valence \(3g\). Thus the new bipartite map has \(k\le 3g/2\) bivalent spots in each part. The cubic rotations, their possible registrations, and all signed words \(w_C\) survive suppression. By (2) it realizes at least \(J(H)\) positive native spheres before the \(8m\) unmarking factor.

The earlier equivalence between uniform exponential bounds for cubic maps and for sphere triangulations therefore carries over with the explicit positive refinement (2). For a fixed signing on a fixed \(H\), its successful registrations form a subset of the rooted cubic charts counted in the earlier \(P_g\) mod-two bound: fix a dart of \(H\), so different registrations remain distinct. In particular
\[
                  K(G)\le 4^k C^g(g+1)^{12g/25}.
\]
The simpler \(4^k3^g g!\) already proves an exponential count for \(g=O(m/\log(m+1))\). These statements concern the registrations on a fixed positive chart. [Fixed cubic upper estimate](../sphere-surface-map-encoding.md#the-remaining-count)

## A shorter positive lift for every stacked native sphere

Cut an \(N\)-tetrahedron one-vertex sphere along a dual tree as in the native inverse. Its stacked ball has \(2g\) boundary triangles, \(g=N+1\). Their plane dual \(H\) is simple, cubic and 3-connected. The actual mating of the boundary triangles pairs its vertices and records their three-port identifications. One can choose signs at the two vertices of each mate pair independently of the other pairs, subject to the two being opposite. Changing this choice reverses the corresponding generator, so the normal-generation test is unchanged.

Let \(e_0\) be the number of edges joining actual mates. Under independent fair signs for the pairs, every such edge has opposite endpoint signs, and every other edge has probability \(1/2\) of having equal signs. Thus already some signing uses at most \((3g-e_0)/2\) subdivisions. The following elementary strengthening uses 3-connectivity.

First, no two vertices of \(H\) have all three neighbours in common. Such vertices and their three neighbours would form an embedded \(K_{2,3}\). Each of its three complementary regions has a boundary through exactly two of the three common neighbours. The two degree-three centres have no remaining incident edges. Any additional vertex in the region would therefore be separated from the opposite neighbour by deleting these two boundary neighbours. If there were no additional vertices, the five vertices could not all have odd degree in the cubic graph. This proves the assertion.

At each mate pair name its two slots temporarily 0 and 1. Flipping the pair's binary sign is a variable. Each edge joining two different pairs prefers one of the two XOR values for their variables. Between each two pairs, cancel off edges preferring opposite XOR values, one against one, as far as possible. The total unsatisfied cost of each cancelled pair is always one. Because \(H\) is simple, two edges imposing opposite XOR values have a common endpoint at one pair and distinct endpoints at the other. Regard their common endpoint as the centre of two edges going to both slots of that other pair. Let \(D\) count all uncancelled edges, including the \(e_0\) direct mate edges.

At mate pair \(i\) let \(a_i\) be its number of such centres, \(b_i\) the number aimed at its two slots, and \(d_i\) the number of incidences with uncancelled edges, counting a direct mate twice. Then \(2a_i+2b_i+d_i=6\), \(a_i\le2\), and \(b_i\le2\) by the absence of common triples of neighbours. To see the last inequality, distinct centres aimed at \(i\) must be distinct vertices by their degree. When \(b_i=2\) only one incidence remains at either slot, so \(a_i=0,d_i=2\). When \(b_i=1\) the possibilities are \(0\le a_i\le2,\ d_i=4-2a_i\); when \(b_i=0\), \(d_i=6-2a_i\). In all cases \(a_i-b_i\ge1-3d_i/2\). Each centre contributes once at its source and once at its target, while \(\sum_i d_i=2D\). Summing gives \(D\ge g/3\).

Form a weighted simple graph on the mate pairs, with one edge per noncancelled interaction between distinct variables; its weight is the number of uncancelled preferences there, all of the same sign. Its total weight is \(D-e_0\) and its maximum degree is at most six. A greedy edge colouring needs at most eleven colours since an edge meets at most ten other edges. Take a matching of weight at least \((D-e_0)/11\). Choose the signs on each matched pair of variables to satisfy its common preference, uniformly among the two possibilities. Make these choices and the other variable flips independently. Every other interaction still has uniformly random XOR because it joins distinct matching components. Compared with \(3g/2\), the expected number of same-sign edges has decreased by at least
\[
                   e_0/2+(D-e_0)/22\ \ge\ g/66 .
\]
Consequently some signing gives at most \(49g/33\) same-sign edges. Subdivide exactly those edges as above and choose any of the positive completions in (1). The positive native sphere realizing the original mating has at most
\[
                        3g+49g/33=148g/33
\]
tetrahedra, improving the previous \(5g\) positive construction for all native inputs here. The signing, the mate matching used in the averaging proof and the chosen Catalan chords need no marks for the inverse. From a positive output read one of its at most eight oriented diagrams, cut its red system and suppress its bivalent spots. This returns the original cubic plane map *with its actual glued mates and port identifications*. The boundary graph of a stacked ball determines the ball because its tetrahedra are its four-cliques, by induction on attaching each new vertex to the three vertices of a boundary face. Restoring the recorded outer-face identifications recovers the unmarked original triangulation. Thus an unmarked output has at most eight original inputs across all signing choices once one output per original has been chosen, and the stated size saving entails no extra per-generator marking. [Native one-vertex reduction and the previous positive size](positive-presentations-and-binary-planar-rotations.md#from-words-to-spheres) · [One-vertex stacked-ball reconstruction](../sphere-surface-map-encoding.md)

The finite regression checks every mate involution on five stacked boundary graphs with four through ten vertices, 2,013 matings in total. It enumerates all signings modulo global reversal and checks both the defect estimate and the number of subdivisions. [Reproducible signing check](verify_short_positive_lift.py)

## A factorial rank obstruction on genuine mixed sphere diagonals

For arbitrarily large \(g=N+1\), take an actual one-vertex sphere and the positive lift just constructed. Its number of bivalent pairs is below \(g\). Subdivide any turn edge further by consecutive minus and plus spots in the appropriate alternating order, repeating until \(k=g\). Each insertion preserves the suppressed trivalent map and its actual cubic registration \(\psi\). Equation (1) guarantees a sphere completion \(s_0\) of this enlarged positive map. One-vertex spheres exist at unbounded sizes, for instance by repeated native two-tetrahedron insertions. [Vertex-preserving insertions](counting-native-moves-on-all-one-vertex-spheres.md)

Let \(D\) be the full group of plus-site bivalent rotations and permutations, acting trivially on the trivalent spots. Its order is \(2^k k!\). On the matrix of crosses \(s=u^{-1}v s_0\), \(u,v\in D\), every diagonal is the true sphere \(s_0\), every difference uses the same cubic registration \(\psi\), and each row presents every bivalent completion exactly once. Precisely \(a=\prod_C\mathrm{Cat}_{j_C}\le4^k\) of those completions have zero first mod-two homology. In this particular orbit all \(a\) are spheres by (1).

Over **any field**, a square matrix on these indices with nonzero diagonal and support contained in the mod-two-acyclic crosses has rank at least
\[
                      \frac{|D|}{a}\ \ge\ \frac{k!}{2^k}.
\]
Indeed each row has at most \(a\) potential nonzero entries. In a uniformly random ordering of the indices, select an index whenever it is earliest among the support of its row. The probability is at least \(1/a\). In the induced order the selected principal submatrix is triangular with nonzero diagonal, so its expected size is at most the rank. This proves the inequality for any field and allows arbitrary nonzero on-support entries. In particular an exponential-rank sewing test cannot retain all these diagonals while excluding the entire positive-mod-two-Betti tail, already on mixed maps with \(m=5g\) in the native range \(k\le g\). This does not exclude constructions that restrict the group orbit or make different use of the surviving registrations. [Explicit high-Betti survivors on the bivalent orbit](high-betti-survivors-on-the-bivalent-native-coset.md)
