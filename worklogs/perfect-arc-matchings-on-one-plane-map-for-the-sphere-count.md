# Perfect matchings of the arcs of one plane map

Write products right to left and let \(c(f)\) count all permutation cycles. Fix permutations \(P,\sigma\) of \(s=2m\) sites with transitive generated group and
\[
 t+c(P)+c(\rho)=s+2,\qquad t=c(\sigma),\quad \rho=P\sigma .
\]
An unknown perfect matching \(J\) specifies all four native matchings, on exactly \(2s\) tetrahedra:
\[
         I,\quad \sigma^{-1},\quad \rho^{-1},\quad B=\rho^{-1}J.                 \tag{1}
\]
There are two tests.

1. Require \(\langle\sigma,B\rangle\) transitive and \(t+c(\rho^{-1}J)+c(P^{-1}J)=s+2\).
2. Give each transposition of \(J\) its own free generator. Put the generator on one arc and its inverse on its mate. Read the signed letters around every cycle of \(P\) and every cycle of \(\rho\) in permutation order. Require the group on these generators and relators to be trivial.

Let \(A_s\) be the maximum number passing both tests over fixed rooted templates of size \(s\). For an absolute \(C\),
\[
 A_s\le 48s\,S_{2s},\qquad S_N\le e^{O(N)}\max_{2\le s\le CN,\ s\ {\rm even}} A_s.       \tag{2}
\]
In particular the additional constraint that *both* three-colour subsystems sharing the first two matchings are connected and planar, while the two remaining matchings differ by a fixed-point-free involution, retains the unrestricted growth question. There is also an [earlier universal involution model](involutive-fourth-mapping-cone.md) obtained from boundary triangle pairings, with prescribed triangle dipoles. The simultaneous connectedness in (1) gives the two short tests above. A lower-bound family that eliminates the group test before choosing the matching is given below.

## Making every mixed return a transposition

Begin with the [two connected planar charts on the same vertices](two-triangle-cacti-and-a-vertex-permutation-for-all-spheres.md) obtained from a sphere. Their total number of darts is linear in its tetrahedron count. Their combined vertex orders interleave the separate chart rotations. A mixed facial walk gives a word in site letters, one positive letter at each red-to-blue transition and one negative at each blue-to-red transition. One site letter is set to one. The normal quotient of this presentation detects the sphere, and the original inputs are recoverable up to an exponential factor. The following changes are entirely in the permutations of darts.

* At a walk with \(k\ge3\) blue runs take two consecutive positive corners \(a,c\) with negative corner \(b\) between them. Add a red half-edge in the first corner and a blue half-edge in the second, immediately before the exiting blue dart in each. Their other ends are a common new two-valent site \(z\). The facial successor splits the old walk: one new cyclic word is \(x_a x_b^{-1}x_c x_z^{-1}\); the other replaces the displayed three old letters by \(x_z\) and retains the rest. Thus the new presentation adds a generator with its defining relation. The two walks have two and \(k-1\) runs. The separate donor charts each acquired a single leaf. The two chosen corners are distinct even when they lie at the same site.
* At a walk with just one blue run, put four half-edges \(r,b,\bar r,\bar b\) consecutively in its positive corner at \(u\), with a red loop and a blue loop as indicated by the bars. Starting from the old incoming red dart the facial successor traverses \(r,\bar b,\bar r,b\), then the old exiting blue dart. This replaces \(x_u\) by \(x_u x_u^{-1} x_u\), adds one run and has used all four new darts. Each monochromatic chart gains a loop with consecutive ends, preserving planarity.

Other walks keep their words. Each move adds one port. With \(s_0\) original blue runs the number of moves is at most \(s_0\), since each initial walk of \(k\) runs needs \(k-2\) splits if \(k\ge3\), one padding if \(k=1\), and none otherwise. Hence \(s\le2s_0\). Mark the original darts and sites to undo all moves by restricting each cyclic order, at exponential total cost.

On the red ports use \(\sigma\) for the previous marked corner at a site and \(P\) for the next mark along a red face. Use the red-to-blue transition to identify the blue ports with the red ones. Let \(B\) advance around a blue face in these coordinates. The [mixed-port formula](mixed-face-permutations-of-the-two-planar-charts.md) makes the mixed return on **ending** red ports equal to \(P\sigma B\). Every mixed walk now has two blue runs, so this is a fixed-point-free involution \(J\). The two port maps are connected on successful inputs by the rank argument in that formula: the exponent vectors are sums of differences of ends of blue runs, so their span of rank \(t-1\) forces the blue run graph connected, and interchanging the colours gives red connectivity. The plane incidence graphs give the red and blue Euler equalities. Transitivity and these equalities are precisely the connected planar port conditions.

## The signed presentation and its native size

Let \([i]\) denote the site (cycle of \(\sigma\)) containing \(i\). Form a directed graph \(D\) with one arc \(i\) from \(u_i=[P^{-1}i]\) to \(v_i=[i]\). It is connected by transitivity of the red pair. Its directed facial walks are the cycles of \(P\) and of \(\rho=P\sigma\), reversing the orientation of a whole family if coherent boundary orientations are desired. Indeed an incoming arc \(i\) has outgoing successors \(Pi\) and \(P\sigma i\) on its two sides. The cyclic order that interleaves the incoming and outgoing ends this way makes one vertex for each cycle of \(\sigma\). It has \(c(P)+c(\rho)\) faces and Euler characteristic two. This also covers loops and parallel arcs.

Write \(d_i=x_{u_i}^{-1}x_{v_i}\). For a pair \(Ji=j\) we have \([Bi]=[P^{-1}j]=u_j\). Its mixed word is \(x_{v_i}x_{u_j}^{-1}x_{v_j}x_{u_i}^{-1}\), cyclically \(d_i d_j\). Consequently opposite readings on paired arcs give exactly the original quotient: the labels of the arcs integrate to rooted site potentials along a spanning tree of \(D\) if and only if they have unit product around every closed walk. The facial walks suffice since the capped map is a sphere. This argument works in an arbitrary group.

For (1), the triples containing the first two matchings have cycle counts \(t,c(\rho),c(P)\) and \(t,c(B),c(\sigma B)\), and their orbit graphs are transitive. Their remaining mixed return is \((\rho^{-1})^{-1}B=J\). More explicitly the [native disk presentation](two-planar-permutation-maps-and-the-remaining-sphere-relators.md) runs from \(Bi\) to \(Ji\) and then to \(BJi\); it reads the successive factors \(x_{[Bi]}x_{[Ji]}^{-1}\). Inverting every site generator and changing the cyclic start gives exactly the mixed word above. The full native group is trivial precisely for a sphere under these connected planar hypotheses.

One unmarked output has at most 24 propagated colourings and two choices of shore. Isomorphisms to a fixed named red template differ by its transitive centralizer, of order at most \(s\). This proves the first inequality of (2). For the other direction encode also the two separate rooted donor charts before forgetting their unmarked corners, the sets of old darts and sites, and the port origins. The donors and subsets on \(O(N)\) darts have exponential inventory. The two transitive port pairs determine their identifications with the named coordinates once one port image per chart is given. These identifications determine the vertex match and the alternating red/blue blocks by the port formula. Restricting to old darts recovers the original cactus registration and the preceding transfer decodes the sphere with exponential ambiguity. Rooted red templates are bipartite plane maps on \(s\) edges, also with exponential inventory. This proves (2).

## Factorial pools for which the group vanishes identically

Divide the arcs into disjoint pairs of batches \(L_h,R_h\) of equal sizes \(k_h\), and allow any bijection between the two sides in each batch. Begin with the discrete partition of the vertices of \(D\). If every arc on one side of a batch has its ends in the same current part, identify the two ends of every arc on its opposite side. Repeat. If all vertices coalesce, **all \(\prod_h k_h!\) bijections kill the nonabelian group**. At every step all potentials already identified are equal in the presented group; \(d_i d_{Ji}=1\) then identifies the ends on the opposite side, independently of the bijection. The root pins the remaining common value. More generally any proof of triviality uniform on these batches suffices below.

For example take any nonempty connected alternating directed plane map on \(m\) arcs, and insert \(m\) directed plane loops in its corners, choosing the orientations that preserve alternation. Use its original arcs on one side and all inserted loops on the other. Every bijection qualifies. There are \(4m\) native tetrahedra. In all these batch families blue connectivity is automatic: in the site presentation each relator is a product of differences along blue runs, so a disconnected blue graph would give a nonzero additive character by assigning independent constants to its components. The remaining condition on the bijections is **only**
\[
                    c(P^{-1}J)+c(\rho^{-1}J)=s+2-t=:K.                    \tag{3}
\]
The left side cannot exceed \(K\), by the Euler inequality for the connected blue port pair.

There is an exact nonnegative sum for the sphere count in any such pool. Take two **unlabelled set partitions** \(\alpha,\beta\) of the arcs with \(|\alpha|+|\beta|=K\), where the bars count parts. At an arc put
\[
 U_i=(\alpha(i),\beta(i)),\qquad V_i=(\alpha(P^{-1}i),\beta(\rho^{-1}i)).
\]
For every batch and type \((u,v)\), count \(n_h(u,v)\) left arcs of type \((U_i,V_i)=(u,v)\). Require that the number of right arcs of type \((v,u)\) is also \(n_h(u,v)\). Then the number of successful named matchings is exactly
\[
              \sum_{(\alpha,\beta)\text{ meeting these conditions}}
                         \prod_{h,u,v} n_h(u,v)! .                          \tag{4}
\]
Indeed the two type equalities on a paired arc say that \(P^{-1}J\) preserves each \(\alpha\)-part and \(\rho^{-1}J\) preserves each \(\beta\)-part. The actual cycle counts must sum to at least \(K\), hence exactly \(K\) by connectedness. Both partitions must therefore be the actual orbit partitions, so every sphere matching is counted once. Conversely every type-compatible bijection qualifies. Formula (4) prices the number of independent choices after both planar cycle constraints. In fact each nonzero summand is **one**, by the rank argument below. Thus in a pool with uniform normal generation the exact answer is the number of admissible pairs of unlabelled set partitions. The individual factorials cannot supply the gain. The [loop-partner decoder](reading-loop-partners-from-a-single-blue-plane-map.md) bounds the one-stage loop example by an exponential at every substrate. Multiple stages also allow pairs of arcs that are both genuine nonloops in the original red graph.

## The two cycle partitions recover every successful matching

This recovery holds without a batch assumption. Set \(\alpha\) equal to the cycle partition of \(P^{-1}J=\sigma B\) and \(\beta\) equal to the cycle partition of \(B\). Construct the blue directed plane graph with arc \(i:[i]\to[Bi]\). Its dual is bipartite. Its dual edge \(i\) has endpoints precisely \(\alpha(i),\beta(i)\), tagging the two shores separately. Indeed the directed face through this arc in one family is the \(B\)-cycle of \(i\); in the other it is the \(B\sigma\)-cycle of its ending port \(Bi\), conjugate by \(B\) to the \(\sigma B\)-cycle of \(i\). Thus parallel classes of dual edges are exactly the types \(U_i\).

For any nonempty set of \(k\) matching pairs let \(E\) be their \(2k\) blue arcs and \(r\) their graphic rank in the blue dual. Then success implies
\[
                                      r\ge k+1 .                                  \tag{5}
\]
Deleting \(E\) from the connected primal leaves \(1+2k-r\) components, by plane graph duality (the components are the regions of the dual subgraph on \(E\)). Assign rational site potentials constant on each remaining component, modulo a common constant. This space has dimension \(2k-r\). Every unselected square relator vanishes there after abelianizing, since each of its two blue runs has endpoints in the same component. The \(k\) selected rows sum to zero on this space: summing all rows had given zero because \(B\) permutes the ports. Thus at most \(k-1\) more independent equations are available. A trivial group forces \(2k-r\le k-1\). This necessary argument already applies with zero rational first homology.

Make a graph whose vertices are the parallel classes \(U\) and whose edges are the matching pairs \(\{U_i,U_{Ji}\}\). It is a **forest**, allowing neither a loop nor a doubled edge: a cycle of \(k\) such pairs uses at most \(k\) distinct dual edge types and has rank at most \(k\). The degree of a vertex of this forest is the number of original arcs with that type. Within each tree its distinct types are graphic-independent in the blue dual, by applying (5) to all its edges. These facts hold with the roles of the donor charts exchanged as well.

Finally \(U_{Ji}=V_i\), since \(P^{-1}Ji\) lies in the \(\alpha\)-block of \(i\) and \(\rho^{-1}Ji\) lies in the \(\beta\)-block of \(i\). Equivalently use the same identities with \(i\) replaced by \(Ji\). Hence the oriented keys \((U_i,V_i)\) are **all distinct**, and
\[
       Ji=\text{the unique arc with key }(V_i,U_i).
\]
This uses unlabelled parts and the fixed red template alone. Conversely in (4), every compatible matching at the indicated total number of parts has precisely those actual cycle partitions and is a sphere by the uniform group certificate. Thus every feasible partition pair produces exactly one matching. For a general template with no certificate, construct the same unique candidate from the partitions, check its actual orbits and apply the signed word test. The [complementary forest criterion](complementary-forests-in-the-perfect-matching-port-model.md) supplies a second, nonabelian sufficient test. The count required for superexponential growth is an unbounded logarithmic number of successful partition pairs per arc.

The [verifier](verify_perfect_arc_matching_transfer.py) performs the two changes in the literal flag-dart rotations and independently constructs (1). The one-tetrahedron sphere gives 92 native tetrahedra and passes sphere recognition. The lens space \(L(5,2)\) retains torsion of order five, and the Poincaré homology sphere retains a subgroup of index five through the signed presentation. The checker also compares (4) against the exact partitions of the passing matchings in a loop batch.
