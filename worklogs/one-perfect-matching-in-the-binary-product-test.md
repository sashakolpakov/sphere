# One perfect matching in the binary product test

In the [binary product construction](binary-products-on-cosets-of-the-free-mother.md)
in $F(u,v)$ take $n=2m$ and let $P$ be a fixed-point-free
involution on $n$ indices. Here is an exact elimination of the
second permutation $T$. The only free choice of potentially
superexponential size is **one perfect matching**. The eliminated
part contributes at most exponentially many completions and has
no effect on the group at a pass.

## Fixed data and the matching

Fix the signs, hence the slot names $A_i,B_i$, and the list
$d_1,\ldots,d_n$ of $n$ distinct slots in cyclic order on $4m$
slots. On the remaining set $E$ choose a matching $Q$ noncrossing
within each gap of the $d$ list, with no pairs between gaps.
These data have $\exp(O(m))$ choices, by the binomial and
noncrossing counts.

Choose $P$ pairing equal signs. Use just these arrows
$$
                      d_i\longmapsto B_{P i}.                   \tag{1}
$$
Record the number $q$ of closed cycles. The other components
are paths from $A_i$ to $S i\in E$, allowing paths of length
zero. This defines a bijection $S$. On indices put
$$
          R=S^{-1}QS,\qquad \ell=o(P,R).
$$
The orbits are alternating cycles of two matchings, possibly
doubled edges.

**Test.** Require
$$
                          q+\ell=m+1.                            \tag{2}
$$
Assign an independent letter per closed cycle of (1), giving its
value to all slots in that cycle. Assign one more letter per
alternating cycle, using the letter on one parity class and
its inverse on the other. Give each path the value of its
starting index. Denote the resulting slot values by $y_j$.
Use the following $m+1$ equations
$$
       y_{2i-1} y_{2i}=y_{d_i}\quad(i<P i),\qquad
       y_{d_1}\cdots y_{d_n}=1 .                                 \tag{3}
$$
Require the group to be trivial. There are no pins or other tests.

Write $B_m$ for the maximum number of matchings passing (2),(3)
for any one set of fixed data. Then
$$
                      B_m\le576 S_{576m+96}.                     \tag{4}
$$
In particular it suffices to make $\log B_m/m$ unbounded. A
count of all passing binary inputs with $P$ a matching is between
$B_m$ and $\exp(O(m)) B_m$.

## The forced shortest conjugator

Take any completion in the binary construction. The first
return $F$ of $T$ on the $A$ slots obeys
$$
              T(S i)=A_{F i},\qquad F^{-1}PF=R,\qquad
              |F|=q-1.                                          \tag{5}
$$
Indeed the matching on $E$ is the pullback of $P$ by the remaining
images of $T$. Also $c(T)=c(F)+q=n+1$. Conversely (5) is exactly
the remaining permutation test.

Write $x_i=y_{A_i}$ and $z_i=y_{B_i}$. The first equations in
the binary construction are
$$
     x_i=z_{P i} z_i^{-1}\quad(+),\qquad
     x_i=z_i^{-1}z_{P i}\quad(-).
$$
Since signs are paired, the two equations in a pair are
equivalent to either one of them together with $x_{P i}=x_i^{-1}$.
The $T$ identifications mean that the path values are constant
and $x_{F i}=x_i$. Thus over $\mathbb F_2$ we start with
$q+o(P,F)$ independent variables and impose only the $m+1$
rows of (3). Full rank forces
$$
                m+1-q\ \ge\ o(P,F)\ \ge\ m-|F|=m+1-q .           \tag{6}
$$
The second inequality follows by adjoining a shortest transposition
factorization of $F$ to the $m$ pairs of $P$. Every transposition
must therefore join distinct components.

In particular on each joint orbit the graph with vertices
the $F$ cycles and edges the $P$ pairs is a tree. Indeed the
total number of vertices is $2m-|F|=m+o(P,F)$. Colour the
tree in two colours. The $F$ cycles on one colour act on its
edge set by a permutation $D$, and those on the other by $L$,
each edge identified with its end at the given colour. On
the first colour $PR=PF^{-1}PF$ acts as $L^{-1}D$.
This is a full cycle. Expanding the two permutations into
shortest transposition lists uses one fewer transpositions
than edges, and their supports together connect the edge set
by the tree. Every step therefore joins cycles. Applying $P$
also reaches all ends of the other colour. This proves
$$
                   o(P,R)=o(P,F).
$$
Moreover the bipartition used in (3) is exactly this colouring.
Consequently the reduction holds over every group, with no
additional order-two relations. This proves necessity.

For any conjugator one has
$2|F|\ge |PR|=2(m-\ell)$ by (5) and the alternating cycles.
Equality holds at a pass by (2). The number of shortest
conjugators costs only exponential data. In fact
$PR=(PF^{-1}P)F$, so at equality $F$ is a geodesic suffix of
$PR$. In a shortest transposition product for $PR$ undo the
left factor one transposition at a time. Every transposition
splits a cycle into two cyclic intervals of its previous order.
The resulting cycles of $F$ are noncrossing on each original
cycle with inherited orders. There are at most $4^{2m}$ choices.

## An explicit inverse

On each alternating cycle set $F=PR$ on one parity class
and $F=1$ on the other. Then $FR=PF$ and $|F|=m-\ell=q-1$.
Set the remaining arrows by (5). Now the $F$ identifications
and the $P$ inversions give exactly the parity rule in (3).
This proves sufficiency in every group. In fact every shortest
conjugator gives the same rule. Such an $F$ preserves the cycles
of $PR$ by the suffix argument, and $\langle P,F\rangle$ contains
$R$. Thus it neither joins different alternating cycles nor
identifies their two parity classes by an $F$ step.
The recovery from unlabelled cosets in the binary construction
proves (4).

[Checks](verify_binary_matching.py) test the reconstruction,
the parity reduction, the converse on shortest conjugators and
the rank obstruction for longer ones.
