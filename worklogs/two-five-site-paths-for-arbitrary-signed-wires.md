# Two five-site paths for arbitrary signed wires

Allow [all signed wire pairings](paired-wires-for-two-registrations-in-the-mother.md#arbitrary-signed-pairings-of-the-four-ports)
on $m$ indices. The rotations at each index are
$(0\ 1),(2\ 4\ 3),(5\ 7\ 6)$ with ordered ports
$A=07,B=14,C=26,D=35$. A positive wire matches the two orders,
a negative one reverses them. Use the values $a,b,c,c$ respectively
with $a=bc$. Slots on a port read its value and its inverse, in
order. Require equality of the readings on each matched slot pair.

Let $W_m$ count the inputs up to simultaneous renaming, requiring
the group to be trivial and the slot graph connected and plane.
Then
$$
                         W_m\le 48\cdot 2^m S_{60m}.
$$
Indeed every input has a replacement by
[ordered-fibre wires](five-site-paths-for-signed-wires-in-the-mother.md)
on exactly $2m$ indices with the same group. This covers wires
of type $A$ to $A$, $B$ to $B$ and arbitrary other types.

## Choosing two outgoing ports

Pair $A$ to $C$ and $B$ to $D$ locally at each old index.
Orient each alternating circuit of local pairs and wires. Name a
port red when its wire goes out, blue when its wire comes in.
The red pair belongs to $AB,CD,AD,BC$. There is no condition
on how often the circuit returns to the same index.

Replace each old index by two new ones, labelled 1 and 2 locally,
where $A,C$ are always red and $B,D$ blue. The table lists both
internal wires and the four external ordered ports. A minus sign in
an external column reverses that port. Send each old slot to its
indicated external slot and keep its old mate under this bijection.
Thus all new wires go from red to blue.

| Old red pair | Internal wires with signs | $A$ | $B$ | $C$ | $D$ |
| --- | --- | --- | --- | --- | --- |
| $AB$ | $A_1 D_2^+, A_2 D_1^+$ | $-C_1$ | $-C_2$ | $B_1$ | $-B_2$ |
| $CD$ | $C_1 B_2^-, C_2 B_1^-$ | $D_1$ | $D_2$ | $A_1$ | $-A_2$ |
| $AD$ | $A_2 D_1^-, C_2 B_1^+$ | $C_1$ | $-D_2$ | $-B_2$ | $A_1$ |
| $BC$ | $A_2 D_1^-, C_2 B_1^+$ | $-D_2$ | $C_1$ | $-A_1$ | $B_2$ |

## Verification within a pair

After the internal identifications the letters $u=c_1,v=c_2$ are
free. For $AB$, solve $a_1=v,a_2=u$. For $CD$, solve
$b_1=v^{-1},b_2=u^{-1}$. For $AD,BC$, solve $a_2=u^{-1},b_1=v$.
The external rows in the displayed order of the table read
$$
\begin{array}{c|cccc}
    &A&B&C&D\\\hline
 AB &u^{-1}&v^{-1}&vu^{-1}&vu^{-1}\\
 CD &u&v&v^{-1}u&v^{-1}u\\
 AD &u&v^{-1}&vu&vu\\
 BC &v^{-1}&u&u^{-1}v^{-1}&u^{-1}v^{-1}
\end{array}
$$
In every case the first two determine $u,v$ by a signed permutation.
The last two are both the inverse of the second times the first.
Hence the old group is unchanged under any external wiring.

For the rotation check, number the new slots from 0 to 15, adding 8
in the second index. Let $J$ match just the internal slots and fix
the others, and $\Pi$ rotate the six new vertices. Direct multiplication
gives the cycles of $\Pi J$ in the table below. The last cycle is
entirely internal.

| Pair | Three cycles with external slots | Internal cycle |
| --- | --- | --- |
| $AB$ | $(0\ 10\ 12\ 11\ 1)(2\ 4\ 3\ 9\ 8)(5\ 14\ 13\ 6)$ | $(7\ 15)$ |
| $CD$ | $(0\ 1\ 13\ 15\ 14)(2\ 11\ 10\ 3)(5\ 7\ 6\ 8\ 9)$ | $(4\ 12)$ |
| $AD,BC$ | $(0\ 1\ 12\ 11\ 10)(2\ 4\ 13\ 15)(5\ 9\ 8\ 7\ 6)$ | $(3\ 14)$ |

On taking first returns to the external slots, the three cycles are
exactly the old rotations in the external names. Every orbit of
$\Pi,J$ meets the external slots, as seen by rotating a member
of the internal cycle. Connectedness therefore persists after wiring.
The number of face cycles increases by one per old index, from $m+2$
to $2m+2$, proving plane equality.

## Recovering the old indices

On the new indices form the multigraph of possible internal pairs.
Keep one edge per unordered pair fitting $AB$ and one for $CD$.
For the common $AD,BC$ pattern keep one edge per permitted direction
from index 2 to index 1. At any index the four possible roles use

* positive $A,D$ for $AB$,
* negative $C,B$ for $CD$,
* negative $A$ and positive $C$ as index 2,
* negative $D$ and positive $B$ as index 1.

Each port in its given wire sign can occur in at most one candidate
edge, since the neighbour is specified by that wire. Thus the degree
is at most two. On a cycle all four ports are used, so no wires can
leave its indices. The graph on indices joined by all wires is
connected, so a cycle would have to use every index. This includes
the possibility of two parallel edges.

In fact a cycle contradicts the group test. The disjoint roles around
one index in a cycle must be either $AB$ with $CD$, or both directions
of the common $AD,BC$ pattern. Hence the cycle has one of two forms.

* If its edges alternate $AB,CD$, write $f,g$ for the two matchings
  of the new indices. The wire equations give $a_i=c_{fi}$ and
  $b_i=c_{gi}^{-1}$. In the additive group modulo three take
  $c_i$ alternating between $1$ and $-1$ around this even cycle.
  Then $a_i=b_i+c_i$ holds everywhere.
* If its edges are directed in the common pattern, let $f$ be the
  directed successor. Now $a_i=c_{fi}^{-1}$ and $b_i=c_{f^{-1}i}$.
  Taking all $c_i=1$ additively modulo three works.

Both solutions are nonzero. Thus the graph is a forest, and its
perfect matching is unique.

Having recovered the pairs, use one bit per pair to give the order
in the $AB,CD$ cases or select $AD$ versus $BC$ in the directed case.
All old slot pairs can now be read, with at most $2^m$ choices.
The five-site bound on $2m$ indices proves the result.

[Direct checks with arbitrary signs and repeated incidences](verify_two_five_site_paths.py)
