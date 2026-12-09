# Linear resource conflicts still permit a linear clock mask

The sparse clock family has q>=c n candidate positions, with h^q exp(-C_0 n) distinct clock records after fixing their complement. A material enrichment may require that two selected special sites never use the same elementary resource, or never be the two special inputs of one subsequent local gate. This need not destroy its entropy.

For each program P suppose there is a conflict graph on these SAME q candidate identities, with at most C_1 n edges. Its independence condition must be a proved sufficient condition for simultaneous enrichment. In particular, deleting an unselected enrichment must restore the ordinary site, and must not create a new unlisted conflict. No graph independence claim by itself supplies this geometric monotonicity.

Every such graph has an independent set of size at least

    q^2 / (q+2 C_1 n) >= c' n

for a constant c'>0. One elementary proof takes a random ordering of its vertices and retains every vertex preceding all its neighbours. This is an independent set of expected size sum_v 1/(deg(v)+1), which is at least q^2/(q+2|E|) by Cauchy–Schwarz. Choose a deterministic independent subset of one common integer size q'=floor(c'n).

There are at most 2^q possible masks. Pigeonhole the program family by this chosen mask; the surviving family still has h^q exp(-O(n)) members. Then fix all q-q' discarded clocks, at cost at most h^(q-q'). There remain at least

    h^q' exp(-O(n))

programs with one fixed linear-size compatible mask and a fixed complementary depth table. The conflict graph need not be common to this subfamily, and is not supplied to an inverse decoder as extra advice. Its role is only to establish that the fixed mask is geometrically allowed for every remaining program.

A bounded-arity resource used by at most R candidate sites contributes at most binom(R,2) conflict edges. Thus O(n) such resources give the required bound. Likewise, a linear total count of material contacts gives it when each contact creates only a bounded number of candidate conflicts. A high-valence rail allowing arbitrary many mutually competing partners is not one bounded-arity resource.

## The proposed asymmetric rerail

For the two-lane construction, a possible rule is that one specially modified incoming endpoint may be paired with an ordinary endpoint e, whose untouched pickup page registers the next shield's private AC rail. If this local rule is proved, if the only extra incompatibility is two special incoming endpoints at one such gate, and if all other continuation requirements are met, the graph has one edge per two-special gate. The all-level program has O(n) gates. The preceding lemma would therefore give a linear-size enrichment mask; there is no need to establish statistical independence of the selected clocks or to keep half of them by an unsupported probability claim.

This is a conditional scheduling reduction. It does not prove that e is physically ordinary, that the modified endpoint can reach the gate without a source page, that the source and working edge germs agree, or that the clock inverse reads the resulting attachment. Those are the local and recurrence obligations of the proposed geometric move.

The clock agent independently checked the random-order independent-set bound, the Cauchy–Schwarz estimate, and both pigeonhole steps. It confirmed that the final family has h^q' exp(-O(n)) records with a common mask, without requiring a common conflict graph. Its audit retains the geometric sufficiency under deletion and the full pairwise cost of high-valence competition as hypotheses.
