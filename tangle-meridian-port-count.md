# Counting arbitrary tangle actions from the three traversals of a generator

For the marked two-string tangle with free exterior basis \(a,t\) and meridians \(t,\ R=at^{-1}ata^{-1}t\), let \(Y\) be the completed source of a connected degree-\(d\) branched cover. For every field \(F\) and integer \(b\ge0\),
$$
\#\{H\le F(a,t):[F(a,t):H]=d,\ b_1(Y;F)\le b\}
       \le C^d(d+1)^{(12d+25b)/37}.                              \tag{1}
$$
In particular the number of actual subgroups giving a ball is at most \(C^d(d+1)^{12d/37}\). For a finite field of order \(q\ge(d+1)^{25/37}\), the sum over all actual degree-\(d\) subgroups of \(1/|\operatorname{Hom}(\pi_1 Y,(F,+))|\) satisfies the same bound. The constant is independent of the degree and field. The proof uses the actual meridian words and a necessary homology condition. Degree is that of the tangle cover. No full-cycle condition on \(a\) is needed.

## Contracting the primitive meridian disks

For a transitive permutation pair on \(d\) sheets, the covering graph of the rose has one directed \(t\)-edge and one directed \(a\)-edge out of each sheet. Attach the actual return disks for \(t\) and contract their disjoint disks. The connected graph \(J\) now has \(j=c(t)\) vertices, one for each \(t\)-cycle, and \(d\) directed edges, one from the vertex of sheet \(z\) to the vertex of \(az\). Its cycle rank is \(h=d+1-j\). Attaching the remaining return disks along the \(R\)-cycles gives a complex homotopy equivalent to the branched-source two-handle spine. The circulations of the oriented \(R\)-returns in \(H_1(J;F)\) therefore span a subspace of rank \(h-b_1(Y;F)\). This contraction uses no Euler or boundary-sphere assumption. [Marked tangle and meridians](nontrivial-free-tangle-ball-covers.md#geometric-source-and-the-peripheral-subgroup)

At each sheet \(z\) on its cyclically ordered vertex make a tail port \(O_z\) and a head port \(I_z\). The unknown pairing is precisely \(O_z\leftrightarrow I_{az}\). Label the three chronological occurrences of \(a^{\pm1}\) in \(R\) by \(N=a^{-1}\), \(P=a\), \(Q=a\), reading the word from right to left. Each port has one end of each type. All turns between consecutive occurrences are known within the \(t\)-cycle:

| Arrival | Next departure |
| --- | --- |
| \(N\) at \(O_z\) | \(P\) at \(O_{tz}\) |
| \(P\) at \(I_z\) | \(Q\) at \(O_{t^{-1}z}\) |
| \(Q\) at \(I_z\) | \(N\) at \(I_{tz}\) |

Gluing equal types at a true port pair completes the oriented \(R\)-circuits, including all repeated or opposite traversals. Across the entire set of circuits, a given directed \(a\)-edge occurs positively twice and negatively once. Its signed coordinate on any individual circuit lies in \(\{-1,0,1,2\}\). Thus zero in odd characteristic means integer zero. Each coordinate row has at most three nonzero entries over every field.

## Encoding the spanning tree and the remaining mates

Choose a spanning tree of \(J\). The coordinates on its \(h\) cotree edges are coordinates on the whole graph cycle space, even with loops or parallel edges. The matrix of cotree coordinates, one column per return, has a nonsingular square minor of order at least \((h-b)_+\). The [row-three selection theorem](three-entry-tree-pivots.md) gives an invertible block triangular submatrix retaining \(p\ge (13/25)(h-b)_+\) cotree rows. Each diagonal block has size at most \(1024\). The individual columns may have unbounded length. Write \(\alpha=13/25\) and \(\kappa=1-\alpha\).

The cyclic vertex decorations and tree mates cost \(C^d\), although the vertex degrees of \(J\) need not be bounded. Choose an origin on each \(t\)-cycle and order its head and tail ports by their positions from this origin, with a fixed tie order. Use a rooted plane tree whose children are listed in this port order. Give the positive cycle lengths in depth-first vertex order, summing to \(d\). Mark the set of tree ports and specify at each nonroot vertex its parent port. These choices cost exponentially in \(d\), by weak compositions, subsets of \(2d\) positions and a product of parent-port choices bounded by \(\prod_v2|v|\le2^{2d}\). The children and their mates are now fixed by tree order. The local turn tables follow from the cyclic coordinates. The original sheet is marked among the \(d\) sheets at the end, so these codes count actual subgroups without an ordering of isomorphic vertex types.

Mark the ports of the \(p\) reserved cotree pairs. Encode all other cotree mates freely in at most \((d+1)^{h-p}\) choices, using the \(h-p\) unused tails in their determined order. Every installed pair joins like strand types. The remaining \(2p\) ports have known positions and unknown mates.

## Recovering the reserved mates

Use the [signed port-pairing decoder](signed-port-count.md#encoding-port-pairings), with the following details for this marking. In characteristic zero or odd characteristic, at each open port pair as many opposite-directed ends of the same final circuit as possible. The unmatched ends of that circuit all have the same direction, in the number given by the absolute integral coordinate. Since odd-characteristic zero entries here are integer zeros, a zero entry leaves no ends. In characteristic two, pair ends from the same circuit regardless of sign until zero or one remains. The partial matchings of the three local ends are recorded with constantly many bits per port. The circuit names are only used by the encoder and need no record.

Combining the known turns with true gluings at installed ports and temporary pairings at open ports leaves closed cycles and paths whose endpoints are the exposed ends. Every such path is contained in one final circuit in the sense that all its strands have that circuit's name. Make a graph on open ports joined by those paths. Its maximum degree is three independently of the original vertex degrees. In the signed case the paths are directed. In characteristic two use unoriented paths.

Consider a last surviving block of \(r\) rows in a lower triangular witness. On its designated columns all exposed ends lie on the \(2r\) true ports of the block. Indeed all entries on other surviving rows are zero and their local cancellations exhausted these ends. In the graph on these \(2r\) ports keep only path edges from the designated circuits. In each connected component \(U\), endpoints of each retained circuit balance separately. If \(z_i\) is the difference of the two port membership indicators for row \(i\) in \(U\), balance says \(D^{\mathsf T}z=0\) for the diagonal minor \(D\). This holds with the signs of the directed paths in odd characteristic and characteristic zero, and by endpoint parity in characteristic two. Invertibility forces \(z=0\), so the two ports of each true row belong to the same component. They are at distance at most \(2r-1\le2047\) in the whole current port graph.

Scan a deterministic queue of port pairs at distance at most \(2047\). Encode yes for any such true pair, installing it immediately, and no otherwise. A gluing removes at most three temporary connections at each port and installs three true connections. Changing one connection modifies at most a constant number of path endpoints or their partnerships, even when splitting a cycle. The bounded-degree graph thus acquires at most a constant number of additional candidate pairs within the fixed radius at each update. Initially there are \(O(d)\) candidates. Discard obsolete candidates, re-enqueuing a pair on becoming eligible again. The total number of answers is \(O(d)\).

An early true gluing may delete a row from any block. The remaining rows of its diagonal block are independent on their old columns and have a square nonsingular subminor there. Select the corresponding columns afresh for the existence argument. Dropping other columns preserves the zeros above the block. Thus until reconstruction is complete the last surviving block still forces a true candidate. No block order, selected circuits, or long word origins are needed in this queue code. All actual pairs recover \(a\); the cyclic vertex records already give \(t\).

## The two bounds at a fixed cycle count

At \(j=c(t)\) the proof gives \(C^d(d+1)^{h-\alpha(h-b)_+}\), which is at most \(C^d(d+1)^{\kappa(d+1-j)+\alpha b}\). Independently the [partial-surface code](partial-surface-cover-count.md) gives exponent \(j+b\). Its homology inequality holds over \(F\): the partial group surjects onto the graph free group times the surface homology factors after abelianizing, and the \(j\) actual remaining meridian disks cost at most \(j\) dimensions. The smaller of the two exponents is at most their convex combination with weights \(1/(1+\kappa)\) for the first and \(\kappa/(1+\kappa)\) for the second. This gives \((12(d+1)+25b)/37\). Absorb the additive \(12/37\) in the exponential constant and sum over \(1\le j\le d\) to obtain (1). Over a finite field \(\lvert\operatorname{Hom}(\pi_1Y,(F,+))\rvert=q^{b_1(Y;F)}\). Summing the bounds for the at most \(d+1\) possible Betti numbers proves the reciprocal estimate.

## Other words paired with a primitive meridian

Fix a cyclically reduced word W in a free basis a,t, with L≥1 occurrences of a or its inverse. For each index-d subgroup quotient by the actual primitive cycle returns of W,t. For c(t)=j and first Betti number at most b over any field, the number of actual subgroups is at most
$$ C_W^d(d+1)^{h-(h-b)_+/L},\qquad h=d+1-j. $$
The intervening powers of t in the cyclic word prescribe the turns inside the same cyclic vertices. Each port has L ends with fixed types, directions, and mating bijection. The tree diagram cost stays exponential and each matrix row has at most L nonzero entries. In any nonsingular square matrix of size s with row bound L, choose one row and retain any nonzero column on it as its singleton pivot. Remove all u≤L columns meeting this row. The remaining s−u columns vanish on that row and have full column rank. Choose a nonsingular square minor on other rows and iterate, placing the first pivot before the others. This retains at least s/L singleton pivots. The signed decoder over the rationals gives the bound, since genuine signed zero permits pairing all ends of opposite signs. This rational Betti sublevel contains the sublevel for every other field by the integral universal coefficient theorem. No surface decomposition or manifold realization is needed for this one-sided estimate. If L=0 the second family of disks imposes no extra group relation after the t-returns, so the quotient is the graph group of rank h.

The same port construction applies in higher rank with a fixed list of return words. [Arbitrary-rank primitive return count](primitive-return-subgroup-count.md)
