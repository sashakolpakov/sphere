# Conditional assembly of the receipt clock lower bound

This note assembles the current counting argument and isolates its material hypotheses. It is not a proof of superexponential sphere growth.

Put B=2^h and n=Bh. The [clean/dirty packet program](clean-dirty-packet-clock-program.md) supplies

    exp((1/36+o(1)) n log h)

valid labelled programs with all data widths Theta(h). Clean nodes consume data pivots. Dirty nodes split only at the designated empty seam slots and re-pair whole old data arms. There are O(n) coarse gates over the full temporal tree and O(B) temporal nodes.

The independently audited [Gaussian strengthening](gaussian-clock-entropy-and-cheap-fixed-forest.md) now supplies exp((1/3+o(1))n log h) programs on one fixed original query forest, with sum_v log(1+L_v)=O(n). Here each base starts with 8h slots, offsets are independent per packet, and L_v is the original interval size at a query. The earlier quartet family and its width-profile readout remain valid; the stronger family uses slot depths or the base-and-prefix reading below.

## Material requirements

The initializer must provide the ordered original data reference registers and the native source pages, together with enough guard positions for each possible free birth. These guards must be absent from the retained data-reference strands that cross the later guard cuts. A label saying "guard" is not sufficient. The original data order and each data-to-time query incidence must be recoverable after undoing the marked reference switches.

There is now a weaker sufficient input: the [base identity and full temporal address](unordered-base-and-prefix-clock-readout.md) of each queried slot. Their relative order is forced by the temporal prefix tree; the fixed query profile supplies their absolute original positions. Consequently a separate ordered base-reference path is not required if these weaker material associations are retained. This does not remove the need for real incidences or for receipt-only guards along the chosen reference system.

At a clean cut, the ordinary marked spatial operations must retain those data-reference incidences and produce the ordinary first- or opposite-parity pending records, with two original guard endpoints as an empty connector slot. At a dirty cut, the only retained source at a selected guard is its pending receipt, apart from the newly installed temporal archive flag. The [native two-to-one move](two-receipt-first-live-spatial-fold.md), [reserved-slot custody](reserved-connector-source-custody.md) and [two birth-rail orders](two-rail-order-transfer.md) then apply. The two inward endpoints are spent and the two unselected outer endpoints become the new reserve. Opposite geometric folds create no further reference event for those receipt-only sources.

The actual open registers must supply both children with the prescribed data arms and preserve the bounded number of unpaired end ports. The inverse can charge O(1) exceptional associations per temporal node explicitly. This does not authorize discarding a data arm or assuming a missing boundary construction.

The established spatial kernels and ordinary source-page/temporal replacements have bounded cost per coarse gate. If a remaining initialization or guard correction has cost a(h) per relevant station or gate, including its finite-palette reference marks, assume a(h)>=1 and total cost O(a(h)n). All relative operations must preserve S³ as their existing templates do.

## The reference inverse once those requirements hold

At every dirty prefix the selected seam receipts are registered in their material order on the new archive. The older opposite banks retain their material birth-rail order. The noncrossing circle-merger order pairs them, up to cyclic origins and direction choices. The two bank arcs at a new paired cleanup restore two older receipts under one of a fixed number of bounded-port smoothings. This is backward induction in birth time, using the [bounded-port reference inverse](bounded-port-reference-network-inverse.md); no chronological permutation of all events is transmitted.

There are O(n) gate records. Their local roles and smoothing choices therefore cost O(n) bits. Naming the B base registers and O(B) temporal nodes, along with their bounded collection of rail roles, costs O(B log n)=O(n). The product of cyclic origin/direction choices fits the same bound. Terminal pending seam records are O(B), as are O(1)-per-node open-end exceptions. Even arbitrary associations among their surviving marked ports cost O(B log n)=O(n) bits. The ordinary interior paired records use their ordered inverse instead of this unrestricted association code.

After restoring the original data-to-time reference incidences, the depth of each queried original data slot replays the clean/dirty program. At a clean node exactly one such slot is queried in each packet; at a dirty node the move is prescribed. Hence this reading recovers every chosen offset. The alternative clean-node width-profile reading is also sufficient if supplied materially, but numerical widths must not be assumed readable solely from the existence of a geometric exit strip.

A fixed uncoloured sphere with N=O(a(h)n) tetrahedra has at most exp(O(N)) candidate finite-palette annotations on its flags. Together with the preceding inverse choices, the number of labelled programs producing that sphere is at most exp(O(a(h)n)). Thus the material hypotheses would give at least

    exp((1/36+o(1))n log h - O(a(h)n))

different uncoloured sphere types at sizes at most O(a(h)n). Pigeonholing by size loses only a polynomial factor. Consequently a(h)=o(log h) suffices for a superexponential lower bound; the logarithmic count per tetrahedron then diverges on the scale log h/a(h). A constant-cost realization gives the intended Omega(N log log N) logarithmic count along the resulting size sequence.

## What remains unproved

The native paired kernel, its inherited receipt sectors for both birth types, pooled guard-page reserve and the combinatorial program entropy have separate proofs and audits. The main new unresolved item is the genuine receipt-only initializer or a replacement guard gate that preserves the necessary base associations without creating an additional uncontrolled pending record. Merely routing through H_g fails because H_g is also split. The standard passive disk separates the two reference sides, and the asymmetric source-ear attempt does not resolve that daughter-incidence problem. An external or shared ordered reference carrier remains a possible alternative. The complete material reading and the proved ordinary open-end realization must still be checked against that final initializer and gate. None of these hypotheses is supplied by the entropy computation itself.

## Independent inverse review

The upper-bound agent independently checked this conditional counting deduction. Once both ordered lists have material membership at their known nodes and every nonterminal pending event reaches its prescribed dirty child, reverse processing of the known temporal tree restores the two old material receipts under bounded local smoothings. No factorial ordering of disjoint cores is required. The queried-slot-depth reading then uniquely replays the program. It also checked size pigeonholing and the annotation budget. More precisely, arbitrary marked endpoint addresses cost O(B log N); in the relevant a(h)=o(log h) regime this is O(Bh)=O(n).

The [fixed-stock pigeonhole](offline-native-padding-stock.md) shows that O(n) total offline padding requests can be provided by one common initial padding profile without losing the n log h entropy. Actual accessibility and receipt-only reference geometry are still required.

The ordinary [open-register parity pattern](open-packet-seams-and-last-receipt.md) now supplies every required real child arm and its interior seams without wraparound. The final unmatched old seam can use its RIGHT endpoint; root audited and verified the surviving Q--g--archive association for both old birth types. This resolves the open bookkeeping and that receipt boundary case within the present source chart. Its compatibility with any replacement blank-guard initializer still must be retained.

## A weaker grouped-register target and logarithmic local costs

For the stronger fixed-forest family let each queried slot retain only its full temporal address and its membership in a named group of at most K original bases. Assigning its exact base has at most K^Q possibilities. The preceding inverse, with Q=M+O(B) and M=n/3+O(B), then gives

    log(number of sphere types)
       >= M log(h/K) - O(n+N+B log N),

provided the stated material replacements and annotations exist at size N. For N=O(a(h)n), a(h)=o(log h), and 1<=K<=h, this is

    >= (n/3) log(h/K) - O(a(h)n).

In particular, at linear size it is enough to retain membership in groups of K<=h/g(h) bases for ANY g(h) tending to infinity with g(h)<=h. The remaining logarithmic count per tetrahedron would diverge at least on the scale log g(h). Thus the material register need not distinguish every individual base to preserve a thin superexponential margin. This is an information allowance, not a construction of those grouped registers.

The fixed interval forest also changes the sufficient geometric price. A valid initializer and query operation of total cost

    O(n + sum_v log(1+L_v))

would be linear on this one fixed family, even without a uniform constant cost per query. The same is true of a bounded multiple of this logarithmic budget plus the already linear coarse operations. A proposed exterior register must still prove that its actual interval costs are charged to these L_v; an unrelated mesh size or guard interval cannot be substituted.
