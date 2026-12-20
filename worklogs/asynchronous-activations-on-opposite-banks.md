# Asynchronous activations on opposite banks

The [two clocks](two-independent-orders-on-opposite-clocks.md)
admit independent orders at every symbol. In the following
balanced case the entire paired test reduces to one group on
the symbols. In particular, there is no second group to check
for the changes between successive positions. With full binary
rank the paired group is exactly the free product of two copies
of the projected group.

## Two charts and one group

Take $n\ge2$ symbols with one distinguished symbol $o$. Choose a
permutation $S$ of $m$ positions. Each position $i$ has labels
$a_i,b_i$ in the symbol set. It contributes two slots, written
$+i,-i$. At a symbol $r$ give a linear order $O_r$ of its positive
slots ($a_i=r$), and a linear order $I_r$ of its negative slots
($b_i=r$). There is no order required across symbols, nor any
identification of the positions of the two lists.

Make two directed multigraphs on the symbols with the same
rotation $O_r$ followed by the reverse of $I_r$. Pair the slots
as follows.
$$
  A:\quad +i\longrightarrow -i,\qquad
  C:\quad +(Si)\longrightarrow -i .
$$
Require both graphs to be connected and plane, allowing multiple
edges and loops. The criterion uses one word per $S$-cycle $J$,
with the product in its cyclic order:
$$
         G=\left\langle g_r \ \middle|\ g_o=1,\quad
                   \prod_{i\in J} g_{a_i} g_{b_i}^{-1}=1
                                     \quad(J\text{ of }S)\right\rangle.
                                                                    \tag{1}
$$
This is itself the [bipartite walk criterion](a-single-walk-group-in-the-three-layer-action.md)
with two vertices joined by one edge per symbol. Use the displayed
rotation on the occurrences of each such edge at both ends.
Alternating signs identify the two local graphs. In particular,
passing data count up to an exponential factor at cost $O(m)$.
To read the signed data, mark a start and a direction on each word
and the list boundaries in each rotation. Products of the numbers
of choices are exponential in the total length.

Here is an exact lift into the paired equations when $c(S)=n-1$.
The lift permits a separate order at every row and repeated
occurrences of the same symbol within a word.

## The comparison action

Add two reset slots $+r_*, -r_*$ for every symbol $r$. On the
$2(m+n)$ slots let $R$ have rows
$$
                 (+r_*,O_r),\qquad (-r_*,\operatorname{rev} I_r).
$$
Define $P$ by $+i\mapsto -i\mapsto +(Si)$ on the old slots. Exchange
the two reset slots at $r\ne o$ and fix both at $o$. Use the
[square equations](letter-choices-in-the-square-relations.md)
on letters $x_j$ for all slots $j$, with
$$
  x_j x_{RPj}=x_{Rj}x_{Pj},\qquad
  W_j^k\prod_{\ell\in J}^{P}x_\ell=1,\qquad
  W_j=x_{Rj}x_j^{-1},\quad j\in J.                                \tag{2}
$$
Take $k=|J|/2$ on every even cycle of $P$. At $+o_*,-o_*$ take
$k=1,0$ respectively.

Before fixing the two root slots the comparison $R,PRP^{-1}$
is a disjoint pair of plane graphs. Its edges are indexed by
$j\mapsto Pj$ with tail and head rows separate. One graph has
positive tails and negative heads and the other the reverse.
Contracting the reset edges in these graphs gives exactly $A,C$.
Splitting each vertex back into two linear lists with their common
reset edge preserves connectivity and the plane equality.

To use the connected comparison transfer, suppose at least one of
the two root reset edges before fixing is not a bridge. Fixing the
two slots exchanges the two heads. Deleting the old edges leaves
at most one of the two graphs disconnected, so the exchange joins
the whole graph. For the cyclic count it switches two pairs of
face successors, one pair at each end of the two edges. The first
switch joins a face of each graph. The second still joins distinct
faces since at least one old edge had different faces on its two
sides. Thus the face count drops by two and the connected plane
equality follows.

One can always arrange this condition by adding a fresh root $o'$
with the single additional word
$g_{o'}g_o^{-1}g_{o'}g_{o'}^{-1}$. Use the two positive occurrences
in that order and the sole negative occurrence at the new symbol.
At the old symbol insert the new negative occurrence at the end
of its negative list. Each graph gains a pendant edge and one
loop at its new end. At the split new vertex the loop becomes
parallel to the new reset edge. The extra word equates the two
roots and both the number of symbols and the number of words
increase by one.

**Theorem.** For $c(S)=n-1$, the entire group in (2) is trivial
if and only if (1) is trivial. The group assertion does not need
the nonbridge condition.

## From the squares to edge products

Read the positive slots forward along $R$ and the negative slots
backward. At $+i$ let $u_i=x_{+i}$ and $u'_i=x_{R(+i)}$ be the
before and after values. At $-i$ let $v_i=x_{R(-i)}$ and
$v'_i=x_{-i}$. Each list starts just after its reset in its reading
direction. At $r\ne o$ the initial positive and negative values are
mutual inverses, as are their two final values. Indeed the reset pair
equations are exactly those two identities. At $o$ both initial values
are one, and there is no final constraint. Use the same initial and
final value on an empty list. The remaining squares are
$$
     u_i v_i=u'_i v'_i,\qquad v_i u_{Si}=v'_i u'_{Si}.               \tag{3}
$$
Using the shifted version of (2) on the negative sites gives
$\prod_{i\in J} u_i v_i=1$. Cyclic rotation also gives
$\prod_{i\in J} v_i u_{Si}=1$.

Write $D_i=u_i^{-1}u'_i=v_i(v'_i)^{-1}$ on an $A$ edge. Along
the positive list the values change by right multiplication by
$D_i$. Along the negative list they change by left multiplication
by $D_i^{-1}$. The two reset conditions therefore give
$$
           \prod_{+i\in O_r} D_i =
           \prod_{-i\in I_r} D_i \quad(r\ne o) .                   \tag{4}
$$
This is a product around a vertex of $A$ in its specified rotation,
using the inverse at the head end. On the plane graph these data
are differences of face values, even though the root equation is
omitted. More explicitly, use a slot's before and after corners in
the chronological reading of its list, so the negative reading
runs oppositely to the rotation. At either end of edge $i$ write
$$
                    D_i=F_{\rm before}^{-1} F_{\rm after}.
$$
These are the same two faces at both ends, in this order. To
construct the $F$ values use any dual spanning tree and propagate
from one specified face. The edges off that tree form a spanning
tree on the original vertices. Indeed the complement is connected,
since a cut would give a nonempty even subgraph on the dual tree,
and its size follows from the plane equality. The vertex identities
(4) now give the remaining differences by leaf elimination ending
at $o$. This argument includes loops and parallel edges.

Consequently the before values on positive slots in row $r$
are $G_r F_{\rm before}$, and those on negative slots there are
$F_{\rm before}^{-1}G_r^{-1}$. The same $G_r$ works for both lists
because the initial corner is shared and the initial values are
mutual inverses. Thus
$$
                       u_i v_i=G_{a_i} G_{b_i}^{-1}.
$$
By (1), if $G$ is trivial these are all one. To normalize the
root multiply all $G_r$ on the right by $G_o^{-1}$.

Apply the same argument to $C$. Here the changes at positive
and negative ends are by left multiplication and inverse right
multiplication, using
$E_i=u'_{Si}u_{Si}^{-1}=(v'_i)^{-1}v_i$.
Equivalently use inverse values on both lists with edge labels
$E_i^{-1}$. We obtain
$v_i u_{Si}=K_{b_i}^{-1}K_{a_{Si}}$ for some $K_r$, after inverting
the names of the row constants if needed. The words on those
letters are just cyclic shifts of (1). It follows that all
$v_i u_{Si}=1$ as well.

## Binary rank and triviality

Setting every $W_j=1$ in multiplicative notation makes the row
values constant and gives exactly the quotient (1). For the converse
suppose (1) is trivial. We have shown that both products at each
side of (3) are one, in both equations. The group thus has only
identifications of letters up to inversion and the two individual
pins. Indeed impose those product identities at the old slots and
the two products at each reset pair. The squares and centered words
follow, and at a fixed slot one of the two letters in its square is
pinned. Any connected set of identified letters meeting no pin can
be assigned a common nonzero bit. Thus it suffices to rule out a
nonzero binary solution.

Let $M$ be the signed incidence matrix of (1) on nonroot symbols
and cycles of $S$. It is square by hypothesis and invertible modulo
two by triviality of (1). More generally **invertibility modulo two
alone excludes nonzero binary solutions of (2)**. In additive
notation $W_j=x_{Rj}-x_j$ is constant on every $P$-cycle by
the squares. Take the sums over the two rows of each nonroot
symbol and subtract. The reset contribution cancels, leaving $M$
times the vector of old cycle values. Thus these values are all
zero. The row sums force the reset values to vanish too. The $x$
values are constant on rows, the reset pairs identify opposite
rows up to inversion, and the binary equations of (1) kill the
remaining constants. This proves the theorem.

## An exact free product

In fact whenever $M$ is square and invertible modulo two the
paired group is
$$
                              G*G .                               \tag{5}
$$
There is no assumption that $G$ is trivial. We use the two
independent solutions $G_r,K_r$ of the projected equations
obtained above, normalizing $G_o=K_o=1$. They are unique from
the products in (3) by connectivity of $A,C$.

Use the corners of the cyclic lists $O_r,\operatorname{rev} I_r$.
Before and after a slot always refer to its **chronological**
order. At a positive slot use corner values $u_i,u'_i$, and at
a negative slot use $v_i^{-1},(v'_i)^{-1}$. These match at the
initial and final corners at every symbol. For the final corner at
$o$ this follows from the missing vertex equation in (4), which
was recovered by the plane argument. If one list is empty, these
two corners coincide. The corner values determine all the old
letters and both reset letters per symbol. Write $X_c$ for
the value at corner $c$. With $+$ and $-$ denoting the two slot
types, we must have
$$
       X_{+i}X_{-i}^{-1}=G_{a_i}G_{b_i}^{-1},\qquad
       X_{-i}^{-1}X_{+(Si)}=K_{b_i}^{-1}K_{a_{Si}}                 \tag{6}
$$
both for the corners before the slots and for the corners after.
The root's initial corner is one.

Form a bipartite graph $T$ with vertices the faces of $A$ and
those of $C$. Each corner $c$ at symbol $r$ gives one edge labelled
$r$, joining the two faces containing that corner. Thus $T$ has
$2(m-n+2)$ vertices and $2m$ edges. It is connected. Otherwise
give its components constant bits, zero on the component of the
initial root corner. Put these bits on the corners. At each $A$
edge the two before corners lie on a common $A$ face and the same
holds for the after corners. Likewise for $C$. Thus (6) holds with
zero right sides in additive notation. This is a nonzero binary
solution of (2) if any component has bit one, contradicting the
rank assertion.

For each $S$-cycle take two walks in $T$, one on before corners
and one on after corners. For each $i$ in order, traverse the
corner at $+i$ from the $C$ side to the $A$ side, then the corner
at $-i$ back to the $C$ side. Consecutive edges meet and these
walks close by the face observation above. Every edge of $T$
appears twice overall since a corner meets two slots, counting
multiplicities. The graph on the walks joining their occurrences
of the same edge is connected too. To see this, put bits on the
walks, equal across any shared edge. For a cycle $J$ let $d_J$
be the difference between its before and after bits. Going round
each symbol gives the row sum of $Md$ equal to zero, since
adjacent slots read the same bit at their common corner. Thus all
$d_J$ vanish. At a symbol all the incident walks therefore agree.
Connectivity of $A$ makes the bit common to every walk.

These walks suffice to integrate any transports with identity
products around them. Indeed, remove the edges of a spanning
tree of $T$ from the graph on walks. It remains connected, since
a cut supported on the removed edges would give a nonempty even
subgraph of the tree in $T$. Exactly $2(n-1)-1$ edges remain,
one fewer than the number of walks. They therefore form a tree
on the walks. Propagate values along the original spanning tree
of $T$. A leaf of the remaining tree now forces its only
unchecked transport. Repeat to obtain all the identities.

Given any two normalized solutions of (1), use two sets of face
values. For the first set require across every corner at $r$
$$
                      F_C=G_r F_A.
$$
The left multiplier on one step from $C$ to $A$ and back is
$G_{b_i}G_{a_i}^{-1}$, so the closed transport is the inverse of
a projected word. Independently require for the second set
$$
                      H_A=H_C K_r.
$$
The right multiplier on the same step is $K_{a_i}K_{b_i}^{-1}$.
Both sets thus exist by the tree argument. Normalize each at
the initial root corner, with both incident faces valued one
since the two root letters are one.

Now put $X_c=F_C H_A$ using the incident faces at each corner.
At an $A$ edge this is $G_r F_A H_A$ at each end with the same
face, and at a $C$ edge it is $F_C H_C K_r$ with the same face.
These are exactly both copies of (6). They give the squares and
both centered products by (1). The initial and final corners
provide the reset conditions. This reconstructs a solution of
(2). It is unique, since (6) propagates from a single corner
around any incident face, and $T$ is connected. The constructions
are inverse over arbitrary groups, proving (5).

## The integral factor

In fact (3) abelianizes to the statement that $u'_i-u_i$ and
$v_i-v'_i$ have one common value $w_J$ on each $S$-cycle. Introduce
these variables by one defining equation per cycle. Keep one initial
positive value $u_r$ per nonroot symbol, with the negative initial
value $-u_r$, and start both values at zero at the root. The changes
now recover every other value by unit pivots. The final reset
constraints say $Mw=0$. The centered words have exponent block
$M^t$ on the $u_r$ and some integral block on $w$. Thus for
$c(S)=n-1$ the order of the abelianization, written as zero for
infinite order, is exactly $|\det M|^2$.

When the switched comparison is connected and plane, finite
abelianization forces $c(S)=n-1$ even without assuming balance.
Fewer cycles give a free direction on $u_r$. For more cycles,
take a nonzero rational vector $w$ in the kernel of $M$.
Extend it to a vector on the $P$-cycles with zero sum at each
$R$-row, using the negatives of the total changes at the reset
cycles. This works on each nonroot pair by $Mw=0$. At the root
the two fixed-site coefficients are equal since the omitted row
of signed incidence is minus the sum of the other rows. Every
vector in this enlarged incidence kernel has equal coefficients
on the two fixed sites by summing all positive and all negative
rows separately. Hence the shifted diagonal form in
[the alternating-product determinant](alternating-products-on-paired-coset-cycles.md#an-exact-determinant-for-arbitrary-lengths-and-integers)
vanishes on the whole kernel. Its only nonzero entries are the
opposite halves at the fixed sites. The nonzero kernel therefore
gives singularity.

[Direct checks of the two gradient conventions, reset and integral factor](verify_asynchronous_activations.py)
