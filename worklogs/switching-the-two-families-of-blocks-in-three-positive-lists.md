# Switching the two families of blocks in three positive lists

Use the [three-table coordinates](two-cuts-in-the-three-layer-positive-wire-system.md#coordinates-on-three-tables)
on $r$ names. Products act rightmost first. Assume
$$
             (A,B),\quad(D,E),\quad(A^{-1}D,B^{-1}E)              \tag{1}
$$
are connected plane pairs. This means joint transitivity and
$c(U)+c(V)+c(VU^{-1})=r+2$ for each pair $(U,V)$, with $c$
counting cycles. The group test requires
$$
                  x_i y_i=x_{A i}y_{B i}=x_{D i}y_{E i}          \tag{2}
$$
to force $x,y$ separately constant. Take $A$ full and write
$R=A B^{-1}$. The $B$ cycles and $R$ cycles give the two
families of blocks.

Write $|G|=r-c(G)$ and $G\le H$ when
$|G|+|G^{-1}H|=|H|$. Consider any switches of the form
$$
                  D_0=\Delta\gamma,\quad
                  \gamma\le B,\quad\Delta\le R.                  \tag{3}
$$
Within each family one can independently split every cycle into
noncrossing subcycles in its order.

* For $D=D_0$, (2) passes exactly when $F=E\gamma^{-1}$ is full.
  The two other plane tests then reduce to four prefixes of $F$,
  which recover all the data. Thus a free choice of the full
  permutation in the group test yields only exponentially many
  simultaneous conjugacy classes.
* At distance at most $j$ from the class (3), the number satisfying
  (1) and even just the binary group test is at most
  $C^r r^{16j}$ for an absolute $C$. In particular $j=O(r/\log r)$
  still gives an exponential count.

## The first two lists give a tree

Since $A$ is full, $|B|+|R|=r-1$. The graph with vertices the cycles
of $B,R$ and with edge $i$ between its two cycles is connected since
$R B=A$. The vertex count $r+1$ makes it a tree.

Write $t_i$ constant per $R$ cycle and $q_i$ constant per $B$ cycle.
All solutions of the first equality in (2) have the form
$$
                    x_i=t_i,\qquad y_i=h_i=t_i^{-1}q_i .
$$
Indeed $t_{A i}=t_{B i}$ verifies the equality. Conversely prescribe
the $h_i$ arbitrarily and solve on the tree for $t,q$, unique up to
common left multiplication. The same ambiguity is all that the
first equality allows in $x$ at fixed $y$, by fullness of $A$.
The third list requires
$$
                         h_{E i}=t_{D i}^{-1}q_i .               \tag{4}
$$
All $h_i$ equal is equivalent to separate constancy of $t,q$.

In case (3) the right side of (4) is $h_{\gamma i}$, so $F$ must
be full and this suffices. More generally over the binary field the
system (4) at any $D$ differs from that at $D_0$ by a matrix of
rank at most $|D D_0^{-1}|$. Indeed the vector of $t$ values is
linear in $h$ after pinning one tree vertex and one transposition
changes two output rows by the same linear form. Thus a pass at
distance at most $j$ forces
$$
                           c(F)-1\le j .                         \tag{5}
$$

There is also a criterion for recognizing the exact case. Suppose
each right side of (4) is a single tree edge value, literally
$t_{D i}^{-1}q_i=h_{\gamma i}$ for arbitrary $t,q$. Then $\gamma$
preserves $B$ cycles and the $R$ cycle of $\gamma i$ is that of
$D i$. The multiset of edges $\gamma i$ has the original degrees
at every vertex, so leaf elimination proves it is a permutation.
Set $\Delta=D\gamma^{-1}$, preserving $R$ cycles.

On a binary pass, $D\le A$. To see this, (2) tested with $y$
constant, with $x$ constant and with $x_i=y_i^{-1}$ shows
transitivity respectively of $(A,D),(B,E),(BA^{-1},ED^{-1})$.
The three cycle sums total the same as those in (1) by cyclic
rearrangement and inversion. Thus each is plane, and fullness of
$A$ gives the claim. For permutations preserving the two respective
tree partitions their product lengths add. Indeed shortest
expansions inside the individual cycles yield forests, and the
union remains a forest by the incidence tree. Now
$$
 r-1=|D|+|A^{-1}D|
     =|\Delta|+|\gamma|+|R^{-1}\Delta|+|\gamma B^{-1}|.
$$
For the second equality use cyclic rearrangement of
$B^{-1}R^{-1}\Delta\gamma$. The triangle inequalities and
$|B|+|R|=r-1$ give both prefix relations of (3).

## What the third rotation fixes

Set
$$
                   L=B\gamma^{-1},\qquad N=\Delta^{-1}R .
$$
Then $|\gamma|+|\Delta|+|L|+|N|=r-1$ and
$$
 E=F\gamma,\quad E D_0^{-1}=F\Delta^{-1},\quad
 E B^{-1}=F L^{-1},\quad
 c(B^{-1}E D_0^{-1}A)=c(F N).
$$
The two equalities in (1) beyond the first and
$c(D)+c(A^{-1}D)=r+1$ give
$$
 c(E)+c(ED^{-1})+c(EB^{-1})+c(B^{-1}ED^{-1}A)=r+3.               \tag{6}
$$
If $D=D_0$ and $F$ is full, each term is at most one plus the
length of its second factor above, and the maxima sum to $r+3$.
Therefore
$$
                      \gamma^{-1},\quad \Delta,\quad
                              L,\quad N^{-1}\ \le F .           \tag{7}
$$
Here $c(FG)=1+|G|$ for a full $F$ precisely when $G^{-1}\le F$.
Conversely, starting with the first plane pair, (3), a full $F$
and (7), condition (2) holds and implies transitivity of the pairs
in (1) by summing the binary equations on their orbits. Explicitly,
the first and second comparisons each supply one independent
dependency per joint orbit in their own $r$ rows. The total nullity
is two. Relabelling $x,y$ by $A,B$ gives the same argument with
the second list as reference, proving transitivity of the last
pair. The tree property gives $D_0\le A$ by the same length
calculation above. Thus (7) gives (6), forcing both plane equalities.

Naming the sites along $F$, the four prefixes have at most $4^{4r}$
choices. Recover $B=L\gamma,\ R=\Delta N,\ A=R B$ and then $D,E$.
No register permutation remains.

## Allowing errors in the switches

Suppose $|D D_0^{-1}|\le j$ and put $e=c(F)-1\le j$. For
$G$ in the list $(\gamma,\Delta^{-1},L^{-1},N)$ put
$$
                     d_G=c(F)+|G|-c(FG)\ge0 .
$$
Replacing $D$ by $D_0$ on the left of (6) changes two terms
by at most $j$ each. Hence
$$
                  \sum_G d_G\le 4e+2j .
$$
Join the cycles of $F$ by $e$ transpositions to a full cycle $F_0$.
For each $G$ the integer $g_G$ defined by
$$
      2g_G= r+1-c(G^{-1})-c(F_0 G)
           =1+|G|-c(F_0 G)\le d_G
$$
is nonnegative by the triangle inequality, with parity from the
permutation sign. Use $F_0$ as the order of the names.

At fixed $g=g_G$ there are at most $C_0^r r^{4g}$ possibilities for
$G$. The rotations $G^{-1},G F_0$ give a connected bipartite graph
on the $r$ edges with one face and $r+1-2g$ vertices. Retain a
spanning tree, recorded as a rooted ordered tree, and reinsert the
other $2g$ edges by specifying two corners at each step. At most
$2r$ corners are available each time. Mark the start of the face
to recover all edge names in $F_0$ order. This gives the bound
including loops of length one in either permutation.

The four permutations therefore cost at most $C_1^r r^{12j}$
choices, including their four possible integer parameters. Recording
$F$ relative to $F_0$ and $D$ relative to $D_0$ uses at most another
$C_2^r r^{4j}$ choices for the transpositions. This proves the
stated near-switch bound.

[Checks of the tree words, prefixes and error accounting](verify_switching_three_positive_lists.py)
