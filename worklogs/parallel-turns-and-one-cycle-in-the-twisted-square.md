# Parallel turns and one cycle in the twisted square

There is an exponential bound in the
[involutive square](positive-triples-with-fixed-letters-in-the-universal-twisted-square.md#the-group-before-changing-the-banks)
when $Z$ has just one cycle. It suffices to test the rank modulo two.
The proof uses a decoder for subcubic graphs that also works with
bridges, disconnected components and arbitrary port correspondences.
More generally the estimate is exponential when the number of
$Z$ cycles plus the binary rank defect is $O(n/\log(2n))$.

## The fixed graph theorem

Each site has at most three distinct ports. Fixed links $A$ pair
the ports, giving a multigraph on the sites. The unknown registration
pairs distinct sites of the same degree and matches their ports by
a bijection. Denote the resulting pairing of ports by $C$. Use the
alternating circuits of $A,C$ as columns and the pairs of sites as
rows, putting the parity of appearances of a pair in a circuit in
its entry. An appearance is a single $C$ step.

**Theorem.** If the fixed graph has no $K_4$ minor, at most
$\exp(O(n))$ registrations have full row rank over $\mathbb F_2$,
where $n$ is the number of sites. More generally suppose deleting
$r$ fixed links makes the graph $K_4$-minor-free. If the number of
rows minus their binary rank is at most $d$, the count is at most
$$
                      \exp(O(n))\,(r+d)! .                     \tag{1}
$$
The constants are absolute. We prove the full-rank case first
and then give the changes for (1).

We use the elementary property that a simple graph of minimum
degree three has a $K_4$ minor. Here is a proof. A connected simple
graph without such a minor on at least three vertices has a vertex
of degree at most two outside any specified edge $e$. Induct on size.
At a cut vertex restrict to a component away from $e$, together with
the cut vertex, and specify an edge there incident to the cut vertex.
Two vertices in the restriction suffice by inspection. In the
absence of a cut vertex, at a separating pair restrict likewise
keeping both vertices, adding their edge if absent and specifying
it. This is a minor since the omitted side supplies a path between
the pair. In each case the vertex found has the same degree in the
original graph. A triangle satisfies the claim. In the remaining
case the graph is 3-connected on at least four vertices. Take a
cycle omitting a vertex (deleting a vertex leaves minimum degree
at least two). A component outside that cycle has at least
three neighbours on it. Contract it and shorten the three arcs
between selected neighbours to single edges. The result has
a $K_4$ minor, a contradiction.

Thus as long as any sites remain there is a site of degree at most
two, a loop or a parallel pair. We use that property on successive
minors. The [cubic parity decoder](linear-decoder-for-cubic-parity-pruning.md)
will be applied to a new system of links, because a parallel move
can change both the current sites of a generator and its port map.

## Elimination with the registration known

Use **current** ports, links and crossings. Keep disjoint histories
of the columns, initially one original circuit each. A merger
unites histories. Terminated histories never return. Each current
port is still an original port, and its original circuit belongs to
the history of its current circuit. Keep the whole history even
when a segment disappears. We explain the moves under the
inductive assumption of full row rank. An empty graph requires no
moves. A site of degree zero would give a zero row.

* At degree two the two occurrences of the pair belong to distinct
  columns. Join the two ports on each of its sites locally, removing
  the sites and concatenating links. This merges the two columns.
  Their sum has zero in the deleted row. In the remaining rows
  this replaces the two columns by their sum. The same elimination
  over the field preserves full row rank.
* At degree one delete the pair and its entire incident circuit.
  More generally at degree three with a loop on one site, two
  occurrences follow consecutively on the same circuit. Delete
  the circuit of the third occurrence, which may contain all three.
  In either case the deleted row has a single nonzero entry in
  this column. Erase all its ports, including the corresponding
  appearances of other pairs. Any two continuing occurrences of
  the deleted pair are bypassed locally on the site opposite the
  loop. The loop and its two crossings then disappear. Thus the
  surviving columns are restricted to the surviving rows. This
  preserves full row rank even when site degrees drop.
* Otherwise use two parallel links between cubic sites $p,q$.
  Call their ports $p_1,q_1$ and $p_2,q_2$ in corresponding order,
  and the other ports $p_0,q_0$. If $p,q$ are registered to each
  other, record that fact and the port map. Suppress their
  crossings with weight zero, simply deleting that row. This joins
  the two exterior ends if present, since the interior has only
  those two ends. Closed circuits with no ports left can be
  discarded as zero columns.

In the **other parallel case**, the two registrations at $p,q$
are different rows $x,y$. For $j=1,2$ the two occurrences at
$p_j,q_j$ are on the same circuit. Thus $x+y$ is supported by
the two occurrences at $p_0,q_0$, which must be in distinct
columns by independence. In particular there cannot be a third
link directly between the sites. Replace $x$ by $x+y$ and use
the degree-two elimination of that row, retaining $y$.

Here are the exact port operations. Delete $p,q$. Bypass
$p_0,q_0$ in the fixed links, joining their two exterior ends.
Across the two former mates of $p,q$ register
$$
                    C p_j\ \longleftrightarrow\ C q_j
                              \qquad (j=0,1,2).
$$
For $j=1,2$ this compresses a two-crossing segment to one
crossing, counted once in the retained row. At the third ports,
each old circuit has a single cut. Joining at both the fixed
and the registration ends unites the two circuits. The retained
row has one crossing here, exactly its old contribution at $q_0$.
All other rows see the merger. This proves the asserted matrix
operation, so the rank stays full. Call this move a **splice**.

All fixed graph operations use only deletions and suppressions.
In particular at a parallel step one can retain a single interior
edge temporarily and suppress its two ends. Components and
isolated zero columns may disappear. The history assertion on
surviving ports follows at each step from the circuit descriptions.

## Encoding the fixed part without times

For every original site record one of the following roles with
the indicated original ports, at constant cost.

* For either parallel case mark the two interior ports and the
  third port. Distinguish a splice from a known pair.
* At a degree-two elimination mark the two continuing ports.
  At a loop elimination with a continuing circuit mark the
  two bypassed ports at the site opposite the loop.
* Other ports of nonparallel removals need no fixed bypass.

The parallel partners $p,q$ can be recovered **before** learning
any registrations. Use the original fixed links, the indicated
nonparallel bypasses, and the third-to-third bypasses at all
parallel steps recovered so far. Trace from a marked interior
port up to the next interior port or until blocked. Every true
interior link at its deletion lifts to a path whose internal
transitions are just earlier bypasses. No interior port of
another parallel step is internal to that path. Thus any trace
that reaches an interior port has found the true other end,
even if bypasses from later steps have been installed. The
earliest unresolved parallel step has both traces available.
Install the partner information and its third-port bypass.
This recovers all parallel partners and interior port orders.
A loop on the side of the loop elimination itself supplies no
exterior bypass. Discarded circuits require no marks of their
deletion times.

## An anonymous copy of each splice

Every original site is in a splice or survives to a **terminal**
removal, including the known parallel case. On the sites take
the original registration edges and add an edge $p q$ for
each splice. These form disjoint paths joining terminal sites.
Indeed each splice joins two different current edges, viewed
inductively as paths. No cycle can close. A site that loses
a port can never subsequently enter a splice, since a splice
requires three ports. Thus on each path the port maps at splices,
matching $p_j$ to $q_j$, and the original registrations transport
all the initial ports from one terminal to the other. Earlier
retirements can restrict this transport but cannot change it.
The terminal sites of a path are exactly one terminal removal.

Take an anonymous copy of each path, in its order from one
terminal $T$ to the other $U$. Associate this description only
with $T$, marking the source terminals. Include the path length
in unary, port maps along the path, port orders in the anonymous
splice copies and any bounded local marks specified below.
There is **no address** of an intervening splice or of $U$.
Use the original ports at $T$ to name the starting copy. The
other end is a copy of the opposite terminal with a bounded
number of port names. All this costs $O(n)$ bits.

Use the following new graph of ports.

1. On the physical sites keep all original fixed links. On
   the copies put a fixed wire for each original registration
   crossing along the given paths. Each port now has one fixed
   link on its own side.
2. A true installation connects a physical port to its copy
   as a transition. Install $T$ to its starting copy at once.
   For the known parallel pairs install the other end as well.
   The unknowns are one physical $U$ matched to one anonymous
   path end, and one physical splice block matched to one
   anonymous splice block. Within each installation any
   bounded port bijection may be supplied on the physical
   block. With all installed, each original circuit is traced
   with each crossing replaced by a transition, one wire and
   another transition. The original registration is recovered.
3. At an uninstalled splice use the three local bypasses
   $p_j\leftrightarrow q_j$ at both the physical block and
   the anonymous block. At an uninstalled terminal use the
   degree-two bypass on both sides for a merger. For a
   loop deletion pair the two loop occurrences on both
   sides, even if both are discarded. At a degree-one deletion
   no local bypass is needed. All other ports of an uninstalled
   terminal are blocked.
   These rules have constant cost per block. Installation
   replaces the local rules on both matched blocks.

For clarity, the fixed bypass used in computing the parallel
partners was a rule on the **fixed graph of the elimination**.
The three bypasses just described are rules for the **query
graph**, which retains all original links and does not discard
any wire.

## Why a short query always succeeds

Give an original circuit one unit of mass per original link
and one per copy wire corresponding to a crossing. The mass
over all initial circuits is $O(n)$. For a merger use its
smaller child history as witness. For a terminal deletion use
the discarded history. These choices apply to the actual
elimination, with witnesses recorded only through the local
marks and scales below.

Mark a source on the physical block of each unknown, and a
destination on the copy at the corresponding port. For a
splice choose the one of $p_0,q_0$ on the chosen child. At
a degree-two terminal use the port at $U$ in the chosen
child. At a deletion use the port at $U$ of the occurrence
to be discarded, taking the third occurrence in a loop case.
Record on both sides the scale $m$, the largest power of two
not exceeding the witness mass.

Start at a missing source along its fixed link. Alternate fixed
links and current transitions, testing arrivals before taking
the transition, for at most $2m$ links or until blocked. Any
still missing destination of this scale seen at an arrival is
a candidate.

Take the **last** unknown still missing in the actual elimination
order. Its true destination is a candidate. To see this, use the
whole original circuits of its witness in the doubled graph.
Every installed transition stays inside or outside this set
because it connects a port to its own copy. This includes any
earlier or later installation. At an earlier missing splice
the two ordinary port pairs are each in a single history at
its deletion, by the corresponding interior link. Its third
port pair lies in a single history after its merger. Each of
these three pairs therefore stays together in any later
witness, both physically and in the copy. At an earlier
missing terminal, any ports in this witness are exactly the
two continuing ports or none. In particular previously
discarded occurrences cannot block the query.

At the target itself the ordinary pairs in a splice stay
together, and each distinguished port has its local partner
outside the chosen child. For a degree-two merger the same
is true of the two ports. At a deletion the distinguished
ports are blocked. The local bypass on the other two occurrences
in a loop case stays entirely inside or entirely outside the
witness.
On restricting to the witness and cutting the two marked
ports free, the only free ends are the marked source and
destination. They are connected by a path of mass less
than $2m$. This proves progress after arbitrary correct
installations. The receiver does not have to reconstruct an
elimination chronology.

To resolve false candidates use the
[conflict colours](linear-decoder-for-cubic-parity-pruning.md#resolving-false-destinations-in-linear-space).
In an ideal run install the first missing source seeing its
true destination. For each scale join two distinct unknowns
if one sees the other's destination at any stage of that
run. Give each unknown the same proper colour on both sides.
With these colours the receiver follows exactly the ideal run
by installing the first source seeing a destination of its
colour and scale. The number of vertices at scale $m$ is
$O(n/m)$, since discarded histories are disjoint and two
selected smaller children of that scale are disjoint. There
are $O(nm^2)$ edges. Indeed a single installation changes
only a bounded number of transitions, each reachable on the
old routes from $O(m)$ starts by reversibility. Each changed
query can add $O(m)$ candidates. This also covers the initial
queries. Greedy colours at most degree plus one, and the
scales themselves, require $O((n/m)\log(2m))$ bits by
concavity using self-delimiting integers. Summing gives the
claimed exponential bound.

## A defect and a fixed-link deletion set

Fix a set of $r$ links as in (1). For the elimination discard every
original circuit meeting those links, including all its ports on
both sides of each appearance. There are at most $r$ such columns,
so the new row defect is at most $r+d$. The active graph is a
subgraph of the required minor-free graph. Keep the original
untrimmed links in the final query graph. This first discard
requires no addresses.

Allow a column to consist of several circuits, using their total
parities. Keep one history per column, containing the original
circuits of **all** its surviving ports. No history ever splits.
Give the following exceptional steps a seed, meaning that their
true physical-to-copy identification is supplied.

* Remove a degree-zero pair as a seeded terminal. This includes
  sites of original degree zero, for which the identification of
  the terminal itself still specifies a mate despite the lack of
  ports.
* At degree two, if both occurrences belong to one column,
  perform the same two local bypasses, keeping any resulting
  circuits in that column. Seed the terminal.
* In a splice, if $p_0,q_0$ belong to one column, use the same
  operations and keep any resulting pieces together in that
  column. Seed the splice. If the two third ports are linked
  directly, the fixed bypass has no exterior ends.

In the second case the removed row is zero. In the third, after
the indicated row addition it is zero. The ordinary parallel
segments still compress from two crossings to one and there is
one crossing in place of the two third occurrences, counting
exactly the retained row. Thus in all three cases the defect
falls by one. A now empty column can disappear. Ordinary mergers
and eliminations at rows of weight one preserve defect, deleting the
**entire grouped column** in the latter case.
Removing a known parallel pair restricts the rows and cannot
increase defect. These statements give a total of at most $r+d$
seeded steps.

Use the same fixed bypass marks for these degree-two and parallel
steps. Every disappearing site remains available in the original
query graph. For the $b$ seeds, flag both the physical blocks
and the corresponding anonymous blocks. Give their bijection in
$b!$ choices and their bounded local maps. A terminal of original
degree zero uses a path of just the two sites. On that path the
known starting terminal and the supplied identification of the
other end encode the pair. Other paths still use the full original
port sets. Install the seeds before any queries. For the remaining
targets, a history of several circuits has the same closure
property under all earlier local rules. After restricting to its
original links and wires, the component containing the marked
source must contain the only other free port even if many other
components are present. The progress and colouring proofs now
give (1).

## Application to the square

Fix $Z$ full and let $B$ be an involution. Set
$D=BZ$, $Y=DBD^{-1}$ and require $c(Z)+c(YZ)=k+2$ for
$k$ transpositions of $B$. Then $Y$ is a noncrossing
matching in the $Z$ order, possibly with fixed points.
Indeed the $k$ transpositions must all split cycles, and
two interlaced ones could be applied first to violate that
bound. Mark the active sites $i$ at which $Bi\ne i$.

Use one pole for each active site. The signed letter $u_i$
goes from $Bi$ to $i$, with $u_{Bi}=u_i^{-1}$.
At inactive sites put $u_i=1$. The square equations read
$$
                   u_i\, u_{Di}\, u_{DBi}^{-1}=1
$$
once per pair. The fixed turn graph is known from $Y,Z$
and the activity bits. Keep $i\to Zi$ for each active $i$,
and all $Y$ links, then suppress every inactive site of
degree two and drop isolated inactive sites. Indeed the
turns before erasing inactive occurrences join $i$ to
$BDi=Zi$, $Di$ to $DBi$, and $ZBi$ to $Bi$. At an
inactive site both an incoming retained arrow and a $Y$
link are present, or both absent. The active sites have
degree at most three. Their registrations pair opposite
poles of each letter and match its occurrences. The
alternating circuits are precisely the rows, so triviality
of the group implies full row rank of the pair-by-circuit
matrix. All fixed graphs used here are minors of the circle
and a noncrossing matching. They have no $K_4$ minor,
also seen directly by preserving the circular order under
the deletions and suppressions and using an innermost chord
to find degree at most two in a simple graph.

The masks and $Y$ have exponential inventory, for example
by a bit and a partial parenthesis word per site. The
port names can be chosen from this data before counting. By the
fixed graph theorem the number of possibilities for $B$ is exponential. Thus the one-cycle case of the square
is exponentially bounded, with no positivity or bank
restriction. The proof permits any number of fixed sites.

For arbitrary $Z$ with $v$ cycles require the same cycle equality
and transitivity of $Y,Z$. Join the cycles one at a time. With
current order $R$ starting at $Z$, take a $Y$ pair $(a,b)$
joining two different $R$ cycles. Replace $R$ by
$R(R^{-1}a\ b)$. This joins the two cycles and splits one $YR$
cycle since $YR(R^{-1}a)=b$. Connectivity persists. Thus after
$v-1$ transpositions there is a full cycle $T$ with $Y$
noncrossing in its order, differing from $Z$ at at most $2v-2$
arguments. In the turn graph delete every link using a retained
original arrow $i\to Zi$ with $Ti\ne Zi$. This costs at most
$2v-2$ links, including after suppressing inactive sites. The
rest is a minor of the circle $T$ with its noncrossing links.
Consequently the number of $B$ for fixed $Y,Z$ on $n$ names and
binary defect at most $d$ is at most
$$
                      \exp(O(n))\,(2v-2+d)! .
$$
The same bound holds up to simultaneous renaming when $Y,Z$ vary.
Number the sites in $T$ order. Both $Y$ and $Z$ are prefixes of
that cycle in transposition length, each with at most Catalan
inventory. This proves the stated range of exponential growth
for these counts.

[Checks of the mergers and the decoder](verify_parallel_turns.py)
