# When two boundary roses have the same crossings

In a compact matching exterior, a calculation of the classes carried by two boundary graphs can settle their entire crossing comparison at once. In particular, if paired petals on two disjoint roses carry the same mod-two class in the compact manifold, their two chord interlacement matrices agree at every width. If all pairs have the same discrepancy in compact homology, the mismatch graph is a single complete bipartite cut. Passing to differences along a tree removes that discrepancy. This gives a way to choose generators for geometrically synchronized cancellations.

## Boundary calculation

Let $M$ be a compact oriented three-manifold. Take two embedded roses in its boundary and index their petals by the same finite set. Orientations of the petals are immaterial over the field with two elements. Write $u_i,v_i$ for the classes of the petals in boundary homology, $j$ for inclusion into the compact manifold, and $A_U,A_V$ for their mod-two intersection matrices. At a rose vertex calculate the off-diagonal entry by alternating the four incident germs in its oriented link circle. This computes the intersection pairing by pushing the two turns slightly apart in the vertex disk.

Suppose the roses are disjoint. More generally it suffices that the mixed matrix $C_{ij}=u_i\cdot v_j$ is symmetric. Put $w_i=u_i+v_i$ and let $W$ be their span in boundary homology. Then
$$
 (A_U+A_V)_{ij}=w_i\cdot w_j,\qquad
 \operatorname{rank}(A_U+A_V)\le 2\dim j(W).
$$
Indeed the kernel of $j$ is isotropic for the boundary pairing. One proof takes relative bounding two-cycles in general position. Their intersection is a compact one-chain, and the mod-two count of the endpoints coming from their boundary intersection is zero. Thus $W\cap\ker j$ is isotropic of codimension $\dim j(W)$ in $W$. In a basis starting with this isotropic space the restriction matrix has a zero upper-left block, which gives the rank bound. Without symmetry of the mixed matrix the same calculation applies to $A_U+A_V+C+C^\top$. [Boundary intersection theorem, Theorem 0.4](https://www3.nd.edu/~andyp/notes/HalfLivesHalfDies.pdf)

In particular $j(u_i)=j(v_i)$ for every $i$ forces exact equality. Suppose instead that $j(w_i)=z$ for all $i$. Fix an index $p$ and set $b_i=w_p\cdot w_i$. Both $w_i+w_p$ and $w_j+w_p$ bound, so
$$
                 (A_U+A_V)_{ij}=b_i+b_j .
$$
The two values of $b_i$ partition the labels. Crossings differ precisely between the two parts. Hence if a construction pins two guard positions, it need only verify which remaining petals intersect $w_p$ oddly to test whether all remaining crossings agree. Both parts can be large.

## Differences and the full free group

For each edge $e=ij$ of any tree on the petal labels replace the two classes by $u_i+u_j$ and $v_i+v_j$. Their compact discrepancies are zero when the original discrepancies are constant. Their intersection matrices agree, since the change of labels on both roses is the same linear map and the mixed pairing remains symmetric. To use this calculation on an actual boundary, one must exhibit geometric representatives for the difference petals with their claimed germs. The geometric cost depends on the chosen representatives.

There is a corresponding elementary change of *free* basis. Orient the edges of a tree away from root $r$. If the original compact based generators freely generate on $x_1,\ldots,x_k$, put $d_e=x_i^{-1}x_j$ along the edge from $i$ to $j$. Then $x_r$ and the $k-1$ elements $d_e$ form a free basis. The inverse substitution writes $x_j$ as $x_r$ times the ordered product along its unique root path. Thus imposing all genuine difference relators leaves exactly an infinite cyclic group. For example, if one bank carries $x_i$ and the other carries $t x_i^{-1}$ in a consistent basing, the comparison of two successive routes on the latter bank gives $(t x_i^{-1})^{-1}(t x_j^{-1})=x_i x_j^{-1}$. This is freely conjugate to $d_e^{-1}$. An independently chosen conjugator on every individual route would invalidate the cancellation of the two $t$'s.

When the exterior has one boundary of genus $k$, attaching along $k-1$ disjoint curves giving these relators leaves connected torus boundary. Their independent classes in compact homology give independence on the boundary. The connected-complement criterion for disjoint curves and Euler characteristic give the torus. The cyclic compact group then gives a solid torus and a linear-cost sphere extension. [Compact solid-torus criterion](one-ball-filling-from-a-tree-in-the-matching-link.md#one-generator-may-survive)

## What a synchronized pivot accomplishes

On an oriented ribbon graph with a single vertex, suppose petals $a,b$ alternate. Cutting the vertex disk at the ends of $a$ gives two daughters. The remaining band $b$ joins distinct daughters. Contract it to obtain a single disk again. The pair spanned one punctured torus. For each unused class $x$, its projection orthogonal to this pair is
$$
 x'=x+(x\cdot b)a+(x\cdot a)b .
$$
The new intersection of two unused labels is $x'\cdot y'$. This is the Schur complement of the invertible two-by-two principal block. Cutting at $b$ and contracting $a$ gives the same update. Hence equal initial matrices permit repeated common choices of crossing pairs until the remaining two matrices vanish. The zero-matrix remainder on each rose is a noncrossing diagram. [Geometric pivot on an actual polygon schema](a-linear-two-pole-resolution-of-every-polygon-schema.md)

The step still requiring a mesh bound is the contraction after crossing sectors have split. In the small boundary torus of a transverse pair, the graph from the old rose vertex to the face center has four spokes. Model this torus by a square with opposite sides identified, its corners all at the old vertex, and its center joined to all four corners. The two complementary regions are disks, one on each identified pair of opposite square sides. Every essential meridian meets this graph. A filling that requires all four radial faces to be untouched cannot be justified by moving the meridian into one complementary region. An actual three-dimensional restoring disk can instead use material on the other bank. Its total size and its intersections with the marked reader must be controlled. [Paired restoration using material disks](a-linear-two-pole-resolution-of-every-polygon-schema.md#remove-an-interleaving-pair)

## How much genus reduction would suffice

Suppose for each fixed number of stages $s$, at arbitrarily large widths $n$, the resulting marked products still distinguish at least $\exp(c n\log n-O_s(n))$ inputs, with $c>0$ independent of $s$. Assume the product and matching occupy at most $C_s n$ cells. Require a common marked identification of the two remaining end charts, of genus at most $\varepsilon_s n$, compatible with the product. The standard Heegaard construction can accommodate the product when its two end meshes agree under this identification. Cut open the marked middle surface of the standard embedding and insert the product along that identification. This takes at most
$$
                    O(C_s n+\varepsilon_s n\log(2+n))
$$
tetrahedra, with an absolute constant in the genus term. Finite marks cost at most exponentially many decorations in the output size. [Surface embedding estimate](../surface-map-heegaard-embedding-cost.md)

If $\varepsilon_s\to0$, these hypotheses give an infinite all-size exponential base. For any proposed base first fix $s$ with $\varepsilon_s$ sufficiently small, and only then send $n$ to infinity. The linear term with coefficient $C_s$ disappears after division by $n\log n$. Pigeonhole the output size and apply the all-size growth limit. This argument permits arbitrarily rapid growth of $C_s$ in $s$. A single constant fractional reduction supplies one improvement only. For the existing pocket construction the matched product and the first residual genus are explicit. A repeatable reduction preserving the entropy hypothesis would give the desired lower bound. [Marked product with torus pockets](a-factorial-matching-in-disjoint-torus-pockets.md) · [All-size growth](../sphere-growth-alternatives.md)

The [one-end chart threshold](one-end-chart-threshold-for-factorial-surface-products.md) gives a stronger alternative for these particular pockets. It prices just one terminal chart and can use an additional genus drop of vanishing relative size.
