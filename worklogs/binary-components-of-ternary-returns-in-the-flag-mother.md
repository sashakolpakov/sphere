# Binary components of ternary returns in the flag mother

Write $S_N$ for the unmarked sphere count and $H_N$ for the
unmarked rational homology sphere count at $N$ tetrahedra.
For generalized face pairings at the original size with
arbitrary vertex count,
$$
 \log S_N\le\log H_N\le
 \tfrac14 N\log N+O\!\left(N\sqrt{\log N\log\log N}\right).      \tag{1}
$$

We use the [flag mother](mother-group-permutation-coordinates.md)
$\Gamma=A_4*_{C_3}S_3$ through a recorded turn graph and unknown
pairings of its vertices. In particular there is no cost for naming
the $12N$ cosets. The matrix argument works over **any field**.
For spheres the binary field suffices, and over the rationals the
same bound applies to $H_N$.

## The pairing problem

Fix a graph with $2m$ vertices, called poles, each given a cyclic
order of its ports. Its edges, called turns, pair the ports.
The unknowns are a pairing of the poles and, at each pair, a
cyclic alignment of their ports, allowing reversal. Paired poles
have equal degrees. Alternately take a turn and cross between
paired poles by the alignment. Read the unoriented circuits once
each with arbitrarily chosen directions. Each crossing of a pole
pair contributes its letter with sign given by the direction of
crossing. This counts **occurrences**, including repetitions.
Assume the following.

* There are $O(m)$ ports, every circuit has length at most three
  in letters, and the exponent rows have column rank $m$ over
  a field.
* The pole graph with orders is supplied. No partition into
  circuits or ordering of the unknown pairs is supplied.

The number of possible answers at this graph is at most
$$
           m^{m/4}\exp O\!\left(m\sqrt{\log m\log\log m}\right).
                                                                    \tag{2}
$$
One can also start with already supplied pairs. Shorten every
circuit through them and use the rank hypothesis on the remaining
columns. The graph need not be connected.

The shortened graph on the remaining poles is known exactly.
Starting at a port, take its turn. If it ends at an already paired
pole cross by the alignment and repeat, stopping at the first
remaining pole. This gives a pairing of the remaining ports, since
the traversed intervals are paths of a partial matching superimposed
on the turns. Components using only known poles disappear. The new
words are obtained by erasing all known letters, with no free
reduction. Full column rank is preserved on restriction to the
remaining columns.

## Revealing the mate of a pole

If a word now has one occurrence, its one turn gives the two
poles of a pair. If it has two occurrences on different letters,
revealing either pair forces the other by shortening. At any
one stage make the following auxiliary multigraph **for the
proof**. Its vertices are the remaining unknown pairs. Put one
edge per two-occurrence word, with loops allowed. Include
isolated vertices. In any connected component one supplied
pair suffices to recover the others by following a spanning
tree and the one-occurrence rule. The decoder does not need
this graph or this tree.

A second way to find a pair uses a short path in the shortened
turn graph. Suppose some linear combination of rows on at most
$h$ words has exactly one nonzero column, at letter $u$.
Then there is a path of length at most $3h$ between its two
poles in that graph. Indeed direct the turns in traversal order
and put the corresponding row coefficient on each. The two
divergences at the poles of any letter are, up to opposite signs,
the coefficient of that column. Each component of the selected
turns has zero total divergence, so the two poles of $u$ must
lie together. This works also in characteristic two.

An explicit pair costs one arbitrary mate index. We also permit
a path of length $O(L)$, where $L$ is a parameter tending to
infinity. We account below for the order in which its passages
through already registered pairs can be followed.

## The decreasing dimension

For the current unknown columns take the space of assignments
annihilated by all rows of length at most two. Write $r$ for
its dimension. On every component of the auxiliary graph the
assignments have either one parameter or none. Indeed a tree
expresses all variables as equal up to sign to a chosen root.
The remaining short rows either vanish on this assignment or
kill its parameter. In characteristic two all signs agree.
Thus $r$ counts the components that have a parameter.

Revealing any collection of pairs cannot increase $r$. Extend
assignments by zero on the revealed pairs. Every old short row
is still short or empty, and new short rows may appear.

Fix a degree threshold $D$. Initially supply all pairs of degree
greater than $D$. There are $O(m/D)$ of them. At every subsequent
step apply the following rules in order. Each time any pair is
registered in a component, complete that component by its tree.

1. If a component has more than $L$ vertices, supply one explicit
   pair in it. Over the whole process this costs at most $m/L$
   explicit pairs, since those components are removed in full.
2. If a component has no parameter, its short rows span the entire
   coordinate space on that component. A tree and one more row
   suffice, so at most $L$ words give a path to a mate there.
3. Project the remaining rows to the $r$ parameters by using the
   signed tree identifications. The projected three-occurrence
   rows span the full dual of this parameter space. Otherwise
   the original column rank would fail. If any such word visits
   a component twice or three times, a short path gives a mate,
   as shown below.
4. In all other cases take $r$ independent projected rows. Each
   visits three distinct components. Some parameter $z$ occurs in
   at least three of these rows, by averaging. Choose any three
   containing it and delete the $z$ column in those rows.
   If their rank drops, a linear combination of the three before
   deletion is supported just on $z$ and is nonzero, by independence.
   This gives a short path. If their rank stays three, supply
   one explicit pair in the $z$ component.

In the last case $r$ drops by at least **four**. The entire
$z$ component disappears. Each chosen row becomes short and
imposes its projected equation with $z=0$ on the old parameters.
These are three independent conditions in addition to $z=0$.
This argument counts rank even when the three new binary rows
contain a signed circuit. It requires no independence assumption
on the other new short rows. Thus rule 4 uses at most $m/4$
explicit pairs.

To lift a nonzero combination supported on a single parameter
back to a single original column, use the tree rows in the
components met by the combination. Subtract multiples along
leaves towards a root. This realizes the projection literally
on the root columns. For the three chosen rows there are at
most seven components involved, so $3+7(L-1)$ words suffice.

Here are the details for rule 3. If two visits to one component
have opposite projected signs, they cancel, leaving a single
nonzero coefficient from the third visit. In characteristic
two this deals with every repetition. Over other fields the
remaining case includes two visits with equal projected signs.
They are consecutive in some cyclic start because the word
has length three.

Give the two poles of each variable in this component opposite
signs, chosen so a crossing with positive projected sign goes
from minus to plus. In every tree word the two projected signs
are opposite, so its two turns join like signs, one of each kind.
The tree thus connects all plus poles together and all minus
poles together. The turn between the equal-sign consecutive
visits joins a plus to a minus. It gives a path between the two
poles of one variable using that turn and at most $L-1$ tree
turns. This includes the case of a repeated variable itself.

## Decoding without paying for a schedule

Number the poles and each set of ports from the supplied graph.
At **every** pole supply the alignment to use if we learn its
mate. It suffices to give a direction and the image ordinal
of its first port. Even supplying both directions at every pair
costs $O(m)$ bits in total by the degree sum. Explicit pairs are
specified by marking one endpoint of each and supplying the
mate indices in marked order. Read these first, including
the initial high degrees.

Use as a fixed reference the graph shortened **just through the
initial high degrees**. This set is known from the degrees
alone. In the proof order each remaining pair is either explicit
or has a path from one of its poles to the other at the time
it is found. This includes each step along a tree, since a
one-occurrence word gives a path of length one. A path can be
taken to have length at most $21L$ in the current shortened graph.

At the starting pole, record the following walk in the fixed
reference graph. Expand each shortened turn into its reference
turns with intervening crossings. There are at most three
reference turns per shortened turn since it lies within one
original circuit of at most three letters. Give an instruction
for each reference turn specifying the port ordinal at the
current pole, and a different instruction for a crossing by
an already determined alignment. Use an end symbol. Mark
the starting poles in a bitmap and send these lists in pole
order. Instructions at a pole use $O(\log(2D))$ bits.

The decoder may try any list. At a port ordinal it simply takes
the indicated turn, even if the pole now happens to have a
known mate. A crossing waits for the mate to be known. When a
walk finishes it gives the true mate of its starting pole.
All completed walks are correct by induction. The earliest
unfinished walk in the proof order can always finish, since
all its crossings use earlier pairs. No part of the spanning
forests, linear dependencies or proof order needs transmission.

With logarithms to base two for bit costs, the total is at most
$$
 \frac m4\log_2(2m)
 + O\!\left((m/D+m/L)\log(2m)+mL\log(2D)\right).
$$
Take $D$ of order $\log m$ and $L$ of order
$\sqrt{\log m/\log\log m}$ for large $m$. This proves (2).

## Transposition on the original flag count

Here is the reduction to (2) using permutations only. Use the
[original-size recording of the flag table](../sphere-surface-map-encoding.md#coverage-at-gn1)
with $m=N+1$. We recall exactly the input it supplies.

* On $6m$ ports we have a permutation $\rho$ of $2m$ triples
  and a matching $\tau$. They are jointly transitive and
  $c(\rho\tau)=m+2$, with $c$ denoting the number of cycles.
* A matching $\lambda$ pairs the triples in opposite order,
  so $\lambda\rho\lambda=\rho^{-1}$ with no invariant triple.
  This is the registration after retaining a tree in the graph
  of the $N$ regular $A_4$ orbits.
* Take one column per pair of triples and read a letter for each
  crossing by $\lambda$, with opposite signs in the two directions.
  The returns alternating $\lambda,\tau$ give a matrix of rank
  $m$. For the sphere count this holds over $\mathbf F_2$ by
  normal generation of the stabilizer by the returns. For $H_N$
  use the signed abelianization over $\mathbb Q$, as in the
  [native rank calculation](patch-potentials-and-external-bundles.md#consequence-on-the-original-tetrahedron-scale).
* The three permutations up to relabelling recover the original
  flag action by the [tree inverse](../sphere-surface-map-encoding.md#reconstruction-and-multiplicity).
  A root, if retained, costs at most $6m$ choices.

Transpose the recording by setting
$$
                        \sigma=\tau\lambda,\qquad \kappa=\rho\lambda .
$$
Now $\kappa$ is a matching and $\lambda$ pairs the cycles of
$\sigma$ reversing their orders. Indeed the alternating circuits
of two matchings have even lengths, with the two directions
represented by the two cycles of their product, even for a
coincident pair of edges. Put $e=c(\sigma)/2$. Take the
$\sigma$ cycles as the poles, $\kappa$ as the turns and
$\lambda$ as the unknown matching. Crossing and then turning
gives $\kappa\lambda=\rho$, so every new word has length three.

The new $m$ by $e$ matrix is precisely the transpose of the old
one up to signs. Choose a representative cycle on each side
of the transposition. A matched pair of ports contributes a
plus if the two representative cycles contain the same member
of that pair and a minus if they contain opposite members.
This rule is symmetric and includes multiple contributions.

Write $b$ for the number of joint orbits of $\sigma,\kappa$.
Their rotation inequality gives
$$
  6m+2b\ \ge\ c(\sigma)+c(\kappa)+c(\sigma\kappa)
              = 2e+3m+(m+2)
$$
because $\sigma\kappa=\tau\rho^{-1}$. Hence $b\ge e-m+1$.
Join those orbits by the $e$ pole pairs. The graph is connected
since $\sigma,\kappa,\lambda$ recover $\rho,\tau$. Differences
of arbitrary potentials at the $b$ vertices give a space of
dimension $b-1$ annihilated by the new matrix. Indeed along a
triple each $\lambda$ crossing changes the potential by that
difference and every $\kappa$ step preserves it. By rank $m$,
$$
                       b-1\le e-m .
$$
Equality holds on both sides. Every joint rotation orbit has
the plane equality. The entire kernel consists of the stated
differences.

Choose $b-1$ pairs giving a spanning tree. Record the rotation
orbits and these pairs together, at exponential cost. Each
connected rotation with the plane equality costs linear bits
in its number of ports. Encode a spanning tree with the remaining
ends in cyclic order and pair the latter by parentheses after
tree contraction, since each remaining pair must split a circuit.
Root the tree of orbits and mark the parent pole and the child
poles in each rotation. List children in an order fixed by the
local record. This transmits no permutation of orbit names.
Give the alignments on tree pairs at linear total cost as above.

Erase the tree letters by shortening. There remain $e-b+1=m$
unknown pairs. A kernel vector extended by zero on the tree is
a potential difference vanishing on the tree, hence zero.
This gives precisely the hypothesis of (2). Given the decoded
pairs, recover $\rho=\kappa\lambda$ and $\tau=\sigma\lambda$.
The exponential preliminary cost and (2) give (1).

[Permutation, path replay and rank checks](verify_quarter_returns.py).
