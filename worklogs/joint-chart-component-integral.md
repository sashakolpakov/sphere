# A discrete integral for simultaneous chart registration

Use the actual common row set V and metric d from [the simultaneous-walk certificate](common-row-metric-and-parity-packets.md). The two contracted planar charts have bounded degree after the linear marked normalization. Let G_r have vertex set V and an edge rt whenever d(r,t)<=r. Write c_r for its number of components. All distances are integers, and eventually c_r=1.

The metric minimum-spanning-tree length has the exact expression

```
L = sum_(r>=0) (c_r - 1).
```

Indeed Kruskal's algorithm has exactly c_(w-1)-c_w edges of weight w, with zero terms allowed. Summation by parts gives the expression. Equivalently there are k-1 component-merger lifetimes; each contributes its merger threshold to L. No geometric approximation or continuous interval-pairing potential is used.

This gives a precise version of a cost integral in the present combinatorics. The sphere upper-bound target for this particular code is a uniform estimate on the total persistence of the components of the *joint* metric, after any transformations whose size and inverse entropy have already been controlled. Separate connectivity of the two planar charts does not provide this estimate. Binary homology supplies the two-terminal packet inequality in the cited note, but no linear bound on its sum.

There is also a product-graph interpretation. In the Cartesian product of M_0 and M_1, the true matching is the set of k points (r,r), written using the two initially separate chart namings. Product-graph distance between two such points is d. If S is the fewest edges of a connected subgraph containing these k points, then

```
S <= L <= 2S.
```

The first inequality realizes metric-tree edges by product paths. The second doubles a product Steiner tree, visits the required points in order, and shortcuts to a metric tour and then a spanning tree. With one root pair and a constant port alphabet, a traversal of this connected product subgraph has O(S) bits. Marking the stops at the true matched points and giving their finite cyclic alignments recovers the same row registration. Thus Steiner sharing changes this certificate by only a constant factor.

The walk bound is exp(C(s+L)) for an absolute constant C after fixing the chart and mark conventions. Consequently, if a family of inputs with s<=a n has at least exp(c n log h-O(n)) distinct outputs, then, for any sufficiently small fixed b>0, only a vanishing fraction of that family can have L<=b n log h. The proof compares exp(C(a n+b n log h)) with the family size and chooses Cb<c. This is conditional on having the distinct output family: it is not evidence that a proposed lower-bound geometry works. Nor does a large L exclude other, shorter registration certificates.

The integral is therefore an exact obstruction and a possible upper-bound target. Showing that a local simplification lowers it sufficiently cheaply would require a new proof both of the metric change and of the inverse encoding cost; it is not supplied by the identity itself.

The [transverse polygonal-join family](transverse-join-obstructs-linear-joint-row-tours.md), independently audited by root, has L=Omega(s^(5/4)) even after both opposite cycle families are bounded by four. Thus a uniform linear estimate for this unmodified potential is false for spheres. A viable use must change the chart or encode repeated structure more efficiently; the component integral by itself is not a universal sphere code.
