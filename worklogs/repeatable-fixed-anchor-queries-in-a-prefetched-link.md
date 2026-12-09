# A full link cache permits indefinitely many fixed-anchor queries

The full-cache construction in
[the antichain theorem](antichains-from-unrestricted-trees-in-a-sphere-link.md)
has a repeatable subprotocol. It does not require rebuilding the cache after
each query, or keeping its original central direction unsplit.

Suppose the current link of a nonsource pole p contains an embedded star
h*Q, where h is a nonsource true name different from p and the protected
index pole V, and Q consists of distinct source names. Slit that star at p.
This costs 2|Q| tetrahedra and creates a receipt w. Its link has one direction
to h and one to p, each adjacent to every chosen source direction. Fix one
source a in Q.

For any finite sequence c_1,...,c_R in Q minus {a}, there is a sequence of
bare tree slits at w with the following properties:

* Query i adds exactly four tetrahedra and creates an exact receipt for
  the source pair {a,c_i}.
* The entire link table of p stays unchanged throughout these queries.
* One physical w-a edge stays unsplit. Every physical w-h direction
  maintained for the lookup is adjacent to this same a direction.
* Every source in Q remains adjacent to at least one such h direction.
* The original physical h-a edge used at cache birth stays unsplit.

Thus the total cost after the supplied initial chart is

    2|Q| + 4R.

The assertion allows repeated targets. It does not assert that the final
unmarked sphere records their order or multiplicities.

## The physical-direction invariant

Initially the statements follow from the folded star contour in lk(w).
At a later step choose an actual h direction H adjacent to the desired
source direction C. By the invariant H is also adjacent to the distinguished
a direction A. The two actual link edges AH and HC form an embedded path.
Its three vertices have distinct true names a,h,c_i. Slit this path at w.

A and C are leaves of the selected tree, so each keeps one continuing
physical direction at w. The internal vertex H has its two complementary
angular sectors separated. The resulting directions H+ and H- each receive
one bank copy of the edge to A, using that same continuing A. They likewise
receive their bank edges to C. Every old off-path spoke at H belongs to one
of those two angular sectors and survives on the corresponding daughter.
All other h directions and their edges to A are untouched. The four
properties therefore hold again, even after either daughter has been used
many times.

This is a statement about the actual link, not the quotient graph obtained
by identifying equally named directions. Empty angular sectors cause no
problem: the two new cap banks supply their edges to the two endpoints.
Every selected opposite AH edge uses the same physical h-a edge as its
ancestor. That edge is not a radial edge from the working pole w, so it is
not split by these moves.

Both opened faces have true names w,h,a or w,h,c_i. They omit p and V.
The four new tetrahedra omit p and V as well. Hence both old link tables
remain literal, by
[multipole locality](multipole-link-locality-and-prefetch-measurements.md).
In particular p still has its original single w direction with spokes to
all of Q. Every old source-neighbour set survives. The fresh receipt's only
source neighbours are a and c_i, so no second selecting slit is needed.

The bare-slit theorem certifies S^3 at every step, starting from a sphere.
All true names in the new tetrahedra are distinct under the hypotheses
above. Its ordinary simplicial conversion and finite-colour accounting are
therefore the same as in the antichain theorem.

## What this supplies to a counting construction

For any nonempty target set C contained in Q minus {a}, perform one query
per c in C. The exact pair witnesses recover the family

    {{a,c}: c in C}

by the minimal-neighbourhood decoder, provided the other auxiliary receipts
are admissible supersets as in that theorem, or are distinguished by a
paid finite role. The prefetched set Q itself is a superset of every
requested pair. The case of repeated queries retains the same distinct
pair family under this decoder.

This is a genuine indefinitely reusable chart, but it is not a
superexponential source on its own: for fixed indexed Q and fixed a there
are only 2^(|Q|-1) distinct target sets. The free choices of the processing
order cannot be counted without another inverse. In particular the link
of the physical h-a rail receives new receipt occurrences at the currently
selected angular direction; the proof does not identify that circular
order with time order.

The preserved p chart is available for a subsequent operation. Spending
it may change the detailed link of w, since a new selected p-w-site face
contains w. No arbitrary change of fixed anchor, independent row reset,
or simultaneous family of full caches follows from the lemma. Those are
separate opportunities for an amortized construction.

## Independent check

The receipts agent independently checked the direction update: A remains
one direction, both split copies of H receive A, every untouched source
spoke belongs to a surviving sector, and the transverse h-a edge is
unchanged. Its
[physical edge-word verifier](verify_star_edge_link_words.py) then ran
80 repeated queries on 12 target columns. It checked this invariant after
every query, the exact receipt support of every column, one common
transverse h-a edge carrying all 80 receipts, and the unchanged V link.
The initial and terminal tables passed its independent native checks.
The experiment also confirms why the scope above matters: the common
column does not retain chronological receipt order.
