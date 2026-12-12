# Reading all meridian phases from row and column differences

Put the \(r\) summands of the [connected-sum link](meridian-phases-in-sphere-covers-of-connected-sum-knots.md#a-single-nonsplit-two-component-link-gives-every-clock-length) in row-major order on a rectangular grid. Let \(a_v\in\mathbb Z/k\) be the phase at cell \(v\), and let \(d(x,y)\) be circular distance in clock steps. For **every** phase array there is a marked sphere containing the row-major input path, the oriented \(k\)-site clock rim and separate tethers from the input sites to their specified physical clock hubs. Its size in tetrahedra is
\[
 O\!\left(k+r+
     \min_{T}\sum_{uv\in T}\log\bigl(1+d(a_u,a_v)\bigr)\right),
\]
where \(T\) ranges over spanning trees of the rectangular grid. A path is allowed as a one-dimensional grid. The first input can specify the clock origin. This reads the successive old-site/new-letter transpositions of the group action and allows a different tree for every input.

## A short walk in a single cyclically ordered clock tree

Fix \(T\), let \(N=2^{\lceil\log_2 k\rceil}\), and locate clock site \(i\) at leaf \(\lfloor Ni/k\rfloor+t\bmod N\) of the full ordered binary tree with \(N\) leaves. Its circular leaf order is the clock order, including across its linear cut. The intervening unused leaves cost \(O(k)\). An old pair at distance \(d>0\) has circular leaf distance \(D\le2d\). For a uniform common shift \(t\), the chance its leaves lie in different dyadic blocks of size \(2^j\) is at most \(\min(1,D/2^j)\), by testing the possible block boundaries on a shortest leaf interval. The tree distance is twice the number of separated block levels. Summing this geometric tail gives expected tree distance \(O(\log(1+d))\), with zero distance for equal sites. There is a single shift attaining the resulting bound on the sum of distances over all edges of \(T\).

Traverse \(T\) in rooted depth-first order, traversing every edge twice. From the phase leaf at each vertex move to the phase leaf at the next vertex along the unique route in the binary clock tree. Mark each grid cell at its first visit. Holds at a leaf use separate consecutive times. This takes
\[
                 O\!\left(r+\sum_{uv\in T}\log(1+d(a_u,a_v))\right)
\]
time sites and clock-tree steps. The traversal need not be reproduced by the decoder.

Thicken the plane binary clock tree to a disk, with a polygonal chamber per vertex and a strip per edge, and take its product with an interval. This is a ball. Put the temporal path through the chambers and strips in chronological order, as in the [walk on a spatial carrier](walks-on-spatial-class-carriers.md#local-geometry-and-the-order-on-the-rim). A passage in a chamber enters and exits its assigned port rays at increasing heights. Distinct visits have disjoint time intervals. In each edge strip the crossings at its two ends occur in the same chronological order, so parallel tracks connect them. Only the local passage levels need mesh vertices. Each chamber has boundedly many ports; subdivide a port rectangle by its local levels and use a linear-size triangulation of the strip between two ordered lists, extending the boundary charts by coning any remaining disk prisms. This costs \(O(1+\text{local visits})\) per chamber and \(O(1+\text{visits at its ends})\) per strip. Bounded clock-tree degree makes the total linear in \(k\) and the walk length.

At each marked leaf visit add one radial tether through a private chamber sector to the side of the thickened disk, at that visit's own height. The resulting feet at a leaf are on one vertical boundary segment. In a separate rectangular patch there, join all these feet by a fan to one hub on the upper boundary circle. The patches for distinct leaves are disjoint. Place the other clock sites on the same circle in leaf order and retain its oriented polygon, even at leaves without visits. The fans and boundary-circle charts cost \(O(k+r)\). Cone the outer boundary of the ball to close a sphere. The input path now sees stations in first-visit order of \(T\).

## Restoring the prescribed summand order at linear cost

The permutation between row-major order and the tree's first visits has a physical chart with \(O(r)\) tetrahedra for every chosen grid tree. Draw a row-major path in a rectangular grid strip with a parallel return lane at the end of each row. At another height draw a contour of a ribbon neighbourhood of \(T\), cut open at the root. This contour visits the first-visit corner of every vertex in depth-first order. Place one station in each cell on both traversals and join these stations by a private arc in that cell. Both traversals are simple. A tree edge has only two contour strands, and a cell has at most four clock-independent grid directions, so turns, unused edges, corner selections and the return lane admit a fixed finite set of local three-ball patches. Their boundary disks have matching charts. The two traversals, their tethers, and the ambient box therefore cost \(O(r)\). Close the box to a sphere by a cone.

Remove the interior of a small ball neighbourhood of the contour path. A circle on its frontier visits the \(r\) severed tethers in the contour's linear order, by following one side of the path and returning through a gap. The complement is a ball containing the row-major path and its tethers. Conversely remove a path neighbourhood from the temporally marked clock sphere. Its complementary ball contains the clock rim, hubs and tethers with the same first-visit order of feet on its frontier. On either frontier, one longitudinal rail takes the tether ends in path order and a parallel return rail and two cap arcs complete the circle. At fewer than three stations add auxiliary rim vertices on each side. Ordered-rim disk collars identify the two frontier meshes with linear additional size in their total boundary sizes. Glue the two balls to obtain a sphere. The joined tethers lead from the row-major path to the specified individual clock hubs. All roles use a fixed palette and admit the usual linear-size [uncoloured encoding](expanding-matchings-and-recoverable-sphere-surgery.md#recovering-the-action-after-surgery).

## The gain for column words

For \(r=mb\) with \(b\) columns, choose each column's first phase arbitrarily and let its successive increments lie in \([-D,D]\), with \(2D+1\le k\). Use the vertical chains and the first row as \(T\). The chart has size
\[
        O\bigl(k+r+b\log(2+k)+(r-b)\log(1+D)\bigr).
\]
The full family has exactly \(k^{b-1}(2D+1)^{r-b}\) phase words up to a common shift. Thus even independently chosen column origins cost only at the first row, although the summand order passes from one column to another on every row. For fixed \(D\) and \(m\ge\log(2+k)\), the full list of individual phases has a physical record of size \(O(k+r)\).

The improvement here is in the geometric cost of correlated words. For a fixed grid, every word with minimum tree sum at most \(B\) can also be described by an \(O(r)\)-bit edge mask for a minimizing tree, a root phase, and signed differences on its edges. A sign and a self-delimiting binary description of each distance cost \(O(1+\log(1+d))\) bits. Thus there are at most \(k\exp(O(r+B))\) words at this budget. Consequently, counting this family against the displayed construction budget gives a bounded rate. A still smaller geometric realization would require a different estimate.
