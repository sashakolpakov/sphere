# Partial same-bin forests suffice for a selector lower bound

Number m positions using the material source readout. Fix the first
g as distinct seeds, one per bin. There are exactly g^q assignments
to the other positions, where q=m-g. A completion may leave most
bin associations undecoded. Suppose its marked readout determines
a graph on the m positions with at most E candidate pairs. In
each realized assignment, require that the candidate edges whose
endpoints actually have equal bins contain a forest with r edges.
The inverse need not know which r edges these are.

For one fixed graph the number of assignments satisfying the
requirement is at most

    binom(E,r) g^(q-r).

In fact, enumerate its r-edge subsets. Discard those containing
a cycle or putting two different seeds in one component. In each
remaining forest there are m-r components, precisely g with
prescribed seed labels. The other q-r components can freely receive
labels. Distinct unanchored components may receive the same label.
This is an upper bound on the union over all choices of witnesses,
so multiple witness forests for one assignment present no difficulty.

Treat a bounded number of plausible source interpretations or graph
readouts by multiplying the bound by their number. Specifically, let
the maximum tetrahedron count be N and assume each unmarked output
permits at most exp(A N) graphs with their position readouts, with
A absolute and any roots or finite flags included. If at least
exp(-L) g^q assignments admit such a completion, the cumulative
unmarked count through N has logarithm at least

    r log g - log binom(E,r) - L - A N.

No averaging independence is needed. Each assignment only needs one
successful completion. The inequality also allows inputs having
selected physical associations which cannot individually be
authenticated from the final table. Their possible witnesses are
paid for by the binomial term.

For N<=C m+F(g), with C absolute and m taken large relative to
F(g)+g, it is enough to arrange E=O(m), L=O(m), and
(r/m) log g tending to infinity. A fixed positive fraction of
independent correct coincidences suffices; that fraction may also
tend to zero more slowly than 1/log g. More generally, the loss
for E>m is at most r log(eE/r). For example, r proportional to m
and a candidate list of size g/f(g) per position suffice if
f(g) tends to infinity. Here E must count actual candidate pairs
available to one output's decoder.

When the output already gives homogeneous components, there is no
witness-choice term. With u components free of seed positions the
fibre bound is g^u. In the forest formulation this corresponds to
r=q-u with one predetermined spanning forest. In particular one
may have linearly many readable components. The gain depends on the
number of independent equalities they certify, rather than a
requirement that all occurrences of one bin be coalesced. This
recovers the [full selector reduction](reusable-selector-direct-set-partition-reduction.md)
when u=0 and its marking convention holds. The estimate gives a
cumulative lower bound and an actual-size subsequence by pigeonhole.
It supplies no construction of candidate edges with the required
rank on a sufficiently rich set of assignments.

## Clock lookups before the corresponding free choice

In the fixed-query-forest clock family let Q=O(n) count the FREE
semantic depth coordinates of the chosen family, with at least
h^Q exp(-O(n)) distinct vectors on these coordinates. When a
complementary depth table has already been fixed, omit its slots
from Q, including any parent events with fixed depths. Partition
the h possible depths into g<=h bins of
size at most ceil(h/g). The following form permits a successful
set of reports to depend on the realized vector.

Assume every counted realization has p selected semantic slots and
p distinct physical report tokens. Each selected slot is associated
with its token by an output lookup **before** that slot's unknown
depth is required. This lookup may depend on earlier reconstructed
choices. Its total side information, together with finite masks
naming both sets, must fit exp(O(n+N)) possibilities. On the
physical tokens there must be an output-decodable list of at most
E candidate pairs containing r independent same-bin equalities.
Alternatively one may count exact output graphs given explicitly
priced annotations. These are hypotheses about the actual finished
object.

Give the selected semantic-slot mask and the exact unselected depths,
at a cost of at most 2^Q h^(Q-p). Give the physical token mask and
guess an r-edge witness forest from the candidates. Assign each of
its p-r components a bin, counting isolated selected tokens as
components. All these labels can be specified before replay. At
each selected slot perform its available lookup and choose one of
at most ceil(h/g) depths in the resulting token bin. Conditional
on the two masks, the witness and the other stated side information,
the fibre has size at most

    h^(Q-p) g^(p-r) ceil(h/g)^p <= h^Q 2^p / g^r.

The same bound applies when the masked queries are identified by
first replaying their parents, provided the bin lookup is available
in time to choose each query's depth. Thus the net gain after paying
for the guessed witness is again at least
r log g - log binom(E,r) - O(N+n). If only an exp(-L) fraction of
the nearly maximal family has such a realized mask, subtract L.
Fixing a phase-specific successful mask before the construction is
unnecessary for this deduction. A bound on success along observed
trajectories is still needed to apply it.

The existing [pending-register inverse](favorable-bank-clock-decoder.md)
can locate a first-pooling or interpacket source in its ordered
batch when its physical endpoint has the specified ordinary custody.
The [contact count](total-contacts-of-adjacent-live-tag-fringes.md)
limits how often active subarcs can be hit under its placement
hypothesis. Neither result lists the internal opposite banks
corresponding to the endpoints after future cuts. A candidate graph
on terminal sector occurrences therefore cannot yet be used here
as a graph on distinct semantically located report tokens.

## Independent counting review

Root independently checked the fibre estimate for 0<=r<=q. A
compatible witness forest has m-r components and cannot contain
two different seeds in one component. Hence exactly g components
have prescribed labels and q-r components remain free. Enumerating
witness edge subsets is an upper bound even when many witnesses
describe the same assignment, and already includes the choice of
which candidate associations are genuine. Root and finite-role
ambiguities must be included in the stated exp(A N) allowance.

For E=O(m), log binom(E,r)=O(m) uniformly, so a sublinear r is
sufficient whenever r log g/m tends to infinity at linear size.
For r>=c m and E<=C m g/f(g), the witness cost is at most
r log(eC g/(c f(g))). After subtraction the surviving gain is
at least r log f(g)-O(m), before the stated input and marking
losses. Thus even slowly diverging f(g) gives an unbounded rate
under those construction hypotheses. Candidate lists may be
computed from a small material object; the lemma does not charge
one tetrahedron per candidate. It does require a bounded number
of possible decoded lists per unmarked output as stated above.

The causal-clock multiplication was also checked: after the two
masks and forest are supplied, component bin labels are fixed
before replay, and each chosen coordinate contributes at most
ceil(h/g) branches when its source lookup becomes available.
The product bound does not assert that such before-choice
lookups or forests currently exist in the geometric construction.
