# Many permutations with linearly many empty increasing rectangles

For a permutation \(w\), let \(\Lambda(w)\) count pairs \(x<y\), with \(x\) earlier in time, whose closed rank-time rectangle contains no third point. For infinitely many \(n\), a family of at least \(\exp(\Omega(n\log\log n))\) distinct ordinary permutations has \(\Lambda(w)\le 2n\) for every member. Their [visible-predecessor routes](visible-predecessor-far-routing.md) use at most \(2n\) native lookup diagonals. The all-successor rule has exact ordinary traffic \(2n+4\Lambda\); the remaining geometric cost is its child-transfer archive.

Fix \(h\ge1\) and \(K\ge2\), and use a perfect binary tree of height \(h\). A leaf carries the increasing permutation of \(K\) ranks. At a height-\(j\) node the construction has
\[
              R_j=2^j,\qquad M_j=2^j(K+j)
\]
maximal increasing runs and total entries respectively. At an internal node order three disjoint consecutive rank bands as the entire left child, \(R_j\) new cap ranks \(c_1<\cdots<c_{R_j}\), and the entire right child. In each child independently keep every existing run boundary and add \(R_{j-1}\) cuts inside its runs. This gives \(R_j\) nonempty increasing packets on each side. Denote them by \(L_i,D_i\) in their old orders. Emit
\[
             L_1,c_1,D_1,\quad L_2,c_2,D_2,\quad\ldots,\quad
             L_{R_j},c_{R_j},D_{R_j}.
\]
Each indicated triple is increasing, and the end of one right packet exceeds the first point of the next left packet. This proves the run count exactly. The length follows from \(M_j=2M_{j-1}+R_j\). The root output requires no marks. Fixed band sizes identify both child projections, and the cap locations and left/right membership recover every selected cut. Recursion recovers all independent decisions.

Pairs contained wholly in one child preserve their status, since all other inserted ranks lie outside that child's band. Every rising pair from a left point to a subsequent right point meets the cap of the left point's packet inside its rectangle. Among caps only consecutive ones form an empty pair. An incoming pair from a left point to \(c_i\) can only use the last point of \(L_i\). Earlier packets are blocked by \(c_{i-1}\) and the increasing current packet blocks its earlier points. A cap-to-right pair can only join \(c_i\) to the first point of \(D_i\), since any later packet has its own larger cap and the first point of \(D_i\) blocks the other points of that packet. The indicated pairs are empty: each left-to-cap or cap-to-right pair is consecutive in time, and between consecutive caps all entries lie outside the cap band. Right-to-cap and cap-to-left pairs decrease. Thus \(\Lambda(w)=\Lambda(L)+\Lambda(D)+3R_j-1\). With \(n=2^h(K+h)\) the total is \(2^h(K+3h-2)+1\), less than \(2n\) whenever \(K\ge h\).

Each child at height \(j-1\) offers \(M_{j-1}-R_{j-1}\) interior cut positions. The independent choices give at least
\[
 \binom{M_{j-1}-R_{j-1}}{R_{j-1}}^2
 \ \ge\ (K+j-2)^{2R_{j-1}}
\]
patterns per internal node. There are \(2^{h-j}\) such nodes at height \(j\), so the natural logarithm of the count is at least \(2^h\sum_{j=1}^h\log(K+j-2)\). With \(K=h\) or \(K=2h\) this is \(\Omega(n\log h)\), and \(\log n=\Theta(h)\) yields the stated rate.

A recent independent-rectangle/BST separation gives individual permutations with linear \(\Lambda\) by composing overlapping searches. The independent interior cuts above give the multiplicity established here. [Cao, Qi and Wang, Proposition 5.3 and Section 6](https://arxiv.org/html/2611.37855v1)

## Bounded incidence at every query

The same entropy is available with incoming and outgoing degree at most two in the directed graph of empty increasing pairs. Take \(K=\Theta(h)\) with \(K\ge8h+2\), for example \(K=20h\). Keep these permanent restrictions on future optional cuts.

* Forbid the cut just before each first point of a right packet and the cut just after each last point of a left packet.
* Forbid cuts on both sides of each cap.

When a first right point \(x\) receives its new incoming pair, its preceding cap lies in the same increasing run. If no optional cut is ever made before \(x\), this consecutive pair stays inside one packet through every later merge. Thus \(x\) can never again become a first right point through either a mandatory or an optional cut. The following-side argument applies to a last left point issued its outgoing pair. A cap is interior on both sides as soon as it is inserted. It receives at most two incoming and two outgoing neighbours at birth and never receives another. A leaf point has at most one incoming and one outgoing pair within its increasing leaf and gains at most one of each during its remaining history. The exact classification of pairs above gives the degree bound. The previous unmarked decoder still applies.

In a child of height \(t\), at most \(4tR_t\) internal cut positions have been forbidden. Each of its \(t\) construction levels contributed at most \(4R_t\), counting even multiple charges at the same position. Of the \((K+t-1)R_t\) positions strictly inside increasing runs, there remain enough to choose \(R_t\) extra cuts in at least \(\binom{(K-3t-1)R_t}{R_t}\ge(K-3t-1)^{R_t}\) ways. Multiplication by levels again gives logarithmic multiplicity \(\Omega(n\log\log n)\).

In the original visible-predecessor policy the branching owner receives at most two internal left-run attachments and two native endpoints. Reattaching arbitrary successors of older branching owners directly to the new owner would change that rule. The input degree bound does not control how many such additional children a modified owner can inherit in repeated transfers.

Every empty increasing pair of a bounded-incidence word is consecutive in rank or consecutive in time. Leaf successor ranks are globally consecutive, as are neighbouring ranks within a cap band. In each of the other two types the restrictions forbid splitting either adjacency in the consecutive triple consisting of a last left point, its cap, and a first right point. The triple remains consecutive in time in every ancestor word. Thus the only possible donors of a query are the immediately previous rank and the immediately previous time position, if the corresponding rising pairs exist.

## Aligned words with an exact number of indivisible atoms per run

Set \(K=20h\). The increasing run at a leaf has \(K\) singleton atoms. Pair the child runs of each node in their old orders. At height \(j\) each paired child run has \(A=K-j+1\) atoms. Choose \(a\) between \(\lceil A/3\rceil\) and \(\lfloor2A/3\rfloor\); split the left run after its first \(a\) atoms and the right after its first \(A-a\) atoms. Emit one increasing run made of the first left piece, its assigned cap, and the first right piece. Emit the second left piece, the next cap, and the second right piece as the next run. Use the same consecutive cap band as before. Choices at different run pairs and nodes are independent.

In each emitted run fuse the last whole left atom, the cap, and the first whole right atom into one atom. The output has exactly \(A-1=K-j\) atoms: the two pieces contributed \(A\) child atoms, one cap was added, and fusion reduces the count by two. Because future cuts never split an atom, every charged side of a new empty increasing pair remains consecutive in time. This proves the bounded incidence and unit-coordinate properties. The physical entry count of an individual run may vary; the whole height-\(j\) word still has \(2^j(K+j)\) entries and \(2^j\) runs.

The band decoder recovers child words and cut locations. Decode the children first to reconstruct the original atom boundaries, then read \(a\) in each pair and reconstruct its parent atoms. A height-\(j\) node contains \(2^{j-1}\) such independent choices, each with at least \((K-h)/4\) possibilities. The logarithm of the number of root words is at least \(h2^{h-1}\log((K-h)/4)=\Omega(n\log\log n)\). This gives a common clock in units of atoms at every merger together with the same multiplicity. The [atom-mass estimate](aligned-atom-second-moment.md) controls a separate statistic of uniformly chosen central cuts.

The independent [aligned generator and decoder](aligned_atom_family.py) recover
the atom partition from the ordinary word and check both incidence degrees
and rank-or-time adjacency for every empty increasing pair. Height four
with seed 1729 gives 1344 entries in 1216 atoms, squared atom mass 1768 and
largest atom size seven. These are construction checks; the uniform moment
estimate is the proof above, and no material transfer estimate is inferred
from this instance.

The independent [construction audit](cap_merge_family.py) uses K=2h by default
and K=20h with `--bounded`. It recovers
all child words and cut positions from the ordinary ranked output, and checks
the exact run and empty-rectangle counts. Its optional abstract routing audit
uses the already validated native visible-predecessor policy and records
costs by the query's birth level. On height four, it verifies 192 queries,
289 empty increasing pairs and sixteen runs. That execution uses 274 chords
and 2486 sectors. These finite values verify the implementation and separate
the paid anchors from traffic; they are not an asymptotic cost estimate.
The bounded-incidence audit at height three checks 504 queries, 537 empty
increasing pairs, eight increasing runs, and maximum incoming and outgoing
degrees both two, together with the same recursive decoder.
