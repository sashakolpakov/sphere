# Two presentations for a cycle of plane permutation pairs

Fix $L\ge3$ permutations $P_i$ on $m$ sites indexed cyclically.
Use rightmost-first composition and traversal-order products of
labels. Assume every consecutive pair $P_i,P_{i+1}$ is transitive
and plane, meaning
$$
              c(P_i)+c(P_{i+1})+c(P_{i+1}P_i^{-1})=m+2 .
$$
Write $c=\sum_i c(P_i)$, $D_i=P_{i+1}P_i^{-1}$, and let $r$
count the orbits of all $D_i$ together. Consider two groups.

* For $G$, draw a cycle of $L$ stations with an arrow from station
  $i-1$ to station $i$ per cycle of $P_i$. At site $x$ the label
  $a_i(x)$ is the letter of its cycle of $P_i$. Pin a spanning
  tree and impose $\prod_i a_i(x)=1$ at every site.
* For $Z$, take one letter $z_x$ per site, and impose its positive
  cycle words for every $P_i$. These are the words of the
  [cyclic-layer comparison](cyclic-layers-of-positive-returns-in-the-cubic-power-comparison.md).

Then $g=c-m-L+r$ is nonnegative. If $g=0$ there is an isomorphism
$$
                         Z\cong G*F_{r-1}.                        \tag{1}
$$
If $G$ has zero binary abelianization, then $g=0$ automatically.
In particular at $c=m+L-1$ the full triviality tests are equivalent.
For $G=1$ the difference permutations may have several orbits.
The entire extra free factor in (1) is then harmless for counting.

Indeed if $B_{m,L}$ counts tuples up to simultaneous conjugacy
with $G=1$, then
$$
 B_{m,L}\le96L\,S_{4Lm},\qquad
 B_{m,L}\le96L\,S_{2Lm}\quad\text{for even }L.                    \tag{2}
$$
Both bounds hold without first checking $Z$. At four stations this
gives a direct test on the products of four letters at the sites.

## The action in the mother

Use the [walk construction in the free mother](a-single-walk-group-in-the-three-layer-action.md).
The walk at $x$ uses each successive station edge $a_i(x)$.
At the tail of each edge rotate occurrences by the corresponding
cycle of $P_i$, reversing at the head. The local graph of turns
at station $i$ therefore has the rotations $P_i^{-1},P_{i+1}$ on
the same site set. The hypotheses give exactly connectivity and
the plane count. The group is $G$. For even $L$ the graph is
bipartite, so reversing the entire rotations at alternate stations
gives the same-order convention at both ends used in that case.
In that convention the action has $Lm$ sites in $F(t,p,q)$, with
$t$ the edge rotations and the two involutions $p,q$ matching
occurrences through turns at the two station classes. The six
return words are $t,p,q,pt,qt,qp^{-1}$.

The transfer loses at most 48 choices before naming the stations.
The underlying simple cycle needs at most $2L$ choices of direction
and origin. In the even case undo the reversal on the specified
class. Now the walks are the sites, and the orders at the tails
recover all the permutations. This proves (2).

## A second Euler calculation

On the sites put arrows $y\to D_i y$ of type $i$. Use the
monochromatic cycle words and the $m$ words following types
$0,1,\ldots,L-1$ from each site. These latter words close up by
telescoping. On each joint orbit the graph on words with one link
per arrow between its two words is connected. Indeed, along a
monochromatic cycle of type $i$, the second words indexed by
successive starting sites $P_i x$ at that stage communicate.
The adjacency on the $x$ indices is by $P_i^{-1}P_{i+1}$.
These permutations generate the transported orbit partition,
since the successive partial products $P_0^{-1}P_i$ generate
their group and are conjugate by $P_0$ to $P_iP_0^{-1}$.

On each orbit remove the links of a spanning tree of the original
site graph. The word graph remains connected. Otherwise a cut
supported on the tree would be even at each site by summing the
corresponding words modulo two. It follows by the two tree counts
that
$$
             \sum_i (m-c(D_i)) \ge 2m-2r .
$$
Equality gives a tree of words on each orbit after the removal.
Thus labels with product one on every word are then differences of
potentials separately on each orbit, by eliminating at tree leaves.
This argument allows loops. The plane pair hypotheses give
$m-c(D_i)=c(P_i)+c(P_{i+1})-2$, so the excess is $2g$.

Let $b(G),b(Z)$ be the binary abelianization dimensions. The
cycle-versus-site matrix with entries in $\{0,1\}$ has the same
rank $s$ in both orientations. Before pinning, the station system
has $L-1$ free changes at vertices, so
$$
        b(G)=c-L+1-s,\qquad b(Z)=m-s .
$$
There are at least $r-1$ independent binary solutions of the positive
words. Take $t$ constant on each $D$ orbit and put
$z_x=t_x+t_{P_i x}$, independent of $i$. Only constant $t$ give
zero by transitivity. Thus
$$
                  b(G)=g+b(Z)-(r-1)\ge g .
$$
This proves the automatic equality assertion.

## Explicit two-way reduction when $g=0$

Work over any group. Choose one site $o$, and pin all the station
edges through $o$. One is redundant by that site's word.
From labels solving the positive words form potentials $f_i(x)$
satisfying
$$
         f_i(o)=1,\qquad
         z_x=f_i(x)^{-1} f_i(P_i x)= f_i(x)^{-1}f_i(P_{i+1}x).
$$
Indeed in the graph of the two permutations label **both** outgoing
arrows at $x$ by $z_x$. The pure products are one, and the mixed
return on $P_i x\to x\to P_{i+1}x$ is one at each step. The
[plane-pair calculation](a-single-walk-group-in-the-three-layer-action.md#elimination-on-two-rotation-pairs)
gives the unique normalized potentials. Then
$a_i(x)=f_{i-1}(x) f_i(x)^{-1}$ is constant on $P_i$ cycles and
the required station products telescope.

Conversely start with pinned $a_i(x)$. At each site solve
$a_i(x)=u_{i-1}(x)u_i(x)^{-1}$ with $u_{L-1}(x)=1$.
The station words ensure consistency. On the difference graph
give the arrow from $P_i x$ to $P_{i+1}x$ label
$$
                   u_i(P_i x)^{-1}u_i(P_{i+1} x).
$$
Monochromatic products telescope. The other products are cyclic
readings of the station products, since
$a_{i+1}(P_{i+1}x)=a_{i+1}(x)$. By the second Euler calculation
the labels are $t_{P_i x}t_{P_{i+1}x}^{-1}$. Choose $t_o=1$,
leaving one freely chosen value on each other orbit.

Now $f_i(x)=u_i(x)t_x$ satisfies the required equality at the two
successors, and $f_{i-1}(x)f_i(x)^{-1}=a_i(x)$. Therefore the
two formulas for $z_x$ agree across all pairs, and give all the
cycle words by telescoping. The operations are inverse, with the
free values recovered from $f_{L-1}$. They use group products and
inversions only, giving (1) for the presented groups themselves.

The [checker](verify_plane_pair_cycle.py) tests the dimension formulas
and the two-way calculation, including noncommuting labels and
disconnected difference actions.
