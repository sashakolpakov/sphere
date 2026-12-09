# Two independent planar permutations give uncoloured spheres at their native size

For every s≥1, there are at least Cat(s)²/(48s) unlabelled generalized S³ triangulations with exactly 2s tetrahedra. Here Cat(s) = binom(2s,s)/(s+1). No subdivision or decoration is charged. Fix the full cycle A=(1,…,s). Among four-coloured tables with matchings I,A,B,C, the sphere-producing ordered pairs B,C are exactly the Cat(s)² independently noncrossing pairs.

## The common disk

Contract the identity matching in the coloured graph. The native dual spine has an A-, B- and C-edge out of each sheet, and disks on six cyclic return types A,B,C,A⁻¹B,A⁻¹C,B⁻¹C. The three types A,B,A⁻¹B give the three-colour vertex link with the identity edges contracted. Contracting each edge of this disjoint matching in the surface preserves the surface type. The same holds for the types A,C,A⁻¹C. These two subcomplexes meet along the A-edges and their cap disks. Since A is one full cycle, their intersection is a single closed disk.

For a sphere table these vertex links must be spheres. Their Euler characteristics impose c(B)+c(A⁻¹B)=s+1 and c(C)+c(A⁻¹C)=s+1. Conversely these equalities make both surfaces simply connected. Their union is simply connected by van Kampen, and attaching the remaining B⁻¹C disks can only quotient its fundamental group. Duality now gives spherical vertex links for all remaining vertices, and Poincaré identifies the closed table as S³. [Truncated manifold criterion](sphere-tables-from-peripheral-quotients-of-four-corner-covers.md)

Each equality is the geodesic condition between the identity and the full cycle in transposition distance. Its solutions are the noncrossing partitions read as permutations in cyclic order. Thus B and C each have Cat(s) independent choices. The centralizer of the fixed A has order s, and an uncoloured table has at most 24 propagated colourings and two shores. This gives the claimed bound, whose logarithm is at least s log 16 − O(log(s+1)). In particular the random-triple success probability from the group criterion satisfies log pₛ ≥ −2 log(s!) + s log 16 − O(log(s+1)). [Biane's geodesic bijection](https://doi.org/10.1016/S0012-365X(96)00139-2)

A separate direct Regina 7.4 check built the four face matchings and ran sphere recognition on every ordered pair for s=1 through 5. The respective sphere counts were 1, 4, 25, 196, 1764, with zero disagreements with the two cycle tests. Deduplicating the positive outputs by their uncoloured isomorphism signatures gave 1, 2, 5, 17, 72 sphere types in this particular family.

## Where more entropy can enter

For a general A suppose both three-colour subsystems are planar in every component. Their common subcomplex is the disjoint union of c(A) disks. Form a bipartite graph J with one vertex for each component of either surface and one edge for every common disk. Transitivity of A,B,C makes J connected. Van Kampen along the disks and a spanning tree of J shows that the union has exactly the free fundamental group F of rank b₁(J).

For each cycle of B⁻¹C read its attaching loop in the union as a cyclic path in J. It alternates between surface types, switching at the disk containing the intermediate sheet. The native table triangulates the sphere exactly when these words normally generate F. Attaching these disks gives the whole dual spine. In particular a tree J suffices. With both subsystems connected and k=c(A), the remaining group has rank k−1. Relative identifications of the k disks can carry further permutation information, and the specific B⁻¹C elevations must kill that free group. This is the counting step beyond two independent noncrossing orders.

There is an exact integral screening matrix. Orient all J-edges from the C-side to the B-side and name the A-cycle disk of a sheet x by d(x). Read a mixed circuit by taking x to B⁻¹(x) and then to C(B⁻¹(x)); its sheet orbit O is conjugate to a B⁻¹C-cycle. Its literal word successively crosses d(x) positively and d(B⁻¹x) negatively. Its integral row at disk j is therefore

    |O ∩ d⁻¹(j)| − |B⁻¹(O) ∩ d⁻¹(j)|.

The total literal length over all mixed circuits is precisely 2s. The rows lie in the integral cycle lattice of J and sum to zero. Spherehood requires that they span the whole cycle lattice as an integral lattice, so at least b₁(J)+1 mixed cycles are necessary. Normal generation remains the exact test. For an expanding family, linear residual rank and total length 2s require a linear number of relators with bounded average length.

## The expander version

In the sphere case the residual rank r=b₁(J) is also the genus of the standard regular embedding with cyclic colour order I,B,A,C. Before contracting the identity matching, remove the open two-colour I,A disks on each marginal surface and glue their boundary circles in pairs. The original dual graph embeds in the result, whose faces have types I,B; B,A; A,C; C,I. The planar components and their common disks give Euler characteristic 2|V(J)|−2|E(J)|=2−2r. This is the usual jacket surface of a coloured triangulation. [Regular embeddings in crystallization theory](https://link.springer.com/article/10.1007/s13163-022-00438-x) · [Earlier linear-genus sphere sector](../reduced-tensor-schemes-sphere-count.md)

If the dual graph has edge expansion at least h, the bounded-genus separator theorem, with degree four, gives r+1 ≥ c h² s for an absolute c>0. Indeed a balanced separator of O(√((r+1)s)) vertices bounds a cut with a linear-size shore, unless the separator already has linear size. The earlier [expanding enrichment](expanding-sphere-enrichment.md) preserves all sphere inputs at linear cost; fixed derived subdivision replaces each vertex of the dual graph by a bounded connected cluster with all old adjacencies retained and therefore preserves a uniform expansion constant. Thus the expander form of the subgroup programme must normally generate a free group of linear rank from the mixed returns, for every choice of the common colour pair. The one-cycle calculation has r=0. [Gilbert–Hutchinson–Tarjan separator theorem](https://doi.org/10.1016/0196-6774(84)90019-1)
