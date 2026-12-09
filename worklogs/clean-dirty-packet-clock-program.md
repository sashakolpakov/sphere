# An entropy-bearing packet program with prescribed seam levels

Let B=2^h. At depth d each prefix has m=B/2^d spatial packets on consecutive dyadic blocks in a named cyclic order. Initially each packet is an ordered word of 4h original data slots. A dirty packet designates its decomposition into two nonempty arms. Seam connectors and their guards contain no data.

**Clean node.** Put s=floor(h^(1/3)). In each packet of length r remove the data pivot at position floor((r+1)/2)+ξ. Give each consecutive quartet one common offset in [−s,s], independent over quartets and clean nodes. Fix all offsets to zero at the last two depths. With Lᵢ,Rᵢ the before and after words, output dirty packets (L₂ᵢ,L₂ᵢ₊₁) in child 0 and (R₂ᵢ,R₂ᵢ₊₁) in child 1. Parentheses show a packet's two designated arms.

**Dirty node.** Write the old packets as (F₀,F₁),(F₂,F₃),… . Prescribe every internal and interpacket seam as a toggle or boundary. From old packet pair 2i,2i+1 send (F₄ᵢ,F₄ᵢ₊₂) to child 0 and (F₄ᵢ₊₁,F₄ᵢ₊₃) to child 1. Declare child 0 dirty and child 1 clean. No data slot is consumed. Fixed cyclic shifts, reversals and child exchanges allow corresponding changes in the indexing convention.

The seam Sᵢ between Fᵢ and Fᵢ₊₁ has two empty fringe endpoints. Select the right endpoint at S₂ᵢ and the left at S₂ᵢ₊₁. The odd interval between them contains exactly F₂ᵢ₊₁. The complementary interval from S₂ᵢ₊₁ to S₂ᵢ₊₂ contains F₂ᵢ₊₂ and the two empty connectors. Both children therefore receive whole old data arms. Across the odd interval the immediate outside fine neighbours of its two selected stations are the unused left endpoint of S₂ᵢ and unused right endpoint of S₂ᵢ₊₁. A first-live shield joins precisely those two unused endpoints. This is a two-input to one-output supply of station positions. Material induction also requires the physical passive pages and source flanks at these positions.

## Width accounting across successive clean ancestors

After the first free split, each packet at a fixed temporal prefix consists of two intact halves formed by two different packets at its **most recent clean ancestor**. This holds immediately after that split. Each intervening dirty step selects an entire old arm from each of two disjoint predecessor packets and pairs them. Along a fixed temporal branch no predecessor packet contributes to two output packets. The assertion follows for arbitrarily long runs of prescribed splits.

A half from free packet i has width rᵢ/2 ± ξᵢ + bᵢ with bᵢ in [−1,0]. Thus the current width is the mean of its two last-free predecessor widths plus two signed offsets and rounding in [−2,0]. No additional rounding occurs during the intervening re-pairings. Unfold this integer recursion formally before requiring positivity. Source indices and signs are fixed by the program independently of the offsets.

At j earlier free generations, counting the nearest as zero, there are at most 2^(j+1) offset occurrences, each with absolute coefficient 2^(−j). Their spatial ancestors are disjoint. Each quartet variable occurs at most four times at that generation and different generations use independent variables. Cauchy–Schwarz within each group bounds the sum of squared collected coefficients by

    Σ_{j≥0} 4 · 2^(j+1) · 4^(−j) = 16.

The total rounding is between −2k and zero for k free ancestors, where k≤ceil(h/2) because no child of a clean node is clean. Starting with 4h, Hoeffding's inequality gives probability ≤2 exp(−c h²/s²) that the absolute linear offset part exceeds h/2 for any specified packet. The union bound over ≤B(h+1) packets succeeds with probability 1−o(1), since h²/s² grows as h^(4/3). All packet widths then lie in [2h,5h] and every free pivot is available. In particular both the clean child's data volume and the new half widths are of order h.

## Entropy and inverse

Let c_d denote the fraction of total depth-d packet weight B at clean nodes. Both children carry half their parent's packet weight. Clean nodes give no clean child and dirty nodes give one. Hence

    c₀=1,    c_{d+1}=(1−c_d)/2,
    c_d=1/3+(2/3)(−1/2)^d.

There are Bh/12+O(B) independently chosen quartet offsets over all but the last two depths. The valid code count is at least

    (1−o(1))(2s+1)^(Bh/12+O(B))
       = exp((1/36+o(1)) Bh log h).

Either of the following readings would suffice.

1. Given original ordered registers and clock depths of queried data slots, replay the tree. Earlier levels determine every surviving slot's packet at a given depth. Exactly one slot in each clean packet is queried there, determining its pivot. Dirty moves are prescribed and query no data. No terminal width measurement is required.
2. Given only clean-node width profiles, use quartet synchronization. After a free node's left split, descend once from its dirty child to its prescribed clean grandchild. From a quartet a,b,c,d the observed packet contains either LₐL𝚌 or L_bL_d, as fixed by the branch convention. Its length equals the sum of the two known rounded pivot centres minus two plus twice their common offset. Recover ξ and iterate. The last two depths have fixed offsets.

Naming B bases and O(B) temporal nodes costs exp(O(B log B))=exp(O(Bh)). Per-register cyclic origins and reflections fit this bound. These conclusions count the specified program. A sphere lower bound still requires its material slot clock or width-profile readout, recurring receipt-only source gates, complete native source reserves, and a bounded-cost treatment of the ends of open registers. A single successful spatial fold does not establish that realization.

## Independent root audit

Root independently derived and checked the free-ancestor recursion. At a fixed prefix every whole arm has the same most recent clean ancestor node. Prescribed steps re-pair these arms without splitting them, so their lengths acquire no rounding error during a long dirty run. At each earlier free generation the spatial predecessor packets are disjoint, bounding repeated uses of a quartet variable by four. The displayed squared-coefficient bound and the O(h) accumulated rounding therefore apply independently of the length of any prescribed run. With the h/2 deviation threshold, every formal width lies strictly inside the claimed interval for sufficiently large h, and every free half is nonempty.

The clean-weight recurrence counts quartet variables by packet weight, not by the number of temporal nodes. It gives Bh/12+O(B) variables after the two fixed terminal depths. The high-probability width event removes only an o(1) fraction of uniform codes, proving the stated entropy. Root checked both proposed readouts: queried-slot depths replay the deterministic dirty moves, while the clean grandchild of the left dirty child has a known pair of same-quartet left halves, whose total determines twice the offset.

This audits the combinatorial entropy family. It does not establish its material sphere realization. In particular initial blank guards must really be absent from the retained data-reference graph, and the native cyclic or open-end implementation must be supplied.

The later [independent-offset Gaussian count](gaussian-clock-entropy-and-cheap-fixed-forest.md) starts with 8h slots per base and improves the slot-depth-readable count to exp((1/3+o(1))Bh log h). It also fixes one original query forest with linear total logarithmic interval cost. The width-profile-only reading above continues to require quartet synchronization and is not asserted for that stronger family.
