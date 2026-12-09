# The entropy margin for partial matching readout

Use the material hypotheses and multiplicity bound of
[the partial cycle-carrier inverse](subgroup-cores-and-partial-cycle-addresses-for-matchings.md).
There are at least m!/2 clean inputs, q distinct recovered matching
pairs, s recorded open directed cycle walks, and total recorded walk
length L. The output has at most N tetrahedra and a fixed finite palette
on its incidences. For 0 <= q <= m,

    log(m!/(m-q)!) = q log m + O(m),

uniformly in q. Indeed the difference from q log m is the sum of
log(1-j/m) for 0 <= j < q, and lies between log(m!)-m log m and zero.
Consequently, if s <= m and L=O(N), the number of distinct outputs of
size at most N has logarithm at least

    (q-s) log m - O(m+N).

The closed-walk phase allowance is at most
(L/(2m)) log(2m)=O(N), and the s log 2 term is O(m).
All constants are uniform when the incidence palette and extraction
rules are fixed. This is a lower bound on distinct uncoloured outputs
after paying the finite marking multiplicity, not just a count of
marked carriers.

Thus s=o(m) is unnecessary. A fixed positive linear margin q-s >= eta m
already retains factorial-scale entropy when N=o(m log m). More
generally the sufficient condition

    (q-s) log m / (m+N) -> infinity

allows an arbitrarily thin superexponential improvement. The recovered
pairs themselves need not be a fixed positive fraction if the margin
still meets this condition. This conclusion concerns counts up to the
given size; a statement for every exact size requires a separate
size-transfer argument.

For a concrete all-size relaxation of the retained data, keep every
matching edge but delete every third cycle edge, taking m divisible by
three. The remaining cycle pieces are 2m/3 directed paths of two edges,
so q=m and s=2m/3. Their cyclic order need not survive. The inequality
retains at least (m/3) log m-O(m+N) information. Equivalently, contracting
each three-vertex path gives a cubic bipartite graph with a fixed order
on its three ports; permuting the m/3 source blocks and the m/3 target
blocks costs at most ((m/3)!)^2. This is permission to discard global
cycle order in a proposed sphere construction. It does not itself give
a cheaper sphere realization or a filling estimate.

Root derived this sharpening directly from the already audited
partial-readout multiplicity; no sphere construction is assumed beyond
the material hypotheses in that inverse.
