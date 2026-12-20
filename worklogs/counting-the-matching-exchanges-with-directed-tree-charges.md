# A local code for exchanges of two trees with arbitrary directed pins

The tree exchange construction in
[one cheap chord order](one-cheap-order-and-a-tree-exchange-for-the-other.md)
has an exponential count even with the
[directed tree charge](charging-the-symmetric-difference-in-the-matching-mother.md).
This statement concerns those exchange paths and the retained batch
faces described here. It imposes no restriction on the other valid
orders of the two-arm test.

Let $P$ be a fixed full cycle on $n=4g$ sites. Choose $g$
noncrossing red pairs $A$ and pair the unused sites by $B$ so that
$B$ is a tree on the cycles of $X=PA$. The first arm activates $A$
then $B$. On the second arm start with $T=A$, end with $T=B$,
and at each step replace a nonempty set $E\subseteq A\cap T$
by an equal-size set $Y\subseteq B\setminus T$. Both $T$ and
$T'=T-E+Y$ must be trees on the cycles of $X$. Require
$$
          C=XT,\qquad M=CY,\qquad c(M)=|Y|+1.
$$
Here $C$ and $ME=XT'$ are full cycles. Choose one omitted cycle of
$M$, and retain all the others. The omitted cycle can be chosen
independently at each batch.

Fix a tree $U$ in the undirected multigraph of all directed transitions
$i\to Pi$, $i\to PABi$. A traversal is free when its particular
directed transition belongs to $U$. Let $w$ count only the nonfree
transitions of the retained cycles of the second-arm batches.
The number of distinct $AB$ admitting this data with $w\le w_0$
is at most $\exp(O(n+w_0))$. The tree $U$, batch sizes and orders
are allowed to vary. In particular this bound applies when the
omitted cycle maximizes the actual directed charge, which can differ
from maximizing site count.

## Intervals visible in a batch

The $k=|Y|$ blue pairs are noncrossing in $C$ since all $k$
transpositions must split. This also follows by putting any two
first and observing that a crossing would force a join.
Let $R$ be the omitted cycle. Read the blue matching as parentheses
in the $C$-order starting at a blue endpoint on $R$. Such an endpoint
exists, since a cycle missing all blue endpoints would be a cycle
of $C$. The outermost parentheses divide the marked sites into
disjoint intervals from an opening to its matching close, inclusive.
Call these intervals the corridors. Their interiors need not be
empty even if they contain no further blue pair.

A site outside the blue pairs is on $R$ exactly when it lies
outside these corridors. Indeed from an outermost opening $a$ with
mate $b$, the arrow of $M$ skips to $Cb$, and thereafter the
$C$-arrows lead to the next outermost opening. This describes the
entire omitted cycle. Each corridor can therefore be read in $C$ using
only retained $M$-arrows and at most $2k$ extra arrows in total,
since the two arrow functions agree off the $2k$ blue sites.

Each red pair in $E$ has at least one end in a corridor.
Otherwise its ends both belong to $R$, whereas all $k$ red
transpositions must join cycles of $M$ in any order. The other
end can be arbitrarily far away. Its name is known from $A$.
All changes from $C$ to $ME$ are just exchanges of the two
successors within each marked pair, red or blue.

## The cells and their records

Record $A$ by its support and noncrossing parentheses in $P$.
At each site record two bits saying which of its first and second
arrows are free. This does not name the second target at a blue
site. Initially only first arrows occur. At any moment group the
sites into **cells**, the directed paths of the current free arrows,
including isolated sites. They are paths since the current arrows
are a permutation and the free arrows lie in a tree. A step outside
a cell goes from its last site to the first site of another cell
or back to its own first site.

For each batch mark all its changed sites, red and blue, before doing
any of its exchanges. Use the following contacts among the current
cells.

* Mark the entire corridors. Link the two cells across every nonfree
  step of a corridor.
* Link the two cells of every changed red pair by that pair.
* For every changed site link its cell to the cell of its **old**
  successor. In particular a nonfree arrow that will be replaced
  marks both cells even when the arrow is outside the corridors.

A link to the same cell is allowed. Include every cell meeting
a corridor or a changed site and both ends of each link. Group
these cells into connected components using the links. Each
component is one event. The two ends of every new blue pair are
in the same event, since they lie on one corridor. Every old
successor involved in the changes is in the same event as its
source. New successors are obtained by swapping these old ones,
so every changed transition stays within its event. The free cells
at the end of a batch are obtained independently within its events,
leaving uninvolved cells unchanged. In particular the events of one
batch can be performed separately. There is no need to test a
global circle condition in the intermediate states of this reading.

There are $O(k+w_{\rm batch})$ touched cells and links. Indeed, a
corridor meets at most one plus its number of nonfree steps many
cells, and those steps over all corridors number at most
$w_{\rm batch}+2k$. There are at most $4k$ changed sites.

Maintain a queue of records for each cell. A cell with unchanged
ordered site list may stay in use with further records. For
definiteness replace every touched cell containing a changed site
or the old successor of a changed site by the cells obtained from
those sites after the event, even if a list happens to remain
unchanged. Other cells keep their lists. Equivalently, form the union
of the cells to replace, rebuild its free paths, and give each a new
queue. No free arrow crosses its boundary before or after the event.
The total number of new cells is $O(n)$, because the number replaced
at a batch is at most $8k$ and cutting at the marked sources can
add at most $4k$ paths.

For each event put one record on every touched queue, in execution
order. In a cell record the following data.

* The changed sites in path order, their red or blue status and the
  opening or closing bit at a blue site.
* Which intervals of the path are in corridors, using the marked blue
  endpoints, and whether a corridor continues across either boundary.
  These bits cost $O(1)$ per cell and per marked site. They are enough
  to traverse each entire corridor, even if it touches both ends of
  the same cell with a gap in between.
* The incoming and outgoing boundary link flags, separately for a
  corridor step and a changed source pointing to its old successor.
  For a red link use **the actual marked red sites** in this cell.
  The remote site is the fixed mate in $A$, so it needs no address.

For a free changed source, its position is the position of the
internal arc to cut. Positions are coded as described below.
A nonfree changed source can only be the final site of its cell.
The record for a cell that merely contains a remote red end still
marks that end, including its position. A cell containing both
red ends records both.

## Cost of the positions

For a cell with several internal cuts, process them in path order,
each time splitting the remaining suffix at its next cut. When the
two pieces have $a,b\ge1$ sites, specify the shorter side and its
size in a self-delimiting integer code. This takes
$O(1+\log(1+\min(a,b)))$ bits and recovers the exact cut position
from the current list. A marked last site is recorded by a bit
before these cuts.

Use the potential $\sum_L\log_2(1+|L|)$ on the live free paths.
A split increases it by
$$
       \log_2\frac{(1+a)(1+b)}{1+a+b}
       \ \ge\ \log_2(1+\min(a,b))-1.
$$
A join decreases it by at most $\log_2(1+\min(a,b))$.
For accounting, remove all free first arrows that change at a
batch before installing any new free second arrows. This is exactly
the set of cuts just encoded.

Build a second forest starting with the free first arrows, adding
the free second arrows in that installation order and **never**
removing an arrow. Each such arrow occurs only once in this history
because each site changes just once. The history forest is always
a subgraph of $U$. Thus every addition joins two distinct history
components. Their sizes dominate the two live path sizes. If the
smaller history component has $t$ sites, charge
$\log_2(1+t)/t$ to each of its sites. Each time a site is charged
its component at least doubles. The total per site is bounded by
$\sum_{j\ge0}(j+1)/2^j$. Hence all decreases of potential total
$O(n)$. The final potential is at most $n$, and there are at most
$n$ cuts. The entire position code has length $O(n)$.
This argument allows a site with both arrows free and another with
neither arrow free.

## Synchronization and the queue code

The initial queues are rooted at the initial cells in order of their
first site in numerical names. At each event choose the cell containing
the least changed site of the event as owner. Attach all new queues
of that event, ordered by first site, as children of its owner record.
This describes an ordered forest of cell queues and record nodes,
with the records in order at each queue. Standard parentheses and the
local data above code the forest in $O(n+w)$ bits. There are no
pointers between distant records, and the owner is used only for
supplying new queues. It is unnecessary to give either the batch
order or a list of simultaneous events.

The following reading uses a cell's current **ordered list of site
names**. In particular an internal red link is tested by looking up
the fixed mate of the decoded marked site in the current site-to-cell
table. No offset at the remote cell is inferred from the red pair
alone. The top record there must independently mark that very site.
When the cell is split or joined, update the table by the new path
lists. Thus the mate may lie in a different queue at its later use.

~~~text
Initialize the permutation to P and the cells to its free paths.
While any live queue is nonempty:
    Try each cell with nonempty queue as seed.
    Flood its top record's links, reading only live queue tops.
    For a boundary link use the actual current successor or predecessor.
    For a red link use the actual A-mate of the marked site.
    At each target require the reciprocal mark on that same link.
    Reject the trial on a missing record or any mismatch.
    In a successful component read the marked corridors in current order.
    Match the blue parentheses on each corridor. Use the known red mates.
    Swap the old successors for each of these pairs simultaneously.
    Pop all records of the component. Rebuild the affected paths.
    Give the new paths the child queues of the owner's record in order.
    Continue with the next iteration, taking the first successful trial.
Return the accumulated blue pairs.
~~~

Here reciprocal means agreement at each end, including the type of
boundary link. When an edge returns to the same cell the test is made
within its single record. A corridor that crosses the last-to-first
step of a cell is read using that actual step. Its opening and closing
sites are still distinct.

To prove this procedure, start with any actual ordered history of
events for the code. Records at a surviving queue refer to the same
ordered list until it is replaced. Moreover neither boundary arrow
of a cell can change without an event touching it. Both the old
source and old target cells of each changed arrow are included, and
the new targets are just a permutation of the old targets. This
also handles an adjacent cell that has been divided or joined:
the actual boundary site on the unchanged cell and its mate across
the boundary are still the same names until touched.

Suppose two live top records claim the same reciprocal link.
Take the earlier of their actual events. Before that event neither
cell is touched. For a red link the two actual marked names are fixed
mates and both cells must participate in the earlier event. For
a boundary link the corresponding successor and predecessor are
unchanged, so again both cells must participate. The events are
therefore identical. This argument is valid when the same two cells
are adjacent by several links, since the test uses the actual sites
and directions. By connectivity every successful flood consists of
top records of a single event.

For completeness, that event cannot have further members hidden
behind earlier events. Move forward in the actual history to just
before it. Each flooded cell was untouched in this prefix. Each
link out of a flooded cell therefore still goes to the same actual
site as in the trial. That site's live cell was included in the
flood by reciprocity and was likewise untouched. Thus no link can
leave the flooded set in the actual event. Connectivity proves
equality of the sets.

The prefix before this event acts on disjoint sites. Its changes
are confined to those sites, so it commutes with the event, including
the creation and allocation of new queues. The event may be read
first and deleted from the history. Conversely the first event of
any remaining actual history gives a successful trial. Induction
proves the reading and the claimed exponential bound.

The proof uses both the paid corridors of the new noncrossing
matching and a **known** red mate at every remote changed end.
For more general two-arm words neither condition is automatic.
