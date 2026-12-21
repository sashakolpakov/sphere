# A binary basis on the original flag Schreier graph

Use the flag mother
$$
  \Gamma=A_4*_{C_3}S_3=
  \langle a,b,t\mid a^3=b^3=(ab)^2=t^2=(at)^2=1\rangle .
$$
On $12N$ cosets require both factors to act freely. The graph $Q$
has $N$ nodes, the $A_4$ orbits. Its $2N$ edges are the $S_3$
orbits, with ends the two $a$-cycles. Keep both ends of a loop.
Write $u=ab$, $v=at$. First returns of $uv=b^{-1}t$ give the
[return columns](a-quarter-bound-in-the-flag-mother.md#the-return-matrix)
in $Z_1(Q;\mathbb F_2)$.

Here is a direct alternative to the
[four-use basis on a subcubic graph](four-uses-of-an-edge-in-a-coset-cycle-basis.md).
It keeps the original index. In particular it is unnecessary to
choose a tree in either orbit graph.

## A parameter of the abstract graph

Choose $r$ independent binary circulations of $Q$. Give edge $e$
the set $X_e\subseteq\{1,\ldots,r\}$ of coordinates containing
it. Require $|X_e|\le3$. At a node look at the four sets on its
ends, including repeated ends. Call the node full for this choice
when the four sets consist, up to naming the coordinates and
ordering the ends, of
$$
                   abc,\quad ade,\quad bdf,\quad cef              \tag{1}
$$
with all six letters distinct. Write $z$ for the number of such
nodes. Define
$$
                       d(Q)=\min (N+1-r+z).                       \tag{2}
$$
The empty list is allowed. The minimum can always be attained
with $z=0$. Whenever (1) occurs, erase any one of the six
coordinates everywhere. It costs one in rank and destroys (1)
there. A new full node cannot appear by erasure since all four
sets in (1) already have size three.

**Theorem.** The number of conjugacy classes of the above
subgroups with $d(Q)\le d$ is at most
$$
                            C^N d! .                              \tag{3}
$$
This estimate uses no condition on the filled stabilizer. For
sphere actions, normal generation gives a spanning list of load
at most three before enforcing $z=0$, simply by taking independent
first-return columns. Indeed each edge has three slots in total
over the alternating circuits. In (2) **the entire binary cycle
space is available**, including sums of arbitrary return columns.

## Proof

For each end make one site with ports indexed by its set $X_e$.
At a node pair the ports of each coordinate in twos across the
four sites. This is possible by conservation. If a coordinate
appears four times, choose a pairing repeating a pair already
used by some other coordinate, whenever one exists. More
precisely, first choose the unique links for the coordinates
occurring twice. If one such link exists, include its pair of
sites in every fourfold pairing. Otherwise use the same pairing
for all fourfold coordinates.

The fixed graph inside each node is subcubic on four sites. To
contain a $K_4$ minor it must be exactly $K_4$. This requires
that every site have three ports. In that case any fourfold
coordinate forces a parallel pair by our choice. With none,
the six distinct links of a $K_4$ give exactly (1). Hence we
can use a minimizing list with $z=0$ and all fixed graphs
exclude $K_4$ minors.

Register the two sites of each edge by the identity on their
coordinate sets. Each alternating circuit has a single coordinate.
The sum of its coordinate's circuit columns is the corresponding
chosen circulation, including when a circulation has several
components. The resulting rank is at least $r$.

Use one owner per node, with its four abstract sites and at most
twelve ports. Their original coordinate names are unnecessary.
The [seed-forest argument](the-seed-forest-on-disconnected-return-graphs.md)
applies with these owners. The fixed links and every splice lie
within owners. Initially every anonymous path belongs to its
starting owner. Queries never unite two owner classes that have
not already been joined. All completed identifications connect
the owners since $Q$ is connected. Thus $N-1$ seeds belong to
a forest, among at most $2N-r$ seeds in total. One permutation
of at most $N+1-r$ names suffices. The recovered registration
specifies $Q$ itself, including all edges with empty sets.

For each owner specify an identification of its ends with the
four $a$-cycles of the regular $A_4$ action. For each edge
specify the bijection of its actual three flag slots, reversing
$a$ to give $v$. These bounded choices recover $a,b,t$, since
$t=a^{-1}v$. They need not agree with the auxiliary coordinate
ports used to recover $Q$. This proves (3).

## A test using only a word with two occurrences per symbol

Take any Euler tour of $Q$ and write its cyclic word of $2N$
visited nodes. Every symbol occurs twice. Index the edges by
the gaps, using the linear reading that starts just after gap
zero. In $\mathbb F_2^{N+1}$ let $e_0,e_1,\ldots,e_N$ be the
coordinate vectors. Give the gap after $j$ symbols the vector
$$
                z_j=e_0+\sum_{h=1}^{j} e_{\text{symbol}(h)} .
$$
In particular $z_{2N}=z_0$. No labels of the original return
words enter the following characterization.

Take a linear map $L:\mathbb F_2^{N+1}\to\mathbb F_2^r$ of rank
$r$. Require all $Lz_j$ to have weight at most three. At the
two occurrences of any symbol the step vector is the same,
namely the image of its own coordinate vector. Reject just the
following configuration.

* All four surrounding gaps have weight three and the step
  has weight four.
* The coordinate shared by the two consecutive gaps at one
  occurrence differs from the one shared at the other.
* The two occurrences give different partitions of the four
  step coordinates into the two that leave and the two that
  enter, disregarding the order of the two parts.

Then $d(Q)$ equals $N+1$ minus the largest accepted rank.
Indeed a scalar binary circulation has the same change at both
occurrences by conservation. Its initial value and the $N$
changes specify it uniquely, and every such choice closes and
is conserved. Thus the rows of $L$ give exactly the independent
circulations of the definition. For the rejection test the two
shared coordinates are outside the step. Two different
partitions of a four-set into pairs have each part of one
meeting each part of the other just once. This is exactly (1)
and proves both implications.

Consequently a sufficient upper-bound problem entirely in binary
linear algebra is to find accepted maps of rank
$N+1-O(N/\log(2N))$ on words coming from the passing flag
actions. A stronger formulation would start only with a word
admitting an invertible map of weight at most three on every
gap and impose the rejection test while losing that much rank.
The existence of the invertible map alone supplies no estimate
here on how many rejections can be removed.

[Checks of the node test and the Euler coordinates](verify_flag_cycle_basis.py)
