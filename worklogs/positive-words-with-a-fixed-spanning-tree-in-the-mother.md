# Positive words with a fixed spanning tree in the mother

Fix $k\ge1$ and a subset $B$ of the $k$ indices. At each index
use an outgoing and an incoming side, on a single vertex unless
$i\in B$, where they are separate vertices. Fix a directed spanning
tree on the resulting vertices, with $e=k+|B|-1$ arrows. An arrow
goes from an outgoing to an incoming side. Fix a linear order of the
tree ends on each side.

Vary **an arbitrary permutation $\pi$** of the indices. It suffices
to produce the following certificate.

* Take any finite list of nonempty positive cyclic words on
  $z_1,\ldots,z_k$ of total length $\ell$, allowing repetitions.
  Include also the products in $\pi$ order on the cycles disjoint
  from $B$, for free. Require these relations together to give
  the trivial group.
* For every consecutive pair $z_i,z_j$ in the paid words, including
  wraparound, put an arrow from the outgoing side of $\pi i$ to the
  incoming side of $j$. Keep the tree as separate arrows.
* Give both sides at every index linear orders of their incident ends,
  extending the tree orders. Read the outgoing list followed by the
  incoming list as one rotation at a joined vertex. At a split index
  each list gives its own rotation. Require the resulting connected
  rotation system to be plane.
* Each paid occurrence of $z_i$ has one incoming end at $i$ and
  one outgoing end at $\pi i$. The order of these occurrences in
  the two lists must be opposite after deleting tree ends.

There is **no common order of the words required**. The different
permutations may use different words, different lengths and different
interleavings with the tree.

If $A_{k,\ell}$ counts the distinct $\pi$ admitting such a certificate
at this length, put $m=2k+2\ell+4e$. Then for an absolute $C$,
$$
                     A_{k,\ell}\le C^m S_{2m}.                    \tag{1}
$$
In particular $2m\le20k+4\ell$. For a bound on length instead
of an exact length one may sum (1). An unbounded ratio of log count
to $k+\ell$ suffices at any growth rate.

## Permutations in $F(t,p,q)$

Use the six first returns $t,p,q,pt,qt,qp^{-1}$ in the
[four-matching action](a-single-walk-group-in-the-three-layer-action.md#the-mother-and-the-three-blocks).
For each letter $i$, align the outgoing list at $\pi i$ with the
**reversed** incoming list at $i$ on the paired paid occurrences.
In each gap interleave the tree ends of the two lists in any order
preserving each list. Give each tree end a fresh blank on the
opposite side. Thus each position is a pair of paid ends or one
tree end and a blank. Call the positions $1,\ldots,d_i$ in the
outgoing order. The sum of the $d_i$ is $\ell+2e$.

Use one name $U_i$ on the incoming side and $V_i$ on the outgoing
side of each index. Give each aligned position two more names
$T_i^j$ on the incoming side of $i$ and $L_{\pi i}^j$ on the
outgoing side of $\pi i$. At an index $a$ take the two strings
$$
  (V_a,L_a^1,\ldots,L_a^{d_{\pi^{-1}a}}),\qquad
  (T_a^{d_a},\ldots,T_a^1,U_a).
$$
They are read as a single cycle of $q$ if $a\notin B$ and two
separate cycles otherwise. Each contains its distinguished name
even when its list of positions is empty.

Let $p$ exchange the two ends of every arrow, fixing blanks and
the $U,V$ names. The incidence graph of $p,q$ with rotations
$p^{-1},q$ is the given connected plane graph with its arrows
subdivided and leaves added. Thus $p,q$ are connected plane. Set
$$
           t=\prod_i(U_i\,V_{\pi i})
                    \prod_{i,j}(T_i^j\,L_{\pi i}^j).
$$
By [plane integration](unique-continuation-on-reachable-lists-in-the-mother.md#the-point-stabilizer)
the quotient by the six returns has exactly the three lists
$W(t;y),W(pt;y),W(qt;y)$ with one letter per name. No connectedness
of the second pair is needed for this normalization.

## Reading the lists

Use $T_i^0=U_i$ and $L_{\pi i}^0=V_{\pi i}$. The $t$ products
identify the labels in a pair as inverses. Each $qt$ cycle
$(T_i^{j-1}, L_{\pi i}^j)$ for $1\le j\le d_i$ identifies the next
pair of labels with the previous pair. Thus
$$
                  y_{T_i^j}=z_i,\qquad y_{L_{\pi i}^j}=z_i^{-1}
                  \qquad(0\le j\le d_i).
$$
Write $R_i=T_i^{d_i}$. On the remaining names $qt$ sends
$R_i$ to $R_{\pi i}$ unless $\pi i\in B$, when it goes to
$V_{\pi i}$. It sends $V_{\pi i}$ to $V_i$ unless $i\in B$,
when it goes to $R_i$. On each cut cycle this gives strings
followed by their reverse inverses. Each uncut cycle gives its
free word from the statement and the inverse word.

On paid positions $pt$ moves from each $T$ to the next $T$ of
the word. It follows the inverse order on the $L$ ends. Thus
these products give the paid words and their inverses. Each tree
arrow pairs an $L$ and a $T$ whose partners are both blanks.
The $pt$ cycle there has four entries with products cancelling
in pairs. The $U,V$ pairs also give identities. This proves the
group calculation over arbitrary groups.

## Reading $\pi$ without reading the certificate

From an unmarked output at most 48 choices of colours and shore
are needed to recover the three permutations up to simultaneous
naming. Mark $U,V$, incoming and outgoing tree ends and the single
$U_1$. The marks have a fixed finite alphabet. Each $q$ cycle is
a vertex. The marks recover its side lists of tree ends with their
linear orders and $p$ gives the tree edges. Starting at $U_1$,
propagate along the known ordered tree to identify every vertex.
This labels the $U,V$ names even at split indices. Now $t$ reads
$\pi$ directly. The cost of the marks proves (1).

## Using any number of partial injections

In [the partial injection system](partial-injections-in-the-six-return-mother.md),
fix one spanning tree in the comparison graph and retain any
selection of cycles of the partial maps giving the trivial group.
Order the turns by increasing layer on outgoing sides and decreasing
layer on incoming sides. Take separate parallel copies whenever
a selected turn is also a tree edge. Put these copies side by side
in reverse orders at their two ends so the rotation stays plane.
The opposite-order condition holds since a position occurs at most
once in a layer. Thus (1) charges just the total length of the
selected cycles and the tree, even if the stock of partial maps
is arbitrarily large. The tree can be fixed before selecting cycles
for any of the permutations.

[Checks of varying local orders, blank positions and the word lists](verify_positive_words_spanning_tree.py)
