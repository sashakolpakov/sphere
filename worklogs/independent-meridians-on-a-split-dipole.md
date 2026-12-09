# Independently necessary meridians on a common sphere anchor

For \(h\ge2\) and \(m\ge2(h-1)\) put \(f=m-2(h-1)\). There is a fixed rooted connected source chart on \(m\) edges and a family of sphere registrations on \(4m\) tetrahedra of size at least
\[
  \binom{h-2}{\lfloor(h-2)/2\rfloor}\,\mathrm{Cat}_f^2 .
\]
In every registration the source chart leaves a quotient \(F_{h-1}\). Exactly \(h-1\) specified satellite charts are independently necessary to kill it. Omitting any \(k\) of their normal images from the fixed presentation leaves \(F_k\), even after imposing all the other charts. The binomial factor counts independently recoverable choices of **which labelled generators are equated** by the satellite charts. Their abstract charts are identical in all cases.

## The chart and the variable tree

Take a plane star with centre \(y\), peripheral vertices \(x_0,\ldots,x_{h-1}\) in cyclic order, and a parallel bundle of edges from each \(x_i\) to \(y\). Reserve one slot at \(x_0\) and at \(x_t\), where \(t=1+\lfloor(h-2)/2\rfloor\). Reserve two at every other \(x_i\). Place all \(f\) other slots consecutively in the bundle at \(x_0\). Root the chart at a specified dart. The rotation at \(y\) numbers all slots.

Place \(0,\ldots,h-1\) in order on a convex polygon. Starting at \(0\), visit the points along a path by repeatedly taking either end of the still-unvisited interval \(1,\ldots,h-1\), leaving \(t\) for the last visit. Every new straight edge lies on the boundary of the convex hull of its starting point and the remaining points. Its later edges therefore do not cross it. The endpoint condition specifies \(t-1\) left removals among the first \(h-2\) choices. This gives the stated binomial number of distinct undirected Hamilton paths, since the initial endpoint \(0\) recovers the direction.

At each vertex put its one or two incident path ends on the reserved slots in the order induced by the noncrossing drawing. Equivalently truncate small disjoint corners of the polygon and use the incident order along the truncated corner. This replaces the path edges by a noncrossing matching of the reserved slots. A two-edge dipole satellite receives the two slots of each pair. These are \(h-1\) separate charts. Independently choose two arbitrary noncrossing partitions of the \(f\) free slots, one at each end. Use the connected components of the split dipole on those slots as the other satellite charts, with the reversed plane orientation. They use no reserved slots. Every source edge is registered once, giving \(4m\) tetrahedra.

Both ribbon tests in the [many-chart group calculation](many-chart-sphere-registrations.md#the-many-chart-full-group) hold. At \(y\) the satellite vertex partition consists of the noncrossing reserved pairs and one noncrossing partition of the consecutive free packet. At the other end the source partition is the partition into consecutive bundles and the satellite partition consists of the same reserved pairs and the other noncrossing free partition. At either end draw the two systems of block stars on opposite sides of the common circle, joining corresponding slots. The induced rotations are precisely those of the source chart and the oppositely oriented satellite charts.

## The full group and the inverse

The common target graph \(Y\) is the \(m\)-edge dipole. At the \(x\) end each reserved pair identifies successive vertices of the Hamilton path, so all \(x_i\) become one vertex. At the other end the source already has just \(y\). The target has one edge per original slot. The cycles of the source star of parallel bundles impose exactly equality of edge paths within each bundle. This follows by taking one edge per bundle as its spanning tree and using the other parallel edges for fundamental cycles. The resulting graph is a dipole on \(h\) edges, one per \(i\), giving the free group \(F_{h-1}\).

Each free satellite chart maps entirely into the one edge indexed by \(0\) after this identification and imposes no further relation. The sole cycle of each two-edge satellite equates the edge paths indexed by its two path vertices. Imposing an arbitrary subset simply identifies edges in each component of the retained subforest. With \(k\) tree edges omitted it has \(k+1\) components. Its quotient graph is a dipole on \(k+1\) edges and has fundamental group \(F_k\). In particular the full group is trivial, which proves sphericity by the truncated-group criterion.

The source root and colours recover the numbering at \(y\). The satellites at its reserved slots recover the labelled Hamilton path. On the other slots their two vertex partitions recover both Catalan choices. Forgetting the root and colours costs at most \(192m\) on the uncoloured sphere count by the same rooted-chart inverse. The displayed number counts rooted registrations before this loss.

The entire three-colour anchor can also be fixed. Break the free packet into pieces of length \(L=\lfloor\sqrt{\log m}\rfloor\), allowing independent partitions on each full piece and singletons on the remainder. Each resulting free component has at most \(L\) edges. Its unrooted type is described using two permutations of at most \(L\) sites, so the number of possible multisets is at most \((m+1)^{\exp(O(L\log L))}=\exp(o(m))\). The reserved satellite multiset is always \(h-1\) copies of one dipole, independently of every other choice. For sufficiently large \(m\), a common anchor therefore retains at least
\[
 \binom{h-2}{\lfloor(h-2)/2\rfloor}\,16^{m-2(h-1)}\exp(-o(m))
\]
rooted registrations. The loss bound is uniform in \(h\). In particular \(h\to\infty,\ h=o(m)\) retains the full rate \(16\) per source edge while the number of independently necessary satellite relations tends to infinity. These are exponential lower bounds in tetrahedron count.
