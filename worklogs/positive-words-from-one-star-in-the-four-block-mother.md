# Positive words from one star in the four-block mother

Use rightmost-first products throughout. Take a circle of $d$ slots
partitioned into $k$ consecutive lists, each of length two to five.
The first slot of a list is its **root**. Its slots all carry the
same letter and different lists have different letters. Let $Q$
cycle each list forwards, let $X$ cycle the roots forwards and fix
all other slots, and put $S=XQ$, the given circle.

Choose a forward noncrossing partition of $S$ into packets with
the same multiset of lengths as the lists. Match lists to packets
of equal lengths and send each list in cyclic order to its packet,
allowing every cyclic offset. This gives a permutation $H$ of slots.
Use these tests.

1. Every $H$ cycle meets a root.
2. The first return $C$ on roots is a noncrossing partial matching
   in $X$. Only roots of lists of length three can be paired. In a
   pair, the two walks to the next root have lengths one and two
   in some order.
3. Read one positive word from each root by following $H$, starting
   at the root and stopping just before the next root. Require the
   presentation with these $k$ words on the $k$ letters to give
   the trivial group.

Let $B_d$ count such data up to simultaneous renaming. The circle,
the roots and $H$ determine the rest. We have
$$
                   B_d\le 192 S_{8d}.
$$
Conversely every contracted four-colour input with $n$ black names
passing the sphere test is recovered with $O(n)$ bits from such a
record with $d\le15n-10$. Thus unbounded $\log(1+B_d)/d$ is
equivalent to the unrestricted lower-bound goal by the
[contracted reduction](one-colour-sphere-switch-action.md).
For a lower construction one can fix the two partitions and vary
only the bijections and offsets. Both partitions together have
exponential inventory, and fixing an origin on the circle costs at
most $d$ choices. This is a reduction. It supplies no superexponential
estimate for the passing bijections.

## From the lists to a subgroup

Apply the [general four-block lift](a-universal-four-block-quotient-with-one-full-return.md#the-lift-and-its-returns)
with $P=H^{-1}$. That source uses left-to-right products, so its
$Q'$ here is $H Q H^{-1}$. This is the forward packet permutation.
We have $c(Q)+c(X)=d+1$ and $c((Q')^{-1}S)=c(X)$.
The pair $P,X$ is transitive since every walk reaches the root cycle.
Suppressing the slots off the roots gives
$$
        c(P)=c(C),\qquad c(XP)=c(X|_{\rm roots}\, C^{-1}).
$$
Here $C$ acts on just the $k$ roots. The plane equality follows
because $C$ is noncrossing in $X|_{\rm roots}$.

The group test in the lift gives one potential $g_i$ per $X$ cycle
and requires
$$
                  h_i=g_i g_{H i}^{-1},\qquad h_i=h_{Q i}.
$$
Normalize the common root potential to one. Each $h_i$ is now
a letter attached to its list. Multiplying along any of the walks
in test 3 gives one by telescoping. Conversely $g_{H i}=h_i^{-1}g_i$
recovers every potential and the words guarantee the root values.
This identifies the presentations over arbitrary groups. The
[fibre reading](a-universal-four-block-quotient-with-one-full-return.md#recovering-the-fibre)
gives at most four projections and 48 unmarked readings, with
$4d$ names on the fine action.

## Balanced input from the three positive phases

Use the [positive presentation](one-colour-sphere-switch-action.md#the-full-positive-presentation-in-the-rooted-anchor)
on $n$ names of a contracted four-colour input. Its three permutations
$F_i$ have positive cycle words. The turn graph has source vertices
$O_s$ and target vertices $I_s$ and one edge $O_s I_{F_i s}$ for
each $i,s$. Its rotations are chronological at the sources and
reverse chronological at the targets. This is the connected plane
three-colour anchor. Equivalently the differences are transitive
together and their three transposition lengths sum to $2n-2$.

Contraction at the other colours says that each two phases act
transitively together. The
[individual cycle argument](individual-cycle-thinning-in-the-commutator-mother.md#the-exact-forest-test)
therefore has three gap vertices. There are $n+2$ positive words
since the rank is $n$ and the dependencies have dimension two.
Deleting any two words in different phases gives the same group
with $n$ remaining independent binary rows.

Choose the deletions so the remaining words connect all the names.
In the connected bipartite incidence graph of the cycles of two
phases, with one edge per name, take a leaf of a spanning tree.
Delete the corresponding cycle and any cycle of the third phase.
The remaining vertices in the first graph are still connected and
each edge has a remaining end. The retained words therefore connect
all names. The retained turn graph is connected by
[the rank test](individual-cycle-thinning-in-the-commutator-mother.md#the-retained-permutations).
Indeed a component colouring gives a solution
$x_s=f(O_s)+f(I_s)$ to all binary rows, forcing $f(O_s)=f(I_s)$.
It is plane by restriction. We retain $D$ occurrences with
$2n-1\le D\le3n-2$.

It suffices to recover the retained cyclic words with each occurrence
coloured by its phase. Their turn graph and its rotations then
follow. Insert the omitted edges into the corners of this connected
plane graph by a list of stub counts, colours and a noncrossing
pairing in each face. There are $O(n)$ corners and stubs, so this
costs $O(n)$ bits by compositions and the Catalan bound. This
recovers all three permutations.

## A tree on sources and targets

Below one may start with any such balanced connected presentation.
A slot means one occurrence, at once an incoming end at $I_s$
and an outgoing end at $O_s$ for the same name $s$. For a permutation
$q$ cycling the words the turn edge at slot $i$ goes to the incoming
end of $q i$. Write $p$ for the cyclic slot orders of the names.
The source rotations are $p$ and the target rotations are $p^{-1}$.

Mark one occurrence per word so that every name is marked once.
This exists by the determinant expansion of the binary row matrix.
Call an edge marked if its **arrival** is marked. Cut each marked
edge into two stubs. A source stub has type $+$ and a target stub
has type $-$. We will arrange that the uncut graph is a tree and
that the contour of this tree is a concatenation of $+,-$ pairs.
Use the given vertex rotations when tracing the contour. A stub
is passed locally without crossing to its mate.

### Moving the marks

At the chosen occurrence of each $x$ replace $x$ by
$x_1\,y\,x_2$, where subscripts on $x$ distinguish occurrences
only. Add the row $y\,x_3$ with $y$ fresh. Mark the first $y$
and $x_3$. This preserves the group since $y=x^{-1}$. In the
name rotation $p$, replace the old occurrence by
$(x_1,x_3,x_2)$ in this order. The two $y$ slots have only one
cyclic order.

All old turn edges survive uncut. The uncut additions are pendant
edges from $O_x$ to $I_y$ and from $O_y$ to $I_x$. At the source,
the stub on $x_1$ is followed by the pendant edge on $x_3$,
where one meets the target stub at $I_y$. At the target the reversed
order goes from the old arrival $x_1$ along the pendant edge on
$x_2$ and then to the stub on $x_3$. The pendant visits $O_y$
and its source stub. Thus each pendant contributes a consecutive
$+,-$ pair belonging to a single cut edge.

### Cutting the excess

Choose a spanning tree of the original turn graph, leaving
$e=D-2n+1$ excess edges. At each such edge insert a new letter $a$
between the two occurrences joined by that edge. Also add the
following rows in their displayed order, marking the first slot
of each. The three names are private to the edge.
$$
                        a,\qquad b c,\qquad c a b b .
$$
These force $a=1$, $c=b^{-1}$ and then $b=1$. Write the name
orders as follows, with the three new rows numbered 1 to 3.
$$
   a=(\text{inserted},1,3),\qquad
   b=(2,3_{\rm first},3_{\rm last}),\qquad c=(2,3).
$$
The old endpoints are now attached to different trees of new
vertices. In the notation $O,I$ of the turn graph the uncut
branches are
$$
  O_{\rm old}-I_a-O_c,\qquad
  I_{\rm old}-O_a-I_b-O_b,\qquad O_b-I_c .
$$
Thus the graph left uncut is a tree. The following lists record the
stub order at the two old ends. Subscripts name the **arrival** of
the original marked edge.
$$
\begin{array}{c|l}
 O_{\rm old}& +_b,-_a\\
 I_{\rm old}& +_a,-_b,\ +_c,-_c
\end{array}
$$
For example at $I_a$ one enters through the inserted occurrence
and turns to row 3 in reverse order. This reaches $O_c$, where
the arrow in row 2 goes to the marked $b$. Returning to $I_a$
one sees the row 1 stub. At $O_a$ the first stub is from row 1,
then the row 3 arrow enters $I_b$. The reverse order there reaches
the marked $b$ before going to $O_b$, where the last $b$ in row 3
precedes the visit to $I_c$.

## Closing the tree

There is now one marked slot per word and one per name. Use them
as the roots, and let $X$ cycle them in the order of the negative
stubs around the tree, fixing all other slots. Use $Q=p$.
Close each positive stub to the immediately following negative
stub. Relative to the old destinations this amounts to the
permutation $C$ interchanging the marked $a,b$ at each excess
edge, and fixing the other roots. The chords of $C$ are noncrossing
in $X$. Indeed their ends are at the two visits where the old
excess edge left the original tree. In the original plane graph
those pairs are noncrossing in the spanning tree contour, and
each visit has just been replaced by a local string of stubs.

With $q$ cycling the expanded words set $H=C q$, extending $C$
by the identity off the roots. Its root walks give the expanded
words exactly. The nontrivial pairs have lengths one and two,
and both lists have size three.

Here is the packet order check. Joining consecutive $+,-$ stubs
cuts off disjoint empty intervals in the tree contour. The corner
immediately **after** each negative stub in the target rotation
is still on the common remaining face, in the order $X$. Insert
a central vertex there with one spoke to each target in that
corner. The central rotation of spokes is $X^{-1}$ since the
face and the new vertex run oppositely. Contract the spokes.
The resulting target rotation lists the names in reverse root
order, and within each name follows $Q^{-1}$ starting just after
its marked slot and ending with that slot. Thus it is exactly
$(XQ)^{-1}$ on the target slots. The source rotations, read on
the same target slots, form $H Q H^{-1}$. The graph is connected
plane with one target vertex, so these are forward noncrossing
packets on $XQ$.

## Cost and inverse

The number of root letters and the number of slots are
$$
         k=2n+3e,\qquad d=D+4n+8e\le15n-10 .
$$
Old names gained two slots each, each new $y$ has two, and the
last three private names have three, three and two. Hence all
list lengths lie in the asserted range. To recover the retained
words, mark the original slots only, using $x_2$ for the expanded
occurrence, and give them the original phase colours. Read the
root walks, discard all other slots and omit empty words. This
undoes both operations without any ordering of the insertions.
The earlier plane completion recovers the entire input, proving
the claimed exponential reading cost.

[Checker for the two rotations, the inverse and the signed four-block lift](verify_positive_star_paths.py)
