# Free permutation tangles with three meridian crossings per strand

For every N there is an injection from unlabelled generalized N-tetrahedron spheres into permutations on 29N+1 letters. Let C be the absolute chart-cost constant below. Every image has a tangle ball, two ordered banks and a triangulated disk certificate of total size at most CN. Its tangle exterior is a handlebody. There is a complete disjoint system of meridian disks for this exterior whose boundaries, **taken together**, cross the belt circle of any one strand tube at most three times. Cutting on the disks gives a ball. The count of three includes repeated physical incidences.

Before adding auxiliary bits the port has exactly N+1 strands. This adds a certificate on the complementary side to the [earlier port extraction](expanding-theta-port-reduction.md). Its local geometric input is the [primal-dual Heegaard diagram](../meridian-heegaard-genus.md). It also supplies linear-size sphere hosts for a subfamily of the [two-full-cycle handlebodies](the-planar-branch-graph-and-its-compression-body-covers.md). The size of this cheap subfamily is bounded below in terms of the unknown sphere count.

## Extract the tangle and both disk systems

Draw the dual graph G in the triangulation with one vertex per tetrahedron and one edge across each paired facet. Fix a spanning tree U. It has N−1 edges, whereas G has 2N edges counting loops and parallel edges. In the regular neighbourhood of G take the vertex balls and only the tubes for U. They form a ball D. Its closed complement B in the sphere is a ball by PL Schoenflies. The remaining N+1 dual edges, shortened at their ends on D, give disjoint proper strands in B. Their tube belts are the dual cotree meridians.

Removing the strand tube interiors from B leaves the regular neighbourhood of the primal one-skeleton. The common Heegaard surface consists of the normal quadrilateral in each barycentric flag tetrahedron separating the face and tetrahedron barycentres from the vertex and edge barycentres. These quadrilaterals glue to separate the two graph neighbourhoods. Repeated occurrences are treated in the parameter tetrahedra before applying the actual face identifications.

Choose any spanning tree V in the primal graph. At each edge outside V take the transverse co-core disk of its tube. Cutting these disks leaves a regular neighbourhood of V with boundary collars, a ball. Euler's equation E−v=N gives exactly N+1 such disks. The boundary of a transverse dual co-core at a paired face is a small triangle parallel to the sides, on the common surface. It crosses the boundary of a primal co-core once per incidence of that edge in this face. Discarding the tree co-cores only removes crossings. Each cotree strand belt therefore has at most three. All disks have simultaneous linear-size charts: an edge co-core costs its incident flags and there are 24N flags in all.

## Order the two banks and encode the face identifications

Put aperture disks on the four face ports of each dual vertex ball. Draw an equator visiting their centres in a chosen cyclic order. Along a tree-edge tube join the two interrupted equators by longitudinal rails so their sides match. The tree has no framing compatibility cycle. Joining two equators opened at their tree-edge apertures gives one circle. Thus the frontier of D has one circle visiting all 2(N+1) cotree ends once. Each vertex ball has at most four ends and each tree tube has two rails. These additions use bounded local charts and O(N) cells even with the primal co-core traces retained.

Open the circle at a root gap and orient each strand from its earlier end to its later end. Push the initial endpoints slightly to one side and the terminal endpoints to the other, carrying their arcs in disjoint little charts. A nearby copy of the circle on each side visits just the ends assigned to that side in the old order. Use local detours and open both tracks at the root gap. Their small disk neighbourhoods are the ordered banks. The tangle and its exterior disks undergo a local PL reparametrization. The number of new incidences with the auxiliary chart is linear since all local vertex-ball, tree-tube and face-corner templates have bounded size. The partners now give a permutation pi of N+1.

Fix a canonical face-table representative, for example by decoding its isomorphism signature. Give each tetrahedron its four facet slots 0,1,2,3. At the root start just before slot 0 and traverse in cyclic order. On arriving at a child start immediately after its parent slot; a tree edge has two rails and the local equator and rail attachments realize this rooted plane-tree traversal. Number the tetrahedra in depth-first preorder. Each of the 4N slots has one of four roles: parent, child, initial cotree end, terminal cotree end. This takes 8N bits. In preorder the roles alone reconstruct each child and its parent aperture: the next unvisited node is the child when traversal enters its slot. The two ordered lists of cotree ends then follow by taking the tree contour, and pi restores their partners. For the 2N paired faces in lexicographic order of their lesser slot, record which of six affine triangle maps is used, in 3 bits. Thus exactly 14N bits suffice, including all framing and adjacency data. Put a=14. [Executable encoder and inverse](verify_free_tangle_sphere_code.py)

Keep pi on the first N+1 letters and put identity or transposition, according to each bit, on the following aN successive pairs. The arity determines N, so this one permutation determines the original face table. Realize the bit pairs by fixed two-strand braid balls in parallel, attaching successive balls along unoccupied boundary disks and continuing both bank paths in order. Each box has two disjoint bridge disks transported from the vertical model by a homeomorphism of the ball; after tubing these yield a complete exterior system crossing each new belt once. The exteriors are boundary-summed. Their disk systems still cut to a ball because the individual cut-open balls join along a tree of disks. Old belt intersections remain intact and each added box and pair of strips have constant size.

Conversely doubling a port ball with at most t tetrahedra gives a sphere of size at most 2t in the generalized convention. Mark its chosen half, the arcs, the ordered bank paths and their directions on the common chart. A fixed palette gives O(t) bits and the marked double recovers the permutation. Thus superexponential sphere growth is equivalent to superexponentially many linear-cost permutations even with the free-exterior and three-crossing requirements. The injection supplies the fixed linear arities in the forward direction.

## Two full branch cycles with a certified complementary handlebody

Cap the tangle ball by a ball carrying its two banks. Adjoin the strand tubes to the cap ball. This and the certified tangle exterior are the two handlebodies of a sphere Heegaard splitting. Split the cap ball into two port balls joined by one distinguished bridge tube, with each bank on its respective side. A separating circle in the annulus between the banks bounds a coned disk in the cap ball. Thickening this disk and the two sides gives the indicated chart in linear size. The original strand tubes now join the two port balls. Their graph has two vertices and m+1 parallel edges for m strands. Close each bank's visiting path via the bridge spot, in the free rim sector near the root gap. This gives two cyclic orders with the bridge as their common origin. The m original strand belts retain the three-crossing property. The bridge belt may have more intersections; the total chart size is still linear.

This is the reduced P=identity core of the prepared branch family. The original permutation reads the second full cycle relative to the first one and the bridge. We may also retain the prescribed native balls using the [relative replacement of the cyclic port charts](ribbon-defect-cap-for-the-two-cycle-handlebody.md) and its extra linear collar. The sparsity certificate lives on the common Heegaard chart; we do not infer a normal-length bound on the fixed native boundary after an arbitrary change of triangulation. Forgetting the bridge in the pair of full cycles costs at most m+1 readings by the cyclic centralizer. In particular the construction gives at least S_N/(m+1) sheet-conjugacy classes of linearly hosted two-cycle records for m=(2a+1)N+1 (covering degree m+1).

## A finite certificate on two spotted spheres

Take the two port balls on m+1 tubes including the bridge. On each port sphere draw the spots and a rim visiting the spots once in its required order. Outside the open spots draw disjoint arcs. Suppose spot i has the same number t_i of arc ends on each bank. Match these cyclically through its tube by disjoint through-strands in the annulus, with the orientation of the handlebody. Let L count transverse arc/rim crossings away from the spots. Include the order of the ends and the rim entries at every spot.

Trace the closed curves. Require exactly m curves and read their cyclic words in the free group of rank m. Crossing tube i contributes its generator with sign given by direction; the bridge is the tree edge and contributes the identity. If the m words normally generate, the marked sphere host costs O(m + L + sum_i t_i).

Indeed the two planar charts with spot disks, rims and arcs have triangulations of this size by splitting at crossings and triangulating the regions. In a region with holes first connect its boundary components by disjoint arcs. Cone the spot spheres to form port balls and join the marked disks by product tubes. The through-strands cost linear size in their number. This gives the prescribed disjoint curves on the boundary of the genus-m handlebody H. Their homology images generate H_1(H;Z), so the m curves have independent classes on the boundary, also mod two. Their surface complement is connected: otherwise the frontier of a union of components gives a nonempty mod-two dependency. Cutting along them and capping both copies of each rim therefore gives a sphere by Euler characteristic. Cone this sphere and identify corresponding disk caps to construct a complementary handlebody in the displayed size. Van Kampen and normal generation give the trivial group for the closed union; Poincare identifies it with the three-sphere. The two port orders remain on the original balls.

Conversely the dual-tree extraction gives this certificate with t_i at most three off the bridge, L+sum t_i=O(N), and normal generation. The primal co-core boundaries already run in product form in each dual tube that they meet. At the distinguished bridge choose its slicing circle on the collar of the tree-ball equator, transverse to the disk traces; thickening the slicing disk gives product strands for its intersections as well.

Each end graph of arcs, with spots as vertices, must be connected. For a component at either end the signed sum of tube coordinates of each relator on that component is zero, since entering and exiting incidences there occur in pairs. The cycle lattice of the dipole has only the single total-sum constraint and contains the difference of the coordinates of any two tubes, including the bridge. A proper nonempty component would give an additional constraint incompatible with homological generation.

## Independent audit and an explicit ternary certificate

Receipts independently checked the extraction and padding. The co-core
count is E−v+1=N+1; the bound three counts parameter-side incidences,
including repetitions, before any disk slide or free reduction. The
rooted tree, bounded facet maps and terminal choices are an exponential
code for all data except the cotree matching. Equal-length binary
padding therefore gives an actual injection, not just an exponential
fibre estimate. Boundary sums with the fixed two-strand bit balls retain
the complete disk system and its total linear chart size. Words also
independently checked that last topological step.

The whole-cap convention matters. The two port balls and their bridge
fill the entire cap D, so the exterior is literally the tangle exterior.
There is no extra 2-handle attachment to justify. The bridge is the
omitted graph spanning-tree edge; its belt is allowed linear total
intersection. The other belts retain the bound three.

The following four-row construction gives a linear realization in the
[explicit ternary family](ternary-relative-orders-in-the-branch-compression-body.md). It avoids transporting an old
disk chart through a long stable-partition braid. Start with a certified
g-strand permutation tangle pi of total chart size t, including its two
ordered banks, the complete exterior disks, and their boundary traces.
Write its strands as C_i. Draw a boundary circle E which visits the
initial ends in source order and then the terminal ends in target order.
Use the two existing bank paths and two disjoint connectors in their
complementary annulus. Extend the two path ends in each bank to its rim. Either bijection of two rim points preserves their cyclic order, so one annulus arc, a parallel copy and disjoint rim collars give the two connectors in the required order. The sum of vertex degrees along a simple edge path in the triangulated annulus is O(t). Working in the common boundary chart gives
O(t) cells and O(t) total crossings with the old disk traces. Choose a
free root gap and a sufficiently narrow annular neighbourhood of E.

In this neighbourhood place four parallel rows, in the transverse order

    LC, LB, RA, RB.

Push the initial C ends to LC and the terminal C ends to RB, by disjoint
local boundary isotopies, carrying all old disk traces. For every i>=2
choose a tiny angular gap just before initial C_i, and for every target
position j choose one just before its terminal C_{pi^-1(j)}. Choose them
AFTER these isotopies, avoiding all old disk traces and all endpoints.
They can be pairwise disjoint. The traces form a finite one-dimensional
subcomplex, so each chosen gap has positive distance from that subcomplex
after shrinking. Shrink the annular width as well: the whole small
rectangle across all four rows at each chosen gap then misses the old
traces. This is stronger than merely choosing a point not on a trace.

At initial gap i put the ends of A_i on LC and RA. Join them by a
boundary-parallel strand in a collar of that rectangle. At terminal gap
j put the ends of B_j on LB and RB and do the same. The collar bridge
disks for these new strands are pairwise disjoint, since their angular
supports are disjoint. They avoid both the old strands and the old
exterior disks: their boundary patches miss the old disk traces and a
sufficiently thin collar misses the compact disk interiors as well.

The left visiting path follows LC positively once, crosses through the
free root gap, and follows LB positively once. This is an embedded
two-turn spiral arc in the annulus containing those two rows. The right
path similarly follows RA and then RB. The two annuli are disjoint, so
small disk neighbourhoods of these paths are disjoint ordered banks.
There is no crossing ambiguity in following both rows positively: open
each row at the same gap and connect the end of the first to the start
of the second by the short cross-gap segment. The new bridge patches
can meet these visiting paths, but only in O(1) places per patch; they
contain no other endpoint or old trace.

Use A_1 as the whole-cap bridge. The resulting full port orders are

    Q=(A_1,C_1,A_2,C_2,...,A_g,C_g,B_1,...,B_g),
    R=(A_1,...,A_g,B_1,C_{pi^-1(1)},...,B_g,C_{pi^-1(g)}).

Thus Q^-1 R is the product of the g disjoint cycles
(A_i,C_i,B_{pi(i)}), and pi is recovered by the existing ternary decoder.
In particular the intended arbitrary permutation has not been replaced
by an order-preserving matching during the construction.

The enlarged exterior is still a handlebody. Cut first on the unchanged
old disks. This gives a ball containing the added strands, still with
their pairwise disjoint boundary-parallel bridge disks. The truncated
bridge disks are the additional complete meridians. Cutting them gives
a ball. Old C belts retain their at-most-three intersections; each new
A_i or B_j belt meets its own new disk once and misses every other disk.
The complete non-bridge graph system has 3g-1 belts and disks, with total
intersection at most 3g+(2g-1)=5g-1. As before, no constant bound is
asserted for the A_1 bridge belt.

All chart costs are simultaneous. A constant number of parallel copies
of E multiplies its old trace intersections only by a constant. Each
new angular rectangle, collar bridge and row switch costs O(1) charts.
The two spiral bank paths use O(t+g) charts and their intersections with
both old and new disk traces total O(t+g). Coning the separating circle
in the whole cap and meshing its collar has the same bound. Hence the
ternary host AND its sparse complementary disk certificate have size
O(t+g), with their two actual port orders retained. This establishes the
common-chart assertion that exterior homeomorphism alone would not
have supplied. Replacement by the prescribed native port balls is
subject to exactly the relative common-chart convention stated above;
no normal-weight bound after an arbitrary reparametrization is claimed.

After bit padding this gives at least S_N/(87N+3) sheet-conjugacy classes at degree 3g for g=29N+1. Each reduced marked core in the resulting uniformly ternary subfamily has an O(g)-size sphere host with handlebody exterior and the stated sparse disk certificate. Inserting the prescribed native cyclic ball charts has the collar qualification above. Conversely exp(g f(g)) distinct such marked inputs with O(g)-size hosts, for unbounded f, suffice for superexponential sphere growth by the finite-marking count. Imposing disjoint relative three-cycles, handlebody complement and these strand-degree bounds simultaneously still captures the full growth question.

The 29N+1 code recovered all 2,141 exhaustive Regina sphere signatures through five tetrahedra, all 19 saved sample signatures at sizes eight and ten, and the 20-, 40- and 60-tetrahedron cyclic examples. A [constant-size five-cycle extension and Euler recording](alternating-two-full-cycle-actions-with-sparse-sphere-hosts.md) also retain full alternating monodromy, an intrinsic sheet origin and uniform expansion for expanding inputs.
