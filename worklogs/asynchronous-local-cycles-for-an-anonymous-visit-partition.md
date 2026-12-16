# Asynchronous permutation paths for an anonymous visit partition

Fix a cyclic clock on $d$ visits with a marked origin, and a partition of the visits into $g$ nonempty blocks. Write $P(t)=t+1$ cyclically. In each block $i$ choose a full cycle $\rho_i$ of its visits and a path of right transpositions from the identity to $\rho_i$ and back. Both legs are shortest and may use different factorizations. Interleave the block paths arbitrarily. One block can finish its return before another reaches its midpoint. At each stage let $\sigma$ be the product of the current block permutations. Read any selected cycle of $P\sigma$ as a positive word on the anchors $a_t$.

Let $E$ be a spanning tree of the graph on blocks with edge $t$ from the block of $t-1$ to the block of $t$. Suppose the clock word, the singleton words $a_t$ for $t\in E$, and the selected cycle words present the trivial group on all anchors. If the selected words have total length $L$, a marked sphere presentation of at most
\[
                           6d+2g-1+3L
\]
physical columns recovers the partition. The [native compiler](realizing-selected-permutation-cycles-in-the-six-word-action.md) costs ten tetrahedra per column. Its inverse uses fixed finite markings and at most $48B$ numbered readings at cost $B$. This sufficient condition allows a different firing order in each block and a separate time for each block's return. The estimate leaves $L$ to be bounded.

## Recording the partition

Give visit $t$ three fresh names $a_t,q_t,w_t$. Give block $i$ a root $r_i$. The initial permutation $P_0$ has a single clock cycle of the triples in the order $(a_t,q_t,w_t)$ and the singleton roots. Select the entire initial layer. For $t\in E$ take an out-and-back excursion swapping $w_{t-1}$ and $a_t$ in the initial state. The outgoing swap exposes the singleton $a_t$, which we select.

For a block of $b$ visits take the firing order $t_1,\ldots,t_b$ with $\rho_i=(t_1\,\ldots\,t_b)$. At firing $j$ let $p=q_{t_{j-1}}$ if $j>1$, and let $p=r_i$ otherwise. At this moment $p$ is a singleton and the visit triple is still consecutive in the clock. Use the right transpositions
\[
        (w_{t_j},p),\qquad(q_{t_j},p),\qquad(a_{t_j},q_{t_j}).
\]
The first adds $p$ after $w_{t_j}$. The second splits off the bigon $(w_{t_j},p)$, and the third splits off the singleton $q_{t_j}$. Select both short words. The remaining clock keeps $a_{t_j}$ and the other unfired packets. After all firings its word is the anchor circle $P$. The singleton rows pin every $q_t,r_i$, and the bigons then pin every $w_t$. The original clock now imposes exactly $W(P)$. The preliminary excursions impose the tree pins.

Mark the original clock, its origin and three site roles, and the firing bigons. The clock identifies $q_t,w_t$ at every visit. The marked bigon containing $w_t$ identifies its predecessor $q_s$, or a root on a first firing. Taking the components recovers the unordered blocks even when the block firing orders differ from the clock order.

## Lifting the two paths

Let $F$ be the state after registration and $K=P_0^{-1}F$. In one block use subscripts $1,\ldots,b$ for its firing order and $r$ for its root. The final bigons and anchor clock give the following cycle of $K$ on this block:
\[
       (r,q_1,\ldots,q_b,a_b,w_b,a_{b-1},w_{b-1},\ldots,a_1,w_1).
\]
Its first return on the anchors is $\rho_i^{-1}$. Apply the chosen first path on these anchors. The first return of the physical state on all anchors changes by the same right transpositions. At the block midpoint the new relative permutation has the pairs $(a_j,w_{j+1})$ for $j<b$ and the remaining cycle $(a_b,w_1,r,q_1,\ldots,q_b)$. This explicit endpoint and the path length $b-1$ prove that the leg was geodesic toward the initial state.

Make the $b$ swaps $(a_j,w_{j+1})$, using $w_{b+1}=w_1$. For $j<b$ they erase the indicated pairs, and the last fixes $w_1$ and leaves $(a_b,r,q_1,\ldots,q_b)$. Each adds an internal two-letter detour to a route without changing the projected permutation. The route from $a_j$ now visits $z_j$, where $z_j=q_j$ for $j<b$ and $z_b=r$. It then visits $w_{j+1}$ before its next anchor. The unused $q_b$ is a singleton.

The relative permutation has first return $\rho_i$ on the $z$'s. Apply the transpositions of the second path to the $z$'s in place of the anchors. Swapping $z_j,z_k$ exchanges the destinations of the routes from $a_j,a_k$. Their first internal names stay $z_j,z_k$, and each still has exactly one $w$ after its $z$. The product of this leg on the $z$'s is $\rho_i^{-1}$. Multiplying a cycle by the inverse of its first return on $b$ selected sites splits it into $b$ cycles: each selected site follows its predecessor's former outgoing segment back to itself. Hence the $b-1$ steps are geodesic and leave a relative permutation of length two. After all projected selections finish, erase the residual permutation in two swaps per block. The formulas include $b=1$, when both local paths are empty.

All right swaps in distinct blocks have disjoint supports. Insert each midpoint transition just before its own return and leave a finished block in its lifted endpoint state until all selections finish. Every cycle that visits anchors has at most two internal letters per anchor, including when different blocks are on different legs. Thus a selected length-$s$ cycle lifts to a word of length at most $3s$, which reduces to the prescribed word after applying the singleton and bigon relations.

The three firing swaps at each visit attach its three fresh names to the preceding $p$. Within a block their supports form a tree. The preliminary excursions join the block trees. The switches act transitively and their total length is
\[
   2(g-1)+3d+\sum_i\big((b_i-1)+b_i+(b_i-1)+2\big)=2(3d+g-1).
\]
This meets the native hypothesis on $3d+g$ names. The initial layer costs $3d+g$, the preliminary pins $g-1$, the firing rows $3d$ and the lifted selections at most $3L$.

For $d\geq 2$, if every block reaches its midpoint simultaneously, the $d$ anchors alone suffice. Take initial tree excursions with swaps $(t-1,t)$ at the clock and then the prescribed paths. These use $2(d-1)$ switches and have connected supports. Protect the initial and midpoint layers for $2d$ letters. Their quotient is $\prod_i\rho_i$, whose orbits give the partition. The pins and selected cycles add $g-1+L$ letters. The three-site registration keeps this readout when no stage contains all block cycles simultaneously.

The [permutation checker](verify_asynchronous_local_cycles.py) tests all pairs of visit and block counts through 24 visits, with seeded shuffled block memberships, firing orders, geodesics and interleavings. It compares every physical anchor route to the independent projected permutation, bounds its length by three, checks all tree pins and predecessor links, and checks closure and the total number of transpositions.
