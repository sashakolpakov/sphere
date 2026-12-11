# Direct bucket edges and zero-cost spatial writes

A spatial word can be stored as a partition in the one-skeleton of a triangulated three-sphere. Each write selects one existing edge and changes four tetrahedra into four. All growth in size comes from advancing the bucket vertex. This construction dispenses with private handles, cap paths and linking numbers.

## Construction

Start with the join of an oriented spatial \(n\)-cycle and an axial triangle with vertices \(w,P,D\), using the **boundary** of the triangle as the other join factor. This gives \(S^1*S^1\cong S^3\) with \(3n\) tetrahedra. The active rows over each consecutive pair \(a,b\) of spatial sites are \([w,P,a,b]\) and \([P,D,a,b]\), glued along \([P,a,b]\). They form the entire star of \(P\), whose link is the suspension of the active circle with poles \(w,D\). Initially the third row is \([D,w,a,b]\).

To assign a still-active site \(g\) to the current bucket \(D\), mark the true edge \(gD\). Let \(a,b\) be the predecessor and successor of \(g\) on the **current** active circle. The whole star of \(Pg\) consists of four tetrahedra, the join of the two edges of \(w-P-D\) with the two edges of \(a-g-b\). The closed star is an octahedral ball with six distinct parameter vertices. Flip its interior diagonal \(Pg\) to a new \(ab\). The four tetrahedra after the flip are

\[
[w,P,a,b],\quad[D,P,a,b],\quad[w,g,a,b],\quad[D,g,a,b].
\]

The initial spatial rail and \(gD\) lie on the boundary of the ball whenever they meet it in edges. The replacement fixes that boundary. It removes \(g\) from the active circle and retains all prior receipt edges. The new two active rows are glued to each other and to the unchanged rows on either side. Continue as long as at least three active sites remain after each flip. Existing parallel edges in the larger triangulation need no identification with the new interior diagonal.

To change buckets, subdivide \(PD\) at a new vertex \(D'\). Each upper row \([w,P,a,b]\) is then adjacent to \([P,D',a,b]\) on its original side. Old receipts continue to end at \(D\). The stellar operation alone costs the current number \(r\) of active sites, irrespective of the exterior. On the other side of \(PD\), the [run refund](verify_sparse_bucket_mount_split.py) can shorten a collection of \(c\) compatible disjoint runs containing \(A\) sectors altogether. The net cost is \(r-A+2c\). The \(wP\) and \(PD'\) rows still cover precisely the entire active circle. In particular the next write has the same zero cost whatever the number of preceding buckets. The bare stellar operation suffices for every schedule, so the construction is uniform even when the refund is small.

## Counting reduction

Mark the original rail as an oriented cycle with a starting point and mark the union of the receipt edges with one further colour. Each written rail vertex has one marked edge to its assigned nonrail bucket vertex. Thus the unlabelled partition of the written stations is recoverable, even without a chronological register for the bucket vertices. A triangulation with \(N\) tetrahedra carries at most \(\exp(O(N))\) such markings. Allowing an ordered list of \(b\) bucket labels before passing to the partition costs at most \(b!\) choices.

For \(m=kb\) written stations and exactly \(k\) per bucket the number of candidate partitions is

\[
\frac{m!}{(k!)^b b!}.
\]

For fixed \(k\ge2\) its logarithm is \((1-1/k)m\log b+O_k(m)\). In particular two writes per bucket already give the perfect matchings. For a stock of schedules, let \(B\) be the number of distinct induced partitions and let \(T\) bound \(3n+\sum(r-A+2c)\) over all its schedules. The triangulations it produces give at least \(B\exp(-O(T))\) unmarked spheres of size at most \(T\). An unbounded sequence with \(\log B/T\to\infty\) would give a superexponential lower bound. The estimate on the bucket switches is still needed.

## Checked sizes and the outer row

On a 60-site rail the [face-pairing checker](verify_direct_bucket_station_flips.py) assigns 19 shuffled, initially separated sites to one bucket. All 19 writes leave the total at 180 tetrahedra. After \(t\) writes the \(wP\) and \(PD\) edges have degree \(60-t\) and carry the shortened circle. The third \(wD\) edge has degree 60 and carries the original circle. Exactly \(t\) shortened spatial pairs lack an outer row with the same endpoints.

For the same release order grouped into batches of at most four, four changes cost 10, 19, 28 and 32. The final three-sphere has 269 tetrahedra, with all 19 direct edges ending at the correct members of five distinct buckets. In a separate test with arbitrary adjacent stations, 37 of 40 sites were written in ten buckets. The final sphere has 228 tetrahedra and the last three active sites still have the two required rows. Outer closing rows and their true directions can change when a bucket advances. Estimates using a third complete active fan would miss this cost.
