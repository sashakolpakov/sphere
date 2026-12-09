# Sparse shortcuts and factorial routing: the remaining amortization problem

The sphere construction, the encoding entropy, and the local shortcut operation
are separate statements. None of the finite runs below establishes a total
routing bound. This note does **not** claim a superexponential lower bound yet.

## A factorial family with sequential source pages

Use distinct owners \(L_0,\ldots,L_{n-1},R_0,\ldots,R_{n-1}\), and write
\((L_i,R_{\pi(i)})\) in increasing \(i\). Different permutations give different
matching records. The [one-use owner construction](owner-lookup-rims-and-red-spine.md)
allows every such sequence, while the passive reference path retains the record.
The finite-mark decoder in [the lower-bound reduction](paired-seed-lower-bound.md)
loses only an exponential factor in the final mesh size, together with an
exponential factor in the number of owners.

A restricted family still has factorial-order entropy. Let \(n=2^h-1\).
Output the median key first. Recursively generate an order for each half. For
each pair of corresponding child events, choose independently between left-right
and right-left. Restriction of the final order to either half recovers its child
order; the order of each pair recovers its bit. Thus there is no overcount from
the recursion. The number \(b_h\) of free bits satisfies
\[
b_h=2b_{h-1}+2^{h-1}-1=(h-2)2^{h-1}+1.
\]
Consequently the logarithm of the family size is
\((\tfrac12+o(1))n\log n\). This is a counting statement, independent of any
routing estimate. The implementation is `paired_interleaving` in
[`dyadic_owner_routing.py`](dyadic_owner_routing.py).

There is now a uniform **logical** bound for this entire family: the
newest-priority Cartesian tree of any prefix has search depth \(O(h)\) to
every unvisited key or gap. At each level a dyadic spatial block occurs once
per corresponding aligned temporal block. An intermediate block therefore
limits the possible search ancestors in each distance shell to a constant.
The [full proof](paired-order-cartesian-depth.md) also treats mixed-level
prefixes and gives \(O(n\log n)\) total logical search cost. This does not
bound the material length of the corridors representing its edges, nor
automatically identify a tree changed by additional shortcuts with that
Cartesian tree.

The intended rooted geometry uses the common native \(bV\) direction of the
remaining sequential source block. Its persistence is checked at every step of
the implementation. A uniform proof must retain this angular-block condition
when specifying the routing graph.

There is a direct material-chart invariant for the target blocks. If adjacent
right owners \(R_j,R_{j+1}\) are both untouched, their native tetrahedron
\([b,V,R_j,R_{j+1}]\) remains present. Its two lookup pages meet at its one
physical \(bV\) corner. Consecutive such tetrahedra remain joined across the
uncut intermediate page \([b,V,R_j]\). The pages of an untouched consecutive
block therefore form a contiguous sector at one radial direction, with no old
record port inside that sector. An allowed old-record route cannot enter its
interior. Querying a key inside the block opens its page and separates the two
remaining subblocks onto the two bank directions. The same argument applies
to the remaining sequential left block. The code now checks the common
physical direction of every untouched target block after each write; angular
contiguity follows from these retained consecutive tetrahedra, rather than
from equality of vertex names.

## A native sparse shortcut operation

After a write, let the old root-to-target path have length \(d\). Its filling
has \(d+2\) tetrahedra and two banks. The fresh merged owner and its cap provide
access to both bank endpoints at bounded cost. On the fresh red core, a native
0-to-2 move between a fresh-owner rim face and a chosen station rim face adds
two tetrahedra. It supplies a genuine one-red shortcut on each bank.

Chords from the fresh owner to stations \(1,2,4,\ldots<d\) are noncrossing:
after a chord, the next chord is made in the appropriate daughter red core.
There are at most \(\lceil\log_2(d+1)\rceil\) moves. Both copies of a station at
old depth \(j\) can then be reached at cost at most
\[
4+\min_{a\in\{0,d,1,2,4,\ldots<d\}}|j-a|
\ \le\ 4+j/2.
\]
The geometric claim uses genuine physical radial edges; it does not identify
copies merely because they have the same blue vertex name. The code checks the
bound for **every** old path station on both banks after each write.
Its distance search also restricts faces at the active target rail to a single
gap between the protected seed portals. All surviving native lookup pages
incident to that rail must use the same gap. If none is incident, possible gaps
are searched separately; no path combines passages through different gaps.

Each chord tetrahedron inherits the parent fan's chronological label. One of
the two is retained. A label based on chord creation time would be incorrect:
the chord cells join old cells across two-red faces. Further retain one cell
per current red core. The direct simple-path and unique-minimum checks are in
[`verify_lazy_fan_chords.py`](verify_lazy_fan_chords.py). The original global
red-forest argument cannot simply be repeated after chords, since parallel red
edges may now occur; the direct interval-path invariant is the relevant one.

The completed run with 15 targets and seed 1729 used total fan length 80 and
26 chord moves, ending with 676 tetrahedra before archive compression. This
includes fifteen disjoint two-tetrahedron sphere bubbles; the recorded main
sphere has 646 tetrahedra. All
sphere, matching, remaining seed, archive ancestry and local distance checks
passed. These numbers certify this run only.

For a source direction initially distinct from every target direction, add
two guard owners bracketing the left block and pair them first. This uses a
two-face fill. The `--guarded` option checks the distinct source/target
directions explicitly before subsequent writes. Its seven-target balanced run
passes the same checks, with total fan length 35 including the guard, eleven
chords, and 349 tetrahedra including eight two-tetrahedron bubbles. These are
still shortest-path searches in the legal lookup graph; the code does not yet
install or track a prescribed Cartesian-tree routing witness.

## What total routing cost would suffice

Write \(Q=\sum_i(d_i+2)\) and let \(s\) be the number of chord moves. Concavity
of the logarithm gives
\[
s=O\!\left(n\log(2+Q/n)\right).
\]
The retained material and number of current red cores are \(O(n+s)\). Subject
to the chord interval invariant, the
[chronological archive estimate](chronological-sampling-of-fan-sectors.md) is
\[
N=O\!\left((n+s)k+pQ+Qe^{-p\log_2(k+1)}\right).
\]
If \(Q=O(n\log n)\), then \(s=O(n\log\log n)\). Taking
\(k=\lfloor\sqrt{\log n}\rfloor\) and
\(p\asymp\log\log\log n/\log\log n\) yields
\[
N=O\!\left(n\log\log n\sqrt{\log n}
 +n\log n\frac{\log\log\log n}{\log\log n}\right)
 =o(n\log n).
\]
Together with either factorial family above and the decoder this would give
the requested superexponential lower bound. The premise \(Q=O(n\log n)\)
remains unproved.

There is now a weaker sufficient routing target for a specifically maintained
tree. The [forward-chunk subsequence proof](rooted-fan-multiplicity.md) gives
\(D\le4\) occurrences of any physical blue edge per current red row: a
future target's new path has a fresh prefix followed by a subsequence of its
old path, so old owner names do not acquire further visits. The tree must be
updated by the prescribed lower-endpoint attachments; arbitrary shortest
paths do not inherit this guarantee. The weighted rectangle estimate in
[`sampled-fan-archive-rectangles.md`](sampled-fan-archive-rectangles.md) has
\(W\le D(Q+2s)\). It gives, with \(H=O(n+s)\),
\[
N=O\!\left(H+\sqrt{HD(Q+2s)}\right).
\]
For example, \(Q=O(n\log n\log\log n)\) would then suffice: sparse chords
give \(s=O(n\log\log n)\), and the resulting bound is
\(O(n\sqrt{\log n}\log\log n)=o(n\log n)\).
This bound must be applied to the route length of that same maintained tree.
Its relation to the logical Cartesian witness has not been bounded. Examples
with unrestricted matching orders already disprove a universal multiplicity-two
claim. Thus this strengthens the sufficient cost estimate, but leaves a
material routing bound to prove. The current executable uses shortest paths
and verifies local operations; it does not certify the maintained-tree theorem.

## The precise amortization gap

A query splits old lookup vertices into two bank copies; off-path components
can attach to different copies. It can also leave long chains of degree-two
vertices. These effects must be included in any potential or routing witness.
Neither an ordinary binary-search-tree interpretation nor a union-find
path-compression theorem has been justified for these operations.

The depth-reduction result in Chalermsook et al.,
[Self-Adjusting Binary Search Trees: What Makes Them Tick?, Theorem 4.1](https://arxiv.org/html/1503.03105),
requires a genuine minimally self-adjusting binary search tree, loss of
strictly more than half of each node's ancestors, and only a bounded number of
new descendants. A distance estimate alone supplies none of the missing
tree-identification or descendant conditions. The present local shortcut
lemma therefore cannot invoke that theorem.
