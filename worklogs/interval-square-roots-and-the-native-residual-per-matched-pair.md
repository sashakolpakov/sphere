# Interval square roots leave one free generator per matched pair

Take an even number \(r\) of successive intervals of length \(L\ge3\), so \(h=rL\). Let \(\delta\) act on each interval by its forward cyclic step. Match the intervals in any fixed-point-free involution. In each matched pair choose a phase \(s\) modulo \(L\). Send the first interval to the second by \(j\mapsto j+s\) and the second to the first by \(j\mapsto j+1-s\). This defines a permutation \(p\) with \(p^2=\delta\), one cycle of length \(2L\) per matched pair. The numerical orders include
\[
                      (r-1)!!\,L^{r/2}
\]
different choices. The paired prism stores the whole permutation. Its size and the number of tetrahedra used below are \(O(h)\), with a uniform constant.

Use the [two-disk portal table](two-matching-batches-on-the-paired-prism.md) on \(2h\) blocks. Write \(E_i=2i,\ D_i=2i+1\) for their numerical indices. Set \(\mu(E_i)=D_{p(i)}\) and \(\mu(D_i)=E_{p^{-1}(i)}\). The first matching batch only needs \(\mu^2=1\), so it applies here with \(p\) unrestricted. After it, write \(x_i=g_{E_i}\). The group is free on these letters and three roots, with \(g_{D_i}=x_{p^{-1}i}^{-1}\).

The surviving gap panels can be named using the zero path of role \(O\). Its even copy goes from \(U_i\) to \(L_i\), and its odd copy goes from \(U_{i+1}\) to \(L_i\). The first and last upper gaps are separate. Each address of the lower interval path used below lies between 0 and \(h-1\), so these end gaps require no identification. The left and right sides of each cut path are available as separate directed paths.

For each \(i\), start with a surviving role \(b\) path from \(U_i\) to \(L_a\), where \(a=pi\). The word is \(x_i^{-1}\). Write \(b'=p^{-1}i\). Move from \(L_a\) to \(L_{b'}\) along their interval in numerical order. Each step \(L_j\to L_{j+e}\) uses the upper gap \(U_{\max(j,j+e)}\), with \(e=\operatorname{sgn}(b'-a)\). For decreasing steps use the reverse of role \(c\) followed by role \(O\). For increasing steps use reverse \(C\) followed by \(C\). These two-band paths all have word one. Finally the reverse of a surviving role \(A\) path joins \(L_{b'}\) back to \(U_i\) with word \(x_{b'}^{-1}\). In each of these instructions select the copy ending in the indicated gap. For \(A\) at the last turn, use the side of the old even cut path incident to \(U_i\). Tracing the upper and lower rows in the portal table gives the indicated address and voltage at each step. The [physical-dart verifier](verify_interval_square_root_matching_rows.py) implements this traversal.

Here is the simultaneous turn check. In each upper gap let S denote its turn between the two nonzero paths, N a decreasing traversal, and W an increasing traversal. On a first gap of an interval the retained ends read SS. On every other upper gap they read NSSNWW cyclically. The unused terminal upper gap has no turns. In each lower gap use B for the turn after the initial nonzero path, E for the turn before the terminal nonzero path, and I for an interior turn of an increasing traversal. At either end of an interval the retained ends read BBEE, and strictly inside the interval they read BBIEEI. These lists follow by retaining the selected roles in the four runs of the two-disk table. In particular each turn appears twice, and successive deletion of adjacent equal symbols empties every list. The path interiors use their own intermediate disks. The decreasing and increasing traversals across any one interval gap use distinct physical roles. These give simultaneous simple curves, with all tested turns in the boundary of the actual prism.

Their rows are exactly
\[
                         x_i^{-1}x_{p^{-1}i}^{-1},\quad 0\le i<h.
\]
All the cycles of \(p\) are even. Eliminating around each one gives a free generator and its alternating inverse. The last row is redundant. The result is
\[
                             F_{r/2+3}.
\]
One may omit one row per cycle without changing the group. For the full batch, the two nonzero paths cost four band traversals per row. Each interval has \(L-1\) short steps and one traversal of length \(L-1\) in the other direction. An interval step visits two two-band paths. The total cost of the batch is precisely \(4h+8r(L-1)\). All phases and interval matchings use this same bound. The source is recoverable through the finite markings on its original paired prism.

The free rank per input position can therefore tend to zero with growing \(L\). The logarithm of the inventory is of order \(r\log(rL)\), while the remaining free rank is of order \(r\). Resolving one generator per matched interval pair at sufficiently small average cost is still necessary. The topological effect of the redundant rows depends on the interval matching. For \(r=4,L=3\) with phases zero, the positive genera after all rows are \((1,1,3)\) for the nesting \((0\;3)(1\;2)\) and \((3)\) for the crossing \((0\;2)(1\;3)\). Both groups are free of rank five.
