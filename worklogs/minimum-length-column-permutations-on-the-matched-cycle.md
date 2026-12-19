# Minimum-length column permutations on the matched cycle

Use the [matched cycle](positive-rows-on-a-matched-cycle-with-independent-letter-exchanges.md)
on $n=24d+1$ sites, with $rM$ full and the three original columns
$L_0,L_1,L_2$. Allow arbitrary permutations of their rows,
independently in each column. Thus the new columns are
$L_j\tau_j$. Put
$$
                   h=\sum_{j=0}^2(n-c(\tau_j)).
$$
No disjointness across columns or bound on cycle lengths is assumed.

**Theorem.** A trivial binary character space requires $h\ge d$.
At $h=d$ it is equivalent to the full positive group being $C_3$.
The number of records consisting of the oriented matching and
three column permutations at $h=d$ with trivial binary character
space and the coefficient cycle equality is at most $K^d$ for an
absolute constant $K$. This counts permutations, without choosing
arbitrary ordered histories of transpositions.

## Paths and the two trees

Write each nontrivial cycle $(x_1\ldots x_m)$ from its least
numerical row and factor it as the path
$$
                 (x_1\ x_2)\cdots(x_{m-1}\ x_m)
$$
acting rightmost first. Thus each row has at most two incidences per
column. Use the edges of these paths in the row tree and the letter
tree, always referring to the **original** contents of an exchanged
column.

Over $\mathbb F_2$ the original row-by-letter incidence matrix
has rank $n-d$ by the free group calculation. A basis on the
left consists of the indicators of the $d$ sets $\mathcal R$,
since the internal letters occur twice. A basis on the right
consists of the indicators of the letters involving each $t_i$.
For a path in column $j$ the change matrix has column space
spanned by $e_{x_k}+e_{x_{k+1}}$ and row space spanned by
$e_{L_jx_k}+e_{L_jx_{k+1}}$. Indeed one cyclic shift minus the
identity on $m$ positions has image the even-sum space of
dimension $m-1$. Hence the total rank gain is at most $h$.
At $h=d$, invertibility forces the path differences on both
sides to pair with their respective nullspaces in full rank.
Otherwise a nonzero original null vector would survive. These
two projected lists are exactly the incidence matrices of the
two trees with the ground row removed. Full rank on $d$ edges
and $d+1$ vertices gives a tree.

Conversely suppose both trees hold. At a leaf away from ground
of the remaining row tree there is just one changed incidence in
its set $\mathcal R$. Its row $x$ is an endpoint of a path, since
an interior row contributes two incidences. The other seven rows
give the original relation at $x$. Comparing with the modified
one equates $L_j x$ and $L_j\tau_j x$ as letters in the group.
Consequently we can shorten the cycle by removing $x$, restoring
row $x$ and sending its predecessor straight to its successor,
retaining that equality. This shortens the chosen path by one
end edge. Repeat. On each original cycle these equalities identify
all its letters, since every removal equates the removed letter
to a remaining one. Equivalently we imposed the path equalities.
The letter tree forces every $t_i$ to the common generator of
$C_3$, as in the disjoint case. Conversely the constant character
onto $C_3$ still exists, proving the group assertion.

## Cycle rank with repeated rows

Write $P,Q,A,C,D$ as in the
[exchange rank calculation](mixed-column-exchange-rank.md).
The new row ratios are $R_j'=\tau_{j+1}^{-1} R_j \tau_j$. With
the order and inverses kept, the three cycle counts become
$$
\begin{aligned}
 c(A') &= c\big(\tau_2\tau_1^{-1}
                  (P\tau_0\tau_1^{-1}P^{-1})A\big),\\
 c(C') &= c\big(\tau_1\tau_2^{-1}
                  (Q\tau_0\tau_2^{-1}Q^{-1})C\big),\\
 c(A'C') &= c\big(\tau_0\tau_1^{-1}
                  (P\tau_0\tau_2^{-1}P^{-1})D\big).
\end{aligned}
$$
Inverses reverse paths and leave exactly the same individual
contact positions. The rank proof using $J$ therefore applies,
with one point about repeated rows to check. On each cycle of
$J$ the two ends incident with any one vertex cannot both have
$X=0$. Indeed root the row tree at ground and assign every edge
to its child vertex. A branch of $q$ vertices hanging off the
cycle has just $q$ incident edges including its attachment,
and needs them all. Thus each cycle vertex receives one cycle
edge at an end with $X=1$. In particular, at a cycle vertex
having an end with $X=0$ its two rows are different. This is
exactly the distinction needed by the uniqueness step of the
contact table, including for a loop. The rank in $C,D$ is still
at least $2d$. On a pass every transposition in the $A$ count
splits, and all the rank inequalities are tight.

## Recovery

Apply [the two-sheet proof and the visit-name decoder](exponential-recovery-for-mixed-column-exchanges.md)
to the path edges. Here are the details affected by multiplicities.

* The lift uses zero sheet change on every path transposition.
  The same four incidence comparisons therefore suffice in either
  path order. In undoing a row-tree leaf, the other original
  incidences force the removed incidence to have zero change and
  equal endpoint bits. Its current location is the predecessor
  of $x$ in the cycle. That row and $x$ thus have equal bits, so
  shortening the cycle as above preserves the incidence equations
  with the same row and letter bits.
* The link graph uses one root symbol per inactive **incidence**.
  Its argument with rooted components is unchanged. If several
  roots represent one row, their components merely point to the
  same target visit in the extension of the bits.
* Record the direction of each path edge. An occurrence of a
  row in a column is distinguished by whether it is the start
  or end of that directed edge. Together with the column and
  raw or shifted flag, this separates even coincident incidences
  on the $A$ order and at every $C$ dart. Each column has at
  most two occurrences per row. The ordered dart construction
  uses the actual product order above, including at a repeated
  site, and the noncrossing and tree codes still use $O(d)$ bits.
  No path through ignored $D$ contacts changes its visit rule.

The decoded rows now give the directed paths in each column.
Closing each at its two ends gives the original column
permutation, with unused rows fixed. This proves the exponential
count.

[Checks of directed path products, ranks and coincident rows](verify_minimum_column_permutations.py)
