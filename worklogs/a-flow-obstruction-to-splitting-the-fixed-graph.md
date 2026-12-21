# A flow obstruction to splitting the fixed graph

Use the [fixed graph and registration model](the-seed-forest-on-disconnected-return-graphs.md).
In the [flag mother](disagreement-cycles-of-extensions-in-the-flag-mother.md)
the sites are the $a$-cycles, fixed links are the $u$-pairs, and
registration of two sites uses the three $v$-pairs between them.
The fixed graph is one $K_4$ per $A_4$ packet. We ask whether one
can replace its links by paths through extra registered sites
and use the decoder for graphs without $K_4$ minors.

Take any subcubic fixed multigraph $F$. Call some sites external.
Pair all the others by **helper registrations**, with a bijection
on ports at each pair. From each external port follow fixed links
and helper registrations alternately to the next external port.
The resulting links give a graph $G$ on the external sites. The
remaining alternating circuits are called internal.

Let $H$ have the components of $F$ as vertices and the helper
registrations as edges. Choose a field. Orient edges, count helper steps
with signs according to direction of traversal, and let $d$ be the
codimension in the cycle space of $H$ of the span of the internal
circuits, with these signs. Let $r$ fixed links suffice to make
$F$ free of $K_4$ minors.

**Claim.** If $G$ contains $t$ vertex-disjoint subdivisions of
$K_4$, then
$$
                            t\le d+r.                           \tag{1}
$$
Complete the system by registering the external sites. Write
$M$ for the signed pair-by-circuit matrix of this registration on $G$
and $D$ for the cycle-space defect of the complete system on $F$.
Then
$$
                       t\le D+r+\dim\ker M.                     \tag{2}
$$
In particular over $\mathbb F_2$ the uncontracted flag action
with $N$ packets and
$V$ orbits of $\langle b,t\rangle$ needs $D+r\ge N-V+1$ under
this replacement if the original returns span. This uses the
[cut-space calculation](disagreement-cycles-of-extensions-in-the-flag-mother.md#two-incidence-graphs)
$\dim\ker M=V-1$. The restriction here is that the original
external sites and all their port pairings must be recovered by
following the helper paths.

## Triples in a flow

In a vector flow give opposite values to the two ends of each
link. The incident values at a site add to zero. At a trivalent
site record its unordered triple up to simultaneous negation if
all three are nonzero. In any subcubic graph without $K_4$
minors **each such triple occurs evenly**. Delete zero links and
suppress bivalent sites, whose two values are opposite. Ignore
isolated sites and circuits without trivalent sites. A loop at a
trivalent site would force a zero third value. A nonempty cubic
graph that remains has parallel links by the
[minimum-degree lemma](parallel-turns-and-one-cycle-in-the-twisted-square.md#the-fixed-graph-theorem).
The two ends of a parallel pair have opposite triples. Remove
them, joining the remaining two links, which have opposite free ends.
Three parallel links form a whole component that can be removed.
These are minor operations, so induction proves the assertion.

Start with scalar flows supported on the chosen
subdivisions of $G$, a space of dimension $3t$. Transport each link
value along its path as a flow in $F$, giving zero to internal
circuits. The sums at paired sites are opposite,
so these sums, read at the outgoing ends, give a vector on the
edges of $H$. Summing over each component of $F$ shows it is a
circulation. Restrict to
the kernel of the map taking this circulation modulo the internal
circuit span, losing at most $d$ dimensions. By adding values on
internal circuits we can now make all helper sums zero. Choose
these corrections linearly by lifting a basis. Require zero
values on the $r$ specified links, losing at most $r$ more
dimensions. Call the resulting space of original flows $U$.

Read the values simultaneously as linear forms in $U^*$. They
give a vector flow on $F$ after the $r$ deletions. Each helper
triple occurs along with the opposite triple at its mate.
Consequently the triples on the external sites alone obey the
same evenness rule, with the original values on $G$.

## Dimension loss on the subdivisions

The forms from each subdivision span at most three dimensions.
If the dimension is three, choose values $a,b,c$ around
a directed triangle of the $K_4$. They form a basis and the
other three path values, up to signs, are $a-b,b-c,c-a$. The
four branch triples are distinct and each spans a plane.
Thus each three-dimensional subdivision shares a plane with
at least one other subdivision by the evenness rule.

Join subdivisions whose spaces intersect in dimension at least
two. An isolated subdivision contributes at most two dimensions.
In a connected component of size $m\ge2$ the forms span at most
$3+(m-1)\le 2m$ dimensions, since each successive subdivision
along a spanning tree shares at least a plane.
All the link forms together span $U^*$, as they distinguish
the original flows. Hence $3t-d-r\le\dim U\le2t$, proving (1).

Finally the cycle space of $H$ embeds in the full registration
cycle space by extending by zero on external pairs. Its image
modulo **all** circuit vectors has dimension at most $D$.
To enlarge the internal circuit span inside this subspace, the
coefficients of the remaining circuits must belong to $\ker M$,
since their restrictions to the external pairs are exactly the
columns of $M$. Thus $d\le D+\dim\ker M$, giving (2).
