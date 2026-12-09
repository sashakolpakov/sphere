# Size of a surviving cohort at a fresh-token visit

In the [single uniform permutation phase](one-random-phase-reduction.md), fix a nonworking fresh token at birth and one of its occupied structural child slots. Write \(C\) for its \(m\) then-pending targets in spatial order. The shortcut policy may use past accesses and the current query. At birth the relative order of future accesses in \(C\) is uniform. Treat the departing copy of the working root as a new token, as in the [birth-slot accounting](random-birth-cuts-and-branch-visits.md).

Build a binary search tree on \(C\) by inserting targets in future query order. At the query to \(x\in C\), its final search-tree subtree consists of the interval between the nearest earlier member of \(C\) on each side of \(x\), excluding the earlier members. Use the end of \(C\) on a side without such a member.

If the route to \(x\) visits a copy of the token through this birth slot, **every target from \(C\) below that copy belongs to this interval**. Suppose an earlier queried \(z\in C\) lay strictly between \(x\) and another current descendant \(y\in C\). Just before the query to \(z\), the eventual common copy for \(x,y\) had one ancestral copy containing both. Its then-pending descendants form an interval, so \(z\) was below it. Its two banks put \(x,y\) on opposite sides of \(z\). No later copy could contain both. This applies also to unary stations and uses the absence of later joins between descendants of different old copies.

For \(1\le s\le m\), the conditional expected number of visits at which the copy still has at least \(s\) descendants from \(C\), counting \(x\), is at most

\[
\frac{2(m+1)}{s+1}-1.
\]

To calculate this, count all nodes of the random insertion tree whose final subtree has size at least \(s\). Let \(A_m\) be the expectation for fixed \(s\). The uniform first key gives \(A_m=0\) for \(m<s\), and \(A_m=1+(2/m)\sum_{i=0}^{m-1}A_i\) for \(m\ge s\). Thus \(A_s=1\). Subtracting consecutive recurrences gives \((m+1)(A_{m+1}+1)=(m+2)(A_m+1)\) for \(m\ge s\), proving the formula. At most one physical copy of this token lies on the route to a target. The same estimate bounds visits for which the insertion-tree subtree has size at least \(s\), irrespective of how many keys still use the copy.

For any \(T\ge1\), take \(s=\lceil m/T\rceil\) at each birth slot. Its expected contribution is at most \(2T\). Conditional expectations sum over the adaptive births. Their total structural-slot count is at most \(2S+O(k)\) for \(k\) queries and \(S\) internal diagonals. The entire phase spends \(O(T(k+\mathbb E S))\) visits of this kind, including unary visits. Root and terminal visits cost \(O(k)\) separately. This allows growing \(T\) and requires no extra diagonals. For the remaining unary visits even the containing insertion-tree subtree has fewer than \(m/T\) keys. Their aggregate cost remains to be estimated.

## Birth ports of unequal target mass

The same separation argument applies to the ordered [frontier ports at birth](frontier-cohort-retirement.md). Their target intervals are disjoint. Let their positive integer masses be \(w_1,\ldots,w_r\), with sum \(K\). A visit through the token charges the first hit to its birth port. At the first hit to port \(i\), any other unhit birth port still represented below the same copy must lie on its side of every previously hit intervening port. In particular, if at least \(s\) birth ports are still represented below the copy, the first-hit Cartesian subtree of port \(i\) has at least \(s\) ports. Its first-hit order is that of independent exponential clocks with rates \(w_i\), by giving each underlying target an independent exponential clock of rate one.

The conditional expected count of these visits is

\[
O\!\left(\frac r s\log(1+K/r)\right),\qquad 1\le s\le r.
\]

For \(s\le3\) use the bound \(r\). Otherwise put \(b=\lfloor s/4\rfloor\). If the subtree of \(i\) reaches the specified size, \(i\) beats its next \(\lceil(s-1)/2\rceil\) neighbors on at least one side. For the right side, divide the list into consecutive blocks of \(b\) ports, ending with a possible partial block. From any eligible \(i\) its right window contains the rest of its own block \(B\) and all of the next full block \(B'\), since \(2b-1\le\lceil(s-1)/2\rceil\). If there is no next full block the window is too short. The sum of right-window probabilities over \(B\) is at most

\[
\sum_{i\in B}\frac{w_i}{W_{B'}+\sum_{j\in B,\ j\ge i}w_j}
\le \log(1+W_B/W_{B'})\le \log(1+W_B/b),
\]

where \(W_B\) is the total mass in a block. Sum over at most \(r/b\) full blocks. Concavity of the logarithm, or padding with zero block weights, gives at most \((r/b)\log(1+K/r)\). Reverse the list for the left-window bound. The estimate concerns ports from the token's own birth snapshot. It gives no bound for ports that join a different component at a later birth.

## Repeated queries at copies of large current degree

For the uniform ordinary-key phase of the [sparse sentinel](sparse-sentinel-cohort-retirement.md), a frozen token starts with disjoint ordered birth slots. Use its structural child cohorts and its native payload, if any, as slots. Let the count be \(d\), the masses \(m_i\), and their sum \(M\). A copy's current children come from distinct birth slots: an original off-path slot moves to just one bank and its selected forward slot can occur at most once in each bank. A residual local payload stays one item in each bank. The following count allows many different queries in the *same* original slot.

The conditional expected number of visits to copies still having at least \(H\ge2\) occupied birth slots is at most

\[
O\!\left(\frac dH\log(1+M/d)\right).
\]

For \(2\le H\le8\), any visit with at least two occupied slots has a witness in another birth slot, hence is a left or right record in its own slot, even if the selected item is a local payload. Jensen bounds \(\sum_i 2H_{m_i}=O(d\log(1+M/d))\). For \(d<H\) the count is zero.

Now take \(H>8\). At a visit in slot \(i\), at least \(\lceil(H-1)/2\rceil\) other occupied slots lie on one side; consider the right side. Let \(h=\lceil(H-1)/2\rceil-1\). There is a current witness strictly beyond the next \(h\) original slots. If the current key is the \(j\)-th from the right in its own birth slot, it must precede the other \(j-1\) keys in that suffix and every key in the next \(h\) slots. An earlier one of these keys would separate the present key and the witness in their common ancestral copy. The probability is at most \(1/(j+W)\), where \(W=\sum_{a=i+1}^{i+h}m_a\). Summing over all \(j\) bounds this slot's contribution by \(\log(1+m_i/W)\). This allows repeated visits in a birth slot; it does not assume that the current key is the first hit to that slot.

Set \(b=\lfloor h/2\rfloor\) and use consecutive blocks of \(b\) slots. Whenever the right witness exists, the right window covers the rest of its own block \(B\) and the next full block \(B'\). Thus the sum of the logarithms over eligible \(i\) in \(B\) is at most

\[
\sum_{i\in B}\log\left(1+\frac{m_i}{W_{B'}+\sum_{j\in B,\ j>i}m_j}\right)
=\log(1+W_B/W_{B'}).
\]

As above, summing and reflecting yields the claimed bound. The sum of birth-slot counts across all frozen lineages is \(O_D(k)\), including one possible payload per birth. Hence all visits to current virtual stations of degree at least \(H\ge2\) cost \(O_D(k\log(k+1)/H)\) in expectation. This also bounds how often those high-degree visits can produce a daughter with only a forward child. A physical shortcut that collects several virtual children's descendants under an earlier physical station can increase its physical degree; the estimate concerns the virtual degree. It uses the uniform future relative order at each birth.
