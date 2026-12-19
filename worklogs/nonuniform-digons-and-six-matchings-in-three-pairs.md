# Nonuniform digons and six matchings in three pairs

In the [common names on doubled cubes](common-slot-names-and-square-returns-on-doubled-cubes.md)
one can change the digon pattern between two sets of packets.
This gives a free-product test with six arbitrary perfect matchings
and twelve families of returns. No lengths are prescribed in these
families.

## The six-matching test

Let $n$ be even and positive. Use the mother
$$
             C_2*C_2*C_2*C_2*C_2*C_2
$$
with named generators $A_1,A_2,A_3,B_1,B_2,B_3$. On $n$ cosets
take each generator fixed-point-free. Require transitivity and a
common bipartition, exchanged by every generator. Group the names
into the three pairs
$$
                (A_1,B_2),\qquad (A_2,B_3),\qquad (A_3,B_1).
$$
Use all first returns of $XY$ with $X,Y$ from **different** pairs,
once per unordered choice, with all access paths. Thus the graph
of the twelve choices is $K_{2,2,2}$. Call the action passing if
these returns normally generate the point stabilizer. Equivalently,
use the graph of the six matchings, impose the alternating cycles
of the indicated pairs, and pin a spanning tree. The resulting
group must be trivial. The involution relations have already made
the two opposite arrows of each edge mutual inverses.

Let $D_n$ count the passing actions up to simultaneous renaming of
the sites, keeping the six colours named. Then
$$
                         D_n\le 110592\,n\, S_{96n}.                \tag{1}
$$
The construction is a sufficient test for large lower bounds.

## Necessity of eight local equalities

A transversal triple chooses one colour from each pair. For each of
the eight triples take the components of its three matchings. If a
component has $v$ sites and $f$ alternating cycles over its three
choices of two colours, then on a pass
$$
                            f=v/2+2.                               \tag{2}
$$
To see the upper inequality, identify the two shores by one
matching of the triple. The other two give permutations $P,Q$ on
$v/2$ names, transitive together. The counts are
$c(P),c(Q),c(P^{-1}Q)$, so the cycle inequality applies.

Let $R$ count all imposed cycles and $H$ all triple components.
Every two-colour word is counted in two triples. Thus
$2R\le4n+2H$. Each triple component gives a binary dependence
by summing its words, since every edge in it occurs twice.
These $H$ dependences have exactly one relation. In a vanishing
combination the two coefficients at each word must be equal.
At a given site the eight triples are connected by changing one
choice at a time, with the unchanged two colours supplying the
common word. Hence all eight local coefficients agree. Along any
edge some triple contains that colour, so the agreement propagates
by connectivity. This proves the assertion about dependences.
The six-matchings graph has $3n$ edges and binary cycle rank
$2n+1$. Full rank therefore requires
$$
                 2n+1\le R-(H-1)\le 2n+1 .
$$
Consequently (2) holds everywhere. The argument already works for
a vanishing binary character space.

Under (2), any one word of a triple component follows in every
group from the other words there. Indeed, normalize on a spanning
tree of the component. Make the graph on the words joined by the
two occurrences of every edge. It is connected because the three
words at each site are pairwise joined and this propagates along
edges. Deleting the edges of the spanning tree leaves it connected.
A cut supported by the tree would give a nonempty even subgraph of
the tree by summing closed words modulo two. The graph left has
$3v/2-(v-1)=f-1$ edges, hence is a tree. Root it at the omitted
word and eliminate at the other leaves. This kills every remaining
edge label, proving the omitted word.

## Two layers of packets

Choose one site $u$. Use $k=2n$ packets $a_i,b_i$, one in each
layer per site. In the binary cube label a slot by its two ends.
All five slots
$$
                         01,\ 02,\ 04,\ 13,\ 15
$$
use the switch $a_i\leftrightarrow b_i$. The six slots around the
remaining hexagon and the last slot use the following labels.
Each matching here acts on the site indices within its own layer.

| Layer | 23 | 26 | 46 | 45 | 57 | 37 | 67 |
|---|---|---|---|---|---|---|---|
| $a$ | $A_1$ | $A_1$ | $A_2$ | $A_2$ | $A_3$ | $A_3$ | $A_1$ |
| $b$ | $B_3$ | $B_1$ | $B_1$ | $B_2$ | $B_2$ | $B_3$ | $B_1$ |

In slots $26,67$ omit the edge through $u$ in each layer. Thus
the missing sites in both slots are
$$
                        a_u,\ a_{A_1u},\ b_u,\ b_{B_1u}.           \tag{3}
$$
All other matchings are unchanged. This is valid also when
$A_1u=B_1u$.

The projected graph is bipartite by reversing the input bipartition
in layer $b$. It is connected since the switches connect the two
copies at every site and all six matchings still occur in full.
Use the involution on packet slots which exchanges equal names
across these edges and fixes omitted slots.

The [endpoint graph](paired-returns-of-involutions-on-doubled-cubes.md#a-smaller-graph-and-its-words)
is connected. At every site of (3) the two missing names are
joined by the empty path for the pair $26,67$. The pair $26,23$
joins the two missing $26$ names in layer $a$ across $A_1$, and
$26,46$ does the same in layer $b$ across $B_1$. The pair $26,02$
joins the layers across the switch at $u$. All these are auxiliary
paths of length zero or one.

## The exact projected presentation

Use all alternating cycles of incident slot names. A digon
identifies the two forward arrows between the same endpoints.
The five switch names are connected by incidences, so they give
one switch edge at each index. For each of the six matching labels
the copies of each edge are likewise connected. For example the
full $A_1$ set runs from $23$ through $26$ to $67$, and on the
exceptional edge just $23$ remains. For $B_1$ just $46$ remains
there. Contract the switch edges, a forest. The resulting graph
has exactly the six original matchings, retaining distinct labels
even when two different matching names happen to agree.

Here are all the resulting words.

* Each of $23,26,46,45,57,37$ meets a switch name. After contraction,
  the words there are the corresponding cross-layer pairs in the
  table. Indeed a step within layer $a$ is followed by a switch,
  then a step within $b$ and a switch back. For $26$ the two deleted
  matching edges are on the same original $A_1,B_1$ cycle through
  $u$. Only this cycle is lost.
* Along the hexagon the equalities of labels alternate between
  layers. Its remaining turns give precisely the three pairs
  within each layer. The missing $26$ edge removes the $A_1,A_2$
  and $B_1,B_3$ words through $u$.
* The extra slot $67$ meets $26,46,57,37$. Its nontrivial words
  repeat words already present. All other incidents are between
  switch names.

Thus just three words need restoration. Use (2) first for the
triple $A_1,A_2,A_3$ and next for $B_1,B_2,B_3$. This supplies
the two missing within-layer words. Now the triple $A_1,A_2,B_1$
supplies the $A_1,B_1$ word. These are all transversal triples.
The argument is by word elimination and holds in arbitrary groups.

In particular if the six-matching test passes, the projected
presentation is trivial, and the endpoint calculation gives the
[full doubled pass](paired-returns-of-involutions-on-doubled-cubes.md#first-returns-and-the-group).
Conversely a doubled pass gives a trivial group before the missing
words are restored, so the six-matching test passes too.

## Reading bound

In a projected graph with the twelve names, choose the layer of
one packet. Switches change the layer and every other edge
preserves it. Connectivity leaves at most two choices. Contracting
the switches and reading the full entries of the two rows of the
table recovers the original six named matchings. No reading of the
choice of $u$ is needed.

The [doubled reading bound](five-prescribed-digons-already-carry-the-full-sphere-count.md#forgetting-the-projected-colours)
gives at most $2\cdot24k\cdot12$ readings of the projected graph
per transitive doubled action up to renaming. One chooses the signs,
the exchange of copies by its value on one site, and the cube
names in one packet, respectively. The doubled action has $2k=4n$
regular packets. The [twelve-slot bound](the-twelve-slot-action-of-the-free-product-a4-c2.md#the-twelve-slot-action-of-the-free-product-a4-c2)
gives at most $48$ further readings per sphere with $24(4n)$
tetrahedra. Multiplying, including the two choices of layer, gives
$2\cdot 2\cdot(48n)\cdot12\cdot48=110592n$ as in (1).

[Checks of the twelve words, omissions, local equalities and full binary test](verify_six_matchings_in_three_pairs.py)
