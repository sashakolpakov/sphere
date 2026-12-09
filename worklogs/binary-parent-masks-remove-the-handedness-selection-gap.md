# Choosing the favorable queried child of a binary parent

The fixed Gaussian clock forest has a linear supply of bounded binary
parents. This permits a report that works on exactly one semantic side
of every parent. The remaining requirement is a geometric report for
that side's first queried child; the child need not be a disposable leaf.

## A fixed linear supply

Use the fixed forest from
[the Gaussian clock count](gaussian-clock-entropy-and-cheap-fixed-forest.md),
with B=2^h, n=Bh, Q=Theta(n) queried slots and

    |P| >= h^Q exp(-C_0 n),
    sum_v log(1+L_v) <= C_1 n.

Here L_v is the original interval length at query v. The independently
audited chain argument in
[the sparse-clock note](sparse-antichain-clocks-for-the-gaussian-program.md)
gives at least c_0 n query leaves, for a fixed c_0>0.

In a rooted forest with zero, one or two children per vertex, the
number of binary vertices equals the number of leaves minus the
number of roots. There are at most B roots. Thus eventually at least
3c_0 n/4 parents are binary. Choose a fixed K large enough that
C_1/log(K+1)<c_0/4. At most c_0 n/4 vertices have L_v>K, leaving at
least c_0 n/2 binary parents with interval length at most K.

Take the inclusion-maximal intervals among these eligible parents.
Query intervals in a base are nested or disjoint. Each maximal interval
contains at most K query vertices, so their fixed, disjoint collection
has q>=c_0 n/(2K) members. Both immediate query children x_L(p), x_R(p)
exist for each selected parent p. Each child is the FIRST query of its
own interval. Before it there is no data cut in that interval; after
it there may be further queries, at most K in the whole parent interval.

## The handed conditions are complementary

Use the ordinary indices derived by the geometry agent and recorded in
[the deliberate-crossing note](deliberate-guard-crossing-and-packet-residues.md).
The formulas describe the proposed interpacket readout, subject to its
actual geometric custody premises.

For an EVEN interior parent index i>0, write k=i/2=2^a u with u odd.
The L-side uses a left-endpoint reserve at index k. After a pools its
guard is favorable exactly when u=3 modulo 4. The R-side uses a
right-endpoint reserve at index k-1, which has a trailing ones. After
those pools its index is u-1, favorable exactly when u=1 modulo 4.

For ODD i, the initial opposite seam is interpacket on the L-side
exactly when i=3 modulo 4, and on the R-side exactly when i=1 modulo 4.
Thus exactly one semantic side is favorable at every nonexceptional
index. Reflection is not a free choice at a fixed child: instead choose
the genuinely queried child on the favorable side.

For even indices a>=J means i is divisible by 2^(J+1). Across clean
nodes at most Q/2^(J+1)+O(B) parent events satisfy this. Odd reports
have the prescribed bounded next-clean transition. Choose one fixed
sufficiently large J. Removing these long waits and the O(B) exterior
cases leaves at least q/2 of the fixed binary-parent candidates. This
counts distinct parents and assumes no random residues.

## Fixing choices preserves entropy

For each program choose a common cardinality q' of surviving parents
and their favorable children. Parent masks and handed choices number
at most 3^q=exp(O(n)). Pigeonhole one pattern. At least h^Q exp(-O(n))
full programs remain, with one FIXED set A of q'=Theta(n) chosen child
identities. Fix all query depths outside A; this costs at most
h^(Q-q'). The surviving A-clock records number at least

    h^q' exp(-O(n)).

The parents and the descendants of each selected child root have known
clocks. There is no independence assumption about residues and clocks.

If the report additionally needs first-live sides at both data
endpoints, apply the proved independent clean class bits BEFORE final
pigeonholing and complement-fixing. For a fixed program and chosen
parent/child the two clean prefixes are distinct, so success probability
is 1/4. The existing expectation argument retains a positive fraction
of candidates and a common bit table and mask at exp(O(n)) further
cost. This uses only clean class freedom, not a new dirty pairing phase.

## Causal inverse and geometric limitation

The ordered-parent inverse applies to these child roots. An unrevealed
selected child has an unprocessed parent and hence a strictly later
clock. Every other potentially queried slot has a known clock. Read
the report at the identified parent event and continue replay. The
first-clean-release and completed-sibling variants also apply under
their existing timing and actual-report hypotheses. The counting
argument does not require the selected child to have no descendants.

The GEOMETRY may require that restriction. Relocating a one-use leaf
does not validate relocating a child root with queried descendants.
The chosen child can be up to K original slots from its parent. A
suitable extension must reach its actual source, preserve its semantic
split and remaining original slots, and leave the bounded subsequent
queries with valid sources. It must also supply the favorable odd-index
opposite-bank case and full custody of the deliberately crossed record.
These are material requirements, not consequences of this mask lemma.

This reduction removes the need to prove that an arbitrary preselected
LEAF mask meets a favorable residue. It replaces that gap by a bounded
interval source extension, retaining the superexponential input entropy.

## Independent review

The inverse agent independently checked the binary-parent identity,
the bounded disjoint interval extraction, both pigeonhole steps and
the retained h^q exp(-O(n)) count. It confirmed the need to follow the
actual child root's query rather than assuming it is the flank station.
