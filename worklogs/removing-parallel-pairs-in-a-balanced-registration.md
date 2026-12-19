# Removing parallel pairs of trivalent vertices in a balanced registration

In the [two-star test](two-stars-and-transposition-in-the-four-block-mother.md),
fix $A,B$ of type $3^g2^h$. Count the $W$ with $W A W^{-1}=B$,
$c(W)=g+h$ and the trivial group. Suppose $s$ triples of $A$ share
two slots with triples of $B$. Then the count is at most
$$
                          \exp(O(g+h))\, (g-s)! .                  \tag{1}
$$
The constant is absolute. The relative positions of the shared
slots in the two triples need not agree. In particular, when
$g-s=O((g+h)/\log(g+2))$, the count is at most exponential.

The same bound with $h=0$ holds directly for a **signed** balanced
registration on a fixed cubic graph with $2g$ vertices and $s$
pairs of vertices joined by two edges. The proof allows even
arbitrary bijections of the three incident slots at a paired
registration. The freedom of the auxiliary bijections matters for
parallel edges that do not bound a face.

## The signed model

Use a connected graph with three ports at each vertex and an edge
pairing on all the ports. A registration pairs the vertices and
joins corresponding ports of each pair by three links, its **gate**.
The circuits alternate graph edges and gate links. Choose a direction
for each gate. Traversing it contributes its letter in this direction
and the inverse letter in reverse. Use the cyclic words along the
circuits as relators on the gate letters. Reversing a gate changes
the choice of generator. The hypothesis is that there are $g$
circuits and the presented group is trivial. Thus the signed exponent
matrix is square and unimodular.

A dimer will mean two vertices $u,v$ joined by exactly two graph
edges. The dimers are pairwise disjoint. Call their internal ports
$a,b$ at each end, registered by name along the two graph edges.
Call the remaining port $c$ at both ends. There are two different
ways in which paths will use a dimer. In the graph one can go
through its two external ports. In the registration one can use
the correspondence $a\leftrightarrow a$, $b\leftrightarrow b$,
$c\leftrightarrow c$ between its vertices.

## Removing a dimer with different gates

Suppose $u,v$ belong to different gates. Remove both vertices,
joining their two external graph ends into a single edge. Register
the former mates of $u,v$ to each other, composing their old
bijections through the dimer correspondence. The resulting graph
is connected, allowing a loop as the joined edge.

The two $c$ ports were on distinct circuits. Indeed add the two
gate incidence rows modulo two. Each internal graph edge contributes
to both rows in the same circuit and cancels. The result is the
sum of the two unit vectors of the $c$ circuits. It cannot vanish
by the rank hypothesis. The surgery merges these two circuits,
leaving every other circuit intact up to shortening. The two internal
graph edges now give the two corresponding through passages at the
new gate. The third passage there and the new graph edge reconnect
the two old circuits. Thus the number of circuits drops by one.

The signed group is unchanged. Direct one old gate toward $u$ with
letter $x$, and the other away from $v$ with letter $y$. Each
internal passage reads $xy$ or its inverse. Change generators to
$x,z=xy$. Direct the two exceptional circuits to use respectively
the $x$ crossing at $u.c$ and the $y$ crossing at $v.c$ positively.
Their relators become
$$
                          x L,\qquad x^{-1}z M ,
$$
where $L,M$ and all other relators now use only $z$ and the other
gates. Eliminating $x$ leaves $zML$, exactly the merged circuit
up to starting point. This also proves the reverse implication for
an insertion splitting one circuit into two.

In the positive notation, take triples $(a,b,c)$ of $A$ and
$(a,b,d)$ of $B$ in the displayed orders. When the gates are
different this operation identifies the connector names $c,d$,
deletes $a,b$, and composes the two positive correspondences. On
$W$ it swaps the outgoing arrows at $c,d$ and then suppresses
$d,a,b$ by first return, keeping $c$ for the merged name.

## Which gates remain

On the vertices draw only the registration pairing and the dimer
pairs. This graph is a union of alternating paths and cycles,
including cycles of two parallel links. Mark one dimer in each
cycle. Remove every unmarked dimer as above. Throughout, different
gates meet the next unmarked dimer, since the auxiliary operation
only shortens an alternating path or a cycle still containing a
marked dimer. The surviving marked dimers each register their two
vertices to each other. There is no choice of partner there.
The $2(g-s)$ vertices outside all original dimers can be paired in
at most $(2(g-s)-1)!!$ ways, with the empty choice counted once.
The marks and all surviving gate bijections cost $\exp(O(g))$.
The bound applies to any specified subset of dimers as well.

For an oriented plane graph call a dimer facial if the two
internal edges bound a digon. In that case its three-port
correspondence reverses the rotations. If all gates reverse
rotations, every contraction of a facial dimer keeps this property.
In particular there is **no closed alternating cycle consisting of
gates and facial dimers** in a pass. Otherwise shorten just that cycle
until one of its dimers registers to itself. The surviving gate
relative to the dimer correspondence is a cyclic permutation of
the three ports. Identity gives two unit circuits on the same letter.
A nontrivial three-cycle gives three consecutive crossings in the
same direction along the passage between the two external ports.
In the latter case its incidence row vanishes modulo three. Both
contradict unimodularity. These arguments still work if the last
two vertices are joined by a third graph edge. For a nonfacial
pair the correspondence can preserve the rotations. The marked
representatives avoid any assumption about this case.

## Recovering the two orders of the removed dimers

There is a possible factorial cost left. The removed dimers have
positions on the graph edges and, separately, positions in the
composed gates. The following record identifies the two lists.

Fix names of the graph, ports and internal edges. After marking,
the graph with its shortened edges is known. Decorate each shortened
edge with a mark per removed dimer in its original graph order.
The graph alone determines the identity at every such mark.
Choose a canonical direction on each surviving gate. Record the
number of removed dimers along its alternating path in that
direction. Here a path whose ends are on a marked dimer is read
with the marked dimer link left out. The list of nonnegative
lengths costs $O(g)$ bits by unary coding. Record the local
bijections along each path using temporary port names $a,b,c$
at its still anonymous dimer positions. At each such position one
bit specifies which of the two physical vertices will be first
after the dimer is identified. Internal edges can be ordered by
the fixed names. There are only $O(g)$ local choices from alphabets
of bounded size.

Follow the three strands of each composed gate. At every anonymous
position put a second kind of mark on just the strand using the
$c$ correspondence there. The recorded bijections determine that
strand even when it changes between successive positions.
We now have two sets of marks on the shortened circuits, in
known cyclic orders. Each restored dimer pairs one graph mark
with one gate mark. Cut the two passages at these marks and join
crosswise, using the external graph ends at the respective $c$
ports of the dimer. The other two gate passages simply follow the
internal edges as before. This description uses distinct cut points
even for consecutive marks on the same edge or strand. Thus the
switches for a prescribed pairing may be made in any order.

If $t$ dimers were removed, restoration increases the circuit
count by $t$. Each switch increases it by at most one, so every
switch splits a circuit. In particular the two marks of each pair
lie on one original shortened circuit, by doing their switch first.
Two pairs there cannot interlace, since performing one split would
leave the other pair on different circuits. A noncrossing matching
on the marks of each circuit therefore records the missing
correspondence. The product of the Catalan counts is at most $4^t$.
This determines all the former registration paths in the fixed
graph. As $(2r-1)!!\le 2^r r!$ for $r=g-s$, the signed bound follows.

## Returning to the two stars

In the positive chart the graph has one edge per slot, joining
its $A$ and $B$ vertices, with rotations $A,B^{-1}$. The positive
gate labels read along $W$ present the trivial group by the
[transposition theorem](two-stars-and-transposition-in-the-four-block-mother.md#transposing-the-two-cycle-systems).
Apply [bivalent suppression](removing-all-bivalent-generators-from-native-sphere-sewings.md).
This gives a fixed connected signed cubic graph, and for each
surviving registration at most $4^h$ positive completions.
Here the resulting circuit count is exactly $g$. One way to see
this is to use binary independence of the $h$ bivalent gate rows.
Each joins two distinct circuits and these $h$ links form a forest.
Replacing each bivalent gate by continuations through the two
individual bivalent vertices merges the two circuits. The forest
condition keeps every successive merge between distinct circuits.

The original pairs of parallel edges between triples persist.
A third edge between the same two trivalent vertices would exhaust
the entire connected graph. In this two-vertex case one circuit
requires a three-cycle relative to the three graph edges, giving
the sole relator $x^{\pm3}$, impossible in a pass. We thus have
at least the specified $s$ disjoint dimers, proving (1). The
argument uses the cubic graph only after the bivalent vertices
have been suppressed. The bound therefore also uses any additional
dimers exposed by that suppression.

[Checks of signed elimination, the two lists of marks and circuit recovery](verify_balanced_parallel_pairs.py)
