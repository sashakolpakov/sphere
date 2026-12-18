# Four-letter relators on an anchor made of squares

The unrestricted counting problem has a model where the simple anchor graph is a bouquet of squares, all sharing a single vertex. Its fundamental group has a basis of literal four-edge circuits. Each resulting relation compares one difference of names on one bank with one difference on the other.

Start with a connected planar anchor B on n sites and permutations u,v, with rotations u,v⁻¹ on its shores. Let η be a fixed-point-free involution of the sites, and assume (u,η),(v,η) are planar in their respective components. Write A(i), X(i) for the u-cycle and v-cycle of i. Let K_A have the u-cycles for vertices and an edge A(i)–A(j) for every η-pair i,j. Define K_X on the other shore in the same way. The successful inputs with connected K_A already retain the unrestricted counting question: apply the [connected-residue normalization](protected-contraction-to-expanding-bounded-crystallizations.md) and then the [two-packet transfer](transversal-matching-partitions-on-two-schreier-packets.md). The latter identifies the new (u,η)-orbits with the original side-map orbits. In particular both side orbits are connected for the inputs produced from crystallizations.

On the 2n sites rᵢ,sᵢ set

    b′(rᵢ)=sᵢ,        b′(sᵢ)=rᵢ,
    a′(rᵢ)=r_{R(i)},  a′(sᵢ)=s_{η(i)},
    w′(rᵢ)=r_{u(i)},  w′(sᵢ)=s_{v⁻¹(i)}.

Here R is one full cycle on which η and u⁻¹ are both noncrossing in their prescribed cycle orders. For existence on a component start with p=η. While p has multiple cycles, some cycle of p⁻¹u⁻¹ meets two of them by transitivity. Right-multiply p by the transposition of two such sites. This joins two p-cycles and splits one p⁻¹u⁻¹-cycle, preserving transitivity with u⁻¹. The initial Euler equality for (η,u⁻¹) in the opposite-rotation convention says |η|+|η⁻¹u⁻¹|+|u|=2(n−1) for a connected component of n sites, where |g|=n−c(g). The final full cycle has η on a geodesic from the identity to it by construction, and u⁻¹ on such a geodesic by the Euler equality. This gives the two noncrossing orders. If necessary concatenate the separate component circles at chosen gaps.

The new source graph from a′- to b′-cycles is a subdivided multistar. It has one full vertex, one private vertex for each η-pair, and two paths of length two from the full vertex to each private vertex. These are squares with no common edge. They are planar in the prescribed anchor rotations because the two darts of each square form the noncrossing pairing η along R. On the root part, (a′,w′) is planar by the noncrossing u⁻¹ test. Its private part is the plane map of η and v⁻¹, obtained from (η,v) by reversal since η is involutive. The other marginal (b′,w′) is the bipartite plane map B: contract the degree-two b′ nodes connecting the u-dart rᵢ to the v⁻¹-dart sᵢ. This verifies both side conditions.

## The two group presentations

For the original paired registration, name a spoke p_A for each u-vertex and q_X for each v-vertex in the mapping cone. The spoke goes from its cone point to the corresponding target vertex. Gauge one of each kind to 1 in every K_A and K_X component, respectively. This is a spanning tree of the cone's spoke skeleton on the target vertices and the apex. The i-th cone triangle expresses the oriented target edge z of its η-pair as p_A(i)⁻¹ q_X(i). Eliminating z for each pair gives exactly

    p_A(i)⁻¹ q_X(i) = p_A(j)⁻¹ q_X(j)      for η(i)=j.

In the new target there is one right vertex since B was connected. There is one left vertex for the full root and one further left vertex per component of K_X. The edges on the root side have names A, one per u-cycle. On the other side the names are X, one per v-cycle. Gauge one A and one X per K_X-component to 1. The old source basis now consists of the squares. The square for i,j reads

    A(i) X(i)⁻¹ X(j) A(j)⁻¹ = 1,
    equivalently A(i)⁻¹ A(j) = X(i)⁻¹ X(j).

Substituting A=p_A⁻¹, X=q_X⁻¹ gives precisely the original pair equality. When K_A is connected the gauges match too. For a disconnected K_A, the new group has an extra free factor of rank c₀(K_A)−1. Indeed its relations use only A(i)⁻¹ A(j) within a single component, so one may extract one independent common left multiplier from every component missing a gauge. In particular an input with connected K_A retains its entire stabilizer quotient, including for nonspheres.

For n>2 the full a′-cycle is the unique long one. Its sites recover the root bank. Transport a′ on the other bank back across b′ to read η. The two restrictions of w′ read u and v⁻¹. Thus the coloured output recovers the old coloured chart up to relabelling. Its unmarked table uses 4n tetrahedra and has at most 48 colour/shore readings. The auxiliary cyclic choice R, which can depend on the input, introduces no additional inverse ambiguity. When a single fixed squared anchor at each size is wanted, its unlabelled possibilities are bounded by the Catalan inventory of η on the numerical root circle. Hence a uniform exponential bound for these square-only difference presentations would imply one for the unrestricted sphere count. Conversely superexponentially many passing registrations on such anchors would give the unmarked sphere lower bound.

## Which square substitutions can give a large count

A square with coincident A labels immediately equates its two X labels. After these identifications another square with now-equal X labels can equate its A labels, and either operation can be repeated. In the paired graph B these are precisely ordinary folds of the two η-mate edges at a common endpoint in the partially folded graph. If such substitutions complete all the folds, the [simultaneous closing-order inventory](an-exponential-bound-for-all-neutral-schreier-switch-orders.md#several-arbitrary-fixed-rotations) bounds the number of η by Cⁿ for each fixed B, since both marginal graphs are planar. The number of B up to site names is also exponential. Even a chain of unbounded depth made exclusively of these substitutions therefore has exponential pre-transfer inventory. The positive target in the square equations is proper normal generation, in which the conclusion uses a consequence of multiple square words.

The [native verifier](verify_square_bouquet_transfer.py) constructs the long root order and reads back η,u,v from the output rows. It compares a spherical proper immersion, a nontrivial cyclic residual group, and an example where two root components supply the predicted extra free generator.
