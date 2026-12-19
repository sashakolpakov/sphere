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

## The squares span the full binary cycle space

Let $Z_X,Z_Y$ be the binary cycle spaces of $T_X,T_Y$ in their
common coordinates, one per cycle of $B$. In fact
$$
      g=r-\dim(Z_X+Z_Y),\qquad
      t=\min(\epsilon_X,\epsilon_Y)-\dim(Z_X\cap Z_Y).           \tag{5}
$$
These equalities use only the original binary and cycle tests.

We first show that the squares span the binary cycle space of $L$.
Assign bits to its edges, writing $x_i$ for the functions constant on
$(B,X_i)$ components and $y_j$ for those on $(B,Y_j)$ components.
Assume the sum on each square is zero, so $x_0+x_1=y_0+y_1$.
It suffices to recover all these bits as differences of bits at
vertices of $L$.

Put $D_i=X_i B$, $E_j=B Y_j$ and
$C_{ij}=X_i B Y_j=X^i A Y^j$. For fixed $i$,
$$
               c(D_i Y_0)+c(D_i Y_1)=m+2 .
$$
Indeed the two permutations differ by $Y$ and together act
transitively by binary invariance under switches. Thus the sum
is at most $m+2$ and equality follows from the total. The same
holds with $i,j$ interchanged and the two $X$ parts on the left.

The incidence graph of $(D_i,Y_0)$ and $(D_i,Y_1)$ components,
one edge per $D_i$ cycle, is a tree. It is connected, so if the
respective component counts are $k_0,k_1$ then
$k_0+k_1\le c(D_i)+1$. The two circuit counts are at most
$2k_j-c(D_i)+|E(Y_j)|$ by the rotation formula. Their sum forces
equality in the tree bound. Thus the values of $x_i$, constant
on $D_i$ cycles, can be integrated on this tree. Similarly
integrate $y_j$ using $E_j$. We obtain
$$
       x_i=f_{i0}+f_{i1}, \qquad y_j=h_{0j}+h_{1j},
$$
where $f_{ij}$ is invariant under $D_i,Y_j$ and $h_{ij}$ under
$E_j,X_i$. Both are invariant under $C_{ij}$.

Set $\ell_{ij}=f_{ij}+h_{ij}$. The function
$$
                w=\ell_{00}+\ell_{01}=\ell_{10}+\ell_{11}
$$
is $X$-invariant. Indeed each sum with first index $i$ is the sum
of $x_i$ and two $X_i$-invariant functions. Moreover
$$
          w_{As}=\ell_{00}(s)+\ell_{01}(Ys),\qquad
          w_{AYs}=\ell_{00}(Ys)+\ell_{01}(s).
$$
Hence $w$ solves the binary square equations and must be constant.
The two functions in each sum therefore differ by a constant.
Each is now invariant under both $C_{i0},C_{i1}$ and so is constant.

Consequently each $f_{ij}$ differs from $h_{ij}$ by a constant,
making both invariant under $B,X_i,Y_j$. Use $f_{ij}$ as the bits
on the vertices of $L$ of type $ij$. These already give the $x_i$
differences. To obtain the $y_j$ differences as well, add the
common constant $\ell_{00}+\ell_{10}=\ell_{01}+\ell_{11}$ to
both $f_{10},f_{11}$. This proves the spanning assertion.

In the map taking the $v$ square coefficients to edge sums on $L$,
the kernel is precisely $Z_X\cap Z_Y$ by incidence on the two
graphs. Thus $b_1(L)=v-\dim(Z_X\cap Z_Y)$. Equations (3),(4)
now give (5).

## A second way to count the four records

At a vertex of $L$ of type $ij$ one can instead record the two
plane restrictions $(C_{ij},X_i)$ and $(C_{ij},Y_j)$. Indeed the
pairs with the full matchings $X,Y$ are connected and plane by
the same equalities on $C_{ij}$ used above. Deleting edges
preserves planarity, retaining their slots. Align the restrictions
along their common $C_{ij}$ cycles. In each component use the
same rooted tree code as for $L$ and one phase per common cycle.
The resulting data give $B=X_i C_{ij}Y_j$ on that component.

Let $b_{ij}$ be the number of edges outside a spanning forest of
this incidence graph, summing over all components of type $ij$.
The number of its edges is $c(C_{ij})$, the number of components
is $k_{ij}$, and its vertices are the components of the two plane
restrictions. Their counts follow from their circuit counts
$c(E_j),c(D_i)$ respectively, giving
$$
        2b_{ij}=2k_{ij}+|E(X_i)|+|E(Y_j)|-c(E_j)-c(D_i).
$$
One can thus replace the exponent $2g+t$ after (4) by
$$
                      t+\sum_{i,j}\min(2g_{ij},b_{ij}).          \tag{6}
$$
For this statement restrict to a fixed profile of the parameters,
or use the largest exponent over permitted profiles. There are
only polynomially many profiles. The first code includes all
slot marks, so either code gives the data needed for alignment.

## A positive deficit on six pairs

Use $u_i=2i,v_i=2i+1$ with the two Hamilton matchings. In image
order take
$$
                   A=[2,3,8,1,6,11,9,7,10,4,0,5].
$$
The second polygon reads $1,4,5,3,0,2$ cyclically. The four cycle
counts for $A,AX,AY,AYX$ are $5,3,3,5$. With $z_0=1$ the square
rows $0,3,4,5,1$ successively force $z_4,z_5,z_2,z_1,z_3$ to be
trivial. The maximum of $c(B)$ over the $4^6$ switches is six,
verified below. Thus a passing action need not admit two spanning
trees on the given sites.

[Rotation counts, forest deletion and forced reconstruction](verify_four_return_tree_switches.py)
