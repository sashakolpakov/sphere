# Static intervals in the paired coset mother

The [opposite clocks](two-independent-orders-on-opposite-clocks.md)
use intervals in lists that change with the query. Here the underlying
list stays fixed. Every prescribed interval is admissible, including
repetitions. The resulting group is trivial. There is an exact count
of the cuts in the two lists of the
[direct walk presentation](direct-four-letter-walks-for-paired-coset-cycles.md).

## Cosets and permutations

Take a path numbered $1,\ldots,k$ and an ordered list of $m\ge1$
nonempty intervals $I_t=[a_t,b_t]$ of that path. Require every path
edge to be covered by some interval. Write $\ell_t=b_t-a_t+1$ and
$$
              r=k+m,\qquad d=r+\sum_t\ell_t.
$$
There are $d$ sites. Take one $z_j$ per path position, one $q_t$
per query and one $(j,t)$ per $j\in I_t$. Define $P,R$ as follows.

* Fix every $z_j$ under $P$. Its remaining cycles are
  $(q_t,(a_t,t),\ldots,(b_t,t))$.
* Fix every $q_t$ under $R$. The cycle at $j$ starts with $z_j$,
  then takes all $(j,t)$ in increasing time order for odd $j$ and
  decreasing time order for even $j$.

Both permutations have $r$ cycles. In particular an odd singleton
path with $k=1$ is allowed, and $R$ still moves $z_1$.

Set $C=PRP^{-1}$, $L=RC$, $D=RP$, composing rightmost first. Then
$R,C$ are jointly transitive and $2r+c(L)=d+2$. To see this, use
the bipartite graph with a tail and a head copy of each $R$-cycle.
Contact $i$ joins its tail row to the head row of $Pi$. Both
copies take their $R$ order. Numbering links at their heads gives
$R,C$ as the two rotations, so the circuits are counted by $c(L)$.

Each query contributes a leaf at either end through the two copies
of its own private row. Delete these leaves. The $z_j$ contacts join
the two copies of each path position. Contract each such link.
The graph is now the path with parallel copies of every edge, one
per interval containing that edge. At a vertex the incoming and
outgoing bundles are consecutive, and the parallel links of each
bundle occur in opposite orders at its two ends. Thus the graph is
connected and plane. Equivalently one can delete successive adjacent
parallel doubles, losing one circuit per deletion, until only the
path remains. Restoring contracted links and leaves preserves the
cycle equality. For a single position the contracted graph consists
of one isolated vertex with one complementary circuit.

## The group

Use the [square and product relations](letter-choices-in-the-square-relations.md)
on these cosets. Write $W_i=x_{Ri}x_i^{-1}$. The squares give
$W_{Pi}=x_i^{-1}W_i x_i$. At $q_t$ we have $W_{q_t}=1$, so this
holds all along its query cycle. Around any path row all differences
except possibly the one at $z_j$ are now one. The chain from $Rz_j$
back to $z_j$ proves that last equality as well. The $x$ values are
constant along $R$.

Use one product on every $P$-cycle, with any integer power of $W$
at its beginning. The singleton products kill all path letters.
Now every query product kills its sole remaining letter $x_{q_t}$.
This argument works in all groups. The particular powers used below
are chosen for the length of the presentation.

## Exact cost of the two lists

Use the [direct four-letter walks](direct-four-letter-walks-for-paired-coset-cycles.md)
with letters $F_i$ indexed by $L$-cycles, $A_i,B_i$ by $R$-cycles.
Pin $F_{z_1}$ and start with $F_i B_i F_{Di} A_i^{-1}$ for each site.
Use $F_{z_j}^{-1} A_{z_j}$ at a fixed point. On an even query cycle
start with $B_{q_t}$ and alternate $B,A$ in $P$ order. On an odd
query cycle start with $F_{q_t}^{-1} A_{q_t}$, then alternate $B,A$
on its remaining sites. The product walks have total length $d+k+e$,
where $e$ is the number of even $\ell_t$.

Every $D$-cycle meets some $z_j$ or $q_t$. A step from $(j,t)$
either reaches $q_t$ or goes to path position $j+1$, possibly to
its $z$ contact. Thus $c(D)\le r$. All $z_j,q_t$ lie on nonsingleton
$L$-cycles. In fact $Li=i$ is equivalent, for $u=P^{-1}i$, to
$$
                         PRu=R^{-1}Pu .                          \tag{1}
$$
If $u=z_j$, the right side stays on path row $j$, the left does
not. For $u=q_t$ the right side moves $Pu$ and the left does not.
For $Pu=q_t$ the right side is $q_t$ but $Ru\ne u$.

Let $T_j$ be the increasing list of times covering $j$, and let
$B_j$ count the ordered pairs of successive entries common to
$T_j$ and $T_{j+1}$. Equation (1) shows that the singleton
$L$-cycles are in bijection with these pairs over all $j<k$.
For adjacent times $t<u$ in both lists, the fixed site is
$(j+1,t)$ at odd $j$ or $(j+1,u)$ at even $j$. Conversely, in
the remaining case of (1) the contact $u$ in that equation
traverses a path edge. Both its old and new query must traverse
that same edge. The fixed contact in each rotation prevents
wraparound between the last and first times.

Consequently the number of indices on nonsingleton $L$-cycles is
$$
 b=d-\sum_{j<k} B_j
 \ \le\ 2k-1+4m-\#\{t:a_t=1\}-\#\{t:b_t=k\}.                    \tag{2}
$$
Indeed, let $M_j=|T_j\cap T_{j+1}|$. In the common time list,
each of its $M_j-1$ successive pairs contributes to $B_j$ unless an
intervening time covers only one of those path positions. Each
such interruption destroys at most one pair, and its interval
either ends at $j$ or starts at $j+1$. Sum this inequality using
$\sum M_j=\sum(\ell_t-1)$.

Keep exactly those $b$ indices. They cover the tree letter, all
extra $F$ occurrences and every $D$-cycle. Eliminate the other
$F$ letters by the degree-two joins of the direct walk proof.
For a run of $l$ sites between consecutive kept starts on $D$,
the new walk has two alternating lists of length $l$ and two $F$
occurrences. Thus the exact final figures are
$$
 \begin{array}{ll}
 \text{surviving }F\text{ letters} & b-2r+2,\\
 \text{all edge letters} & b+2,\\
 \text{walks} & b+r,\\
 \text{total length} & M=3d+2b+k+e .
 \end{array}
$$
The first line uses $c(L)=d+2-2r$. The
[bipartite transfer](a-single-walk-group-in-the-three-layer-action.md)
costs $2M$ tetrahedra. The remaining long lists have a special
form. Along $D$, path positions advance by one from any ordinary
contact until the next private or fixed contact. A run starting at
$z_j$ can have a first step into the same path row. A run starting
at $q_t$ enters row $a_t$. Thus apart from the initial contact
each list reads a static interval of row names, with alternating
letter type and a possible reversal.

## Recovering the order

Assume that all queries contain one designated position $c$.
Keep the site $z_c$ as a mark. From $R,P$, the $P$-fixed sites
identify the path rows and the $R$-fixed sites the queries. The
distinct directed links between path rows in the query cycles give
the oriented path, since every gap is covered. Thus every interval
has its original numerical endpoints. Starting just after $z_c$
on its $R$-cycle and reversing the resulting list if $c$ is even
recovers the order of the queries, including repetitions.

This reading also works after the joins. Mark the two ends of each
joined list and its direction, together with the walk and edge
types. Pair equal distances on the two lists to recover the two
ports $A_i,B_i$ of every site. The surviving $A$ orders give $R$
after ignoring product walks. Each list supplies the internal
$D$ steps. At a kept $F$, the successive port pairs of types 0
and 2 of the original base walks give the missing $D$ steps as in
the direct inverse. This gives $P=R^{-1}D$. No time or endpoint
label is part of the marks.

For instance, take $k=2n-1$ and $m=n$. Start points may be any
permutation of $1,\ldots,n$ and end points independently any
permutation of $n,\ldots,2n-1$. All $(n!)^2$ ordered inputs
are recovered this way with $\sum\ell_t=n^2$. For arbitrarily
many queries at fixed $k$, take the full interval first, followed
by arbitrary intervals through $c$. This gives
$[c(k-c+1)]^{m-1}$ different rooted inputs. An ordered compilation
with recoverable marks of total cost $O(f(k))+o_k(\log k)\,m$
for the latter family, with $c$ near the middle, would suffice by
taking $m$ large after choosing $k$. Formula (2) already bounds
the number of breaks linearly. The displayed length $M$ still
charges the static lists in full.

[Permutation, turn, cut and inverse checks](verify_static_coset_intervals.py)
