# Counting cap pairings from unlabelled link components

A marked link can reduce the cost of forgetting sphere pairings even when all of its components break into separate arcs. One needs a lower bound on the number of components in the input. The components can all have the same mark, and the output need not say which arcs belonged together.

## Exact inverse

Let a family of distinguishable records have triangulated orientable three-manifolds with a system of $m$ disjoint two-sided spheres. Cutting on the system and capping gives one three-sphere. Suppose a simultaneous mesh of at most $t$ tetrahedra carries the cuts, the original record and a transverse link. The markings use a fixed finite palette. If the mesh refines the input, require marks from which the input record can be recovered. Suppose the link crosses each sphere in exactly one point. Discard its components missing the spheres. Let the number of remaining components be at least $h$ for every input.

Cut and cone the two copies of each sphere. The total number of tetrahedra is at most $Ct$, since the sphere triangles belong to a simultaneous mesh. Use bounded local subdivision to retain the cap balls and the incident arc ends. There are at most $e^{O(t)}$ choices of all finite incidence marks on an unmarked output. On deleting the cap interiors, every cap site has a single arc end. The arcs give a known perfect matching $P$ on the set of $2m$ sites. If $J$ is the unknown matching of sites to their partners, the original link components that crossed the cuts are precisely the alternating circuits of $P$ and $J$. A doubled edge counts as one circuit. Identifying a pair of triangulated sphere boundaries has at most six times its number of triangles in choices: propagate the image of one ordered triangle across adjacent triangles. The product of these costs is $e^{O(t)}$.

For fixed $P$, the number of $J$ giving exactly $j$ circuits is
$$
                 2^{m-j}{m\brack j},
$$
where the brackets denote the unsigned Stirling numbers of the first kind. Delete the last pair of $P$. It either forms its own doubled edge, or its two ends subdivide an existing $J$ edge in one of two orders. Thus the counting polynomial is
$$
        F_m(x)=x(x+2)\cdots(x+2m-2),\qquad F_m(1)=(2m-1)!! .
$$
This argument does not label or orient the circuits. In particular the cumulative sphere count obeys
$$
 \sum_{n\le Ct} S_n\ \ge \frac{\#\{\text{input records}\}}
 {e^{O(t)}\displaystyle\sum_{j=h}^{m}2^{m-j}{m\brack j}} .
$$
The denominator counts actual possible concatenations of the clipped arcs. No independent orbit-partition names appear in the inverse. [Inverse without a marked link](disk-cuts-and-repeated-homology-classes-in-matching-fillings.md)

## Size of the saving

Put $L_m=\sum_{i=0}^{m-1}(2i+1)^{-1}$. For $x\ge1$,
$$
 \frac{F_m(x)}{F_m(1)}
 =\prod_{i=0}^{m-1}\left(1+\frac{x-1}{2i+1}\right)
 \le \exp((x-1)L_m).
$$
For $h\ge L_m$ take $x=h/L_m$ and divide by $x^h$. The fraction of admissible cap matchings is at most
$$
 \exp\left[-h\log(h/L_m)+h-L_m\right].
$$
Consequently, for a stock of at least $(2m-1)!!\,e^{-O(m)}$ at $t=O(m)$, any $h$ with $h\log m/m\to\infty$ suffices for superexponential sphere growth. For $h=\lceil m\log^*m/\log m\rceil$ the saving in the logarithm is at least $(1-o(1))m\log^*m$. These are conditions on a stock carrying the **same** inexpensive simultaneous mesh as the link. Restricting the stock after the fact can spend the saving.

For comparison, in the elementary stock obtained by gluing the holes of a single punctured sphere by an arbitrary matching, take any one return matching already drawn in that punctured sphere. Restrict the inputs to have $j$ link components for that return. Exactly $2^{m-j}{m\brack j}$ gluings survive. In this case the restriction consumes the combinatorial factor in the inverse exactly. A further candidate must give a better count of its input records for the observed return system, or a less costly geometric way to choose that system depending on the input.

## Returning across two distinct spheres

A second kind of unlabelled witness allows several crossings on each sphere. Suppose each component of a marked link crosses exactly two distinct spheres once each, and the spheres and link admit the same simultaneous mesh as above. Make a multigraph on the original spheres, with one edge for each component joining the two spheres it crosses. Include the isolated vertices. Suppose its maximum degree is at most a fixed $D$ and its number of connected components is at most $b$.

After cutting, form a graph on the $2m$ individual cap sites, with one edge per surviving arc. Both pieces of an original link component run between copies of two different spheres. At either sphere that component uses one end on each copy. Thus the cap graph is a two-sheeted cover of the sphere graph. Each connected component downstairs lifts to at most two connected components upstairs, including the case of an isolated sphere. The true pairing of the cap sites is a fixed-point-free automorphism of the cap graph. It exchanges the two lifts of every original edge, even though the cut record has discarded which arcs belonged to the same edge.

There are at most $e^{O_D(m)}(2b-1)!!$ such cap pairings. Indeed the automorphism induces an involution on the at most $2b$ connected components. Pad to $2b$ by fixed symbols. Specify its fixed set and its transpositions, completing the matching on the fixed symbols by any deterministic rule. This gives at most $2^{2b}(2b-1)!!$ choices. For a component with $v$ vertices and its image prescribed, a root image has at most $v$ choices. Propagating along a spanning tree uses at most $(D!)^v$ choices of local incidence bijections, also for parallel edges. Multiplying over components costs $e^{O_D(m)}$. The boundaries of each paired cap have the same identification cost as in the single-crossing count.

In particular, if the sphere graph is connected, the entire inverse pairing cost is exponential. More generally put $s=m-b$. Compared with $(2m-1)!!$ possible pairings, the saving in the logarithm is at least $s\log m-O_D(m)$, since the $s$ removed odd factors have product at least $m!/b!\ge m^s e^{-m}$. This criterion uses neither ordered components nor preassigned names for the two shores. Its geometric hypothesis requires the simultaneous link, including its turns, to fit the size budget. Separate short paths for each pair of spheres do not establish that hypothesis.

## Cancelling a handle per circuit

There is also a geometric operation available when the curves are needed for filling. In the surgered ambient manifold keep the original records in a disjoint part, or keep coordinates for recovering them by reversing the surgery. Before surgery, the given spheres are the belts of a four-dimensional one-handlebody: cut and cap to get $S^3$, remove the $2m$ cap balls, and put back one one-handle per pair. Choose one belt hit by each of the $j$ components. These $j$ belts are distinct. Each attaching knot runs exactly once through its selected one-handle and misses those selected for all other components. Integral surgery on the knots cancels these $j$ pairs for any chosen integral framings. The result is a connected sum of $m-j$ copies of $S^1\times S^2$.

An explicit residual sphere system can be built without running every return back to a common base point. List the belts along a component in cyclic order. Omit one of its intervening arcs. For each remaining arc, tube together the two incident belt spheres along it, using parallel copies on the sides from which the arc enters and leaves. At an internal belt the two arcs use its opposite sides. Use the boundary of a thin tube about the arc with the two small end disks removed from the belt copies. The new sphere misses the knot. Together with an original end belt this is the old system up to sphere slides, by working from the far end of the path. Concretely, cutting the parent sphere and capping both copies turns a slide of the child across the parent into an isotopy past a cap ball. This verifies that the new system together with the chosen end belts still cuts and caps to a connected sphere. Cut just the tubed spheres and cap. The retained end belts now meet the $j$ knots by the identity matrix, and their own cuts still give a sphere. Cancelling the $j$ one-handles therefore leaves $S^3$. A component with one crossing contributes just its original end belt to the intermediate complete system and needs no tubed sphere.

Every belt is used at most twice among the residual spheres. When the arcs are given as disjoint, transverse passages with explicitly meshed tubes and sphere patches of total size $O(t)$, their tubes and the parallel copies can be prepared at total cost $O(t)$. This assumption charges turns at high-degree vertices where passing from an edge path to disjoint tubes can be expensive. The inverse counting formula itself uses just the sphere cuts and marked arcs and requires no surgery framings.
