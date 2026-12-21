# Recovering a matching from the unordered binary square rows

Use the [balanced tree test in the free mother](a-balanced-ternary-tree-and-one-paired-square-system.md)
$F_2=\langle p,y\rangle$ with stabilizer returns of $p,y,p^{-1}y,py$.
Fix a balanced tree with $r=2s+1\ge3$. The slots at its vertices are
$$
  2i:(u_i,v_i),\qquad 2j+1:(u_j,v_{Tj}).
$$
Here $T$ is numerical successor and the two vertex sets are cycles of
$U$ and $VT^{-1}$. Take the two slots $2i,2\pi(i)+1$ of each pair and
add their four endpoint vectors over $\mathbb F_2$. Forget the order
of the resulting $r$ vectors. Denote the set by $M$. We retain the
vertex names given by the tree.

**Bound.** For any fixed $M$ of rank $r-1$, at most $C^r$ permutations
produce it with
$$
              c(\pi)+c(U\pi)+c(T\pi)+c(V\pi)\ge r+3.              \tag{1}
$$
In particular let $B_r$ be the maximum over single balanced trees of
the number of different $M$ realized by actual passes of the
nonabelian square test with (1). Then
$$
                  B_r\le D_r^*\le C^r B_r.
$$
This compares the unmarked growth question to counting distinct
unordered binary systems. The restriction to actual passes matters
in defining $B_r$. The fibre bound itself uses just binary rank and
(1). It allows arbitrarily many large parallel classes in the tree's
slot graph $H$.

## Recovering the directed rows

The row sum is zero since all vertex degrees are even. Thus all
proper subsets are independent. In particular the rows are distinct
and nonzero. A row records an edge of $X$ on the $u$ vertices and
an edge of $Y$ on the $v$ vertices. Direct each from its even slot
to its odd slot. For a nonloop the binary row gives its endpoints
and one bit suffices to orient it.

If $X$ has a loop, the row only gives the two $Y$ ends, say $a,b$.
Their common neighbours in $H$ are the candidate loop locations.
These $Y$ edges form a forest by independence, since all $r$ rows
cannot be supported on $Y$ alone. For each $u$ the forest on its
neighbours has at most $\deg_H(u)$ edges. Summing over $u$ bounds
the total number of candidates over these rows by $2r$. The same
argument applies to missing $Y$ loops. Hence recording one choice
for each loop costs $O(r)$ bits. We have recovered a common named
edge set with both directed graphs, still without specifying any
pair of slot numbers.

Both graphs are connected and their binary cut spaces on that edge
set have zero intersection. Indeed, an equality of gradients gives
a vector in the right kernel of the rows. This kernel has dimension
two, already accounted for by constants on the two vertex sets.

## Two anonymous permutations of darts

In $X$ prescribe the cyclic successor at each vertex by
$$
               2j+1\mapsto 2j,\qquad 2j\mapsto 2U^{-1}(j)+1.
$$
In $Y$ use
$$
               2j+1\mapsto 2Tj,\qquad 2i\mapsto 2V^{-1}(i)+1.
$$
These cycles have exactly the stated vertex sets. Composing each
successor with the slot matching gives, on even and odd slots,
respectively $\pi,(U\pi)^{-1}$ and $T\pi,(V\pi)^{-1}$. Each graph
has $s+1$ vertices and $r$ edges, so each connected rotation has at
most $s+2$ face cycles. By (1) both attain equality.

Record the two resulting plane maps separately, with all slot,
edge and vertex names erased. Each costs $O(r)$ bits. For example
record a rooted ordered spanning tree, the numbers of extra darts
in its corners in unary, and their noncrossing pairing in contour
order. Contracting the tree preserves the face cycles and gives
the one-vertex maximum, which forces this noncrossing pairing.
A root dart can be included for each map. This gives a fixed
numbering of its anonymous darts.

To *name* a vertex means to locate it in its map and align its
cyclic order with the prescribed cycle. This identifies every slot
at the vertex with one specific dart there. First name one fixed
vertex in each graph by supplying the address of one dart in each
map. We next show how to name all the others within a linear budget.

## Crossing the cuts

At any end of any row, with vertices $u,v$, its slot can be given
by its index among all slots of that parity with these endpoints.
The alphabet size is at most $\min(d(u),d(v))$, where $d$ is
degree in $H$. A known slot at a named vertex in either graph
lets us follow the edge through its anonymous map. If the opposite
vertex there is new, the arriving dart tells us its location
but we still need the opposite slot number to align it.
Supply that slot index as well, at a cost of at most
$\lceil\log_2 d(\text{new vertex})\rceil$ bits. If the opposite
vertex is already named the opposite slot is read off directly.

Induce each graph on its unnamed vertices. Make an auxiliary graph
whose vertices are the components of these two induced graphs.
A row crossing from named to unnamed in both graphs joins the
two components it enters, regardless of orientation. A row crossing
in just one graph marks the component it enters there.

**Every connected component of the auxiliary graph contains a mark.**
Otherwise put a bit one on the unnamed vertices of those components
and zero elsewhere. An edge internal to the unnamed set of either
graph has equal bits there. The only changes are on the double
crossings joining the selected components, giving identical
gradients. This contradicts the kernel calculation since each
graph has a named vertex.

Choose an unnamed vertex of maximum degree $D$. In the auxiliary
graph take a simple path from a mark to the component containing
this vertex. Fix all choices by the given row and vertex names.
Only use the components and marks as they were at the start of
this step.

1. Enter the first component along its marked row. If the other
   graph has both ends named, specify the slot at the end entering
   the new component. The other graph gives the opposite slot, so
   we can enter and align. Otherwise both ends in the other graph
   are unnamed. Supply the departure slot, with at most $D$
   choices because its other vertex is unnamed. Supply the arrival
   slot as above.
2. Within each component take a simple path to the unnamed end
   of the next double crossing, or to the chosen maximum in the
   last component. Each step takes at most $d(\text{departure})$
   choices for its first slot and $d(\text{arrival})$ for its
   second.
3. At a double crossing the previous graph now has both ends named.
   Pay only for the arrival slot of the next component. The
   previous graph reads the departure slot, exactly as in step 1.
   This works for either relative orientation.

Repeat until every vertex is named. The internal paths use disjoint
new vertices, each paying at most once as an arrival and once as
a departure. The one possible extra payment of $\lceil\log_2 D\rceil$
in each round is charged to its newly named maximum. Thus beyond
the two roots at most
$$
                3\sum_{w\in V(X)\sqcup V(Y)}\lceil\log_2 d(w)\rceil
                   \le 12r
$$
bits suffice since the degree sum is $4r$. The named map of $X$
alone now reads the entire matching. This proves the bound.

The naming argument only uses disjoint cut spaces, fixed slot
incidences and fixed rotations. The cycle condition enters in the
cost of the anonymous maps.

[Round-trip check with independently scrambled dart numbers](verify_binary_square_recovery.py)
