# The clock entropy requires many independent row registrations

Let B=2^h and n=Bh. Suppose a proposed realization of a subfamily of the fixed-forest clocks gives at least exp(c n log h) distinct crystallization graphs with at most Cn native vertices, for constants c,C>0. The same conclusion below applies after an exp(O(n)) inverse ambiguity or a fixed finite palette has been forgotten. This is a comparison between the established clock entropy and the upper registration theorem, not a claim that the missing realization has been built.

Let p be the number of opposite columns meeting at least three rows in a chosen colour pair. The [odd-run upper certificate](odd-run-row-bootstrap-certificate.md) bounds the graphs with p<=P by

    exp(O(n)) P!.

Summing over the possible native sizes and p costs only another exp(O(n)) factor. Since P<=O(n), log P<=O(h). Hence if P=o(B log h), this class has logarithmic count o(n log h). More quantitatively, taking P=epsilon B log h for sufficiently small fixed epsilon makes its logarithmic count less than (c/2)n log h for all sufficiently large h. Its fraction of the proposed exp(c n log h) family is then exponentially small on the n log h scale.

The same assertion holds with the minimum seed size r of the stronger laminar odd-run bootstrap in place of p. If every graph in the family admitted a decoder-known initial seed family with only exp(O(n)) members, the complete row decoder would give merely exp(O(n)) graphs, contradicting the assumed clock count.

Thus a successful linear-size realization cannot put its whole combinatorial ambiguity into a few branching returns merely by allowing those returns to meet many opposite rows. It must retain many genuinely independent row registrations, or otherwise evade the stated certificate hypotheses. The criterion concerns actual opposite-return supports and seed certificates. It must not be substituted with the valence of an unrelated pole, the number of parallel AT rails, or an unaudited identification of those objects.
