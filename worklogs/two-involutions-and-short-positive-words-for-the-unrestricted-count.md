# Two involutions and short positive words for the unrestricted count

Use the [commuting mother](all-finite-quotients-of-the-commuting-register-mother.md)
$\Gamma=\langle r,s,v\mid sv=vs\rangle$. In its transitive actions
we can restrict to
$$
                    v=s^{-1},\quad s^4=1,\quad r^6=1
$$
as permutations and still get an equivalent growth problem.
We will even exclude cycles of length six for $r$ and fixed sites
of $s$. These are conditions on the cosets. The stabilizer quotient
uses the full mother.

Here is the resulting problem in the coordinates of
[one conjugator](one-conjugator-and-two-positive-words-in-the-commuting-mother.md).
Fix $h,p,K$ on $d$ names. Require

* $h,p$ are conjugate involutions, allowing fixed sites and the identity,
* $\langle h,p,K\rangle$ is transitive,
* $|h|+|p|+|K|+|p h K|=2d-2$ in transposition length.

Vary $A$ subject to $A p=h A$ and put $B=A K^{-1}$.
Both $A$ and $B$ must have all cycles of length at most three.
Use one generator per $h$ cycle. Impose the positive words in
forward order around all cycles of $A,B$, reading the generator
at each visited name. Count $A$ if these words present the
trivial group. Each generator occurs twice or four times in total.

Let $J_d$ be the maximum count for a single fixed choice of
$h,p,K$. Then for an absolute $C$,
$$
 S_N\le C^N \max_{d\le192N} J_d,\qquad
 J_d\le 1152\,d\,54^{12d} S_{2592d}.                             \tag{1}
$$
The second bound follows directly from the conjugator theorem,
including at most $d$ simultaneous centralizers of the fixed
data. We prove the first. Only the pairings between cycles of
the same length can contribute more than linear bits. Before
the short-cycle and word tests there are
$2^t t!(d-2t)!$ conjugators if $h$ has $t$ pairs.

## From the flag mother to a minimal list of walks

Use the [flag dictionary](pure-triple-origamis-encode-sphere-triangulations.md#a-four-colour-construction-with-no-fixed-sheets).
An input gives a connected bipartite Schreier graph with four
named matchings, $n=12N$ names per shore. It is recoverable up
to isomorphism from this graph. In the based graph group the six
families of alternating two-colour returns normally generate.
We work with any four-colour graph with this property.

For each three-colour subset take its connected components.
Make a graph on these $q$ components, one edge per alternating
return joining the two components containing it. This graph
is connected. At each site the four local components are distinct
by their colour sets and span a complete graph. Adjacent sites
share three of these components.

Let $f$ be the number of alternating returns. A three-colour
component with $k$ black sites has at most $k+2$ returns, by
identifying along one matching and applying the two-permutation
cycle inequality. Summing gives $2f\le4n+2q$. Conversely the
$4n$ edges on $2n$ sites give free rank $2n+1$. Over the binary
field the returns in each three-colour component sum to zero
since every edge there occurs twice. The dependencies so obtained
have rank $q-1$, the incidence rank of the connected graph above.
Thus $f\ge 2n+q$ and all the component inequalities are equalities.

Delete the $q-1$ returns corresponding to a spanning tree of
the component graph. The remaining $2n+1$ returns still normally
generate. In a three-colour component all but any one return
force that one. To check this, label edges in an arbitrary group
and normalize a spanning tree. The graph on its $k+2$ return
words joining the two occurrences of each edge is connected
since the three returns at each site are mutually adjacent.
Deleting the normalized edges keeps it connected, as any cut
on the tree would give a nonempty even subgraph of that tree.
There remain $3k-(2k-1)=k+1$ edges. Solve the words at the
leaves of this second tree toward the omitted word. All labels
become one. Now restore the deleted returns in order from
the leaves of the component tree.

## Make every walk positive

At each site form a graph of turns. Its four vertices are the
incident colours, and each visit of a retained walk joins the two
colours it uses. Originally this was $K_4$. The deleted edges,
replaced by their opposite edges in $K_4$, form a forest since
they belong to the component tree. The retained graph is
connected. Indeed any cut in $K_4$ contains a three-edge star
or a four-edge cut between pairs, and either would give a cycle
on taking opposite edges. In particular every colour still occurs.

Fix the same cyclic orders at both shores. At colour $i$ use
increasing order of the other three colours for even $i$ and
decreasing for odd $i$. These orders on $K_4$ have four circuits
under edge reversal followed by a turn to the next neighbour,
each of length three. Thus vertices minus edges plus circuits
equals two. The equality persists after the deletions. In fact
the two circuits incident to a deleted edge are the two triangles
indexed by the missing colours, and the deleted edges form a
forest on these circuit names. Erasing each edge splices two
distinct circuits, in any order.

Direct each retained walk from black to white on its lesser
colour and back on its greater colour. If an edge is used in
both directions, give it two opposite arrows and add their
two-step walk. Otherwise keep the one used direction. Only
colours 1 and 2 can require both, so at most $2n$ new walks
are needed. The positive products along the walks still give
the trivial based group since each new word just makes the two
labels inverse. There is still one walk per unit of graph cycle
rank.

The orders at a split colour are obtained by splitting its cyclic
list into the two nonempty direction classes and appending the
new two-step occurrence to each list. This is possible since
there are at most three entries. Both ends of each arrow have
the same order of occurrences. In each turn graph this replaces
one vertex by two joined by one edge. Contracting that edge
splices back the two lists, preserving the number of circuits,
so the equality and connectivity persist. Every arrow is now
used at most three times.

## Reduce all walks to lengths two and four

Split a walk of length $2k\ge6$ after three steps, writing it as
$UV$. Insert two new opposite arrows $e,f$ between the cut sites
and replace the walk by
$$
                           Ue,\quad Vf,\quad ef .
$$
The sites lie on opposite shores. Each new arrow occurs twice.
Eliminating its label and the inverse label recovers exactly the
old relation, and the graph cycle rank and walk count both
increase by two. At either endpoint a single turn is replaced by
a path of length three with new internal vertices of degree two.
Thus the turn graph stays connected with the same circuit count
and equality. The orders on the new arrows are unique.

For each original retained walk this takes $\max(0,k-2)$ cuts.
The sum of $k$ over these walks is at most $6n$ by summing over
the six unordered pairs of colours, and there are $2n+1$ walks.
Hence fewer than $4n$ cuts are needed. The total number $2d$
of arrow occurrences is at most
$$
                     12n+2(2n)+4(4n)=32n .
$$

## Reading the permutations and reversing the count

On occurrences take $s$ to advance around walks, and $H$ around
the occurrences at each arrow in the prescribed cyclic order.
Let $r=sHs^{-1}$ and $v=s^{-1}$. At every site the two lists
of turns on incoming and outgoing arrow ends are exactly the
$r,H$ cycles, with one occurrence for each turn. Their alternating
circuits are counted by the cycles of $Hr$. Thus the turn graph
equalities give $2c(H)+c(Hr)=2d+2o$ with $o=2n$ joint orbits.
The whole action is transitive by connectivity. The walk count
gives $c(s)=c(H)-o+1$. The [positive list theorem](one-positive-list-for-inverse-commuting-registers.md#lower-count)
therefore gives $U=N(U)$ for the stabilizer. Indeed its positive
presentation is exactly the based group just preserved through
all the operations. All walks are even.

The $s$ cycles have lengths two and four and the $r$ cycles have
lengths at most three. In the two sets of the sign kernel,
$h=s^{-2}$ is an involution and $r$ acts as $A,B^{-1}$.
The one-conjugator theorem gives precisely the tests above.

To invert, recover the directed graph from $H,s$ using the
joint orbits as vertices. Mark each arrow as original or added
at a cut, and on original arrows record the colour. Mark the
black shore. Delete the cut arrows and identify the two
directions of each original edge if split. There is no matching
cost, since a site has only one original neighbour of each
specified colour. This recovers the named four matchings up to
isomorphism. All marks cost $O(n)$ bits. There are only
$\exp(O(d))$ possibilities up to names for $h,p,K$ by the
[four-permutation count](one-conjugator-and-two-positive-words-in-the-commuting-mother.md#cost-of-fixing-the-four-permutations).
Summing over $d\le16n$ proves (1).

[Checks](verify_inverse_flag_transfer.py) test the word
eliminations, both sets of permutation identities, and the
inverse reading with repeated neighbours and long returns.
