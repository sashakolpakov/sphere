# A fixed portal order has only exponentially many short marked fillings

Fix a rooted portal order on \(h\ge1\) handles, including its two disk boundary orders. The number of marked green handlebody kernels with a complete disk system of weighted intersection cost at most \(D\) is at most

\[
                     4^D\binom{D+2h+1}{2h+1}\le 2^{3D+2h+1}.
\]

This is a count of physical disk systems after all allowed changes of basis, choices of disk system and pruning. It bounds the kernels that *admit* a short diagram. The register marking identifies the bands and disk orders; there is no naming of the green meridians or choice of target free basis in a kernel.

## A record for the curves

Use the [two-face portal cellulation](free-word-certificates-and-cut-tree-disk-exchanges-for-portal-spheres.md). Let \(n_b\) count the crossing points along each physical band in order along its row. There are \(2h+1\) bands: the baseline and \(h\) neutral bands cost one per point, and the \(h\) active bands cost two. Put \(s=\sum_b n_b\). On each of the two disks the boundary now has precisely \(s\) indexed endpoints: the fixed cyclic band list specifies their order, reversing the row direction on the second disk. The embedded curves determine a noncrossing pairing on each disk. A complete meridian cannot have a component entirely inside a disk. Conversely, the two pairings and the row lengths determine every circle up to isotopy: disjoint chords in a disk with specified partners are unique up to isotopy, and the endpoints match in the prescribed row order across the bands. Thus this record determines the normal closure of the meridians in the marked surface group. Recording either disk pairing takes a single balanced-parenthesis string after starting at the fixed first band.

For fixed even \(s\) the two disks have at most \(\operatorname{Cat}(s/2)^2\le 4^s\) pairing records together; odd \(s\) is impossible. Since \(s\le D\), the numbers of nonnegative row lengths and a slack variable sum to \(\binom{D+2h+1}{2h+1}\) choices. These estimates prove the stated bound. Different records can determine the same kernel, which only strengthens it.

More precisely, before imposing the disk-system and sphere tests, the exact number of formal records of weighted cost at most \(D\) is

\[
 \sum_{\substack{u+2v\le D\\u+v\text{ even}}}
 \binom{u+h}{h}\binom{v+h-1}{h-1}
 \operatorname{Cat}\!\left(\frac{u+v}{2}\right)^2 ,
\]

where \(u\) counts all neutral and baseline points and \(v\) all active points.

## Consequences for a lower-bound construction

For the [two-block clock family](chronology-in-the-kernel-of-a-sphere-matching.md), write \(r\) for the number of data slots and \(m\) for the number of clocks. All \((m+1)^r\) assignments give different marked homology kernels on the same register of rank \(h=3(r+m)+2\). Any cost budget \(D\) covering this stock must satisfy

\[
 r\log_2(m+1)\le 2D+(2h+1)\log_2\!\left(e\left[1+\frac{D}{2h+1}\right]\right).
\]

In particular if \(m\le r\) and \(m\to\infty\), some assignments require at least

\[
       \tfrac12r\log_2(m+1)-O\!\big(r\log\log(m+2)\big)
\]

weighted intersections. Indeed this follows directly when \(D\le r\log_2(m+1)\); larger budgets already exceed the displayed lower bound. For any fixed \(\epsilon>0\) the proportion fitting within \((1/2-\epsilon)r\log_2(m+1)\) is at most \(2^{-(2\epsilon-o(1))r\log_2(m+1)}\). The leading constant here comes from the two chord encodings; the estimate does not require that all such chord pairs give sphere fillings.

More generally, among \(P\) portal orders of the same rank, the number of kernels at this budget is bounded by \(P\,4^D\binom{D+2h+1}{2h+1}\). Thus in this explicit intersection model a superexponential family must itself realize superexponentially many distinct orders at the same linear rank-plus-cost scale. Varying the kernel at a single order can multiply a construction's count by an exponential factor. A construction that encodes the topology without realizing the two chord diagrams at comparable cost is outside this estimate.

The [row-record verifier](verify_fixed_portal_row_records.py) enumerates the formal records at small budgets, then encodes and decodes physically compiled green curves using just the row lengths and the two parenthesis words. It recovers the inversion comparisons from the reconstructed curves.
