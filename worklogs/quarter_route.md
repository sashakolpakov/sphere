# A single reflection pair after noncrossing padding

Use right actions and $[\beta,\sigma]=\beta\sigma\beta^{-1}\sigma^{-1}$.
There are $m+1$ slots in one cyclic order for $m\ge 0$ even, bearing two
lists of labels $P_i,Q_i$. In each list there are exactly $m/2+1$
distinct labels. No noncrossing assumption is needed on either list.

For $m>0$, pick an origin $0$ whose two labels are both nonsingletons.
Indeed each list has at most $m/2$ sites with singleton labels. The
other old slots are $1,\ldots,m$ in order. Insert $11m$ slots between
$m$ and $0$. Take a noncrossing perfect matching $W$ of the inserted
slots. For each pair use a fresh common $P$ label. On the $Q$ side
put $Q_0$ at one end, and a fresh label at the other. The orientation
is free at each pair. These are precisely the label assignments used
here. Their implementation by auxiliary phases is separate.

**Claim.** One can choose $W$ and its orientations so that on the
$12m+1$ positions, in numerical order starting at $0$, the involutions
$$
       i\beta=-i,\qquad i\sigma=6m+1-i \pmod{12m+1}
$$
give a tree on the $P$ labels by the $\beta$ pairs and a tree on the
$Q$ labels by the $\sigma$ pairs. Each has transposition length $6m$.
Their commutator adds one, because $2(6m+1)\equiv1$. Their joint
graph on positions is an alternating path by transitivity and the
two fixed points. For $m=0$ use empty padding and the identity pair.

## A matching on each old list

On the slots $1,\ldots,m$ choose a noncrossing matching $R$ whose
edges form a tree on the $P$ labels. Choose $T$ in the same manner
for the $Q$ labels. All labels survive omission of $0$. With $d$
labels there are $2(d-1)$ slots. If $d>2$ there is a singleton and
a nonsingleton. Match an adjacent singleton and nonsingleton, remove
them, and repeat. This removes one label and keeps all other
multiplicities positive. With two labels match their slots. Reversing
the deletions proves both noncrossing and the tree assertion.

## Three ordered matchings taking $T$ to $R$

A tangle of width $m$ means a noncrossing perfect matching in the order
$$
                  u_1,\ldots,u_m,v_m,\ldots,v_1 .
$$
Require that its union with
$H=\{\{u_i,v_{i-1}\}:1\le i\le m\}$, indices cyclically modulo $m$,
is one alternating circuit. Equivalently, omit $\{u_1,v_m\}$ to
obtain one path between those two terminals. Independently of this
test, closing the $u$ positions by an input matching must give paths
pairing the $v$ positions and no closed components. The $v$ matching
is the output, in index order.

We construct three such tangles $W_1,W_2,W_3$. The output of each
is the input of the next. The initial input is $T$ and final output
is $R$.

**Last tangle.** Write $r=R(1)$. On the $v$ positions retain every
$R$ pair except $\{1,r\}$. Expose the following pair of $u$ positions
$$
 (a,b)=(1,2)\quad\text{if }r<m,\qquad
 (a,b)=(m-1,m)\quad\text{if }r=m.
$$
Join $u_a$ to $v_1$ and $u_b$ to $v_r$. The remaining $u$ positions
are one interval. Any noncrossing completion within it is compatible
with these links. Indeed $\{1,r\}$ is an outermost pair of $R$, so no
remaining pair interleaves either of its exposed endpoints.

To find the completion, temporarily identify $u_i$ with $v_{i-1}$
by $H$. If $r<m$, the known edges on the $v$ names are $R$ together
with $\{m,1\}$. They form paths since $R(1)\ne m$. If $r=m>2$, the
known edges are $R$ without $\{1,m\}$, together with $\{m-2,1\}$ and
$\{m-1,m\}$. Again these are paths, since $1,m$ are leaves and the
only degree-two vertices are $m-2,m-1$. For $m=2$ the two through
edges already close to one circuit with $H$.

Each path has two free $u$ ends. If more than one path remains, take
two consecutive free ends in different paths, connect them and repeat.
Such consecutive ends exist at a change of path name. The last two
ends close the single path. Consecutive removals ensure noncrossing.
Write $N_0$ for these added $u$ pairs and $N=N_0\cup\{\{a,b\}\}$.
The construction gives the required circuit with $H$. If the input
to $W_3$ has one alternating circuit with $N$, then using only $N_0$
turns the input into one path from $u_a$ to $u_b$. This supplies
exactly the missing output pair of $R$ and creates no closed component.

**First two tangles.** Form the alternating circuits of $T\cup N$,
including double edges. These circuits are vertices of a connected
graph with available edges the consecutive pairs $i,i+1$ of the
linear list $1,\ldots,m$, projected to their circuits. Choose a
spanning tree. In $W_1$ use the selected odd starts $i$, in $W_2$
the selected even starts. In each tangle for each of its selected
pairs use $\{u_i,u_{i+1}\}$ and $\{v_i,v_{i+1}\}$, and elsewhere join
$u_j$ to $v_j$. Within a tangle these operations are disjoint and
noncrossing. They preserve the single path test for $H$ with the
distinguished link omitted, since a consecutive pair replaces the
two straight visits by
$$
                    u_i,u_{i+1},v_i,v_{i+1}.
$$

Suppose the current input is $L$. A selected pair $i,i+1$ lying on
distinct circuits of $L\cup N$ replaces the two incident $L$ pairs
by $\{i,i+1\}$ and $\{L(i),L(i+1)\}$. This merges the two circuits
and keeps every one of their vertices in the merged circuit. No closed
component is created by the input connection since $i,i+1$ were not
paired in $L$. Thus in *any* order the next selected pair still
joins distinct circuits, by the spanning tree property. This includes
pairs using sites previously touched by the other batch. Disjoint
pairs within a batch can be applied simultaneously since their
successive tangles compose to the given batch by following the
straight links. The output of $W_2$ therefore has a single circuit
with $N$, as required.

## Embedding the three matchings within the list

After the old slots $0,\ldots,m$ the eleven successive blocks of $m$
slots are
$$
              E_1,E_2,E_3,E_4,A,U_1,U_2,U_3,V_1,V_2,V_3.
$$
Internal indices $1,\ldots,m$ increase in list order on all blocks
except $A$ and the $V$ blocks, where they decrease. Thus slot $i$
of $A$ is $i\sigma$ for old $1\le i\le m$. The following choices
define $W$.

* On $A$ use $T$ in index order.
* Match $E_4$ to $U_1$ and $E_3$ to $U_2$, in each case reversing
  list order.
* Use $(U_3,V_1)$ for $W_1$, $(E_2,V_2)$ for $W_2$, and $(E_1,V_3)$
  for $W_3$, with $u,v$ taking the indicated internal indices.

Each of these pieces is noncrossing. Any intervening pieces between
the two blocks of one piece have their entire support in that gap.
Hence the whole matching is noncrossing.

For $P$, identify paired positions of $W$. The $\beta$ edges pair
$A$ to $U_1$ with equal indices, $E_4$ to $U_2$ and $E_3$ to $U_3$
with reversed indices. Following the $W$ links and these pairs sends
$T$ to the input at $U_3$ with unchanged indices. The $\beta$ edges
pair $V_1$ to $E_2$, $V_2$ to $E_1$ and $V_3$ to the old $1,\ldots,m$
with equal indices. The three-tangle calculation gives exactly $R$
on the old slots and no internal circuit. Identifying the old labels
therefore connects the entire $P$ graph.

For $Q$, orient each $T$ edge of its tree on old labels away from
the root $Q_0$. In $A$ put the hub label $Q_0$ opposite the child
and a fresh label opposite the parent. The $\sigma$ edges incident
to $A$ thus link each nonroot label once to the root and each of the
new labels there once to an old label.

It remains to orient every other pair of $W$. Following the $\sigma$
links $E_1$ to $E_4$ and $E_2$ to $E_3$ and the reversed $W$ links
there gives equal-index transfers $E_1$ to $U_1$ and $E_2$ to $U_2$.
In blocks $U_j$, each index $i>1$ goes by $\sigma$ to index $i-1$
of $V_{4-j}$. These are exactly the three path tests above. Old $0$
goes to $U_1$ index $1$, then the path using $W_3$ ends at $V_3$
index $m$. This goes to $U_2$ index $1$. The path using $W_2$ ends
at $V_2$ index $m$, going to $U_3$ index $1$. The path using $W_1$
ends at $V_1$ index $m$, fixed by $\sigma$. All remaining slots occur
on this one path. In the traversal from $0$ give each $W$ pair
the fresh label first and $Q_0$ second. Thus every new label here
has one $\sigma$ edge to $Q_0$, and the fixed terminal bears $Q_0$.

Each list has $(12m+2)/2$ labels and each involution $6m$ pairs.
Connectivity just proved therefore gives trees without redundant
edges, completing the claim.

[Independent checks](quarter_route.py) test the three matching steps on
all 19,414 ordered pairs of noncrossing matchings of even widths from
2 through 12. They also test the involutions, both trees and the whole
matching on 800 pairs of label lists through width 80. For use in the
auxiliary phases, `pattern(P,Q)` returns the matching as a nested list
of pairs `(flip, children)` in list order. The flag is true precisely
when the opening end has the hub label $Q_0$.
