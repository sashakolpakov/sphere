# Disjoint permutation supports in the three-residue coset action

Consider the [pure-triple register](recoverable-mergers-and-the-pure-triple-sphere-fraction.md) with $p$ a product of $\ell$ triples on $3\ell$ cosets, $t$ the prescribed full cycle and $q=tp$. Passing means that the first returns of $p,q,[p,q]$ normally generate the point stabilizer. Every passing input has the three residue classes, permuted by $p$ and preserved by $q$. Use $p$ to identify the layers. Let $P_0,P_1,P_2$ be the three permutations induced by $q$ on the common $\ell$ triple names.

Suppose that at every triple $i$ at least two of $P_0i,P_1i,P_2i$ agree. The whole sector has at most $C^\ell$ passing **numerical** records for a universal constant $C$. The test below decides the full filled group in this sector by permutation orbits and cycle counts. Vanishing first homology over any one field already suffices for triviality. The calculation of the test also applies before imposing the full $t$ condition, assuming transitivity.

## Three coloured sets of cycles

The repeated image defines a permutation $\sigma$. Indeed if two distinct origins had the same repeated image, their two sets of at least two colours would meet, contradicting bijectivity in the common colour. Put $\kappa_j=P_j\sigma^{-1}$. Their supports are pairwise disjoint. Write $\kappa=\kappa_0\kappa_1\kappa_2$ and colour its nontrivial cycles by the unique moving colour. Assign each fixed site of $\kappa$ any one colour. The four matchings $1,P_0,P_1,P_2$, after relabelling their common source shore by $\sigma$, are $\sigma^{-1},\kappa_0,\kappa_1,\kappa_2$.

Form the bipartite incidence graph $J$ with black vertices the $\sigma$ cycles, white vertices the $\kappa$ cycles, and one edge per site. Colour an edge by its white endpoint. For each colour $j$, keep its edges and their endpoints to form $J_j$. On the black endpoints rotate these sites in their induced cyclic $\sigma$ order, and at the white endpoints use $\kappa$. For each connected component of $J_j$ test the planar equality $v-e+f=2$, where $f$ is the number of cycles of the product of its two rotations on its edges.

Build a graph $D$ with one vertex per black vertex of $J$ and one per connected component of a $J_j$. Each black vertex joins the component containing it in each of its active colours, once per colour. It has degree at most three. The tests are:

1. Every chosen component rotation satisfies the planar equality.
2. $D$ is a tree.

These two conditions together are necessary and sufficient.

## The word quotient which forces both conditions

In the four-matching presentation, first use the three matchings $\kappa_j$ and their two-colour returns. On a $\kappa$-cycle two colours are the identity and the third rotates. Contract one identity edge at each site. The two-edge returns kill the other identity edges, leaving just the ordinary cycle with its full boundary word imposed. Thus this old component has trivial path group. Contract it to a vertex. The remaining edges $e_i$ are directed from the $\kappa$-cycle of $i$ to that of $\sigma i$, following the fourth matching backwards. For colour $j$ the other end takes the turn to $\kappa_j\sigma i$, so its words are the successive $e_i$ around the cycles of $\kappa_j\sigma$. These are all the remaining native returns. The graph is connected by transitivity.

Temporarily impose the extra words $W_C=\prod_{i\in C}e_i$ in forward order for every $\sigma$-cycle $C$. Each such cycle of edges can now be replaced by a star. On the resulting graph $J$, direct $d_i$ from the white endpoint of edge $i$ to its black endpoint and write
$$
                        e_i=d_i d_{\sigma i}^{-1}.
$$
This is an exact path-group change: the cyclic consistency condition for integrating the $e_i$ around each star is precisely $W_C=1$, and the arbitrary common path at its black vertex is a vertex gauge. On a colour-$j$ return, if $\sigma i$ is off that colour, the middle pair $d_{\sigma i}^{-1}d_{\kappa_j\sigma i}$ cancels. A cycle missing that colour becomes empty. Otherwise the remaining walk turns by the induced first return of $\sigma$ to the retained sites at black and by $\kappa$ at white. The resulting words are exactly the facial returns of $J_j$.

The quotient is therefore obtained by imposing the face words in each $J_j$, joining the named black vertices belonging to different colours. Vertex identifications across the component groups contribute one free generator for every edge of $D$ outside its spanning tree, by contracting trees in the pages and then in $D$. Within a connected rotation, the oriented face boundaries have rank $f-1$ over every field: a dependence gives equal face coefficients across every edge, hence a constant on the connected dual. The component contributes first-homology dimension $e-v-f+2$, nonnegative and zero exactly at the planar equality. All these dimensions and the cycle rank of $D$ add, proving necessity even for zero first homology over a single field.

## Recovering the extra words from native returns

Keep one loop $h_C$ at each black vertex instead of imposing $W_C$. Choose a site $u_C$ of that cycle and use the subdivision into spokes with
$$
              e_i=d_i h_C^{[i=u_C]} d_{\sigma i}^{-1}.
$$
This replaces the cycle by a star with one loop. It preserves the path group: the paths along the first $|C|-1$ old cycle edges identify successive spokes, and the remaining old edge gives $h_C$ up to its access path. The loop represents $W_C$ at the black vertex. The preceding cancellations still telescope through skipped sites. In each active colour, exactly one corner in the component containing $C$ now carries a single $h_C$. If the colour is missing at $C$, its whole $\kappa_j\sigma$ row there is simply $W_C$ and kills $h_C$.

Consider the black vertices whose loops are still unknown. Each has all three colours. In the forest consisting of these vertices and their incident component vertices, every remaining black vertex has degree three. If the forest is nonempty it has a component vertex with just one unknown black neighbour $C$. In that page all the facial words hold without decoration except at one corner of one face, which contains $h_C$. At the planar equality, all the other face words already imply the undecorated word of that last face. For a direct check contract a primal spanning tree, after which the remaining edges form a dual spanning tree. Peel dual leaves towards the omitted face, killing every remaining edge. Comparing the decorated and ordinary word of the last face now kills $h_C$ as well. Induction gives every $W_C$. The native group equals the temporary quotient, which is trivial by the same face elimination and the tree $D$. This proves sufficiency.

## Counting the registrations

Up to simultaneous relabelling, encode the tree $D$ with its rooted plane reading. At each component vertex record its rooted planar rotation. The sum of their edge counts is $\ell$. The plane trees, maps and their bounded site marks have at most $C^\ell$ readings, by recording a plane spanning tree and the noncrossing pairing of the other darts. To register the adjacent black vertices of a page, mark the parent attachment in that page and order the children by a rooted traversal of their attachment vertices. At a black vertex there is at most one incident page of each of the three colours. Interleave its at most three given cyclic site lists to recover the complete order of $\sigma$. Choices of their cyclic starting points cost a product of lengths bounded by $2^{O(\ell)}$, and the sequence of colours costs at most $3^\ell$. This recovers $\kappa_j,\sigma$ and the three $P_j$.

In the original full-clock inventory, the common triple names only affect simultaneous conjugacy. A root coset specifies the numerical names by the $t$ walk, giving at most $3\ell$ readings. The result counts arbitrary permutations of the triple names subject to the repeated-image condition, including arbitrary permutations of whole fixed-multiplicity packets.

## Allowing exceptional triples anywhere in the register

If at most $k$ names $i$ have all three $P_j i$ distinct, the entire passing numerical inventory is at most
$$
                          C^\ell(k+1)^{8k/29}.
$$
In particular $k=O(\ell/\log(2\ell))$ gives an exponential bound.

On the good sheets the repeated arrows have distinct black ends and distinct white ends by the majority injection. Select one witnessing pair of colours on every such arrow. Process the three possible colour pairs in a fixed order, changing reference to one of the pair and deleting all the selected fixed sites of that type in one batch. The [partial fixed-sheet deletion theorem](deleting-fixed-sheets-in-the-universal-six-return-count.md#a-matching-test-using-all-four-colours) gives sphere components after each batch, and an exponential inverse in the old size across all components. A selected arrow for a later batch still has both ends present, so its two equal transports remain intact through the earlier splices. After the three batches the component sizes $k_i$ sum to at most $k$. Ordered lists of sizes, roots and the three stage records cost $C^\ell$. The [four-colour bound](../coloured-jacket-sweep.md) on each surviving component contributes at most $C^{k_i}(k_i+1)^{8k_i/29}$. Multiplying and rooting the original full clock proves the estimate. The same three batches work for any chosen disjoint set of repeated edges from those three colours without a prescribed list of exceptional sheets.

[Independent check against the original three families of coset returns](verify_disjoint_pure_triple_pages.py)
