# Two folded orders for a matching of odd and even positions

Use the path $0,1,\ldots,d$ for odd $d$. Let $f$ be **any** matching
between even and odd positions with $f(0)=d$. Thus there are
$((d-1)/2)!$ possible inputs. Put one generator $Z_v$ at each
position and pin $Z_0=1$.

Here are two lists of positions. The first reads
$$
                    0,1,\ldots,d-1,d,d-1,\ldots,1,
$$
and the second reads the same list with $f$ applied. Regard the
two visits to an interior position as distinct, including when
choosing their order of use. For each matched pair of interior
positions choose whether to exchange visits under $f$, using the
same choice in both directions. This specifies an involution
$\alpha$ on visit indices, from each position to its mate on the
path. Let $U$ exchange the visits at each interior position and
fix the unique visits to the endpoints. It commutes with $\alpha$.

## Slots and test

At each visit in each list use two blocks in order. Each block has
four slots. Between lists pair the slots by these rules, always
reversing the four slot indices.

* First block at $i$ to first block at $\alpha i$.
* Second block at $i$ to second block at $U\alpha i$.

Thus paired slots carry the same generator. A slot can be replaced
by a list of any length, possibly zero. Use the same length and
**the reverse order** in its paired slot. Retain only the expanded
occurrences. Let $l$ denote their total in one list.

Choose an independent noncrossing perfect matching in each expanded
cyclic list. Identify corresponding occurrences between lists.
On each alternating cycle read the letters with alternating
exponents $+1,-1$, starting by following the first matching.
Impose the word equal to one. Write $K(d,l)$ for the number of
different $f$ admitting choices making this group trivial. There
is an absolute $C$ with
$$
                    K(d,l)\le C^{d+l} S_{160d+4l}.                 \tag{1}
$$
Conversely, for $n=N+1$ and $d=16n+3$,
$$
                      S_N\le C^N\sum_{l=0}^{3d} K(d,l).           \tag{3}
$$
Consequently the unrestricted growth question is equivalent to
whether $d^{-1}\log(1+\sum_{l\le 3d} K(d,l))$ is unbounded.
Only a bounded number of slots per block is needed before expansion.
The opposite choices of visit are available independently at the
two ends through the two types of block. The order of slots within
each block still matters.

The [reflected clock](one-perfect-matching-on-the-reflected-clock.md)
uses a parity-preserving matching with specified component sizes
against a fixed reflection. Here the matching exchanges the
parities. The [direct product criterion](direct-product-generation-on-the-schreier-graph-of-any-matching.md)
allows arbitrary matchings, with word labels on two copies of a
free group and a joint generation test. The present test uses one
pinned presentation and two noncrossing matchings. The alternating
words agree in convention with the
[neutral list calculation](signed-words-between-two-orders-with-neutral-letters.md).

## Indexing the two orders

Use rightmost-first notation and denote the full cyclic shift of
the visit list by $L$. Put $\pi=LU$. This pairs visits across each
edge of the path, using one pair per edge. Indeed in coordinates
$0,\ldots,2d-1$ on the visits it sends $i$ to $1-i$. Its chords
are noncrossing. The cycles of $U=\pi L$ are precisely the
positions of the path. Define
$$
                        \beta=L\alpha\pi .
$$
This is an involution, since $L=\pi U$ and $U,\alpha$ commute.
The three involutions $\alpha,\beta,\pi$ exchange even and odd
positions and are fixed-point-free. In particular
$$
                  L=\beta\pi\alpha,\qquad
                  U=\alpha\pi\beta\pi=\pi\beta\pi\alpha .
$$

To compare with the [reflection construction](square-roots-of-a-reflection-with-a-full-commutator.md),
identify the two parity classes by $\alpha$ and write
$\beta=\mu_\rho,\ \pi=\mu_\sigma$.
Then $U$ has the same involution $F$ on both classes, with a
single fixed site on each. By the last identity
$F=\sigma^{-1}\rho\sigma^{-1}$.
Thus $B=\sigma^{-1}F\sigma$ satisfies $\rho=\sigma^2 B$.
The square of $L$ on one class is $BF$, a full cycle. This
includes arbitrary $\sigma$ with $B,\sigma B\sigma^{-1}$ forming
a path. There is no restriction on the order of $\sigma$ here.

## A graph with two sheets

On $4d$ names $a_i,b_i$, indexed by the $2d$ visits, take
$$
 p(a_i)=b_i,\quad p(b_i)=a_{\pi i},\qquad
 H(a_i)=a_{\alpha i},\quad H(b_i)=b_{\beta i}.
$$
Use letters $x_j,y_j$ for all names $j$. Begin with the words
$x_j y_j^{-1}$, the products of $x$ on $p$ cycles and of $y$
on $H$ cycles in forward order. Lift both copies of every word
to the two sheets 0 and 1, each letter changing sheets. All words
have even length. Write $x_j^s,y_j^s$ for the edges **from** sheet
$s$, where the superscript denotes the sheet.

At either sheet write $Q_j,P_j$ for the incoming and outgoing
$x_j$ ends and $S_j,R_j$ for the corresponding $y_j$ ends.
The local graph has just one circuit
$$
 Q_j,\ S_j,\ R_{Hj},\ P_{Hj},\ Q_{p^{-1}Hj},\ldots .
$$
Indeed $p^{-1}H$ returns to the $a$ names by $L$. Grouping
consecutive ends along the circuit gives, at visit $i$,
$$
 \underbrace{Q_{b_{\beta i}},S_{b_{\beta i}},R_{b_i},P_{b_i}}_{B_i},
 \qquad
 \underbrace{Q_{a_i},S_{a_i},R_{a_{\alpha i}},P_{a_{\alpha i}}}_{A_i}.
                                                                    \tag{2}
$$
The opposite ends of the four edges at $A_i$ are at $A_{\alpha i}$
on the other sheet, in reverse block order. Likewise $B_i$ goes
to $B_{\beta i}$. Regroup (2) into $A_i,B_{L i}$. Since
$L^{-1}\beta L=U\alpha$, this is exactly the block correspondence
in the test.

There are two gaps at each end on each sheet. Call the one from
the preceding circuit edge to the next the first gap and call
the reverse the second. For each physical edge the preceding
and next circuit occurrences occur in opposite order at its
two ends. For example $Q$ sees the $p$ occurrence then the link,
and $P$ sees the link then the $p$ occurrence. Hence to keep
opposite rotations, use the same type of gap at both ends and
reverse the order inside that gap. In particular the order of
expanded occurrences along the displayed circuit direction
reverses between the two sheets.
Each pair of gaps gives one side of the circuit at each sheet.
Noncrossing turns on either side split circuits and preserve the
plane count, independently of the other side.

## Using one pair of gaps

On the first side at both sheets
add both lifts of each word
$$
                             x_{b_i} x_{a_{\pi i}}.
$$
At each sheet there is one turn between $Q_{b_i}$ and $P_{a_{\pi i}}$,
which are adjacent on the circuit. The other turns join
$Q_{a_{\pi i}}$ to $P_{b_i}$. These have the noncrossing order
of the $\pi$ pairs. More precisely $P_{b_i}$ immediately precedes
$Q_{a_i}$, and for each pair of visits the two corresponding
chords are nested. All turns at that sheet are thus simultaneously
noncrossing. This leaves the other two sides empty.

Use the links to replace $y$ by $x$. Write $z_j=x_j^1$.
The $H$ products give $x_j^0=z_{Hj}^{-1}$. The new equations
on the two sheets now say
$$
                z_{b_i}=z_{a_{\alpha\pi i}},\qquad
                z_{b_{\beta i}}=z_{a_{\pi i}} .
$$
The $p$ products are concatenations of the length-two words up to
cyclic start. Eliminating the $b$ letters leaves exactly
$z_{a_i}=z_{a_{Ui}}$, with no other relations. Before pinning a
tree there is one free letter $Z_v$ per position $v$, namely
$z_{a_i}$ for a visit there. In particular
$z_{b_{\beta L i}}=z_{a_{\pi L i}}=z_{a_{Ui}}$.

## The other two sides and the count

Orient every physical edge from sheet 1 to sheet 0, inverting
its letter if needed. At sheet 0 the four ends in $A_i$ all read
$z_{a_i}$ in this orientation, and the four in $B_{L i}$ all
read $z_{b_{\beta L i}}$. Thus every slot has exactly its assigned
$Z_v$. Choose an $x^1$ edge for position zero as the tree, giving
the one pin. Install the two expanded matchings on the remaining
sides. Each slot correspondence uses an actual edge between sheets.
The walks alternate between sheets, so their products are
precisely the alternating words of the test, up to cyclic starts
and inversion. This proves equality of the two presentations.

Writing $m=4d$, the original lifted lists have length $8m$ in
total, and the additional length-two words have total length
$2m$. The two expanded matchings add $l$ occurrences, one per
paired slot. The [signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
therefore gives $S_{160d+4l}$ with at most 48 readings.

For recovery mark the original lifted lists and their types. The
deck symmetry is needed only on those lists. It preserves the
turn and edge occurrence pairings and can be fixed by the image
of one slot, since the original two circuits are connected through
the edges and all original end degrees are two. Take the quotient
and orient and name the two types of arrows. The links then
identify the indices of $x,y$, and the original products give
$p,H$. Mark the two types of names $a,b$, recovering the three
matchings by the formulas above. Starting $L$ at the visit to
position zero recovers the numbered path and the original $f$
from $\alpha$. All marks use a bounded number of bits per
occurrence, and the linear choice counts are absorbed in the
exponential. This proves (1).

[Verification of both sides and the group reduction](verify_folded_orders.py)

## The converse with two copies of a permutation

Use the [three-occurrence extraction](three-occurrences-per-variable-in-the-free-mother.md)
with $n=N+1$. It gives two cyclic lists with $2n$ positions.
Each position has a neutral block of slots, then a triple only in
the first list at a source and only in the second at a target.
There are $n$ sources and $n$ targets. There are $b\le3n$ neutral
slots per list, identified in order, and the triples are identified
in order by a permutation from sources to targets. Each list has a
noncrossing matching and the alternating words, with neutral terms
erased, give the trivial group. For a fixed template we will
recover the permutation from $f$ alone.

Write $R(u)=d-u$. **Reverse the entire second expanded list**
and begin it at the visit to $d$. This leaves noncrossing unchanged.
Number its path positions in this new order from 0 through $d$
and back. Position $u$ on the first path now transfers to
$g(u)=Rf(u)$ on the second. Within corresponding physical slots
the order of expansion now agrees. At a given visit the two
blocks are in order first, second on the first list and second,
first on the reversed list.

Arrange the $8n$ interior positions on the left of the path as
$2n$ groups
$$
                        L_j,\ M_j,\ R_j,\ V_j
                  \qquad(1\le j\le 2n),
$$
so $V_j$ is position $4j$. Use two more interior positions in
the middle, then the mirror under $R$ of the first $8n$ positions.
On the first half let $g$ send source $V$ positions to target
$V$ positions by the given permutation, and target $V$ positions
to source $V$ positions in increasing order. Use $R g^{-1} R$
from this half on the mirror half. Fix every other position.
Then $f=Rg$ is a matching between the two parities exchanging the
endpoints, and it determines the input permutation.

Call the visits in increasing path order forward and those in
decreasing order backward. For an interior position the choice
of visits allows any pair of traversal directions, one in each
list. The block available depends on the choice of $\alpha$.
Use the bit $e_u=0$ if the first block at $u$ transfers between
like traversals, and $e_u=1$ otherwise. This is an arbitrary bit
common to $u,f(u)$. With 0 for forward, 1 for backward, a transfer
from direction $a$ to direction $b'$ uses block
$a+b'+e_u$ modulo two, numbering the blocks 0 and 1. This follows
from the exchange of visits in the second block. At the endpoints
the single visit suffices.

### Forward visits

On the first half use $M_j$ for the neutral slots at $j$ and $V_j$
for its triple when present. Use forward visits on both lists.
The source and target triples correspond by $g$. On the mirror
half use a copy of the same template with the lists exchanged
and both read backwards, also reversing each individual block of
slots. This uses exactly the inverse registration conjugated by $R$.
Put each required block of occurrences into a single physical
slot. The matchings fit in disjoint intervals. The two sets of
active variables on the first list are the source positions and
the mirrors of target positions.

### Pinning all other positions

An equality between two positions uses one occurrence at each
position and matches the two in both lists. This gives the
corresponding two-letter relation. Call all positions except the
$V$ positions and their mirrors neutral, including $0,d$. Call
the unoccupied $V$ positions and unoccupied mirrors in the first
list dummy. In the second list their images under $g$ are precisely
the unused $V$ and mirrored $V$ positions there, in the same order.

Join position zero and all dummy positions in increasing order by
equalities, using both backward traversals. Also join all neutral
positions in increasing order by equalities. For two consecutively
numbered neutrals use both backward traversals. Where two successive
neutrals enclose one $V$ or mirrored $V$, cross that gap on the
backward traversal of the list having an active triple there and
on the forward traversal of the other list. Thus no triple lies
inside such a short chord, and no backward dummy slot lies inside
it either.

Here is a choice of the bits ensuring that the edges at each
intervening neutral block have the required order. For the
crossing of a gap between $u$ and $u+2$ write $a=1$ if the first
list has the triple there and $a=0$ otherwise. Set
$$
                         e_u=a,\qquad e_{u+2}=1-a.
$$
No two such gaps share an endpoint. The mirror gap exchanges
the two lists, so these prescriptions agree at $f$ mates.
Use zero elsewhere. At $u$ on the backward traversal the edge
through the gap must precede the other tie there. If $a=1$, it
uses block 0 on the first list and the other tie uses block 1.
If $a=0$, it uses block 1 on the reversed second list, ahead
of block 0. At $u+2$ the order is reversed in the required way.
On the forward traversal neither endpoint contains template data,
which are confined to the middle positions $M_j$ and the active
positions. Where two ties use the same backward slot put them
in their noncrossing order, identical in both lists. This includes
the ties from zero to the first neutral and the first dummy.

Consequently the backward ties are two paths with all the short
neutral edges between consecutive dummy positions or outside their
range. In particular they are noncrossing. On the forward traversal
the added short edges enclose no template occurrences, so the
two prescribed matchings still fit. The two endpoint positions
carry no template data.

All neutral and dummy letters now equal $Z_0=1$. After the
substitution the remaining relators give two disjoint copies of
the prescribed trivial group. There are $2(3n+b)$ template
occurrences per list, $d-4n$ neutral equalities and $2n$ dummy
equalities. Thus
$$
             l=2(3n+b)+2(d-2n)=2d+2n+2b\le3d .
$$
Applying the first bound in the three-occurrence extraction to
the maximizing template proves (3).
