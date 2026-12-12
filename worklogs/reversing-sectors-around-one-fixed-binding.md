# Reversing arbitrarily many sectors around one fixed binding

Two disjoint cycles give an ordered list of subsets of a common address space in a triangulated three-sphere. A single ordinary tetrahedron flag reads the whole list. Every interval reversal of the list is a simplicial sphere cut and reglue using the same tetrahedra, and subsequent reversals may overlap all previous ones. Each marked address costs one tetrahedron above the sector's minimum size. Additional planar triangulations on the skipped runs come at the same cost.

## Reusable cut spheres

Write E for the simplicial cycle on s indexed vertices x_j, with s≥5. Start with the join C_b * E, b≥5, with vertices p_i in the first factor. The pages P_i=p_i*E are disks sharing E. Sector i is the ball (p_i p_(i+1))*E with two complete page disks as its boundary. Its s tetrahedra are the joins of this pole edge with the edges of E.

More generally put any relative triangulated ball with these same two bank disks in each sector. Replacing the original balls preserves the sphere since the boundary identifications extend across balls. The union of consecutive sectors on either side of the two pages P_i,P_j is a ball. Indeed, assembling each extra sector along its leading page gives a union of balls along a boundary disk; its intersection with the other pages along E already lies in the gluing disk. Thus P_i∪P_j is a material bipyramid sphere. Cut and reglue by the automorphism swapping its two poles and fixing E pointwise. Both complementary pieces are balls, so either orientation of the boundary map produces S³. Equivalently the reversed side now reads from its former last bank to its former first. All the intervening pages survive, each with its own copy of the original bank over precisely the same binding coordinates. Other pages intersect the cutting surface only on E. The operation can be repeated for any new pair of pages.

This reverses the chosen sector word and interchanges the entry and exit banks of each letter in that word. The concrete sectors below are symmetric under this bank interchange. Reserve sector zero as an untouched anchor. Interval reversals among the remaining sectors generate every permutation of them. An explicit sequence places the desired next letter by reversing from the first available position to its present location. Every earlier position is then fixed.

## One tetrahedron per marked address

In a variable sector let a,b be its poles and mark an arbitrary set of h binding vertices, leaving r=s−h≥3. Join the pole edge ab to the cycle on the surviving vertices in their inherited order. If a gap between two consecutive survivors contains g≥1 marked vertices, triangulate the polygon on its g+2 successive vertices, and add the cones from both a and b over these g triangles. The region for an empty gap needs no cones. The resulting ball has the prescribed two bank disks and

    r+2h = s+h

tetrahedra. One native construction starts with the unchanged sector and erases tips successively. At x perform a 2→3 move across abx with its two present rim neighbours as opposite corners. This replaces x in the link of ab by a shortcut edge between the neighbours, and places two cones over the corresponding ear triangle. Ear removal inside each gap gives any prescribed triangulation of its polygon. The ball itself is simplicial. When adjacent sectors use the same rim chord, gluing their full pages retains distinct physical edges, as allowed in generalized triangulations.

A final flag gives the ordered corners p_0,p_1,x_0,x_1 in the first cell of the untouched anchor. Every original pole is joined to every binding vertex by the bank edges. The only edges between poles are consecutive axis edges. Thus the common neighbours of p_0,p_1 are precisely the binding vertices. All other vertices are the poles, with their cycle rooted and oriented by the same flag. The link of the anchor's axial edge gives the entire binding cycle rooted at x_0,x_1. In each other sector the link of its axial edge gives the surviving binding vertices. The missing vertices are exactly its marks.

The gap triangulations are also readable. Each page facet consists of its pole and an original consecutive rim edge. No other triangle with these three corners occurs in these balls: the new interior pole-to-rim triangles have a nonboundary chord as their base. Cutting all page facets therefore isolates the sectors. Their rim-only triangles give the triangulations on all their gaps. This argument reads true incidences and handles the parallel chord copies from different sectors.

Consequently a stock of m=b−1 different letters, with mark counts h_i, gives m! different rooted sphere triangulations of the single size

    N=(m+1)s + Σ_i h_i,

and at least m!/(24N) different ordinary triangulations. Repeated letters give the usual multinomial instead. Every permutation is realized from the initial order by cuts and regluings at that exact size. No externally supplied names for the letters or the cut spheres enter the decoder.

## The optimal relative sectors and their exact inventory

In any simplicial triangulation of the bipyramidal ball with this fixed boundary, suppose the interior axis edge ab is present with degree r. The disk link of either boundary pole has s boundary vertices and at least one interior vertex, the other pole. A triangulated disk with s boundary vertices and I interior ones has s+2I−2 triangles. Thus each pole sees at least s tetrahedra. Exactly r tetrahedra meet both poles, so the ball has at least 2s−r tetrahedra. For fixed r the previous construction attains this bound.

At equality every tetrahedron meets a pole, and the opposite pole gives the only interior vertex of each pole link. In the disk link of a, the edges from this interior vertex to the boundary divide off polygons in boundary order. The interior star specifies the survivors. Every other triangle in this disk comes from a tetrahedron coning a rim-only triangle from a. Such a rim-only triangle cannot be a boundary face of the ball. The second incident tetrahedron must cone it from b, by equality and simpliciality. These are exactly the gap triangulations constructed above, so this describes all the equality cases.

Fix the binding labels and the ordered poles. Let C(z) be the Catalan generating series with constant term one, so a gap of g tips contributes the coefficient Cat_g. Choosing one distinguished survivor, its binding label and the ordered gap lengths gives the exact number of minimum-size sectors with h marked tips,

    L(s,h) = (s/r)[z^h]C(z)^r = s/(s+h) binom(s+h,h),   r=s−h≥3.

The coefficient identity follows by substituting U=C−1 into U=z(1+U)² and applying Lagrange inversion; at h=0 both sides are one. For example a single marked tip gives s distinguishable letters at overhead one, and a consecutive four-tip gap carries 14 different triangulations without another tetrahedron. The total sector size s+h pays for these choices. In particular L(s,h)≤2^(s+h). The binary subdivisions or numerical tags used in other archives are unnecessary on a prepared full binding.

Even without requiring an axial edge, s tetrahedra is the minimum price of the bank chart. This holds also for generalized triangulations of the ball with the specified simplicial boundary, and its minimizer is unique for s≥5. If e,v count interior physical edges and vertices, Euler's formula and the triangle pairing count give t=s−1+e−v. Contract the boundary 1-skeleton to a root in the edge graph. Each interior vertex has degree at least three, since its sphere link has a positive number of triangles and at least three link vertices. If e=v then the contracted connected graph is a tree, impossible with an interior vertex because a nonroot leaf would have degree one. If it has no interior vertices or interior edges, there is no tetrahedron: the boundary graph has neither loops nor a four-clique. Hence t≥s.

If t=s, then e=v+1. With v>0 the degree sum bounds 2(v+1)≥3v+deg(root), forcing v=1. The only possible graph has one loop at that interior vertex and one edge from it to the boundary. No tetrahedron on boundary vertices alone exists, and a cell through that interior vertex cannot contain the three distinct vertices of a boundary triangle. Thus v=0 and there is just one interior edge. Every tetrahedron must use it. Its endpoint set meets every boundary triangle. The only such set of at most two vertices is the two poles: a cycle of length at least five needs at least three vertices to meet all its edges. The s triangles at one pole therefore force all s distinct joins of the pole edge to the rim edges, with the unique facet pairings on their distinct corner names.

The same common binding consequently supports arbitrarily many reversible interval choices, but preparing b complete pages over s fixed addresses costs at least bs tetrahedra in disjoint sectors. The exact inventory accounts for the additional choices available at optimal cost for a given axial degree. It leaves open ports whose cutting surfaces touch only part of a large common address space. The [sparse-page construction](sparse-book-pages-on-a-shared-ordered-binding.md) supplies a different cost for selected supports without requiring these full material cutting charts.

## Exposing many restricted bindings in one linear-size sector

Dissect the s-gon with boundary E along noncrossing diagonals into f polygonal regions F with s_F sides each. There is a single ball with the original boundary banks a*E and b*E in which f distinct true edges from a to b have links precisely the region boundaries. Its size is

    Σ_F s_F = s+2(f−1).

Indeed, start with the suspension of the dissected disk from the poles a,b. Each suspended polygon is itself a ball. Replace its interior by a private axial edge joined to its boundary cycle. Two adjacent replacements agree on the disk obtained by coning their common diagonal from both poles. All intersections of region boundaries are retained by these relative replacements. This gives all f carriers simultaneously, and the links use the actual shared binding vertices. The dissection may have arbitrary branching.

In any F replace its one sector with a chain of b_F≥1 sectors on its local binding. Its first sector stays clean; in each of its other sectors make any of the marks and gap triangulations above, with h_(F,j) marked tips. The region is again a ball with the same two boundary banks. It admits arbitrary interval reversals among the variable letters. The other regions are intact since all true boundary coordinates of this region are fixed in the replacement, and when reversing a final run its exterior bank remains a boundary page. Inserting the arrangement in one sector of C_5*E gives the sphere at exact size

    4s + Σ_F (b_F s_F + Σ_j h_(F,j)).

A single flag suffices here too. Take the changed global sector from p_2 to p_3, and anchor the flag on p_0,p_1,x_0,x_1. The global binding is still the full link of the anchor edge. Among nonbinding neighbours p_1 has just p_0,p_2 and p_0 has just p_1,p_4. The other nonbinding neighbour of p_4 is p_3, identifying both poles of the changed sector. Take all physical edges out of p_2 whose other endpoint is neither p_1 nor a binding vertex. There is exactly one per region, even when parallel edges go directly to p_3. Its link, from the clean first sector, gives the region in the global binding coordinates. Every subsequent private pole has exactly two nonbinding neighbours, so follow the chain to p_3 and recover the survivor sets from the axial links. Gap triangles can be read within the resulting relative sectors as before: the two end pages on the known local rim bound each sector, and their dual cut isolates the component reached from its axial edge. Thus the dissection and the separate orders use no region names as extra marks.

In particular the factorial choices from different reversible sector lists multiply whenever their individual letters are distinguishable. The shared price for preparing the regional bindings is linear in s for a polygon dissection; the costs of additional letters depend on their own region sizes. Interleaving supports that cross in E do not form a single polygon dissection.

The [native checker](verify_reversals_around_a_common_binding.py) unpairs every actual triangle of the two cutting pages and glues the banks back after exchanging their pole vertices. It reads the words from one flag after random relabelling. It obtains 120 rooted orders and 60 sphere isomorphism signatures on 51 tetrahedra, recovers repeated marked sets after five overlapping mutations on a 116-tetrahedron sphere with twelve binding addresses, and distinguishes all 14 hexagon fillings after moving their sector. A separate 96-tetrahedron sphere checks four restricted bindings in one sector, including parallel pole edges and successive operations in two different regions.
