# Independent all-or-none retirement at frozen births

Keep the sentinel spine, last-common and first-off-spine landmarks, and all inherited spinal designations from [the sparse policy](sparse-sentinel-cohort-retirement.md). At each new frozen lineage, reveal its current ordinary structural child slots first. Then toss an independent Bernoulli coin of parameter p, with 0<p<1/2. On success designate every ordinary child, on failure none. Each designated child still requests its usual child anchor on its first traversal. The coin changes no already frozen lineage. Local native payloads remain outside the ordinary structural list.

This is a proposed randomized routing policy with a proved expected landmark budget, not a proved traffic bound. It uses the same legal first-hit operations and the same forward archive hypotheses as the sparse policy.

Let d_i be the number of ordinary children at birth i, X_i its coin, L their total, and S the number of requested internal landmarks. The pathwise sentinel accounting gives

    L = sum_i d_i <= 2S + 12n,
    S <= 10n + sum_i X_i d_i.

There are at most 10n frozen births, and each d_i is determined before X_i is revealed. Conditional expectation, with zero terms after the last birth if needed, therefore gives

    E sum_i X_i d_i = p E L,
    E S <= (10+12p)n / (1−2p).

All quantities are integrable without an unproved stopping assumption: the native per-target occurrence bound gives a deterministic O(n²) bound on all requested path landmarks. The expectation identity is valid for every fixed input ordering; averaging over an input distribution is optional. L and the number of fixed archive cells consequently also have linear expectations, with a constant depending on p.

Every outgoing ordinary edge of a marked frozen lineage remains pending until its own first traversal, when its cohort is detached from that parent. Thus a marked lineage never develops an ordinary unprotected continuation by consuming other designated children. Deleting these pending edges gives actual separated components. The present tree is nevertheless selected by earlier coins and queries. Its remaining unmarked edges cannot be treated as fresh independent percolation samples, and a geometric bound on its current depth does not follow from the birth coin alone.

## The logarithmic moment sufficient for counting

Let the ordinary input ordering be uniform on its factorial family, independently of the birth coins. Suppose a further argument proves

    E log(2+Q/n) = o(log n).

This is weaker than the sufficient mean-traffic estimate E Q=n^(1+o(1)). Set c_p=(10+12p)/(1−2p). Markov gives probability at most 1/4 that S>4c_p n. Choose a deterministic epsilon_n tending to zero with

    E log(2+Q/n) <= epsilon_n² log n.

The probability that log(2+Q/n)>epsilon_n log n is at most epsilon_n. Hence a positive constant of the joint mass has both a linear landmark budget and Q<=n^(1+epsilon_n). A subset of input permutations carrying that joint mass has at least the same constant fraction of the original permutation count, since the conditional coin probability of any one permutation is at most one. Choose one good coin realization per such permutation; the coins themselves are not counted as different spheres.

For these selected executions the bounded-multiplicity recursive repair gives O(n[1+epsilon_n log n]) tetrahedra, preserving the matching readout. This is o(n log n), so the fixed-palette loss would leave superexponential uncoloured sphere growth along a subsequence. The displayed logarithmic-moment estimate remains unproved; the linear expected landmark budget alone does not supply it.
