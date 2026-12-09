# An upper bound for uncoloured closed-manifold triangulations

For connected generalized triangulations of closed 3-manifolds, with all triangular face occurrences paired to distinct occurrences and arbitrary affine face maps, the argument gives
$$
 U_{N,V}\le e^{O(N)}N^{(N-V)/2},\qquad U_N\le e^{O(N)}N^{N/2}.
$$
Here $U_{N,V}$ counts classes with exactly $V$ vertices. The implied constant is uniform in $V$. The argument accommodates both orientabilities and pairs of different faces of a single tetrahedron.

**State invariant.** Give each unpaired triangular face three ports, one per edge. Each of the six local tetrahedron edges initially connects the two corresponding ports of its incident faces. During any partial gluing, these elementary intervals and the port identifications form a disjoint union of circles and paths. Each circle represents one finished edge class. Contract each remaining path to an edge between its two free ports. Group the ports by face to get a cubic multigraph $H$, initially $N$ copies of $K_4$. Paths whose ends lie on the same face give loops. Gluing faces $A,B$ inserts three new matching arcs and smooths the ports. Every path or circle changed in this operation contains at least one new arc. This invariant also holds for partial and completed pairings whose quotients have reversed edges. The final Euler characteristic calculation uses triangulations of closed manifolds, in which every open cell is embedded.

**Uniform bound for a single step.** Let $C$ be the number of finished circles, $L$ the number of loops of $H$, and $D=\sum_{u<v}(m_{uv}-1)_+$, with $m_{uv}$ the number of edges between distinct faces. Put $P=C+(L+D)/2$. Remove all old tracks incident to $A,B$ before counting new external tracks. Each added external track raises $L+D$ by at most one, including additions to an existing bundle. If $c$ circles close, there are at most $3-c$ new open tracks. For $c=0,1$ this gives $\Delta P\le2$. For $c=2$, either one removed track was a loop, or each closed circle consumes an old $AB$ edge, giving at least two such edges. Thus at least one unit of $L+D$ was lost. For $c=3$ each circle consumes just one new arc and hence requires an old $AB$ edge between its two ports. The old triple bundle loses two units of $D$. These cases also give $\Delta P\le2$.

**Distance bound.** If $d_H(A,B)>3$, including infinite distance, their external neighbor sets $X,Y$ are disjoint with no edge between $X$ and $Y$. If neither selected face has a loop, every new track is an $X$-to-$Y$ edge. Group these edges by their ordered pair of endpoints. For a given $x\in X$, the bundles form a partition of the old $xA$ bundle, so their total excess is bounded by the old excess at $xA$. No circles or loops arise. If exactly one selected face has a loop, its loop is consumed. There is one cross edge, creating no excess, and one same-side track, increasing $L+D$ by at most one. If both selected faces have loops, two loops disappear. The two external ports yield one cross edge, and at most one circle closes. Thus $\Delta P\le0$ in all three cases. Distance greater than two would be insufficient for the parallel-edge argument because an existing cross edge could be doubled.

**Global count and symmetries.** Initially $P=0$; at exhaustion $P=E$, the number of tetrahedral edge classes. For every triangulation of a closed manifold, $E=N+V$ by Euler characteristic, so at least $k=\lceil (N+V)/2\rceil$ of its $2N$ steps choose a partner at distance at most three. Fix a deterministic face order throughout, always choosing the least remaining face as $A$. The number of prospective partners within distance three is at most $3+6+12=21$. Mark any $k$ near steps, and overcount by allowing all $4N$ possible face labels at every other step. Every step has at most six choices of face map. There are at most $2^{2N}21^k(4N)^{2N-k}6^{2N}$ labeled histories. These histories include every labelled triangulation with the prescribed number of vertices. Connectedness makes restriction to one ordered tetrahedron flag injective on its automorphism group, giving size at most $24N$. A complete flag fixes the tetrahedron's four vertices and the face maps propagate this information to every other tetrahedron. Dividing by $24^N N!/(24N)$ yields the displayed estimates. With $k=\lceil N/2\rceil$ the same count bounds the whole class at once.

**Independent exhaustive local verification.** Run `python3 verify_exposure.py`. The verifier fixes two ordered faces and enumerates every partial matching within their six ports, every partition of the remaining ports into external neighbors of degree at most three, every allowed multiplicity between distinct external neighbor pairs, and all six face maps. Unseen external vertices and loops entirely at external vertices affect neither the potential difference nor the threshold distance. Leaving some external degrees unfilled also covers every choice of unseen completion. The script traces connected components on the six ports and measures the actual change in loop and parallel-edge counts. This finite verification therefore covers all graph sizes. It gives the following counts of local descriptions, including multiplicities arising from port labels. They serve to reproduce the check rather than to count isomorphism classes.

| Distance | Closed circles | Local gluings | Largest $2\Delta P$ |
|---|---:|---:|---:|
| Above 3 | 0 | 2,628 | 0 |
| Above 3 | 1 | 18 | 0 |
| At most 3 | 0 | 45,612 | 3 |
| At most 3 | 1 | 2,406 | 4 |
| At most 3 | 2 | 108 | 4 |
| At most 3 | 3 | 6 | 4 |

All 50,778 descriptions satisfy both inequalities. The local constant 2 is attained in an actual initial tetrahedron. Glue two faces of its $K_4$ so that their common edge closes and each of their two other ports is matched according to the same external face. This closes one circle and creates two loops.

**Published coloured lower-bound benchmark.** In dimension 3, the connected family in §4 of Chapuy–Perarnau uses $N=12k$ tetrahedra; their labelled estimate gives at least $(k!)^2 N!/4$ colored, bipartite-labeled graphs. An uncolored connected class admits at most $24$ global vertex colorings, since colors on one tetrahedron propagate, and at most two choices of its bipartite sides. Its labeled count is bounded by $48N!$. Hence $U_{12k}\ge(k!)^2/192$. To reach every sufficiently large even size, insert at most five colored dipoles. Cut a dual edge, insert two new tetrahedra joined along the three other colors, and reattach the two free faces. The inserted pair is a 3-ball with its boundary formed by those two triangles and preserves the PL manifold. Each inverse dipole removal has $O(N)$ choices, so boundedly many insertions cost at most a polynomial in the lower count. To reach odd size $N$, perform a stellar subdivision of one colored tetrahedron at size $N-3$. Distinct corner colors make this tetrahedron embedded. A new vertex admits a unique inverse $4\to1$ replacement, so at most $O(N)$ inputs yield a given output. Consequently
$$
 \tfrac16\le\liminf\frac{\log U_N}{N\log N}\le\limsup\frac{\log U_N}{N\log N}\le\tfrac12.
$$
The finite check establishes optimality of the per-step potential increment only. The [planar vertex-link separator proof](planar-link-growth.md) gives the sharp leading coefficient $1/3$. [Chapuy–Perarnau, §4 and Corollary 2](https://arxiv.org/pdf/1807.01022#page=12)

## Probability form and limits of the potential

Choose the partner of a deterministically selected face uniformly. With $2j$ faces present, the conditional probability of a near step is at most $q_j=\min(1,21/(2j-1))$. If $S$ is the total near count, the lemmas give $E\le2S$ pathwise. Iterated conditioning gives
$$
 \Pr(E\ge r)\le z^{-\lceil r/2\rceil}\prod_{j=1}^{2N}(1+(z-1)q_j),\qquad z\ge1.
$$
At $z=N$ the product is bounded by $\prod_{j=1}^{2N}(1+21N/j)=\binom{23N}{2N}$. There is no independence assumption on the near indicators. For a tetrahedral gluing with $R$ inverted edge classes the total number of vertex-link vertices is $2E-R$. Thus $E=N+(\sum_v\chi(L_v)+R)/2$. The number of unlabelled connected realizations of prescribed vertex links and a prescribed value of $R$ is at most $e^{O(N)}N^{N/2-(\sum_v\chi(L_v)+R)/4}$.

The uniform per-step constant two cannot be improved by adjusting coefficients in $C+aL+bD$. A triple bundle whose three strands all close gives increment $3-2b$. Gluing a pair of fresh tetrahedra first produces a triangular prism in the boundary dual graph. Pair the ends of a vertical rung, closing it and duplicating both other rungs. The increment is $1+2b$. Their maximum is at least two for every $b$.

The coloured lower estimate above is a benchmark. The [three-tetrahedron branched construction](branched-lower-bound.md) raises the lower coefficient to $1/3$ at every sufficiently large size. An [ordinary covering construction](lower-bound.md) separately gives $4/15$. Petri–Raimbault study typical edge counts. Aliev–Amburg consider gluings without imposing spherical vertex links. [Petri–Raimbault, §2.4](https://arxiv.org/pdf/2009.11923) · [Aliev–Amburg, §6](https://arxiv.org/html/2610.33344v1#S6)
