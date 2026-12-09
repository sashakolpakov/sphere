# Native checks of the sheet-toggling dual-cell double

The standalone verifier
[verify_flag_dual_branched_core.py](verify_flag_dual_branched_core.py)
builds the doubled dual cells and an actual Regina triangulation for
two flag simplicial three-spheres. All checks pass with Regina 7.4.
The complete machine-readable output is
[verify_flag_dual_branched_core.results.json](verify_flag_dual_branched_core.results.json).

Run from the repository root:

    python3 worklogs/verify_flag_dual_branched_core.py \
        --output worklogs/verify_flag_dual_branched_core.results.json

The default Regina runtime is /tmp/tetra-regina-runtime, loaded through
regina.engine when it is a namespace package. --no-regina runs only the
independent combinatorial checks.

## The exact face table being checked

For each primal full flag v < e < tau < sigma and each sheet s, make
one tetrahedron whose vertices have ranks 0,1,2,3 respectively. They
are the dual-block centre, dual-face centre, dual-edge midpoint and
ideal dual vertex. Across the face opposite rank:

* 0: replace v by the other endpoint of e and toggle s;
* 1: replace e by the other edge of tau containing v;
* 2: replace tau by the other face of sigma containing e;
* 3: replace sigma by the other primal tetrahedron containing tau.

Only the first operation changes the sheet. All affine face maps
preserve the three retained ranks. This is the cone on the flag
triangulation of every dual-polyhedron boundary. It uses exactly 48N
tetrahedra for an N-tetrahedron input. There are finite cone vertices
as well as the intended ideal cusp vertices; these are not being
misreported as tetrahedra with four ideal corners.

## Results

| Input | Primal (V,E,F,N) | Dual blocks | Dual edges | Native tetrahedra | Torus cusps | Finite spherical links |
| --- | --- | --- | --- | --- | --- | --- |
| Boundary of the four-dimensional cross-polytope | (8,24,32,16) | 16 | 32 | 768 | 16 | 96 |
| Barycentric subdivision of boundary of the four-simplex | (30,150,240,120) | 60 | 240 | 5760 | 120 | 600 |

Both native triangulations are valid, connected and orientable, with
no unpaired triangle faces. Their ideal boundary components are exactly
the listed torus cusps. Their manifold Euler characteristic is zero.
Every finite vertex has a closed orientable sphere link; every ideal
vertex has a connected orientable torus link, checked using Regina's
actual built link triangulation.

Every dual edge has six distinct incident blocks. In the flag mesh,
each of its two half-edges has degree twelve, with two tetrahedra from
each of those six blocks; this is checked on the actual Regina edge
embeddings, not only inferred from the sheet formula. Thus the proposed
interior block angles sum to 6(pi/3)=2pi.

The input flag property is checked by enumerating maximal cliques.
All vertex-link three-cycles are enumerated independently: there are
64 in the first input and 480 in the second, and every one is a link
face. The dual polygons are actual cycles; their sizes are four in the
first model and four or six in the second.

## Equivariant cusp and fixed-set checks

At each original tetrahedron sigma, glue the eight raw ideal-link
triangles indexed by (v,s), with v in sigma. The side toward w joins
to (w,1-s), matching the two remaining primal labels. A corner/edge
union-find calculation gives one orientable surface with

    (vertices, edges, triangles) = (4,12,8), Euler characteristic 0.

Each of its four vertices has degree six. The sheet involution preserves
orientation, fixes these four vertices, and fixes no edge or triangle.
Its quotient is the connected tetrahedral sphere with (4,6,4) cells
and degree-three vertices: precisely the four-branch-point pillowcase.
The native cusp links have 48 triangles each, the corresponding flag
subdivision, and there is exactly one native ideal vertex per original
tetrahedron.

The global sheet swap is checked to commute with every native face
pairing and to preserve propagated orientation. Its fixed edges are
exactly the 2F subdivided dual-edge halves. Its fixed vertices in the
ideal compactification are the F dual-edge midpoints and N ideal
vertices; it fixes no triangle. Thus the fixed-set count agrees with
the intended dual graph, with the ideal endpoints removed in the
cusped manifold.

## Negative controls and scope

Stellar-subdividing one cross-polytope tetrahedron creates four explicit
nonfacial vertex-link three-cycles; the input check rejects it. Omitting
all sheet toggles gives two connected components and two spherical
links per original tetrahedron, with no ideal torus vertices. Regina
independently confirms this untoggled control.

These computations verify the actual finite cell gluings, the stated
angle-incidence conditions and the cusp/deck topology on the two
models. They do not solve hyperbolic shape equations or substitute
for the general angled-polyhedron hyperbolization argument.
