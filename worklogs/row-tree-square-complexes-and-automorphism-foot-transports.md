# Row-tree squares: exact topology and where automorphism choices occur

Let D be a tree on a nonempty row set R, and let Y be a nonempty common column set. Start with the graph K_(R,Y). For each row edge e=ij choose a loopless graph H_e on Y, permitting parallel physical edges. For each edge yz of H_e attach the square with boundary `i,y,j,z,i`. Denote the resulting two-complex by X.

## Exact topology, including overlapping forests

Write `c_e` for the component count of H_e and `b_e=|E(H_e)|-|Y|+c_e` for its cycle rank. There is a homotopy equivalence

```
X ~ (wedge of sum_e(c_e-1) circles)
       wedge (wedge of sum_e b_e two-spheres).       (1)
```

In particular X is contractible if and only if every physical H_e is a tree. If all H_e are forests, X actually collapses to a graph of rank `sum_e(c_e-1)`. If they are all trees, that graph is a tree and X is collapsible.

Here is a direct proof of (1). Root D at row o and fix y0 in Y. Contract the spanning tree consisting of all edges o--y and all edges i--y0 for i!=o. The remaining generators are x_(i,y), with x_(o,y)=x_(i,y0)=1. Orient each row edge from its child i to parent j. Its square has attaching word

```
x_(i,y) x_(j,y)^-1 x_(j,z) x_(i,z)^-1.
```

Make the free basis change `q_(e,y)=x_(i,y)x_(j,y)^-1`, with q_(e,y0)=1. This is triangular along D: recursively `x_(i,y)=q_(e,y)x_(j,y)`. The square words become `q_(e,y)q_(e,z)^-1`, and the presentation complex now splits as a wedge over the row edges.

For a single H_e choose a spanning forest. Its forest relations identify all q's within each component, and kill the component containing y0. Eliminate the nonroot variables by these relations. The remaining c_e-1 generators have no nontrivial attaching words; each of the b_e surplus relations is null. Forest substitutions and the corresponding two-cell slides give precisely the circles and two-spheres in (1). This is a homotopy equivalence; with surplus cells present it is not being called a free-face collapse.

For the stronger collapse assertion when H_e is a forest, take a leaf row i of D. In each nontrivial component of H_e peel a leaf y: the row edge i--y occurs in exactly one remaining square, so collapse that square across it. Continue until one row edge per component remains. These remaining edges meet no square. Repeat the procedure on the remaining row tree, ignoring the retained graph edges. All two-cells disappear, leaving a connected graph. Its Euler characteristic gives the stated rank. When each c_e=1, the surviving row vertex i and its final edge may also be collapsed at that step.

Thus decomposing a proposed column structure into overlapping forests does not supply extra contractible choices without changing the accounting. Missing connections contribute actual free generators; surplus or duplicate physical edges contribute actual H2 classes. If the physical union is still a tree, a decomposition only adds marks to the same square structure. Adding other cells to repair these defects is a separate construction.

## The actual links and sheet correspondences

At row i, the link has vertex set Y and is the union, with its edge colours retained, of the H_e for row edges e incident with i. At column y, the link is D with exactly `deg_(H_e)(y)` parallel copies of each edge e. A square indexed by `(e=ij,yz)` is the edge yz in each of the two row links and one parallel i--j edge in each of the two column links y,z. Along the original edge i--y its sheet occurrences are exactly the pairs `(e,z)` with e incident with i and yz in H_e. These are literal corner identifications, not merely an equality of degree lists.

The tree case therefore moves no arbitrary information into the collapse proof. A four-dimensional handle thickening can use that collapse to certify a ball and an S3 boundary, but the three-sphere vertex charts and their actual foot transports must still be supplied. If instead all links and edge fans form compatible orientable three-dimensional thickening charts, the existing [relative-collapse theorem](relative-collapse-entropy-for-three-dimensional-spines.md) already bounds the resulting charted collapsible spines exponentially. The present discussion does not extend that bound to arbitrary three-sphere charts in a four-dimensional thickening.

## A precise automorphism-transport reduction

Suppose the local row charts have been fixed in advance. At the two ends of row edge e they contain specified copies T_e^- and T_e^+ of one abstract column tree. Choose an isomorphism

```
phi_e : T_e^- -> T_e^+.
```

Since D is a tree, these identifications consistently define a global column set after fixing the names in one root row. There is no monodromy condition. Once the local row charts are fixed, the number of possible records is at most the product of `|Aut(T_e)|`; quotienting by chart symmetries can only reduce it.

These choices have a concrete location in the column charts. At a column y, the parallel e-bundle has one strand for every neighbour z of y in T_e^-. Its continuation at the other row must be the strand indexed by phi_e(z), incident at phi_e(y). Thus its actual foot correspondence is the neighbour bijection

```
N_(T_e^-)(y) -> N_(T_e^+)(phi_e(y)).          (2)
```

Knowing the image of one rooted column and the maps (2) recovers all of phi_e by propagation along the tree. Consequently there is no further invisible permutation beyond these parallel-bundle correspondences, but the correspondences themselves cannot be omitted. Large tree automorphisms become actual high-valence foot transports; they are not erased by the fact that each separate column-link graph is a tree with parallel edges.

For a rooted tree, let m_(v,tau) count children of v of each rooted subtree isomorphism type tau. Then

```
|Aut(T,root)| = product_v product_tau m_(v,tau)!.
```

This follows inductively by permuting isomorphic child subtrees and choosing their internal automorphisms. An unrooted tree is handled by its central vertex or central edge, with at most an additional factor two, or more crudely by choosing a root image in |Y| ways. In particular, for maximum degree at most a fixed Delta,

```
log |Aut(T)| <= log |Y| + |Y| log(Delta!).
```

Hence varying only these automorphisms on bounded-degree interfaces supplies at most `exp(O(|R||Y|))` records. An unbounded entropy per square via this mechanism must use unbounded branching, and its choices occur in (2). This is a restriction on this fixed-chart automorphism mechanism, not a lower bound on the geometric cost of every permutation tangle.

## Comparison with product-star routing

There is an exact instance showing the remaining registration. Take a row path with column interfaces alternating between a star at one distinguished column and a Hamilton path beginning at that column. Every row link is a fan (the union of that star and path), so each row has a linear planar chart. Across a star interface, an arbitrary permutation of its other columns changes the next Hamilton-path order. At the distinguished column, its parallel bundle has |Y|-1 strands, and (2) is exactly that permutation between the two fan orders. The other column feet have bounded valence. Thus the apparent factorial choice is an ordinary ordered permutation port in the central column chart. Treating the parallel edges as anonymous would lose the path order read by the opposite row.

This generalizes the location of the port in the [product-star construction](product-star-matching-spheres.md). A gain would require a genuinely cheaper *joint* realization of these bundle transports or a new readout that survives their compression. Local row-link planarity, the tree collapse, and a large automorphism group alone do not supply that realization. Varying the local row charts themselves is outside the fixed-chart automorphism estimate and must be included in the geometric budget.

## Independent words review

The topology and transport claims pass. The triangular change of free basis gives the displayed square word exactly, with no missing conjugations. Eliminating a spanning forest in each H_e leaves c_e-1 generators and b_e null-homotopic attaching maps, which gives the stated wedge of circles and two-spheres. In the literal forest collapse, graph edges retained at previously removed rows introduce no additional two-cell incidence, so they do not obstruct the next free row-edge collapse. The connected residual graph has the claimed rank.

The transport statement retains the actual neighbour-sheet bijections, not merely the parallel multiplicities. Starting with one column image, those bijections propagate the entire tree isomorphism. The bounded-degree estimate counts only the choices of these isomorphisms after the row charts are fixed. The star/path example correctly places the arbitrary permutation at the common centre's physical bundle; it does not make that registration free.
