# Four monotone batches have an exponential count

In the [two-tree test](cyclic-factors-in-the-two-tree-action-of-the-mother.md)
a successful second arm with at most five monotone runs necessarily
has at most four. It starts with a split and ends with a join, since
its two endpoints are full. The number of numerical matchings in
these shorter cases is $\exp(O(g))$, even if a run can mix the
colours, and even with unrestricted prices.

Use the full cycle products. A successful selection of fewer
products also passes with all of them. A successful arm has exactly
$g$ splits among its $2g$ steps. The first split run can contain only
blue switches. Indeed after the first arm only $g$ blue generators
remain with no relations, so all $g$ splits must contribute
independent binary rows. Until the first join every new blue
generator has already been killed by its split, and a red split
would add no rank. The last join run can contain only red switches,
since a blue generator introduced by a join would never enter a
subsequent split.

Thus write the four runs as
$$
      B_1,\quad A_1\cup B_2,\quad A_2\cup B_3,\quad A_3 ,
$$
with the middle two empty for a two-run arm. Put $R=P B_1$.
The middle joins form a forest on the cycles of $R$. They need
not join to a single cycle. Write
$$
        Q=R A_1 B_2,\qquad b=c(Q).
$$
We first show that the red set $A_1\cup A_2$ connects each
component of the join forest on $R$, and stays inside those
components. A third-run pair has both ends in a single $Q$ cycle
since every switch in that run splits, and each $Q$ cycle
represents one component.

The first-run blue letters are killed. For the middle joins use
potentials $h$ on $R$ cycles, with one potential pinned per $Q$
cycle. Give each oriented join pair $(i\,j)$ the label
$h_i^{-1}h_j$ at $i$ and its inverse at $j$.
The join forest shows that choosing blue labels freely at $B_2$ is
equivalent to choosing these potentials with equalities across
$A_1$. This holds in any order of the joins, including interleaved
red and blue moves. At $Q$ every transition label is then
$h_i^{-1}h_{Q i}$. A further switch at two unused sites would
preserve the gradient formula by the label $h_i^{-1}h_j$ and its
inverse, because both old labels are unit. Since the switch splits,
a daughter contains the new label just once, so this solution is
unique. The $B_3$ splits therefore determine the new blue labels,
and $A_2$ imposes exactly the corresponding potential equalities.
The final joins give no more relations. Hence if the red edges
failed to connect within any component, an arbitrary potential would
survive. Also $|A_2|=|B_2|$ by counting blue switches and splits.
Thus $A_1\cup A_2$ is a tree on each component.

Record the whole red matching by noncrossing parentheses in $P$,
and $B_1$ in the same way since its entire run splits. Mark the
red types and the blue supports of all three types. All this costs
$O(g)$ bits. Now $X=R A_1$ is known. On its cycles $A_2$ and
$B_2$ are trees component by component, the components being
known already from $A_2$. Both $X A_2$ and $X B_2=Q$ have one
cycle per component. Since $A_2$ splits in $Q$, we have
$$
        c(X A_2 B_2)=b+|A_2|=b+|B_2|.
$$
Indeed one can perform any subset of an all-split run first:
disjoint transpositions commute and reaching the maximal final
cycle count forces a split at every step. Thus $B_2$ is
noncrossing on the known cycles of $X A_2$ and can be recorded
by parentheses there. Finally $Q$ is known and $B_3$ is
noncrossing on it, so its code is exponential as well.
This proves the claimed bound. No charge estimate was used.

[Six runs suffice for unrestricted growth](six-monotone-runs-in-the-two-tree-mother.md) · [Checks](verify_six_tree_batches.py)
