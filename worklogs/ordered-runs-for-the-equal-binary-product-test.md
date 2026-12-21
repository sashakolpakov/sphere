# Ordered runs for the equal binary product test

Take $n$ sites partitioned into $u$ nonempty linearly ordered
lists called runs. Choose any permutation $X$ of the sites.
Let $v=c(X)$. Form the bipartite graph $G$ on runs and $X$
cycles with one edge per site between its two owners. First
assume it is connected. Write $p(i),s(i)$ for the previous and
next sites of $i$ in its run, with missing entries denoted by
$0$ outside the names. Set $y_0=1$.

Use only the two products at each site
$$
         y_{p(X i)}=y_{p(i)}y_i,\qquad
         y_{s(i)}=y_{X i}y_{s(X i)}.                             \tag{1}
$$
They must force all letters one over every group. In particular
the order of the runs relative to each other plays no role.

For the numerical condition use two symbols $e_i,f_i$ per site.
In a run indexed locally from $1$ to $l$ use the order
$$
       e_1,\quad (e_{j+1},f_j)_{1\le j<l},\quad f_l .
$$
From a symbol change its index by $X^{-1}$, keeping its type,
then move to the following symbol within that run, or exit
if already at its end. Let $h$ be the number of cycles that never
exit. The sources are the first symbols of the runs, and the
paths from them give a permutation $P$ from starting run to
exit run.

**Lower-bound test.** Require (1) and
$$
                           c(P)=1,\qquad h=n-u-v+1.                             \tag{2}
$$
If $A_{n,u}$ is the number up to simultaneous renaming with no
fixed sites of $X$, then for $n+u\ge3$
$$
                 A_{n,u}\le576(n+u)\,S_{576(n+u)+96}.             \tag{3}
$$
One can allow fixed sites at an additional cost of at most
$2^{n+u}$ in the count. Thus a superexponential supply of
connected incidence graphs or of their orderings satisfying
(1),(2) would suffice. The right side in (2) is the graph
cycle rank.
## Reading the group on the internal cycles

Assign a value to each symbol, giving paths from entrances
value one and letting each internal cycle carry its own value.
Denote the values before $e_i,f_i$ by $a_i,b_i$. The values just
after those symbols are $a_{X i},b_{X i}$, using one at exits.
Impose
$$
                     a_i b_i=a_{X i}b_{X i}.                      \tag{4}
$$
This is exactly (1). From (1) put
$a_i=y_{p(i)}$, $b_i=y_i y_{s(i)}$. The values just after
the two symbols must be $y_{p(i)}y_i,y_{s(i)}$, as the order
in each run shows. These are $a_{X i},b_{X i}$ by (1),
and (4) follows.

Conversely let $y_i=a_i^{-1}a_{X i}=b_i b_{X i}^{-1}$.
Starting at the first symbol of a run, $a_1=1$ and the value
after $e_1$ is $y_1$. In a run of length at least two this is
$a_2$. After $e_{j+1}$ we have $a_{j+1}y_{j+1}$, which is
$b_j$. Thus if $a_{j+1}=y_j$ the value following $f_j$ is
$y_j^{-1}b_j=y_{j+1}$. This continues the induction and gives
$b_l=y_l$ at the end, with $b_{X l}=1$. The same formulas hold
for length one. This proves the converse and recovers (1).

Suppose now that $G$ has $o$ components. Over a field the
$n$ comparison rows of (4) have at least $v+u-o$ independent
dependencies. The sum over each $X$ cycle telescopes. So does
the sum over each run since the values before and after the
symbols agree at each intervening position and are zero at
both ends in additive notation. The indicator vectors of these
two partitions have spans intersecting precisely in the
component-constant vectors. Hence a pass requires
$$
                             h\le n-u-v+o .                       \tag{5}
$$

## Closing the lists

Choose a cyclic order $T$ of the runs. Make a full cycle $D$
by concatenating them with one or more extra sites between
neighbouring runs. Extend $X$ by the identity on the extra
sites. In the [equal binary products](equal-binary-products-for-two-images-of-a-full-cycle.md)
set $y_i=z_{Di}$. The $X$ equation at an extra site forces
$y_i=1$ there. The same equation on a run is the first of
(1). The identification for $H=X D X D^{-2}$ says
$$
           z_{D^2 i}=z_{X D X i}=z_{D X i}z_{D^2 X i},
$$
which is the second of (1) at run sites and automatic at
extra sites. This proves the group equivalence in both directions.

The cycle count is
$$
                    c(H)=h+c(TP).                                \tag{6}
$$
Indeed $H^{-1}=D(D X^{-1} D^{-1})X^{-1}$. In one step apply
$X^{-1}$, then its translate by $D$, then advance by $D$.
Record an $e_i$ at $i$ for the first operation and an $f_i$
at $D i$ for the second. At a common site take $e$ first.
This gives exactly the displayed order on each run, even if
a run contains a fixed site. Skipping empty sites gives the
stated routes and a step by $T$ after each exit. All cycles
meet recorded sites since skipped sites simply advance.

Now $P$ stays within the components of $G$. Using (5),
$$
 \begin{aligned}
 h+c(TP)&\le n-u-v+o+1+|P|\\
         &\le n-v+1=|X|+1 .
 \end{aligned}
$$
For the required equality we must therefore have (5) sharp
on every component, one $P$ cycle per component and
$c(TP)=1+|P|$. Conversely these conditions suffice. The last
condition says $P$ is a geodesic prefix of $T^{-1}$ and can
always be met by placing the cycles of $P$ consecutively
in reverse order. In the connected case the only possibility
is $T=P^{-1}$. Choosing exactly one extra site per gap proves
(3). The unmarked permutation recovers the runs by deleting
its fixed sites. If fixed sites are allowed in the runs, mark
the separators at the stated additional cost.

In the other direction any successful $X$ with both moved
and fixed sites breaks into exactly these connected inputs.
Once the inputs are specified the total number of assemblies
at size $m$ is at most exponential times the product of the
ordered input counts, summing over compositions of the size.
Indeed mark the runs, lengths and separations around the
numbered cycle. The prefix $P$ has at most $4^u$ choices.
Order the components by first encounter, and align each
abstract $P$ cycle by one chosen run, with product of costs
at most $2^u$. Thus among permutations having fixed sites,
unbounded logarithmic rate is equivalent to unbounded rate
on the connected inputs of (3).

[Checks](verify_binary_runs.py) compare the internal products,
the open equations and the closed cycles, with varying orders
and numbers of separators.
