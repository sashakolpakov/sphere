# A linear decoder for cubic parity pruning

A site has at most three labelled ports. Fixed links pair up all
ports, allowing loops on different ports and parallel links.
The unknown matching pairs the $2g$ sites. At each matched pair
a bijection identifies the two sets of ports, giving **crossings**.
It may be fixed by the model or recorded in $O(g)$ bits. The
alternating circuits of links and crossings partition the links.

Take one row per unknown pair and one column per circuit, with an
entry equal to the number of crossings of that pair on that
circuit modulo two. The actual occurrences are retained even when
their entry is zero. Every row has at most three occurrences.
Directions and signs of occurrences can be arbitrary. The decoder
requires only parity, so any extra sign tests restricting the
allowed cancellations are harmless.

## The counting theorem

One can discard columns at any time. A pair is deleted by one of
the following steps, always referring to the current matrix over
$\mathbb F_2$.

* **Seed.** Supply the pair.
* **Forward.** If a column is nonzero just at that row, delete
  the column and row.
* **Reverse.** At row degree one, delete its unique nonzero
  column and the row. At row degree two replace those two columns
  by their sum and delete the row.

Deleting a row restricts the remaining columns. In particular,
if a row has two occurrences in $U$ and one in $V$, a reverse
step can delete $V$ and keep $U$. No bound is needed on how
often this happens in a growing column.

**Theorem.** For a fixed link pattern the number of matchings
admitting a reduction of all rows with at most $s$ seeds is
$$
                             C^g s!                              \tag{1}
$$
or less, for an absolute constant $C$. Neither the list of
circuits nor the order of the reduction is supplied. Linearity
refers to the record length beyond the seed matching. The
receiver may rescan all outstanding sources after each installation.

For instance the [two copies of the forest](long-binary-identifications-in-the-cubic-extension.md#two-copies-of-the-forest)
use sites $O_i,I_j$ and links $O_i O_{Zi}, I_j I_{Yj}, O_j I_j$.
Under $K^2=YKZ$, the mate of $O_i$ is $I_{Ki}$. Its outgoing
$Z$, incoming $Z$ and vertical ports correspond to the vertical,
outgoing $Y$ and incoming $Y$ ports there. The circuit at $i$
uses the crossings for $i,Ki,Zi$, with signs $+,+,-$ in one
orientation. Thus the theorem applies directly with $g=n$ and
matrix columns $e_i+e_{Ki}-e_{Zi}$ reduced modulo two.

## Witnesses in the original links

Keep disjoint histories for the current columns. Initially a
history is one circuit. A merge takes the union of two histories.
A discarded column ends its history. Count the mass of a history
by its original links, of total number at most $3g$. In particular
the mass includes links at already deleted rows. The binary entries
are the parities of the original occurrences in that history at
the still active rows.

At a forward step the deleted history witnesses its target.
At a reverse step of degree one take the discarded history. At a
reverse step of degree two take the smaller history, breaking
ties arbitrarily. Each selected history contains an odd number of
occurrences of its target row. At an earlier reverse row each
surviving column has even parity, since that row was cleared.
For this statement keep the original row coordinates of the sums.

For any collection of whole input circuits, an installed crossing
connects two of their link ends. At an uninstalled pair with even
parity, the selected ends at **each** of its sites can be paired
locally. At a target with odd parity choose one crossing and keep
its two ends as terminals. Connect any other two selected ends
at each target site locally. If this is the only uninstalled pair
with odd parity, the resulting graph has just those two terminals,
so they are joined by a path of at most the selected mass in
fixed links.

First install all seeds, specifying their sites and their matching
at cost $O(g)+\log_2(s!)$ bits by $(2s-1)!!\le 2^s s!$.
The forward witnesses now work in chronological order, since
their only other odd rows could be seeds or earlier forward
steps. Send literal path instructions at a source site, naming
an initial port and then a local port, an installed crossing or
a stop after each link. Each instruction has bounded cost. The
forward histories are disjoint, so this takes $O(g)$ bits. Scan
repeatedly, waiting on any unavailable crossing. A successful
read always reaches its true destination. No forward order is
sent.

## A changing route at the reverse steps

At each uninstalled reverse pair give the following local rule.

* For a two-column merge, the row has exactly one occurrence in
  each of its two children. Join their ports locally at each
  site.
* For a degree-one deletion, designate a crossing in the discarded
  history. If there are two occurrences in a surviving history,
  join those two locally at each site. If instead all three are
  in the discarded history, join the two other than the designated
  one at each site.

Leave unused ends blocked. The rule is a partial matching of
ports at each site. In particular, it supplies the bypass in $U$
in the two-in-$U$, one-in-$V$ case. When a pair is installed,
replace **all** its local rules by the original port crossings.
The local record costs $O(g)$ bits.

For every reverse target designate a crossing of its witness,
using the smaller child for a merge. Mark its source port
at one site and its destination port at the other. Let $m$ be
the largest power of two at most the witness mass. Give both
sites this scale. To query a still missing source start along
its fixed link and follow the current transitions for at most
$2m$ fixed links. Inspect each arrival **before** taking its
next transition, including the arrival at a blocked port. Every
marked, still missing destination of scale $m$ reached this way
is a candidate. Continue past candidates when a transition is
available.

**Progress under arbitrary earlier installations.** Take the
chronologically last reverse row that is still missing. All
later rows are installed. At any installed row the original
crossing stays inside its witness, since the witness consists of
whole original circuits. At an earlier missing reverse row, its
occurrences inside the witness are either absent or exactly
the two joined by its local rule. Indeed at deletion that row
had at most two occurrences left in continuing histories, and
if two, they belonged to a single continuing history. Later
merges can only carry these two together. No other missing row
can block the walk in the witness.

For this target temporarily cut the two designated ports free
from local transitions. In a merge their other local ports
belong to the child outside the witness. In a deletion the
designated ports were already terminal. On the witness there
are exactly two free ends. Consequently the query sees its true
destination before leaving the witness and within its length
bound. This argument continues to hold after installing any
other true pairs, even out of order. In particular a bypass can
split an older circuit. It need not preserve the relative order
of any earlier joins.

## Resolving false destinations in linear space

The encoder simulates a deterministic ideal run. At each step it
takes the first missing source in site order whose true destination
is among its candidates, and installs that pair. Progress proves
that the run finishes. The receiver must be able to follow it
without knowing which of the candidates is correct.

For each scale $m$ make a graph with one vertex per true pair at
that scale. Put an edge between two different vertices if at
**any state of the ideal run** the source of one sees the
destination of the other. Give both ends of every pair its vertex
colour in a proper colouring. With these marks, the receiver takes
the first source having a candidate of its own colour, and installs
that pair. By induction the receiver exactly follows the ideal
run. There is no need to distinguish candidates in states that
this run never visits.

Let $N_m,E_m$ be the numbers of vertices and edges. We have
$$
             N_m=O(g/m),\qquad E_m=O(gm^2).                     \tag{2}
$$
The discarded witness histories are disjoint. Among the smaller
children of merges, any two of masses in $[m,2m)$ are disjoint:
the parent of one has mass at least $2m$. This proves the first
bound. For the second, an arriving port has at most one predecessor
on a route, since the links and the current transitions are
partial bijections. Installing one pair changes transitions at
at most six ports. A source whose route changes must reach one
of those ports on its old route within $2m$ links. There are
$O(m)$ such starts, each with $O(m)$ destinations on the new
route. Together with the initial routes and at most $g$
installations this proves the edge bound.

Greedy colouring with the least available positive integer
gives a vertex a colour at most one plus its degree. Encode an
integer with its binary length in unary followed by its digits.
By concavity, the cost at a nonempty scale for colours and scales
at both sites is at most a constant times
$$
 N_m\left(1+\log m+\log(1+2E_m/N_m)\right)
                =O\left(\frac{g}{m}\log(2m)\right).
$$
Here $x\log(1+a/x)$ increases with $x$. Summing over powers of
two gives $O(g)$ bits and proves (1).

## Binary one-fifth bound with linear remainder

The same argument gives, when the binary row rank is $g-b$,
$$
       \log\#\{\text{matchings}\}
           \le\frac{g+4b}{5}\log(1+g)+O(g).                    \tag{3}
$$
Use the elimination of [one fifth by propagating two-entry returns](one-fifth-by-propagating-two-entry-returns.md)
on a nonsingular minor of order $g-b$, supplying the $b$ omitted
rows. This uses at most $(g-b)/5$ further seeds. Its bounded
forward witnesses use $O(g)$ mass in total by deleting the
largest participating history, hence are read literally as
before. There is one extra kind of reverse step to check.

A local inverse block has at most five rows, a discarded column
$j$, and at most five other columns $X$. They all terminate or
only $X$ merges into one surviving column. In the latter case
omit the largest member of $X$ from the witness basis. Over
$\mathbb F_2$ the surviving combination uses every member of
$X$, with coefficient one. Keep $j$ separate and terminate its
history. The block witnesses are sums of basis histories,
isolating one target among the block rows. All surviving columns
vanish on the whole block. Each block row has at most three
original occurrences, so its continuing history uses either
zero or two. Record the corresponding local bypass just as
before.

Give each target the scale of its actual witness mass. Every
witness uses at most six histories, each either terminated or
at most half its parent mass. At scale $m$ at least one used
history has mass at least $m/6$. Summing the smaller-child
bound over dyadic scales above this threshold and counting at
most five targets per block still gives $N_m=O(g/m)$.

During a query allow at most ten exceptions to the deterministic
transition, each a move to any port of the same site. These
include a move at a blocked port. Indeed in the last unfinished
block choose any unfinished target. On that witness its own
two sites and the sites of its at most four block mates may
require different local joins from those recorded. A simple
path uses at most one local join per such site. All earlier
missing rows use their recorded bypass whenever touched. This
proves progress, including when some block mates have been
installed ahead of time.

With any fixed exception budget $q$, the number of destinations
in $2m$ links is $O_q(m^{q+1})$, by choosing exception times,
ports and stopping time. The same estimate holds backwards for
starts reaching one changed port. Hence the conflict graph now
has $O_q(gm^{2q+2})$ edges, still costing $O_q(g)$ bits by the
same sum. Taking $q=10$ proves (3). This last argument uses
binary cancellation. Over other fields a vanishing sum can
include three nonzero occurrences at an uninstalled site.

[Checks of the routing, out-of-order installations, colours and inverse blocks](verify_cubic_parity_decoder.py)
