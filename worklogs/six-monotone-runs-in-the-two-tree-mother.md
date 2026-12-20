# Six monotone batches suffice for the full two-tree count

Use the [two-tree action](cyclic-factors-in-the-two-tree-action-of-the-mother.md).
On the first arm remove all red edges and install all blue edges.
On the second arm **install every blue edge before removing any red
edge**. The following six batches already carry the full growth
problem, and every switch in a batch has the indicated effect on the
current permutation cycles.
$$
\begin{array}{c|rrrrrr}
 & B_1&B_2&B_3&A_1&A_2&A_3\\
\text{colour}&B&B&B&A&A&A\\
\text{effect}&\text{split}&\text{join}&\text{split}
            &\text{join}&\text{split}&\text{join}\\
\#&x-1&x-1&z-1&z-1&x-1&x-1
\end{array}
$$
Zero lengths are allowed. In particular the number of full
permutation layers that need be kept is bounded by an absolute
constant.

Let $L_g$ count distinct numerical matchings on $4g$ sites passing
in this form for some positive $x,z$ with $g=2x+z-3$.
For the one-vertex input count $s_N$,
$$
           s_N\le K^N L_{7N+1}
$$
for an absolute $K$. Conversely $L_g$ is bounded by an exponential
factor times a sum of the unmarked sphere counts at sizes $O(g)$
by the [matching transfer](charging-the-symmetric-difference-in-the-matching-mother.md).
Indeed the initial, final and first-arm midpoint layers, and the
three second-arm layers immediately after each split batch,
suffice. Earlier split products follow from their descendants and
join products follow from their predecessors. Thus by the
[one-vertex reduction](../sphere-reduction.md#starting-from-generalized-face-pairings)
unbounded $\log(1+L_g)/g$ is equivalent to the desired lower bound.

## The chart to be represented

On $2m$ old sites take permutations $X,Z$ and a perfect matching
$A$ with the three pairs transitive and plane in the difference
convention
$$
                c(R)+c(S)+c(R^{-1}S)=2m+2 .
$$
Require $x=c(X),\, z=c(Z)$ to satisfy $x+z=m+2$. Use
generators $h_i$ constant on $X$ cycles and $g_i$ constant on $Z$
cycles. Pin $h_o=g_o=1$ at a reference site $o$ and impose
$$
                     g_i h_i=g_{Ai}h_{Ai}.                       \tag{1}
$$
Assume this group trivial. The
[one-free-involution theorem](one-free-involution-in-the-flag-mother.md)
supplies this chart for every one-vertex input with $m=6N$,
$x=N+2$, $z=5N$. Reversing the order of the two letters in every
product gives an isomorphic presentation by inverting the
generators and the equations.

Set $F=XA$ and $Q=ZA$, so $c(F)=z,\ c(Q)=x$.
The pair $(F,Q)$ is transitive. Indeed take binary values $t_i$
constant on its orbits. Then
$$
               t_i+t_{Ai}=t_i+t_{Xi}=t_i+t_{Zi}.
$$
These differences, one per $A$ pair, give a dependency among the
binary rows of (1), since their sums on $X$ and $Z$ cycles vanish.
Triviality and $x+z-2=m$ force the square matrix after pinning to
have full rank. Thus $t_i=t_{Ai}$ and $t$ is constant by
transitivity of $X,A$.

## Introducing the middle blue batches

We construct a permutation $R$ on a growing set, with first return
to the old sites equal to $X$. Some disjoint transpositions $B_*$
on the fresh sites will give first return $Z$ for $R B_*$. At
the start $R=X$, $B_*=1$. Factor $X^{-1}Z$ into a shortest product
of transpositions. Its length is $x+z-2=m$. Process the factors in
written order, multiplying the current first return on the right.

For a factor $(i\,j)$ introduce two new sites just before the
targets $R B_* i,R B_* j$ respectively in $R$. Extend all old
transpositions by fixed points. These insertions are also just
before the same targets in $R B_*$, hence immediately after $i,j$.
Adjoin the pair of new sites to $B_*$. The two outgoing routes
from $i,j$ now have their old continuations exchanged. This
changes the first return by exactly the prescribed right
transposition. The procedure works when a target is itself a
previously inserted site. No new cycle avoiding the old sites
appears, as the switch is on the two routes starting at distinct
old sites, before their next old sites. At the end
$$
      c(R)=x,\qquad c(RB_*)=z,\qquad R i=R B_* i
                       \quad(i\ \text{old}).
$$

The graph of $B_*$ on the $R$ cycles is connected. The joint
orbits of $R,RB_*$ on old sites contain the orbits of $X,Z$,
and every $R$ cycle meets that set. Choose $B_2$ a spanning tree,
and $B_3$ the other $z-1$ pairs. Then $R B_2$ is full by joins,
and the remaining switches are all splits by the final count.
We have now reached $4m$ sites.

Extend $A$ by fixed points outside the original sites.
The permutations
$$
                  F_0=RA,\qquad Q_0=R B_* A
$$
have first returns $F,Q$ and no cycles missing the old sites:
multiplication by $A$ just chooses which old route to follow.
They act transitively together and agree on each old site.

## Making the first batch without losing connectivity

Choose a spanning tree of the graph of $A$ on the $X$ cycles.
For each of its $x-1$ edges select one endpoint $i$, and let $I$
be these sites. No $F_0$ cycle lies wholly in $I$. Otherwise
its turns would traverse a closed walk of distinct tree edges
from $[i]_X$ to $[Ai]_X$, impossible in a tree.

For each $i\in I$ insert two sites $u_i,v_i$ immediately before
and after $i$ in $F_0$, respectively. Carry out the insertions
in $R$ by putting the sites in the gaps **before the same targets**
as in $F_0$. In a gap shared by two selected neighbours put the
after-site of the first before the before-site of the second.
These insertions also subdivide the corresponding gaps of $Q_0$.
Keep calling the enlarged base permutation $R$. Set
$B_1=\prod_{i\in I}(u_i\,v_i)$. Its pairs form a tree on the $R$
cycles: $u_i$ is inserted on the cycle of $i$ and $v_i$ on that of
$Ai$. Thus $P=R B_1$ is full. On $RA$ these pairs split off the
individual cycles $(i\,v_i)$, leaving one residual cycle for each
old $F_0$ cycle. In particular
$$
                c(P A)=z+x-1=m+1 .
$$

The pair $P A,R B_* A$ is still transitive. To verify this, first
look at the incidence graph between $F_0,Q_0$ cycles, one edge per
site before inserting $u_i,v_i$. Deleting all edges of $I$ leaves
this graph connected. Indeed each such edge has the same two ends as
the next one under $F_0$, since $F_0 i=Q_0 i$. Follow a whole run of
selected sites to the first nonselected one, which exists by the
tree argument. Thus each deleted edge has a parallel survivor.
After the insertions all these surviving edges still join the
corresponding residual cycles to the same $Q_0$ cycles. Every new
split-off cycle meets a $Q_0$ cycle through its old site $i$.
This proves the claim.

## Completing the red pairs

Initially the two permutations
$$
            R B_1 A,\qquad R B_* A
$$
have $m+1,x$ cycles and act transitively together. Repeatedly
insert a fresh pair in $R$, calling the set of such pairs $A_3$,
so as to split on the first side and join on the second.
More precisely take two targets in one cycle of $R B_1 A A_3$
and different cycles of $R B_* A A_3$. They exist whenever the
second permutation has more than one cycle, by joint transitivity.
Insert the new sites immediately before these targets in $R$,
and add their pair to $A_3$. In both permutations the same
targets have acquired predecessors. The new switch splits on the
first side and joins on the second. Transitivity persists because
the two split cycles both meet the newly joined cycle, one through
each new site. After $x-1$ steps the second side is full.

Finally choose $A_1$ a spanning tree of the old matching $A$
on the $Z$ cycles, and $A_2$ the remaining $x-1$ pairs.
The permutation $R B_*$ still has $z$ cycles with first return
$Z$. Thus $A_1$ joins them into one cycle and $A_2$ splits to
$x$ cycles. The batch $A_3$ then joins back to one by its size
and the full endpoint. All prior batch counts are unchanged by
inserting sites at which the prior transpositions act trivially.

There are now $4m+4(x-1)=4g$ sites, with $g=m+x-1$.
The first arm starts at $P=R B_1$, reaches
$$
                     X_{\rm mid}=P A A_3
$$
with $m+1+x-1=g+1$ cycles and ends at
$R B_* A A_3$ with one. Hence all first-arm red moves split and
all its blue moves join. The red pairs $A A_3$ and blue pairs
$B_1 B_*$ are both trees on the cycles of $X_{\rm mid}$,
since undoing the red switches or applying the blue ones joins
to a full cycle. On the second arm the six successive states are
$$
 R,\quad R B_2,\quad R B_*,\quad R B_* A_1,\quad R B_* A,
 \quad R B_* A A_3.
$$
Their counts give precisely the asserted split and join batches.

## Nonabelian verification

Use the [relative products](registering-one-face-chord-matchings-by-two-cyclic-layers.md).
The first arm kills all red letters and uses no additional relation
on the blue ones. The first blue batch on the second arm consists
only of splits, killing all its new letters. At $R$ every current
transition is therefore labelled by the unit.

A transition toggled at a pair $(i\,j)$ exchanges the old targets.
Give the new arrow at $i$ its letter $b$ and that at $j$ its
inverse. Here all pairs are disjoint, so both old labels were one.
At any split a daughter word contains just one of these two new
labels. Once the parent product holds, this uniquely determines
$b$, and the other daughter product follows. At a join both old
products imply the new product with arbitrary $b$.

For $B_2$, the tree on the $R$ cycles, the freely chosen labels
can be written uniquely as $h_i^{-1}h_j$ at $i$ for each pair
$(i\,j)$, with $h$ constant on $R$ cycles and $h_o=1$. In
particular $h$ on old sites is indexed by $X$. At every step of
$B_3$ the same formula solves the new split equation, since all
labels on the current permutation $V$ are then
$h_i^{-1}h_{V i}$ and telescope. Uniqueness at a split proves that
these are exactly the labels. At $V=R B_*$ use as new potentials
$$
                     k_i=g_i h_i,\qquad g_{V i}=g_i,\quad g_o=1 .
$$
The transition labels are still $k_i^{-1}k_{V i}$.

On applying a red pair $(i\,j)$ its actual label is the unit.
To retain this potential formula requires precisely $k_i=k_j$,
since the two old arrows at the sites had unit labels. At $A_1$
these equations uniquely define the $g$ from the $h$ by the tree
on $V$ cycles, hence merely introduce determined variables. At
$A_2$ each pair splits. The equation $k_i=k_j$ supplies the
unique solution for a hypothetical free new label to equal the
required unit: the potential labels give $k_i^{-1}k_j$ and its
inverse, and a daughter contains the new label exactly once.
Thus the actual relations are exactly (1). The final joins impose
nothing more. All substitutions are reversible in arbitrary groups.

## Recovery

Mark the six pair types on the resulting numerical matching and
recover $P$ from the numerical order. This gives $R=P B_1$.
Restrict $R$ and $R B_2 B_3$ by first return to the sites of
$A_1 A_2$. They recover $X,Z$ there, and $A=A_1A_2$ is recorded.
Thus the input chart up to simultaneous relabelling is recovered
with $O(g)$ bits of marks. For a fixed named $X,Z$ there are at
most $2m$ relabellings of the chart preserving the fixed pair, by
transitivity. Using $g=6N+(N+2)-1=7N+1$ gives the count claimed
at the start.

## Where a large count can enter

For fixed $x,z$ in this construction at most
$$
                         C^g (x-1)!
$$
matchings pass. Indeed record all six supports and the noncrossing
red pairs in $P$. The first batch $B_1$ is also noncrossing in $P$.
The only pairs needing arbitrary addresses are those of $B_2$,
at most $(2x-3)!!\le 2^{x-1}(x-1)!$ options, counting the empty
batch once. The $B_3$ pairs are noncrossing in $R B_2$.
The same argument applies before testing the group.

For the displayed counts, $B_2$ generates exactly the $x-1$
independent letters left at the central full cycle. If $x=O(g/\log g)$
the estimate is exponential. Thus the universal case needs the
large middle join batch. An unrestricted number of steps in
[at most four monotone runs](four-monotone-runs-in-the-two-tree-mother.md)
also gives an exponential bound, allowing the runs to mix colours.

[Checks of both constructions](verify_six_tree_batches.py)
