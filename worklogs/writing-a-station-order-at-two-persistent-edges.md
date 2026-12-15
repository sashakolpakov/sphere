# Writing a station order at two persistent edges

In an ordinary triangulated three-sphere, a single triangular lookup can reach
one of two fixed true edges in one step in a vertex link. Successive lookups
can record their order by ordinary edges between their centres. The whole
cost beyond the initial stock and a constant per lookup is the number of
specified moves around the two edge links. The chronological order itself
admits a linear-size description in that total cost for the direct sweeps.

## Initial data

Fix an active material vertex $u$. A direction at $u$ means a vertex of
its parameter link $L$, hence a true edge with a specified end at $u$.
Start with two adjacent directions $r=uv_0$ and $t=uT$, and distinguish
their link edge $F$, the actual triangle $uvT$. The two ends $r,t$
are distinct and the three materials $u,v,T$ are distinct. In the chart
below $F$ is the only edge of $L$ between $r$ and $t$ and neither
direction has a loop.

One bank consists of ordinary station vertices $W_i$ on a marked path.
Its private tetrahedra $u,v,K,W_i$ provide the triangular lookup cycles
in $L$. Write $e_i=uv_i$ for the direction of this cell at $u$.
It is different from $r,t$. Initially each $e_i$ has a link edge to
one of $r,t$. All subsequent statements about directions, angular faces
and the distinguished $F$ refer to true simplex incidences. Several
directions may lead to the same material vertex $v$.

There is a linear stock from the [two-bank construction](matching-writes-along-two-face-bridges.md).
Take width $n+1$ and make one auxiliary two-bank write at the two initial
stations, when both lookups use the same $uv$. This is the figure-eight
case with no bridge. It gives two daughters of $uv$. Keep as the data
daughter one carrying at least half of the remaining first-bank stations,
and use the other as $r$. In the link of $u$, the outer direction to
the new centre $T$ meets both daughters. Indeed, there are two exterior
sectors at the common vertex of the figure eight, one per daughter after
the guard switches. Each contributes one triangle to that outer $uT$
direction. These give the required initial ascents and $F$. The stock had
no loop in its active link, and coning these sectors introduces no loop at
either distinguished direction. Keep the entire original first-bank station
path to index its retained subset. This setup costs $24(n+1)-2+12$
tetrahedra.

## One lookup

In $L$, append one edge $e_i-s$, $s\in\{r,t\}$, to the private
triangle. The result is a circle with a single terminal edge. Apply the
relative cone subdivision to its two complementary disks. Switch the two
faces at the direct $Kv$ guard as in the two-bank construction. The move
preserves the sphere, creates a centre $B$ joined to $W_i$, and adds
eight tetrahedra. Relative cone subdivision uses the two sides of each
true cut face separately, which also allows a terminal edge joining two
distinct directions towards material $v$.

The two sides of the added edge belong to the exterior disk. The switch
joins the interior sector of the triangular pocket to an exterior sector.
There are two daughters of $e_i$. Both have an edge to $s$, from the
two copies of the terminal edge. The terminal direction $s$ has only one
cut dart there, so it stays whole. Its wheel, the cyclic link of that true
edge, acquires the angular tip $B$. The other distinguished direction and
the face $F$ stay intact.

## Recording the next edge

Suppose the last receipt $A$ lies opposite $F$ in one of its two
tetrahedra. After the next lookup the new receipt $B$ appears on the
wheel of $s$. Keep the tetrahedron of $F$ containing $A$. Starting
from the other side of $F$, move towards $B$ on the wheel of $s$.
For example, take $s=r$. At the front of the sweep the two tetrahedra
are $uvTP$ and $uvPQ$. A positive $2\to3$ on $uvP$ makes
$uvTQ$, $uTPQ$, and $vTPQ$. It removes the intermediate angular
spoke $P$ on $r$. Its old true direction $uP$ still sees $t$
in the triangle $uTP$. For a sweep about $t$, exchange the roles of
$v,T$ throughout this operation.

In the active link this is an edge flip from $sP$ to the edge joining
the other hub to $Q$. It removes one angular occurrence from the
swept wheel. It cannot introduce a second edge between the hubs or a loop
at a hub. The only other-hub occurrence on the swept wheel is $F$, and
the arc ends at the new receipt before returning to $F$. There is no
self-loop at the swept hub. The two tetrahedra at a sweep step are
distinct. The front cell has the corners $u,v,T,P$. If a repeated
material could give it two copies of the erased face, the other copy
would be its $F$ face. That face is joined to the protected tetrahedron
on the other bank. The same argument applies with $v,T$ exchanged.
These assertions use link *directions* to track the two hubs when other
spokes have repeated materials.

At the end the two cells across $F$ are $uvTA,uvTB$. Do these two
positive moves.

1. Flip $uvT$, giving $uvAB,uTAB,vTAB$.
2. Flip $uAB$ between the first two of these cells. The new cells include
   $uvTA$ and $uvTB$ sharing a new $F$.

The former $vTAB$ remains. Thus $AB$ is an actual material edge,
both old true rays $uv_0,uT$ survive, and the face $F$ again has a
receipt on each bank. The second move creates a separate true $vT$
edge. In particular it need not preserve a passive $vT$ registry.
Keep $B$'s bank of the new face for the following write. For the first
write only, sweep to put the first centre at $F$ and omit the final two
moves.

Every virgin data direction still has a one-edge ascent after these moves.
A lookup that splits its direction gives both daughters an ascent. A
sweep that erases a particular ascent transfers that direction to the
opposite hub as described above. All other ascents stay in place. The
final two flips restore the original chart at $u$ around $F$. No
virgin lookup cell contains a distinguished hub direction, so the wheel
operations do not remove it.

## Count and mesh

Mark the original station path, the receipt path, and the chosen assignment
edge $W_iB$ at each write. A finite palette of simplex marks suffices,
including one distinguished start on each path. Positive moves preserve
the previously recorded edges. Later private guard switches avoid those
material edge pairs. The marked output recovers the full order, even if
there are other unmarked edges among the same materials.

With $k$ writes and $S$ intermediate wheel positions swept over all
writes, the tetrahedron count is exactly

$$
                 24(n+1)-2+12+8k+2(k-1)+S.
$$

The number of possible markings of a triangulation is $\exp(O(N))$.
Consequently $k=\Theta(n)$ and $\exp(\Theta(n\log n))$ orders with
uniform $S=o(n\log n)$ would give a superexponential sphere count
after forgetting the marks and choosing an exact size. A sweep decreases
the degree of its own wheel and increases that of the other. A later
sweep on the second wheel can therefore traverse the transferred spokes
again. The encoding below bounds the savings available from these direct sweeps.

The [Regina checker](verify_writing_a_station_order_at_two_persistent_edges.py)
tracks the true edges, prints the costs, checks the station-to-receipt and
chronological edges in the final triangulation, and recognizes the sphere.
At width eight and seed 23, its order is $8,4,2,3,6,1,7,5$. The numbers
of wheel moves, including the final two flips when present, are
$3,5,18,4,20,6,4,10$, giving a 360-tetrahedron sphere.

## Entropy of the direct sweeps

For the one-edge ascents and literal wheel sweeps just described, the
complete input order has a description of length $O(n+k+S)$ bits.
This holds if the order, the choice between available ascents, and the
side of the initial sweep depend on the desired output.

Orient the link sphere. At a data direction each virgin station occupies
a two-dart unit in the circular edge link. These are the two angular faces
of its unchanged private $uvKW_i$ tetrahedron. No ascent to a hub passes
between the two darts of a virgin unit. The chosen ascent has a hub at its
other end, different from both $K$ and $W_i$ as a material. When a station
is spent, break the circular list at the chosen ascent. The surviving units
before and after the spent station go to the two respective daughters.
Indeed, the three cuts at the data direction are its two pocket darts and
the ascent dart. The sector between the pocket darts contains no other
virgin station. The direct guard switch attaches that sector to one of the
other two. It leaves their station lists separate.

Record the binary tree of successive splits of the one initial data
direction. Order the two daughters at each node by the orientation starting
from its chosen ascent. A terminal node records the number of stations
still unused in that daughter. The shape has at most $2k+1$ nodes and the
sum of the terminal counts is at most $n$. A parentheses code and unary
terminal counts therefore use $O(n+k)$ bits. This tree gives the number
of station units each daughter receives, including its future spends.

For each write give the terminal hub, sweep sign and number of intermediate
positions in unary. These words have total length $O(k+S)$. To decode in the
known *prelookup* triangulation, read this entry from $F$ on the indicated
wheel. The lookup replaces the single occurrence of the ascent dart by its
two shores with the new receipt between them. Every position the sweep passes
before the receipt is removed from the front of this very interval. Thus
if the old ascent was the $j$-th occurrence after $F$, there are exactly
$j$ intermediate positions before the new receipt. This identifies the
old dart itself, also when another dart has the same material tip. The
protected $F$ tetrahedron does not contain the data direction.

The dart determines the current true data direction. Start its list of
virgin stations from this known dart. Its genealogy gives the two surviving
sublist sizes, hence the identity of the station between them. The decoder
now performs the actual specified lookup and flips and continues.
Possible orientation conventions at a split need at most one additional
bit per write. The fixed stock and its marked start are known at width $n$.

In particular, any family of $\exp(\Omega(n\log n))$ distinct orders in
this precise protocol requires $\Omega(n\log n)$ moves in the worst case.
The register with one true edge, in which spokes can be retired to earlier
receipts and a later lookup can follow several such receipts, has additional
route choices that the one-edge argument does not encode.
