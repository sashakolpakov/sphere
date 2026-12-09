# Choosing the continuing rank bank by choosing the source endpoint

Keep the unused native sources in their original consecutive interval
on the working direction. At each write consume either its leftmost
or its rightmost remaining source and any chosen live target q.
The other sources stay together on one physical root daughter. With
the native order in which consuming the leftmost source keeps the
smaller ranks on that daughter, consuming the rightmost instead
keeps the larger ranks. The two end choices therefore implement
either rank-bank preference at each nonfinal step.

Use the [ordered ribbon-tree slit](ordered-owner-gaps-and-cartesian-corridors.md).
Include the future native source and target page germs as ordered
leaves when reading its contour. The source interval is consecutive,
and the target leaves occupy their unchanged order on the remainder
of the contour. Slitting the selected path from s to q separates
the two complementary contour intervals. Every off-path component
and each uncut terminal payload sector lands on the bank of its
own interval. If s is the first source then the remaining sources
are on the interval from s through the other sources to the
smaller targets before q. If s is the last source, the interval
containing the remaining sources instead goes through the larger
targets and around to the first source. No reversal of the
meridian traversal is needed. These are two choices of the actual
native source being consumed.

The ordered-bank update retains each off-path list in its original
orientation and joins the two bank lists at their entrance, where
the old s germ was removed. Reading around the new source corner
concatenates the two original intervals with only s and q removed.
Equivalently the component met at any old divergence occupies the
same contiguous range of surviving leaves as before; the two
ordered sequences on the banks meet at the two ends of the old
cut. Forward interval attachment inside each bank splices consecutive
path pieces in that bank's order. Header peels insert their target
slots in the old header angle. None opens the unused source sector.
Thus the same cyclic ordering, source contiguity and two target
orders are available on the next write. As usual the single
unopened tip aperture stays on its own root or nonroot daughter.
The source choice places no requirement that it be the source
daughter.

The native matching records the individual source--target pairs.
For a sequence of length k, give at most one bit per step selecting
the source end, with the last step forced. The complete chronology
is recovered from these bits: take that indexed endpoint of the
current interval and read its matched target from the sphere.
The allowed fibre factor is at most 2^k, including adaptive
policies where the bit depends on the target about to be queried.
Alternatively a fixed two-ended source order is supplied in
advance. All local fan, chord and header costs are unchanged.

The [occurrence-level replay](verify_two_ended_source_banks.py)
uses the source ends L,R,L,R,R,L,R,L at eight writes. At each
stage it compares every surviving target's actual path to the
two-bank model with the selected continuing side, before and after
header normalization. The sphere, untouched source and target
ports and all eight terminal matching records pass in the final
372-cell example.

This gives the physical option of retaining the rank bank with
greater pending mass, preserving another prescribed target on the
continuing side, or using one fixed phase. It does not bound future
lookup traffic under any of these choices. Even a wrapper born on
a global light side can later shrink around an old child whose
support was already elsewhere in a larger union.

## Exact optimal traffic of the bare two-ended rule

Fix the first target at rank zero and retain the empty rank side at
the working root on that first write. For this section use ordinary
b-only two-bank endpoint detachment without interior anchors, median
consolidations, new groups or other imports. Either source end can
be used independently at every later write. There are (k−1)!
possible target orders.

After the first write the complete remaining native gap is on a
childless root child. Every occupied native payload stays on a leaf.
Indeed a later newborn far copy of the empty-payload working root
only carries structural children, and the two copies of an old
childless native terminal have only their respective native gaps.
No other list receives new children. At an access q both nonempty
residual gaps of its own terminal are direct root children. For
every *other* current native gap its old path is retained on its
rank bank. Its depth stays unchanged on the continuing bank, and
increases by exactly one on the far bank because the latter has
the extra root-far direction. This assertion also covers a gap
in the same old root subtree as q: its route diverges strictly
before the childless selected terminal, and its entire path on
the corresponding forward bank survives.

Put one account on each current native gap. Charge one unit to
each gap on the far side of a query other than the gap being
queried. Pay its account on its very next query, delete it, and
start both surviving daughter accounts at zero. The query paying
the account has depth exactly one plus that balance. Every account
is eventually paid, and the initial rank zero had depth zero.
At time t after the first write let m_t be the number of current
gaps, i_t the selected gap's index in ascending rank, and j_t the
number of other gaps on the chosen far side. Then

    sum of all lookup depths = k−1 + sum_t j_t,
    j_t is either i_t−1 or m_t−i_t.

These are numbers of native gap slots, independent of how many
unspent keys each contains. The order of the queried slots, and
hence the list of ranks i_t,m_t, depends only on the target
permutation. The optimal two-ended choice can consequently attain
the smaller term on every write simultaneously.

For a converse encode the ordered Cartesian tree of native targets
in O(k) bits. It determines the next target within each available
gap. Encode the source-end schedule in k bits and give all the
nonnegative j_t. Knowing the active native gaps in sorted order,
the decoder takes the (j_t+1)-st gap from the specified far end
and reads its Cartesian root. Thus even allowing optimal offline
adaptive choices, the number of target permutations admitting a
depth sum at most q is at most

    exp(O(k)) binom(q+k,k).

The stars-and-bars bound counts the skip vectors, including their
unused slack. Its logarithm is O(k[1+log(1+q/k)]). For example
the proportion of uniform target permutations above a sufficiently
small positive multiple of k² in optimal depth sum tends to one:
use binom(q+k,k)≤[e(1+q/k)]^k and compare with (k−1)!.
This all-input obstruction is at the same scale as the Jensen
ordinary-row upper bound for the bare routing. It does not lower
bound minimum mesh size or apply to median gathering, which can
put other live targets under a native terminal.

Root independently reviewed the source-contour argument and the
endpoint-bit inverse, read the occurrence checker and replayed it to
the reported 372-cell sphere and full native matching. Root also
audited the separate bare-policy accounting: charges stay on a native
gap until its next query, whose two daughter gaps restart at depth
one. Given the Cartesian shape, end bits and skip counts, the selected
native gap and its next target are determined at every step. This
justifies the stated stars-and-bars fibre bound in its no-imports,
no-internal-anchors scope. Neither audit supplies a traffic estimate
for the policies with median imports.
