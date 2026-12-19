# Five prescribed digon pairs in the doubled cube already carry the sphere count

Use the [common names on doubled cubes](common-slot-names-and-square-returns-on-doubled-cubes.md).
Fix the same active slots on every one of $k$ packets. Each active
slot is a perfect matching. The paired length at two incident active
slots is the length of their alternating cycle, including both steps
of a digon.

If one parallel family $I$ meets only length-four returns, the
inventory is exponential. Here allowing **five specified pairs**
meeting $I$ to have length two already gives a test equivalent to
the unrestricted growth problem. Only one pair outside $I$ needs
any variable lengths.

## The colour prescription

Use the binary cube on $0,\ldots,7$ with the usual three bit changes.
A slot name such as $13$ denotes the edge from 1 to 3. The inactive
slots are $01,02,04$. Let $I$ be the middle row of this table.

| Parallel edges | Matching labels in order |
|---|---|
| $01,23,45,67$ | $-,1,2,0$ |
| $02,13,46,57$ | $-,3,2,0$ |
| $04,15,26,37$ | $-,3,2,0$ |

Require length two at
$$
          (13,15),\quad(46,45),\quad(46,26),\quad
                       (57,67),\quad(57,37).
$$
The other active pairs meeting $I$ must have length four. These
are $(13,23),(13,37),(46,67),(57,45),(57,15)$.
Require length six at $(23,37),(23,26)$.

The digons force identical matchings within each indicated label
set. In particular the pair $(67,37)$ also gives digons.
After these identifications the remaining four matchings are
$r_0,r_1,r_2,r_3$. The square tests on $I$ prescribe all the
nonconsecutive rank pairs, and the two length-six tests prescribe
the pairs $01,12$ of ranks. Thus $(45,15)$, using ranks 2 and 3,
is the only pair with lengths still free.

## Exact enumeration at the level of named colours

Count the bipartite projected graphs satisfying this prescription
and passing the doubled test. Forget packet names and retain the
nine colour names. Then $k$ must be a multiple of 24. At $k=24n$
the number of classes equals $g_n$, the number of unmarked one-vertex
generalized sphere triangulations with $n$ tetrahedra.

First compute the two parts of the
[paired test](paired-returns-of-involutions-on-doubled-cubes.md).
The five digon families identify the corresponding arrows, with the
same endpoints. For each label their identifications form a tree.
The remaining paired words after substitution consist of precisely
all the two-colour returns of the four matchings, allowing repetitions
and trivial words. This follows by listing the active triples at cube
vertices $1$ through $7$ in order, omitting inactive slots,
$$
            33,\quad 12,\quad 130,\quad 22,\quad
                       203,\quad 022,\quad 000 .
$$
Thus the projected group condition is exactly the four-colour test.

For the endpoint graph $D$, the three missing slots at a packet
are connected by the three empty paths at vertex 0. Each meeting
of one missing and one active slot gives a path of length one
connecting that missing name across the active matching. The
meetings involving missing slots away from vertex 0 occur just
at $1,2,4$, giving labels $33,12,22$.
Consequently $D$ is connected exactly when
$\langle r_1,r_2,r_3\rangle$ is transitive. This also guarantees
connectivity of the projected graph.

Take the [rank changes on flags](pure-triple-origamis-encode-sphere-triangulations.md#a-four-colour-construction-with-no-fixed-sheets)
of a one-vertex input. They satisfy exactly these period requirements.
The orbits of $r_1,r_2,r_3$ correspond to vertices of the input, so
the endpoint test holds.

Conversely the first three involutions satisfy the Coxeter relations
of $S_4$ on adjacent transpositions. Every orbit is regular. A point
stabilizer misses transpositions, double transpositions and 3-cycles
by the exact periods of $r_0,r_0r_2,r_0r_1$ and conjugacy. A 4-cycle
would put its square in the stabilizer. Thus these are sets of 24
flags with the first three changes fixed. Their six-element
$\langle r_0,r_1\rangle$ orbits are the parameter facets. The last
involution commutes with $r_0,r_1$ and so pairs entire such orbits
equivariantly. It cannot preserve one of them. On that regular
$S_3$ orbit it would be translation on the other side by a
transposition, which agrees somewhere with $r_0$ by conjugacy.
This contradicts the length-four requirement.

The equivariant pairings therefore give ordinary facet identifications.
The bipartition supplies a consistent orientation. For the edge
test, $r_0$ commutes with $r_2,r_3$ and cannot preserve any of their
alternating polygons. Indeed on an orbit of size $2d$ the abstract
dihedral group of order $2d$ acts regularly. A parity-changing
translation on the other side is a reflection, conjugate to one
of the two generating reflections. It would agree somewhere with
$r_2$ or $r_3$, again forbidden. This excludes a reversal of an
edge. The passing four-colour group is precisely the
[flag mother criterion](mother-group-permutation-coordinates.md#the-exact-sphere-subset)
for this recovered table. The result has one vertex by the endpoint
test. Reconstructing the flags and forgetting the packet names are
inverse operations up to isomorphism, proving the count.

By the [one-vertex comparison](../sphere-reduction.md#starting-from-generalized-face-pairings)
$$
        g_t\le S_t\le \sum_{n=t}^{2t+2}\binom n{n-t}g_n .
$$
This gives the claimed equivalence for either growth alternative.
The five specified pairs describe entire families of digons, with
$k/2$ digons per pair. The result gives no claim of minimality and
no claim about a bounded number of individual digons.

## Forgetting the projected colours

In the [twelve-slot mother](the-twelve-slot-action-of-the-free-product-a4-c2.md)
the doubled action has $24k$ slots. A transitive action of that
form determines at most $2\cdot24k\cdot12$ readings as projected
graphs with the specified colour names. In fact the signs
propagate from one choice, preserved by $E,F$ and exchanged by
$U$. The involution exchanging corresponding copies commutes
with $U$ and inverts $E,F$ by conjugation. Its image of one site
determines it everywhere by transitivity, so there are at most
$24k$ choices. This identifies the two copies. Choose the names
in one packet on the plus side in at most twelve ways by regularity.
Across each projected matching edge the corresponding slot has
the same name. Thus all the other names propagate by connectivity.

[Pattern, group and endpoint checks](verify_five_prescribed_digons.py)
