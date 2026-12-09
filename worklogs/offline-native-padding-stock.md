# A fixed initial padding profile can retain the clock entropy

This is a counting lemma for an initializer, not a construction of blank reference guards.

The clean/dirty packet family has n=Bh original-scale data and O(n) coarse operations. Suppose a geometric scheduling rule can serve every operation by taking at most a fixed number of fresh dummy triples from an original fine gap that is still accessible at that operation. Suppose it never uses the interior of a new connector as though it had an original passive page. Such a rule makes at most Cn requests in total. The need for a particular original gap can depend on the full future program.

There are O(n) original gaps, including a fixed number of side locations at each data unit. A padding profile specifies how many dummy triples, and which of finitely many local types in their stack order, are inserted in each gap at the start. Profiles with total stock at most Cn number at most

    binomial(C'n + Cn, C'n) times K^(Cn) = exp(O(n)),

where C'n bounds the number of original locations and K the type alphabet. This is the stars-and-bars count followed by the words of local types. A large demand at one location is allowed; a uniform bound per location is unnecessary.

Assign each valid program one sufficient profile by any fixed selection rule. Pigeonholing the exp((1/36+o(1))n log h) valid programs by their exp(O(n)) possible profiles leaves one fixed initial profile supporting exp((1/36+o(1))n log h) programs. Thus offline stock allocation need not encode the variable clock at the expensive n log h scale. Its total original passive initialization cost is linear if each dummy triple and its pages have bounded size.

Adding empty stock does not alter the data widths used in the packet counting lemma. The material operation must, however, keep the chosen data units and their private neighbours intact until their designated cuts. The supply proof must identify an actual accessible original flank for every request and show that consumption exposes the remaining stock in the necessary order. Merely counting requests does not prove those geometric statements.

The same argument allows total stock O(a(h)n), at exp(O(a(h)n)) profile loss and that initialization cost. It is still within the lower-bound budget when a(h)=o(log h).

Finally, a padded vertex can lie on a retained original data-reference strand even though it is not counted as a data slot. This lemma does not make such a vertex receipt-only. The missing initializer or replacement source gate in the [conditional lower assembly](receipt-only-initializer-and-clock-lower-bound.md) must address that separately.
