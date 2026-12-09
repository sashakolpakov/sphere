# Combining residual components with return-cycle propagation

This is a conditional counting theorem on a fixed three-colour anchor.
It combines the residual-component argument of locate with the
[return-length certificate](reversing-the-sphere-clock.md). It does not
assert a uniform exponential bound for all sphere triangulations.

Let c_0,c_1,c_2 be fixed bijections from q named black rows to q named
white rows. For a completion D, put P_a=c_a^{-1}D and present G(D) by
one generator x_i per black row and one positive cyclic word for every
cycle of each P_a. Assume H_1(G(D); Q)=0. In particular this applies to
sphere completions on the universal planar anchor. Locate independently
reviewed the combined decoder and the bit accounting below.

## Residual components and their meaning

For a known partial matching eta on B, trace an edge of colour a from
an unused black row. On reaching an exposed white row, follow eta
backwards to its exposed black mate and continue along colour a.
The path ends at an unused white row. These paths give a bijection e_a
between the unused shores. Closed alternating components with no unused
port play no role. Let R(eta) be the bipartite graph of the three e_a.
Every component has equally many black and white vertices.

For the true completion D, the permutations e_a^{-1}D are obtained from
the original P_a by deleting the exposed rows from each cycle. Their
cycle presentation is exactly G(D) with the exposed generators killed.
For each component C of R introduce a free generator h_C. Send

    x_i -> h_{C(i)}^{-1} h_{C(D(i))}.

Successive factors telescope along every residual return: e_a connects
D(i) to its next black row. If D(i) belonged to a different component
from i, this map would give an infinite-order coordinate difference in
the free abelian group on the component names, contradicting the
rational homology assumption. Thus every allowed D pairs
within the components of R. This is already a homological restriction;
it is not exclusive to simply connected completions.

Revealing a true pair removes its two vertices and smooths their three
coloured edges. Since the removed vertices lie in the same component,
different components never merge. No planarity of the smoothed graph
or of its associated surface is assumed.

There is also an exact description using the completed input. Define a
graph Gamma(D) on the original black rows, making each original P_a
cycle a clique. Contract the true D pairs inside the components of R.
The remaining coloured permutations are the first-return permutations
just described. Their orbits therefore give exactly the components of
Gamma(D)[unused rows]. In particular, two different current components
cannot contain unknown members of the same original return cycle.

## A combined information cost

Consider histories using two operations:

1. Seed a currently unknown row with its actual white partner.
2. Infer the only unknown arrow of an original return cycle.

The second operation carries its original colour and full cycle length.
For each seed, let m be the number of black rows in its current residual
component. Define the cost of the history to be

    H = sum_over_seeds log m.

Known fixed template pairs may be preloaded before the history starts.
Let H(D) be the minimum over valid histories ending with the complete
matching. Then the number of such completions with H(D) <= h is at most

    exp(O(q) + 2h).

If the allowed preloaded partial matchings instead range over a
decoder-known family of size K, multiply this bound by K. Locations and
partners of those partial matchings must be included in that family.

Here is a complete code. For every nonseed row store its witnessing
colour and original cycle length; mark each seed with a fourth colour
symbol and length zero. Preloaded known rows receive that same zero
annotation and are skipped by the decoder. A return can witness only its last unknown row,
so these lengths sum to at most 3q. Two bits per colour and unary lengths
with terminators take at most 6q bits in total.

Always work in the residual component whose smallest black label is
least. Within it exhaust all ready annotated rows, taking the least
label when there is a choice. The backward path of known arrows in a
row's stored colour is ready exactly when it has stored_length - 1
arrows. Closing it gives the row's partner, as in the original reverse
certificate. If no annotated row is ready, encode a seed's black row
and white destination by their indices in this component's two sorted
shores. Each costs at most ceil(log_2 m) bits. Update the residual graph
and continue until all rows are known. Invalid codes are rejected.

This canonical component order loses no existence of a certificate at
the claimed cost. Once two components separate, subsequent smoothings
are confined to their own components. No return has unknown members
in both. Operations in separate components can consequently be
reordered to finish the canonical component first, without changing
the component sizes seen inside either one. Inferring an annotated row
earlier is safe and can only refine later components. If an already
inferred row had been scheduled for seeding, omit that seed and use
its actual inference as its annotation. Each original return still
witnesses at most one row. These observations put any valid history in
the stated form with no increase of H.

The decoder determines every forced operation and every field length.
It does not receive a q!-sized firing-order table. The complete bit
length is at most

    6q + 2 sum_seeds ceil(log_2 m)
       <= 8q + 2H/log 2.

Counting binary strings up to that length proves the bound. One may
fix any valid minimum-cost certificate per completion; distinct
completions have different decodable strings.

## What remains for an exponential sphere bound

The periodic universal anchor has q=O(N) and contains a recoverable
representative of every N-tetrahedron sphere. Thus one representative
per input with H(D)=O(q), possibly after a known seed family of size
exp(O(q)), would prove an exponential upper bound. That assertion is
not proved here.

The combined criterion avoids two defects of its separate ingredients.
A long return can keep the component graph connected while short
returns force its rows. Conversely, genuine component splits can make
many seeds cheap even when their number is linear. A raw lower bound
for only the seed count or only the component elimination cost does
not refute this combined criterion.
