# Exponential count for iterated loop deletion and single-return closure

Use the [fixed return dictionary](first-return-free-group-and-hamiltonian-anchor-count.md)
for a first-return fibre on d slots. For each true endpoint assume
the chosen two-return ribbon map is planar. Its dual graph has the
known discs p(i) and oriented edge i with tail O_i and head H_u(i).
The cyclic order around each disc alternates O_j, H_j, O_Delta(j).
At the same time this edge gives w(i)=gamma^(-1)u(i).

Start with no installed edges. Permit a true new pairing when
either of the following holds.

* Its two flags lie in the same component of the installed dual graph.
* Its w-arrow closes an open installed directed path from its
  terminal vertex to the start of that same path. Initially a slot
  is an open path of length zero.

The number of endpoints admitting any complete installation order
by these two rules is at most exp(Cd), independently of the degrees
and of the number of alternations of the rules. If r arbitrary
additional pairs are supplied as seeds, the corresponding bound
is exp(Cd) r!.

## Decoder

Mark the role at both endpoints of each true pairing according to
one valid witness order. This uses a fixed palette. The first rule's
marked flags are the active ports in the planar ribbon decoder.
The second rule's edges attach at unmarked flags in that decoder.
Initialize one small disk per dual vertex and a directed singleton
path per slot.

For the active ports on each initial disk encode every true local
pair as a noncrossing partial matching. Whenever installing an
unmarked band merges two connected ribbon components, reveal every
active true pair that has just become local. Both ends must be on
the newly joined contour and must come from opposite prior contours:
the ribbon surface lies in the final component sphere, and a band
outside a connected subsurface has both ends on one boundary
contour of that subsurface. The cross pairs are noncrossing.
Sew the discovered local bands at once; issue their corresponding
w-arrows as deterministic pending updates. At an unmarked split
within an existing component no pair becomes newly local.

Here one may use verbatim the two contour potentials and component
mass estimate in the [planar seam encoder](vertex-link-seam-code-for-handlebody-completions.md#paying-for-the-actual-port-selections).
They bound the actual named cross-pair choices over all mergers by
O(d) bits. An unmarked band consumes no active ports. A local marked
edge discovered at a merger splits the corresponding contour. The
estimates depend only on these ribbon operations, and allow multiple
contours, unequal degrees and a disconnected final union of spheres.

Every newly known w-arrow either merges two directed paths or closes
one. When a path is born, query one bit asking whether its missing
terminal-to-start arrow is a true edge of the second role. A positive
answer gives both labels and hence the actual missing ribbon band.
Put it on the deterministic queue. Query the initial singleton
paths too. There are d initial paths and at most d-1 path mergers,
so all these answers cost O(d) bits. Once a path's closing arrow
is its true next arrow, no other true edge can extend that path.
Simultaneous discoveries and queued updates can be processed in
original slot order. Each true edge is installed at most once in
each chart; repeated notifications of an already known edge can
be discarded.

After exhausting the queue the two charts contain the same pairs.
Every true marked local pair in one connected component has already
been discovered. Every remaining true second-role edge closing its
own path was queried when that path formed. If an edge remained,
take the earliest unrecovered edge in the witness order. Its earlier
edges are installed, so its designated rule is enabled; this
contradicts exhaustion. The decoder does not receive the witness
order. To allow r arbitrary seeds, mark their tail and head slots,
transmit a bijection of these sets in r! ways, and queue their
bands as unmarked. Front-loading preserves both enabling conditions
for every still missing true edge.

Algebraically, an installed edge equates its two endpoint potentials.
The first rule can discard any edge which has accordingly become a
loop. The second rule uses a third-return word with just one edge
not yet installed; all its other edge differences have become the
identity. With zero arbitrary seeds, full installation kills the
entire free pair group, giving a sphere in the full connected
anchor. This proves exponential counting for the iterated form of
that normal-generation certificate. Third-family words can also
give relations among several live differences. Counting the
resulting sphere completions remains open.

For a uniformly sampled member of a fixed-anchor family of size
M_d, the probability that at most R freely supplied pairs suffice
for this procedure is at most exp(O(d)) R! / M_d. In particular a
family with log M_d >= d f(d), f(d) tending to infinity, cannot
have a positive proportion with R=o(d f(d)/log d). This applies
also to the thin scale f(d)=log log d.
