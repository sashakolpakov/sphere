# The planar orbit subgroups occupy simultaneous free factors

Let $H$ be torsion-free of index $N$ in $W=(C_2\times C_2)*(C_2\times C_2)$, with a bipartite fixed-generator action and planar three-colour residues as in the [sphere subgroup reduction](klein-four-free-product-sphere-reduction.md). The conclusion here already applies before imposing trivial manifold fundamental group. Write $X$ for the quotient Bass–Serre graph. It has one edge per native flag, with endpoints the 01 column and 23 row containing that flag. All vertices have degree four and all stabilizers are trivial. Hence $H=\pi_1(X)$ after a base choice.

Fix one omitted colour, for instance 0. Split each 01 column-vertex of $X$ into two degree-two vertices, one for each pair of flags interchanged by colour 1. Leave its four incident flag edges attached to the pieces specified by these pairs. Leave all 23 vertices unsplit. Call the resulting graph $Y$. The components of $Y$ are precisely the orbits of $K_0=\langle a_1,a_2,a_3\rangle$. In fact a walk through one split column changes flags by colour 1, and a walk through a row changes flags within its four-flag 23 orbit. These are exactly the available orbital moves. This identification preserves individual incident flag names and their colour-1 pairing.

Obtain a graph $Z$ from $Y$ by joining the two split pieces of every column with a new bridge. These new edges form a matching, so their simultaneous contraction is a homotopy equivalence $Z\to X$. If there are $c$ components of $Y$ and $k_{01}$ column-vertices, joining the components along a tree of bridges and keeping all other bridges as free letters gives

~~~
H ≅ (* over components C of π₁(C)) * F_(k01−c+1).
~~~

The based embeddings use the chosen connecting tree. Their conjugacy classes are intrinsic. A based component's actual map into $H$ follows the same named graph edges under the vertex identifications. Equivalently it is the image of the corresponding $K_0$ stabilizer of a flag conjugated to the global basepoint. This follows directly from the free action of $H$ on the Bass–Serre tree or from the same edge-path identification applied to a based orbital loop. The other omitted colours give the statement after exchanging the two shores and the two matchings on the split shore.

## Which particular elements are basis elements

Suppress the degree-two vertices in a component $C$. The result is the colour-1 planar row map with its four incident slots at each 23 vertex. Its cyclic order comes from the 23 row disk, and the two local transitions at a colour-1 edge follow its actual colour-2 and colour-3 neighbours with the bipartite orientation. Equivalently, fill all 23 quadrangles in the underlying 123 orbit and retain a regular neighbourhood of the remaining named edges. This compact surface has spine $C$ and one boundary component for each original 12 or 13 return. Capping all these boundaries is precisely the corresponding three-colour residue, a sphere. Thus the compact surface is a punctured sphere. For an orbit on $n_C$ flags it has $n_C/4+2$ boundary circles by Euler, in particular at least two.

From any one such punctured sphere, omit any one boundary circle. The remaining oriented boundaries, based via disjoint arcs from a common root with a shared initial segment if needed, give a free basis of $\pi_1(C)$. The arcs may be chosen by cutting a sphere with holes to a disk. Across all orbits of the fixed omitted colour these bases form part of a single basis of $H$. Consequently each mixed-colour return is primitive in $H$, and killing both mixed families of this one triple normally leaves a free group of rank $k_{01}-c+1$. This statement asserts a compatible choice of basing arcs; independent arbitrary conjugation of the individual basis elements need not preserve basis status.

The images of the other planar orbit subgroups after this quotient still determine the manifold group. Individual primitivity in $H$ need not survive it. The [abstract free-factor examples](free-factor-normal-generation-keeps-the-presentation-problem.md) verify this distinction even for conjugately disjoint factors. Their arbitrary presentations are not asserted to have these simultaneous native charts.

## Independent audit

Root checked the graph splitting and its actual subgroup embedding. Each new bridge has two distinct split endpoints, and these bridges form a matching, so their contraction identifies the prescribed vertex pairs without folding any old edge. Joining the c old components with c-1 bridges leaves exactly k01-c+1 extra free letters. A component on n_C flags has n_C/4 row vertices and n_C/2 edges after suppression, hence rank n_C/4+1; its planar thickening has precisely n_C/4+2 boundary circles. This checks both the boundary-basis count and its simultaneous extension to H. The argument supplies existence of compatible basing paths, not a bound on the lengths of arbitrary independently chosen conjugating paths.
