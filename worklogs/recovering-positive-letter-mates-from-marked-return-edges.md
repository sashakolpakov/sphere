# Recovering positive letter mates from marked return edges

In the [positive permutation form of the flag mother](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md)
let $t,v$ be transitive together on $m$ indices, each with $q$
cycles. Assume
$$
          c(t^{-1}vtv^{-1})=m+2-2q .
$$
Read the cycles of $t$ as cyclic words in the letters given by
cycles of $v$. Require the matrix of letter counts in the words
to have full rank over the rationals, as follows from trivial
abelianization. Start with $h$ supplied letters. Repeatedly register
a new letter if some cyclic word contains it and has no other
unregistered letter. Repetitions of this letter are allowed.

If this process can finish, the number of such pairs $(t,v)$ up
to simultaneous conjugacy is at most $C^m h!$, for an absolute $C$.
In particular bounded triangular systems and triangular systems
of unbounded depth both have an exponential bound with $h=0$.
The same bound applies using the transposed test on interchanging
$t$ and $v$. Triviality of the group is unnecessary for the bound.

## Connected permutation graph

Form a directed graph on two copies of the $v$ letters. Edge $i$
goes from the outgoing copy of the letter of $i$ to the incoming
copy of the letter of $ti$. On edge names the two rotations are
$v$ and $t^{-1}v^{-1}t$. Each component has equally many incoming
and outgoing incidences. We first justify connectedness in the
case at issue for the sphere count, where the letter incidence
matrix of the cyclic words has full rank over the rationals.

Assign a different rational value to each component. For a letter
take the value at its outgoing copy minus the value at its incoming
copy. The sum along every word is zero by telescoping over its
edges. Thus the two copies of each letter have the same value.
Since identifying all mates gives a connected graph by transitivity,
the graph itself is connected.

The product of the two rotations has as many cycles as
$t^{-1}vtv^{-1}$ by inversion. Hence the two rotations give a
connected plane map by the displayed equality. Its unlabelled
record costs $O(m)$ bits. For instance choose a rooted ordered
spanning tree, specify the number of remaining ends at each corner,
and give their noncrossing pairing in contour order. Marking the
two parts also costs $O(m)$ bits. This record forgets which outgoing
and incoming vertices are copies of the same letter. Given a pair
of mates and one corresponding pair of incident edges, all their
incidence correspondences are known. The successor map takes a
step in the incoming rotation to a reverse step in the outgoing
rotation at its mate.

## Registration without storing a schedule

Supply the initial vertices on each side and their bijection,
at most $4^q h!$ choices. For each outgoing vertex record the
phase of its correspondence, for instance the image of the first
incident edge of its eventual mate in the map record. Across all
vertices these phases cost at most $\prod_{D\in v}|D|\le2^m$,
with $D$ ranging over cycles.

For each remaining letter take two consecutive occurrences of it
on its witnessing cyclic word, taking the same occurrence twice
if there is only one. Mark the outgoing end leaving the first
and the incoming end arriving at the second.
There are two bits per edge. A word is used at most once since
the entire word is registered immediately after it is used.

From a marked outgoing end follow its edge. On reaching a registered
incoming vertex follow the already known incidence correspondence.
On reaching an unregistered vertex stop. Accept the proposed pair
of vertices precisely when the arriving edge end is marked.
Acceptance is sound because the walk stayed on the witnessing word
and there is only one marked arrival on it. Now apply the supplied
phase at the outgoing vertex.

The walk between consecutive occurrences of the pivot uses only
letters registered earlier, so in any unfinished
state the first still missing letter of a witnessing schedule can
be accepted. Iteration in any deterministic order recovers all
correspondences, hence $t$ and $v$. This proves the bound.


## Consequence for imprimitive transports

On the [triangular transport bases](triangular-positive-returns-with-arbitrary-permutation-transports.md)
the vertex order is a registration schedule with no supplied letters,
including for the lifted permutations. At every vertex the one loop
term in each lifted word is a distinct pivot and all other terms
belong to smaller vertices. Consequently on any prescribed base with
$m$ sites the number of transitive normalized registrations on $d$
sheets with
$$
                     \sum_F (d-c(w_F))=2d-2
$$
is at most $m C^{md}$ up to simultaneous sheet relabelling. Indeed
there are at most $m$ projections of a transitive lifted pair to
the specified base, and the projection recovers the normalized
transports up to common relabelling. This rules out a factorial
three-word construction on those triangular bases even if the
three return words are changed. On more general positive systems
a lower construction needs the minimum number of supplied letters
to exceed order $m/\log m$ on both sides along any sequence
of unbounded rates.
