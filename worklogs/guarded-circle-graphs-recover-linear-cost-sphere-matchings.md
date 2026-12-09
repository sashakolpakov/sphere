# Guarded circle graphs retain the whole Euler matching

This is a direct reduction of arbitrary sphere face tables, not a claim
that arbitrary chord diagrams have cheap realizations. The ambient ball
and the registration of its rim are part of every geometric cost below.

## The sphere-to-matching map needs no port permutation

Let a sphere table have s tetrahedra. Its connected quartic dual
multigraph has an Euler circuit, including when it has loops or multiple
edges. In each parameter tetrahedron realize the two visits by a fixed
four-leaf tree: the two trivalent interior stations join the appropriate
pairs of face ports, and one private edge joins the stations. There are
only three local visit pairings; their triangulations have the same face
charts. Hence the Euler circle and its s private chords are subcomplexes
of an O(s)-tetrahedron sphere, with 2s distinct stations in circle order.

Remove an open gap of the circle. The rest is an embedded interval P,
regardless of the knotting of the closed circle. A thin regular
neighbourhood of P and its exterior are PL balls. Shortening each chord
at its endpoints gives s disjoint proper arcs in the exterior. Two
tracks along the interval tube, joined in its end disks, give an actual
boundary Jordan rim through the shortened endpoints in their prescribed
order. Vertex-ball and edge-tube charts have linear total size. The
two hemisphere disk collars change this chart to a suspension of the
2s-site rim at linear cost, extending every arc at its own station.

This is the construction in
[the spatial-cycle and sphere-table reductions](../edge-partition-forest-routing.md),
before the optional doubled-strand involution-port construction in
[the theta-port note](expanding-theta-port-reduction.md). No sorting or
registration of separately prescribed end orders is needed here.

Identifying the matched pairs of stations in the circle-plus-chords
graph recovers the original dual multigraph, with all incidences,
loops and multiplicities. For a fixed dual there are at most

    24^s 6^(2s) = 864^s

face tables: assign the four dual flags to tetrahedron faces and choose
one of six maps at every paired face. Thus one chosen Euler circuit per
sphere gives an inverse of at most this size. The matching is only
needed up to dihedral symmetry; numbering it is unnecessary.

## A linear guard gadget with an intrinsic decoder

Take any matching D on an even number n of cyclic sites, with one data
chord incident to each site. Add n chords A_i and n chords B_i, using
indices modulo n. In a small interval about site i put endpoints in
the order

    A_i^- , B_(i-1)^+ , i , B_i^- , A_i^+ .

The two endpoints labelled A_i belong to A_i, and B_i joins B_i^-
to B_i^+ in the next site's interval. The crossing graph then has:

* A_i adjacent to B_(i-1), B_i, and exactly the data chord at site i;
* B_i adjacent exactly to A_i and A_(i+1);
* no A--A or B--B edges;
* the original data--data crossing edges, which may be arbitrary.

In particular the A/B induced graph is an alternating cycle on 2n
vertices, and each data vertex meets exactly its two endpoint A vertices.
For n=2 this is the simple four-cycle K_(2,2), with the one data chord
adjacent to its two A vertices. Every core vertex has degree at least two.

Encode the three core roles by giving data, A and B vertices respectively
zero, one and two pendant neighbours. Geometrically, a pendant chord
has endpoints straddling one selected endpoint of its parent chord in
an interval containing no other endpoint. For two pendants use nested
intervals. Each crosses exactly its parent, and they do not cross one
another. These local refinements can be made at distinct endpoints or
disjoint sufficiently small endpoint neighbourhoods.

In the resulting unmarked simple graph the degree-one vertices are
exactly these pendants. Count them at each core vertex to recover the
three roles. The A/B cycle recovers the site circle up to reversal and
rotation; the two A neighbours of each data vertex recover its pair.
Consequently the guarded graph determines D up to dihedral symmetry,
even though D itself need not be recoverable from its original crossing
graph. The number of graph vertices is exactly

    n/2 + n + n + n + 2n = 11n/2.

## Relative geometric cost

Suppose D is already carried by disjoint proper arcs in a triangulated
ball of size T, with its actual n-site boundary rim marked. Add a fresh
collar along the rim. Extend every old arc through its own local endpoint
chart. The A and B chords have a boundary projection with exactly the
2n indicated A--B crossings; their crossings with data occur only in the
n data endpoint charts. Put each crossing in a fixed over/under template
and join these disjoint local boxes by the rim strips. The new arcs
therefore occupy an O(n)-cell boundary-parallel collar, with all old
interior arcs untouched. Pendant chords use constant additional charts
at their selected endpoints. This gives an actual relative triangulation
with O(T+n) tetrahedra and the guarded diagram on its outer rim.

The collar uses the prescribed cyclic endpoint order. It does not
implement an arbitrary permutation of endpoints or identify different
ports. For the Euler source T,n=O(s), the entire guarded ball consequently
has O(s) tetrahedra and its simple circle graph has 11s vertices.

## A precise counting comparison

Let R_m(T) count unlabelled simple circle graphs on m vertices which
admit some chord diagram carried by disjoint proper arcs in a fully
triangulated ball of at most T tetrahedra, with its cyclic rim and arcs
as marked subcomplexes. The diagram, not only the abstract graph, must
have this geometric realization. The construction proves, for one
absolute C,

    S_s <= 864^s R_(11s)(C s).

Conversely, double such a marked ball along its boundary. The result is
S^3, of linear size. A fixed finite palette marking the chosen ball,
its rim and its arc subcomplex recovers the diagram and hence its graph.
There are only exponentially many such markings on a sphere table.
After a fixed subdivision if needed, this gives

    sum_m R_m(T) <= exp(O(T)) sum_(j <= C' T) S_j.

These comparisons establish a universality reduction for low-cost
circle-graph carriers, not a new lower bound.

## Independent audit of the branched-cover parity transfer

Double the tangle ball, so its boundary rim C is an unknot in S^3.
Take the double cover branched over C, whose total space is S^3. A proper
arc alpha with both endpoints on C lifts to one closed component.
For two distinct arcs alpha and beta, their lifted components satisfy

    lk(alpha_tilde, beta_tilde) mod 2
        = 1 exactly when their endpoints alternate on C.

Here is a proof that does not require either arc to be unknotted. Close
alpha by either of the two rim intervals gamma between its endpoints.
The resulting knot bounds an orientable Seifert surface F in the input
ball, with boundary gamma on the boundary sphere and the rest of F
pushed into the ball. Make its interior transverse to beta. Over the
ball interior the cover has two sheets. The two copies of F join along
gamma to give a surface bounded by alpha_tilde. An interior intersection
of F with beta has two lifts, so contributes zero modulo two. An endpoint
of beta in the interior of gamma is a transverse seam intersection and
contributes one. This proves the formula. Equivalently, this is the
mod-two intersection calculation for the doubled surface; orientations
and the choice of gamma do not change it.

After a fixed subdivision, the rim and arcs have standard local branch
charts. The two-sheeted branched cover therefore has O(T+n) tetrahedra
and carries all lifted components as edge subcomplexes. This includes
the whole ambient sphere. The components may be knotted; that is
irrelevant to the parity graph and to its intrinsic guard decoder.

For clarity let P_m(N) count unlabelled simple circle graphs on m vertices
which occur as linking-parity graphs of some edge-sublink in an
N-or-fewer-tetrahedron S^3. Then, for an absolute C,

    S_s <= 864^s P_(11s)(C s).

Conversely a j-tetrahedron face table has at most 6j true edges and hence
at most 2^(6j) choices of an edge subset. Discard subsets which are not
embedded unions of circles. Each remaining subset determines one
unlabelled linking-parity graph, with no orientations needed. Therefore

    sum_m P_m(N) <= sum_(j <= N) 2^(6j) S_j.

Thus even circle graphs realized solely by pairwise linking parity are
universal for the sphere counting problem up to linear size and
exponential ambiguity. This provides neither a cheap realization of
arbitrary circle graphs nor a superexponential family by itself.
