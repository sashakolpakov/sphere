# A constant-size honest subdivision of a vertex-sharing gluing construction

Suppose a regular simplicial-cell 3-manifold M is built from a tree of N tetrahedra by gluing boundary triangle pairs. At every step the two triangles share a true vertex, and the gluing fixes such a vertex. Native colour-preserving gluings have this property whenever their two triangles share a vertex of the same colour. The intermediate spaces may be regular simplicial-cell pseudomanifolds rather than abstract simplicial complexes.

The barycentric subdivision of M is an honest simplicial 3-manifold with 24N tetrahedra. It has a vertex-sharing, or 2-LC, construction on those 24N tetrahedra. The following explicit lift avoids requiring a shelling of a generalized boundary sphere.

## Preparing the subdivided initial tree

Subdivide each original tetrahedron into its 24 barycentric flag tetrahedra. Choose a spanning tree of the internal dual graph of each such cluster. For every face gluing in the original tetrahedron tree, choose just one of the six corresponding subdivided triangle pairs. The internal cluster trees and these N-1 additional edges form a tree on the 24N flag tetrahedra.

Begin with that tree of flag tetrahedra. Within each original cluster, close all its remaining internal face pairs. Every such face contains the original tetrahedron's barycentre; all copies of that barycentre were already identified along its internal cluster tree. Thus each is a vertex-sharing gluing. After these steps each original tetrahedron has its complete barycentric subdivision.

For every old tree adjacency close the remaining five subdivided triangle pairs. Each contains the barycentre of the old common face, already identified by its one selected gluing. These steps are vertex-sharing too. The result is precisely the barycentric subdivision of the original tetrahedron tree.

## Lifting a later boundary gluing

Suppose two old boundary triangles F,F' are to be identified, fixing a common true vertex v. Their barycentric subdivisions each have six triangles. First glue a matching pair containing v. It is a vertex-sharing gluing and identifies the barycentres of F and F'. Every remaining small triangle on either side contains its face barycentre. Consequently all five remaining pairs are vertex-sharing, in any order. After all six moves the complex is the subdivision of the next old stage.

The partial steps still have regular simplex closures: their equivalence relations are subsets of the final regular identifications, so they cannot identify two distinct vertices or faces within a single flag simplex. Boundary facets are each used at most once. This is within the regular simplicial-cell pseudomanifold convention for 2-LC constructions. At the end, a regular simplicial-cell complex has Boolean face intervals, and its order complex is an honest simplicial complex; its maximal chains are precisely the 24 flags of each old tetrahedron.

## Counting and recovery

Benedetti and Pavelka prove that, in fixed dimension, the number of simplicial 2-LC manifolds is exponential in the number of facets. Their intermediate pseudomanifolds are explicitly allowed to be regular simplicial CW complexes that are not simplicial complexes. Applying their theorem to the honest 24N-tetrahedron output gives an exponential count. [Definition 2.1 and Theorem 3.6](https://ems.press/content/serial-article-files/43622).

For the native four-colour inputs, mark each subdivision vertex by the dimension of its original cell, and mark rank-zero vertices additionally by their original colour. This is a fixed finite palette. The marked order complex recovers the old cells and their face poset: vertices are old cells and simplices are their incidence chains. The rank-zero colours recover each tetrahedron's colour-preserving facet maps. Thus an uncoloured subdivided output has at most exp(O(N)) possible native predecessors, even if unmarked subdivisions happen to be isomorphic. No gluing order or spanning-tree order is encoded in this inverse.

Therefore a native class admitting the displayed vertex-sharing face-gluing construction is exponentially counted at its ORIGINAL tetrahedron size. This statement does not assert that every sphere chart admits such a construction. The substantive application is to prove the required shared vertex in every native gluing step.

The upper-bound agent independently checked the flag-tree assembly, each shared-barycentre gluing, the honest final order complex and the finite-palette native inverse. The [unique common-tree theorem](acyclic-common-tree-sphere-charts-are-two-lc.md) supplies one actual native class to which this lemma applies.
