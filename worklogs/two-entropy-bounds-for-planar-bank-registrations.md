# Where factorial registration can survive in the two-bank sphere construction

Use the native four matchings \(I,A,B,C\) on \(n\) sheets. Each \(I,A,B\) or \(I,A,C\) component is a three-coloured spherical map. The bipartite incidence graph \(J\) of these two banks has one edge for each shared \(I,A\) cycle, labelled by its number of black sheets. It is connected. Let \(r=|E(J)|-|V(J)|+1\). The [two-bank presentation](two-planar-permutation-maps-and-the-remaining-sphere-relators.md) gives a free group of rank \(r\) before the mixed \(B,C\) disks are attached.

## The registration left after a spanning tree

Choose any spanning tree of \(J\). For \(j\ge1\), let \(q_j\) be the number of edges of length \(j\) outside it; \(\sum q_j=r\). The number of rooted native realizations admitting such a tree with \(\prod_j q_j!\le K\) is at most
\[
                                 C^n K .
\]
This bound already holds when only the two bank families have planar links. Root the tree and visit the components in depth-first order. Record their rooted, colour-marked planar maps in that order. A planar component with \(\ell\) edges has \(C_1^\ell\) such codes (for example record a plane spanning tree and the remaining noncrossing chords with their contour endpoints). The maps have \(O(n)\) total edges. The size list, which bank contains the root, and a root sheet in the final assembly cost at most exponentially many choices. At each cycle port, mark parent, child or leftover. A rooted planar map gives a deterministic order of its ports; visit children in that order. Mark one phase in each identified cycle to specify the black basepoints the gluing identifies. Even independently marking the phases in both banks costs at most \(\prod_e j_e^2\le\exp(2n)\), since \(\sum_e j_e=n\). Optional orientation bits have exponential cost as well.

The tree registrations are now fixed. List the remaining ports of each length in each bank in traversal order. A permutation on its \(q_j\) ports supplies exactly the missing registration for that length. All earlier data have exponential cost with a fixed ambient constant; the bound follows by summing over those data. Minimizing over spanning trees is valid because the encoder can pick the minimizing tree and the code reproduces the choices used. In particular \(K=r!\) always suffices.

## A second bound near the other end of the rank range

For a sphere, if \(h\) is the cycle count of \(B^{-1}C\), the \(h\) integral attaching rows must span a lattice of rank \(r\) and sum to zero. Thus \(h\ge r+1\). Equivalently \(p=B^{-1}C\) is a permutation of transposition length at most \(n-r-1\). Fix the \(I,A,B\) bank, including all its components. Its unlabelled decorated planar maps have \(C_2^n\) descriptions by rooted ordered component encodings. Pick their deterministic sheet numbering with \(I\) normalized to the identity. In these coordinates \(C=Bp\), so each possible \(p\) gives at most one completion. For \(0\le d\le n-1\), the class with \(n-r-1\le d\) consequently has size at most
\[
 C_3^n \sum_{h=0}^d \left[{n\atop n-h}\right]
 \ \le\ C_3^n\sum_{h=0}^d\frac{\bigl(\binom n2\bigr)^h}{h!}.
\]
The brackets are unsigned Stirling numbers of the first kind. The inequality follows from \(\prod_{i=0}^{n-1}(1+it)\): its \(h\)-th coefficient is the elementary symmetric polynomial in \(0,\ldots,n-1\), at most \((\sum i)^h/h!\). No arbitrary numbering of components is needed in this count. At least one canonical bank labelling is available for every isomorphism class, while every rooted output is determined by a labelled \(C\) and the root sheet.

For fixed \(L\), both \(r\le Ln/\log n\) and \(n-r-1\le Ln/\log n\) therefore have only \(C_L^n\) possibilities. A superexponential family would have to survive both restrictions for every choice of palette, after discarding exponential subfamilies. Taking \(A=I\) and both banks connected allows \((n-1)!\) choices of the \(n\)-cycle \(C\) for fixed \(n\)-cycle \(B\) before imposing the sphere condition. Here \(r=n-1\) forces \(h=n\) and hence \(C=B\) exactly. Both estimates leave the intermediate-rank range open.

For comparison, the three jacket genera in any connected closed coloured orientable 3-manifold satisfy \(\sum r_i=n+3-v\), where \(v\ge4\) is the number of triangulation vertices. In the three jacket Euler formulas every two-colour disk occurs twice, and the total number of these disks is \(2n+v\) by the 3-manifold Euler formula. Thus one choice satisfies \(r_i\le(n-1)/3\). With \(N=2n\) the general spanning-tree estimate recovers the known scale \(C^N N^{N/6}\) for the ambient upper bound. The factorial with individual port lengths and the mixed-row bound above are the quantities to check on the sphere subfamily. [Chapuy–Perarnau, Theorem 1](https://arxiv.org/abs/1807.01022)
