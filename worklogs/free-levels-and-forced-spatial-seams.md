# A packet family with every other cut prescribed at an old merger

Let h be even and B=2^h. At depth d a temporal prefix has B/2^d ordered spatial packets on the fixed dyadic partition. Begin with 4h data stations per base. Guards have a distinct role and do not contribute to any width below. Every two levels are a free level followed by a prescribed seam level.

At a free level set s=floor(h^(1/3)). Partition each prefix's packets into consecutive pairs. Give each pair a common integer ξ in [−s,s]. In each packet i of the pair with r_i data stations, remove the data pivot at position

    p_i = floor((r_i+1)/2) + ξ.

The before and after lists L_i,R_i have lengths p_i−1 and r_i−p_i. If a,b are paired, the two child registers receive the ordered packets L_a L_b and R_a R_b. Put an unmarked-for-width guard at their joins and their packet boundaries. At the next level cut at those internal seam guards, and use the interpacket seams as the prescribed packet boundaries. No data station is removed at this level. Consequently the four packets above one spatial quartet a,b,c,d, distributed among its four temporal grandchildren, are

    L_a L_c,   L_b L_d,   R_a R_c,   R_b R_d.

The next round again has one packet per spatial block at each prefix. Moving a seam over a disposable fringe guard changes none of these data lists. This combinatorial convention does not permit moving it over a data station. If the material defect from the [spatial merger](pair-disks-in-the-doubled-alternating-chart.md) is at the next fringe vertex w, w must be a guard or one must independently adjust this calculation.

## Count and availability at every depth

There are B/2 independent pair variables over all prefixes of each free level, hence Bh/4 independent choices. One can instead use the same ξ on a whole quartet a,b,c,d. This leaves Bh/8 choices and simplifies recovery. In this sentence a choice means one free variable with 2s+1 possible values.

Compute all the integer recursions formally before discarding invalid choices. In one two-level step each output width is the average of the two specified old widths plus two signed occurrences of current ξ and a deterministic rounding term in [−2,0]. Indeed |L_i|−r_i/2−ξ and |R_i|−r_i/2+ξ both lie in [−1,0]. For any fixed descendant after k rounds, unfold its binary average tree. The accumulated rounding is between −2k and 0, regardless of its dependencies on previous choices. At j generations back from the last step there are 2^(j+1) occurrences of current-stage ξ with absolute coefficient 2^(−j). The old spatial blocks in that generation are distinct because the two predecessors selected by each step lie in disjoint dyadic subblocks. Thus one pair variable appears at most twice, and one quartet variable at most four times. Different levels have independent variables. By Cauchy–Schwarz within each group of repeated occurrences, the sum of squared coefficients after collecting like variables is at most

    sum_{j≥0} 4 · 2^(j+1) · 4^(−j) = 16.

For independent uniform choices the bounded-variable exponential moment inequality therefore gives probability at most 2 exp(−h²/(32s²)) that the unrounded centered sum at a specified descendant has absolute value exceeding h. The deterministic rounding bound still applies after conditioning on any realization. There are O(Bh) specified descendants. Since B=2^h and h²/s² grows as h^(4/3), with probability 1−o(1) every even-level width belongs to [2h,5h]. The intermediate widths comprise sums of two valid halves perturbed by at most 2s+2. They are positive and of order h as well. Every prescribed data pivot is available. In particular even quartet synchronization gives (1−o(1))(2s+1)^(Bh/8) valid codes.

## A sufficient material reading

Given the ordered width profiles at each level, the free parent widths r_a,r_b and the corresponding child width |L_a L_b| determine twice the pair offset by subtracting floor((r_a+1)/2)+floor((r_b+1)/2)−2. For the quartet-synchronized version even-depth profiles alone suffice: from r_a,r_c and the width |L_a L_c| after the forced cleanup one obtains twice the common ξ by the same formula. Replay all free levels. A cyclic origin/reflection at each prefix with m spatial entries costs at most 2m choices. Its total log cost is O(B), since the depth-d contribution is bounded by 2^d log(2B/2^d). Even arbitrary naming of O(B) temporal vertices costs O(Bh) log choices. Either loss is negligible against Ω(Bh log h).

This gives an entropy-bearing program in which every other level can use only its old merger seams. It applies to a sphere proof if the geometric free/forced operation can keep these profiles (or recover the original packet choices by another marking), with at most exp(o(Bh log h)) ambiguity and o(Bh log h) tetrahedra. The isolated two-face capped model erases the intermediate widths. The combinatorial estimate supplies neither marked connectors at the forced cuts nor a way to read an archived numerical width at unit cost.

The same information constraint applies after two levels at a time. Suppose the free and prescribed steps together return every temporal grandchild to an unpunctured two-face exit. Suppose their residual tetrahedron and incidence tables depend only on the colour order and boundedly many local flags per consumed sector. Treating each consecutive pair of levels as one node in the [core factorization](pair-disks-in-the-doubled-alternating-chart.md#what-the-unpunctured-cap-keeps-from-the-previous-width-profile) still yields O(Bh) description bits. A marker joining a free seam only to its immediate prescribed pivot may be contained entirely in this coarse two-level table. To count the quartet programs one needs a reference crossing the two-level boundary or an actual intrinsic reading of the widths in the residual geometry. The fact that a guard has become an available prescribed pivot does not ensure either property.
