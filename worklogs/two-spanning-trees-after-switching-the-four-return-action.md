# Two spanning trees after switching the four-return action

In the [four-return mother](two-hamilton-cycles-in-the-four-return-mother.md)
take the two fixed-point-free involutions $X,Y$ on $2m$ sites
and the permutation $A$. Assume
$$
 c(A)+c(AX)+c(AY)+c(AYX)=2m+4
$$
and that the binary square equations on values constant on $X$ pairs
$$
             z_s+z_{As}+z_{Ys}+z_{AYs}=0
$$
allow only constant values. We do not need the two Hamilton conditions.
Products act rightmost first.

Partition the edges of each matching arbitrarily into two parts.
Let $X_0,X_1$ be the two partial matchings, each fixing the sites
outside its own edges, and similarly take $Y_0,Y_1$. Write
$$
          B=X_0 A Y_0,\qquad v=c(B),\qquad r=m+1-v .
$$
Then $r\ge0$. The number of simultaneous classes admitting such
a switch with given $r$ is at most
$$
                            C^m m^{2r} .                         \tag{1}
$$
In particular this is exponential for $r=O(m/\log(2m))$.
The case $r=0$ says that on the cycles of $B$ the edges of $X$
and those of $Y$ each form a spanning tree. The argument counts all
choices of the two sets of switches leading back from such trees
to a passing action.

Indeed switching preserves the binary system since the targets in
a row are unordered and $z$ is constant on $X$ pairs. Both $(B,X)$
and $(B,Y)$ are transitive. A value constant on the first pair's
orbits solves the system. On each orbit of the second pair the sum
of the equations, one per $Y$ edge, is zero. There are $m$ rows
of rank $m-1$, so there is only one such orbit. Thus both graphs
on the $v$ cycles are connected and each has $m$ edges. These
statements use no preservation of the nonabelian relators by a switch.

## Four records

At each $B$ cycle list slots
$$
             x_s,\ y_s,\ x_{Bs},\ y_{Bs},\ldots .
$$
In record $ij$, $0\le i,j\le1$, keep the $X_i$ edges in the
$x$ slots and the $Y_j$ edges in the $y$ slots. Keep empty slots
marked as well. This is a rotation system, possibly disconnected.
A turn through an empty slot just passes it. One may attach a
leaf there to implement that rule.

Let $k_{ij}$ be the number of components of this record and
$g_{ij}$ its total genus, meaning half the Euler defect of its
rotation systems. Let $\rho_{ij}=v-k_{ij}$ be its graph rank.
Starting at an $x$ slot, take its edge if present and advance to a
$y$ slot, then do the same to reach an $x$ slot. The return is
$B Y_j X_i$, giving $c(X_i B Y_j)$ circuits. The four counts
sum to $2m+4$ by the hypothesis. By the rotation formula,
$$
 c(X_i B Y_j)=v+|E(X_i)|+|E(Y_j)|-2\rho_{ij}-2g_{ij}.
$$
Here $E$ counts actual edges. Summing with $g=\sum g_{ij}$ gives
$$
   \sum\rho_{ij}=3(v-1)+r-g,\qquad
   \sum k_{ij}=v+3-r+g.                                         \tag{2}
$$

Record all four systems up to independent renaming in at most
$C_1^m m^{2g}$ ways. For completeness, in a connected rotation
system of genus $h$ remove edges of a spanning tree on its circuits.
This joins the circuits one by one, preserving connectedness, since
an edge between distinct circuits is not a bridge. The remaining
one-circuit system has $2h$ edges outside a spanning tree. Record
an ordered rooted spanning tree, the slots of those $4h$ extra
ends and their pairing. All but the pairing cost exponentially
many choices, and the pairing costs at most $(4h)^{2h}$ for
$h>0$. Record slots of the removed edges as well. Their ends pair
noncrossingly around the one circuit, because reinsertion must
split a circuit at every step in any order. Interleaved ends would
fail this when inserted first. Component delimiters and all slot
marks cost only exponentially many choices.

## Aligning the records

Put a vertex of a graph $L$ at each component of each of the four
records. For each component of $(B,X_i)$ put an edge between its
occurrences in $i0$ and $i1$. Likewise a component of $(B,Y_j)$
links $0j$ to $1j$. A single isolated $B$ cycle counts as a
component here. Each $B$ cycle gives a square in $L$ with one
edge of each of the four types. All four appearances of any site
therefore lie in one component of $L$, and following $B$ or $X$
keeps the site in that component. Thus $L$ is connected.

Let $T_X$ be the incidence graph of the components of $(B,X_0)$
and $(B,X_1)$, one edge per $B$ cycle between its containing
components. It is connected by transitivity of $(B,X)$. Write
$\epsilon_X$ for its number of edges outside a spanning tree and
define $T_Y,\epsilon_Y$ similarly. Then
$$
 |E(L)|=(v+1-\epsilon_X)+(v+1-\epsilon_Y),\qquad
 b_1(L)=v+r-g-\epsilon_X-\epsilon_Y                               \tag{3}
$$
by (2).

Choose a spanning tree of $T_X$ and successively remove leaves
until one vertex remains. Ignore the edges outside this tree.
Each removed leaf stands for an $X$ edge of $L$, meaning one
whole component correspondence. Delete that edge from $L$.
The tree edge incident to the leaf gives a square whose other
three sides are still present. The opposite $X$ side stands for
the leaf's surviving neighbour, and both $Y$ sides are untouched.
Thus every deletion leaves $L$ connected. This removes precisely
$v-\epsilon_X$ edges. By (3) the remaining graph has
$r-g-\epsilon_Y$ edges outside a spanning tree. One can exchange
$X,Y$ and leave
$$
                 t=r-g-\max(\epsilon_X,\epsilon_Y)\ge0 .          \tag{4}
$$

The surviving alignments cost at most $C_2^m m^t$ choices. Within
each independently recorded component use a fixed order of its
incident ports, one per component of either single-colour restriction
in it. Mark each port as deleted, parent, child or extra. Traverse
a rooted spanning tree of the surviving graph in child port order,
giving each new component record at its first visit. This specifies
the tree attachments even for repeated identical records. Pair
the $2t$ extra ports in at most $(2t)^t$ ways if $t>0$. For each
alignment the image of one specified site determines the entire
bijection by following $B$ and the single retained partial matching
on that port. Their site counts sum to $O(m)$ over the ports, so
the product of the numbers of possible images is exponential.
This uses the full local orders, including the unused slots at cut
vertices.

The decoder needs neither the leaf sequence nor $T_X,T_Y$.
Whenever three successive sides around a square can be followed
on a site, identify the two ends across the fourth side and
propagate that alignment to the whole port. Every such step is
forced in the actual input. The reverse leaf sequence proves
closure recovers all deleted edges, exactly as in
[Klein quartet peeling](peeling-klein-quartets-and-the-high-occurrence-cycle-rank.md).
After alignment the four records give $B,X_0,X_1,Y_0,Y_1$ on the
same sites, hence also $A=X_0 B Y_0$. Equations (2)–(4) give the
sharper exponent $2g+t=r+g-\max(\epsilon_X,\epsilon_Y)\le 2r$,
proving (1).

## Rows with a common endpoint

In the two-Hamilton test suppose only $k$ of the $m$ rows have
disjoint input and output edges. The count is at most
$C^m m^{2k}$, even if the Hamilton cycles themselves have few
common edges. Assume $m>1$. For each of the other rows choose
one endpoint common to the two edges of that row. No index can
be chosen twice. Otherwise both its input and both its output
occurrences would have cancelled in the binary equations.
Changing just that index would give a nonconstant solution.

The chosen input sites therefore lie in distinct $X$ pairs and
distinct $Y$ pairs. At each chosen site switch its $Y$ pair if
necessary so the arrow lands in the correct $X$ pair, then
switch that $X$ pair if necessary to fix the site. These operations
can all be done simultaneously. Thus $B$ has at least $m-k$ fixed
points and another cycle on the remaining sites. Apply (1) with
$r\le k$, absorbing the possible values of $r$ into the constant.

[Rotation counts, forest deletion and forced reconstruction](verify_four_return_tree_switches.py)
