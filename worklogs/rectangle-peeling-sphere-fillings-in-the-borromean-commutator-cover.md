# Rectangle peeling in the Borromean commutator-cover stratum

This gives a geometric sufficient condition for sphere fillings in the
remaining Q'=F_9 stratum of Q=C_4*C_4, and a cyclic family satisfying it
in every degree 16s. The cyclic family has only one covering class per
degree; no superexponential count is claimed.

## The material splitting-sphere chart

Use the standard Borromean picture with two unlinked components U_x,U_y
and the third component K following their meridian commutator. Here the
picture is specified, not an arbitrary loop with that group word: take
the zero-twist closed three-braid [sigma_1^2,sigma_2^2]. Its identification
with the Borromean rings is checked in the
[three-component test note](double-branched-cover-turns-permutation-tests-into-linking-parity.md).
The shared braid strand is K. The two positive/negative clasp blocks
with U_x lie in one ball B_x containing U_x, while the corresponding
blocks with U_y lie in the complementary ball B_y. The separating sphere
meets K in four points. In B_x the two arcs take one positive and one
negative turn around U_x; in B_y they do the same around U_y. Thus these
are literal successive arc pieces x,y,x^{-1},y^{-1} across the sphere,
not a shortened itinerary obtained by cancelling words.

For a degree-d action with both x,y fixed-point-free products of
four-cycles, fill the first two lifted cusp families meridionally, and
temporarily restore the third family meridionally too. Each x-cycle
gives a cyclic four-fold cover of B_x branched over its unknot. It is
S^3 minus four balls: cap the four lifted boundary spheres and use the
cyclic branched cover of the unknot. The same holds for y. The completed
manifold Y is therefore obtained by gluing these punctured spheres,
with one sphere edge per sheet. Its graph G has d/2 vertices and d
edges, giving Y=#^(1+d/2)(S^2 x S^1) when connected.

Each lifted K follows its actual alternating arcs inside these pieces.
If H<=Q', the graph G is a cover of K_{4,4}: its base edges are
e_{ab}, a,b in Z/4, and the x- and y-vertices respectively fix b and a.
The commutator has four-step edge itinerary

    e_(a,b), e_(a+1,b), e_(a+1,b+1), e_(a,b+1).

A cycle of the associated rectangle permutation gives one lifted K
component, repeating this itinerary for its number of sheets. In
particular the number of geometric intersections with each gluing
sphere equals the number of visits to that graph edge. The total length
of all such K itineraries is 4d, regardless of their cycle lengths.

## A geometric triangular-basis criterion

Choose a spanning tree of G and contract its sphere gluings. This
identifies Y with the boundary of a standard four-dimensional 0/1
handlebody, with one 1-handle per cotree edge; its belt sphere is the
corresponding material gluing sphere. Select exactly b_1(G) lifted K
components and pair them with the cotree edges in an order such that:

* each selected component crosses its paired belt sphere geometrically
  once;
* every component later in the cancellation order avoids that sphere.

Attach framed 2-handles along these selected components. The first
1/2-handle pair cancels; no later attaching curve crosses its 1-handle,
so no later curve needs a handle slide. Continue to cancel all pairs.
For a 1/2 cancellation the framing can be absorbed; take the framing
induced by the fixed downstairs chart. The resulting four-manifold is
a ball, and its boundary surgery on Y is S^3.

Equivalently, this is a sphere Dehn filling of the original exterior
cover: use the canonical meridian on the first two cusp families and
on unselected third-family cusps, and use the surgery longitude with
the specified framing on each selected third-family cusp. This is a
geometric criterion. A triangular expression only after free reduction
does not suffice.

The total cost is O(d). Start with a fixed triangulation of the base
exterior carrying the splitting chart and peripheral coordinates, and
lift it. Every third-family chosen longitude has length proportional to
the length of its literal rectangle elevation. Their total is at most
4d; the other filling slopes have linear total lifted length as well.
The standard annular collar and coned solid-torus fillings therefore
cost O(d). There is no need to triangulate intermediate handle
cancellations; they are only the topology certificate for the one
initial surgery diagram. A finite palette marking the original lifted
cells and their base images preserves the covering inverse with
exp(O(d)) ambiguity after marks are forgotten.

## A sphere-fillable cyclic family in every degree 16s

In K_{4,4} take the seven-edge spanning tree consisting of row a=0 and
column b=0. Its nine cotree edges have a,b in {1,2,3}. Use an s-sheet
graph cover in which eight of these edge matchings are the identity and
the matching of e_(3,3) is a full s-cycle P. All seven tree-edge
matchings are also the identity. This is connected and defines a
degree-16s action of Q whose stabilizer lies in Q'.

Choose a spanning tree upstairs consisting of the s copies of the
seven-edge base tree and s-1 of the e_(3,3) edges. The remaining cotree
edges are eight ordinary edges in each sheet and one final e_(3,3)
edge, so there are 8s+1 of them.

Take the nine nonwrapping base rectangles with (a,b) in {0,1,2}^2.
Each rectangle contains its upper-right edge e_(a+1,b+1), and all other
cotree edges in it are lexicographically smaller. The rectangle (2,2)
is the only one of these nine containing e_(3,3). Each of the other
eight has s separate one-sheet elevations. The (2,2) rectangle has
one elevation, of length 4s, because its monodromy is P or P^{-1}.

First cancel that long component against the one surviving e_(3,3)
cotree edge: it traverses that edge once, while all the selected short
components avoid it. Then process the other eight rectangle types in
reverse lexicographic order, in each sheet. Each paired upper-right
edge is traversed exactly once by its rectangle; all remaining selected
rectangles have smaller upper-right edge and avoid it. This meets the
literal triangular criterion and gives an S^3 filling with O(s)
tetrahedra for every s>=1.

The selected third-family components number 8s+1, and their total
itinerary length is 8s*4+4s=36s. The entire third family has 12s+4
components, since exactly four of the sixteen rectangle types involve
e_(3,3); each of those four gives one long elevation, and the other
twelve give s short ones. Thus the cover has 20s+4 cusps and its
cuspidal first homology vanishes: the selected core classes already
form a basis of H_1(Y). This is an actual positive subclass above the
cusp-density threshold, but all s-cycles P are conjugate. Further
independent edge freedom preserving a geometric rectangle elimination
is the unproved entropy step.

## Two opposite corners give exponentially many sphere-fillable subgroups

There is a larger family with an exact source count. Put permutations
P and Q on e_(0,0) and e_(3,3), respectively, and identity matchings on
the other fourteen edges. Replace e_(0,0) in the old row-zero/column-zero
star by e_(1,1), obtaining a new seven-edge spanning tree T_0. Its edges
all have identity matching. The remaining seven ordinary cotree edges
are e_(1,2), e_(1,3), e_(2,1), e_(2,2), e_(2,3), e_(3,1), e_(3,2),
besides the two corner edges carrying P,Q.

Let the bipartite incidence graph B have the cycles of P and Q as its
two vertex classes, and one edge labelled i for each sheet i, joining
its P-cycle to its Q-cycle. Assume B is a tree. Equivalently the pair
is transitive and c(P)+c(Q)=s+1. Contracting the s lifted copies of
T_0 leaves seven loops per sheet plus the P- and Q-transition edges.
Delete one transition edge from each P-cycle and each Q-cycle. The
remaining transition graph is connected: each opened cycle still
connects all its incident sheet vertices, and B is connected. It has
2s-c(P)-c(Q)=s-1 edges, so it is a spanning tree.

Select the following third-family components:

* all c(P) elevations of the nonwrapping rectangle R_(0,0);
* all c(Q) elevations of R_(2,2);
* all s elevations of each of the other seven nonwrapping rectangles.

Each selected corner cycle traverses its own deleted transition once,
and all other selected components avoid that transition. Cancel these
corner pairs first. For each remaining short rectangle R_(a,b), use
e_(a+1,b+1) as pivot, in reverse lexicographic order; (0,0) and (2,2)
are omitted from this second stage. The R_(0,0) pivot was e_(0,0),
while e_(1,1) now belongs to T_0. Each later short rectangle avoids
the current pivot, exactly as in the cyclic case. Thus this is the
actual geometric cancellation criterion, not just a rank calculation.

There are 7s+c(P)+c(Q)=8s+1 selected components, one per 1-handle.
Their total literal length is 28s+4s+4s=36s. Consequently every such
tree pair gives an S^3 filling of its degree-16s exterior cover with
O(s) tetrahedra. The selected core classes form a basis of H_1(Y), so
the exterior has zero cuspidal homology, integrally and over every
field. The selected elevations normally generate the projected F_9
subgroup; actual spherehood is supplied by the geometric cancellations.

### Exact corner orientations and cusp profile

For explicit signs, orient e_(a,b) from X_b to Y_a and let its matching
be pi_(a,b). Reading permutations right to left, a rectangle has return

    pi_(a,b)^(-1) pi_(a,b+1) pi_(a+1,b+1)^(-1) pi_(a+1,b).

Indices are modulo four. Substitution of pi_00=P, pi_33=Q gives

    R_00=P^(-1),  R_03=R_30=P;
    R_22=Q^(-1),  R_23=R_32=Q;
    R_33=(PQ)^(-1);
    all other nine returns are the identity.

The cycles of P,Q prescribe the cyclic orders at the two colours of
B. A ribbon thickening of any tree is a disk, so PQ has one cycle.
Hence there are

    9s + 3c(P) + 3c(Q) + 1 = 12s+4

third-family cusps, and 8s from the first two families: every tree
input has exactly 20s+4 cusps. More precisely the third degree profile
is 9s copies of 1, three copies of the cycle-length partition of P,
three copies of that of Q, and one part s. First/second cusp lattices
are always generated by (mu^4,lambda); third cusp lattices by
(mu,lambda^ell), with ell the indicated part. Thus the complete
peripheral profile depends only on the two integer partitions.

### Covering multiplicity and the fixed-profile count

A rooted plane tree with s edges determines a transitive pair P,Q by
its cyclic orders at the two vertex colours. Root the first colour at
the initial vertex of the distinguished root edge. Conversely a pair
whose incidence graph is a tree, with a distinguished edge, determines
this rooted plane tree. There are C_s=(1/(s+1))binom(2s,s) rooted plane
trees. An unrooted pair class has at most s such roots. Isomorphisms of
the corresponding K_(4,4) covers must use the same sheet permutation at
all eight base vertices, because every edge of T_0 has identity
matching. They are therefore exactly simultaneous conjugations of
P,Q. Passing from conjugacy in Q'=F_9 to conjugacy in C_4*C_4 merges
at most sixteen classes. Even allowing a further factor two for a
global orientation convention, the number is at least

    C_s/(32s)

genuinely sphere-fillable subgroup conjugacy classes of degree 16s.
There is no factor for a chosen filling history in this count.

At most p(s)^2 complete cusp profiles occur, where p(s) is the integer
partition number. The elementary estimate p(s)=exp(o(s)) is enough:
record multiplicities of parts <=sqrt(s), then the at most sqrt(s)
larger parts, using O(sqrt(s) log(s+1)) bits. Some ONE complete cusp
profile therefore has at least

    C_s/(32s p(s)^2) = exp(s log 4-o(s))

such subgroup classes and the same linear-cost sphere filling bound.
This is an exponential positive family, not the requested
superexponential lower bound.

### What the unused wrapping rectangles can change

For general transitive P,Q the seven short nonwrapping rectangle
relators are a triangular free-factor basis in F_9. Killing all their
one-sheet elevations reduces the subgroup to the corresponding
index-s subgroup of F(P,Q). The remaining peripheral images are the
elevations of P,Q and (PQ)^(-1), with repeated copies. Killing all of
them yields the fundamental group of the closed oriented surface
obtained by capping the bipartite ribbon graph B. Its genus is

    gamma = 1 - (c(P)+c(Q)+c(PQ)-s)/2.

This can be seen directly by gluing one disk to each P-cycle, each
Q-cycle and each PQ-face, with the s sheet strips between them. Its
Euler characteristic is c(P)+c(Q)+c(PQ)-s. In particular this is an
actual quotient killing every full peripheral subgroup, so it survives
every Dehn filling of the exterior. Positive ribbon genus cannot be
removed by choosing different slopes or by using the spare wrapping
rectangles. The planar non-tree case gamma=0 passes this algebraic
test and has additional face disks available. The [planar-map filling proof](opposite-borromean-voltages-and-planar-dessin-sphere-fillings.md) gives the additional geometric cancellations for that entire genus-zero case. The two-corner source therefore identifies a
concrete planar direction for enlargement, rather than permitting
unrestricted nonplanar permutation pairs.

## Independent geometric audit (routing)

The specified closed-braid chart supplies the literal four sphere
crossings, so the Bass--Serre itinerary is geometric rather than a
freely reduced word. The punctured-sphere vertex pieces and the count
Y = #^(1+d/2)(S^2 x S^1) follow from their actual sphere gluing graph.
The cyclic family has the stated upstairs tree and a genuine
geometrically triangular system of selected attaching curves.

A 2-handle attaching circle meeting its paired 1-handle belt sphere
once gives a 1/2 cancellation; later curves avoid that 1-handle, so no
slides of them are required. The integer framing does not obstruct
such a once-over cancellation. Only the original handle attachment
needs to be triangulated, not any intermediate Kirby diagrams.

The peripheral length accounting also passes. The third meridian acts
trivially in Q, so an elevation of length ell has a genuine integral
parallel longitude carried by O(ell) lifted cells. The sum is bounded
by the literal 4d itinerary length. This confirms the all-size cyclic
sphere subclass and its linear mesh budget, with no extra entropy
claim.
