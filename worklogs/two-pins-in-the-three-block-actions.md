# Two pins in the three-block actions

Use rightmost-first permutation products and path-order group labels.
A pair $L,M$ on $d$ names is plane transitive if it is transitive and
$c(L)+c(M)+c(LM)=d+2$, where $c$ counts cycles, including singletons.

Choose $p^2=1$, a name $r$ with $pr\ne r$, and permutations $E,F$.
Set
$$
                 C=Ep,\qquad H=pF,\qquad T=CH=EF.
$$
Require both $E,F$ and $C,H$ to be plane transitive. Give one letter
per cycle of each of $C,H,T$, denoted by $y_i,t_i,v_i$ respectively
on the cycle containing $i$. Pin $y_r=t_r=v_r=1$. Use the equations
$$
 t_i^{-1}y_i=
 \begin{cases}
  1 & i\in\{r,pr\},\\
  v_i^{-1}v_{Ei}v_{pi}^{-1}v_{Epi} & \text{otherwise}.
 \end{cases}                                                     \tag{1}
$$
The $r$ equation is automatic, leaving $d-1$ equations on $d-1$
letters. Write $L_d$ for the number of these inputs up to simultaneous
renaming for which the group is trivial. Then
$$
       L_d\le 3d\cdot48\cdot 8^{12d}
                   \sum_{s=1}^{8d} S_{192d+4s}.                  \tag{2}
$$
A sufficient condition below tests only the directed edges between
$T$ cycles. It includes examples with $c(F)$ proportional to $d$.

## Derivation in the commuting mother

Take the [three-block action](character-defects-in-three-block-actions-of-the-commuting-mother.md)
with $J=R=1$. Thus $a,A$ exchange blocks 0 and 1 via $1,p$
respectively in both directions, and act by $H,1$ on 2.
The generators $b,B$ exchange blocks 1 and 2 via $1,p$
respectively and act by $1,pE$ on 0. The mixed pair
$b(Ba)b^{-1},bA$ is plane transitive by the hypothesis on $E,F$.
Consequently we may set these two families of arrow labels to one.
Use the [two-letter presentation](signed-permutations-of-three-consecutive-letters-in-the-mother.md#the-change-of-presentation-on-arbitrary-sites)
$$
 h_i g_{Ai}=g_i h_{a^{-1}i},\qquad g_i h_{Bi}=h_i g_{b^{-1}i},
 \qquad (\ell_i(a),\ell_i(A),\ell_i(b),\ell_i(B))=
       (g_{aAi}^{-1},h_{Ai},h_i^{-1},g_{b^{-1}i}).
$$

Use the pure $a$ return on the blocks it exchanges and the pure $b$
return on the blocks it exchanges. The letters by block now have the
form
$$
                 g=(u,u^{-1},w),\qquad h=(Y\circ p,z^{-1},z).
$$
Indeed the pure returns have length two. In the first equation the
two exchanged blocks both give $Y_{pi}=u_i z_i^{-1}u_{pi}$.
In the second the two exchanged blocks give $w_i=z_i u_i^{-1}z_{pi}$.
Introduce $D_i=u_{pi}^{-1}Y_i=z_{pi}^{-1}u_i$. Equivalently
$$
 u_{pi}=Y_iD_i^{-1},\quad w_i=z_iD_i^{-1},\quad
                 z_i^{-1}Y_i=D_{pi}D_i.                          \tag{3}
$$
The remaining two equations are
$$
     Y_{Ci}=D_iY_iD_i^{-1},\qquad z_{H^{-1}i}=D_i z_iD_i^{-1}.     \tag{4}
$$
These changes are reversible by (3).

On block 0 at $pi$, the steps $b,B$ lead to $pCi$ and read
$Y_i^{-1}u_{pi}=D_i^{-1}$. Use their product around each $C$ cycle
except the cycle of $r$, where the pure $b$ return at $pr$ pins
$Y_r=1$. On block 2 at $i$, the steps $A^{-1},a^{-1}$ lead to
$H^{-1}i$ and read $z_i^{-1}w_i=D_i^{-1}$. Use their product
around each $H^{-1}$ cycle except the cycle of $r$, where the pure
$A$ return at $r$ pins $z_r=1$. Each chosen vector is primitive in
its orbit lattice since it is the shortest return along a primitive
direction. The total length is
$$
 s=4c(p)+4d-2|[r]_C|-2|[r]_H|+2\le 8d ,
$$
where brackets denote cycles. Apply the [independent lattice word
transfer](independent-lattice-words-on-the-two-commuting-pairs.md)
on $3d$ sites. The block projection has at most three choices since
the generator action on the three blocks is prescribed and the action
on sites is transitive. The swaps by the identity identify the
three copies of the names. This recovers $p,H,pE$, hence $E,F$,
and an extra $d$ choices give the mark. This proves (2) once we
identify the presentation.

## Integrating the cycle equations

Use the connected bipartite graph with vertices the cycles of $C,H$
and edges the names. Its other graph has vertices the $T$ cycles
and each directed edge $i$ goes from $[i]_T$ to
$[Ci]_T=[H^{-1}i]_T$. This graph is connected since $C,T$ act
transitively. Order its ends in each $T$ cycle by listing
the outgoing end of $i$ followed by the incoming end of $Hi$.
After crossing an edge and taking the next end, the outgoing ends
follow $C$ and the incoming ends follow $H$. Hence its circuit count
is $c(C)+c(H)$, giving plane equality.

The prescribed cycle products of $D_i^{-1}$ hold precisely when
there exist pinned values on the $T$ cycles satisfying, for $i\ne r$,
$$
                         D_i=v_{Ci}v_i^{-1}.                    \tag{5}
$$
To prove this, take a spanning tree of the bipartite graph containing
$r$. The complementary edges connect the $T$ cycles. Indeed any cut
of the latter graph gives an even subgraph of the bipartite graph,
since a full $C$ or $H^{-1}$ circuit crosses it evenly. A nonempty
such subgraph cannot be supported on the tree. By the plane equality
these complementary edges are a spanning tree of the $T$ graph.
Determine $v$ by (5) there, pinning $v_r=1$. Change each remaining
label $D_i^{-1}$ to $v_i^{-1}D_i^{-1}v_{Ci}$. The cycle products
are still one and every edge off the bipartite tree has identity
label. Remove leaves of that tree toward the edge $r$. Each removed
vertex has a cycle equation forcing its one remaining edge to have
identity label. This proves (5), and the converse follows by
telescoping.

Equation (3) at $r$ sets $D_r=D_{pr}^{-1}$. Define
$y_i=v_i^{-1}Y_iv_i$, $t_i=v_i^{-1}z_iv_i$. By (4) these are constant
on the respective cycles of $C,H$, since missing one arrow from a
cycle leaves it connected. The omitted transport equations at $r$
hold because both endpoint values are one. Conjugating the last
equation in (3) by $v_i$ now gives exactly (1), including the
identity product at $pr$. All auxiliary letters have unique inverse
formulas, so this is an isomorphism.

## An integral test

Let $R$ be the $d$ by $c(T)-1$ integral matrix with
$(Rv)_i=v_{Ci}-v_i$, omitting the pinned column. For each $p$ orbit
$O$ other than $\{r,pr\}$ put $s_O=\sum_{i\in O}R_i$, a row vector.
The abelianization of (1) has square presentation matrix
$$
                 \sum_O \frac{2}{|O|}s_O^{\mathsf T}s_O.           \tag{6}
$$
Indeed the columns of $R$ form an integral basis of the cycle
lattice of the bipartite graph. The sums on each $C,H$ cycle vanish,
and restriction to the complement of its spanning tree is unimodular
by the other spanning tree just proved. Eliminate the $y,t$ letters
using the bipartite tree, starting with both pins at edge $r$.
The other equations test the right sides against an integral cycle
basis, so one may use $R^{\mathsf T}$. The unpinned right sides are
$(Rv)_i+(Rv)_{pi}$ in additive notation, giving (6).

For (6) to be unimodular, exactly $c(T)-1$ of the $s_O$ must be
nonzero, all on two-element orbits, and they must form an integral
basis. This is sufficient for trivial abelianization too. In fact
Cauchy–Binet expresses the determinant as a sum of squared maximal
minors of the rows, weighted by the products of $2/|O|$. A single
unit minor must account for the entire sum. Any extra nonzero row
could replace some basis row to yield another nonzero minor.

The second pin matters. With only $Y_r=1$ and the ordinary $H^{-1}$
cycle product through $r$ restored, (5) holds also at $r$. The same
calculation includes every orbit in (6). Their row sum is zero, so
if $c(T)>1$ unimodularity is impossible.

## A sufficient condition for the full group

View each $p$ orbit as a packet of directed edges $i$ of the $T$
graph. Allow fixed points only on loops. Discard packets with zero
row sum $s_O$, now defining the row sum even for the marked packet.
For the remaining packets suppose the two edges can be ordered as
a directed path
$$
                   i\colon a\longrightarrow b,\qquad
                   pi\colon b\longrightarrow c
$$
of $T$ cycles, allowing $a=b$ or $b=c$. Replace it by $a\to c$.
If these replacements form one directed cycle through all the
$T$ vertices, with the marked packet on this cycle, (1) is trivial.

To see this, write $\lambda_i=t_i^{-1}y_i$. A discarded packet has
$\lambda_i=1$ because its two edges are opposite or both loops, or
it is a single loop. For a path packet the two $\lambda$ values
coincide and are $v_a^{-1}v_c$ except that both are one for the
marked packet. At each vertex of the $T$ graph,
$$
             \prod_{i\text{ in its }T\text{ order}}
                          \lambda_i^{-1}\lambda_{Hi}=1            \tag{7}
$$
by telescoping the $y$ values. Each passage through an intermediate
vertex pairs two inverse occurrences in (7). These pairs are
noncrossing. Indeed at $b$ the two occurrences are the outgoing end
of $pi$ and the incoming end of $i$. Replace $C,H$ by $E,F$ in
the graph construction on the same $T$ vertices. At each incoming
slot indexed by $Hj$, the new incoming label is $Fj=pHj$.
Thus the two occurrences are exactly the ends of the **loop**
$pi$ in this second graph. Its plane equality forbids alternating
ends of two loops. For a direct count, two alternating loops at
one vertex have just one circuit. Extending to a spanning connected
subgraph by tree edges preserves this count and adding each other
edge increases it by at most one, two short of plane equality.

At a vertex incident to a packet already known to have value one,
remove those known occurrences. Besides the other endpoint on the
directed cycle, only noncrossing inverse pairs remain. Start the
cyclic product at this remaining endpoint and cancel from the
innermost pairs outwards. Equation (7) forces that endpoint to have
value one too. Starting from the marked packet this kills every
$\lambda$. The unmarked cycle edges connect all vertices, so all
$v$ are one. The bipartite graph and the pins then kill $y,t$.

In fact, when $c(T)>1$ and every packet of nonzero row sum has
the path form, the integral test is sufficient. Unimodularity
requires the unmarked replacements to form a spanning tree, since
their rows are simple edge differences. The marked row is nonzero
because the sum of all rows is zero and the other nonzero rows
are independent. Adding its edge balances the indegree and outdegree
at every vertex. A connected balanced graph with as many edges as
vertices is a single directed cycle.

For example take $k\ge 2$ and $2k$ names in order
$a_0,b_0,a_1,b_1,\ldots,a_{k-1},b_{k-1}$. Match $a_i,b_i$ by $p$.
Let $C$ be this full order, $T$ the cycle
$(a_0,b_0,b_1,\ldots,b_{k-1})$ fixing the other names, and
$H=C^{-1}T$. Then $H$ swaps $b_i,a_{i+1}$ for $i<k-1$ and fixes
the two remaining names. Also $E=Cp$ rotates the $a$ names and
fixes the $b$ names, and $F=pH$ is full. Both plane equalities
follow. The packet paths go from the cycle of $a_i$ through the
cycle of $a_0$ to the cycle of $a_{i+1}$ with cyclic subscripts.
One can equally take $(C,H,E,F)$ to be
$(H^{-1},C^{-1},F^{-1},E^{-1})$. The $T$ cycles are unchanged as
sets and the same paths work, now with $c(F)=k+1$.

## Every choice of slopes forces the other three plane equalities

For this section keep only $p^2=1$ and $E,F$ plane transitive.
No marked name is needed. Denote the orbit count of a pair by
$o(L,M)$ and put
$$
    2g(L,M)=d+2o(L,M)-c(L)-c(M)-c(LM).
$$
For the three-block action above with **any** choices of primitive
orbit words, its rational character dimension satisfies
$$
                 b_1\ge g(C,p)+g(H,p)+g(C,H).                   \tag{8}
$$
In particular a finite stabilizer quotient requires all three
pairs to be plane on each component.

In fact imposing *all* loops of both commuting pairs gives exactly
the four-matching group of the table $1,C,E,T$. To check this, first
use (3)–(4). The pure $b$ on block 0 and pure $A$ on block 2 give
$Y=z=1$. Then $D_{pi}=D_i^{-1}$ and the mixed local loop
$B,b^{-1}$ on a fixed name of $p$ gives $D_i=1$. On a two-element
$p$ orbit both swapped actions have period lattice $2\mathbb Z^2$.
Both squares have identity labels by (3) and $Y=z=1$. On a fixed
name the extra relation just imposed makes all swapped labels
trivial. On the two remaining blocks the residual equations are
precisely the products of $D_i^{-1}$ around $C,H^{-1}$ cycles.

For comparison label the arrows of the four matchings from one
shore to the other, imposing each two-colour return and pinning a
tree. The arrows of $1,E,T$ can all be made trivial by site changes
since $E,F$ is plane transitive. Explicitly set the identity arrows
to one, then the $T$ arrows by their cycle products. On the graph
with vertices the $T$ cycles integrate the $E$ arrows by the
two-tree argument above, using the $E,F^{-1}$ products. The
remaining $C$ arrows, with labels $D_i^{-1}$, have products on
$C,E^{-1}C=p,T^{-1}C=H^{-1}$, giving the asserted identification.

Put $m=d-c(p)$, $q=o(C,p)$, $h=o(H,p)$ and $k=o(C,H)$.
A rational character of the all-loops quotient is an antisymmetric
vector $x_{pi}=-x_i$ whose sums on all $C,H$ cycles are zero.
There are $m$ variables. In the $c(C)+c(H)$ rows there are $q$
dependencies given by summing the $C$ rows per $(C,p)$ component,
$h$ more by summing the $H$ rows per $(H,p)$ component, and $k$
given by taking the difference of the two sums per $(C,H)$
component. The first two families have disjoint supports. A linear
combination of the last family lying in their span has coefficients
constant on all three component partitions. These are globally
constant since $C,H,p$ generate a transitive action. The overlap
therefore has dimension one. Every such character factors back
to the quotient for any one slope per orbit, giving
$$
 b_1\ge m+q+h+k-1-c(C)-c(H)=g(C,p)+g(H,p)+g(C,H).
$$
The equality uses $Cp=E$, $pH=F$ and $c(E)+c(F)+c(T)=d+2$.

## Selecting the orbit sums independently

Still take only $p^2=1$ and $E,F$ plane transitive, now requiring
$g(C,H)=0$. In each $(C,H)$ component choose one name for a $Y$
pin and use all the $H^{-1}$ products. On swapped blocks 0 and 1
retain the pure $a$ returns. Select an arbitrary subset $\mathcal S$
of $p$ orbits. On swapped blocks 1 and 2 use the following choices.

| Orbit | Steps | Resulting $z_i^{-1}Y_i$ |
| --- | --- | --- |
| Unselected | $B,B$ | $1$ |
| Selected pair | $b,b$ | $D_{pi}D_i$ |
| Selected singleton | $B,b^{-1}$ | $D_i$ |

All words remain primitive. To check the table, now write
$h=(Y\circ p,\mu,z)$. The equations on the swapped blocks read
$$
 \mu_i=u_i^{-1}Y_{pi}u_{pi}^{-1},\qquad
 u_i^{-1}z_{pi}=\mu_i w_i,\qquad w_i\mu_{pi}=z_i u_i^{-1}.
$$
Put $D_i=u_{pi}^{-1}Y_i$. Thus $\mu_i=D_{pi}D_iY_i^{-1}$.
For $B,B$ one has $w_i=u_{pi}$, forcing $z_i=Y_i$.
For $b,b$ the calculation is (3). For a selected singleton the
loop gives $w_i\mu_i=1$, forcing $z_i=u_i$. In all cases
$w_i=z_iD_i^{-1}$ and the table implies both equations involving
$w$. Thus (4) and the cycle labels are unchanged.

Now (5) holds everywhere, by taking a spanning tree per component
and using all vertex equations except the one replaced by a $Y$
pin. Pin $v$ at the chosen name of each component as well. There
are no $t$ pins. The exact equations have left side $t_i^{-1}y_i$
as in (1). On an unselected orbit the right side is one, on a
selected pair it is the four-letter expression in (1), and on a
selected singleton it is $v_i^{-1}v_{Ci}$. The integral matrix
becomes
$$
                    \sum_{O\in\mathcal S}s_O^{\mathsf T}s_O,
$$
with the $k$ pinned columns omitted. This follows by the same
cycle-basis elimination in each component. In particular a
singleton can contribute with coefficient one. The total word
length is at most $8d$ as before.

[Free-word substitutions, integral determinants and examples](verify_two_pins_three_blocks.py)
