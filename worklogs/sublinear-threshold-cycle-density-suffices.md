# The remaining cycle-density criterion after the polynomial cutoff

Use either independent sampling law in
[the polynomial-threshold theorem](polynomial-owner-threshold-on-random-balanced-priorities.md).
Here B=2^h, n=(3h+2)B, and the uniform sample space has logarithmic
cardinality Omega(n log h). Write beta_h(k) for the cycle rank of the
actual globally weighted owner graph retaining edges of weight at least
k. All ranks and weights are those of the full program, including
queries outside an individual construction interval.

A sufficient remaining estimate is

    for every fixed epsilon>0,
    E beta_h(ceil(h^epsilon)) = o(n).

This is a cycle-DENSITY condition. It allows many gates to have polynomial
weight and does not require an individual subpolynomial gate bound.
Convergence beta_h(ceil(h^epsilon))/n -> 0 in probability also suffices:
these nonnegative ratios have an absolute upper bound, so their means
then tend to zero.

## From this condition to a subentropy geometric cost

Let L be the logarithmic maximum-forest rejection cost. There are O(n)
occupied edges and every card supports an unqueried target, so every
edge weight is at most n. Consequently L=O(n log(2+n)) for every input.
The independently audited polynomial-threshold theorem gives an event
E_h of probability at least 1-n^(-2) on which beta_h(k)=0 for k>C h^3.
The expected contribution to L from its complement is therefore at most
O(log(2+n)/n), negligible on the n log h scale.

Fix epsilon>0. On E_h split the defining integral at
k=ceil(h^epsilon). Below k the integrand's cycle-rank factor is O(n).
Above k it is at most beta_h(k), and vanishes above C h^3. Thus

    E L <= O(epsilon n log h + n)
           + O(log h) E beta_h(ceil(h^epsilon))
           + O(log(2+n)/n).

The constant multiplying the first term is independent of epsilon.
The proposed cycle-density condition implies

    limsup_h E L / (n log h) <= C_0 epsilon.

Since this holds for every fixed epsilon>0, E L=o(n log h).
Markov's inequality retains at least half of the uniform sample space
with L at most twice its mean. Its logarithmic cardinality is still
Omega(n log h), while the established sphere construction uses
N=O(n+L)=o(n log h) tetrahedra on this subfamily.

The existing geometric inverse has only exponential marking ambiguity
in N. Dividing by that factor loses o(n log h) bits. Pigeonholing the
at most O(n log n) possible tetrahedron counts loses only O(log n)
further bits. Hence this condition would give actual uncoloured sphere
families whose logarithmic multiplicity per tetrahedron tends to
infinity, rather than merely an improved bound on programs.

No estimate establishing the displayed cycle-density condition is proved
here. The purpose of this reduction is to identify the quantitative gap
left by the now proved polynomial cutoff. Controlling all gate widths,
or summing a detailed bound at every threshold, is unnecessary if the
actual cycle ranks satisfy this weaker criterion.

## Independent review

The clock agent checked the constants in the integral split, the
exceptional-input contribution O(log n/n), and the implication from
convergence in probability using the uniform O(n) cycle-rank bound.
It also checked the Markov selection and the loss from finite markings
and size pigeonholing against the existing geometric inverse. This
confirms the sufficiency implication; the required cycle-density
estimate remains unproved.
