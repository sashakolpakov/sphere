# Source ports on the neighbourhood of the gap disks

The embedded gap complex has a bounded-cost interface with each passive
source. This gives an actual relative reduction to a ball containing a
bin path with indexed source leaves. It does not yet bound the mesh of
the ball frontier or its marked comparison collar.

Use the [sparse-run gap complex](sparse-run-cohort-disks-as-free-expansions.md)
K, its original physical bin path P, and the private-proxy write at each
source's last visit. Use the refined [passive index chart](synchronized-singleton-red-path-and-passive-readout.md).
All statements below refer to physical edge and face occurrences.

## The exact source foot

Let s be one source, now equal to its written bin R_b. Let f_s be the
private centre of its old passive ABs face, and c_-,c_+ the centres of
the two old passive tetrahedra on the two sides. The physical edge

    a_s = f_s R_b

has exactly the four tetrahedra

    c_- A f_s R_b,    c_- B f_s R_b,
    c_+ A f_s R_b,    c_+ B f_s R_b.

Its link is the four-edge circle

    c_- -- A -- c_+ -- B -- c_-.

Indeed, starring ABs after centring its two tetrahedra creates precisely
these four cells containing f_s s; the other two children are c_-ABf_s
and c_+ABf_s. The private vertex f_s occurs only in these six cells. The native
source write preserves the passive face table, so replacing s by R_b
does not introduce further incidences into this physical edge. In
particular true-name equalities with another source do not merge their
private f_s directions.

The ordered AB rail uses only A,B,c_e,f_x. Its source flag lies across
the actual face c_e A f_s and reads the far endpoint of a_s. Thus neither
the source order nor the source-to-bin attachment is an auxiliary list.

The gap disks lie in working-wall row cells, and their boundaries use
completed between-bin cohort edges. The four displayed cells have only
one bin corner and contain neither an open gap disk nor a cohort edge.
Consequently

    K intersect a_s = {R_b}.

The interiors of different a_s are disjoint. This remains true when
several sources have the same bin. Private guards separate the source
flags; any common true A or B name is not a coincidence of the private
physical tether directions.

## A constant-cost port per indexed source

Subdivide a_s once at p_s. This stars a degree-four edge, adds four
tetrahedra, and changes none of the AB rail faces. The old flag becomes
a bounded two-step flag reading

    f_s -- p_s -- R_b.

Take a small regular neighbourhood of K and extend it along the initial
subarc R_b p_s, ending at a transverse disk just before p_s. Use the
four-sector product chart supplied by link(a_s). The extension is a
finger attached along a disk in the bin-vertex neighbourhood. It can be
chosen disjoint from all other fingers and from the outer half of every
tether. It introduces O(1) boundary flags and volume cells per source.
The four sector roles fix the foot's attachment to the passive chart.

This count is *relative to a frontier already supplied for N(K)*. It
does not charge the possibly long disk perimeters to the source feet,
and it does not declare that existing frontier small. It proves that
the additional source-foot overhead is O(m), independently of the
number and perimeter of the gap disks.

Let F_0 be the union of the bin-to-foot stubs. No disk collapse removes
an edge of F_0 or a bin vertex. The reverse disk/free-edge cancellations
of K therefore also give the relative collapse

    K union F_0  collapses to  P union F_0,

fixing every indexed foot and every bin. The latter complex is a tree:
the physical bin path with one leaf for each source occurrence. Its
regular neighbourhood is a ball and has an abstract triangulation of
size O(g+m), with all source-to-bin arms literal. One direct construction
uses a ball with its required disjoint attachment disks at each tree
vertex and a disk-product tube for each tree edge; coning the vertex
ball boundaries costs their total number of flags. The total degree of
the tree is linear. A fixed palette distinguishes the bin-path edges,
source-arm edges and source feet; a source arm terminates at its actual
bin vertex. No separate numerical bin labels are needed for this inverse.

The relative regular-neighbourhood statement supplies a topological
comparison between the two balls, fixing the source feet. It supplies
no combinatorial cost for that comparison. In particular the O(g+m)
abstract tree-ball mesh is not automatically a triangulation relative
to the old exterior's prescribed frontier.

## The remaining matching datum

Cut off the m foot disks from each comparison sphere. The comparison
is now between two m-punctured spheres with individually prescribed
feet and sector maps. A combinatorial presentation must actually match
these feet. A list of bin names, or a count of m feet, is not such a
presentation. If the old relative embedding is to be preserved, the
comparison must additionally realize its punctured-sphere isotopy
class; equivalent language is a transfer tangle with its fixed end
charts. No knotting obstruction is asserted here: the relative collapse
already provides the required topological comparison.

For the lower-bound problem it may be permissible to choose a DIFFERENT
comparison isotopy class. Gluing two balls along any sphere homeomorphism
still gives a sphere. The source inverse only requires the specified
port attachment and material bin stars, not every historical twist.
This freedom does not produce a cheap port-matching mesh by itself, but
it means that preserving the entire old tangle is a stronger requirement
than the counting argument needs.

There is a useful existing constructive certificate. Choose a common
ribbon tree on the m paired holes, embedded as disjoint proper arcs in
both punctured spheres with the same boundary-sector orders. If the
two endpoint meshes have total size n and the two tree overlays have
total complexity X, the [cut-and-cone collar construction](batched-incidence-headless-result.md)
gives a filled sphere collar of size O(n+m+X), with every port strand
and its complement included. Cutting along the tree arcs produces
disks; their products are balls, and regluing their explicitly matched
side rectangles restores the punctured-sphere product. Filling the
port tubes completes S^2 times an interval. To retain a prescribed
isotopy class, the two trees must be related by that class; otherwise
the certificate constructs its own permissible matching class.

Thus a concrete next target is a small frontier for the gap neighbourhood
and a cheap common ribbon tree with the passive source feet. The source
stars themselves add only O(m). The available gap collapse has not yet
bounded either the frontier size n or its required overlay X.

As a bookkeeping check, adjoin a path L through the m ordered passive
ports to P and the m source tethers. After suppressing bounded chart
subdivisions, this connected graph has g+m vertices and g+2m-2 edges,
hence cycle rank m-1. Its abstract regular neighbourhood has a linear
handlebody chart. The actual complementary filling/port matching is
the remaining datum; replacing it by the abstract graph would discard
precisely the information the collar must carry.
