# Distinct uncoloured simplicial spheres at one size for each dipole genus

Every certified rooted paired order has a marked sphere table with
12g+4 tetrahedra. There is a fixed integer B such that any collection
of distinct such orders at the same genus gives at least its cardinality
in pairwise nonisomorphic uncoloured honest simplicial three-spheres
with exactly B(12g+4) tetrahedra. Root and colour markings are encoded
in the uncoloured complexes themselves. The integer B is uniform in g.

In particular write c_g for the coefficients of (1+x^4)/(1-x-x^5).
The [separator construction and its audit](audit-of-second-bank-separator-composition.md)
give at least c_g such uncoloured spheres at this common size. Their
number grows at least as a constant times 1.3247179...^g. No numerical
growth rate at the unenlarged 12g+4 size is claimed. The same encoding
works for any later collection of certified orders whatever its growth.

## Converting the flag marks to a fixed facet palette

Take three barycentric subdivisions of the marked input face table.
The second gives an honest simplicial complex; the third ensures
every vertex of the resulting K has at least five neighbours. Indeed
a vertex coming from an old edge sees both endpoints and at least
three triangle cofaces, an old face or tetrahedron sees at least six
proper subfaces, and an old vertex sees at least four incident edges
and an incident triangle. K has 24^3 times the input tetrahedron count.

All native information can be copied as fixed-alphabet incidence marks:
whether each interface is inside an old tetrahedron, the old face
colour on interfaces between tetrahedra, their old vertex colours
when needed, the black/white sides, retained input slots and their
root and shore. Joining across the marked internal interfaces recovers
the old tetrahedra, and their marked boundary interfaces reconstruct
the native table; taking first returns recovers the rooted dipole.
No insertion histories or unbounded names are needed. Encode the
finite local incidence tuple on each facet with a single facet colour:
properly colour the square of the tetrahedron dual with at most 17
colours. Each facet can now index its four sides by its neighbours'
distinct auxiliary colours, and hence name every subface of itself.
Include its own auxiliary colour and its whole local marked tuple in
its palette entry. The palette size P is an absolute constant. This
preliminary device is also used in the [expansion construction](expanding-sphere-enrichment.md).

## A uniform-size uncoloured tetrahedron decoration

For a facet with palette entry i in {1,...,P}, stellarly subdivide it
once at an interior centre. In two distinct child tetrahedra stack
chains of lengths i and 2P+1-i, respectively. In a chain, subdivide
the current tetrahedron at an interior point and take as next tetrahedron
any child containing the most recently created point. Each of the four
children does so. No face of the original tetrahedron is subdivided.
There are m=2P+2 new vertices in each original facet and every
stellar subdivision adds three tetrahedra. Thus B=24^3 (1+3m)
works for every input, with no variation across palette entries.

Recover K by repeatedly undoing degree-four vertex subdivisions.
No vertex of K ever has degree four in this process, since all K edges
remain. Each nonempty chain has a degree-four tip. An earlier centre
on that chain has an additional neighbour as long as its immediate
successor remains. The central vertex of the gadget similarly has a
surviving neighbour from every nonempty branch. Thus the peels remove
exactly the chain tips, then the central vertices, and end at K. Peels
in distinct branches or facets commute. Tracking the corresponding
tetrahedron replacements localizes the original interior of each
facet. Its first centre is the unique new vertex adjacent to all four
original corners. Its four child regions have retained triangular
interfaces and contain, apart from this first centre, respectively
0,0,i,2P+1-i interior vertices. The smaller nonzero count recovers i.
Hence any simplicial isomorphism of the decorated outputs induces
an isomorphism of their recovered facet-coloured complexes and their
rooted input orders. Choices of auxiliary colours or branch locations
may be made on representatives. Outputs chosen for different orders
remain nonisomorphic. Stellar subdivision preserves the original S³.

Independent audit: the peeling core and colour readout are intrinsic,
not just recoverable from a supplied stacking history. Inductively every
remaining branch is an initial segment of its original chain. Its only
degree-four vertex is its tip; the first centre is eligible only after
both branches disappear. Original K vertices retain all their K edges.
Thus all currently eligible vertices are in disjoint tetrahedron
interiors, their peels commute, and every peeling order leaves the same
old vertex set and the same K. In the original decorated output, the
retained two-skeleton of K separates the old facet interiors. Within
each such region the unique centre adjacent to all four boundary
corners identifies its six retained cone triangles and hence its four
child regions. No ordering of the four corners or of those regions is
needed: the smaller positive region count is exactly i, since the
other positive count is at least P+1. Consequently even an isomorphism
that permutes the tetrahedron corners must preserve its decoded colour.
