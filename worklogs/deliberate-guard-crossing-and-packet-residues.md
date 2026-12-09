# The arithmetic requirement for a deliberately crossed guard

This note isolates the remaining index condition in the widened pending
source construction. It does not assert a complete tagged sphere family.
The native source-stock checker is
[`verify_widened_pending_stock.py`](verify_widened_pending_stock.py).
Root independently replayed it to exit zero: both outgoing guards have
literal six-cell sources on the same physical AC rail as the first live
bridge, with the A and C spokes on the active sheets; its final 979-cell
triangulation is recognised as S3. This is a local stock certificate.

## The right endpoint

Use ordinary zero-based pairing. The first dirty pass consumes seams
S_(2k), S_(2k+1), giving pending reserve P_k. The spent endpoint a is
at the second seam. The widened source puts a new guard v at the RIGHT
end of P_k, beyond the old inert material and before the data site w.

Let j be the number of trailing one bits of k. The guard remains the
outer right endpoint whenever its reserve is the right input of a pool.
After j such pools, its reserve has index

    k' = floor(k / 2^j), which is even.

It is then the inward right endpoint of a LEFT input and is consumed as
the first source of that pool. Its outward data side belongs to the
opposite-live bank. The opposite join crosses the even arm F_(k').
In the ordinary grouping of its clean output, this is an interpacket
seam exactly when k'/2 is even. Equivalently, above the trailing ones
of k, the next two bits must be 00.

The pending-side H_v occurrence has the existing merge-forest inverse.
The interpacket condition permits the opposite-side occurrence to use
the decorated-leaf inverse in
[the pending-cohort note](pending-cohort-pairing-by-merge-forests.md).
It does not decode an arbitrary opposite seam internal to a clean
packet. The bounded passive association from each actual tag port to
its respective H_v bank and its later custody remain material premises.

## Short waiting does not imply a readable opposite bank

Among m reserve indices, at most m/2^J+1 have J or more trailing ones.
Summing over the O(B) relevant temporal nodes gives at most a constant
times Q/2^J+O(B) such events, when each index supports only a bounded
number of candidate records. Thus any fixed linear candidate mask
contains a linear submask with a uniformly bounded wait, for one fixed
sufficiently large J.

There is no corresponding conclusion for the extra interpacket bit.
For indices 0 through 2^s-1, apart from the two terminal bit patterns,
exactly half of the indices whose first zero has a higher bit have that
higher bit zero. A prescribed sparse mask can lie entirely in the
other half. The full-entropy estimate h^q exp(-O(n)) cannot by itself
rule this out: restricting every coordinate of an abstract h-ary clock
table to a specified half of its alphabet costs only q log 2=O(n).
This is a limitation of that counting inference, not a construction of
such a bad subfamily in the actual clock program.

## What a reflected module would change

For the reflected stock, suppose the deliberate guard is the LEFT
endpoint of P_k. It survives the trailing ZERO bits of k. At its first
consumption k' is odd, it is the inward left endpoint of a right input,
and the opposite join crosses even arm F_(k'+1). The interpacket
condition is

    k'+1 = 0 modulo 4.

These endpoint and seam formulas have been checked by the geometry
agent. They do not prove that both modules are available at a given
preassigned parent-to-leaf flank.

If both handed modules really were available at the SAME index k, their
arithmetic conditions together would fail only when the three low bits
are 010 or 101, apart from the bounded end cases. Indeed the right
module succeeds immediately on 00, the left on 11, the right succeeds
on 001, and the left on 110. This conditional three-quarter coverage
still does not force a linear intersection with an arbitrary sparse
mask. An actual further choice, a proved retry rule, or a direct count
of favorable clock records is needed.

Changing the dirty packet-pairing phase is not currently such a free
choice. It changes the subsequent semantic packet words and hence the
clock program. The independently proved clean geometric class bit
preserves those words; a new dirty phase would need its own coupling
or entropy proof.
