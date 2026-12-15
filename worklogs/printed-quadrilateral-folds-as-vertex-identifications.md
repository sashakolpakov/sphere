# Printed quadrilateral folds as vertex identifications

A printed fold can replace two vertices of the ordinary compact exterior by one. In the six-position example below there are three such identifications. Each of three closing curves traverses one identified pair exactly once. The resulting 2,878-tetrahedron sphere retains three marked paths and their six endpoints on one numerical edge.

## A local comparison

Write `Q` for the distinguished vertex, which may be ideal. Suppose every tetrahedron contains at most one corner at `Q`. The subcomplex consisting of all simplices with no corner at `Q` is homotopy equivalent to the compact exterior of `Q`. Indeed, in each simplex meeting `Q` renormalize the barycentric coordinates at the other vertices to sum to one. This gives a deformation retraction after the point `Q` is removed, respects every face identification and also applies with a small conical neighbourhood truncated.

Use the following two versions of the same fold.

* In the ordinary version an embedded triangulated bigon `D` has endpoints `Q,V`, with `U` an interior vertex joined to `Q` by a true edge. A two-cone fold splits the disk into its two banks. In each bank its standard closing bigon has two triangles `QZV` around a private vertex `Z`, and the cone centre is `O`.
* In the printed version a 0-to-2 move on that `QU` edge introduces an edge `HH′`. The two original pages are now the same formal disk slit along `QU`. Its four boundary corners, in order, are `U,Q₁,V,Q₂`. The two copies of `Q` are the same material vertex. Each bank cone uses the two standard triangles `UQ₁V` and `UQ₂V` with common diagonal `UV`. The two banks have distinct `O` and distinct diagonals. The fold identifies the two standard faces **within each bank**.

Require genuine matching pages on both versions, with the slit exactly as described. Require that the other old non-`Q` faces, their corners, and their bank attachments agree. The disk embeds in each open cell except for the specified identification at `Q`. The two ordinary lifts of `U` are distinct. The private simplices in the following collapses have the indicated free faces, and the common outside attaching maps give no additional identifications.

Under these hypotheses the printed compact cell complex collapses to the same reduced complex as the ordinary one with its two `U` lifts identified. To see this, delete the `Q` simplices from the abstract page. Slitting the single edge `QU` has removed no non-`Q` simplex and the abstract surviving page is the same on both versions. Each bank contributes the cone from its own `O` over that page. The extra no-`Q` part of the ordinary standard bigon is one triangle `OVZ`. Collapse its free edge `VZ` and then the private leaf `OZ`. In the printed bank the corresponding extra triangle is `OUV`. Collapse it using its private edge `UV`. Although there are two standard cone tetrahedra in each bank, their non-`Q` triangle is one true face. At the 0-to-2 move there are two tetrahedra and one non-`Q` triangle `UHH′`. It collapses across `HH′`. When tracking a path, replace a traversal of the printed edge by the other two sides of this triangle. In the ordinary fold `U` belongs to the two separate copies of the page interior. Slitting `QU` puts `U` on the boundary of the printed page, where the outside incidences keep the same material vertex.

In a sequence of folds the comparison must also respect later slits at `U`. A direct certificate is a bijection of reduced cells in positive dimensions preserving **all** face maps, including the ordered corners of loop edges and triangles. In dimension zero the map must give exactly the specified identifications. This is the certificate used below. The different printed folds may end at different true vertices `U`.

## A sphere-filling criterion

Let the ordinary reduced complex `X` be connected and simply connected. Suppose the printed compact exterior has the homotopy type of `X` with disjoint finite sets of vertices `F₁,…,Fₘ` identified within each set. Put `g=Σ(|Fᵢ|−1)`. For each set attach a star with a new centre and one radial arc to each of its vertices. Collapsing that contractible star gives the vertex identification. Van Kampen now computes the fundamental group from the graph obtained by treating all of `X` as one vertex for the purpose of this presentation. Each star of size `d` contributes `d−1` free generators. In particular, within each `Fᵢ`, traversals from one old vertex to the other in the edges of any spanning tree give a free basis of that factor.

Suppose the printed exterior is orientable and has a single closed boundary component of genus `g`. Suppose `g` disjoint simple attaching curves on it represent, up to conjugacy and reversal, the tree traversals in all these sets. Their normal closures kill the full fundamental group. Their images in first homology are independent, hence their boundary homology classes are also independent. Cutting the boundary surface along all of them leaves it connected. Otherwise the oriented frontier of a proper union of complementary regions would give a nonzero relation among the curves. The compressed boundary is thus one sphere. After filling it with a ball the resulting closed orientable simply connected 3-manifold is a 3-sphere.

For a printed path `U–H–H′–U`, replace the middle edge with `H–U_print–H′` using its free triangle. Every old edge remembers the actual lift of its endpoint in `X`. If the first and last `U` lifts agree, their contribution cancels up to conjugacy. The two middle endpoint lifts then specify the sole traversal. These tests permit the closing curve and the printed triangle to use different true `U` vertices.

## A three-generator certificate

The compressed fixture contains both complete native face tables, the event offsets, the three actual closing slopes and the endpoint flags. Its six numerical positions, in the order of the marked jobs, are `0,1,2,5,4,3`. Run from the repository root in a Python environment with Regina.

```sh
python worklogs/verify_selected_quadrilateral_identifications.py
```

The ordinary table has 2,818 tetrahedra and is recognized as a sphere. Its compact comparison removes the distinguished ordinary point. The printed table has 2,824 tetrahedra, a single genus-three ideal link, and no other boundary. On the reduced compact complexes all 2,823 edges, 4,175 triangles and 1,848 tetrahedra correspond, including their corner maps. The 497 ordinary vertices give 494 printed vertices. The table lists the ordinary lifts in cyclic path order after replacing each printed edge.

| Selected gap | First and last `U` lifts | Two middle lifts |
| --- | --- | --- |
| 0 | 357, 357 | 362, 361 |
| 2 | 357, 357 | 360, 359 |
| 4 | 357, 357 | 358, 357 |

The three middle pairs are precisely the three nontrivial fibres of the vertex quotient. Three successive triangular caps reduce the distinguished link genus from three to zero, with every remaining slope checked on its actual edge germs. Regina independently recognizes the resulting sphere. Its six distinct numerical endpoints lie on one true edge in the specified cyclic order. The checker verifies all nine edges of the three vertex-disjoint paths through the printed edges on the final face table. The fixture establishes these incidences and this filling for one order. A superexponential count would require a sufficiently numerous family for which the geometric slopes and the surviving read satisfy the same conditions. [Native verifier](verify_selected_quadrilateral_identifications.py) · [Complete face tables and flags](fixtures/selected-quadrilateral-endpoint-identifications.json.gz)

## How much of the matching suffices

Take a rooted, oriented reading edge with two sets of marked sectors, each of size (g). Read the two sets in angular order. Suppose their opposite corners give (2g) distinct materials and the marked edges form vertex-disjoint paths pairing the two sets. Walking those paths recovers a permutation on (g) letters. Numbered colours on individual paths and an order on the paths themselves are unnecessary.

Let (P_g) be the number of distinct permutations realized in this way on sphere tables of at most (B_g) tetrahedra. Each tetrahedron has only a fixed number of local sectors and edges to mark. The choice of root and orientation costs (O(B_g)), and all subsets of local marks together cost at most (C^{B_g}) for an absolute constant (C). Thus, writing (S_n) for the number of unmarked spheres with exactly (n) tetrahedra,

[
 max_{1le nle B_g}log S_n
  ge log P_g-B_glog C-O(log(2+B_g)).
]

In particular, if (log P_g/B_g) is unbounded, the unmarked sphere growth has unbounded exponential bases along a subsequence. When (P_g=g!), a linear-size initial table and total attaching-curve length (o(glog g)) suffice, since the native cap adds six tetrahedra per traversed link edge. This criterion allows both the mean curve length and the number of tetrahedra per pair to tend to infinity. [Native cap construction](shortening-reference-paths-on-a-compressed-permutation-link.md)
