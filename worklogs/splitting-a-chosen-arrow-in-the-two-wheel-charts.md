# Splitting a chosen arrow in the two wheel charts

Write $F=AB, G=CB, K=AC^{-1}=FG^{-1}$, with permutations acting rightmost first. For a permutation $p$, let $W(p)$ impose one cyclic product of the site generators along each orbit of $p$. On the prefix sector of the [eight-word mother quotient](eight-wheel-words-for-the-mother-group-sphere-count.md), the group to kill has relators $W(B), W(F), W(G)$. There are two named permutation maps on the same sites, with rotations given by $A,C^{-1}$ and $F,G^{-1}$. Their dual vertices are the same cycles of $K$. One operation routes a chosen edge through a dual vertex in either map at the cost of one site. A second operation can put a chosen passage from each map at one newly created common vertex.

## A group-preserving choice of donor

Extend all permutations to fix a fresh site $w$. Pick an anchor $y$, let $h=B^{-1}y$, and take any donor $i$ on the $F$-cycle of $h$. Put

$$
 A'=A(y\ w),\qquad C'=C,\qquad B'=B(i\ w).
$$

The new presentation is isomorphic to the old one. In numerical coordinates one may insert $w$ immediately after $y$ in the numerical cycle. This keeps both coefficients noncrossing whenever they were noncrossing before the change. If the clock and insertion slot are kept, the final donor can be read as $B'^{-1}w$.

For the proof, use $u_i=z_i z_w$ and $u_j=z_j$ for the other old generators. The $B'$ and $G'$ cycle relations become precisely the old ones on the $u$'s. If $h=i$, $F'$ keeps the old cycles and fixes $w$. Its singleton removes $z_w$. Otherwise write the affected old $F$-cycle as $(i,P,h,Q)$ with ordered lists $P,Q$. Since $F'=F(h\ w)(i\ w)$, its children are $(i,Q)$ and $(h,w,P)$. Write $U_P,U_Q$ for the products along the lists. The first equation gives $z_w=U_Q u_i$, and the second becomes $u_h U_Q u_i U_P=1$, a cyclic reading of the old equation. The calculation works with either list empty. Interchanging $A,C$ gives the corresponding operation on a $G$-cycle.

There is another way to exchange the roles of the two maps. When both maps are connected and planar, rebase the four matchings $1,A^{-1},C^{-1},B$ at their fourth matching by multiplying all four on the left by $B^{-1}$. In the new order they are $1,F^{-1},G^{-1},B^{-1}$. Thus the parameters become $(F,G,B^{-1})$, and their moving pair is $(A,C)$. This is an isomorphism of the four-matching tables with two colour names exchanged. Either connected planar anchor can be collapsed in computing the same based return group. A connected planar anchor has a common numerical prefix clock by the [full-clock construction](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions).

## The two directed edges at a common slot

For either map write $P,Q$ for its two positive permutations, so $K=PQ^{-1}$. The directed dual edge named $j$ goes from the $K$-cycle of $j$ to that of $Qj$, also the cycle of $Pj$. To see the rotation at a dual vertex, start at the outgoing edge $j$, then take the incoming edge $Q^{-1}j$, and then the outgoing edge $Kj=P Q^{-1}j$. Thus an incoming edge $i$ and outgoing edge $w$ are adjacent whenever $Qi=w$ or $Pi=w$.

In the donor operation the new $K$-rotation inserts $w$ after the slot $Cy=Gh$. In the anchor map the edge $w$ is a loop there and all old directed edges keep their endpoints. In the moving map $G'$ inserts $w$ after $i$. The old edge $i$ is replaced by the directed path $i,w$ through the chosen vertex, with all other endpoints preserved. Its two germs at the intermediate vertex are consecutive, since $G'i=w$. The version with $A,C$ interchanged uses $F'i=w$ at the other incident corner.

Consequently, starting with one map and applying only such donor operations in that map, the continuations of every original edge give noncrossing partial pairings at each resulting dual vertex. Inductively, each step inserts two neighboring germs as one matched pair and assigns the old terminal germ of $i$ to the outgoing segment's far end. This preserves all previous cyclic orders of germs after forgetting the new pair. In particular the local smoothing choices of that one map cost only exponentially many possibilities in its final number of sites, even with unbounded valence. This argument concerns the smoothing records. Registering distinct dual vertices between two independently changing maps is a separate part of the count.

## Extracting a common new vertex

There is a second group-preserving extension. With a fresh $d$, put

$$
 B'd=d,\quad B'|_{\rm old}=B,\quad A'=A(y\ d),\quad C'=C(z\ d).
$$

The $B'$-singleton gives $z_d=1$. The $F'$- and $G'$-cycles merely insert that letter after $B^{-1}y$ and $B^{-1}z$ respectively. In connected maps this gains one in the cycle rank of the bipartite incidence graph of $F,G$, since its numbers of vertices and components stay fixed. If $s_y=Cy,s_z=Cz$ are distinct slots on the same $K$-cycle, that dual vertex splits in both maps. The two new cycles consist of

$$
 (K s_y,\ldots,s_z),\qquad (K s_z,\ldots,s_y,d).
$$

Indeed the three changed $K'$-arrows are $s_z\mapsto K s_y, s_y\mapsto d, d\mapsto K s_z$. Both maps stay connected and planar, by their unchanged numbers of rotation vertices, one extra edge and one extra dual vertex. The new directed edge $d$ joins the second new vertex to the first in each map. At the cut slot $s_z$ the old incoming germ moves to the second vertex. All slot pairs strictly inside the extracted interval retain their two germs there.

This gives a conditional three-site operation. First use a donor move in the moving map at a slot of a vertex $O$, then the rebased donor move in the anchor map at an adjoining slot. Require the second donor to be an old edge different from the loop just added to the anchor map. If the two resulting slots are consecutive and followed by a distinct sentinel at $s_z$, take $s_y$ just before the two slots and extract the interval ending at $s_z$, with $s_y\ne s_z$. The new vertex then contains the chosen moving-map passage and the chosen anchor-map passage. The extra sentinel keeps the incoming germ of the latter passage off the cut. The available donors at each step are exactly those guaranteed by the same-cycle tests above. Each operation preserves the full return group.

For a lower bound the choices must retain many independent registrations on iteration. In particular if the common new connector to every extracted vertex remains a spoke from $O$ in both maps, and both maps have simple rim circuits through those vertices, the two rim orders are already determined up to reversal by the common cyclic order of the spokes. This follows by contracting each interval between successive spoke endpoints on the rim of the plane wheel. Routing a connector through a third vertex in just one chart is available through the donor move. An iterated construction with sufficiently many freely recoverable orders under those incidence conditions has yet to be exhibited.
