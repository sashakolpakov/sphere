# Counting pairings by distance in successive residual graphs

Fix a rooted cubic map P on 2g spots, with its three ports distinguished at each spot. A completion pairs the spots, chooses the reversing port bijection at each pair, and thereby specifies the usual strand splicings. For an order of its pairs let W_i be the known residual graph immediately before the i-th installation, with all suppressed strands given unit length. Let d_i be the graph distance between the two spots of that pair in W_i; it is infinite when they lie in different components.

**Theorem.** The number of completions admitting some order with sum d_i at most D is at most C^(g+D), for an absolute constant C. The order is not supplied in the encoding; no linear-support witness or homology condition is required. More generally allow at most s pairs of arbitrary distance at arbitrary stages, and charge only the distances of the other pairs. The bound is C^(g+D)(s+1)^s.

Rooted stacked charts cost exponentially many choices at g=N+1. Thus linear total distance, with at most O(g/log(g+1)) uncharged pairs, gives an exponential graph enlargement for the sphere count. This holds for arbitrary vertex counts and generalized face tables. The existence of such orders on every sphere has not been proved.

## Store the original pairs while making only local changes

Use a graph with three distinguished edge types on the original 2g spots:

* the reference edges, forming the original rooted port graph P throughout;
* the active edges, initially another copy of P and later the residual W;
* at most one recorded mate edge per spot, carrying its actual phase.

Also mark whether each spot is active. The degree is at most seven before replacing the finite marks by fixed gadgets. A recorded edge retains the identity of its two original endpoints through the unchanged reference graph. Root and reference-port labels make every reference vertex recoverable: an automorphism fixing the root and preserving the edge-end labels fixes every vertex by following paths. Consequently the final reference graph with its recorded mate edges reconstructs the complete original pairing table.

The following operations are a fixed finite collection of connected bounded-size graph replacements. They may be expressed directly on graphs with distinct edge-end labels and fixed state gadgets. Include every possible internal adjacency pattern on the finitely many involved ports, so loops, parallel edges and repeated outside neighbours cause no exception.

1. If two active spots are adjacent by an active edge, exchange their entire active stars, using a fixed bijection between their three port slots. This transposes those two vertices in the active graph only; the reference edges, previously recorded mates and state marks remain attached to their original vertices. The two spots remain actively adjacent after this transposition. The operation is an involution and has connected bounded-size support.
2. At two actively adjacent, as yet unpaired spots, add their recorded mate edge with the chosen phase. The active graph is unchanged.
3. At the two ends of a recorded mate edge, perform the actual strand splicing and mark both spots inactive. Keep the reference graph and recorded mate edge. The support consists of the two spots and their active neighbours, connected through the recorded edge. Follow the finitely many internal strand connections to reconnect the outside active ports and discard closed strands.

Consider a true pair u,v at distance d. Choose a simple active path from u to v. Exchange u's active star with successive intermediate path vertices, stopping when u is adjacent to v. Each exchange lowers the current u-to-v distance along the transported path by one. After d−1 exchanges, record the edge u,v. Undo the exchanges in reverse order, leaving this newly recorded edge untouched. The active graph and all its original port incidences are now exactly restored. The last operation can therefore perform the correct original splice, using the recorded edge to connect its support. This costs 2d operations. The transient graphs are bookkeeping objects and need not represent manifolds.

Repeating the construction gives at most 2D local replacements and a final graph encoding the entire completion. In particular, erasing the active graph does not erase the data that must be counted.

## Count endpoints instead of chronological derivations

Sleator–Tarjan–Thurston's Theorem 2.3 bounds the graphs reachable by at most L applications of a fixed connected graph grammar from an n-vertex start by (c+1)^(n+rL), where c and r depend only on the grammar. Their model includes distinct edge-end labels, loops and parallel edges. All supports above have bounded size and connected left sides, and finite state marks can be implemented by bounded gadgets. Here n=O(g) and L=O(D), giving the theorem. The bound counts endpoints without specifying a chronological ordering of independent operations. This is the same published tool used for the earlier Pachner-neighbourhood count; the additional construction here retains the original face pairing while routing and undoing its temporary changes. [Sleator–Tarjan–Thurston, §2 and Theorem 2.3](https://www.cs.cmu.edu/afs/cs/user/sleator/www/papers/evolving-structures.pdf#page=5) · [Earlier application](sphere-pachner-encoding.md)

For the s uncharged pairs, choose their endpoints and matching in advance and place their recorded edges in the starting graph. There are at most binom(2g,2s)(2s−1)!!·3^s choices, which is at most C^g(s+1)^s, including the phases. Do not install them prematurely. At their actual stages the recorded edges support operation 3 directly. The charged pairs use the preceding route-and-undo procedure. All degrees and local-rule counts remain bounded, and the extra at most s operations are absorbed in C^g. Thus the exceptions may occur anywhere in the witness order; no persistence of a path under extra deletions is assumed.

## Stop at an inexpensive residual problem

There is a useful prefix version. Suppose some prefix has charged distance sum at most D and at most s uncharged pairs, and leaves a residual chart whose completion has q nonempty returns of raw length at least three. If that residual presentation has zero rational first Betti number, the number of full completions having such a prefix is at most

    C^(g+D) (s+1)^s (q+1)^q.

The grammar first counts partial records, retaining the reference graph, installed mate edges and current active graph. On each such chart the short-component theorem counts the possible suffixes by C^k(q+1)^q, where k≤g pairs remain. Summing over k and permitting q to be an upper bound only changes the exponential factor. Any uninstalled pre-recorded exceptional pairs restrict the suffix and can be ignored for this upper bound. A sphere's residual group is trivial, so every sphere qualifies for the homology condition at every prefix. [Short-component count](short-components-in-partial-pairings.md)

Thus it suffices to cover all spheres by prefixes with D=O(g), s=O(g/log(g+1)) and q log(q+1)=O(g). The full-distance criterion is the special case of an empty suffix. The earlier sequential-support theorem supplies such short paths whenever its certificates exist; the present count requires only paths along one chosen order, with no persistence property. The resistance product bounds a different quantity, sum log(1+R_i), and does not by itself give either distance budget. [Sequential supports](adaptive-peripheral-support-count.md) · [Resistance and adaptive policies](resistance-in-native-mate-counts.md)

Uniform coverage is sufficient but is not necessary for using this count. If at least an exp(−aN) fraction of all size-N spheres has one of the counted certificates with cost at most bN, for fixed a,b, then the total sphere count is exponential. In particular a linear median, or a linear mean, of the minimum certificate cost suffices. This requires a quantitative abundance proof for the sphere class; existence of some inexpensive spheres gives no such conclusion.
