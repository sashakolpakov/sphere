# Torsion in the cubic commutator mother

Let $a,b$ be positive multiples of three. Write
$$
 G=\langle p,t\mid p^a=t^b=f^3=1\rangle,\qquad f=p^{-1}tpt^{-1}.
$$
Every element of finite order is conjugate to a power of $p,t$
or $f$. The following proof uses words, permutation cycle counts
and the norm of an element of prime order.

## Three permutation modules

Write $V=G/\langle p\rangle\sqcup G/\langle t\rangle$,
$D=G/\langle f\rangle$. Use the following sequence of left
$G$ modules over the integers, always with finite support.
$$
  0\longrightarrow\mathbb Z[D]\overset{\delta}{\longrightarrow}
  \mathbb Z[G]\overset{\partial}{\longrightarrow}
  \mathbb Z[V]\overset{\epsilon}{\longrightarrow}\mathbb Z
  \longrightarrow0 .                                             \tag{1}
$$
Use one edge named $g$ from $g\langle p\rangle$ to
$g\langle t\rangle$. The maps $\partial,\epsilon$ are terminal
minus initial vertex and augmentation. The graph is connected.
Consecutive edges can be read as multiplying on the right by a
power of the generator for the intervening vertex.

A basis vector of $D$ gives a list of twelve edges, starting
at $g$ traversed backwards and making the twelve successive
turns in $(p^{-1}tpt^{-1})^3$. The last turn restores the first
edge. Set $\delta$ equal to the signed sum of the traversals.
Moving the starting edge by $f$ rotates by four places. All
twelve edges are distinct. The four residues have distinct
images in $C_a\times C_b$ after cancelling the starting element,
and $f$ has order exactly three. For the latter, map $p,t$ to
$I+E_{12},I+E_{23}$ over the field of three elements. The image
of $f$ is $I-E_{13}$.

These lists normally generate the based group of walks modulo
backtracking, using all access paths. Indeed start a closed walk
at a chosen edge midpoint and record its turns. Their product
is the identity in $G$. In the free product $C_a*C_b$ that
word is a product of conjugates of $f^3$ and its inverse.
Reading each turn from midpoint to midpoint respects multiplication
within a factor up to backtracking, so the factorization gives
the claimed generation. This proves exactness at $\mathbb Z[G]$
by taking signed edge counts. The other maps to the right are
exact by connectivity. It remains to check injectivity.

## A cancellation argument for the twelve-edge lists

Suppose a nonzero signed combination of lists has zero edge
sum. Use either orientation of the lists and regard their
multiplicities as positive. With a common base vertex and access
paths, the product of the corresponding loops belongs to the
commutator subgroup of the free group of walks. Indeed signed
counts on edges outside a spanning tree give its abelianization.
Multiply the product by commutators to make it the identity.
Expand both entries of each added commutator into based lists
using normal generation above. The additional lists have net
coefficient zero at every member of $D$.

We now have a word of edge traversals reducing to the empty
word by backtracking. It consists of twelve-edge lists with
their access paths and reversed access paths. Its cyclic order
admits a noncrossing pairing of inverse occurrences by successive
cancellations. In a pairing of cyclic lists denote their joint
rotation by $R$ and the pairing involution by $J$. We use just
the equality
$$
          c(R)-c(J)+c(RJ)=2o(R,J),                               \tag{2}
$$
where $o$ counts joint orbits. The initial single list satisfies
(2) by the noncrossing pairing.


Here are the operations on (2), allowing repeated names and
arbitrary access paths.

* Joining two different lists along a paired edge deletes its
  two slots and concatenates the remaining strings at the gaps.
  This preserves equality in either direction. It decreases both
  the number of lists and the number of edges by one and just
  shortens the $RJ$ cycles. An isolated edge can be discarded
  as a component. The inverse allows separating off any consecutive
  string of slots onto a new list with a joining edge.
* Deleting a paired edge and its slots preserves equality on
  every remaining component. Keep empty vertices temporarily,
  each counting as one vertex and one circuit.
  Removing an edge changes the circuit count by one in either
  direction by cutting and reconnecting the two visits. If its
  removal separates components, the two visits were in the
  same circuit since it was the only connection. The circuit
  count then increases by one. Otherwise a decrease is forced
  by the cycle inequality $c(R)-c(J)+c(RJ)\le 2o(R,J)$.
* If two inverse occurrences are in the same cyclic list,
  remove them, separating the two intervening strings as
  separate lists, and pair their former partners with each
  other if necessary. To see this, separate off both strings
  by the first operation, then delete the two joining edges.
  The two designated occurrences are now alone together.
  Suppress this list of length two by joining along one incident
  edge, or discard a component if they were matched to each
  other. The partners, when present, are inverse traversals.

Use the last operation on corresponding outward and return
steps of the access paths, from the outside in. We obtain (2)
on just the oriented twelve-edge lists. If two distinct lists
have a matched edge and agree in inverse order starting there,
remove both. In fact join along that edge, then repeatedly remove
the resulting mirrored inverse slots by the last operation.
The two lists come from the same member of $D$ with opposite
signs. To see uniqueness, the turns on a list in the forward
and reversed readings have four-periodic sequences
$$
        (p^{-1},t,p,t^{-1}),\qquad (t,p^{-1},t^{-1},p).
$$
The eight cyclically consecutive ordered pairs of turns in these
sequences are distinct. Hence a directed three-edge subword
determines the reading and its phase modulo four, and then the
edge names determine the coset in $D$. Thus the cancellation
preserves the original nonzero signed combination.

When these cancellations stop, let $L>0$ be the number of
remaining lists. There are no circuits of length one in $RJ$,
since consecutive edges differ. A circuit of length two pairs
two consecutive slots against two oppositely ordered slots on
a different list. Two consecutive such corners on the same
list would give three edges matched in reverse order on the
same other list. By the uniqueness just proved, the two lists
could still be cancelled. Thus at most six of the twelve corners
per list occur in circuits of length two. It follows that
$$
           c(RJ)\le \frac{6L}{2}+\frac{6L}{3}=5L .
$$
Since $c(R)=L$ and $c(J)=6L$, this contradicts (2). This proves
injectivity in (1).

## Fixed basis elements

Let $h\in G$ have prime order $l$, and write $U=h-1$ and
$N=1+h+\cdots+h^{l-1}$. In each permutation module of (1),
$\ker N=\operatorname{im}U$, by taking successive differences
on each orbit. In the edge module $\ker U=\operatorname{im}N$
as well, since the action on edges is free. In the other two
modules an invariant vector in the image of $N$ must have
coefficients divisible by $l$ at all fixed basis elements.

If there is a fixed vertex, it is unique. For two distinct fixed
vertices let $w$ have boundary their difference. Then
$Uw=\delta r$ and $Nr=0$ by injectivity. Write $r=Us$.
Now $w-\delta s$ is an invariant edge vector and hence a norm.
Its boundary has coefficients $1,-1$ at the fixed vertices,
a contradiction.

Suppose no vertex is fixed. If no element of $D$ is fixed
either, take a vertex $v$ and choose $w$ with $\partial w=Uv$.
Then $Nw=\delta r$ and $Ur=0$, so $r=Ns$. Write
$w-\delta s=Uz$. It follows that $v-\partial z$ is invariant
of augmentation one, impossible since every vertex orbit has
size $l$.

Finally there is at most one fixed element of $D$. For any
such basis vector $r$ write $\delta r=Nw$ and
$\partial w=Uv$. If there are two, take an integer linear
combination of the two equations with coefficients not both
divisible by $l$, so the combined $v$ has augmentation divisible
by $l$. Subtract a multiple of the norm of a vertex to make
its augmentation zero. Write $v=\partial z$. Then $w-Uz$
is a cycle, say $\delta s$, and $\delta r=N\delta s$ for
the combined $r$. Injectivity implies $r=Ns$, a contradiction.

If there is both a fixed vertex and a fixed $r$ in $D$,
the same argument with this one $r$ applies. Subtract a
multiple of the fixed vertex to give $v$ augmentation zero,
again obtaining $r=Ns$. Thus there is exactly one fixed basis
element across $V$ and $D$.

For any nonidentity element of finite order take a power of
prime order. The original element commutes with this power.
It therefore fixes its unique fixed vertex if there is one,
and otherwise its unique fixed element of $D$. The stabilizers
are exactly the conjugates of the three indicated cyclic groups,
which proves the assertion.
