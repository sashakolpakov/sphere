# The full sphere count with one fixed knot exterior

Fix any nontrivial PL knot \(K\subset S^3\), with mirror images allowed when orientation is forgotten. Let \(h_K(m)\) count unlabelled one-vertex generalized triangulations of the pair \((S^3,K)\), with \(m\) tetrahedra and one distinguished edge equal to \(K\). These are usually called **H-triangulations** of the pair. Let \(s_n\) count simplicial sphere triangulations and \(S_m\) count all generalized sphere triangulations.

**Theorem.** There are constants \(C_K,t_K\) such that
\[
 s_n\ \le\ \sum_{m\le 2n+t_K} C_K^m h_K(m),
 \qquad h_K(m)\le(m+1)S_m.
\]
Consequently an exponential bound for these H-triangulations of this one fixed pair is equivalent to the full exponential sphere bound. The same equivalence holds for their native partial map records with the distinguished edge return omitted. Every such partial manifold is the same knot exterior \(E_K\), with the same meridian slope, and every such partial group is \(\pi_1(E_K)\). The proof controls the inverse multiplicity; it is not an inference from a mere existence of triangulations.

## A relative ball containing the input

Choose once a one-vertex sphere triangulation \(T_K\) with distinguished edge \(K\), and write \(t_K\) for its size. Ibarra–Mathews–Purcell–Spreer construct one for every knot in Theorem 3.8 and identify the standard H-triangulation terminology in their introduction. [Construction and terminology](https://users.monash.edu/~jpurcell/papers/KnottedEdge.pdf#page=1)

Given a simplicial sphere \(T\) with \(n\) tetrahedra, delete the open interior of one tetrahedron. The resulting PL ball \(B\) has the four boundary triangles of a tetrahedron. Convert it to a generalized ball \(B'\) with the same boundary and no interior vertices by the relative arch construction: choose a forest rooted at the four boundary vertices and merge its edges, using distinct internal supporting faces. There is one added tetrahedron per interior vertex, so \(|B'|\le2n\). The four boundary roots remain separate. The [relative-ball proof](quadratic-spine-cylinder-obstruction.md#the-full-sphere-count-in-the-quadratic-sector) verifies that the outside cone remains embedded throughout, that the resulting patch is a ball, and that marked arch tetrahedra recover the input independently.

Replace one abstract tetrahedron of \(T_K\) by \(B'\), then restore that tetrahedron's four exterior face maps. A boundary homeomorphism of PL balls extends to their interiors, so this is a homeomorphism relative to the entire original tetrahedron boundary. The replacement therefore preserves the ambient sphere and every old edge as an embedded knot, including \(K\). This also works if the original tetrahedron has globally identified boundary vertices or faces: perform the replacement before restoring those face identifications. No tetrahedron disjoint from all occurrences of \(K\) is required.

All four boundary vertices of the inserted ball become the original sole vertex and there are no interior vertices. Thus the output is an H-triangulation of \((S^3,K)\), with at most \(2n+t_K\) tetrahedra. Identifying its exterior with the original \(E_K\) through this homeomorphism preserves the meridian slope.

## Recovering the input and counting records

In an unlabelled output mark the inserted tetrahedra, the four patch boundary-face occurrences and their tetrahedral boundary labels, and the arch tetrahedra and their folds. There are at most \(C_K^m\) such marks: a fixed alphabet on tetrahedra and face occurrences suffices, and the constant number of additional face and orientation choices contributes only a polynomial factor. Opening the four patch sides separates its four boundary vertices even when they are globally identified. Removing the marked arches restores \(B\); capping its boundary by the deleted tetrahedron recovers \(T\). No arbitrary matching or move history is part of this inverse. This proves the first inequality. A one-vertex closed three-manifold triangulation with \(m\) tetrahedra has \(m+1\) edges, proving the second. The [simplicial/generalized comparison](sphere-reduction.md) completes the equivalence with unrestricted sphere counting.

Now cut any output along a dual spanning tree and take its rooted oriented native planar chart. Omit the distinguished edge return and keep all other physical dart transitions. The remaining handlebody and two-handles form precisely \(E_K\); there are no extra vertex balls, since there is one vertex and it lies on \(K\).

The knot group has no infinite-cyclic free factor. Indeed a nontrivial knot exterior is irreducible with incompressible boundary and has noncyclic freely indecomposable group. Every untouched spot pair would supply such a free factor, since its generator occurs in no retained relator. Thus every spot is touched, and its one retained transition determines its entire mate and reversing phase. The partial record recovers the complete pairing uniquely, including the omitted return. [Physical reconstruction proof](omitted-returns-on-a-fixed-map.md#omitting-knotted-loops-or-crossing-a-vertex-cut)

Let \(R_K(m+1)\) count these rooted oriented native partial records over all stacked supports, without marking a homeomorphism to \(E_K\). Uniqueness and the native tree/root multiplicity give
\[
 h_K(m)\le R_K(m+1)
 \le 24m\binom{2m}{m-1}h_K(m).
\]
There are exponentially many rooted planar supports at each size. Hence the maximum number of these records over a single fixed support has an exponential bound if and only if all sphere triangulations do. This applies already to the trefoil, or to any one chosen hyperbolic knot.

## Consequence for the current counting programme

On this class the partial group, its Grushko decomposition, peripheral subgroup, knot exterior and meridian slope are all fixed. Its cyclic free rank is zero, and a specified physical record has exactly one completion. Nevertheless the number of possible records still carries the full sphere-growth problem at linear size. Any upper count using these fixed topological data must also count the triangulated records realizing them. In particular the uniqueness theorem alone does not make that count polynomial or exponential.

This is a reduction of the remaining enumeration problem, not a lower bound faster than exponential and not a proof that the desired upper bound fails. It strengthens the earlier explicit \(3^m\) ambiguity example by transferring arbitrary sphere inputs with controlled recovery. The fixed seed and the relative arch construction are the stated inputs; no historical-priority claim is made for the general operation of inserting triangulated balls into a fixed manifold.
