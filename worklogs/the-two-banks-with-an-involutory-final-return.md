# The two banks with an involutory final return

Work on two copies of $I$, where $|I|=2m$ and $m\ge1$. Products
of permutations act rightmost first. Take a full cycle $P$ on $I$
and a perfect matching $E\le P$. The prefix condition means
$c(E P^{-1})=m+1$. Define
$$
 R(i,b)=(i,1-b),\qquad
 T(i,0)=(P i,0),\qquad T(i,1)=(E i,1).
$$
The [fixed quartet](two-fixed-prefixes-for-the-unrestricted-sphere-count.md)
is the case of adjacent pairs $E$. Consider a moving permutation
$q$ exchanging banks, with $Tq$ an involution. Write
$$
 q(i,0)=(U i,1),\quad q(i,1)=(V i,0),\qquad
 P V E U=1,\quad W=V U,\quad F=U^{-1}E U.
$$
Thus $W F=P^{-1}$ and $V$ is determined by $U$.
Take one positive relation on every cycle of $q,Rq,Tq$, in
its actual order. Denote this group by $J$.

**Theorem.** Finite abelianization of $J$ implies
$$
 F\le P,\qquad o=o(U,V)=o(U,EVE),\qquad
 c(U)+c(V)=m-1+2o.                                            \tag{1}
$$
Here $o(S,H)$ denotes the number of joint orbits.
In particular, both $(U,V)$ and $(U,EVE)$ are plane on each
orbit with product convention for the face permutation.
For $F\le P$, the graph with vertices the $W$ cycles and edges
the $F$ pairs is a tree, and $J$ is exactly
$$
      x_i=x_{F i},\qquad
      \mathcal W(U),\quad \mathcal W(W^{-1}U),                  \tag{2}
$$
where $\mathcal W$ takes one positive word per cycle on the
$x$ letters. Under (1) there is a further exact description.
Let $[j]$ denote the $W$ cycle of $j$. Give each $W$ cycle a
letter $z$, pinning one such letter in each joint orbit of
$U,W$. Use one equation per $F$ pair:
$$
 z_{[F i]} z_{[i]}^{-1}
       =z_{[U F i]} z_{[U i]}^{-1}.                            \tag{3}
$$
In particular, $o=1$ always gives a nontrivial binary
character. The two cases $J=1$ and $J=C_2$ both suffice for a
sphere lower bound. At fixed $P,E$, one can first specify $F$
in $O(m)$ bits and only has to count $U$ conjugating $F$ to
$E$, subject to (1) and the group test.

## The rank comparison without a transitivity assumption on the two smaller pairs

Use the cycle indicator spaces of the three permutations
$q,Rq,Tq$ over the rationals. Their dimensions sum to
$c(W)+c(U)+c(V)+2m$. The dimensions of the pair intersections
are
$$
 o=o(U,V),\qquad o'=o(U,EVE),\qquad 1 .
$$
Indeed, for $q,Rq$ the identifications between banks are given
by $R$ and the moves in one bank generate $U,V$. For $Rq,Tq$,
identify the banks by $EU$, the first-to-second move of $Tq$.
The permutations on the first bank become $U,U^{-1}EVEU$.
The last pair $q,Tq$ generates $T$ and is transitive by the
full $P$ and the bank exchange.

Insert a vector in a pair intersection with opposite signs
in its two spaces. The resulting subspace of the kernel of
summation has dimension $o+o'$ since the kernel of these
insertions consists of one common vector in the triple
intersection, with consistent cyclic signs. Finite abelianization
means full rank $4m$ for summation. Hence
$$
 c(U)+c(V)+c(W)\ge 2m+o+o'.
$$
The permutation Euler inequalities give
$$
 c(U)+c(V)+c(W)\le2m+2o,\qquad
 c(U)+c(V)+(m+1)\le2m+2o',
$$
using $c(U E V E)=c(P^{-1}E)=m+1$. Thus $o\ge o'$ and
$c(W)\ge m+1+o-o'$. The full product $WF$ gives
$c(W)\le m+1$. All inequalities are equalities and
$c(W)=c(P^{-1}F)=m+1$ gives $F\le P$.

## The exact words

Write $x_i,y_i$ for the two banks. The $Tq$ pairs give
$y_j=x_{U^{-1}E j}^{-1}$. Thus $q$ reads the factors
$x_i x_{F i}^{-1}$ in $W$ order. For $F\le P$ there are $m+1$
vertices in the graph of $W$ cycles joined by the $m$ pairs
of $F$. The graph is connected by $WF=P^{-1}$ and therefore
a tree. Each leaf equation identifies the two letters of its
edge, after which the opposite factor can be deleted from
the other word. This is equivalent to $x_i=x_{F i}$ everywhere.
Now $y_j=x_{U^{-1}j}^{-1}$, so $Rq$ reads $\mathcal W(U)$ and,
after inverting its private words and relabelling their sites,
$\mathcal W(U^{-1} V^{-1} U)=\mathcal W(W^{-1}U)$. This proves
(2).

Under (1), set $B=W^{-1}U$. In the graph of $W$ cycles direct
an edge $i$ from $[i]$ to $[Ui]=[Bi]$. Each orbit is connected
in this graph. The two word lists in (2) are equivalent to
$$
                      x_i=z_{[i]}^{-1}z_{[Ui]}
$$
for the pinned $z$ above. For a direct proof, in each orbit
solve for $z$ on a spanning tree. Replace $x_i$ by
$z_{[i]} x_i z_{[Ui]}^{-1}$, conjugating each word and
trivializing the tree letters. The other edges give a tree in
the incidence graph of $U,B$ cycles. Indeed, the edge count
in each orbit is correct by the first plane equality, since
$c(B)=c(V)$ also on each orbit. For connectedness, let values
on $U,B$ cycles agree across each edge outside the first tree.
Their differences at sites have zero divergence on the first
graph, as each of the two lists is made of directed circuits.
These differences are supported on a tree and hence vanish.
The full incidence graph of $U,B$ is connected on the orbit,
so all values coincide. This proves connectedness after
discarding the first tree as well. Leaf equations on the second
tree kill all remaining letters. Conversely, all word products
telescope on the displayed differences. The two substitutions
are inverse with the chosen pins. The extra equalities
$x_i=x_{F i}$ now give exactly (3).

For $o=1$ the $m$ equations in (3) have $m$ unpinned letters.
The sum of the equations in binary abelianization vanishes
because the two sides each use all $2m$ indices once, the
second in $U$ order. This gives the asserted character. The
$E$ edges on the $W$ cycles need not form a tree.

## Counting the choices

The pair $R,T$ is transitive. The three matching anchor
$1,R^{-1},T^{-1}$ is plane by
$$
 c(R)+c(T)+c(RT^{-1})=2m+(m+1)+(m+1)=4m+2.
$$
Thus [the three-list calculation](three-positive-cycle-systems-from-complementary-packet-transports.md#exact-factorization-over-the-common-orbits)
identifies $J$ with the filled stabilizer after adding $q$.
Consequently the number of choices of $U$ with $J=1$ is at
most $48\cdot4m\,S_{8m}$. With $J=C_2$ the number is at most
$48\cdot8m\cdot4m\,S_{16m}$. Indeed, take the double lift
given by the kernel of the quotient to $C_2$. Every first
return acts trivially in the quotient. Thus it lifts at the
same period on both sheets, and its lifts kill the whole
kernel, since conjugating by both coset representatives is
included. From the unmarked sphere there are at most 48
choices of colours and shores. The deck involution of the
named action is determined by the image of one of the $8m$
sites. Quotienting by it recovers the downstairs action.
In either case fixing the original $R,T$ requires at most
$4m$ choices by transitivity. Then $q$ recovers $U$.

There is also a bound using just the number $r$ of $E$ pairs
whose two sites are on distinct $W$ cycles. At fixed $P,E,F$
the number of choices satisfying (1) is at most
$$
                         C^m r!
$$
for an absolute $C$. Record the anonymous plane pair $U,W^{-1}$
with $O(m)$ bits, listing components with a root and using
a spanning tree, contour slots and noncrossing pairs in each.
Mark the $2r$ sites of nonloop $E$ pairs and give their matching
in at most $2^r r!$ ways. All other $E$ pairs are noncrossing on
their respective $W$ cycles. Indeed $W=P^{-1}F$ lies below
$P^{-1}$ since $|W|=m-1$ and $|W^{-1}P^{-1}|=m$, so each
$W$ cycle has the induced $P^{-1}$ order. These remaining
matchings cost $O(m)$ bits. Recover $F=U^{-1} E U$ and
$P=(WF)^{-1}$, and then name the full cycle at a cost of at
most $2m$ choices.

[Checks of the two orbit counts, rank comparisons and exact words](verify_bank_exchange.py)
cover all choices through $m=3$ and a reproducible sample at
$m=4$. For every case satisfying (1) through $m=3$, the
verifier compares all assignments to the noncommutative group
$S_3$ in (2) and (3), including substitution back into the
original three lists.
