# Paired activations over several components

Use the slots, rotations, signs and graph names $A,C$ of
[the asynchronous calculation](asynchronous-activations-on-opposite-banks.md).
Here the two graphs can each have any number of connected
components. Require each component plane and each symbol incident
with a slot. Form the bipartite graph $Q$ whose vertices are the
$A$ and $C$ components, with edge $r$ joining its containing
components $a(r),c(r)$ for each symbol $r$. Require $Q$ connected.
Pick a spanning tree $U$ of $Q$.

There are $n$ symbols, $m$ positive and $m$ negative slots, and a
permutation $S$ of the $m$ positions. The $A$ edges pair $+i,-i$,
the $C$ edges pair $+(Si),-i$. The symbol labels there are
$a_i,b_i$ at $+i,-i$, respectively. Both graphs use the same
rotation $O_r$ followed by the reverse of $I_r$, where these are
linear orders of the positive and negative slots respectively.
Write $v=|V(Q)|$. Take the presentation
$$
          G=\left\langle g_r \ \middle|\
            g_r=1\ (r\in U),\qquad
            \prod_{i\in J}^{S} g_{a_i} g_{b_i}^{-1}=1\
                                (J\text{ a cycle of }S)\right\rangle .
                                                                    \tag{1}
$$
Each word is a closed walk in $Q$, oriented with a positive
traversal from the $C$ side to the $A$ side. Write $q=c(S)$ and
$\beta=n-v+1$. Assume the signed incidence matrix $M$, with
one row per non-tree symbol and one column per word, has rank
$\beta$ over the rationals. In particular full binary rank suffices.

**Theorem.** Add the two reset slots per symbol, using
$$
 \begin{aligned}
 R &: (+r_*,O_r),\ (-r_*,\operatorname{rev} I_r),\\
 P &: +i\longmapsto -i\longmapsto +(Si).
 \end{aligned}
$$
Exchange the reset slots of each non-tree symbol and fix both
reset slots of each tree symbol. Use the
[paired square equations](letter-choices-in-the-square-relations.md)
with shift half the length on every even $P$-cycle and shifts
$1,0$ at fixed positive and negative slots, respectively. The
group is exactly
$$
                      G*G*F_{q-\beta},
$$
where $F_j$ denotes a free group of rank $j$. In particular the
balanced case $q=\beta$ has only the two copies of $G$.
For the connected comparison transfer
one can ensure that $R,PRP^{-1}$ are jointly transitive and plane
by adding one fresh symbol and one word per tree edge as specified
below. The group identification itself does not require this
modification.

## Recovering all the reset equations

At $+i$ let $u_i,u'_i$ be the values before and after that step
in forward order, and at $-i$ let $v_i,v'_i$ be the values before
and after in reverse order, as in the connected calculation.
The squares and centered words give
$$
 u_i v_i=u'_i v'_i,\qquad v_i u_{Si}=v'_i u'_{Si},\qquad
                    \prod_{i\in J}^{S} u_i v_i=1.                 \tag{2}
$$
At every symbol the two initial values are mutual inverses.
At a tree symbol both are one. The final values are mutual
inverses at every non-tree symbol.

The missing final conditions are forced. At a leaf component of
the remaining tree all but one are already known. For an $A$
component use the edge values
$D_i=u_i^{-1}u'_i=v_i(v'_i)^{-1}$. The identity of the final
product at a symbol is exactly equality of the products on
$O_r$ and $I_r$. The
[plane face argument](asynchronous-activations-on-opposite-banks.md#from-the-squares-to-edge-products)
recovers the missing identity. At a $C$ component use the same
argument with both lists of values inverted, by the second
equation of (2). Recover that condition, remove the leaf, and
continue. This also covers an empty list at a symbol, where
its initial and final values agree.

Thus we may write $X$ on the corners as in the connected case,
using $u$ on the positive side and $v^{-1}$ on the negative side.
The values at all initial corners of tree symbols are one.
In particular, both before and after the corresponding slots,
$$
       X_{+i}X_{-i}^{-1}=B_{a_i}B_{b_i}^{-1},\qquad
       X_{-i}^{-1}X_{+(Si)}=D_{b_i}'^{-1}D'_{a_{Si}}.             \tag{3}
$$
Indeed apply the same face argument separately in each component.
Here $B_r,D'_r$ are constants per symbol. The $B$ values are
determined up to right multiplication within each $A$ component,
and $D'$ up to left multiplication within each $C$ component.
Both satisfy the cycle words of (1).

## The corner graph

Take one vertex for each $A$ or $C$ face, joining incident faces
by one edge of a graph $T$ for every corner. The vertex and edge
counts are
$$
              2m-2n+2v,\qquad 2m.
$$
As in [the connected proof](asynchronous-activations-on-opposite-banks.md#an-exact-free-product),
each $S$-cycle has a before walk and an after walk. In both,
traverse the edge of $+i$ from $C$ to $A$ and the edge of $-i$
from $A$ to $C$ in $S$ order. Every edge is used twice.

Write $o$ for the number of components of $T$, and $o'$ for the
number in the graph on the walks joining the two uses of each
edge. We have $o\le o'$ since all walks sharing an edge lie in
the same component and all edges are used. Give arbitrary rational
values constant on the components of the walk graph. The after
value minus the before value per $S$-cycle lies in $\ker M$.
Indeed at a symbol sum the successive changes in values around its
cyclic list. A positive slot contributes that difference and a
negative slot contributes its negative because the chronology
runs backward there. The sum vanishes by agreement on shared
corners. If all differences vanish, the value is constant at each
symbol, then in each $A$ and $C$ component by following the slots
of a word. Connectivity of $Q$ makes it constant everywhere.
Thus $o'\le q-\beta+1$.

Delete the edges of a spanning forest of $T$ from the walk
graph. No component splits, since a cut supported on the removed
edges would give a nonempty even subgraph of the forest. The
complementary edge count therefore gives
$$
                    2\beta-2+o\ \ge\ 2q-o'.
$$
Hence $o=o'=q-\beta+1$ and the remaining walk graph is a forest.
In each component transports trivial on the displayed walks can
be integrated uniquely from one specified face by the two-tree
argument. The walk components and the components of $T$ agree.

## Multipliers at the tree symbols

Choose $r_0\in U$, with endpoints $A_0,C_0$. Given two normalized
solutions $g,k$ of (1), integrate two sets of face values
$$
              F_C=g_r F_A,\qquad H_A=H_C k_r
$$
at every corner of $r$. The closed left transport is the inverse
of a word of (1) and the closed right transport is a word of (1).
Pick an anchor corner per component $z$ of $T$, using the initial
corner of $r_0$ in its component. At the anchor set $F_C=H_A=1$
on its two incident faces. Use a free letter $w_z$ for each
component except the one containing this initial corner, where
$w_z=1$. At every corner put
$\overline X=F_C w_z H_A$ using its two incident faces.
These values give (3) with $B=g,D'=k$, since the middle letter
is the same on any two corners sharing a face.

For each $C$ component choose a left multiplier $L_C$ and for
each $A$ component a right multiplier $J_A$, using
$$
                  X=L_{c(r)}\overline X J_{a(r)}.                \tag{4}
$$
Solve $X=1$ at the initial corners of all $r\in U$ from
$L_{C_0}=1$. Each tree step determines exactly one new multiplier.
In particular $J_{A_0}=1$.

The sides in (4) matter. At an $A$ edge the **right** multipliers
cancel, giving the first product in (3) with
$B_r=L_{c(r)}g_r$. The left multipliers therefore telescope
along the word at the intervening $C$ vertices. At a $C$ edge the
left multipliers cancel and the second product in (3) is obtained
with $D'_r=k_r J_{a(r)}$. The right multipliers telescope at the
intervening $A$ vertices. This verifies (2) and all the reset
conditions.

Conversely read any $B,D'$ as in (3). Normalize them on the tree
by writing
$$
      B_r=L_{c(r)}g_r N_{a(r)},\qquad
      D'_r=M_{c(r)} k_r J_{a(r)} .
$$
Require $g_r=k_r=1$ on $U$ and $L_{C_0}=J_{A_0}=1$. Solving
the two tree systems for $L,N$ and $M,J$ gives unique values.
The arbitrary factors originally allowed in $B,D'$ affect only
$N,M$. The normalized letters $g,k$ solve (1), since all the
vertex factors cancel on the walks. Undoing (4) recovers the
normalized corner products and gives $\overline X=1$ at the
initial corner of $r_0$. Read $w_z$ at each anchor. The products
determine all normalized corners from these values, since they
propagate around every face in the component. Thus both the face
construction and the multipliers are recovered. This proves the
free product isomorphism by inverse substitutions over arbitrary
groups. For connected $A,C$ there is only one tree symbol and
both multipliers in (4) are one. At $q=n-1$ this is exactly the
previous calculation.

## Which words are redundant in the projected group?

Join the components of $T$ by one edge per word of (1), between
the components of its before and after walks. This graph is
connected by the same constant-value argument. Omit the words of
any spanning tree of this graph. The remaining $\beta$ words
imply all the others in (1), even over nonabelian groups.
Indeed, at a leaf component all walks but one have trivial
transport for the corner labels $g_r$ from $C$ to $A$ and their
inverses from $A$ to $C$. Integrate on a spanning tree of the
component and check the remaining edges by pruning its
complementary tree of walks toward the omitted walk. All
transports are now differences, proving the missing word. Delete
the leaf and repeat. This assertion concerns (1) alone. Removing
slots from the activated data may change the local components.

## Ensuring a connected plane comparison

Before switching any reset pairs, the comparison graph has the
$v$ plane components obtained from the original $A,C$ components
by splitting each symbol into positive and negative lists joined
by the reset edge. Implement the tree switches in any order.
They always join previously distinct components. As in the
[one-switch argument](asynchronous-activations-on-opposite-banks.md#the-comparison-action),
the resulting component is connected and plane provided at least
one of the two exchanged edges was not a bridge at that step.

The following preparation ensures this condition. For each
$r\in U$ introduce a new symbol $r'$ and one word
$$
                     g_{r'} g_r^{-1} g_{r'} g_{r'}^{-1}.
$$
Put the two new positive occurrences at $r'$ in the displayed
order and the unique negative occurrence there in its own list.
At $r$ append the new negative occurrence to $I_r$. Both graphs
gain a pendant edge and a loop at its new endpoint. In each split
graph that loop is parallel to the new reset edge. Use the tree of
new symbols $r'$ instead of $U$. Each old symbol $r$ is identified
with its new copy by the added word, preserving (1), its balance
and its full rank. The protected parallel edges are never
exchanged, so all the required switches are available.

The inverse costs a finite mark per slot for roles and types.
Given the activated signs and reset marks, the two lists and
the walk permutation are read from $R,P$. Delete the marked
additions and read the original tree from the old endpoints of
the marked words.

## Allowing arbitrary cyclic orders in the walk input

This extends to bipartite walks with the
[common occurrence orders](a-single-walk-group-in-the-three-layer-action.md)
without a separation of signs. For a symbol with $d$ cyclically
ordered occurrences make $d$ distinct parallel symbols
$r_1,\ldots,r_d$, using one for each occurrence in order. Add
the $d-1$ two-letter words $g_{r_i}g_{r_{i+1}}^{-1}$. At both
ends this replaces one vertex of the local rotation by a path
with the same ordered stubs. To specify the rotations, take a
path with all stubs on the same side in their original order.
Contracting the path gives the original cyclic list, so the two
local graphs remain connected and plane. Use identical orders
at the two ends. Every new symbol occurs at most three times.
Thus its cyclic list has all occurrences of either sign together
cyclically and can be cut into $O_r,\operatorname{rev} I_r$.
This works also for a single occurrence.

The added words identify all copies, and one copy replaces the
old tree symbol when needed. Balance and full rational rank are
preserved by these unit eliminations. The number of positions
remains linear in the original total walk length. Marking the
two-letter additions restores the inputs by contraction. In
particular the free product theorem applies to arbitrary
bipartite walks with full rational rank.

[Direct checks of the multipliers, corners and comparisons](verify_paired_component_multipliers.py)
