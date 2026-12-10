# Sharing a closed Heegaard filling across consecutive registered copies

Suppose a triangulated \(S^3=H_-\cup_F H_+\) carries a marked closed Heegaard surface \(F\) of genus \(h\). Let \(t\) be the total tetrahedron count and \(m\) the size of the actual interface chart. Reserve two disjoint small disks in face interiors away from the graph to be retained. For every \(r\ge1\) there is a triangulated \(S^3\) carrying a **closed genus-\(rh\) Heegaard surface** formed from \(r\) ordered copies of that chart, punctured at the connecting tubes. Its size is \(O(t+rm)\). Both handlebodies and the marked graph on each copy are present.

## Construction of the two handlebodies

Cut along \(F\), insert \(r\) parallel levels in the product collar, and retain the two original handlebodies on the ends. Index the regions from \(0\) through \(r\), with end regions \(H_-\) and \(H_+\). In each interior slab \(i\) choose a solid vertical cylinder \(D_i\times I\) at one of the reserved disks, alternating the choice so that consecutive cylinder feet on a level are disjoint. In the marked surface replace the two end disks of each cylinder by its side annulus. The ambient space is the same sphere throughout. Connecting consecutive surfaces by these tubes forms their connected sum.

The part of interior region \(i\) outside its cylinder is \((F\setminus\operatorname{int}D_i)\times I\), a genus-\(2h\) handlebody. For instance, cut the punctured orientable surface along \(2h\) proper arcs to a disk and take products with the interval. The solid cylinder itself joins regions \(i-1\) and \(i+1\) as a one-handle. Its attaching disks are disjoint from the removed cylinders in those adjacent regions. Thus each side is a chain of handlebodies joined by boundary connected sums, one chain on the even regions and one on the odd regions. Each is a handlebody. This directly verifies the splitting for arbitrary \(r\). The single drilled slab is the familiar product used in a type II splitting. [Scharlemann, lectures on Heegaard splittings](https://web.math.ucsb.edu/~mgscharl/papers/Kyoto.pdf)

The disk kernels can also be read in coordinates. Identify the homology of the joined surface with \(\bigoplus_{j=1}^{r}H_1(F_j;\mathbb Z)\) via the punctured copies, taking the registration on each level from the product. In an interior region the two adjacent levels both map by the product projection. Its kernel on those summands consists of \((v,-v)\). An end region contributes the original meridian kernel at that end. Boundary connected sums add no relations among the distinct pieces in a parity chain. For \(r=2\) one kernel is the diagonal difference and the opposite kernel is the direct sum of the *two original* end kernels. No second diagonal construction is needed.

In particular the construction retains the chart on an interior level while changing its disk relations. When both neighbouring regions are punctured products, a class supported on that level alone has its own nonzero image in each side whenever it was nonzero on \(F\). The actual meridian disks in a product piece come from proper arcs times the interval.

## Mesh and order

Use a fixed local refinement for the two reserved disks and triangulate each surface prism by a common vertex order. Each slab then costs \(O(m)\), including the cylinder and the chart on its side. The end handlebodies are each used only once. A bounded boundary refinement can be extended in a fresh collar. If the input has already been heavily subdivided on the interface, \(m\) counts that actual chart.

Mark the tube annuli and one end of the chain. Cutting the marked surface there recovers the punctured copies in order and a cap disk restores each abstract closed chart. The global orientation of the joined surface alternates relative to the product orientations. A local orientation flag per copy recovers the original oriented chart even when it has no orientation-reversing symmetry. All these marks use a finite alphabet.

For a word of several chart types, use this construction once per maximal consecutive run. Connect the resulting spheres by connected sums centred at unused face disks on the end copies, with a marked annulus joining the two splitting surfaces. The two complementary handlebodies undergo boundary connected sums. A bounded number of additional reserved disks per chart suffices at run ends. For runs \(I\) of types \(a(I)\) this gives cost

\[
O\!\left(\sum_I t_{a(I)}+\sum_I |I|m_{a(I)}\right).
\]

In particular, for genus-\(h\) doubled leaf blocks with \(O(h)\) chart size, one [closed-surface embedding](../surface-map-heegaard-embedding-cost.md) per run gives actual sphere cost \(O(bh+R h\log(h+1))\) for \(b\) blocks and \(R\) runs. The tube marks retain the sequence of block graphs. This improves the repeated-block closed filling without requiring a cap disk for the boundary of an embedded ribbon.

The [integral correction](batched-integral-corrections-for-chord-intersections.md) pays once per distinct type even for arbitrarily interleaved occurrences. The product above pays once per **run**. Sorting the blocks into runs loses their original word unless a separate physical registration retains it. A geometric construction with cost once per distinct type and with the original order recoverable would close this gap for the independent-block family.
