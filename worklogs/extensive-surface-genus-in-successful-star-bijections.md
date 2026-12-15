# Independent sphere registrations when both surface genera grow linearly

There are fixed pairs of plane trees on an unbounded sequence of prime numbers \(p\) of edges such that both shore pairs generate \(S_p\) and at least \(2^{\Omega(p)}\) **distinct equal-valence vertex bijections** admit spherical completions. For every one of the displayed completions, both closed surfaces in the [four-family presentation](positive-cycle-presentations-on-tree-shore-maps.md#two-closed-surfaces-in-the-presentation) have genus \(\Omega(p)\). Thus two extensively nontrivial surface groups can occur simultaneously in genuinely spherical registrations. The count obtained here is exponential.

## A piece with two choices

Use labels \(0,\dots,5\) on both shores and black-to-white rows \((R,TV,1,T)\), composing right to left. Fix

\[
 R=(0\,1)(2\,3)(4\,5),\qquad V=(1\,2)(3\,4).
\]

The two choices of \(T\), in image-list order, are

\[
 T_0=[2,1,5,4,3,0],\qquad T_1=[2,3,4,1,5,0].
\]

The black tree is a path. In both cases the white pair is \(R,W\) with \(W=TVT^{-1}=(1\,5)(3\,4)\); that graph is also a path. The transport on the \(V\)-star \(\{1,2\}\) sends it to the white vertex \(\{1,5\}\) for \(T_0\) and to the distinct white vertex \(\{3,4\}\) for \(T_1\).

Here are all cyclic relators of the four positive families \(T,TV,TR^{-1},TVR^{-1}\). Each string represents a positive word in the site generators.

| Choice | \(T\) | \(TV\) | \(TR^{-1}\) | \(TVR^{-1}\) |
|---|---|---|---|---|
| \(T_0\) | \(025,1,34\) | \(0215,3,4\) | \(0124,35\) | \(054,123\) |
| \(T_1\) | \(0245,13\) | \(0235,14\) | \(034,12,5\) | \(04,125,3\) |

For the first choice successively eliminate \(1,3,4,5,0,2\) using relators with just one surviving letter. For the second choice use \(5,3,1,4,0,2\). This proves normal generation in both cases. Counting the cycles in the first and fourth columns, or in the second and third, gives five in either case. Each associated one-vertex surface presentation therefore has genus \((6+1-5)/2=1\).

Mark entrance black chamber 0 and exit white chamber 2. In both choices the four mates of the entrance are \(1,2,0,2\) and the four preimages of the exit are \(3,0,2,0\). In particular the 1- and 3-edge at each of these marked chambers has the same other end.

## Joining the pieces

Take a linearly ordered sequence of \(l\) pieces. Join each exit to the next entrance by deleting the white and black chamber respectively and gluing their boundary by the four colours. This is a chamber connected sum of the spherical tetrahedral tables. There are \(q=5l+1\) remaining chambers on either shore. The first entrance and final exit survive. The mates in colours 1 and 3 of the first entrance both end at the final exit, by induction on the joins.

The two shore pairs at this size are fixed for all \(2^l\) sequences, even with chamber labels retained:

* Rows 0 and 2 are independent of every bit. On each shore their two-step cycles are the original transpositions with one length-three cycle per join in place of the two transpositions passing through the removed chambers. The two transpositions used inside an intermediate piece are distinct, one at the entrance and one at the exit. The transposition on black sites \(4,5\) in the first piece survives untouched.
* In rows 1 and 3 the spliced incidence on each side is identical for the two colours, with the same other end for both choices. Thus on each shore the join removes a singleton of its \(V\) or \(W\) and keeps all other cycles as before. In particular the \(V\)-star \(\{1,2\}\) in every piece, its two possible white target stars, and the literal matching of those stars remain present.
* The shore maps are trees. On the black map, remove the entrance edge from the next tree. Each resulting subtree is attached to the accumulated tree by identifying one vertex, its end of the removed edge, with a vertex of the corresponding kind in the accumulated tree. This follows by following the two rows for each colour pair around the excised chamber; their cycles concatenate at the two attachment vertices. On the white map the same operation removes the previous exit edge and attaches the two resulting subtrees to the next tree. Both constructions preserve connectivity and acyclicity.

For any of the six two-colour returns, the join concatenates one cycle from each factor and leaves all others. Thus its cycle count is the sum of the old counts minus one. Applied to each of the two opposite mixed pairs, this gives a total of \(5l-2(l-1)=3l+2\) cycles. In the tree presentation both surface genera are consequently \((q+1-(3l+2))/2=l\).

## Forcing rigidity without changing these genera

Take even \(l\ge2\). A melon of colour 0 or 2 inserts its new site into one \(R\)-cycle on each shore and makes it \(V\)-fixed. Colours 1 and 3 have the opposite roles. In either shore map this attaches a pendant edge. Put three consecutive colour-0 melons at the first black site 4 to turn its two-cycle into a five-cycle. Let \(p\) be the least prime strictly above \(q+3\) and place all remaining \(p-q-3\) melons in one colour-3 chain at the first entrance. The latter chain starts on the same edge to the final exit for every bit sequence. It enlarges a common singleton on each shore, disjoint from the marked two-valent \(V\)-stars. The resulting shore pairs are still fixed. Each melon leaves the two genera unchanged: it adds one site, and in each pair of disjoint mixed colour pairs precisely the return from the pair *omitting* the melon colour gains a cycle.

On either shore the final \(R\) has one five-cycle and otherwise only cycles of lengths one, two and three. Its sign before the melons is even: the diagram has \(3l\) original transpositions; each join replaces two of them by an even three-cycle. The three colour-0 insertions make it odd. Both shore pairs are transitive because their graphs are trees. Their prime degree makes them primitive, and \(R^6\) is a single five-cycle fixing at least three letters. Jordan's theorem and the odd sign give \(S_p\) for both pairs. [Jordan's prime-cycle theorem](https://www.cambridge.org/core/journals/bulletin-of-the-australian-mathematical-society/article/primitive-permutation-groups-containing-a-cycle/BBF3021D8434AD2C0BB0D3D6CE637008)

The two fixed maps now have trivial automorphism groups. In the fixed labelling each of the \(l\) indicated two-valent black vertices is sent to one of two distinct white vertices of its own piece. The \(2^l\) resulting choices are therefore inequivalent before counting any cyclic phases. Forgetting colours and shores costs at most 48. Bertrand's postulate gives \(p<2(q+3)=10l+8\), proving the exponential count and the linear genus bound in \(p\). This construction uses tree shores. At odd \(p\) such a tree has \(\operatorname{sgn}(R)=\operatorname{sgn}(V)\), since its two cycle counts sum to \(p+1\); it is counted as an actual sphere sector of the two-map criterion.

The [matching verifier](verify_extensive_surface_genus.py) traces every registration at lengths two, four and six. It checks equality of both labelled shore maps across all bit strings, the distinct transported stars, the parity and isolated five-cycle, and the two mixed-circuit counts.
