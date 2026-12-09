# Native interface genus in the primitive sphere class

The new target is a contracted, properly four-coloured bipartite sphere graph in which every four-edge cut isolates a chamber. Apart from the two-chamber exception it is simple. The repo's protected contraction construction supplies expanding contracted graphs at linear cost, but it does **not** supply this stronger target. There is an explicit persistent four-edge cut in each of its replacement cores, described below.

Here is a structural restriction on any replacement that is already native in a contracted chart. It distinguishes embedded manifold interfaces from graph cuts whose facet unions are pinched.

## Exact cut size of an embedded chamber region

Let K be the coloured pseudotriangulation of S3 associated to a contracted gem. It has precisely four true vertices, one of each colour, and every tetrahedron contains all four. Suppose a nonempty proper union N of closed tetrahedra is an embedded compact codimension-zero PL submanifold of S3. Count facets and edges by physical occurrence, as usual in a generalized triangulation.

All four true vertices belong to both N and the closure of its complement, since each side contains a tetrahedron. They therefore lie on the embedded boundary. None is an interior vertex of N. Conversely there are no other vertices available. Thus the boundary has exactly four vertices.

The boundary is connected. Every nonempty component contains a triangular facet and hence at least three distinct true vertices, because the three corner colours of a facet are distinct. Two disjoint boundary components would require at least six true vertices. This argument does not require the induced boundary triangulation to be simplicial.

Write g for its orientable genus and F for its number of triangular facets. The ordinary incidence and Euler equations give

    3F = 2E,
    4 - E + F = 2 - 2g,
    F = 4 + 4g.                                      (1)

Both complementary regions are connected: each is a manifold with this one boundary component. Alexander duality gives H2(N;Q)=0. Alternatively this follows from the Mayer–Vietoris sequence for the two sides in S3. Since chi(N)=chi(boundary N)/2=1-g, one obtains

    b1(N;Q) = g,
    |delta_G(N)| = 4 + 4 b1(N;Q).                     (2)

The cut counts exactly the exposed facet occurrences. In particular, a six-edge cut in a contracted gem cannot have an embedded codimension-zero chamber region as one of its shores. The first possible positive-genus embedded interface has eight facets, genus one, and first Betti number one.

If N is simply connected, its boundary has genus zero. In the primitive target its four-edge cut therefore has a single-chamber side. The own side N can instead be the large complement of that chamber; this exception must not be omitted. Consequently a nontrivial ball replacement with a nontrivial exterior cannot itself be a primitive output. This covers literal per-tetrahedron ball encoders and intrinsic facet tags whenever their output is already contracted and their interfaces remain native facets. It does not cover a later global contraction that crosses those interfaces, or a region with a pinched boundary.

Words independently audited the four-vertex, connected-boundary and physical-incidence arguments. Four boundary triangles need not have the tetrahedral face table in a generalized triangulation; none of the claims above assumes that.

## Binary four-cut caps preserve contractedness

Once a sphere gem is contracted, the two binary cap operations in [the cyclic-four-cut reduction](cyclic-four-edge-cuts-and-the-sphere-registration-clock.md) preserve contractedness. Thus its subsequent reduction can use only the two binary types, without further one-dipole cancellations.

Use this elementary balance fact: in a bipartite graph with one incident edge of each of three colours at every vertex, the outgoing black-minus-white incidence is the same in each colour. There is no one-edge cut, and every two-edge cut has one colour. Apply it to each connected three-colour residue of the original contracted gem. Every component of its restriction to a cut shore has at least one outgoing edge, since the full residue is connected and the other shore is nonempty.

For a tetrahedral seam, omitting any colour leaves three crossing edges. If the restricted residue had more than one component, one would have a one-edge boundary. This is impossible. Its restriction is connected, and the new cap chamber attaches to it.

For a two-colour c,d seam, omitting c or d leaves two crossings, so the same argument applies. When an omitted colour is complementary to c,d, there are four crossings. The two inherited c,d paths inside the shore each connect one c port to one d port, by the exact interval regrouping in the disk-sum theorem. A residue component containing either path therefore has both cut colours on its boundary. It cannot have boundary size one or two, and a size-three boundary using only c,d is also excluded by colour balance. It must contain all four crossings. The restriction is connected, and directly pairing the cap edges does not disconnect it.

A contracted gem has neither a monochromatic two-edge cut nor a monochromatic four-edge cut: deleting that colour would already disconnect its three-colour residue. Hence these cases cannot interrupt the binary induction. This is a closure theorem, not a multiplicity or lower-bound claim.

## A permanent obstruction in the existing protected template

The [protected contraction construction](protected-contraction-to-expanding-bounded-crystallizations.md) starts with the twenty-chamber seed in [the signed common-tree note](native-homology-as-a-signed-common-tree-count.md). Its matchings are 1, tau, sigma, sigma rho, where

    tau   = (0 6)(1 8)(2 4)(3 7)(5 9),
    sigma = (2 3)(4 5)(6 7 8 9),
    gamma = sigma rho = (0 3 9 8 2)(1 5 7 6 4).

The removed chamber is black2; the four ports are white2, white4, white3, white0. In every retained core, black1 and white1 are joined by both colours 0 and 2. Their remaining neighbours are

    black1 --colour1-- white8,
    black1 --colour3-- white5,
    white1 --colour1-- black8,
    white1 --colour3-- black4.

All six listed vertices are permanent core vertices, not ports. A selected one-dipole cancellation only removes ports and reconnects their incident core halfedges. It never touches any edge in these two chamber stars. Thus the parallel pair and its four-edge boundary survive every processing order and every original input. The output has at least fifteen chambers per original cluster, so this is a nontrivial four-edge cut. In particular those outputs are not simple and are not in the new primitive stock, even though they are contracted and uniformly expanding.

Positive two-family normalization does not fix this by itself: its final proper two-dipole has a parallel pair with a four-edge boundary. More generally a construction ending with a positive one-dipole is uncontracted, while one ending with a positive two- or three-dipole has respectively a four- or two-edge cut. To land in the primitive class, any such history needs a later operation that consumes or changes the last inserted support. This statement concerns these positive moves, not arbitrary crystallization moves.

## Consequence for a positive construction

There is no logarithmic cost in the interface obstruction: the familiar ball substitutions fail the target before size accounting. A construction that stays native and primitive must use globally interacting supports, pinched interfaces with their actual corner identifications, or embedded positive-genus blocks. For the latter, (1) gives an exact port price: genus g costs 4g+4 boundary facets, and the block carries exactly g independent homology classes which must be killed through the other side.

This leaves genuine Heegaard basis changes and branched constructions open, but their primitive output and inverse must be proved. Neither an expanding source, a linear crystallization algorithm, nor a finite-colour ball decoder supplies that conclusion alone. The existing linear-cost constructions located in this audit do not yet furnish a new all-size lower family directly in the primitive stock.
