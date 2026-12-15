# Regular refinements of a two-tree sphere

Fix a named sphere parent on \(d\) sites with two tree shores. Count refinements over this *particular parent*, up to isomorphisms over it. Suppose the action of the parent stabilizer on its \(b\ge2\) fibre sites is regular. This condition refers to the full fibre action, including the free transport. It is stronger than transitivity or regularity of a single return.

**The count of regular two-tree sphere refinements is independent of \(b\).** It is exactly the number of unknotted simple circles in the parent's primal 1-skeleton using exactly one of the edges corresponding to \(02\) or \(13\) circuits. Geometrically those are the edges joining colours \(1,3\) or \(0,2\). An embedded two-edge circle formed by parallel edges counts as a circle.

Indeed, a star \(v\) of the parent black tree lifts to \(c(s_v)\) stars, where \(s_v\) is its first-return permutation on the \(b\) fibre sites. There are \(d+1\) parent stars and \(db+1\) child stars. Therefore
\[
                         \sum_v (b-c(s_v))=b-1.
\]
In a regular group every nonidentity element of order \(j\) contributes \(b-b/j\ge b/2\). Exactly one star acts nontrivially, and its element has order \(b\). The entire fibre group is cyclic. The relative cover of the dual graph is regular and its deck group acts on the whole coloured triangulation because the canonical face gluings are equivariant.

If the source is \(S^3\), a generator of its cyclic deck group fixes the lifted edge of this one star pointwise. This is a tame, orientation-preserving finite action. The finite-action theorem on \(S^3\) gives the usual rotation model: in the orthogonal representation a generator fixing a circle is identity on its two-plane and a rotation of exact order \(b\) in the perpendicular two-plane. Equivalently one can use the PL Smith theorem and its cyclic branched-cover formulation. The fixed circle descends to an unknot in the parent; all branching is on that circle and is full. The action is free over tetrahedron and face interiors, so the branch circle consists of primal edges. [Finite-action geometrization](https://arxiv.org/abs/0801.0803) · [Cyclic rotations and their quotient branch knots](https://www.ams.org/tran/1993-339-02/S0002-9947-1993-1154545-0/S0002-9947-1993-1154545-0.pdf)

Conversely the cyclic branched cover of degree \(b\) about such an unknot has source \(S^3\). There is precisely one unbased regular cover over this parent for that branch set, since the exterior has group \(\mathbb Z\) and any choice of meridian generator differs by an automorphism of the cyclic group. Its induced triangulation has both shore maps connected: in each connected base map, a first return at the branched star acts transitively on a fibre. The star count gives one more vertex than edge on both shores, hence both are trees. This proves the bijection. In particular, simply making a regular fibre larger over a fixed parent gives no additional choices of branch circle.

## A closed formula on suspension parents

Take any plane tree \(B\) with \(d\) edges, bipartition \(X,Y\), and rotations \(R,V^{-1}\). Use the parent table \((R,V,1,1)\). It triangulates a suspension sphere: the duplicate colour rows give its two poles after subdividing their connecting primal edge, and the common surface is spherical by the planar tree Euler identity. Its original 1-skeleton is the graph join of \(B\) with a two-vertex edge. The \(d\) equatorial edges are the \(23\) circuits, the two poles are the vertices of colours 2 and 3, and the full \(01\) return gives the unique pole-to-pole edge. Each pole joins every equatorial vertex exactly once. [Suspension from equal matchings](positive-cycle-presentations-on-tree-shore-maps.md)

All embedded simple cycles in this particular 1-skeleton are unknotted. A simple circle can visit each pole at most once. In the suspension model it has at most one excursion into the upper ball, along two cone segments, and at most one into the lower ball. Each is boundary-parallel, also when one segment ends at the equatorial subdivision point of the pole edge. If both occur, assign the intervening equatorial intervals to one side after a small push. The extended arc there is still boundary-parallel: choose an arc on the equator connecting the original excursion endpoints and missing the interiors of the two disjoint equatorial intervals, then cone it to the pole. Thus the knot has a one-bridge presentation and is an unknot. The cases with at most one excursion bound a disk directly.

Call the poles \(U,W\), naming them so the distinguished edge types are \(U\)-to-\(X\) and \(W\)-to-\(Y\). The exact number for this parent in **every regular degree** is
\[
 (d+1)^2+
 \sum_{x\in X,\,y\in Y}
 \sum_{D\ \mathrm{component\ of}\ B\setminus[x,y]}
       (|X\cap D|^2+|Y\cap D|^2),
\]
where \([x,y]\) includes both endpoints. Circles through just one pole give \(2|X||Y|\). Circles using the pole-to-pole edge give \(|X|^2+|Y|^2\) by choosing ordered equatorial endpoints of the same colour, including a repeated endpoint. Every remaining circle consists of two disjoint equatorial tree paths joined to both poles. One path uses no distinguished edge at its two attachments and must go from a \(Y\)-vertex at \(U\) to an \(X\)-vertex at \(W\). The other uses exactly one distinguished attachment, hence has ordered same-colour endpoints in one component of the complement. These choices are unique and give the sum.

If the distinguished edge is specified as \(Ux\), the count simplifies to
\[
 d+1+\sum_{a\in X}\sum_{D\ \mathrm{component\ of}\ B\setminus[x,a]}
             |X\cap D|\,|Y\cap D|.
\]
In particular, for a \(d\)-edge path with \(x\) an endpoint, the exact count is
\[
           d+1+\sum_{j=0}^{\lfloor d/2\rfloor}
                    \left\lfloor\frac{(d-2j)^2}{4}\right\rfloor .
\]
This gives \(2,4,6,10,14,21,28,39,50,66\) at path lengths 1 through 10. For binary fibres all transitive relative actions are regular, so the formula counts the entire specified binary family. For a star with central vertex in \(Y\) and \(x\) a leaf it gives \(2d\). For the [single-ramified star lift](sphere-lifts-of-a-star-with-one-ramified-return.md) over any spherical star parent with equal rows 0 and 2, the two poles instead have colours 0 and 2. The prescribed red return then marks one equatorial edge \(ab\). A permitted circle returns from \(b\) to \(a\) through either one pole, or through both with a choice of their order and one of the other \(d-1\) equatorial vertices. This again gives \(2d\).

## Independent small checks

The [verifier](verify_regular_fibres_over_tree_spheres.py) enumerates cyclic voltages on the named dual graph, sets a spanning tree to voltage zero and normalizes the unique active \(02\) or \(13\) return to one. It reads the branch edges directly from the six circuits and constructs a native Regina triangulation for every simple fully ramified circle that remains. For every named two-tree sphere parent through \(d=4\), the **sets of successful branch circles** agreed in fibre degrees 2, 3 and 4. Counts over all parents were respectively 4, 44, 220 and 2076 at \(d=1,2,3,4\). At \(d=4\), the 52 parent classes had 37, 41 or 43 regular children over the marked parent, with multiplicities 20, 20 and 12. All tested simple candidate circles happened to be unknotted at those sizes. The suspension proof supplies that conclusion at every size for its specified parents.
