# Trivalent triangular compressions reduce to two original edge-cut systems

Assume the involutive source in
[the two-refinement reduction](triangular-insertions-as-two-refinements-of-a-one-face-map.md)
has an original one-face map H of maximum vertex degree three. On n=2e
darts its edge involution is pi, vertex rotation rho=R pi and face order R.
Allow arbitrary sequences of triple-cofacial triangular insertions, meaning
the three same-cycle conditions of
[the insertion lemma](one-slot-insertion-as-a-boundary-compression.md).

Then the original inputs that admit a successful such sequence form a family
of size at most C^n, for an absolute C. The proof concerns this operation
class, not arbitrary extensions of the source. In particular it does not
assert that an arbitrary sphere extension can be replaced by these moves.

## The local reduction retains actual face orders

The previous reduction preserves the original signed edge set and describes
each shore by vertex splits of H. Its current active vertex degrees remain
at most three. Every nontrivial split of a reduced vertex word therefore
isolates one of its incident darts x. The isolated word kills that edge
generator; the complementary word then adds nothing beyond the old word.
Here retained or active is a shorewise geometric notion: an edge killed on
the other shore is still retained here until this shore isolates it too.
Such a cut is recorded even if its relation is already globally redundant.

There is an exact ribbon-map model of this operation. Let X=pi(x).
Immediately after the split, (x,X) is a pendant edge, since its x endpoint
has degree one. Prune that edge and its leaf vertex. The new vertex
permutation is exactly the old vertex permutation with x,X deleted. Indeed
splitting a cyclic word to isolate x and subsequently deleting x has the
same effect on the other letters as just deleting x; delete X at its other
endpoint too. This includes a loop at the old vertex: after the split it
is an ordinary pendant edge. Thus the result is literally H minus that
original edge, with the inherited ribbon rotations.

No cap projection is being assumed. Maintain the following invariant on
each shore before performing these conceptual prunings: all discarded
original edges form a forest, each component meeting the retained active
map in at most one vertex. A newly isolated edge is pendant, so adding it
preserves this invariant. A later vertex split can separate a component
of that forest or split its unique attachment; it cannot create a cycle
or an attachment to two active vertices. The u-singleton edges erased in
the previous reduction are also actual pendant edges. Pruning these trees
only deletes excursions from a face boundary. Every nonempty face keeps
its cyclic order of retained original dart flags.

Now consider an insertion which changes the retained active vertex word.
Both of its reduced pieces are nonempty, one being x. Its nonempty face
count increases by one: the insertion splits one delta-face, and the
subsequent pendant prunings do not change that count. No new empty
component can contain either nonempty piece. After pruning (x,X), the
active map is the old active map minus that edge. Ordinary ribbon edge
deletion increases the face count by one exactly when the two edge sides
belong to the same old face (including the bridge case). Consequently x
and X belong to one actual current active face.

An insertion with no change to the retained active partition only cuts
inside the discarded trees or splits off an empty component. It does not
reorder or separate the retained flags of a nonempty face. It supplies no
new effective generator relation. Thus such steps need not be recorded in
the active edge-cut description.

## Two noncrossing systems and a forest remainder

Each effective step is now deletion of an ORIGINAL edge whose two sides lie
on one current face. The current face is a subdisk of the initial R-face
obtained by the earlier edge cuts. Regluing these subdisks draws all the
chosen original edge pairs as disjoint chords in the original face disk.
Hence each shore supplies a noncrossing partial matching S_+ or S_- in
the fixed initial dart order R. A pair can occur on both shores.

Let K be the original edges not in S_+ union S_-. Each effective operation
only killed its edge generator, so the final group is exactly the vertex-word
group of H|K. Its abelianization has rank beta_1(H|K), since the exponent
matrix is the oriented graph incidence matrix. Conversely, if H|K is a
forest, leaf elimination kills all remaining generators. Therefore

    final group is trivial  iff  H|K is a forest.           (1)

In particular at least beta_1(H)=2g distinct original edges must be killed.
The two shore systems jointly register their actual endpoints; no ordinary
word-rank argument alone would give that registration.

## Exponential reconstruction of the input

Encode the two noncrossing partial matchings S_+,S_- on the n named R-flags.
Endpoint choices and the two chord systems have exp(O(n)) possibilities.
They reveal pi on the union of their endpoint sets. Let I be the remaining
dart set and let kappa agree with this known pi outside I and fix I.
The first return sigma of R kappa to I is now fixed.

For any completion pi_I of the unknown perfect matching on I, the vertex
rotation of H|K is

    rho_I = sigma pi_I.

This follows by starting at a retained dart, crossing its unknown paired
edge once, then following R and the already known deleted pairs until the
next retained dart. The face permutation of H|K is consequently sigma,
independent of the unknown completion.

If H|K is a forest, each component has exactly one face. The unknown pairs
must therefore lie within individual sigma-cycles and be noncrossing in
those cyclic orders. Their number is at most

    product_C Catalan(|C|/2) <= 2^|I|,

with zero choices if any required face length is odd. Empty I contributes
one completion. Multiplying this by the two shore codes proves C^n.

The counting proof permits all matchings at the final completion step, so
discarding completions whose original map is not trivalent only strengthens
the bound. What is essential is the trivalent local reduction that turned
every effective triangular compression into an original edge deletion.
