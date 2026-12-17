# Suppressing two-port chains in the sphere face-chart census

In the planar cubic-map census on \(12N\) darts put \(e=2N\). The cubic map \((u,s)\) has \(2e\) vertices (the \(u\)-triples), called ports. The matching \(v\) pairs the ports in orientation-reversing cyclic bijections. Contract each connected cubic component to a vertex of a graph \(G\), with one edge per paired set of ports. In a connected table let \(r=e-|V(G)|+1\).

Count rooted coloured sphere tables, marking one of the \(6e\) darts. Equivalently give each unrooted orbit weight \(6e/|\mathrm{Aut}|\). All automorphisms that fix a dart are trivial because \((u,s,v)\) is transitive. This is also the marked-head count used in the one-matching census; the weights below use the original, unexpanded face chart.

**At rank one the exact answer is \(3\,4^e-2\). At rank two it is**
\[
                  \boxed{\frac e6\big[(54e-37)4^e-87e+19\big].}
\]
Rank two contributes 327 tables at \(N=1\) and 30,330 at \(N=2\). The rank-one contributions there are 46 and 766. For each fixed \(r\ge2\) the count at sufficiently large even \(e\) is exactly \(4^e p_r(e)+q_r(e)\) with rational polynomials of degree at most \(2r-2\), and its sharp order is \(\Theta_r(4^e e^{2r-2})\). The constants need not be uniform in rank.

### The effective edge calculation

The presentation has one generator per nontree edge of \(G\) and one relator per alternating \(s,v\) circuit. Walking across a \(v\)-gluing reads its edge letter with the sign of the direction; tree crossings and \(s\) steps are silent. Indeed the planar \((u,s)\) components, with their pure and mixed returns, are simply connected. The three \(v\)-steps between paired triples are identified as parallel transports by \(v^2=(u^{-1}v)^2=1\); this is the regular six-dart \(S_3\) chart. These leave precisely the alternating \(v,s\) circuits. A connected table with these planar component maps is a sphere precisely when the resulting group is trivial. [First-return group](nonabelian-wick-cumulants-on-six-site-face-charts.md) · [Native census code](count_face_chart_matchings.cpp)

Each cubic component has an even number of ports. There are two connected plane components with two: the theta graph and the dumbbell (one loop at each end of a bridge). On the theta graph the three \(s\)-arcs transport all darts between its ports in reversed cyclic order; the orientation-preserving automorphism group of the unrooted chart has order six. On the dumbbell one dart passes between its ports, and the other two on each side pair to each other. Its automorphism group has order two: the bridge distinguishes one dart at either chosen end, and the two ends can be exchanged.

Follow a chain of \(l\) two-port stations between two given larger ports. If all stations are theta graphs, tracing the chain gives a reversed cyclic bijection between the two triples. Indeed there are \(l\) theta transitions and \(l+1\) gluing transitions, all reversing. Call this type \(T\). Otherwise the effective matching has one through pair and one cap at each end, type \(D\). Composing two perfect matchings with three endpoints on each shore always leaves an odd number of through strands; after passing through a single one-through matching it can only be one. Any extra closed circuits confined inside the chain read the identity. After contracting a spanning tree of its interval, a path between opposite ends reads the macro-edge letter once with its orientation, while two ends on the same side give a zero word. Backtracking cancels freely, independent of the local phase.

With absolute names on the two terminal ports the groupoid weights for a given length are
\[
 \begin{array}{c|c|c}
  \text{type}&\text{individual endpoint states}&\text{weight per state}\\ \hline
  T&3&1\\
  D&9&(4^l-1)/3 .
 \end{array}
\]
In a directed chain each station has two entrance choices. Dividing by its chart symmetries gives \(2/6\) for theta and \(2/2\) for dumbbell. Each interface has three phases. Thus the total weight is \(3\cdot4^l\), and all-theta weight is three. Its three phases have equal weight by rotating one end. For a chain containing a dumbbell, the independently rotatable two end interfaces are distinct, and their rotations transitively permute the nine choices of through endpoints. This includes \(l=1\); for \(l=0\) only a direct \(T\) phase occurs. Weights remain valid in the presence of stabilizers by dividing the labelled choices by the station automorphism groups.

### Ranks one and two

Rank one forces every degree to be two, so the connected graph \(G\) is a circuit. Give it a starting station and a direction. Its total weight is \(4^e\) and the all-theta part has weight one. With any dumbbell, cut the cyclic chain at its unique through transition. A closed alternating circuit goes through that transition exactly once; other passes through that station fold back. Its winding in \(G\) is a unit, which kills the sole generator. In the all-theta ring the holonomy is a cyclic rotation. It is uniform in the three choices by varying one gluing phase. Its orbits all have length its order, so the group is trivial exactly for the identity. Dividing by the \(2e\) choices of oriented starting station and multiplying by \(6e\) marked darts gives the claimed answer, including the two-station circuit of parallel links.

Rank two forces one four-port chart \(H\) and \(m=e-2\) two-port stations. Suppression gives a bouquet of two loops. In a representative of each unrooted \(H\) pair its four ports in one of three ways, choose a deterministic order and orientation of the two pairs, and choose the chain types. For types \(i,j\in\{T,D\}\), let \(A_{ij}\) be the number of successful effective states summed over all \(H\) and the three pairings with weight \(1/|\operatorname{Aut}H|\). The [finite coefficient verifier](count_rank_two_face_chart_chains.py) gives
\[
                A_{TT}=109/4,\qquad A_{TD}+A_{DT}=161,
                \qquad A_{DD}=216.
\]
It enumerates the four-port plane cubic maps by the rooted spanning-tree and disk-matching catalogue. For every state it traces the alternations on the twelve original darts and tests the resulting two-generator presentation. Each positive certificate is a simplification to zero generators; every other case has nontrivial integral abelianization.

Set \(D_l=(4^l-1)/3\). Accounting for every division of the \(m\) stations between the ordered chains, the rooted count is
\[
  6e\Big[(m+1)A_{TT}+(A_{TD}+A_{DT})\sum_{l=0}^mD_l+
                          A_{DD}\sum_{l=0}^mD_lD_{m-l}\Big].
\]
The two sums are \(((4^{m+1}-1)/3-(m+1))/3\) and \(((m+1)(4^m+1)-2(4^{m+1}-1)/3)/9\). Substitution yields the displayed polynomial-exponential formula. The independent unreduced \(N=2\) census on the three-component maps also gives 30,330. [Full census](census_spheres_from_six_site_face_charts.py)

### Every fixed rank

For \(r\ge2\) let the core consist of the vertices of degree at least four, joining them by the suppressed chains. Since \(\sum(\deg-2)=2(r-1)\), the number of core vertices is at most \(r-1\), the number \(E\) of core edges is at most \(2(r-1)\), and their plane cubic charts together have at most \(12(r-1)\) darts. Enumerate their unlabelled multiset, then fix representatives, pair their ports into a connected graph and assign effective states. For a multiset with type multiplicities \(m_H\) the denominator for all labelled port readings is \(a=\prod_H |\operatorname{Aut}H|^{m_H}m_H!\). Test each state on the compressed nonabelian group. If it passes and has \(h\) one-through edges, it contributes to the inverse-automorphism generating function in the *original* edge count the rational summand
\[
                  \frac{z^{E+h}}{a(1-z)^E(1-4z)^h}.
\]
This follows from the two chain series \(\sum_{l\ge0}z^l=(1-z)^{-1}\) and \(\sum_{l\ge0}D_lz^l=z/((1-z)(1-4z))\), with one original edge per core edge before adding the \(l\) stations. The exact rooted count is \(6e\) times the coefficient of \(z^e\) in this finite sum. Partial fractions prove the polynomial degree bound.

The maximal pole order \(2r-2\) at \(z=1/4\) occurs with positive coefficient. Use \(r-1\) four-port tetrahedral \(K_4\) charts. Connect consecutive charts by two edges, with a loop at each end of the chain; for one chart use two loops. This connected four-regular graph is a cactus with \(r\) constituent cycles. At each chart pair its ports according to those cycles and make all edges type \(D\). For each designated local pair of ports choose the \(s\)-dart going directly to its partner in \(K_4\). Then the through circuits are exactly the cactus cycles. They each impose a unit for a separate independent generator, proving success. Taking all chain lengths large supplies the stated pole, and other contributions are nonnegative at its leading order.

Long chains can also be removed at growing rank. Every effective \(T\) state is realized directly and every effective \(D\) state is realized by one dumbbell. Suppressing the two-port vertices in the resulting reduced table recovers the effective diagram, including both through endpoints. For a fixed reduced state, orient and order its distinguishable edge slots in one chosen representative. A length composition and each chain's station types and relative gluing choices cost \(O(e)\) bits in total; any unrooted expansion has such a description on this representative and a final root dart costs \(O(\log(2+e))\). Thus an unbounded logarithmic rate in the face-chart family is equivalent to one in the subfamily in which all two-port charts are dumbbells and no two are adjacent. The all-two-port case already has the explicit rank-one answer.

### Exactly which edges can carry the remaining group

Write \(G_T\) for the spanning subgraph of three-through edges of a compressed core, including isolated vertices. Call its connected components bags and let \(q=\beta_1(G_T)\). At each \(D\) endpoint retain its cap pairing and leave its through dart open. Within every bag trace the \(s,T\) alternations and retained caps. They form closed internal circuits plus a perfect matching of its open darts by internal paths. Crossing the \(D\) edges then partitions them into through circuits, traversing every \(D\) edge exactly once over the full collection. If there are no \(D\) edges, there is one bag and no through circuit.

Form the bipartite incidence graph \(J\) between bags and through circuits, with one incidence for each matched pair of through ends at a bag, counted with multiplicity. It is connected because the original core is connected. Temporarily kill every \(T\) generator, so the target graph is obtained by contracting every bag to one vertex. The internal relations disappear, and the through circuits are edge-disjoint closed walks using the \(D\) edges. In binary homology their indicators are independent: their supports are disjoint and nonempty. The resulting first Betti number equals
\[
      |D|-\#\text{bags}+1-\#\text{through circuits}=\beta_1(J).
\]
A sphere therefore requires \(J\) to be a tree.

Whenever \(J\) is a tree, each through circuit visits its bags without repetition (one visit for a single loop). Different circuits join at bags with tree incidence. Omit one \(D\) edge on each such circuit. The other \(D\) edges give a spanning tree on the contracted bags, including when a one-edge circuit has no remaining edge. Join this to a spanning forest within \(G_T\). In the actual presentation each through relator now contains exactly its own omitted-edge generator once with sign \(\pm1\); all its other letters are \(T\) generators. Eliminate that private generator and relator. The exact group is the free product over bags of their internal presentations, each on its own \(q_b\) independent \(T\) letters with relators only from that bag's closed internal circuits. Consequently a sphere requires and suffices that \(J\) be a tree and every internal group be trivial.

This gives an upper bound \(\exp(O(e+Q\log(2+Q)))\) on all rooted successful cores and their original expansions with \(q\le Q\), even when \(r\) is large. Within each bag encode a rooted spanning tree of its cubic components. Their local plane maps have exponentially many rooted descriptions in their total size. Mark incidences as parent, tree children, nontree or \(D\); list children by their first occurrence in the rooted plane map, with one of three phases per tree edge. Pair the remaining \(2q_b\) nontree slots at cost \((2q_b-1)!!\), including three phase choices per edge. At \(D\) slots give the through dart, determining the local cap. The bag now knows all its paired through ends by actual tracing. Give \(J\) a root bag. Within any visited bag identify the parent pair, if present, and visit child circuits in deterministic order of their pairs. At a circuit list its child bags in traversal order after the parent, providing one choice of sense at each visited local pair. These data reconstruct precisely the \(D\) pairings connecting the successive visits. The tree lists, port choices and component counts cost \(O(e)\) bits, and the bag factorials together cost \(O(Q\log(2+Q))\). This proves the bound including the earlier chain expansion. In particular a superexponential family must have more than \(O(e/\log(2+e))\) independent cycles among its three-through edges alone.

### Summing the growing ranks in the four-port, one-through family

Keep every core vertex four-valent, allow all its connected plane cubic charts, and use type \(D\) on every core edge. The group criterion just proved says precisely that the bag/circuit incidence graph is a tree. At \(k\) core stations there are \(2k\) core edges and \(k+1\) through circuits. Every station visits two different through circuits. Suppressing the degree-two bag nodes of the incidence tree gives an ordinary unrooted tree on the \(k+1\) circuit vertices, with a decorated station on every tree edge.

The weight of a station between two individually named circuit incidences is
\[
                   W=2!\,3^4\sum_H\frac1{|\operatorname{Aut}H|}=432 .
\]
Indeed choose the open dart at each of its four ports. Tracing the local caps pairs these ends; assign the resulting two pairs to the two incidences. The catalogue has \(\sum_H1/|\operatorname{Aut}H|=8/3\). One can also read this directly from \(A_{DD}=216\): with a single station every choice of its four through darts works for exactly one of the three core edge pairings, namely its local pairing.

At a circuit vertex of degree \(b\), line up the \(b\) distinct incident stations in cyclic order and choose an entrance dart of its local pair at every station. Reverse traversal produces the same edges. There are \(2^{b-1}(b-1)!\) possibilities, including the single loop for \(b=1\) and the two possible double-edge gluings for \(b=2\). For an unlabelled underlying tree divide by its automorphism order, or equivalently sum over named trees and divide by \((k+1)!\). A named tree with prescribed degrees \(b_i\) occurs \((k-1)!/\prod_i(b_i-1)!\) times by the Prüfer sequence bijection. The degrees \(b_i-1\ge0\) sum to \(k-1\); there are \(\binom{2k-1}{k}\) such sequences of degrees. Thus the exact effective inverse-automorphism weight at size \(k\) is
\[
                 w_k=\frac{864^k}{4k(k+1)}\binom{2k}{k},\qquad k\ge1 .
\]
For example \(w_1=216=A_{DD}\). On the unreduced charts at \(N=2\), the only possible member has one station and a one-dumbbell chain on each of its two loops; the rooted contribution is \(24w_1=5184\).

Write \(t(z)=z^2/((1-z)(1-4z))\) for an original one-through core edge with arbitrary chain length. The whole family has generating function \(\sum_{k\ge1}w_k t(z)^{2k}\) before the factor \(6e\) for a marked dart. Since \(w_k^{1/k}\to3456\), its growth constant in \(e=2N\) is the reciprocal of the unique positive solution of \(\sqrt{3456}\,t(z)=1\):
\[
                        \frac{5+\sqrt{9+96\sqrt6}}2
                           =10.3126662431\ldots .
\]
For the limit on coefficients, bound \(w_k\) above and below by constant multiples of \((3456\pm\epsilon)^k\) for any fixed small \(\epsilon>0\). The resulting geometric sums in \(t(z)^2\) are rational with a unique simple smallest-modulus pole on the positive real axis, since consecutive coefficients of \(t(z)\) are positive from degree two on. Their rates converge to the displayed value as \(\epsilon\downarrow0\), also on the even subsequence. Thus summing these growing ranks rigorously improves on the per-\(e\) base four at every fixed rank. This constant counts the specified rooted face-chart family; conversion to ordinary triangulation size uses the full chart cost.
