# Splitting packet comparisons and recovering faces

Use the [nine-site packet test](independent-cyclic-orders-on-the-packets-of-a-nine-site-action.md)
with full clock $C$ and $m$ visits. Permutations compose rightmost first.
Write $M_m$ for the number of passing records with this clock. The following
bounds hold even if one requires only full binary rank in place of the
group test.

* Passing records reduce to consecutive runs on the **same visits**.
  The split is reversible with $O(m)$ bits and preserves the group test.
* In the resulting [component tree](the-component-tree-of-packet-orders-in-the-nine-site-action.md)
  the possible identifications of all singleton nonroot faces are forced
  after the other faces have been identified. More generally one may
  omit an independent set in a graph on the nonroot faces.
* In particular $M_m\le \exp(O(m))m^{m/6}$. This is an upper bound
  on the packet records. The nine-site transfer by itself gives no
  upper bound on all sphere triangulations.

The precise scope here is equation (1) of the packet test, with $B$
on the $L,R$ positions and $V$ on the differences.

## Cutting a comparison block

The group variables are $a_i$ with one pin per packet (cycle of $S$).
Each $B$ block equates the values at its positions, both $L_i$ and
$R_i$ carrying $a_i$. Each $V$ cycle equates the corresponding values
$d_i=a_i a_{Ci}^{-1}$. On a $V$ cycle, all source visits lie in one
packet, and all target visits in one packet, by the two copies in (1).

In any group, multiply the $a_i$ on the **left** by separate factors
$g_P$ on the packets. A difference with source packet $P$ and target
packet $Q$ becomes $g_P d_i g_Q^{-1}$. Thus all comparison equations
survive. Choosing $g_P=a_t^{-1}$ pins any desired visit $t$ of $P$.
Independent right factors generally fail, since a factor would then
remain between $a_i$ and $a_{Ci}^{-1}$.

Within a packet a proper nonempty set of visits cannot be isolated
from the rest by all the local comparison blocks. Here isolation
means that every local block meeting one of the four positions
of a visit in the set is supported on those visits. Otherwise put
one bit on the set and the opposite bit on its complement in that
packet, choosing zero on the part containing the pin. Put zero
elsewhere. Both the source and target bits are constant separately
on each $V$ cycle, so this contradicts binary rank.

Read a nonsingleton $B$ block in the packet, hence in the **inverse**
of its clock order. If it has an $R$ position, start just after that
position and write
$$
             L_{j_1},\ldots,L_{j_k},R_i .
$$
The open interval from $R_i$ to $L_{j_1}$ consists of whole visits.
By noncrossing they are isolated. It follows that $S i=j_1$. Without
an $R$ position start at the least indexed $L$ of the block.

For $k\ge2$ cut the packet just before each $j_b$ and close the
resulting intervals separately, retaining the inherited order within
each interval. Drop all ties of this block except for
$$
                           (R_i,L_{j_k})
$$
when $R_i$ is present. The last interval then ends at $i$ and its
first visit is $j_k$, so the new tie is adjacent there. This works
also if $i=j_k$, in which case it equates a visit with itself.

Every other local block lies in a single interval. Indeed its
positions lie in a single gap of the split block, and the gap just
after $R_i$, if present, was empty. The local orders and the clock
order still satisfy (1), since the retained comparison is a
restriction of the original block. The permutation $V$ is unchanged.

For the old packet choose the pin $j_1$ using the normalization
above. For the split packets choose their first visits $j_b$. Now
the dropped equalities hold exactly by the new pins. Conversely
in any old solution with this pin all the $j_b$ are already one.
The two systems therefore give the same presentation with these
pins. Changes of pin in either direction are inverse substitutions
by the left action. This proves the equivalence over arbitrary groups
and preserves binary nullity.

Process the blocks in a fixed order determined from the original
clock record. Every remaining nontrivial block has just one $L$
and one $R$, and is an adjacent packet tie by the same empty-gap
argument. A full circuit of adjacent ties may lose one redundant
tie. This gives the consecutive runs in (4) of the packet test.

For readback, retain the original $B$ on the clock. It is a
noncrossing partition with specified cyclic orders on $2m$ slots,
so costs $O(m)$ bits. Reverse the cuts in reverse processing order,
reading the $j_b$ again from the inverse block. Each interval starts
at its indicated $j_b$, and concatenating them in that order restores
the packet, including its orientation. The old pins cost one bitmap.
In particular the two counts, unrestricted and consecutive-run,
agree up to exponential factors at the same $m$.

## A face meeting all other faces

Use the consecutive-run notation
$$
 D=uC,\quad D'=V^{-1}DV,\quad L=DVD^{-1},\quad
 X=V^{-1}L=D'D^{-1}.
$$
From now on $L$ is a permutation. A vertex is an orbit of
$\langle V,L\rangle$ and a component an orbit of $\langle D,V\rangle$.
The [component-tree theorem](the-component-tree-of-packet-orders-in-the-nine-site-action.md)
supplies the plane pairs, the fact that every vertex lies in a packet,
and the binary potential test on each component.

On each vertex there is a root $X$ cycle $F_0$ such that
$$
        \text{every other }X\text{ cycle contains a }j
                    \text{ with } V^{-1}j\in F_0.                    \tag{1}
$$
In particular the number of sites on $F_0$ is at least the number
of other cycles on this vertex.

To prove this, rename the minus difference slots by $D$. The
packet's list of difference slots now reads $i^+,(ui)^-$ for each
$i$ in packet order. The comparison acts by $V$ on plus and by
$L^{-1}$ on minus. On the vertex restrict the list by deleting all
other slots and call the resulting full cycle $R$. Write $A$ for
the two comparison permutations together and $J$ for the involution
pairing $i^+,i^-$. Call the first site of each run a start. Before
restriction each run reads
$$
             j^+,\ k^-,k^+,\ \ldots,\ z^-,z^+,\ j^- ,
$$
with $j$ its start. A singleton run reads $j^+,j^-$. Hence
$A\le R$ by the comparison rule and $J\le R$ by the displayed
order. A start is retained with both its slots or neither. All
other retained pairs still have order minus immediately before plus.

On $2n$ slots put $W=AJ$. Its faces are the $W$ cycles. They
correspond to the $X$ cycles since
$$
      W(i^-)=(Vi)^+,\qquad W(i^+)=(L^{-1}i)^-,
      \qquad W^2(i^-)=(X^{-1} i)^- .
$$
The connected plane equality gives $c(A)+c(J)+c(W)=2n+2$.
Consequently $W=(AR^{-1})(RJ)$ is length additive, since
$|AR^{-1}|=c(A)-1$ and $|RJ|=c(J)-1$. Each $RJ$ cycle lies in
one $W$ cycle. The same conclusion applies to any connected
restriction where $A,J$ are prefixes of its slot order. Indeed the
prefix bounds give $|AJ|\le c(A)+c(J)-2$, and transitivity gives
the reverse inequality by counting cycle merges in shortest
transposition words for $A,J$.

All retained positive starts lie on one $RJ$ cycle. From $j^+$
one advances just past $j^-$, skipping intervening adjacent ordinary
pairs by way of their minus slots until reaching the next positive
start. Take their common face as the root. If no starts remain, all
minus slots lie on one $RJ$ cycle and there is only one face.

Delete every start pair, taking first returns of $A$ on surviving
slots. In each remaining connected part all pairs have minus before
plus, so the preceding no-start argument gives just one face there.
A nonroot face missing every negative start would have no start
darts at all. It would persist under the deletion and therefore
contain all slots of a remaining connected part. It would then be
closed under $J$ and under the original $W$, contradicting
transitivity with starts present. Hence each nonroot face contains
a negative start $j^-$. The positive start $j^+$ lies on the root,
so $(V^{-1}j)^-$ does too. This proves (1).

## Recovering an independent set

In one component take the two records from the component-tree
theorem. In the first, $V,L$ are known independently on the
vertices. In the second, $\bar D,\bar D'$ are known on the
component. A registration $\phi$ takes the first site set to the
second, sends $X$ to $\bar X=\bar D'\bar D^{-1}$ and obeys
$$
                  D_\phi V=L D_\phi,\qquad
                  D_\phi=\phi^{-1}\bar D\phi.                     \tag{2}
$$

Form a simple graph on the nonroot $X$ cycles. Join two distinct
cycles if some $V$ arrow goes between them. The graph is the same
with $L$ since $L=VX$. Suppose all registrations of individual
cycles except those of an independent set have been supplied,
including their shifts.

In the second record also supply the partial permutation formed by
the images under $\phi$ of all $V$ arrows whose two ends are in the
same $X$ cycle. This costs $O(n)$ bits for a component of $n$ sites.
Indeed the $W$ order on one face is known from $X$ on its negative
slots with one intervening positive slot just after each negative.
The indicated arrows are exactly the $J$ pairs within a face,
joining a negative slot at the target to the positive slot just
after the source. They form a noncrossing partial matching in that
order. To check this, compose $W$ by all the transpositions of $J$,
putting the within-face pairs first. On a vertex, the plane equality
for $W,J,WJ=A$ allows exactly $c(W)-1$ merges. Transitivity requires
that many just to join distinct components of the transposition
graph starting from the $W$ cycles. Thus the within-face steps all
split, as claimed. The partial $L$ arrows in the second record
follow by composing with $\bar X$.

Suppose two registrations satisfy the supplied data. Write $b_i=1$
if they differ at site $i$ and zero otherwise. This is constant on
each $X$ cycle. For the first registration write $D=D_\phi$ and
consider the four positions, counted with multiplicity,
$$
                       i,\quad Vi,\quad Di,\quad DVi=LDi .
$$
Exactly one change is impossible. For example, if the first two
positions agree under both registrations, the two vertical
$\bar D$ steps fix the images of the bottom positions. Agreement
on either bottom position then fixes the other by the $L$ step in
the first record. The reverse argument uses $\bar D^{-1}$ and $V$.

Exactly three changes are impossible too. Suppose both top
positions change, and just one bottom position agrees. By
independence the two top positions are on the same $X$ cycle.
In the second record go up by $\bar D^{-1}$ from the agreed
bottom image, across the supplied within-face $V$ arrow (backwards
if needed), then down by $\bar D$. This determines the other bottom
image in both registrations. More explicitly, even if the
preimage of the top slot under the second registration differs,
its incident arrow is the recorded one, so (2) carries that arrow
to the required $L$ step from the agreed bottom position. With
both bottom positions changed use the supplied within-face $L$
arrow instead.

Thus $f_i=b_i+b_{Di}$ over $\mathbb F_2$ satisfies $f_i=f_{Vi}$.
Its sum around each $D$ cycle is zero. The binary potential test
gives $f_i=p_{[i]}+p_{[Di]}$ for values on the vertices. Then
$b_i+p_{[i]}$ is invariant under $D$ and $V$, hence constant
on the component. So $b$ is constant on each vertex. Its root
face is known, forcing $b=0$. This proves uniqueness. All
nonroot singleton faces together form an independent set by (1).
For them the partial permutation marks are unnecessary.

## Counting

Let a component have $n$ sites and $t$ nonroot faces. The root
faces together have at least $t$ sites by (1), and there are at
least $t$ arrows from root to nonroot. Thus the simple graph
above has $e\le n-2t$ edges.

Take an independent set greedily by minimum degree in the remaining
graph, removing the chosen vertex and all its neighbours each
time. A step removing $k$ vertices deletes at least $k(k-1)/2$
edges by the minimum degree. For integer $k$ this is at least
$3k-6$. If $s$ vertices were chosen, then
$$
        3t-6s\le e\le n-2t,\qquad 6(t-s)\le n+t.                 \tag{3}
$$

Order vertex records by their marked root faces in the second
chart. Marking the roots on each side and supplying their shifts
costs $O(n)$ bits, including the choice among faces satisfying
(1). Break degree ties using fixed names in the vertex records.
Mark the target subset of the $t-s$ remaining faces to be supplied
and give their bijection and shifts. This uses $(t-s)!$ choices
and $O(n)$ bits, since the face lengths sum to $n$. The omitted
identifications are unique by the preceding argument. One can
also choose the whole set of singleton faces when it is larger.

The component-tree assembly costs $O(m)$ bits. Across its $o$
components the counts $t_j$ satisfy $\sum_j t_j\le o-1$. Using
(3) on each component, the cost in natural logarithms beyond
$O(m)$ is at most
$$
 \sum_j \log((t_j-s_j)!)
 \le \frac16\sum_j (n_j+t_j)\log n_j
 \le \frac16(m-1)\log m+O(m).
$$
The last inequality uses $\sum_j(n_j+t_j-1)\le m-1$ and
$\sum_j\log n_j\le m$. This proves the asserted packet bound.

[Checks of the splits, noncommutative normalization, orbit identities
and registration recovery](verify_packet_splits_and_faces.py)
