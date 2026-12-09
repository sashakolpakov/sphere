# A continuous clock potential for actual far-star interfaces

This is a direct continuous-time version of the corrected birth-slot
combinatorics in [the child-inventory note](far-hub-child-inventories.md).
No interval-pairing algorithm is used. The statement concerns the complete
one-sided far star, with the standard root-only native initializer and a
uniform random permutation of the n ordinary targets.

## The exact continuation event

At a private hub's birth, list its occupied child cohorts in increasing order.
For adjacent cohorts A<B put a=|A| and b=min B. The first query from A makes a
new far child through this old hub precisely when it precedes the query of b.
If some larger key of B has already been queried, the lower residual of B
still lies to the right of A in that old copy. Its minimum remains b. When b
is queried, that residual disappears and the lower A copy has already been
separated from every still higher birth cohort. Queries below A carry A and
the surviving B part together; queries above B cannot separate them.

On continuation, the new child's least target is b. Assign that new birth
slot as the successor of the old slot B. An old slot has at most one
successor, supplied by the first query in its immediate previous birth slot.
Every new slot through an old private hub has this unique predecessor. A
slot born through a native b station instead starts a chain. Birth times
strictly increase along successors. Thus these are disjoint chains, with a
fixed least target on each chain. Their transfer pivots strictly increase
toward that target: a pivot in A is greater than the pivot at the older
hub's birth, and less than min B.

These chains also have a concrete lookup realization, proved in the
[active-spoke argument](far-hub-child-inventories.md#the-active-spokes-of-a-chain-lie-on-one-physical-path).
The live spokes of a chain occur consecutively, newest first, on the route
to its minimum, with just one occurrence of each spoke in the maintained
tree. Internal stations have no payload, their continuation is their
leftmost child, and another query can traverse only an initial segment.
Querying the minimum removes the entire chain from future lookup. This
does not identify its ambient tetrahedral neighborhood as a product ball:
the intervening material sectors still need to be accounted for.

Let S count all birth slots, B_0 the number born through native b stations,
and p the number of nonempty private-hub births. There are S-p adjacent pairs
and S-B_0 successful continuations. Consequently the number F of failed
continuations satisfies the deterministic identity

    F = B_0-p.

In particular the chains have B_0 roots and B_0 ends. There are O(n) roots:
root and terminal events cost at most two per query; a nonroot nonterminal
b event can be charged once to its selected structural child. Such children
originate at the continuing root, at most one per query, and can leave it
for nonroot history only once. Thus B_0<=3n for this initializer.

## Independent unit-rate clocks

Give every target an independent exponential clock of rate one and process
targets in increasing clock time. This gives the uniform query permutation.
Conditioned on any revealed prefix and its clock times, all remaining
residual clocks are again independent unit-rate exponentials: this follows
directly from P(T>s+t | T>s)=exp(-t) and independence.

When an adjacency A<B is born, run it until the first clock in A or the
clock of b=min B rings. If its birth time is tau and this stopping time is
sigma, then, conditional on that birth history,

    P(sigma-tau > t) = exp(-(a+1)t),
    E(sigma-tau) = integral_0^infinity exp(-(a+1)t) dt = 1/(a+1),
    P(failure) = P(T_b < min_{x in A} T_x) = 1/(a+1).

Other intervening queries do not end this clock interval. They are exactly
the outside or residual queries covered by the continuation argument.

Let Z(t) count the born adjacency intervals still active at time t. There
are finitely many births (indeed O(n^2) suffices), so summing the conditional
identities and interchanging a finite sum with the integral gives

    E integral_0^infinity Z(t) dt
       = E sum_{born adjacent pairs A<B} 1/(|A|+1)
       = E F = E(B_0-p) <= 3n.

This supplies a continuous potential on the actual adaptive process, with
an exact linear expected budget and all n! query orders present. It differs
from counting each opened interface once. A large left cohort gives a short
expected exposure, although its associated interface can still exist.

## The remaining geometric assertion

The currently proved [opened-spoke replacement](thickening-the-actually-opened-hub-spokes.md)
pays once per distinct opened spoke. It does not pay the clock exposure
above. Exponentially short time intervals do not themselves make a marked
triangular interface cheaper. A transfer to tetrahedra must construct shared
relative balls along the fixed-minimum chains, or give a separate finite
scale estimate for their marked boundaries. Neither a continuous integral
nor the O(n) chain-root count supplies that replacement automatically.

There is a useful finite-scale target. Write ell_c for the number of slots
in chain c. Its transfer pivots are upper records among subsequent queries
below its fixed minimum, starting at its root's birth. At each transfer the
virgin left cohort A is the highest pending interval below that minimum;
until its first hit, all outside queries below the minimum lie below A.
The next such interval after a transfer lies above the previous pivot.
The conditional uniform record bound is therefore
E(ell_c | its root birth)<=1+H_n. There are at most 3n online root births.
Pad their lengths with zeros to 3n places. Linearity followed by concavity
gives

    E S <= 3n(1+H_n),
    E sum_c log(1+ell_c)
       <= 3n log(1+ E S/(3n)) = O(n log log(n+2)).

Suppose a future relative chain replacement can make the fixed material,
row and interface overhead O(n+sum_c log(1+ell_c)), retaining bounded
physical multiplicity and at most a fixed polylogarithmic multiple of the
original Q active sectors. This is an unproved geometric hypothesis.
The established uniform E Q=O(n log^2(n+1)) and Markov's inequality would
then leave a constant fraction of all permutations with overhead
O(n log log n) and polylogarithmic traffic per key. The existing recursive
sector theorem would give O(n (log log n)^2) tetrahedra on that family.
Its factorial input entropy would be superexponential per tetrahedron by
the [costed counting criterion](costed-singularity-counting.md). Thus even
logarithmic cost per chain, rather than constant cost, would suffice.

The direct [two-block successor construction](descending-two-block-successor-balls.md)
shows that long histories can sometimes be internalized in shared relative
balls. Extending that geometry to enough of these chains is a concrete
remaining lower-bound task. No superexponential sphere count is concluded
from the clock identity alone.
