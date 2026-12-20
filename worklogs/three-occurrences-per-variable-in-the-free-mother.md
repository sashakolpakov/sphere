# Three occurrences per variable suffice in the free mother

A single permutation between two lists of triples captures the
unrestricted growth question. The two noncrossing matchings can
be fixed before the permutation is chosen. The proof uses the
modular coset table in one direction and the six returns
in $F(t,p,q)$ in the other.

## The finite sum

Take $2n$ positions in one cyclic order with an origin. Designate
$n$ positions as sources and $n$ as targets. In the gap immediately
before each position take a block of between zero and six neutral
slots. Require at most $3n$ neutral slots in total.
Use two copies of this list.

* At a source add three slots in the first copy only. At a target
  add three slots in the second copy only.
* On each expanded list fix a noncrossing perfect matching.
  Identify the neutral slots in the two copies in their given
  order, block by block.

This fixes the template $D$. Number the sources and targets
separately in order. For $\sigma\in S_n$, identify the three slots
of source $i$ with those of target $\sigma(i)$ in order. They
carry the same variable $y_i$. This gives two fixed-point-free
involutions $p_*,q_*$ on one set of slots, now depending on
$\sigma$. On each alternating component start with a $q_*$ step,
use alternating signs starting positive on the visited slots,
read the word once and erase all neutral terms. Let $G(D,\sigma)$
be the group on the $n$ variables with these words as relations.
Put
$$
      K_n=\max_D\ \sum_{\sigma\in S_n}
                    {\bf1}\{G(D,\sigma)=1\}.
$$
There is no restriction on the consecutive positions of a letter
apart from its single block of three slots in each list. There is
no further orbit test or cycle count to impose on the varying
permutation.

With natural logarithms and an absolute constant $C$,
$$
   S_N \le C^N K_{N+1},\qquad
   K_n\le 48(16n)\max_{26n\le j\le32n} S_j .                 \tag{1}
$$
In particular the following conditions are equivalent.
$$
 \limsup_N \frac{\log(1+S_N)}{N}=\infty,\qquad
 \limsup_n \frac{\log(1+K_n)}{n}=\infty .
$$
By Stirling, the second condition is also that
$n(\max_D \Pr_{\sigma\in S_n}[G(D,\sigma)=1])^{1/n}$
is unbounded for a uniform permutation. In the first inequality
one may restrict to the templates constructed below.

## From a permutation to a subgroup

Use the [signed word construction](signed-words-between-two-orders-with-neutral-letters.md)
with $s=2n$ neutral symbols, one per gap. At each position one
of the two lists is empty and the other contains just one variable.
With $b$ the total number of neutral slots, use
$$
              d=3n+b,\qquad M=2(2n)+6n+d=13n+b.
$$
The first returns of $t,p,q,pt,qt,qp^{-1}$ in the constructed
coset action of degree $M$ give exactly $G(D,\sigma)$ as the
remaining group. For fixed $D$ the list sizes are fixed,
and choosing one occurrence recovers $\sigma$ from the action.
Thus $13n\le M\le16n$ and the second inequality in (1) follows.

## From the modular action to triples

Use the [contracted modular table](contracting-the-modular-coset-tree-before-counting-pairings.md#cubic-planar-graphs-and-the-exact-three-occurrence-test)
for an arbitrary input of size $N$. Recall the relevant permutations.
The mother is $C_\infty*S_3$, with $K=CB$ the rotation in triples,
$P=A^{-1}C$ the involution pairing their ports within components
and $C$ the involution pairing triples with reverse cyclic order.
The $N$ components of $(P,K)$ are copies of the complete graph
on four vertices with its plane rotation. Choose a spanning tree
on these components using $N-1$ pairs of triples. The record has
$n=2N-(N-1)=N+1$ remaining pairs.

A tree join deletes its two matched vertices and joins their
incident links using the given reverse-cyclic bijection of ports.
The remaining graph is trivalent on $2n$ vertices, paired by $C$.
In permutation language its link involution is the first return
of $P^{-1}C_T$ to the remaining ports, where $C_T$ equals $C$
on the tree and fixes all other ports. Each step through a deleted
pair follows exactly the two spliced links.

The cited subgroup calculation gives a trivial presentation.
Use a variable for each remaining pair. Choose one end as source
and the other as target. Follow links alternately with crossings
of the matched ports, recording the variable on each crossing
positively from source to target and negatively in reverse.
Read each alternating circuit once. Each variable occurs three
times, and we retain the occurrences even if letters cancel.

A rooted ordered tree with four vertex names at each original
component and one of three reverse-cyclic identifications at
each tree join costs $O(N)$ bits. One may also give the choice
of source or target and starting port at each remaining vertex
for $O(n)$ bits in all. The tree determines the link involution
and the cyclic order at every vertex before any free pairs
are registered. The tree record together with the missing pairs
and their port bijections recovers the original modular table.

## A common cycle for all the free ends

At the root name the four vertices of the complete graph so
they have the following cyclic neighbour lists in order
$0,1,2,3$.
$$
              (1,2,3),\ (0,3,2),\ (0,1,3),\ (0,2,1).
$$
Each new component has one of the two orientations of these
lists. The tree splices pair opposite orders, relabelling the
three neighbours by the given port bijection. All remaining
vertices retain their cyclic port orders.

Starting from the root, adding a new site along one tree edge
replaces one vertex by a triangle. Each of its three vertices
inherits one old external link and has two new triangle links.
Maintain a cyclic list of the current vertices with links between
successive terms. Each vertex also has a third link, called its
chord. Give each chord one of two marks, first or second, so that
the chords of each mark are noncrossing in the list. Use the
convention that the cyclic order at a vertex is
$$
 (\text{predecessor},\text{chord},\text{successor})
 \quad\text{for the first mark}
$$
and reversed for the second. At the root use $0,1,2,3$ and the
two different marks on the diagonals, chosen to realize the
prescribed cyclic orders.

Replace a vertex by the three new vertices in the order inheriting
its predecessor link, chord and successor link respectively.
Keep the mark of the old chord, now at the middle vertex. The
two outside vertices have a new chord between them. Give it
the opposite mark. It encloses just the middle vertex and hence
cannot cross another chord of that mark. The cyclic orders are
the specified ones. For example call the old colour $a$ and
the three neighbours in the displayed first-mark order $b,c,d$.
The new triangle gives orders $(a,c,d),(b,a,d),(c,a,b)$ at
$b,c,d$ by this rule. These are exactly the lists at the site
whose order at $a$ is $(b,d,c)$. The other case reverses the
orders. This proves the assertion inductively.

## Putting all three slots in the required copy

Initially put two slots at each vertex in the first copy for
the predecessor and successor, in that order. Join the successor
slot to the next predecessor slot. For a chord of the first mark
insert its slot between them. For a chord of the second mark
place its slot in the second copy. Pair chord slots according
to their links. The two matchings are noncrossing. At each vertex
the first list followed by the reversed second list is precisely
the prescribed cyclic port order.

The following operation preserves noncrossing. Move the first
remaining port of a vertex in one copy to the first position
at that vertex in the other copy. Put a new neutral slot in
both copies immediately before the vertex's current ports, after
any previously inserted neutral slots on this side of that
vertex. In the old copy the neutral slot takes over the matching
partner of the moved port. In the new copy pair the neutral slot
to the moved port, now its immediate neighbour. One may likewise
move the last port to the last position, inserting the neutral
slot immediately after the ports. These operations preserve
the cyclic order above. Tracing the two new matching links
through the shared neutral slot recovers the previous link.

Use the first copy for the source and the second for the target
of every matched pair. Within each pair choose the end with
more slots in the first copy to be source, breaking ties
arbitrarily. At the source there are either zero or one slots to
move. Move a lone second-copy slot to the front of the first
list. Use the resulting linear order of the three source slots.
At the target require the matched ports in exactly that linear
order in the second copy. This is possible since the given
bijection reverses the cyclic orders.

At most three moves at each vertex realize the required list.
If $k$ ports are in the wrong copy, moving all of them over
by moving $j$ from the front and $k-j$ from the back permits
$k+1$ consecutive cyclic starting positions. For $k=2,3$ these
include all three choices. For $k=0,1$ first collect the ports,
then rotate once in either direction if needed. To rotate, move
the first port out and bring it back at the last position, or
vice versa. Thus each gap has at most six neutral slots from
its two ends. If a source needed a move, both ends started
with two ports in the first copy, so the target needs only two
moves. Otherwise the source costs zero. Thus the total is at most
$3n$.

Finally pair the sources and targets by the remaining pairs.
The three occurrences match in order. Tracing the alternating
components suppresses the inserted neutral steps and follows
exactly the old links. An occurrence entered from the first
copy is traversed positively, one entered from the second
negatively. This is the sign convention of the signed words,
up to the harmless choice of direction on a component. Hence
the group passes. The tree record, the source and starting port choices and
$\sigma$ recover every free pair and therefore the original modular action.
Summing over tree records proves the first inequality of (1).

## Removing the neutral slots from the cost

In the template, before choosing a permutation, follow the links
of the two matchings through all neutral slot identifications.
Discard closed components consisting only of neutral slots.
The result pairs up all $6n$ ports of the $2n$ positions. Give
the three ports at each source their listed cyclic order and
those at each target the reverse. This rotation is plane.
Indeed the two noncrossing pairings can be read on the two
sides of their common cyclic order with the neutral positions
aligned. Joining through those positions and grouping consecutive
triples preserves the two opposite rotations.

For a fixed template where this graph is connected one has the
sharper bound
$$
       \#\{\sigma:G(D,\sigma)=1\}\ \le\ 48(6n) S_{12n}.             \tag{2}
$$
Apply the [one-vertex walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles).
The $n$ matched position pairs are loop letters, each with its
three occurrences. The paired ports give exactly the turns,
and the opposite cyclic orders on the two ends of each loop
are the required orders. After the transfer there are at most
48 readings of this system including the rotations at the
ends. To identify the unpaired graph with the fixed template,
name the image of one port. Link reversal and cyclic successor
determine the rest by connectivity, even for loops or repeated
links. Thus there are at most $6n$ readings of $\sigma$ per
system. This proves (2). All templates made from the modular
action are connected, since replacing a vertex by a triangle
preserves connectivity.

The [checker](verify_three_occurrence_transfer.py) compares the
signed cyclic words with the original two-colour first returns on four-involution
tables, which use the same complete-graph tree splices,
retaining multiplicities and order. It also verifies the two
noncrossing matchings and the recovery of the free edges.
