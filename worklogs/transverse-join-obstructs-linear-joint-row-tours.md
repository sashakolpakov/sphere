# Sphere charts with large joint row distances

There are bounded-row, bounded-column crystallizations of the three-sphere with $2s$ tetrahedra, a chosen opposite colour pair, and joint row minimum-spanning-tree length $\Omega(s^{5/4})$. Thus a uniform linear bound for the [joint metric](common-row-metric-and-parity-packets.md) in a given chart fails even for these spheres. The construction concerns registration lengths. It supplies no lower bound on the number of sphere triangulations.

## The original coloured join

Take the join of two simplicial even polygonal circles of length $2m$, with $m\ge3$. Its realization is the three-sphere. Its $4m^2$ tetrahedra are pairs of polygon edges, so the coloured dual graph is the product of two even cycles. In the first factor give the primal vertices colours 0 and 2 alternately. In the second give them colours 1 and 3. Crossing a face of colour 0 or 2 changes only the first edge coordinate. Crossing a face of colour 1 or 3 changes only the second.

The colour-2 matching of the first dual polygon pairs its $2m$ nodes into $m$ adjacent pairs; the complementary colour-0 edges run between successive such pairs. Define $x$ to be the cyclic index of a pair. Define $y$ in the second factor using the colour-3 matching. Every 23 row is precisely the four flags of one square $(x,y)$ in an $m$ by $m$ toroidal grid. After contraction of these row disks the colour-0 steps go between neighbouring squares at fixed $y$, and colour-1 steps between neighbouring squares at fixed $x$. Initially the corresponding charts have several components. The 01 returns are also four-flag squares, with the coordinate pairings shifted by one polygon edge.

## Contracted charts keep almost all the old squares

Crystallize the coloured triangulation by cancelling proper one-dipoles. If the graph omitting a colour $i$ has several components, connectedness of the whole graph supplies an $i$ edge between two of them. It is a proper one-dipole since the complementary vertex links are spheres. Its contraction preserves the represented manifold and reduces the number of primal vertices of colour $i$ by one, preserving the other three counts. Starting with $4m$ primal vertices, exactly $4m-4$ moves suffice. Each move removes two old flags and changes matching edges only at a bounded number of surviving old flags. Hence the set of original flags ever removed or incident to a changed edge has size $O(m)$, independently of all choices. Mark each original $(x,y)$ square containing such a flag.

Every unmarked square retains its entire original 23 row and neighbours on all four colours at each flag. The union of the other current 23 rows has $O(m)$ flags, since all their old flags came from marked squares. The same statement holds for the shifted original 01 squares, after marking those containing any touched flag. Consequently the [bounded-row splitting](bounded-row-crystallization-normalization.md) and its colour transpose can make both families have only two- or four-flag cycles with $O(m)$ additional proper insertions. An opposite-family insertion adds one two-flag cycle and preserves all old edges of that family. Each normalization move touches $O(1)$ old flags, so enlarging the marked set to include its affected old endpoints still gives $O(m)$ marked grid squares. New flags arise only at the normalization sites. All old squares outside this enlarged set remain intact 23 rows. The final number of flags is $4m^2+O(m)$.

## Joint distance from an untouched interior

At most $Cm$ grid squares are marked, for an absolute constant $C$. A toroidal grid ball of radius $R$ has at most $(2R+1)^2$ squares. Take $R=\lfloor\delta\sqrt m\rfloor$ for an absolute $\delta>0$ small enough that at least half the squares have distance greater than $R$ from all marks for large $m$. Call these squares deep.

From a deep row, any walk of fewer than $R$ colour-0 chart edges stays in old unmarked squares, moving horizontally at fixed $y$. Indeed the current intact four-flag row admits exactly its old steps, each changing $x$ by at most one, until the first marked square is reached. The same argument for colour 1 keeps $x$ fixed and moves only vertically. There is therefore just one row reachable from that deep row by walks shorter than $R$ in both charts, namely the starting row. In particular its joint metric distance to any other row is at least $R$.

Each of $\Omega(m^2)$ deep rows needs at least one incident edge in any spanning tree. Counting each edge at its two endpoints gives total length at least $\Omega(m^2R)=\Omega(m^{5/2})$. The size comparison above proves the assertion in $s$. Likewise the two-terminal parity-packet tree estimate cannot give a linear cost for these charts, since it majorizes this metric.

The construction allows arbitrary one-dipole choices. Its conclusion fixes the displayed opposite pair. Changing the pair, undoing the polygonal product by a different recoding, or using a shared description of its grid coordinates entails a different registration problem.

## A small registration set in those very charts

These same examples admit the [native odd-run decoder](odd-run-row-bootstrap-certificate.md) with $O(m)$ seed rows. This includes the final charts after both normalization passes. Each original shifted 01 square is associated to a unique grid corner $(x,y)$. Choose the two cyclic origins so its four original flags belong to the rows at

~~~
(x-1,y-1), (x-1,y), (x,y-1), (x,y).
~~~

Indeed each colour-0 edge joins consecutive colour-2 pairs of the first factor, and each colour-1 edge joins consecutive colour-3 pairs of the second factor. The 01 square is their Cartesian product.

Seed every current row which fails to be an intact original 23 square, every intact row at $x=0$ or $y=0$, and the intact target row $(x,y)$ of each shifted 01 square containing an ever-touched old flag. There are $O(m)$ seed rows in total. For the first claim, all flags outside intact rows lie among the $O(m)$ old flags in touched squares and the $O(m)$ new flags. Every current row has at least two flags. For the last claim each touched old flag belongs to one original 01 square.

Using integer indices $1,\ldots,m-1$, sweep the remaining grid rows in lexicographic $(x,y)$ order. An unseeded intact target's shifted 01 square has its four original flags and all original matching edges intact. At each of its other three flag slots the current 23 row is known. If that row is an intact original square, its index is earlier in the sweep or on the seeded axes. Otherwise it is an exceptional current row and was seeded. The fourth row, the intact target, differs from all three. Thus its single surviving occurrence is bordered by the odd run of three known slots. The ordinary physical registration step identifies the target row in the two charts. This proof only needs the grid indices at encoding time; the previously proved decoder reconstructs from its finite marks, $O(m)$ seed pairings and per-row alignments.

Consequently this entire class of arbitrary dipole choices has an $\exp(O(s)+O(m\log m))=\exp(O(s))$ chart code despite the superlinear mandatory joint-walk length in those very same charts.

Root independently checked the sweep. A target with a damaged associated 01 square is seeded; an undamaged square can still meet an exceptional 23 row, but that row is seeded as well. These two kinds of exceptions are both necessary. Every other preceding corner is already registered in lexicographic order. The physical three-slot odd run therefore applies without assuming that the decoder knows any grid coordinates.

## Independent audit

Root checked the sparse-defect argument and the metric lower bound. One-dipole cancellation changes edges only at its removed vertices and their bounded set of neighbours, even when those neighbours are far apart in the old grid. Marking these old occurrences at every step therefore controls all possible shortcuts without assuming their spatial locality. An unmarked original four-cycle cannot merge with another row through an indirect identification: all of its own 23 edges remain the same closed component. The two normalization passes use only the O(m) exceptional slots and their inserted twins, so they do not spread changes into an unbounded number of original squares. Finally a walk from a deep row must reach a marked square before it can use any shortcut. The grid-ball union bound, the transverse-coordinate intersection, and the factor of two when charging tree edges to deep endpoints give the stated exponent. This verifies a family of spheres with a large certificate cost, not a large number of distinct spheres.
