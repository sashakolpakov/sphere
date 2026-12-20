# Recovering orders from multiplicities of prefix sets in the mother

Use the [four-symbol test](four-symbols-and-one-binary-matrix-for-the-permutation-search.md).
Given a time order on positions $1,\ldots,n$, write $S(j)$ for
the positions smaller than $j$ that occur earlier in time.
Keep just the multiset of the $n$ sets, including empty sets.
For each $i$ put
$$
                    d_i=\#\{\text{sets containing }i\}
$$
with multiplicities. This counts the **larger** positions
occurring after $i$. Insert $n,n-1,\ldots,1$ successively
into a time list, placing $i$ with exactly $d_i$ existing entries
after it. This recovers the order uniquely. For a proposed
multiset check $d_i\le n-i$ and finally compare the recomputed
multiset with the input.

With the binary matrix $M$ of the test, a prefix reducing
to $0,l$ has indicator $e_l M^{-1}$. Write $c_l$ for
the frequency of this output and $c_0$ for the frequency of
the empty set. Use the zero-one representatives of the inverse.
The reconstruction uses an **integer** product
$$
                    d_i=\sum_{l=1}^n c_l (M^{-1})_{li}.
$$
There are at most $\binom{2n-1}{n}$ possible orders for a
fixed matrix since $\sum c_l=n$ and $c_0\ge1$. If the family of
$r$ used nonempty supports is prescribed, the bound is
$\binom{n-1}{r}$ since all $r+1$ counts are positive.

Let $D_n$ count the distinct **families of nonempty supports**
arising from admissible orders, with no multiplicities, no
names on the outputs, and retaining the spatial indices of
the elements of each support. With $A_n$ counting orders,
$$
                         D_n\le A_n\le 2^{n-1} D_n.             \tag{1}
$$
Thus a construction can target distinct support families.
An exact feasibility test for a proposed family consists of
two independent conditions.

* Some positive multiplicities, including a positive empty
  count, pass the multiset test above.
* Some four-symbol rows with invertible matrix reduce on
  every proposed support, read in increasing position order,
  to a pair $0,l$.

The second condition need only be checked once per distinct
support. The first supplies a permutation and its prefix
requirements are then precisely the second condition.

## From gaps to matchings

There is a related rule for the [live list test](inserting-and-deleting-free-factors-in-the-six-return-mother.md).
When every first occurrence inserts at the very front, name
the pairs by order of opening. At the closing of $i$ the
prefix set consists of the $j>i$ for which
$$
                  \ell_i<\ell_j<r_i<r_j,
$$
where $\ell,r$ are opening and closing times. Given just the
opening and closing types, the multiset of closing prefixes
determines the matching. Count how often $j$ occurs. This is
the number $d_j$ of earlier openings still live when $j$ opens
that close before $j$. Assign closing times in **decreasing**
opening index. Among the unassigned closings after $\ell_j$
take number $1+d_j$ from the left. All later openings have
already been assigned, so exactly those $d_j$ earlier openings
account for the skipped closings. This proves the inverse.

In this front-only case, if the four-symbol prefix test is
imposed on live edits, a fixed matrix in opening coordinates
admits at most $4^n\binom{2n}{n}$ matchings. The opening types
cost at most $4^n$ and the closing-prefix counts now form a
weak composition into $n+1$ parts with no required empty part.

## Four symbols with arbitrary insertion gaps

For an arbitrary matching of $2m$ edits with arbitrary insertion
gaps impose (1) of the four-symbol test on the **factors**.
Require the prefix strictly before the edited factor to reduce
to $0,l$ whenever nonempty, at **both** occurrences. An order
of the factors specifies their relative order while live. It
can represent arbitrary insertion choices by keeping deleted
factors on an auxiliary list and inserting into any compatible
gap of that list. Count just matchings of edit times.

A passing record costs at most $3m+2(2m-1)$ in the live test
by the same subgroup rewriting, so gives the six-return action
of degree at most $14m-4$. Conversely, let the original matching
of $2n$ events have a live witness of inventory $W$ and prefix
variation $R$. Use the front insertion formula at **all** $2n$
events with $Q_0=P_0=1$. Before event $i$, insert the factor
$$
                 Q_i P_i^{-1}P_{i-1} Q_{i-1}^{-1}
$$
at the very front, keeping all earlier front factors.
Here $P_i$ is the old event prefix and the $Q_i$ are fresh.
After the old events only these extra factors are left. Delete
them leftmost first. Their own prefixes are empty at both
appearances. At each old edit the new prefix is $Q_i$ by
telescoping. The factor inventory is $m=W+R+4n-1$ and the
factors are a basis by solving for the $Q_i$ successively.

Split each factor of length $s$ into a spatial block of $s$
four-symbol rows just as in the permutation test. Insert a
block rightmost first and delete it **leftmost first**. At
both appearances of a block the prefix stays constant during
the $s$ edits. Block products recover the old words, giving
the binary rank condition as before. Mark starts of blocks
among the $2m$ events. Contract the blocks, read the matching
of blocks and discard the front pairs. The original events are
the even events in the first $4n$ contracted events. This
recovers the original matching at cost at most $2^{2m}$ choices
for fixed $n,m$. Since $m\le5(W+R)$ the full live search also
has a four-symbol formulation up to constant factors in size
and an exponential factor in counting.

[Checks of the two inverses, arbitrary insertions and deletions](verify_prefix_set_multiplicities.py)
