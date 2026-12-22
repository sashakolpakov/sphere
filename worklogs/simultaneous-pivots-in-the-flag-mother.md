# Grouping new pivots by simultaneous turns in the flag mother

Take a balanced [free involution](balancing-the-free-involution-by-erasing-a-tree.md)
on $2q$ sites with the compatible fixed $A,B$ and the full binary
rank test. Use the two spanning trees and opposite paths of
[the path decoder](path-queries-in-the-flag-mother.md). Write $M$
for the binary matrix in tree coordinates, so each row is the
pair itself plus the indicator of its opposite path.

A round begins with known pairs $W=D\sqcup P$. Every pair of $D$
has all its dependencies in $W$. Call $P$ the open pivots, and
write $p=|P|$. Write $U$ for the remaining pairs. Require both
principal matrices $M_{D,D}$ and $M_{U,U}$ to be nonsingular.
Choose any collection of **sink** strongly
connected components of the dependency graph on $U$. In each
chosen component $S$ take $k_S\ge1$ new pivot pairs. Put
$k=\sum k_S$. Their sites, the partition of these sites according
to $S$, and the pairing within the parts can be given in
$$
 O\left(
 \sqrt{q(k+p)}\log_2^2(2q/k)+\sum_S k_S\log_2 k_S
 \right)                                                     \tag{1}
$$
bits. In particular if only a few pairs per component have to be
given, the **total sizes of those components need not be sent**.
The decoder uses $A,B$, the known pairs with their colours, and
the distinction between $P$ and $D$. No membership information
on the remaining sites is assumed.

## The two permutations known at the start of the round

Write $C_X$ for the transpositions of $X$, with all unmentioned
sites fixed. Keep all $2q$ sites. The new permutations are
$$
        A'=A C_{D\cup P_R},\qquad B'=B C_{D\cup P_B},            \tag{2}
$$
where $P_R,P_B$ are the red and blue open pivots. They are
transitive together. Indeed if a binary function $f$ is constant
on their joint orbits put $h_e=f(i)+f(Ci)$ on each $e\in W$
and zero elsewhere. Then $f(Ai)+f(i)$ equals $h_e$ on the sites
of $D\cup P_R$ and is zero elsewhere. The other bank has the same
rule with $P_B$. Summing around the original vertex cycles on
each bank gives a dependence with coefficients $h_e$ among the
original equation rows, **retaining just the own-bank terms on
the open pivots**. In tree coordinates each open-pivot row in
this calculation is the corresponding unit vector. The resulting
square matrix is invertible. Indeed expanding along those unit
rows leaves a block triangular
matrix in the order $D,U$, with the required two principal
matrices on its diagonal. Thus $h=0$, making $f$ constant along
both original permutations, which proves transitivity.

To count cycles of $A'$ first use all the red transpositions of
$W$. Each joins two cycles. Every blue pair of $D$ has its
entire red opposite path among these transpositions, so its
ends lie together. These blue pairs split cycles in any order,
since they do so on the full red tree contour and merging any
remaining red edges preserves the relative order within a
cycle. Interchanging the colours gives
$$
 c(A')+c(B')=q+2-p,\qquad
 c(A'(B')^{-1})=c(A C_P B^{-1})\ge q-p .
$$
Hence the connected rotation system with orders $A'$ and
$(B')^{-1}$ has genus at most $p$ by the permutation Euler
formula. Its medial graph $H$ has the $2q$ sites as vertices,
and the edges to the successors by $A'$ and $B'$, with all
multiplicities. It is known, connected, and has degree four.
The cyclic lists of $A'$ and $B'$ are specified face walks of
this rotation system, up to reversal.

## All selected terminal groups use one system of noncrossing turns

Contract just the known red tree edges in $T_A$. At a contracted
vertex the sectors are the spliced lists in $A C_{W_R}$.
For each blue pair route its ends through the remaining tree.
Within each list connect consecutive terminals of that route,
cutting the route at each remaining red edge. Such turns do not
interlace within a list. Indeed each incident branch contributes
an interval in the full red tree contour, and interlacing on
four distinct ports would interlace the two original blue pairs.
This also holds for the blue pairs of $D$, each a single turn
on two original leaves in the list. Splitting along these
particular turns leaves the other turns together on cycles of
$A'$ and still noncrossing. Repeat on the other bank.

For a chosen sink $S$, every remaining cut along a route of $S$
is at another edge of $S$. Hence its resulting links are exactly
those of the [site connectivity lemma](connecting-the-sites-of-each-dependency-component.md),
with the earlier tree edges now given by $W$. The proof there
uses only this closure and nonsingularity of $M_{S,S}$, which
follows by block triangularity on $U$. Thus these links connect
the $2|S|$ sites, and the graphs for different chosen sinks have
disjoint vertex sets.

Within each face list replace every connected component of its
chosen turns by the path through its distinct sites in their list
order, starting at a fixed cut of the list. These paths are still
noncrossing. Two disjoint connected sets of noninterlacing
chords cannot alternate around the list. If sites of one set lie
on opposite intervals between two sites of the other set, a path
within the first set has an edge spanning the intervals. A path
within the other set between its two sites must interlace that edge. The replacement preserves all
connected components of the union. Write $F$ for the new links.
Each site has degree at most two in $F$ from each bank. Therefore
$H\cup F$ has degree at most eight, with a rotation system of
the same genus obtained by the noncrossing face insertions.

## Recording sparse terminals of a hidden extension

We give the counting argument separately. In a known connected
bounded-degree rotation graph $H$ on $n$ vertices of genus $g$,
let an unknown bounded-degree graph $F$ consist of noncrossing
insertions in its specified face lists. For $t$ marked vertices,
their names and partition into $F$ components have a record of
$$
             O\big(\sqrt{n(t+g)}\log_2^2(2n/t)\big)              \tag{3}
$$
bits. Parallel edges and loops in the known graph are harmless.

We use an elementary division bound in which the logarithms
depend only on the desired piece size. Take
$r=\max(1,\lfloor\sqrt{n/(t+g)}\rfloor)$.
In $H\cup F$ cut at most
$$
             h=O(n\log_2(2r)/r+rg)
$$
edges to leave components of size at most $r^2$.
For $r=1$ cut all edges. Otherwise peel a small ball whenever
some current radius-$r$ ball has size at most $r^2$. Among its
$r$ successive growth ratios from radii $0$ to $r$, one is at
most $r^{2/r}=1+O(\log(2r)/r)$. Cut off the smaller ball at that
step. This costs $O(\log(2r)/r)$ boundary edges per vertex peeled
by the degree bound.

In the remainder choose a maximal disjoint packing of radius-$r$
balls. There are at most $n/r^2$ centres and they cover at radius
$2r$. Simultaneous breadth-first search gives disjoint cluster
trees of depth at most $2r$. Contract their edges, preserving the
sum of the genera. We use the elementary fact that this sum
cannot increase on passing to a subgraph with the induced
rotations. Indeed deleting a nonbridge merges or splits face
circuits, and deleting a bridge increases both the component
count and the face count by one, with the empty circuit counted
at an isolated vertex. Apply the permutation Euler formula.

In each contracted component keep a spanning tree and enough
edges for exactly one face. To do this, while more than one face
remains, delete an edge with distinct face circuits on its two
sides, which joins them without decreasing genus. Some such
edge exists by connectivity, and no tree edge is needed for
these joins, as one sees by first contracting the spanning tree.
Restoring that tree leaves at most the number of cluster vertices
plus twice the genus in retained edges. Lift the retained edges
and the paths from their endpoints to their cluster centres,
including the centres. This subgraph has the same genus as the
whole remainder, by contracting its trees. It has
$O(r(n/r^2+g))$ vertices. Isolating all of them costs that many
edges up to a constant. What remains is planar, since it and the
lifted subgraph are vertex disjoint and genera add on disjoint
unions.

On the plane pieces use the
[Lipton–Tarjan separator theorem](https://doi.org/10.1137/0136016).
On a piece of size $s>r^2$ isolate the $O(\sqrt s)$ separator
vertices, and continue on each component of size at most
$2s/3$. This costs $O(n/r)$ further cuts, by charging
$O(1/\sqrt s)$ per vertex at geometrically increasing sizes
upwards. These arguments prove the stated bound on $h$.

To describe the pieces, give first the cut edges of $H$. Its
remaining components need not equal the final pieces. Supply
a forest of uncut $F$ edges that joins those components within
each piece. Since $H$ was connected, at most $h$ such links
are needed. Give also all the cut edges of $F$. These sparse
lists have a compact record. Use endpoint positions in the
known face lists of $H$ with bounded repetitions, and specify
which positions are joined by noncrossing matchings in the
individual faces. Even repeated positions require only bounded
local orders, and the matchings cost a constant per endpoint by
the Catalan bound. Mark which links belong to the forest. Thus
the decoder knows every piece and all crossing links of $F$.
Together with $t$ specified terminal positions the cost is
$O((t+h)\log_2(2n/t))$, using subset codes for the known positions
and edges.

Within each piece list the partition of its terminals and cut-link
endpoints under the uncut $F$ edges. This takes $O(\log(2r))$
bits per listed occurrence, using for instance the least local
vertex number in its part. Joining with the given cut links
gives the desired terminal partition. Since
$n/r+rg=O(\sqrt{n(t+g)})$ for bounded degree, this proves (3).
Using $t=2k$, $n=2q$ and $g\le p$ proves (1) upon giving local
partner numbers within each new terminal group.

## A consequence for recursive choices

One may simply keep all earlier pivots open, so $D$ stays empty.
The two tree colours at all sites cost $O(q)$ bits once. No
orders of the selected components are needed. At each round
choose arbitrary new pivots within any number of current sink
components, subject to retaining the principal rank test. The
total record, including self-delimiting round sizes, is
$$
 O\left(q+\sum_{\text{rounds}}\sqrt{q(k+p)}\log_2^2(2q/k)
            +\sum_{\text{rounds},S}k_S\log_2 k_S\right).          \tag{4}
$$
In particular, geometrically increasing batch sizes with bounded
$k_S$ suffice for an exponential bound. Indeed $p=O(k)$ and
the square root times the squared logarithm is summable backwards
after dividing by $q$. This includes a complete binary
recursion of uniform depth in which one pivot in each nonterminal
component leaves two independent children, and the terminal
components have bounded size. The estimate also permits larger $k_S$ if the last sum is
linear in $q$. For an entire batch one can always use direct
names instead at $O(k\log(2q))$ bits. A batch can also send the
subset of known pairs still designated open, at the corresponding
subset cost, when a schedule closes groups of old pivots.

The rank condition for paying prescribed pivots does not require
a guess of the tree colours in advance. At a binary nonsingular
system expand each chosen row into its two single-bank summands.
Some choice keeps the determinant nonzero. Repeat on more rows,
leaving previous choices fixed. At the end the selected single-bank
rows give two trees. In those tree coordinates the previously
fixed rows are unit vectors, so the remaining principal matrix
was nonsingular at each stage. This observation addresses rank
only. A proposed schedule still needs the stated sink condition
for the trees that result.

The restriction to simultaneous sinks matters. A later component
can have opposite paths crossing unresolved edges of an earlier
one. In that case its turns need not yet be present in the
current known rotations. Formula (4) does not by itself give an
unrestricted exponential bound.

[Checks](verify_port_batch.py).
