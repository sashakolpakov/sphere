# The chronological stack ribbon is a linear-size sphere fibre page

The fixed surface used by the [bounded-clock flow source](bounded-clock-flows-on-a-fixed-ribbon-surface.md#one-surface-for-the-entire-family) has a positive open-book realization in \(S^3\) of size \(O(Hd)\), where \(H=2^{d+1}\). This includes its prescribed chronological rotations and its numerical output circle. The construction does not require capping its other boundary components by disks.

The estimate concerns the fixed ribbon surface before its variable trajectories are installed. A fine chart on that surface still needs its actual comparison with the hosted chart. The final section gives that comparison with an explicit intersection charge.

## The graph and its port orders

Put \(b=d+1\ge2\), and number the bits of \(x\in\{0,\ldots,2^b-1\}\) from the least significant bit. Write \(H=2^b\). The chronological graph has one vertex disk for each \(x\).

For each \(j=0,\ldots,b-2\), put one gate edge between \(x\) and the word obtained by exchanging its unequal bits at \(j,j+1\). Each unordered pair occurs once. Thus there are \((b-1)H/4\) gate edges. Also put a distinct oriented output edge \(c_x\) from \(x\) to \(x+1\pmod H\). An output edge and a gate edge with the same endpoints remain distinct bands.

At \(x\), the cyclic order is the increasing list of its incident gate labels \(j\), followed by the incoming output foot and then the outgoing output foot. This is the boundary order of a wire rectangle with its gate mouths on one side and its two output attachments bracketing the top row. Reversing all cyclic orders changes the overall orientation convention and leaves the estimates unchanged.

Attach the oriented bands as in the flow construction. One side of each output band continues the output row of \(x\) to that of \(x+1\). Hence the distinguished output circle is an actual boundary component of this ribbon.

We use the [short edge-insertion theorem for positive sphere pages](ribbon-expander-hopf-pages.md#bands-and-the-sphere-certificate). Given an initial spanning tree and simple earlier-edge insertion paths \(P_i\), its cost is

\[
 O\!\left(
 |V|+|E|+\sum_i\sum_{\text{turns }t\text{ of }e_iP_i}
          [1+\log(1+\operatorname{dist}(t))]
 \right).                                                   \tag{1}
\]

Here distance is the shorter cyclic distance in the prescribed **final** vertex rotation. The theorem retains the ribbon as a page of a positive open book of \(S^3\), including the monodromy surgeries and binding fillings. It permits loops, parallel bands, high vertex degrees and insertion paths using earlier non-tree edges.

## The strict-partition register is already in the output cycle

Use the output edges \(c_x\) with \(x\) even as a register matching. They exchange bit zero. Their foot at an even vertex is its outgoing output foot, and their foot at an odd vertex is its incoming output foot. Thus no auxiliary band is added.

Let \(Q_b\) be the graph of all gate edges together with this register. A convenient rank is

\[
                         \rho(x)=\sum_{j=0}^{b-1}(j+1)x_j .
\]

Its downward moves are:

* delete bit zero when it is one, using the register edge
* exchange \(01\) at positions \(j,j+1\) with \(10\).

Each move decreases \(\rho\) by one. This is the usual cover graph of strict partitions with parts at most \(b\). The proof below uses just the displayed binary moves.

Every nonzero word has a downward move. Give the deletion move the label \(-1\), before the gate labels. Choose the smallest downward move at every nonzero word as its parent. Rank decreases along these edges, so they form a spanning tree rooted at zero. In particular this tree contains the entire register matching.

Install this tree first. Process the remaining downward edges in increasing rank of their upper vertex \(v\), and in increasing label order at that vertex. Suppose the next label is \(q\), and \(p\) is the preceding downward label at \(v\). Distinct downward moves have disjoint bit supports. This includes deletion at zero, since a downward gate at label zero requires bit zero to be zero. They therefore commute. The new edge has the three-edge insertion path

\[
                   v,\quad v-p,\quad v-p-q,\quad v-q .       \tag{2}
\]

The first edge was installed earlier at \(v\). The other two have upper vertices of smaller rank. All three are present, and the four vertices are distinct.

The number of register-plus-gate edges is \(H(b+1)/4\). Consequently the construction makes exactly

\[
                    H(b+1)/4-H+1                           \tag{3}
\]

square insertions after its spanning tree.

## Every square turn is short in the final rotation

At a binary word, the upward and downward gate corners alternate in numerical order. Between consecutive downward gate labels \(p,q\), exactly one upward gate corner occurs. Swapping at \(p\) or \(q\) changes transition status only at that label and its immediate neighbours. In the open interval of labels between \(p,q\), at most the two neighbouring positions \(p+1,q-1\) can add corners. Thus at every vertex of the square (2) its two relevant gate ports are at cyclic distance at most four.

For \(p=-1\), the word starts with bit zero equal to one and \(q\) is its first downward gate corner. There is only one upward gate corner before \(q\). The register foot is one of the last two ports in the actual output rotation. Traversing cyclically from it to the first gate passes at most the other output foot. Deleting bit zero changes only gate position zero. Swapping at \(q\) can add only the corner at \(q-1\) before \(q\). The same bound of four follows at all four square vertices.

These estimates use the actual output feet. They also include the final odd output edges that have not yet been installed. By (1), all square insertions together cost \(O(Hb)\).

## The remaining output edges have linear total route length

Only \(c_x\) for odd \(x\) remain. Let \(t\) be the number of trailing ones of \(x\).

When \(t<b\), remove the first \(t-1\) ones as follows. For \(j=0,\ldots,t-2\), move the one at position \(j\) left through the empty lower positions to position zero, then delete it using the register. Finally move the remaining one from position \(t-1\) to position \(t\). This is a simple path from \(x\) to \(x+1\), using

\[
                          1+\binom t2                       \tag{4}
\]

edges of \(Q_b\). For \(t=1\), it is the single gate edge at label zero. Its new output band is still a distinct parallel edge.

For the closing edge \(c_{H-1}\), remove all \(b\) ones by the same procedure. The resulting simple path ends at zero and has \(\binom{b+1}{2}\) edges.

There are \(H/2^{t+1}\) words with trailing-ones count \(t<b\). Including the even words, whose successor path is their one register edge, the exact sum is

\[
 \sum_{t=0}^{b-1}\frac{H}{2^{t+1}}
          \left(1+\binom t2\right)
       +\binom{b+1}{2}
                         =2H-2.                             \tag{5}
\]

The remaining odd output edges therefore have total insertion-path length

\[
                              3H/2-2.                       \tag{6}
\]

Their turns are also uniformly short. Consecutive bubbling moves use adjacent gate labels. After a deletion, the next bubble starts at the lowest gate transition, next to the register foot cyclically. The final surviving one has only two transitions below or at its last move. At the source, the new outgoing output foot is adjacent to its register foot, or to gate zero in the \(t=1\) case. At the even destination the last swap is the lowest gate transition, reached from the incoming output foot by passing just the outgoing foot. Every turn has distance at most two in the prescribed final rotation.

All paths use \(Q_b\), so the remaining output edges may be inserted in any order. Equations (1), (3) and (6) give an actual \(O(Hb)=O(Hd)\) triangulated sphere containing the desired chronological ribbon as a positive fibre page. Its whole disk-and-band chart, output circle and orientation can be retained with finite roles.

## Adapted data and unused boundary components

Let \(\mathcal C\) be the resulting fixed decomposition into wire disks and gate/output rectangles. Suppose a fine data chart has a common relative refinement with \(\mathcal C\) of total size \(L\). Then the same sphere can carry the fine marked chart at cost

\[
                              O(Hd+L).                      \tag{7}
\]

To implement this, use a thin product collar of the reference page, away from all monodromy surgery levels. Reconcile the boundary subdivisions of each disk and rectangle. On its two sides use coned disk-prism transitions from the old chart to the refined data chart, leaving the outer faces fixed. Their total size is linear in the two charts. Gluing the shared side rectangles uses the same prescribed subdivisions. No new mapping-class identification is introduced.

For a transverse data graph of size \(m\), one may take \(L=O(Hd+m+I)\), where \(I\) counts its actual intersections with the disk-and-band cutting system. If the data chart already includes those cuts, its given size supplies \(L\). An abstract triangulation obtained after erasing the gate spine supplies no such intersection bound automatically.

The other boundary components of the fibre page are part of the binding link in this sphere. The forest and the distinguished output circle can be retained without capping them. Abstractly capping unused surface boundaries does not certify disjoint material cap disks for those particular binding knots. The theorem does not make that additional assertion.

Deleting unused page markings also leaves the paid ambient Hopf construction in place. A smaller sphere budget would require a smaller retained insertion system or a new comparison of the simplified data surface with complementary three-dimensional charts. The current bound certifies the fixed \(O(Hd)\) page stock and makes the adapted-chart charge explicit.

## Reproducible checks

The [checker](verify_chronological_stack_hopf_paths.py) verifies every edge of the insertion order, all square commutations, the final-rotation turn bounds, the successor paths, their simplicity, and the exact sums through twelve-bit words. It distinguishes the register's actual incoming/outgoing output feet and traces the distinguished output boundary. The default run covers 8,188 vertices, 16,398 square insertions and 4,094 remaining output insertions, with 12,260 edges in their paths. These are checks of the all-size insertion witness. The three-dimensional realization is the cited positive stabilization theorem.

    python3 -B worklogs/verify_chronological_stack_hopf_paths.py
