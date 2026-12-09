# A conditional delayed decoder for the two cap banks

The private-ear construction currently identifies one cap cheaply with its witness Q. On the other bank, the old UVB cap page and the UBQ ear are separated by the long working fan, even after the [clean-front insertion](clean-front-behind-a-protected-seam.md). The following inverse would avoid a material path across that fan. Its geometric order and persistence hypotheses have not yet been proved for the whole construction.

## The order-transfer principle

Suppose two lists of q marked points lie in two disjoint arcs of a circle and are paired by q disjoint chords in the disk. Their pairing is determined by their orders: if two pairs disagree with the opposite-order correspondence, their endpoints alternate around the circle, forcing the two chords to cross. Origins and directions add at most a polynomial number of readings if the lists are supplied cyclically rather than linearly.

The [noncrossing forest trace](noncrossing-recovery-of-spatial-switches.md) supplies such seam pairings when distinct physical rail circles are merged along a forest. In the proposed application, one member of each pair is a dormant cap port on a UVB page, and the other is the corresponding Q port. The intended working fine interval is one arc of the rail link. All dormant cap ports should lie on its complementary arc. A clean-front substitution can replace a short interval containing one Q port by a marked guard location, preserving the order and noncrossing pairing, provided no other retained port lies in that substituted interval.

At a forced next temporal split, the selected guard order is recorded at its fresh archive edge. The old rail's outside cap order can survive on the old hub's rail: in the open-strip replacement the old fine-link interval is replaced by the two-edge end-cap path, whereas all exterior rail sectors are kept. This is an actual relative-boundary fact for a single unmodified old strip. Its applicability after all spatial surgeries and front insertions still requires the precise physical-edge checks.

## Why a further split of the guard need not destroy the inverse

Assume that every original base slot has a red reference path, with fixed separators, and every source reconnection becomes a four-port switch once its two cap arcs are paired. At the next forced cut, an older Q-to-guard branch and the new T-to-guard archive edge may end at different true copies of that guard. If the correct later switch pairings have already been recovered, smoothing them restores the original red slot component containing both copies. The two incidences can then be compared on that restored component; equality of their true vertices in the final triangulation is unnecessary.

Decode the temporal levels backwards. At a given level, the already reconstructed descendant switches identify which current archive entries represent the older Q guards. Their ordered list, compared with the old dormant-cap list, determines the older cap pairing by the preceding order principle. Then perform the corresponding reference smoothings and continue upwards.

This is a conditional combinatorial decoder. It assumes:

* one cheap retained incidence from each Q to its live cap and one to its designated guard;
* the two persistent order lists and their opposite-order matching property;
* later changes are precisely represented by the surviving reference switches, so smoothing them restores those guard associations;
* the archive graph, separators, switch cores and clock incidences survive all later operations.

The old Q-to-guard branch need not itself be a red reference edge: its endpoint must meet a surviving vertex of the appropriate red slot component after the later smoothing.

## Counting the auxiliary choices

For a depth-h binary temporal program with B=2^h and n=Theta(Bh), there are O(B) temporal nodes. Assume the terminal level has O(B) unpaired cap records, as it does when only boundedly many spatial packets remain at each terminal prefix. Guessing all terminal pairings costs at most exp(O(B log B)). The physical archive vertices and old rail IDs can be assigned to all temporal nodes in N^O(B) ways, including roots and directions. Any remaining origins of the ordered lists cost at most this same amount. At a proposed output size N polynomially bounded in n, log N=O(h), so all these costs are exp(O(n)). No independent permutation of the q caps at every internal node is paid: those pairings are recovered from the two orders.

The choices of local four-port smoothings cost a further 3^O(n), by the [switch-network inverse](private-switch-witness-inverse.md), and are absorbed in the same exponential ambiguity.

After all switch smoothings, an original red slot contains both the live and the gap copies of its consumed station. The old temporal archive incidence T--x_gap then reads the query height of that original slot. Thus the final inverse can use the clock of the original source slots. It need not assume that every geometric spatial gap was itself the particular sibling pair in the ordinary complementary matching decoder. A [free-level/forced-seam program](free-levels-and-forced-spatial-seams.md) is one possible input family, if its prescribed guards and its clock inverse are materialized.

The count explains why such a delayed inverse would retain superexponential input entropy. It does not establish the required order transfer, source paths, cap marks, or indefinitely reusable relative charts. In particular a cyclic order on abstract labels cannot substitute for a surviving physical rail-link order.

## A scheduling gap in the free/forced proposal

Forcing the next temporal split at all guards created by a free spatial level only registers that free level's events. The forced level's own spatial mergers can create new unpaired source events. The following free level is allowed to cut at data stations, so it does not automatically archive those new guards. The alternating free/forced program therefore does not yet satisfy the hypothesis that every nonterminal event receives its next order list. Calling the last forced level terminal does not address the intervening forced levels.

A repair must provide an inverse for those cleanup events too, or prove that they do not modify any retained reference, or alter the geometric/combinatorial program to register old guards together with free data cuts. Non-toggle coarse checkpoints in an open temporal split are one candidate. Their two adjacent coarse intervals use the same child class. They do create archive incidences, but restoring a common live strip while retaining those incidences is a separate local chart problem. No such restoration is assumed here.

The [bounded-port reference inverse](bounded-port-reference-network-inverse.md) allows base and guard/archive tracks at one station once the actual event banks have been paired. It does not repair this scheduling gap by itself.
