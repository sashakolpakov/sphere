# Three reflected turns in a dihedral face

Use a long $K,M$ face of an odd layer in the
[dihedral tables](dihedral-tables-with-six-hamilton-families.md#extra-turns-in-the-four-odd-layers).
At an $A$ chart write the cyclic order as
$$
       C_i,\ B_i,\ C_{i+1},\ B_{i+1},\ldots
                  \qquad(i\in\mathbb Z/m,\ m\text{ odd}),
$$
with $K$ joining $B_i,C_i$ and $M$ joining $B_i,C_{i+1}$. At a $B$
chart interchange the roles of $A,B$. All indices below are local.
Choose any $t\in\mathbb Z/m$ at the chart.

Keep the main turn $B_i$ to $C_{t-i}$. Two additional families can
be used simultaneously.

* On the $K$ side join $B_i$ to $B_{t-i}$.
* On the $M$ side join $B_i$ to $B_{t-i-1}$.

Use each unordered pair once and omit fixed points. At each $B_i$
the order from the old $K$ to the old $M$ occurrence is the $K$
addition, main turn, $M$ addition, skipping absent terms.

Indeed in $\mathbb Z/(4m)$ allot to $C_i$ slot $4i$ and to $B_i$
the three successive slots $4i+1,4i+2,4i+3$ in that order. All the
turns are exactly the nonfixed pairs of the reflection
$$
                          x\longmapsto 4t+2-x .
$$
The two fixed slots $2t+1,2t+1+2m$ include one of each supplementary
type. Rooting at the first fixed slot, all pairs are nested, joining
distances $j$ and $4m-j$ for $1\le j<2m$. This proves noncrossing,
also after any deletion of entire pairs.

## Global occurrences

For either supplementary type separately make a multigraph with one
vertex per $AB$ edge in the layer. Join two vertices when their slots
are paired at the $A$ chart or the $B$ chart. There is at most one
edge of each kind at a vertex. **Keep every cyclic component**,
including any digon, and discard every path, including isolated
vertices. A retained vertex has one turn at each endpoint, giving
a single new occurrence of its $AB$ edge. Reading the alternating
components gives exactly the added closed walks. This deletion does
not alter the main turns.

At opposite ends of $AB$ the original orders are opposite. In the
interval from $K$ towards $M$ both ends now carry the same sublist
of the three slots, so the expanded orders are still opposite. Each
other edge has only its main slot in that interval. Inserting the
noncrossing pairs successively splits one face at each insertion,
and leaves the local graphs connected. Thus all local plane tests
are preserved. The group relations still have to be checked.

For clarity, keeping every supplementary pair without discarding any
path is possible exactly when the omissions agree at both ends for
both types. Write $\sigma$ for the permutation advancing $i$ on
$AB$ edges at $A$, and $\tau$ for its counterpart at $B$. If the
$K$ omissions agree, their set $D$ meets each row and column once.
Conversely such a set specifies the local parameters uniquely by
$t=2i$ at each omitted position. With $s=(m-1)/2$ the $M$ omissions
then agree exactly when $\sigma^s D=\tau^s D$, since their indices
solve $2i=t-1$. The path deletion rule requires no such compatibility.

The [checker](verify_three_reflected_turns.py) constructs the turns
from their index formulas, checks the local rotation permutations
by face counts, and checks global deletion with compatible and
incompatible fixed slots.
