# Rolling age orders and the exact density of pair batches

Let W list g birth labels in their physical U packet order, and let
the V packet order be eta(W). The relative permutation on physical
positions is W^-1 eta W. All statements below concern this registered
packet order; they do not supply a geometric exchange move.

## The single age cycle has a genuine old-order relocation

For eta=(1,...,g), the relative permutations run through all g-cycles,
with exactly g lists W per output. Hence there are (g-1)! outputs.
When age c=g+1 is born, eta sends old g to c and new c to 1.
Consequently the old occurrence of 1 in the V list is replaced by c,
and 1 is inserted at the position corresponding to the new U packet.

At the packet-cycle level, first insert c into that V gap, obtaining
nu_ins. Then conjugate only this V permutation by s=(1 c):

    nu_new = s nu_ins s.

Taking first return after deleting c generally moves the old 1 to a
different V gap. It restores the old order only in the degenerate
adjacent placements. Thus the single-age construction is not an
ordinary paired-block insertion preserving the old V order. Its
relocation needs an actual geometric operation or a priced invariant.

## Pair births attain the sparse-order threshold exactly

At even stages g=2s instead use eta=(1 2)(3 4)...(2s-1 2s).
Introducing the next two ages leaves eta unchanged on every old age.
The two old packet orders are therefore restored by deleting the
new pair. The physical relative permutations are all fixed-point-free
involutions, numbering

    (2s)!/(2^s s!) = (2s-1)!!.

For a fixed physical matching sigma, consider birth orders in which
its matched pairs occur as consecutive batches. There are exactly
2^s s! such orders: order the s pairs and orient each pair. Conversely
every linear birth order determines one matching by its consecutive
pairs. These order sets partition S_(2s), giving the exact identity

    (2s-1)!! * 2^s s! = (2s)!.

Their density is 1/(2s-1)!!. Hence the earlier density inequality
sum_sigma |O(sigma)| <= (2s)! C^(2s) permits the ENTIRE factorial
matching source even if every one of these batch orders is viable.
There is no conflict with that inequality.

This differs from allowing every linear extension of s disjoint
two-element chains. Those orders may interleave pairs; there are
(2s)!/2^s of them, an exponentially large fraction of all orders.
The density corollary would then permit only exponentially many
sources. A positive joint two-handle batch must therefore retain its
actual joint-stage hypothesis; an intermediate sphere for arbitrary
interleavings cannot be inserted into the argument without proof.

No constant-cost geometric exchange, two-handle cancellation, or
persistent marked-port invariant is established here. The precise
positive target is a construction for the factorial matching class
which uses the two fresh handles together and preserves their two
registered physical addresses.
