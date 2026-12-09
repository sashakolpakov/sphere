# Logarithmic split cost is paid by joins and port events

This is an abstract accounting lemma for the proposed native pool
construction. The local relative replacements are in
[the pool note](one-sided-pool-splits-and-joins.md). It does not establish
the complete native routing induction by itself.
That note now supplies the ordered induction and occurrence inventory;
root independently reviewed the near/far order, adjacent-gate cases,
private-star preservation and the use of this accounting lemma.

Consider finite ordered lists, with operations consisting of a split,
a concatenation, or insertion/deletion of an individual port. Empty
lists are permitted. Put

    Phi = sum over current lists log(1+list size).

Splitting a list of size a+b into sizes a and b increases Phi by

    Delta(a,b) = log((a+1)(b+1)/(a+b+1)).

Writing m=min(a,b) gives

    log(1+m)-log 2 <= Delta(a,b) <= log(1+m).

A join reverses exactly this change. One port insertion or deletion
changes Phi in absolute value by at most log 2. Thus, for a complete
history with no live ports at its end,

    sum_splits log(1+smaller side)
      <= sum_joins log(1+smaller side)
         + O(number of splits + number of port events + initial ports).

For a prefix the same conclusion has an extra terminal Phi, bounded
by the number of ports then alive. There is no probabilistic hypothesis
in this calculation.

At one query suppose a fresh list has k ports and incoming old lists
have sizes b_1,...,b_d. Join the largest old list first. Its logarithmic
cost is at most log(1+k). Each subsequent join costs at most
log(1+b_i). Consequently

    sum query join costs
      <= k + sum_i log(1+b_i) - max_i log(1+b_i),

with an empty sum for no old lists. This order does not change the
prescribed rank order of the final list: one must use the actual gates
at their original positions, and merely change the order in which
disjoint available gates are processed.

For the pool application, selected path b ports can appear as shared
endpoints of an old imported region and the fresh query region. Their
identification is accounted for by deleting one duplicate port; fresh
near and far copies are individual births. Native entrance stations
and temporarily retained gate endpoints are included as helpers or
handled by the same bounded port events. The claimed linear allowance
therefore requires the native occurrence inventory, not just the
number of distinct true vertices.

If the native induction supplies O(n+Lambda) such events and splits,
and incoming block sizes differ from the actual directed donor widths
w_i by at most the accounted endpoint/helper copies, the local
expected logarithmic mirror bound gives

    N = O(n+Lambda
          + sum_q [sum_i log(1+w_i) - max_i log(1+w_i)]).

The auxiliary mirror priorities can then be chosen deterministically
by averaging. This is the same sufficient local-donor functional
already available from keeping a heaviest incoming edge per owner.
It is not a smaller bound than the globally optimized logarithmic
cycle integral, nor does it prove that the functional is subentropy
on the counted family. Its purpose is to distinguish the genuine
split budget from an additional unproved cost assumption.
