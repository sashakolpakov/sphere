# A reusable selector would give a direct set-partition lower bound

This is a sufficient geometric target for the superexponential sphere
lower bound. It does not assert that the selector exists. In particular,
the missing selector must preserve actual source identities and group
membership, not supply a list of assignments as external annotations.

Fix integers m>=g>=2. Start with m recoverably ordered proxy stations.
Require that this order is carried by an actual marked cycle or path,
with a root and direction priced by a finite palette and polynomial
root ambiguity. The first g stations are seeds of distinct groups.
Assign each of the remaining m-g stations independently to one seed's
group. A material selector is to produce an S^3 triangulation with:

* all original station indices recoverable from that marked source;
* the partition into the g groups recoverable by actual incidences;
* size at most C m+F(g), where C is absolute and F(g) is finite;
* at most exp(A N) choices of the required finite marks and reconstruction
  data on any unmarked N-tetrahedron output, with absolute A.

The bins need no separate ordered names: the source index of the unique
seed in each group names it. Thus there are exactly g^(m-g) distinct
partitions in this restricted family. If a correct marked decoder can
give several partitions, its ambiguity must also be included in the
displayed exp(A N) bound.

For N_0=ceil(C m+F(g)), the number of unmarked sphere triangulations of
size at most N_0 supplied by such a construction is at least

    exp((m-g) log g - A N_0).

If the construction permits polynomial root or size factors outside
that bound, subtract O(log N_0) from the exponent. Taking
m>=max(2g,F(g),1) gives N_0<=C' m with an absolute C'. Consequently
the logarithm of this count divided by N_0 is at least

    (log g)/(2C') - A - o(1),

which tends to infinity with g. A size pigeonhole loses only a factor
N_0 and gives the same conclusion along actual output sizes. In
particular no uniform exponential bound in the tetrahedron count is
compatible with such a selector. Extending a lower bound to every exact
size, if desired, additionally uses an independently justified padding
and inverse argument; it is not asserted merely by the pigeonhole.

More generally N<=C(g)m+F(g), with C(g)>=1 and C(g)=o(log g), suffices.
Choose m so large that F(g)<=m and g<=m/2. The rate then grows at least
as a constant times log g/(1+C(g)), after the same exponential marking
loss. Existence for every fixed finite g with arbitrary per-proxy
constant C(g) is insufficient.

This target uses one static source batch. It needs no future native data
query, timestamp vertex, temporal source, or pending-cohort birth inverse.
Those mechanisms remain relevant to the weaker clock-specific
[coarse-bin reduction](coarse-clock-bins-and-anonymous-proxy-groups.md),
where geometry need only handle the assignments realized by the counted
clock programs. A selector for arbitrary interleavings is stronger and
would settle the counting problem directly.

For one possible implementation process the groups in sequence and
permanently retire a selected subset of the current register. At a
nonempty stage with k selected proxies there are at most k selected runs
and 2k class transitions. The new
[independent surviving strips](one-sided-subregister-extraction-and-late-bin-pooling.md)
permit keeping a forest of registers: only a register yielding at least
one newly selected proxy is visited. The total local extraction cost
is linear, and its local receipts can be exported to one original
physical edge at linear additional cost. A single reusable survivor
register is therefore unnecessary for that part of the target. The
unproved operation is observable pooling of the local receipts by their
global bin, at a cost compatible with the rate above and preserving
the static source-index associations.

Root derived the direct seeded-partition reduction after independently
reviewing the coarse clock-bin count. It isolates the exact uniform-cost
selector being investigated, rather than assuming its reusability.

The inverse agent independently audited the seeded count, the absolute
marking constant, the startup amortization, and the distinction between
unbounded exponential rate and an assertion at every exact size.
