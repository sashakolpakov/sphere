# Many complementary cuts with a small logarithmic mass drop

The [synchronized input construction](complementary-packet-cuts.md)
gives a direct version of the proposed discrete-potential analogy.
This calculation uses no external interval algorithm. It is an input
potential; converting its drop into geometric cost is a separate problem.

There are B=2^h base packets, each with h uncut native middle gaps.
At height j, put r=h-j+1. Each paired decision consumes two packets
with r gaps. Choosing positions k and r+1-k deletes one gap from each
and produces two packets, each with r-1 gaps. There are exactly B/2
decisions at that height, with r independent options at each decision.

For the current packets take

    Phi = sum_packets log(1 + number of uncut gaps).

A single decision has the exact, choice-independent drop

    Delta Phi = 2 log((r+1)/r).

The number of packets remains B after a complete level. Consequently

    Phi_initial - Phi_final
      = B sum_{r=1}^h log((r+1)/r)
      = B log(h+1).

This can equally be written as the elementary continuous integral

    B integral_0^h du/(1+u).

The independent decision entropy is instead

    log(number of data words) = (B/2) sum_{r=1}^h log r
                             = (B/2) log(h!).

The full input has n=5Bh queries and linear ordinary traffic. Thus its
logarithmic choice count is of order n log h, while this mass potential
has total drop of order n log h/h. The data-only decoder proves that
the choices really remain distinct; the small drop is not obtained by
forgetting them.

## The exact geometric gap

The native pool construction currently prices splits and joins by
logarithms of their smaller exposed sides. That is a different quantity
from Delta Phi. Equal output gap counts do not identify their actual
mirror faces or produce a coherent common opposite cone. Nor does the
small formal drop prove a cheap simultaneous replacement of both
outputs. The marked exterior, owner entrances, reference order and all
future lookup interfaces must survive such a replacement.

A uniform amortized charge O(1)+O(Delta Phi) per paired decision would
give O(Bh) tetrahedra, but much less would suffice. If a justified
geometric implementation has total size

    O(Bh + B sum_{r=1}^h f(r)),

then the needed thin superexponential gain follows whenever

    sum_{r=1}^h f(r) = o(h log h).

For example, an amortized O(1+log log(r+2)) charge would give
O(Bh[1+log log(h+2)]) tetrahedra against logarithmic input count
Theta(Bh log h). The finite marking/decoding cost is already included
in the native counting framework. No such paired geometric charge is
established by this potential calculation.
