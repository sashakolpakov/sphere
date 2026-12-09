# Wirtinger systems in the spotted-sphere certificate

There is a genuine linear positive compiler for classical knot diagrams.
There is also an automatic algebraic source of nontriangular normally
generating words. Their distinction is the simultaneous geometric end
matching, not the group quotient.

## Classical diagrams and geometric occurrence splitting

A classical c-crossing knot diagram has a geometric Wirtinger handle
structure with c one-handles and c crossing two-handles. One two-handle
cancels its three-handle, leaving c generators and c-1 relators for the
exterior. Meridional filling gives the actual three-sphere. The embedded
handle construction is described in
[Calegari, Chapter 0, pp. 20--21](https://math.uchicago.edu/~dannyc/books/3manifolds/3_manifolds_chapter_0.pdf#page=20).
Fixed crossing charts, product edge charts and coned projection regions
give total size O(c), since their total boundary length is linear.

One can retain the actual attaching curves while reducing their total
occurrence at each handle to three. If a product tube carries r passages,
replace it by r parallel product tubes, one passage per tube, and add
r-1 equality meridians between consecutive tubes. In each old foot disk
put the new spots at the old passage positions. Their old leads run
outward; the equality seams run between consecutive spots on the inner
side. They avoid all old leads. The original product transports this
order to the other foot, so the same consecutive seams close into
disjoint equality curves. Intermediate tubes have two equality germs.
The two-handle attachments cancel the r-1 extra one-handles, recovering
the old product relative to its exterior. All charts cost O(r).

Each new belt therefore meets its one old passage and at most two
equality curves. The balance of numbers of one- and two-handles is
preserved. This is a geometric stabilization, not a separate permutation
of the two occurrence orders. Routing and the two-bank construction
from the [sphere certificate](free-permutation-tangles-with-three-crossings-per-strand.md)
then retain the original knot diagram in linear size. Receipts
independently checked the inner-seam/outward-lead chart and its actual
product matching at the two feet.

## An automatic nontriangular source

Take a rooted tree on generators X. For each oriented edge u to v choose
an arbitrary word w_e and impose

    x_v = w_e x_u w_e inverse.

Add x_root=1. These |X| relators normally generate the free group:
whenever x_u is trivial its conjugate is trivial, regardless of the
letters in w_e. Propagation along the tree kills every generator. The
exponent columns are e_v-e_u and e_root, so their determinant is plus
or minus one. Thus both nonabelian normal generation and integral
homological independence are automatic.

For a single-letter conjugator l, insert the distinguished bridge b
between like-directed passages. The alternating trace is

    l, b inverse, u, l inverse, b, v inverse.

Its word is l u l inverse v inverse. Its arcs form the path
u--l--b--v on one bank and u--b--l--v on the other. The root meridian
has trace x_root b inverse. This is an explicit finite local bank
template. It becomes a sphere certificate only when all these arcs
embed simultaneously and their end orders match cyclically through
every tube, especially the high-degree bridge. Separate planar
drawings of the two banks do not supply that last condition.

For the first factorial candidate, take a path tree and distinct
single-letter conjugators. The Whitehead graph of a geometric diagram
has maximum degree four. The two signed spots of each under-generator
share a conjugating neighbour; the root has its meridian edge. Thus
every mate pair is at distance at most two. A planar map with O(|X|)
edges and boundedly many choices per short mate determines the entire
diagram, with finite role marks recovering the relation path and all
its labels. Only exponentially many of these named path assignments
can consequently be geometric. Ordinary occurrence splitting does not
repair a nonplanar original Whitehead graph: contracting its positive
and negative equality trees separately recovers that graph as a minor.
This is a filter on this specific source, not on general spheres.

## Normal generation and homology still do not imply a knot exterior

Put w=b a inverse and consider

    G = <a,b | b = w inverse a w>.

Adding a=1 makes the balanced presentation trivial, and its exponent
matrix is unimodular. Put x=b a inverse. The first relation becomes

    a x a inverse = x squared.

Under abelianization a maps to t and x to 1. The Fox derivative with
respect to x is t-2, and that with respect to a is zero. The Alexander
module is therefore Z[t,t inverse]/(t-2).

If these two relations formed the required disjoint geometric
certificate, attaching the conjugacy two-handle first would compress
the genus-two boundary nonseparatingly to a torus. Attaching the
meridian and a final ball would give S3. The intermediate manifold
would be a knot exterior, as the removed filling piece is a solid
torus. But knot Alexander polynomials are reciprocal up to a unit:
transpose the Seifert presentation matrix tV-V transpose. The
polynomial t-2 is not reciprocal. The Seifert-matrix presentation is
given in [Calegari's notes, p. 6](https://math.uchicago.edu/~dannyc/courses/heegaard_2020/floer_theory_notes.pdf#page=6).
This is a concrete geometric obstruction despite successful normal
generation and homology. Occurrence subdivisions preserving the
unfilled group do not remove it.

The positive remaining target is a rich high-multiplicity family of
the tree systems with a paid common bridge order, or a new geometric
slide that supplies it cheaply. Classical diagrams give that order
at linear crossing cost. Arbitrary ribbon or virtual Gauss data do
not give it merely by satisfying conjugacy relations.
