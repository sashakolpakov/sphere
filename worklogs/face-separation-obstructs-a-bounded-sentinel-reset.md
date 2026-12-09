# A separated sentinel frontier cannot be reset by boundedly many insertions

This is an obstruction to one specific repair of the positive
[reciprocal star batch](star-sentinel-first-bank-and-reciprocal-two-handle-spheres.md).
It is not an obstruction to arbitrary relative-ball replacements, a different
sentinel dictionary, or sphere completions in general.

Keep the physical old slots of three permutations A,B,D and put

    U=A^{-1}D,    V=B^{-1}D,    Q=B^{-1}A=VU^{-1}.

Assume the three-colour residue (1,A,B) is a connected sphere. An elementary
insertion adds a fresh slot z after a,b,d in A,B,D respectively. Thus

    U'=(a z) U (d z),
    Q'=(b z) Q (a z).

We allow all insertions that keep the ordinary residues planar; the argument
does not impose the additional cofacial conditions for U or V. In particular,
joining two different V-residue components is allowed when it is legal.

## The retained Q partition only refines

The union of the A and B permutation edges stays connected: each old edge is
either unchanged or replaced by a path through z. Both c(A) and c(B) are
unchanged. The Euler characteristic of the (1,A,B) residue is

    c(A)+c(B)+c(Q)-number_of_slots.

Keeping this connected residue a sphere therefore requires
c(Q')=c(Q)+1. Equivalently, the two cut positions a,b belong to one old Q
cycle and the operation splits that cycle. No two old Q cycles are joined.
It follows inductively that the Q-cycle partition restricted to any retained
set of old physical slots can only refine.

This conclusion continues to hold for insertions on either shore or for a
sequence that joins other ordinary-residue components. It requires keeping
the connected anchor and retaining the old slots; it is not asserted after
dipole cancellations that erase or transfer those slots.

## Each insertion changes at most two old sentinel sockets

For a retained sentinel s, its socket direction is the actual old slot

    q_s=U(s).

In U'=(a z)U(d z), an old outgoing edge can change only at d or at
U^{-1}(a). There are therefore at most two old sentinels whose U-successor
changes in one insertion, including all coincidences among these positions.

Suppose n retained sentinel sockets initially occupy Q cycles with
populations n_1,...,n_h. After t further insertions at most 2t sentinels have
had their socket changed at any time. Every other sentinel still has its
original q_s. Sockets unchanged from different original Q cycles can never
lie together in a final Q cycle, by the preceding refinement statement.
Consequently, making all n actual sockets belong to one final Q cycle
requires

    2t >= n-max_i(n_i).                                      (1)

The estimate permits the touched sockets to move arbitrarily and even to
return to their old direction. It does not rely on word labels, rank drops,
or the final group being trivial.

## Application to the reciprocal two-handle sphere

Choose two sentinel positions i,j, with r and s unused sentinels on the two
open cyclic intervals between them. After the two certified terminal cuts,
the used socket directions form a new Q two-cycle. The r and s other socket
directions lie in the two different remaining daughter Q cycles. They are
still distinct physical U-successors of the unchanged unused sentinels.

Thus restoring one common Q face for all UNUSED sentinels by further legal
one-slot insertions takes at least

    min(r,s)/2

insertions. A balanced pair of addresses has a linear reset cost in the
number of unused sites. In particular, allowing a bounded number of legal
V-component joins after this particular two-cut batch cannot give a uniform
reset.

This leaves two substantive escape routes open: change the two-handle
compression before it separates the unused sockets, or supply an actual
relative geometric replacement that does more than these insertions while
preserving a paid intrinsic sentinel dictionary. Merely renaming the new
socket direction is not such a replacement.

## Independent review

Routing independently checked the argument. Connected anchor planarity
forces the Q-cycle increase even in the a=b conjugation case; the old
successor changes are confined to d and U^{-1}(a). Thus (1) does not need
any restriction on the V-component joins. The review does not extend the
claim to dipole transfers or arbitrary relative-ball exchanges.
