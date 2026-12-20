# Counting signed wires by pairing their tracks

Use the [four ports of the paired-wire test](paired-wires-for-two-registrations-in-the-mother.md#arbitrary-signed-pairings-of-the-four-ports).
The argument here allows **arbitrary signed matchings** of the ports.
It counts even the inputs that pass only the binary rank test, provided
the slot graph is connected and plane.

Use $n$ indices. The slots at each have three rotations
$$
 X=(0,1),\qquad Y=(2,4,3),\qquad Z=(5,7,6).
$$
The ports are $A=07,\ B=14,\ C=26,\ D=35$. A wire matches two
ports using both slot pairs, with either correspondence. The
slot graph has the $3n$ rotations as vertices and an edge for each
pair of slots. All permutations in this note act rightmost first.

Pass through $C_i,D_i$ at each index $i$. The wires thereby give
paths between terminals of types $A,B$, possibly with closed
components. Over the binary field put one letter on each component
and require
$$
                         a_i+b_i+c_i=0,                          \tag{1}
$$
where the terms are the letters at $A_i,B_i,C_i$ respectively.
Require that (1) has only the zero solution, as follows from the
trivial group test on signed wires. The $n$ paths already give
$n$ letters, so this column rank condition excludes closed components. Call the number of passages through $C,D$ the
length of a path. Let $m_k$ be the number of paths of length $k$.
Thus $\sum m_k=\sum k m_k=n$. Call the paths of positive length
active, with $q=n-m_0$ their number.

Let $W$ count these matchings up to simultaneous renaming of indices,
with the given profile and only the stated rank and rotation tests.
For any set $D_0$ of positive lengths,
$$
 W\ \le\ C^n
    \left\lfloor\frac{22}{113}
       \sum_{k\ge1,\ k\notin D_0} k m_k\right\rfloor!
              \prod_{k\in D_0}m_k! .                            \tag{2}
$$
In particular $\log W\le(22/113)n\log n+O(n)$, also on summing
over profiles. The units here are **wire indices**.

For the lists $A_i,(D_j,C_j)_{g(j)=f(i)},B_{f(i)}$, take $f$
a permutation and $g$ an arbitrary function on the indices. Suppose
$g f^{-1}$ is idempotent. Then (2) holds with $k$ inside the
sum replaced by $(k-2)_+$. This removes both the positivity and
the root-first conditions of the
[idempotent decoder](idempotent-registrations-on-paired-wires.md).
The coefficient becomes $110/791$ by supplying lengths at least eight.
In particular the count is exponential when there are
$O(n/\log n)$ fibres of size at least three, with no restrictions
on the signs or fibre orders.

## Separating the tracks before the matching is known

Record the unlabelled plane rotation of the slots, including slot
numbers $0$ through $7$ within their local rotations. This costs
$O(n)$ bits by the rooted ordered spanning tree and noncrossing
pairing code. At this point the three sets of vertices are named
independently. We have forgotten which $X,Y,Z$ vertices go together.

Each path has two tracks in the slot graph. Follow a slot pair
from a terminal. On encountering an internal slot continue on
the same vertex through $2\leftrightarrow3$ or
$6\leftrightarrow5$. Stop at the next terminal. This uses only
the recorded graph. Each $Y$ and $Z$ occurs exactly once internally,
and corresponding internal positions of paired tracks visit
$Y_i,Z_i$ in either order. Mark a direction on each active
track, chosen so that its mate traverses the same underlying
path in the same direction. The directions and the choice of
one first track per pair cost $O(n)$ bits. The mate itself still
has to be recovered.

Form an auxiliary matching problem. Each active track is a site
with one port at each end and one at each internal position.
Match the two sites of each active path. Their **crossings** pair
corresponding positions, including the two ends. Thus a path of
length $k$ has $k+2$ crossings, all between the same two sites.

There are fixed links on these ports, known before matching the sites.

* At every $X$ link terminal sockets 0 and 1.
* At each $Y$ link its internal position to terminal socket 4.
  At each $Z$ link its internal position to terminal socket 7.
* Each active end uses its own terminal socket. At all other
  terminal sockets continue along the slot pairs of empty paths.
  Suppress the intermediate sockets to get the links.

In particular the two parallel slot pairs of an empty path need
not yet be recognized as partners.

## The circuits and the binary rank

Make a graph on the $n$ indices with the empty paths as edges,
counting a loop twice. Its maximum degree is two. A cycle would
give a nonzero solution of (1) by putting one on its edges and
zero elsewhere. Indeed every $c_i$ is an active letter. So it is
a forest of $q$ paths, including singletons.

Consider one of these components. At each vertex $i$ there are
two strands between the $A$ and $B$ terminals. The $X$ strand
is the fixed link $0,1$. The other strand goes from 7 through
the crossing at the internal occurrence of $i$ to 4. Between
successive vertices the strands can be interchanged by the sign
of the empty path. At the two ends the terminal crossings of
the incident active paths join the strands. The result is one
alternating circuit, using the two end crossings and one internal
crossing per vertex, with all occurrences counted. This also
proves there is no closed walk of intermediate sockets alone.

Take the matrix whose rows are matched pairs of tracks and whose
columns are these circuits, with entries counting the crossings
modulo two. This is the transpose of (1) after eliminating the
empty letters. In fact summing (1) along a path of the forest
cancels just its empty edge terms, and the individual equations
recover these edge terms uniquely from either end. The resulting
square matrix is invertible.

## Reading back all three vertex names

Given the active matching, all internal crossings identify the
$Y,Z$ partners. An end crossing identifies one $X$ with either a
$Y$ or a $Z$, hence with both. At such a known triple, both
terminal ports are known. If one terminal is on an empty path,
follow **both** its recorded slot pairs. They identify the
next $X$ with its $Y$ or $Z$ partner and hence with its whole
triple. Every forest component has active ends, so this recovers
all the indices. The two connections at each wire now read off
its sign. This is why discarding the pairing of empty tracks
costs no factorial factor.

## Counting the active matching

Supplying any lengths $D_0$ costs at most $\prod_{k\in D_0}m_k!$
with the first tracks marked. Suppress the known crossings by
composing with the fixed links. This restricts the matrix to
the remaining rows, keeping full row rank. Any circuit lost
was zero on all those rows.

Use the [path splitting argument](idempotent-registrations-on-paired-wires.md#using-higher-degrees-at-a-fractional-cost).
A site of degree $k+2$ with $k\ge1$ splits into $k$ trivalent
sites. At its mate use the identical splitting. The added
two-crossing circuits force coefficients of any row dependence
to agree along the path. Hence the split still has full row
rank. Discard surplus columns to get a square invertible matrix.
The [binary pruning estimate](choosing-the-row-before-the-distant-deletion.md)
and [cubic parity decoder](linear-decoder-for-cubic-parity-pruning.md)
give (2). For sites of degree one or two arising below one uses
a free reverse step before applying the estimate. These steps
preserve invertibility and never increase other row degrees.

## A saving when an end meets its own interior

More generally than idempotence, assume each active path has
a terminal at some index $i$ whose internal occurrence belongs
to the same path. Mark one such end and internal position on
each track. This costs $O(n)$ bits over all positions.

If the terminal is $A_i$, its socket 7 has a fixed link to
the internal position on $Z_i$. For $B_i$ use socket 4 and $Y_i$.
In either case the link joins a marked end to a marked internal
position. If they are on different tracks, the link gives the
mate immediately. Mark and suppress all such pairs first.
For a link on the same track, remove its two ports and the two
corresponding ports on its mate. On the mate join their former
link neighbours to each other. This is possible **before knowing
the matching** since the corresponding positions on the other
track are marked. In more detail, mark which tracks contain the
local link. Delete both marked positions on every such track
and splice at the two marked positions on every opposite track.
Use ordinary suppression if several splices meet. The operation
deletes a pair of crossings of the same letter in the same
circuit. It preserves the circuit matrix on the remaining rows,
up to removing zero columns. The first-track and direction marks
still specify the matching convention on the remaining positions.
There are now $k$ ports on each track of a path of length $k$.
At least one port remains, so the reduced matching recovers the
whole one.

In the idempotent list case a path from $A_i$ to $B_{f(i)}$
is active precisely when $f(i)$ is in the image of $g$.
Then $g(i)=f(i)$, as $g f^{-1}$ fixes its image. Thus the
internal occurrence of $i$ is on this very path. After the saving
we need at most $(k-2)_+$ trivalent sites per remaining track,
giving the asserted sharper count.

[Checks of the labelled strands, binary matrices and reconstruction](verify_signed_wire_tracks.py)
