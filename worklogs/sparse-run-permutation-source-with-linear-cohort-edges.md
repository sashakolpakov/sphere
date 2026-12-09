# Sparse runs give superexponential source information with linear cohort edges

There is an explicit permutation-block family with

    exp(Omega(m log log g))

different indexed source partitions, O(m) physical between-bin
cohort edges, and NO future source-proxy visits. This is a rigorous
input family and schedule for the lower-bound search. Its long
working-wall sectors are still unpriced below the entropy scale;
no superexponential sphere count is concluded here.

## The source and sparse synchronized schedule

Let g=2^h-1. Use one fixed perfect ordered binary min-Cartesian
tree T on the g source positions of every block. A heap labeling
of T assigns every parent a smaller label than its descendants;
inorder reading gives the source permutation. Separate r blocks
by fixed dummy sources retired in one common initial visit.

Process the ordinary bins in decreasing numerical order. For bin b
clone precisely the rooted connector to its source occurrence in
each block, together with the common trunk. Equivalently node v
is cloned exactly for b in its descendant label set C_v. These
are connected rooted subsets of the actual original working tree.

The owner of v is min C_v, so its source is written on v's LAST
visit. One may use the already checked private-proxy detachment
at that visit: its two physical proxy cores then receive no
future A-U clones. They and their birth/end cells are constant
fixed stock per source. Later ancestor-only updates omit this
one-node proxy pocket. No claim that the parallel proxy pair is
a single edge is used.

The common separator archive has O(r) initial degree and g visits,
so its entire ordinary history costs O(rg)=O(m), with m=rg ordinary
sources. Fix this stock. The artificial root contributes O(g),
which is fixed-g setup. These shared block attachments do not
incur a g cost per ordinary source.

## An exact adjacency-birth identity

At an internal node let s=2^j-1, and remove its minimum label.
Write a=(s-1)/2. In sorted processing order, the remaining 2a
labels are allocated to equal-size left and right children.
Suppose their binary allocation word has q runs, both colours
present.

The children have 2a-2 adjacency pairs altogether. Exactly
2a-q of these were already parent adjacencies: the pairs inside
individual monochromatic runs. Therefore precisely

    q-2

new child adjacencies are born at this split. The removed minimum
is an extreme letter of the parent processing order and creates
no further pair. Reversing increasing to decreasing order does
not change the run count or this identity.

For a fixed pair of distinct labels, nodes containing both form
one ancestor chain down to their lowest common ancestor, because
each label occurs once in the block. Once the pair is adjacent
along this chain, deleting other labels cannot separate it. Its
occurrences therefore have one lifetime interval. At adjacent
nodes on that interval, the actual trivial-wall deletion identifies
their deposited physical edges, by the audited cohort-lifetime
lemma. Thus the number of physical between-bin cohort edges is
at most the g-1 initial pairs plus all adjacency births.

## The restricted allocation words

At a node with child size a, set

    k = max(1, floor(a/h)).

Use allocation words

    L^(l_1) R^(r_1) ... L^(l_k) R^(r_k),

where all run lengths are positive and each colour's lengths sum
to a. There are exactly

    binomial(a-1,k-1)^2

choices at this node. The choices recursively specify actual
heap labelings, so their product is the exact family count H_h.
For k=1 the choice is the fixed word L^a R^a. A leaf has no
allocation choice.

Every such split has q=2k. Its births satisfy

    2k-2 <= (s-1)/h.

At height j there are 2^(h-j) nodes. Hence the total births B_h
in one block obey

    B_h <= (1/h) sum_v (s_v-1)
        = ((h-2)2^h+2)/h
        <= g+1.

Consequently each block has fewer than 2g+1 physical between-bin
cohort edges. Initial pairs coalesce across the common full-cohort
trunk, while later births may remain separate across blocks, so
the global count is at most

    (g-1) + r B_h = O(m+g).

Private initial archive directions, final live tails and proxy
birth charts have their separate O(m+g) fixed inventory.

## The family still has a diverging entropy per source

For a>=4h, put K=k-1 and N=a-1. Then

    K >= a/(2h),        N/K >= h/2.

Using binomial(N,K)>=(N/K)^K gives

    log binomial(a-1,k-1)^2 >= (a/h) log(h/2).

At each height j>=2, the sum of a over all nodes of that height
is 2^(h-1)-2^(h-j), at least (g+1)/4. The condition a>=4h
excludes only O(log h) bottom heights. For sufficiently large h,
at least h/2 heights remain. Therefore

    log H_h >= ((g+1)/8) log(h/2) = Omega(g log h).

Fix the first block to one allowed labeling. The H_h^(r-1)
choices in the remaining ordered blocks give distinct unlabelled
source partitions: the first block registers every bin, so a
common bin renaming preserving it is the identity. At fixed g
and growing r, the logarithmic count per ordinary source is
Omega(log h)=Omega(log log g). This is superexponential source
information; it is not yet a size estimate for retained spheres.

## The working-wall ledger remains separate

At a split with 2k runs, each parent-child wall has k full-visit
runs and at most k+1 intervening or end partial runs, including
the parent's own minimum at the end. Thus the number of nontrivial
closed gap rows and final rows, summed over the block, is
O(g+B_h)=O(g). Trivial two-sector rows can be deleted with their
actual edge identifications.

This row count does NOT bound their sector lengths. Across both
children of one internal node, the number of parent-only visits
is s+1: every child label is missing from the other child and
the parent's minimum is missing from both. In the perfect tree,

    sum_(internal v) (s_v+1) = (h-1)2^h.

The raw wall-gap traffic is therefore O(g h) per block, in addition
to O(g) row ends. The same O(g h) bound holds for the original
radial traffic. A generic shortening bound with O(g) rows gives
O(g log h), which is still this family's entropy scale.

The positive gain established here is precisely the combination
of superexponential source information, linear physical cohort
edges and zero FUTURE proxy traffic. A further geometric saving
must use the actual shared sibling/parent paths in the remaining
wall gaps or another relative construction. Neither the run count
nor the tree description supplies that construction.

## Exact physical distinction of the adjacency births

For the stated schedule one can strengthen the upper bound to
an exact description of the equivalence relation on cohort-edge
occurrences. Use preconverted working caps, no archive owner
mergers, the forward source zipper, and the PRIVATE proxy/source
contraction at the source node's last visit. Do not replace this
last operation by an unexamined source alias or a different merge.

For each ordered pair of distinct bin names a,b, take one vertex
for every working node whose processing word has the consecutive
pair a,b. Join two such vertices when their working nodes are
parent and child. The physical cohort edges with these endpoints
are exactly the connected components of this occurrence graph.
The assertion concerns the designated cohort edges; it does not
say every ambient edge with those true endpoints is a cohort edge.

Here is the mutation audit giving both directions of the claim.

* A clone creates its node's current tail with a fresh live endpoint.
  Tails at different nodes are initially physically distinct.
* In a preconverted full update, the shadow star has its two
  current shadow tips, one fresh first tip, and the two guards.
  It contains no previous permanent-bin corner. Its collapse
  therefore does not merge previously deposited cohort edges.
  Current tails still have different fresh endpoints.
* Back-cap conversions retain their entire blue boundary. A
  partial update's degree-two flattening identifies the two RED
  guard axes, not two blue cohort edges. A nontrivial closed wall
  retains its full blue boundary as separate physical edges.
* A trivial closed wall identifies exactly its two actual blue
  side edges. These are the parent and child copies of the SAME
  consecutive pair a,b. Initial-cap deletions have a private
  archive endpoint, so are not between-bin identifications.
* The forward source-leg zipper identifies left/right T-bank
  edges, with T a private archive. It preserves the real cohort
  edges. In the private proxy, starring U-s preserves the real
  R-U tail, and the selected R-s collapse uses only R,z,T,s
  cells, omitting U. Its radial identifications have a private
  T or z endpoint. They cannot merge two cohort edges.

These exhaust the edge-identifying moves in this presentation.
Every proposed occurrence-graph join is therefore realized, and
no additional join between its components is made. The graph is
a subforest of the original working tree. Its deletions are legal
in any tree order, since every remaining join still has two
different physical side edges. This also closes the simultaneous
argument without assuming endpoint equality is physical equality.

In a permutation block each noninitial adjacency is born at a
unique highest node and then persists down one ancestor chain.
Consequently its birth edge is genuinely different from every
earlier edge of the parent word, not just a formally named copy.
Across incomparable block births, equal endpoint names do not
identify the two edges: their occurrence components do not meet
the common trunk, unless the pair was one of its original
adjacencies. Distinct noninitial births are therefore physically
fresh even when their bin endpoint names agree across blocks.

This proves the fresh-edge hypothesis for the disk complex in
`sparse-run-cohort-disks-as-free-expansions.md`. It does not prove
that later arbitrary sphere modifications preserve that exact
relation, nor that a free CW disk-edge pair is already a legal
native collapse. Such later operations need their own boundary
and source-port custody argument.

## A two-sided endpoint restriction makes every end gap bounded

The family can be strengthened so that both the first TWO and
the last TWO ordinary letters at every internal node have
opposite child types. This removes the unbounded initial and
trailing wall-gap perimeters without losing the source entropy
or the linear physical-edge count.

When a>=4h, retain k=floor(a/h), but impose l_1=r_k=1 on the
alternating allocation word. Its number of choices is now

    binomial(a-2,k-2)^2.

Indeed the remaining k-1 positive lengths of each colour sum
to a-1. Put K=k-2 and N=a-2. Then K>=a/(4h) and N/K>=h/2,
so the logarithmic count is at least

    (a/(2h)) log(h/2).

The same top-height summation gives
log H_h >= ((g+1)/16)log(h/2) for all sufficiently large h.
Thus the Omega(g log h) entropy remains.

For a<4h and a>=2, use the single fixed word

    L R^(a-1) L^(a-1) R.

For a=1 use LR. These words have the same endpoint property.
They add at most two adjacency births per small internal node.
Large nodes retain their earlier birth bound, so the total is
at most 2g up to an absolute endpoint constant. In particular
all physical cohort and turn counts remain O(g) per block.

In either orientation of processing order, one child receives
the first ordinary event and the other receives the second.
Its initial cap therefore has at most one parent-only event
before its first full visit. The initial closed row has degree
two or three, including its private archive Q corner, and costs
O(1). At the opposite end, the child minima are the last two
ordinary events. The parent's own minimum follows them. Thus
there are respectively one or two trailing parent-only events,
giving active terminal walls of degree four or five. The common
sentinel/block interfaces have bounded end stock as well.

Consequently every initial Q row and terminal active wall can
be fixed in O(1) cells per original working edge. ALL unbounded
working-wall sectors now belong to the internal gap disks of
the free-expansion complex. This is useful in both directions
of a relative neighbourhood replacement: no large end-gap
perimeter is being hidden under its linear number of ends.
The remaining internal disk/return-edge replacement is still
a separate geometric obligation.
