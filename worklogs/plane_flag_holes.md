# Splitting the residual cycle cost in the flag hierarchy

Use the [hierarchy notation](flag_hierarchy.md), in the one-vertex case.
The pole graph $G$ is a connected plane triangulation with rotation
$Q$ and edge matching $P$. We retain loops and parallel edges. A packet
is a regular $A_4$ action. Its four indices have six incident pairs,
one per $B$-transposition, and four triples of $A$, on the triangles
of these pairs. At each index the three poles of its incident
pairs are the corners of a face of $G$. In particular within one
packet we may speak of the two poles at the ends of an index pair.
These assertions follow by inspecting the regular action, as in
[the packet counts](counting-the-slots-of-independent-flag-packet-relations.md#states-and-packet-types).

## The bound at a split

At a node $u$ with children $s,t$ put $m=|M_u|$. Colour poles by
$s,t,o$ with $o$ denoting all poles outside $u$. Call a packet
defective here if it contains a letter of $M_u$ and the three poles
at some index do not all have the same colour. Let $b$ be their
number. For all other packets meeting $M_u$, each index has a
well-defined colour.

For $i=s,t$ let $G_i$ be the full induced subgraph of $G$ on the
$i$ poles of the $m$ new letters. Use these letters as common
vertex names when taking the union, and keep edges distinct even
if they have identical ends. Put
$$
 p_i=c(G_i),\qquad q_i=c(G\setminus V(G_i)),\qquad
 p=c(G_s\cup G_t).
$$
Here $c$ counts graph components with isolated vertices included,
and the empty graph has zero components. In a nondefective packet
with two indices of each child colour use the binary vector on
$M_u$ recording the four pairs of unlike colours with multiplicity.
Let $D$ have these vectors as rows and put
$$
                  h_{\rm mix}=m-p_s-p_t+p-\operatorname{rank} D .
$$
Then
$$
       0\le\mu_u-a_u\le
           (q_s-1)+(q_t-1)+h_{\rm mix}+8b,\qquad h_{\rm mix}\ge0 .       \tag{1}
$$
The extra term is charged only once up to an absolute factor.
For all weights nondecreasing towards the root,
$$
                     \sum_u w_u b_u\le6\sum_u w_u\partial_u.             \tag{2}
$$
Indeed a packet meets new letters at at most six nodes. A defective
index has a turn joining two different colours. Its two poles
are separated at this node or at an ancestor. Each turn belongs
to a single row, hence to at most two packets. For the factor six,
use the two distinct turns of the defective triangular face that
change colours, or count the turn with its packet side. The latter
count gives $12$ before dividing by two.

Thus the plane contributions count the regions of the complementary
pole sets, including regions consisting entirely of exterior poles.
The extra rank uses just squares at the node under consideration.

## Proof

A row is regular if all its $P$ turns preserve the three colours.
A regular row visiting $M_u$ twice has its third visit internal
to one of the two children, and hence belongs to $I_u^2$. It has
one direct turn joining the two new letters at the opposite child.
Conversely any turn of a $G_i$ lying in a regular row gives such
a row. A regular row in $I^1_u$ is impossible. And any nonregular row
in $I^1_u$ or $I^2_u$ meets a defective packet. Since there are
at most $4b$ such rows, the cycle rank $\mu_u$ of $H_u$ is at most
the cycle rank of $G_s\cup G_t$ plus $4b$. This argument does
not require recovering the correspondence by an algorithm.

In a nondefective packet of type $s,t,t,t$ the three new rows
project to the triangle at the $s$ index in $G_s$, with the
remaining row internal to $t$. In a packet of type $s,s,t,t$ we
obtain an alternating square of the two graphs. The projections
live in the cycle space of the regular rows and are included in
the dependency space of dimension $a_u$. Each projection is of
the whole cut of its packet. If the same row occurs twice, take
its parity.

In the plane graph $G$, fill in every triangular face having all
its vertices in $G_i$. The cycle space of $G_i$ modulo the span
of the filled faces has dimension exactly $q_i-1$. For example,
write cycles as binary sums of faces of $G$, with only the global
constant ambiguity. For the boundary to be supported on $G_i$,
the coefficients must agree across each edge outside $G_i$. The
faces incident to a complementary vertex are thereby identified,
and two complementary vertices are linked by these identifications
exactly when in the same complementary component. This follows
because every omitted edge has a complementary end and any two
vertices of a triangular face are adjacent. All other faces are
independent singletons. This also proves the formula with repeated
vertices in a triangular face. Some filled faces may have been
lost at defective packets. Over both graphs there are at most
$4b$ of these.

Finally map a binary cycle in $G_s\cup G_t$ to the vector giving
the parity of the $G_s$ degree in that cycle at each vertex.
The $G_t$ degrees give the same vector. The kernel is precisely
the direct sum of the two individual cycle spaces. The image
consists of the vectors with zero sum on each component of each
graph, since either graph can independently realize its prescribed
boundary. The two spaces of component-constant functions intersect
in the constants on the components of the union. Thus the image
dimension is $m-p_s-p_t+p$. Each of the alternating squares projects
to its corresponding row of $D$. Quotienting by the displayed
triangle and square dependencies now proves (1).


## Bounds on the mixed term from runs

At any node, let $J$ be the regular rows in $I^2_u$. Let $T$ be the
letters of the children touched by $J$, and put
$U=(E_s\cup E_t)\setminus T$. For each $e\in T$ take the rows in
$J$ touching $e$. Connect two such visits when a nondefective
$s,s,t,t$ packet joins them through the same pair carrying $e$.
Write $r_e$ for the number of components, called runs. In particular,
if all the visits at an internal letter belong to these rows, and
every packet incident there is of that type, there is just one
run. Put $R^\star=R_u\setminus J$ and remove from $R^\star$ the
internal fourth row of each nondefective packet where three indices
have one child colour and the fourth has the other. Define
$$
 \delta=|R^\star|+z(R_u\setminus R^\star)-z(R_u).
$$
Then
$$
 h_{\rm mix}\le
 \sum_{e\in T}(r_e-1)+\delta-|U|+\ell_u-(p_s+p_t-p).                      \tag{3}
$$
In particular a nonpositive right side implies that the alternating
squares suffice to span the mixed cycles.

Indeed, start with a vector $\gamma\in\ker D$ on the new letters.
At every row in $J$ take the sum of the two new values. For the old
letter $e$ of that row this sum is constant along a run by the
square equations. Impose equality between runs of the same letter
at cost at most $\sum(r_e-1)$ and use the common value on $e$.
Together with arbitrary values on $U$, these assignments solve
all the rows in $J$, hence also the removed fourth rows by the
packet dependencies. The kernel on $E_u$ of the rows thus solved
has dimension $\ell_u+\delta$ by the cut-space identity for the
packet graph. Comparing dimensions and using
$\dim\ker D=h_{\rm mix}+p_s+p_t-p$ proves (3).

At the root $\ell_u=0$, and $\delta$ is exactly the cycle rank
of the packet graph on the rows in $R^\star$. In the absence
of defective packets these are just the rows between packets
whose four indices are all in a single child. In the all-square
case with no defective packets, $r_e=1$ at every touched letter,
$R^\star$ is empty and $h_{\rm mix}=0$ if the only global kernel
consists of the one cut of the two colours. This last observation
uses the version of the dimension argument with that one-dimensional
global kernel, since a connected $G$ with both colours necessarily
has some nonmonochromatic turns.

[Checks](verify_plane_flag_holes.py) use the hierarchy's random
actions and exact binary ranks.
