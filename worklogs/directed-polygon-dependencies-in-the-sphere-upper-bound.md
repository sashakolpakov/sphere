# Directed dependencies in the signed polygon reconstruction

For unlabelled generalized triangulations of rational homology three-spheres at the original tetrahedron size \(N\), including \(S^3\),

\[
 \log S_N\le\log H_N\le \gamma N\log N+O(N\log\log N),\qquad
 \gamma=\frac{6\beta E}{E+D}=0.285030231112319\ldots,
\]

where \(E=4060/13467\), \(\beta=(3+64\log 2)/972\), and \(D=7\beta-1/3\). The change from \(E=10/33\) uses a directed graph on a nonsingular minor. Its edges specify which registrations a polygon needs. Small nonsingular groups of variables can be recovered together at linear total walk cost. [Signed polygon reconstruction and its previous estimate](signed-polygon-walks-for-the-sphere-upper-bound.md)

## A bounded-degree set of variables

Use the residual bundle graph, triangle degree \(d_i\), high bundles \(d_i\ge3\), and balanced polygon sums \(v_P\) from the signed polygon reconstruction. These sums are circulations on the bundle graph supported only on high bundles. Their restrictions to any specified collection \(X\) of high rows have rank at least \(|X|-b\), where \(b\) is the number of bad circuits. Indeed the corank on all the high rows is at most \(b\), and restriction of rows cannot increase row corank. A bundle \(i\) occurs in at most \(d_i\) polygon supports. The polygons use disjoint sets of source triangles, whose total size is at most the diagram genus \(g\).

Fix \(k=2\) or \(3\). Put \(X=\{i:3\le d_i\le k+1\}\), seed all high rows outside \(X\), and choose a nonsingular square minor of the restricted polygon matrix of full restricted rank. Seed the at most \(b\) unmatched rows in \(X\). A nonzero determinant term matches each remaining index \(i\) to its own distinct pivot polygon. Let \(M_{ij}\) be the coefficient of row \(i\) on the pivot polygon of \(j\). All diagonal entries are nonzero. Draw an arc \(i\to j\) for \(i\ne j\) when \(M_{ij}\ne0\). Each vertex has at most \(k\) outgoing arcs: the pivot column already uses one of its at most \(k+1\) incidences. Column lengths are unrestricted.

Process the strongly connected components of this directed graph in topological order. Every row outside the current component on one of its pivot polygons has already been registered, including the seeds. The diagonal submatrix on each component is nonsingular because the entire square minor is block triangular in this order.

If a component admits a colouring with \(k\) acyclic colour classes, keep its largest class for recovery and seed the rest. Process the kept class in topological order. Each pivot polygon then has a single remaining unknown row with a nonzero coefficient. The support of its circulation supplies a path on registered edges between the endpoints of that row. Such a path gives the registration from its marked source class and a terminal local class index. If a block of \(a\) unknown rows has an invertible principal submatrix and its chosen pivot polygons involve no other unknowns, the same rule recovers all \(a\): take linear combinations of the \(a\) circulations to leave a different single pivot in each. Their supports lie in the union of those polygons' supports. Hence the total lengths of all these paths are at most \(a\) times the number of edges in that union. The decoder stores only the actual paths and local indices, regardless of the coefficients in the linear combinations. [Path decoder and flux argument](signed-polygon-walks-for-the-sphere-upper-bound.md#a-counted-recovery-rule)

## Components requiring more colours

If a strongly connected component is not \(k\)-dicolourable, take a minimal induced subgraph requiring more than \(k\) colours. Every vertex in it has at least \(k\) out-neighbours and at least \(k\) in-neighbours: otherwise a \(k\)-colouring after its deletion extends using a colour absent in the deficient direction. As the out-degree bound is \(k\), all in- and out-degrees of this subgraph are exactly \(k\), and it has no arc leaving it within the component. Strong connectivity makes it the whole component. The directed Brooks theorem for maximum in- and out-degree now applies. For \(k=3\) the only exception is a bidirected \(K_4\). For \(k=2\) the exceptions are bidirected odd cycles, including the triangle. [Aboulker and Aubian, *Four proofs of the directed Brooks’ theorem*, Theorem 1.2](https://www.sciencedirect.com/science/article/abs/pii/S0012365X22003995)

For an exceptional triangle or \(K_4\), recover the entire component as an invertible principal block of size at most four. For a bidirected odd cycle of length \(m\ge5\), take two adjacent rows if their principal two-by-two block is nonsingular. Leave the two outside neighbours of this block as seeds and on the remaining path keep alternate vertices starting at its first. This recovers \(2+\lceil(m-4)/2\rceil=(m+1)/2\) rows. If every adjacent two-by-two principal block is singular, take any three consecutive vertices instead. Their open tridiagonal block is nonsingular: writing its diagonal as \(a_1,a_2,a_3\), and its upper and lower diagonals as \(b_i,c_i\), its determinant is \(a_3(a_1a_2-b_1c_1)-a_1b_2c_2=-a_1b_2c_2\ne0\). There is no edge between the first and third vertices because \(m\ge5\). Leave a seed on each side and keep alternate vertices on the remaining path. This recovers \(3+(m-5)/2=(m+1)/2\) rows. The kept singles have no arcs to or from the kept block or one another within this component.

In all cases at least a \(1/k\) fraction of matched rows are recovered. Each pivot polygon is used in at most one block of size at most four. The paths therefore cost at most \(12g\) steps on the balanced components, and another \(3g\) suffices for the unbalanced low components and the remaining forest inverse. Marks and delimited local paths at this budget still take \(O(g\log(2+B))\) bits for patch size \(B\). The chromatic choices, the topological order and the nonsingular blocks are not transmitted. Write \(s\) for the minimum number of unrestricted registrations with this enlarged linear walk budget, \(h=\sum_{d\ge3}e_d\) for the total high count, and \(e_d\) for the number of core bundles of degree \(d\). For both choices of \(k\), covering the other seeds from the forest reduction gives

\[
              s\le h-\frac1k\sum_{3\le d\le k+1}e_d+O(b).                 \tag{1}
\]

## The coefficient

The earlier harmonic estimate gives \(s\le \sum_{d\ge3}(1-1/d)e_d+O(b)\). Mix it with weight \(260/429\), (1) at \(k=2\) with weight \(92/429\) and (1) at \(k=3\) with weight \(77/429\). Then \(s\le\sum a_d e_d+O(b)\), where

\[
a_3=812/1287,\qquad a_4=1015/1287,\qquad
a_d=1-260/(429d)\quad(d\ge5).
\]

In the complementary greedy estimate use the cap nine instead of seven. In detail let \(p(r)=1/((r+1)(r+2))\), \(\mu_1=1/30\), \(\mu_t=(p(t)-p(t+1))/2\) for \(2\le t\le8\), \(\mu_9=0\), and \(\lambda_t=\mu_t-\mu_{t+1}\). The greedy inequalities for \(G_t(d,r)=(d+t+1-2r)\mathbf1_{r\le t}-(t+1)\) from the signed polygon proof give

\[
           s\le e/3-\sum_{d\ge3}c_{\min(d,9)}e_d+O(b),\qquad
           c_j=7/60-p(j)\quad(3\le j\le9).
\]

For an arithmetic check set \(F(d,r)=p(1)-p(r)+\sum_{t=1}^8\lambda_tG_t(d,r)\). For \(2\le r<d\le9\) its next difference is \(-(d-r-1)\lambda_r\), since \(p(r)-p(r+1)=2\mu_r\). Thus its minimum over \(2\le r\le d\) is \(F(d,d)\). One has \(F(2,2)=1/60\), \(F(3,3)=1/30\), and \(F(d+1,d+1)-F(d,d)=\mu_d\) for \(3\le d<9\). This gives \(F(d,d)=c_d/2\) for \(3\le d\le9\); \(F(d,1)=(d-2)/30\) is at least as large. For true degree two the minimum over both possible \(r\) is zero. For actual degree greater than nine, use monotonicity of each \(G_t\) in degree to cap it at nine. When \(r\ge9\) its right-hand greedy terms are constant in \(r\), and \(p\) decreases. Summing over both ends of the bundles gives the displayed bound, with only \(O(b)\) roots as in the forest reduction.

The inequality \(4060c_{\min(d,9)}\ge429a_d\) is an equality at \(d=3,4,5\). For \(5\le d\le9\), multiplying the difference by \(3d(d+1)(d+2)\) gives \((d-5)(134d^2+1852d-312)\). For \(d>9\), use \(4060c_9>429\). Combining the two estimates for \(s\) now gives

\[
                s\le Ee+O(b),\qquad E=\frac{4060}{3(4060+429)}.
\]

Finally mix with the planar estimate \(s\le6\beta g-De+O(b)\) as in the signed polygon proof. Its walk and seed costs at \(g=N+O(1+N/\log N)\), \(b=O(N/(\log N)^2)\) and \(B\asymp(\log N)^6\) prove the stated original-size bound. The exact coefficient also equals \(24360(3+64\log 2)/(6033216\log 2-134181)\). [Native tetrahedron reconstruction](patch-potentials-and-external-bundles.md#consequence-on-the-original-tetrahedron-scale)
