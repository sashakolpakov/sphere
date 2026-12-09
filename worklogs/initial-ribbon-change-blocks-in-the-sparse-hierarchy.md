# Initial ribbon change blocks in the sparse hierarchy

The sparse hierarchy has a linear number of distinct initial
cohort turns and of adjacent-level side-change BLOCKS. This is
stronger than counting named bin pairs, but weaker than a complete
relative regular-neighbourhood replacement. In particular, an
old stack on one edge at a newborn turn is not priced by calling
that turn one type.

Use the family and physical edge identities in
`sparse-run-permutation-source-with-linear-cohort-edges.md`.
Let B be the total number of noninitial adjacency births and N
the number of working nodes in the blocks. Both are O(m).

## Two-edge turns have at most two births per new chord

An interior turn of a processing word is its ordered pair of
physical edges ab,bc. If both edges in a child turn are inherited,
then a,b,c were consecutive in the parent and all three were
allocated to that child. The child turn was already the parent
turn. A new turn must therefore touch a newly born chord.

Each new chord has only two endpoints and creates at most two
interior turns in its birth word. Thus the number of initial
turn types is at most

    (g-2) + 2B,

using the shared initial g-bin path, with the obvious zero bound
when it has no interior turn. Word-start and word-end occurrences
add O(N) boundary types. The types use physical edges; equal
endpoint names in different birth components are not identified.

The two faces at an inherited turn actually continue through the
parent-child interface: the consecutive trivial-wall deletions
identify ab and bc with their literal fine-bank maps and common
endpoint germs. This is the initial two-sector rectangle audited
in `sibling-run-stacks-and-already-present-wall-helpers.md`.

## New disk-side lists agree during an inherited turn lifetime

Suppose a,b,c stay consecutive in a child of the current split.
They lie inside one monochromatic allocation run. If that run is
internal, the sibling gap disk traverses both ab and bc, in order.
If it is an end run, no internal sibling-gap disk traverses either
one. No disk born at this split ends at the middle bin b.

Consequently the chronological list of NEW gap disks acquired
during this common turn lifetime is identical on its two edges,
with matching orientations. This statement does not include
unmatched disk stacks already present before the turn was born.
In particular an older disk whose return edge is ab can meet ab
without meeting bc; that material earlier-gap interface survives.

## Side changes occur in a linear number of initial blocks

At a parent node take its allocation word and the allocation
words of its two children. Mark the parent's run boundaries.
Pull each child-run endpoint back to that label's actual position
in the parent word, marking the immediately appropriate cut
before or after it. Add the bounded word-end/minimum positions.

Between successive marked cuts, all visible labels have the
same immediate child and the same next child. Thus both side
assignments are constant on that entire block of inherited
adjacencies. The number of blocks is

    O(1 + q_parent + q_left + q_right),

where q denotes an allocation run count and a leaf has q=0.
Every node's q occurs only in its own and its parent's bound.
Since sum q = B + 2(number of internal nodes), the total initial
block count over the hierarchy is O(N+B)=O(m).

This is a block count, not a bound on individual changed edge
incidences. One long inherited block can switch side as a whole;
charging each of its edges separately would reintroduce its
length. The marked source pocket of a node lies at its own
minimum, the final letter of its processing word. There are
only O(N) such actual source pockets, but a joint construction
must preserve their attachments through the surrounding strips.

## Both directions still require geometric custody

For the forward direction, from the native sphere to a rounded
neighbourhood of the disk complex, the linear ledger identifies
candidate constant-width strip types. It does not establish that
all unmatched old stacks, source pockets and disk-side cyclic
orders fit their two actual boundary collars without further cuts.
Each gap disk has two ribbon sides; their matching cannot be
replaced by an unregistered list of bin names or disk counts.

For the reverse direction, a free disk/chord pair in the CW
complex has no earlier DISK using its chord after later disks
have been removed. Hence the abstract reverse-birth collapse
does not substitute a new long boundary path into an earlier
disk. But the physical returning edge can still have non-wall,
initial-gap, trailing-gap and fixed source incidences outside
that disk complex. Their charts must be retained or replaced
jointly. The O(N) number of end gaps does not bound their full
perimeters.

Accordingly this note supplies a linear initial endpoint/change
ledger in both word directions, not an O(m) ball replacement.
The remaining geometric task is a joint strip replacement whose
two collars retain the old stacks and protected ports, with cost
controlled by this ledger rather than by their strip lengths.
