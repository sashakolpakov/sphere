# Global generator amalgamation: sphere certificate and exponential registration count

Identifying generators in copies of trivial presentations permits genuinely
global registrations. It is not automatically a graph of spaces whose
incidence graph must be a tree: all the presentation roses already share
their basepoint. Here is its geometric certificate and an exponential
registration bound for fixed module stock, with no multiplicity bound.
The degree-elimination argument below strengthens the initial bounded-degree
estimate. This does not bound arbitrary sphere diagrams.

## Arbitrary identifications preserve the algebra

Fix a finite stock of finite presentations of the trivial group. Take
copies, identify their generator names in arbitrary classes, and keep all
their relators. Identifications may reverse generator orientations. Every
resulting generator is trivial, since it is the image of a generator of
one of the original trivial presentations. The resulting group and its
integral abelianization are therefore trivial. The presentation need not
be balanced.

Suppose there is a genuine geometric realization: the generators are the
handles of an orientable handlebody H, and all relators are simultaneously
disjoint simple closed curves on its boundary, with their stated words
in the actual handle charts. If H has genus g, these curves span a rank-g
subspace of H1(boundary H): their images span H1(H), and disjoint curves
span an isotropic space of dimension at most g. A maximal independent
subcollection of g curves is a complete surface cut system. Cutting on
the remaining curves leaves only genus-zero surfaces.

Attach all the 2-handles and cap the resulting spherical boundary
components by balls. The closed orientable 3-manifold has the presented
trivial group, hence is S3. Redundant relators can create extra spherical
boundary components; they cause no difficulty.

If the simultaneous marked diagram has total size L, this construction
uses O(L) tetrahedra. Triangulate the spotted 0-handle, actual product
1-handles and relator collars; triangulate each 2-handle linearly in its
boundary chart, then cone each spherical boundary. Actual occurrence and
mate registrations are included in L. Separate planarity of pieces is
not being substituted for a simultaneous geometric realization.

## Full rank gives bounded mate witnesses

The Whitehead graph has spots x+ and x- for every generator. Each cyclic
turn from letter l to the next letter m is an edge from l to inverse(m).
Retain all physical parallel edges and loops.

**Lemma.** If the exponent matrix has full column rank over Q, the spots
x+ and x- belong to the same Whitehead component for every x.

Give each Whitehead component an arbitrary real potential phi and set
a_x = phi(x+) - phi(x-). Turn edges identify phi(l) with
phi(inverse(m)). The sum of the signed a_x around each relator is therefore
zero by telescoping. Full column rank forces every a_x to vanish. Since
the component potentials were arbitrary, each pair x+,x- is in the same
component. Repeated and negative letters cause no change to this proof.

For the fixed stock choose a uniform bound ell on these distances inside
the module graphs. After arbitrary generator identifications, their
witness paths remain paths, possibly with repeated vertices, in the full
Whitehead graph. Thus every final mate pair still has distance at most
ell. The decoder need not be given a module decomposition to use this fact.

## Count with bounded multiplicity

Let D be the largest number of local generator names identified to one
final generator, and a the largest occurrence count of one generator in
a stock module. Each final Whitehead spot has degree at most aD. For a
geometric realization the full graph has a plane chart. Count connected
charts, or include an actual O(L)-size planar connector chart when the
graph is disconnected. Allow finite role marks; a factorial list of
module names is not free additional data.

Connector edges, if used, are tagged auxiliary edges. All distances,
degrees and mate offsets refer to the original Whitehead subgraph and
its germs, not to those auxiliary edges.

There are exp(O(L)) rooted plane charts of size L. In a given chart a
spot has at most

    1 + aD + (aD)^2 + ... + (aD)^ell

possible mates. Choosing a candidate at every spot overcounts all valid
involutions, giving exp(O(L log(D+1))) tables. The reversing circular
correspondence at a paired degree-d spot has at most d offsets. Their
product costs exp(O(L)), since total degree is O(L). Following turns
through the known mate maps recovers the entire relator multicurve and
its finite markings.

Thus the number of geometric records produced by arbitrary global
generator amalgamation of this fixed stock is at most

    exp(O(L log(D+1))).

Constants depend only on the stock. Fixed D gives an exponential bound.
This counts the fully registered diagram, not only an abstract Whitehead
graph. Any source partition recoverable from it obeys the same bound.
Additional three-dimensional data not encoded by that diagram is outside
the assertion. No tree condition on the identifications was assumed.

## Descending degree removes the multiplicity hypothesis

The following improvement is due to the root agent. It counts the mating
table by deleting already decoded letters, retaining their actual turn
correspondences. Let ell now bound the mate distances in EVERY truncation
of a stock module obtained by deleting a subset of its generator names
from all its relators. Such a uniform bound exists: there are only finitely
many truncations. Each is still a trivial presentation on its remaining
names, so the full-rank lemma applies. In fact, triviality is unnecessary
for this part: deleting columns from a full-column-rank exponent matrix
leaves full column rank.

Root and number the original plane chart canonically. Repeatedly take the
first undecoded spot of maximum ORIGINAL degree d. In a valid realization
its mate has the same original degree. All pairs of larger degree and
some earlier pairs of equal degree have already been decoded, including
their actual reversing cyclic correspondences.

Splice turn edges through these known pairs. This means following a turn
edge into a known spot, crossing its recorded mate correspondence, then
following the next turn edge, until an undecoded endpoint is reached.
Chains containing only known spots close and are discarded. The result
is exactly the Whitehead multigraph of the raw cyclic relators after
deleting all known generator letters.

Do NOT freely reduce the words. A remaining occurrence is retained even
if deletion places inverse letters next to each other or leaves a
one-letter relator. Every undecoded spot therefore keeps its original
degree, with physical loop germs and parallel edges counted separately.
The residual graph has maximum degree at most d. Its new edges may cross
in the old plane drawing; planarity of this residual graph is neither
claimed nor used. The decoder knows its exact combinatorial table.

In every original module, deletion removes precisely those local names
whose identified final generator has already been decoded. Its truncated
word turns map into this residual graph. Thus the surviving mate of the
chosen spot has residual graph distance at most ell. There are at most
(d+1)^(ell+1) candidate spots, and at most d reversing cyclic offsets.
Choose the candidate and offset, record them, and continue. The ordering
of all choices is determined by the original chart and the previous
choices; no module labels or elimination history are supplied.

Summing the logarithm of this branching bound over mate pairs gives

    O(ell * sum_pairs log(1+d)) <= O(ell * sum_pairs d) = O(L).

The stock, and hence ell, is fixed. Together with the original plane-chart
code, this proves the unrestricted statement:

**Finite-stock theorem.** Arbitrary oriented generator identifications
among copies of a fixed finite stock of full-column-rank presentations
produce at most exp(O(L)) fully registered geometric diagrams of total
size L, with finite role marks. No bound on generator multiplicity is
needed. For trivial stock, every such diagram has the sphere certificate
given above.

The bound is on the geometric records after generator identifications.
Different unrecorded module decompositions of one record are not new
outputs. Any partition claimed to be recovered intrinsically from a
finite-marked output must pass through this same count.

The same proof has a useful uniform extension. Suppose every generator
is covered by a subset of the relators which involves at most k generators
and has full column rank on those generators. Blocks may overlap, their
words may be arbitrarily long, and their membership is an existential
certificate, not additional output data. After deleting known names, each
block still has full column rank and at most 2k Whitehead vertices. Its
mate witnesses have length at most 2k-1. Consequently the number of such
geometric records is exp(O(kL)), with an absolute constant for a fixed
finite marking palette. For fixed k this is exponential even without a
finite module stock. Oriented generator amalgamation of a full-rank block
preserves full rank on its identified variables, so the original source
is a special case. This extension does not count arbitrary externally
labelled choices of the block certificates.

## A factorial automatically trivial family

The module

    <x,y,z | xy, yz, xyz>

is trivial. Its Whitehead graph is the path

    x+ -- y- -- z+ -- x- -- y+ -- z-

with the first and last edges doubled. Every mate pair has distance three.

For even r, place r copies on an oriented cycle, identify y_i with
x_(i+1), and identify the z_i in an arbitrary fixed-point-free matching
of the r sites. Indices are modulo r. Each final generator uses exactly
two local names. There are 3r/2 generators, 3r relators and 7r occurrences;
the full Whitehead graph has maximum degree five. The group is trivial
for every matching, including crossing matchings.

Give each xyz relator a finite role and an initial occurrence, so its
three positions are distinguished. These relators identify the module
sites. Their first/second generator coincidences recover the oriented
site cycle; their third-position coincidences recover the matching.
Forgetting a root loses at most r choices. Hence there are at least

    (r-1)!! / r = exp((r/2) log r - O(r))

different finite-role presentation records. Every record has automatic
normal generation, an integral spanning exponent matrix and bounded
occurrences. Nevertheless only exp(O(r)) can admit simultaneous
geometric charts of O(r) size, by the bounded mate-witness count. This
is an all-size registration statement, not an extrapolation from samples.

## The remaining positive target

The sphere certificate is useful: a geometric realization of a global
module partition needs no further group test or balanced subpresentation.
The descending-degree count shows that a fixed finite stock cannot gain
entropy by arbitrary generator amalgamation, even with unbounded
multiplicity. Increasing the stock complexity can destroy the uniform
bound on truncated mate witnesses; local pieces without full-column-rank
exponent matrices can leave mate spots in different components. These
remain outside the theorem. So does extra material information not
recoverable from the registered geometric presentation. The
[wheel-hub organizers](partial-registration-at-the-wheel-hub.md) are
separate special cases of local registration constraints; their earlier
small-auxiliary code is not being used to prove this result.

The [joint-constellation theorem](../joint-constellation-passport-count.md)
has a separate tree and genus count for an actual running-intersection
graph of spaces. Its hypotheses must not be inferred merely from the
abstract pattern of the generator identifications used here.

## Independent receipts audit

Receipts checked the original sphere certificate, component-potential
lemma, bounded-degree code and factorial example. The telescoping identity
is exact; oriented identifications preserve witness paths. A disconnection
after cutting g independent curves would give a signed homology dependence,
so the overbalanced capping argument is valid. The example has 3r/2
generators, 7r occurrences, maximum spot degree five and the stated
finite-role matching inverse. That audit preceded the descending-degree
extension, which is separately stated above.

Receipts then independently stress-tested the descending-degree extension
and approved it. Raw cancellation pairs, one-letter words and physical
loop germs preserve the surviving degrees. The local truncated witnesses
survive oriented identifications, and the decoder needs neither module
labels nor a separately supplied order. Candidate and phase costs sum
to O(ell L). The remaining-target paragraph reflects this stronger result:
unbounded multiplicity of fixed stock is now covered.
