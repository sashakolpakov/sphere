# Arbitrary interleavings of two trees in the commutator mother

All permutations here are functions, composed rightmost first. Let $S$ be
a permutation of $n$ sites with $k$ cycles, exactly one of odd length.
Take two partial matchings $D,E$ of the sites, each inducing a tree on
the $k$ cycles. Give each matched pair a bit, writing $D=D_0D_1$ and
$E=E_0E_1$ for the corresponding disjoint products. Sites may occur in
both matchings. Take two copies of the sites and set
$$
 \begin{aligned}
 P(0,i)&=(1,D_0 i),&P(1,i)&=(0,D_1 i),\\
 T(0,i)&=(1,S E_0 i),&T(1,i)&=(0,E_1 S^{-1}i),\\
 F&=T^{-1}P T P^{-1}.
 \end{aligned}
$$
This $F$ follows the word $p^{-1}tpt^{-1}$ in traversal order.

**Proposition.** The number of simultaneous classes of such data
satisfying
$$
                       c(F)=2k                                      \tag{1}
$$
is at most $C^n$ for an absolute $C$. This includes arbitrary cyclic
interleavings of the two sets of endpoints at every vertex, and every
choice of bits. The same bound applies to the resulting pairs $(P,T)$.

These are transitive commutator inputs with $c(P)=c(T)=n-k+1$, and
(1) is $2c(P)+c(F)=2n+2$. The group with one letter per $P$ cycle and
one positive word per $T$ cycle is always $C_2$ here. Indeed the letters
are $u_i$ identified across $D$ pairs. At sites fixed by $E$ impose
$u_i u_{Si}=1$, and on a matched pair $i,j$ impose
$z_i z_j=1$ with
$$
   z_i=u_{Si}u_i \quad\text{on }E_0,\qquad
   z_i=u_i u_{Si}\quad\text{on }E_1
$$
and the same convention at $j$. This follows by reading the two possible
four-cycles. Peel the $E$ tree toward the unique odd cycle. An even
cycle on which all but one site already have $u_{Si}=u_i^{-1}$ forces
the same at the remaining site, hence also at its mate. The odd cycle
then leaves a single involution and the $D$ tree identifies every
letter with it. Sending all letters to the nonidentity in $C_2$ proves
exactness. Transitivity follows since $P$ cycles identify the two
copies of any site, the $T$ cycles connect $i$ to $Si$, and the $D$
tree connects the cycles. For the counting role of finite groups see
[the commutator calculation](a-cubic-commutator-suffices-in-the-two-generator-mother.md#which-group-the-returns-present)
and [the finite quotient transfer](finite-groups-and-disconnected-pairs-in-the-five-return-mother.md).

## Two lists on the same slots

Go around each $S$ cycle, flipping a digit $a$ after every step.
The orbits of this walk on pairs $(i,a)$ are called slots. Each even
cycle gives two slots, each odd cycle one. Write $L$ for the operation
of flipping the digit on slots, with its unique fixed slot $r$. There
are $2k-1$ slots.

Build two rotation systems $X,Y$ on the slots. At station $(i,a)$
in a slot visit these ports in order, skipping absent ports.
$$
 \begin{array}{c|cc}
         &\text{first}&\text{second}\\ \hline
 X&D_{1-a}&E_a\\
 Y&D_a&E_a
 \end{array}
$$
Each matching edge links its two selected ports. Each system has
$2k-2$ edges. We include isolated vertices, counting one face there.
A face follows an edge, then takes the next port at its arrival slot.

The sum of their face counts is $c(F)$. In fact the inverse of
$F$ on layer zero and the $D_0$ conjugate of $F$ on layer one are
respectively
$$
    D_1 S E_1 D_0 S E_0,\qquad D_0 S E_1 D_1 S E_0.
$$
They are exactly the two face walks sampled immediately before an
$E$ port at digit zero, also sampling missing ports as dummy fixed
steps. Every face makes such a visit, since crossing a matching edge
preserves the digit and the port type.

Identify $Y$ slots with $X$ slots by applying $L$. Then the $D$ edges
coincide as forests with their rotations, and the $E$ forests correspond
by $L$, again with rotations. The $D$ forest together with the pairs of
$L$ is a tree since contraction of $L$ gives the given tree. The same
holds for $E$. In particular each forest has $k$ components, counting
isolates.

## A tree between the two inventories

Make a bipartite graph $H$ with a vertex for each connected component
of $X$ and each of $Y$. Each $D$ component gives one edge between its
containing components in the two inventories. The graph $H$ is
connected. To see this take binary functions $f,g$ on the slots,
constant on $X,Y$ components respectively, that agree across the
edges of $H$. Thus $f(i)=g(i)$ for all slots $i$ in the identification
above. Now
$$
                         f(i)+g(Li)
$$
is constant along $E$ edges of $X$, since $L$ takes these to $E$
edges of $Y$. It is also constant along $L$ pairs by symmetry. Since
$E\cup L$ is connected and the value at $r$ is zero, $f,g$ are
$L$-invariant, hence constant by the same connectivity.

Write $o_X,o_Y$ for the numbers of components. Each rotation system
has at most $2o_X-1$ or $2o_Y-1$ faces by the plane inequality, with
equality precisely for a plane system on each component. This follows
also by taking a spanning forest and adding each remaining edge,
which increases face count by at most one. Therefore
$$
           c(F)\le 2(o_X+o_Y)-2\le 2k.
$$
At (1) both systems are plane and $H$ is a tree.

## Recovering the slot pairing

Root $H$ at the $X$ component of $r$. Order its incident edges at
every vertex in any cyclic order of the $D$ components of the
corresponding chart. The rooted ordered tree costs $O(k)$ bits.
At each vertex record its individual connected plane rotation system
with $D,E$ edge types, anonymously with a root. This costs linear
total space by the plane map bound, or just by recording a plane
spanning tree and the noncrossing pairs of the remaining ports in its
contour. After these records have named the slots of each chart, the
cyclic order used for $H$ can be the order by first slot name of the
$D$ components. Give a starting position per chart, costing $O(k)$ bits
in total. This identifies exactly which two $D$ trees correspond at
each edge of $H$. Their slot correspondence is specified by one
directed edge per copy for a nontrivial tree, since the rotations agree.
An isolated vertex needs no choice. The total cost is $O(k)$ bits.

Thus both systems are known on common slots in the identification by
$D$. Mark $r$. In each $E$ tree of each system choose a directed edge
as a root, taking corresponding roots across the still unknown $L$.
This costs $O(k)$ more bits. The order of first visits in the rooted
tree contour, with isolates as singletons, gives permutations $Q,Q'$
on the slots with cycles the $E$ trees in $X,Y$ respectively. We have
$$
                 Q'=L Q L,\qquad Q'Q^{-1}=L(Q L Q^{-1}).
$$
The second product is a full cycle. Indeed the two matchings on the
right form an alternating path. Induct on the number of cycles of $Q$,
using that the $L$ pairs form a tree between these cycles. Delete a
leaf cycle away from the cycle of $r$. It consists of a singleton $i$
paired by $L$ to $j$. In the second matching $i$ is paired to $Qj$.
Deleting $i,j$ and bypassing $j$ in $Q$ shortens the alternating
path segment through $j,i$, with $Qj$ becoming the second-matching
endpoint if $j$ was such an endpoint. This is exactly the smaller
pair of matchings. The base case is one slot. The product on an
alternating path of odd size is full by tracing the even positions
and then the odd ones.

Consequently $L$ is recovered uniquely. It inverts the full cycle
$Q'Q^{-1}$ and fixes $r$, which prescribes every image.

Finally each $L$ pair gives a single $S$ cycle. Recover the order of
its original endpoints by interleaving the two slot lists in $X$, with
one cut in each list. At $r$ cut its list into the two successive
passes around the odd cycle before interleaving. Send the station
occupancies in that order, allowing zero, one or both ports, and
the matching bits. The original lists contain $n$ sites and their two passes use $2n$ stations,
and all cuts and shuffles together cost $O(n)$ bits. This recovers
the data up to simultaneous naming and proves the proposition.

[Check of the two face permutations, inventory trees, and pairing
recovery](verify_two_forest_interleavings.py).

## Allowing cycles in either matching graph

Now take any number $h$ of odd $S$ cycles and $w$ pairs of each
type. Assume each matching connects the $S$ cycles, and
$c(F)=2w+2$. Keep the same charts $X,Y$ on $V=2k-h$ slots, and
again identify them along $D$. Write $\beta_D,\beta_E$ for the
ordinary cycle ranks of their two single-colour graphs on these
slots. Then the number of simultaneous classes is at most
$$
                     C^n n^{O(\min(\beta_D,\beta_E))}.              \tag{2}
$$
In particular this is exponential if either graph on the slots has
cycle rank $O(n/\log(2n))$. No bound on degrees, odd cycles or
interleavings is needed.

Here are details. Let $g$ be the sum of the combinatorial genera of
all components in both charts. Thus face count in each chart is twice
the number of components minus the number of vertices plus the number
of edges minus twice its genus. The face count identities give
$$
                   o_X+o_Y=V+1-w+g .
$$
If $L$ has no fixed slot the same proof still gives at most two
components of $H$. Indeed $f(i)+f(Li)$ is a constant bit, and this
bit together with one value of $f$ determines $f=g$ everywhere by
$E\cup L$ connectivity. Thus the binary space of component colourings
has dimension at most two. The graph has $V-w+\beta_D$ edges, so its
excess over a spanning forest is at most $\beta_D-g+1$. By exchanging
the two colours the other excess is at most $\beta_E-g+1$.

Use the colour of smaller cycle rank as $D$ for the inventory argument,
changing the slot identification if needed. Encode a spanning forest of
$H$ by the preceding method, marking which incident positions belong
to that forest at each chart. Record the remaining edges individually.
This costs $O(n+(\beta_D-g+1)\log(2n))$ bits apart from the chart
inventories. One directed edge per nontrivial connected monochrome
component still suffices for identification since its rotations
agree. The chart inventories cost $O(n+g\log(2n))$ bits. Indeed in
each connected chart retain a spanning tree and delete the edges of
a complementary dual spanning tree, leaving one face. Such a dual
tree exists since contraction of the first tree preserves the faces
and the resulting map has connected dual. Equivalently its face
permutation together with edge reversal is transitive. The retained
map consists of the first tree and twice the genus many extra edges,
encoded by marked ports and their explicit matching. The deleted
edges are a noncrossing matching on the one face, since reverse
insertion splits a face at each step. Empty charts use constant bits.

It remains to identify $L$ when the second colour $E$ is no longer a
forest. Mark a spanning forest of the $E$ graph of $X$, rooted in
each tree, and its image in $Y$ under $L$. This costs linear space.
As before the orders of the first visits on the tree contours give
permutations $Q,Q'=L Q L$ with one cycle per $E$ component.
Now $\langle Q,L\rangle$ is transitive since $E\cup L$ is connected.
Its subgroup $\langle Q,Q'\rangle$ is normal of index at most two
since $L$ is an involution interchanging the generators. It has at
most two orbits. The two rules $L Q=Q' L$ and $L Q'=Q L$ thus recover
$L$ after specifying at most two images. The remaining decoding of
the original stations is unchanged. This proves (2).
