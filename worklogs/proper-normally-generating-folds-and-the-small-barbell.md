# Surjective folds and a proper normally generating graph immersion

Use the two independent root gates and notation of the [paired-edge quotient](two-moving-root-gates-as-an-edge-fold-of-a-planar-graph.md). Assume \(D\) is connected, and both local ribbon maps \((\rho,p),(\rho,b)\) are planar. Complete ordinary graph folds certify some spheres. All these certificates together give at most \(\exp(O(m))\) unlabelled coloured diagrams on \(2m\) darts. A proper subgroup whose normal closure is full can behave differently. The three-edge example below is a sphere of that kind.

## Transferring the local gluings to an auxiliary face table

Use \(2m\) black and \(2m\) white tetrahedra with the four same-colour matchings from black to white
\[
                   g_0=1,\quad g_1=\rho,\quad g_2=p,\quad g_3=b .
\]
The 023 residue is the link sphere obtained from the planar bipartite graph \(D\), subdividing each face by its centre. Each dart gives black and white triangles on opposite sides of its edge. Indeed the two rotations on \(D\) are \(p\) and the reversal of \(b\), from the two opposite root hemispheres. The 012 and 013 residues are the closed surfaces of the ribbon maps \((\rho,p)\) and \((\rho,b)\), respectively. In particular all their components are spheres.

Remove open stars about the colour-0 vertices, truncating sufficiently close to those vertices. The resulting connected compact orientable 3-manifold retracts onto the 123 subcomplex by pushing off each removed corner in barycentric coordinates. This subcomplex is the mapping cone of \(D\to H\). Its triangles are the darts because \(g_0=1\). Its 23 edges are the \(\rho\)-pairs. Its 12 and 13 edges are the radial edges for the original white and black vertices, up to switching these two names. Its colour-2 and colour-3 vertices are the corresponding quotient vertices of \(H\), and there is one colour-1 cone vertex. These incidences identify the triangular attaching maps as well.

If the group of the cone is trivial, the truncated manifold has spherical boundary by the half-lives/half-dies theorem. Cap it by balls, using simple connectivity and the three-dimensional Poincaré theorem to obtain \(S^3\). Thus all links are spherical and the original auxiliary table is a 3-sphere.

Start with the cone on its 023 residue. This ball first supplies the table with all coloured gluings except those opposite colour 1. It is 2-LC: start with a tree over the dual graph of its triangulated sphere and add the remaining internal face pairings, which share the cone vertex. Now process the paired darts in a full Stallings fold order. For a pair \(i,j=\rho i\), glue black \(i\) to white \(j\) and black \(j\) to white \(i\). After earlier folds the ordinary colours 2 and 3 of these triangles are the previously identified endpoints in the two graph fibres. Both triangle gluings therefore share the actual endpoint that permits this fold. These are vertex-sharing boundary face pairings. The [rank-flag subdivision argument](acyclic-common-tree-sphere-charts-are-two-lc.md#finding-the-shared-vertex-in-the-native-cone) transfers the regular native face table to an honest 2-LC simplicial triangulation at constant size inflation, with a fixed palette recovering its flags. The theorem of [Benedetti and Pavelka](https://ems.press/journals/aihpd/articles/11516017) gives at most exponentially many resulting auxiliary tables.

Specifying the named colours and shores recovers \(p,b,\rho\) up to simultaneous relabelling. The extra physical circular order compatible with both noncrossing gates contributes only exponentially many possibilities per table. A numbering of the darts by this order conjugates \(p,b\) to two noncrossing permutations on a standard circle. There are at most \(\mathrm{Cat}(2m)^2\) such pairs. For each pair the numbering is fixed by the image of one dart since \(D\) is connected. This proves the asserted count.

The same conclusion holds whenever \(f_*\pi_1(D)=\pi_1(H)\). Fold until the residual map is an immersion. An immersion of connected graphs which induces a surjection on fundamental groups is injective. To see this, let a reduced path in the source join two vertices with the same image. The corresponding target loop is represented by an actual source loop at the first vertex. Its reduced lift is unique in an immersion, so the path already ends at its first vertex. Injectivity on vertices and local injectivity give injectivity on edges. Since the map is onto the target edges, the final immersion is an isomorphism.

## A sphere with a proper immersed image

On six darts take
\[
 \rho=(0\,3)(1\,5)(2\,4),\qquad
 p=(0\,1\,2)(3\,4\,5),\qquad b=(0\,1)(2\,3)(4\,5).
\]
Both gate ribbon maps are planar. In \(D\) two parallel edges numbered 0 and 1 make a left digon. Darts 2 and 3 form a connecting path to a right digon with edges 4 and 5. The target \(H\) has two vertices and three parallel edges \(a=(0,3), b_0=(1,5), c=(2,4)\). No pair of preimage edges shares an endpoint. Consequently \(D\to H\) is already an immersion, and is proper. The digons map to \(a b_0^{-1}\) and \(c b_0^{-1}\) up to separate path conjugacies. Their normal closure kills both free generators of \(\pi_1(H)\), giving a sphere. The same local relations, inside any larger group diagram, identify the two black potentials with one another and the three white potentials with one another after gauging one of each.

With \(x=a b_0^{-1}\), \(y=c b_0^{-1}\), the actual image based at the left black vertex is
\[
                    K=\langle x, (y x^{-1})\,y\,(y x^{-1})^{-1}\rangle
                       < F(x,y).
\]
The conjugating path is the two-edge connector \(c a^{-1}\). This formulation makes it possible to pull back the graph map along finite permutation actions, testing the new local maps and the fundamental group directly.

The [native check](verify_native_auxiliary_fold_spheres.py) tests every connected, locally planar, mod-two-trivial registration of two noncrossing gates and a bipartite pairing through three block pairs, treating the two gates as unordered. At size three, 4,192 combinations finish the fold sequence. Among the 18 that stop at a proper immersion, native recognition gives 14 spheres and four nonspheres. It also recognizes the displayed example directly.
