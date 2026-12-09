# Projecting gate populations to one construction interval

This note concerns actual paid-card counts in the full-successor rule.
It uses the exact upper-run population formula in
[upper-run populations](upper-run-populations-and-owner-transfers.md).
It does not replace the full threshold graph by the induced graph of a
projected word.

Let I be a consecutive interval of query ranks. For an occupied arrow
p -> q with p,q in I, write w_I(p,q) for the number of its transferred
physical b children which contain at least one still-unqueried target
y in I. Count a child once even if it supports several such targets.

Delete from the whole chronological word every query above max I.
In the remaining word replace each maximal nonempty block of queries
below min I by one new sentinel, assigning all sentinels distinct ranks
below I. Preserve the order of the queries in I. Their positions within
I are otherwise unchanged. Call this the reduced word. It has no
queries above I, so after assigning the sentinels their ranks it is an
ordinary permutation on its own query set.

For every p,q in I, its paid transfer weight in this reduced word equals
w_I(p,q) in the full word. Absent paid arrows have weight zero. This is
a numerical claim about these transfers; labels, all external-target
cards and the rest of the physical tree need not be preserved.

## Proof from the population and collector formula

Fix the query q in I. A paid upper-run population contributes to
w_I(p,q) precisely when at least one pending y in I lies above an
eligible pivot in that run and below the minimum of every later upper
run. Queries above max I can never be eligible for this y. Deleting
them leaves the division of the remaining eligible upper pivots by
lower queries unchanged. A run consisting only of deleted pivots has
no such population and cannot supersede an eligible pivot for y in I.
Adding or removing these empty runs therefore changes neither the
nonempty populations restricted to I nor their multiplicity.

All queries below min I lie below q. A maximal consecutive block of
them supplies a single separator between the remaining upper runs.
Replacing it by one sentinel preserves this separation. The formula
assigns a paid population to the largest lower query after its upper
run. If that largest query is a specified p in I, it remains p after
the replacement, because every sentinel is below every rank of I. If
there is no lower query in I after that run, its collector remains
outside I. The exceptional free population on the native gap and the
free root population are also unchanged: the virtual first run is
kept, and a trailing real upper run either keeps an eligible internal
pivot or has empty restricted population. Thus the exact one-child
per nonempty population formula proves the assertion.

## Size for the independent-leaf construction

Let I be the full rank interval of a height-d construction node X,
with R=2^d original leaves, inside a construction of height h. In the
word originally built at X there are exactly R increasing runs.
There are at most R-1 old run boundaries. Each ancestor level chooses
one additional gap in each original leaf of X; the total number of
such future gaps is R(h-d).

Any pair of consecutive entries of an original X run stays adjacent
in the full chronological word until an optional cut at that exact
original-leaf gap. Indeed a mandatory cut can only occur at an
existing descent, and the still-adjacent pair is increasing. A cut
outside X cannot split the pair. Once separated, all subsequent
insertions between that same pair occupy the same gap in the
projection to X. Hence outside queries can occur at at most

    (R-1) + R(h-d)

internal gaps of the projected X word, plus its two ends. After the
deletions and block replacements there are at most

    R(1+h-d)+1

sentinels. These are interruptions of X's actual word, not a count of
all increasing runs in the global word.

## The part of a threshold cycle this controls

For a cycle contained in I, let a be its least rank. Its two outgoing
cycle neighbours are the later rank successor q=a+1 and the earlier
time successor p>q. The established range lemma puts every target
carried by the arrow a -> q strictly between q and p. All these
targets therefore lie in I, and

    w_I(a,q) = w(a,q).

Consequently its heavy rank-side population can be computed using
the reduced word above. The higher-rank bypass can still depend on
other edges whose weights include targets outside I. No assertion
that the reduced word has the same threshold cycle rank is made.
In particular this projection alone does not bound the full
logarithmic cycle integral. Its purpose is to isolate the external
interruptions relevant to the already established minimum-rank test.

## Independent review

The clock agent independently checked the population correspondence,
including the virtual first run and a paid eligible run followed by an
internal collector and a deleted trailing high-only run. The internal
collector still makes that population paid. It also checked the
R(1+h-d)+1 interruption count. The review confirms the transfer and
minimum-rank claims, with no claim about preserving the bypass or full
threshold cycle rank.
