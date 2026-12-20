# Moving one end at a time in the positive square

The [two rotations](two-rotations-on-the-active-letters-of-the-positive-square.md)
reduce to **one plane chart and one unknown permutation**. All paths
have one, two or three moving arrows. The test uses the order of the
letters in the group. Composition of permutations is rightmost first.

## A chart with known slots

On $k$ slots take a permutation $T$. Its cycles give the cyclic lists
$$
                  \ldots,\ A_j,\ B_j,\ A_{Tj},\ B_{Tj},\ldots .
$$
Put $k$ directed edges from $B$ slots to $A$ slots. Each end has a
bit, and each slot holds at most one end of each bit. A bit-one end
comes first when both occur. Read the ends in the slot orders,
omitting empty slots. Require that the graph on the lists with these
rotations be connected and plane. Thus every list has an end. On one
list this is just a noncrossing matching in the indicated order.

For each edge from $B_b$ to $A_x$ with bits $l,r$ respectively, require
the following of an unknown permutation $Q$:
$$
       Q^r (Q T^{-1})^l Q b=x,\qquad i=(Q T^{-1})^l Q b.                  \tag{1}
$$
The middle indices $i$ must run once through the $k$ names. Give each
$Q$ arrow into $j$ the label $a_j^{-1}$ and the $T$ steps label one.
For each path in (1) impose the product of labels in traversal order.
Require the resulting group on the $k$ letters to be trivial.

Write $s$ for the number of bit-zero ends. Let $B_{k,s}$ be the maximum
number of passing $Q$ for a fixed chart, including the slot names.
With $A_{k,s}$ as in the two-rotation test,
$$
                 B_{k,s}\le 2k A_{k,s},\qquad
                 A_{k,s}\le e^{O(k)} B_{k,s}.                     \tag{2}
$$
In particular this is a universal test of the growth question.
The unknowns in a single chart share all endpoints and all path
types.

## From the two rotations to the slots

Let $P,Q$ be jointly transitive and let $l_i,r_i$ be their masks.
Write $T=PQ$. Each edge $i$ of the original bipartite graph has
a positive end at its $P$ vertex and a negative end at its $Q$ vertex.
Write $\alpha$ for the exchange of ends and $\rho$ for the rotation
given by $P,Q$. The cycles of $S=\rho\alpha$ are precisely the lists
above. In slot $A_i$ is the positive end of $i$. In slot $B_j$ is the
negative end of $Q j$.

Mark the positive end of $i$ by $r_i$ and its negative end by $l_i$.
Starting with the old positions, simultaneously move every marked
end $h$ of bit one to the position $\alpha S h$. Bit-zero ends stay
in place. The map $\alpha S$ is bijective and preserves signs. Hence
a slot has at most one moved end and one stationary end. Put the
moved one first. The two ends of $i$ now occupy
$$
               A_{Q^{r_i} i},\qquad B_{Q^{-1}P^{l_i}i}.
$$
These positions give exactly (1), since $P=T Q^{-1}$. Conversely
(1) reconstructs the endpoint move, including both masks, when each
middle index occurs once. For $l=0$ the first $Q$ arrow ends at
$i$. For $l=1$ it ends at $P i$ and the next $Q$ arrow ends at
$i$. The optional last arrow ends at $Q i$. The inverse of the
label product reads
$$
                    a_{Q i}^{r_i} a_i a_{P i}^{l_i},
$$
a cyclic shift of the positive equation. This proves exact equality
of the group tests.

## Counting cycles after the move

Write $S'$ for cyclic successor on ends in the new lists, ignoring
empty lists. Let $e$ count the empty lists. For all masks, even
when the exponent matrix is singular, one has
$$
                  c(L_P L_Q)=c(S'\alpha)+e .                      \tag{3}
$$
To check this, write $h0,h1$ for the doubled ends, and let $\alpha$
exchange mates at the same level. On these ends $E$ sends $h0$ to
$h1$ and $h1$ to $(\rho h)0$. The swaps of $J$ exchange $h1$ and
$(\rho h)0$ when **the mate** $\alpha h$ has bit one. Thus $L=JEJ$
uses exactly $L_P,L_Q$, and $c(L\alpha)=c(L_P L_Q)$ by first return
to one bank.

The action of $L\alpha$ has the following direct reading.
The state $h0$ scans slot $h$ from the start. The state $j1$
resumes immediately after the relocated end $j$, including the
case where $j$ stayed in place. On encountering any end $u$, jump
to $(\alpha u)1$. On reaching the end of a slot, advance to the
next slot at level zero.

Indeed from $h0$ the initial swap after mate exchange occurs
exactly when $u=S^{-1}\alpha h$ has bit one. The resulting
state is $(\alpha u)1$, as required for this incoming end.
Otherwise the result is $(\alpha h)1$ when $h$ stayed, and
$(S h)0$ when the slot is empty. Starting at $j1$ for stationary
$j$ gives $(S j)0$. Starting at $j1$ for a moved $j$, put
$h=\alpha S j$. The result is $(\alpha h)1$ when $h$ stayed
and $(S h)0$ otherwise. This is precisely the prescribed order
on collisions. The argument also allows $\alpha S j=j$.

The first return on level one is now $\alpha S'$. Cycles missing
level one consist exactly of scans around empty lists. This proves (3).

## Connectedness and counting

Suppose first that the original pair is transitive. Then the graph on
the old lists with the original edges is connected because
$\langle S,\alpha\rangle=\langle\rho,\alpha\rangle$. Assign a value
$w$ in any group to each list, constant on that list. For each original
edge $i$, write $u_i,v_i$ for the values at its positive and negative
end and put $a_i=u_i^{-1}v_i$. A move of the positive end takes it
from the negative list of $Q i$ to the positive list of $Q i$.
A move of the negative end takes it from the positive list of $P i$
to the negative list of $P i$. Consequently
$$
              a_{Q i}^{r_i}a_i a_{P i}^{l_i}
                         =(u'_i)^{-1}v'_i ,
$$
where primes use the new endpoints. If the new graph were disconnected,
including any empty lists, take distinct bits on two components and
constant bits on each component. The original connectedness gives a
nonzero solution to the binary equations. Thus even full binary rank
forces the new graph to be connected.

In this case (3) converts the numerical test exactly to
$c(T)+c(S'\alpha)=k+2$, the plane rotation equality. Conversely
starting with the connected chart and (1) forces the reconstructed
$P,Q$ to be transitive, since every edge in (1) lies in one orbit
of $\langle T,Q\rangle=\langle P,Q\rangle$. Thus the constructions
are inverse.

For a fixed chart the ambiguity from renaming is at most $2k$.
An automorphism of a connected rotation is determined by the image
of one end. Every list has an end, and its slot order is fixed by
the image of a slot containing one. Up to names there are only
exponentially many charts. Indeed a rooted connected plane rotation
has an exponential code by marking a spanning tree, reading its
ordered branches and pairing the remaining ends noncrossingly in
its contour. End signs and bits, membership of consecutive ends in
one slot, and counts of empty slots along the lists cost $O(k)$
more bits, using unary counts. This proves (2).

## The signed identity for one list

Suppose $T$ is full. Let $H$ be the signed crossing matrix of the
old chords, using signs $+1$ at $A$ and $-1$ at $B$. For distinct
$i,j$ sum the products of signs over occurrences of $i$ preceding
occurrences of $j$ after any cut. This is independent of the cut
and skew-symmetric, with diagonal set to zero. Let $H'$ use the
moved orders with the same signs, and set
$m_i=e_i+l_i e_{P i}+r_i e_{Q i}$ for the rows of $M$. Then
$$
                    H'=M H M^\top+M-M^\top .                       \tag{4}
$$
In particular the [one-list matrix equality](the-inverse-matrix-and-the-dual-cycles-of-positive-triples.md)
has an integral description even before checking the rank.

To prove (4), retain each original chord for its own row. Each
moved end $h$ requests an extra copy of the chord at $S h$ for
the row of $h$. At an old end $j$, order all copies as follows.

1. The requested copy arriving from the immediate predecessor of
   $j$, if present.
2. The original.
3. The copy requested at the mate $\alpha j$, if present.

The order at the other end is reversed. Thus copies of the same
chord have zero pairings, and copies of distinct chords have their
original pairings. Summing signed interactions between rows gives
$M H M^\top$, also when a row requests its own chord or requests
another chord twice.

For a moved end $h$ of row $i$, delete the original at $h$ and
its requested copy at $S h$. Their signs are opposite. The only
end strictly between them is the possible third end in slot $h$.
These short deletion intervals are disjoint. If the third end has
row $j\ne i$, the deletion changes entry $(i,j)$ by $-1$, since
that end has the same sign as the original at $h$. At a stationary
end $h$ move its third end, if present, before the original. This
has exactly the same effect. Interactions within one row never
enter an off-diagonal entry. The third ends in the two slots of
$i$ count precisely the extra requests for $i$, with multiplicity.
Adding the skew counterparts gives $M-M^\top$. The resulting ends
are exactly those in the new lists, proving (4). In particular
on one list the numerical condition holds exactly when the
new matching is noncrossing, by (3) and the one-vertex plane equality.

[Checks of the cycle identities, the noncommutative rows and signed crossings](verify_moving_positive_ends.py)
