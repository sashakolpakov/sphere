# Counting pairings with a prescribed crossing correction

This is a counting lemma for cancellation pairs in the [Schreier forest](reading-cancellations-in-a-partly-visible-schreier-forest.md) of the cubic mother. The data needed are bits on **endpoints**, before they have been paired. They can be arbitrary and need not be consistent with a linear or cyclic order.

Let $T$ be a tournament on $2m$ names. Use $T_{xy}=1$ for an arrow from $x$ to $y$, with zero diagonal. Call a pairing admissible when for every two distinct pairs $\{a,b\}$ and $\{c,d\}$ one has
$$
             T_{ac}+T_{ad}+T_{bc}+T_{bd}=0\quad\text{over }\mathbb F_2.
                                                               \tag{1}
$$

**Theorem.** For $m\ge1$ the number of admissible pairings of any given tournament is at most
$$
                       2^{m-1}\operatorname{Cat}_m .
$$
The empty pairing is unique. The transitive tournament has $\operatorname{Cat}_m$ admissible pairings.

To apply this to a cyclic order, cut it anywhere and take $T^0_{xy}={\bf1}_{x<y}$. The left side of (1) then gives exactly the interlacement bit of the two pairs. This proves the transitive assertion by the usual first-pair recursion. For **any** symmetric binary matrix $S$ on the endpoints, take $T=T^0+S$ off the diagonal. The result counts pairings for which all interlacement bits are
$$
                   S_{ac}+S_{ad}+S_{bc}+S_{bd}.                    \tag{2}
$$
No rank bound on $S$ is needed. For instance one can prescribe independent vectors $f_x,g_x$ of arbitrary common length at the endpoints and take $S_{xy}=f_x^\top g_y+g_x^\top f_y$. This covers cross terms involving both banks when some pairs must go between two specified sets.

## Proof

Fix one vertex $x$. Reverse the arrows of the cut between its in-neighbours and their complement. Now $x$ is a source. The operation adds a bit of the form $b_i+b_j$ to every off-diagonal entry, so (1) is unchanged for all proposed pairings.

Try $y$ as the mate of $x$. In the tournament with $x$ removed, the in-neighbours and out-neighbours of $y$ must each be paired internally, by (1) with the pair $\{x,y\}$. Write $k_y$ for its indegree there. We may ignore conditions between these two sets for an upper bound. Thus if $F_m$ is the largest count and $F_0=1$,
$$
              F_m\ \le\ \max_T\sum_{y:\ k_y\ {\rm even}}
                         F_{k_y/2}F_{m-1-k_y/2} .                   \tag{3}
$$
The maximum uses tournaments on $2m-1$ vertices.

Put $C_j=\operatorname{Cat}_j$. On the even arguments $0\le 2j\le 2m-2$ set
$g(2j)=C_j C_{m-1-j}$ and interpolate linearly between consecutive even arguments. This is convex. Indeed $C_{j+1}/C_j=2(2j+1)/(j+2)$ increases, so the positive sequence of even values is log-convex and hence convex.

For any tournament on $l$ vertices the sorted indegrees satisfy
$$
        \sum_{i=1}^r k_{(i)}\ge\binom r2,\qquad
        \sum_{i=1}^l k_{(i)}=\binom l2
$$
by counting the edges within the first $r$ vertices. Therefore
$\sum_y g(k_y)\le\sum_{i=0}^{l-1}g(i)$ for convex piecewise linear $g$. To see this directly, subtract an affine function and decompose into a nonnegative combination of $(a-k)_+$ using the slope jumps. For each such function take the maximum of $ra-\sum_{i=1}^r k_{(i)}$ over $0\le r\le l$.

For $l=2m-1$ the sum over all arguments of $g$ is at most twice the sum over the even arguments, hence at most $2C_m$. For $m\ge2$ the induction hypothesis bounds each summand in (3) by $2^{m-2}g(k_y)$ since at least one smaller pairing is nonempty. The result follows starting at $F_1=1$.

## Exceptions and information order

If the correction is given and deleting $h$ whole pairs makes (2) true, the count is at most
$$
               \binom{2m}{2h}(2h-1)!!\,8^{m-h}
                    \le 2^{O(m)}h! .
$$
The remaining tournament simply restricts to the other endpoints. One may also specify the correction from an inventory of $\exp(O(m))$ choices.

The same bound applies successively to disjoint batches if the current endpoint set and its tournament are determined by side information and previous pairings. At each step index the current pairing in a fixed order of the admissible pairings, using at most three bits per pair. All restrictions inherited from previous steps can only reduce the cost. The decoder can then determine the next batch. Arbitrary dependencies across earlier batches are allowed.

The information order matters. A correction calculated from the hidden pairing itself need not bound the count. Nor does the theorem specify which terminals belong to a batch in a partly visible forest. To use it there one needs to recover those terminals and the corresponding tournament in time for the queries.

[Exact recurrence and parity checks](verify_tournament_pairing_bound.py)
