# Every cyclic packet order has a normally generating interval witness

In the [two-interval-order wheel](two-interval-orders-in-the-eight-word-wheel.md), fix an arbitrary target label order \(0,1,\ldots,k-1\) and an arbitrary source list \(u=(0,u_1,\ldots,u_{k-1})\) of the same labels. There are positive integer widths giving a passing wheel for exactly that matching. The marked first return goes backwards through the target starts, the slot permutation is a full cycle, and the marked arc words form a free basis. This is a construction at every size.

For each label \(a\), set
\[
 w_a=1+\sum_{b>a,\ b\text{ occurs before }a\text{ in }u} w_b.
\]
Use \(w_a\) in both occurrences of label \(a\). Start the source at the numerical origin and the target at site \(-1\) modulo the total width \(N=\sum_a w_a\). These data suffice without any length search. The width equals one plus the number of nonempty decreasing subsequences of the suffix \((u_1,\ldots,u_{k-1})\); in particular it is at most \(2^{k-1}\).

### A positive substitution at a common cut

Suppose some target cut \(h\) is also the source start of the target label \(a\) just before \(h\). Let \(b\ne a\) be its current source successor. Linearize the circle at \(h\). Insert \(w_b\) sites just before \(h\), at the end of this linear list. Extend the target interval for \(a\) by these new sites, leaving all its starts and all old target starts unchanged. In the source absorb the old interval for \(b\) into \(a\), then place \(b\) on the new sites. The new source circular order swaps adjacent \(a,b\), and the new width of \(a\) is \(w_a+w_b\).

Every old slot outside the old \(b\)-interval follows its old transition. From that interval the new translation first enters the inserted sites, then follows the old translation of \(b\) to the old target. No new target start intervenes. Thus a full slot orbit stays full, and the circular order in which it hits target starts stays unchanged. Every old arc word undergoes the same substitution \(t_b\mapsto t_at_b\); the other letters are fixed. This is an automorphism of the free group. The common cut of \(a\) remains available after the move. Other old source starts persist except the start that belonged to \(b\).

### Scheduling the moves

Start with unit widths, target origin \(-1\), and source list \((0,1,\ldots,k-1)\). The slot permutation is the backward numerical rotation, each target arc consists of one letter, and the source start of each \(a\) is the target cut just after \(a\). Process the labels \(a=k-1,k-2,\ldots,1\) in this order. When \(a\) is reached, the greater labels form a suffix in their desired relative order. Slide \(a\) right across exactly the initial part of that suffix which precedes it in \(u\). In each step the preceding substitution applies. The source start of the current winner \(a\) is still its original target cut because \(a\) has never been moved as a loser. Every loser is a label that has finished its own turn as a winner.

This is insertion sort of the source list into its prescribed order. The eventual width of each loser \(b\) had already been established when \(a\) passed it. The recurrence therefore gives exactly the final widths, and every marked word tuple is a free basis. Label 0 never moves or changes width, so its source start stays immediately after the target interval of label 0, giving the claimed target origin. The recurrence counts a singleton subsequence ending in \(a\), and each longer decreasing subsequence ending there is obtained by appending \(a\) to one ending at an earlier, larger \(b\). This proves the width formula.

For a uniformly random suffix of length \(n=k-1\), the mean width is \(\sum_{j=0}^n\binom{n}{j}/j!\le e^{2\sqrt n}\). Indeed each \(j\)-set of positions is decreasing with probability \(1/j!\), and the series is bounded by \(\sum_j (\sqrt n)^{2j}/(j!)^2\le(e^{\sqrt n})^2\). Thus at least half of all normalized orders have width at most \(2e^{2\sqrt{k-1}}\).

The cost also counts all inversions. More explicitly, the number of possible suffix orders of length \(n\) with at most \(T\) inversions is at most \(\binom{n+T}{n}\), by their inversion sequences. Consequently this particular all-order substitution schedule cannot itself give an unbounded log count per width. Shorter witnesses for the same orders are possible, as the six-packet interval check demonstrates.
