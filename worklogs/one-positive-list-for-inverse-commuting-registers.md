# A single positive list for inverse commuting registers

Use the [commuting mother](all-finite-quotients-of-the-commuting-register-mother.md)
on $m$ names, with products acting rightmost first. Impose the numerical
condition $v=s^{-1}$ on the permutations only. Equivalently choose
$H,s$ jointly transitive, and put
$$
 r=sHs^{-1},\qquad v=s^{-1},\qquad K=Hr,\qquad h=s^{-2}.
$$
Write $o$ for the number of components of $r,H$, and assume
$$
                       2c(H)+c(K)=m+2o.                              \tag{1}
$$
This is the plane condition on each component. It is necessary for a
finite abelianization by the commuting mother rank bound.

Let $G$ be the point stabilizer modulo all first returns of $r,H,K,h$
with arbitrary access words. Let $V(i)$ denote the component of $i$
and $j(i)$ its $H$ cycle. Make a connected directed multigraph with
the $o$ components as vertices and one arrow
$$
             j(i)\colon V(i)\longrightarrow V(si)
$$
per $H$ cycle. The target is well-defined since $sH=rs$. Pick any
spanning tree, ignoring directions. Define $\Pi$ with one generator
$y_j$ per arrow and set the tree generators to one. For each $s$ cycle
$C$ take the **one positive word**
$$
          \left(\prod_{i\in C}^{\longrightarrow} y_{j(i)}\right)^{d_C},
          \qquad d_C=\begin{cases}
                        1 & |C|\text{ even},\\
                        2 & |C|\text{ odd}.
                      \end{cases}                                   \tag{2}
$$
Set these words to one, reading in forward $s$ order.

**Theorem.** If $c(s)\ne c(H)-o+1$ then $G$ has infinite abelianization.
If $c(s)=c(H)-o+1$ then
$$
 G=1\iff\Pi=1,\qquad
 G\simeq C_2\iff \Pi\simeq C_2\text{ and }s\text{ has one odd cycle}.
$$
More quantitatively let $A$ be the $s$-cycle by $H$-cycle incidence
matrix of intersection sizes, and delete the tree columns to give $A_0$.
For $b$ odd cycles of $s$,
$$
 \left|G_{\rm ab}\right|=2^b |\det A_0|^2,                           \tag{3}
$$
where a nonsquare matrix or zero determinant denotes infinite order.
In particular either of the small orders above requires
$c(s)=c(H)-o+1$ and $|\det A_0|=1$.

## The based equations

By the [dual normalization](dual-equations-for-the-commuting-registers.md#several-components)
with $q=s^{-1}r^{-1}=H^{-1}s^{-1}$ we have generators $x_i$ and relations
$$
 x_i x_{H^{-1}s^{-1}i}=x_{H^{-1}i} x_{s^{-1}i},\qquad
 \prod_{i\in L}^{\longrightarrow}x_i x_{H^{-1}s^{-1}i}=1
                              \quad(L\text{ an }s^{-2}\text{ cycle}), \tag{4}
$$
and one pin $x_i=1$ at a chosen occurrence of each tree arrow. Our
positive presentation is a quotient, obtained by $x_i=y_{j(i)}^{-1}$.
Indeed the second equations then read reversed inverses of (2), and a
second $s^{-2}$ cycle within an even $s$ cycle just gives a cyclic shift.

We recall the elementary integration used below. On the graph of
$K$ cycles, use one directed edge $i$ from $[i]_K$ to
$[Hi]_K=[r^{-1}i]_K$. The cycles of $H$ and $r^{-1}$ both give closed
walks, each family using all edges once. If group labels $u_i$ have
identity products on these walks then
$$
                     u_i=t_i^{-1}t_{Hi},\qquad t_{Ki}=t_i.            \tag{5}
$$
Indeed each component of $r,H$ gives one connected graph. For a
spanning tree the complementary edges give a connected graph on the
walks, since a cut separating walks would otherwise use only tree
edges. Such a nonempty cut has even degree at every original vertex,
by summing the walks on one side modulo two. The graph on all walks
is connected on this component by its definition. By (1) the
complement is a tree. Normalize tree labels to one by potentials
and peel leaves of the second tree using the walk equations. This
works with repeated vertices, parallel edges and loops.

## The determinant

In additive notation put $u_i=x_i-x_{H^{-1}i}$. The first equations
of (4) assert $u_i=u_{s^{-1}i}$. The possible $u$ before imposing
the other equations are precisely the functions on $s$ cycles
with $A^{\mathsf T}u=0$, since their sums on $H$ cycles must vanish.
We first work over the rationals.

The remaining equations apart from pins ask that $x_i-u_i/2$
have zero sum on each $s$ cycle. Indeed on an even cycle each
$s^{-2}$ orbit sums all $x$ once and subtracts $u$ at half the sites.
On an odd cycle it sums all $x$ twice and subtracts $u$ at all sites.
For any $u$ as above these sums can be made zero by adding constants
on $H$ cycles. To see this, pair the proposed sums with any other
$u'$ in $\ker A^{\mathsf T}$. Both $u,u'$ also have zero sums on $r$
cycles by $s$-invariance. Integrate by (5), additively, so
$$
                u_i=t_{Hi}-t_i=t_{r^{-1}i}-t_i.
$$
We may take $x_i=t_{Hi}$ for computing the pairing. Thus twice the
pairing is $\sum_i u'_i(t_i+t_{Hi})$. On the other hand
$t_{s^{-1}i}$ is a primitive of $u$ in the $r$ direction, and
$-t_{r^{-1}i}$ is another, since
$-t_i+t_{r^{-1}i}=u_i$. They differ by constants on $r$ cycles.
By changing $i$ to $s^{-1}i$ in the sum and then substituting this
second primitive, the same sum is
$-\sum_i u'_i(t_{r^{-1}i}+t_i)$. As $t_{r^{-1}i}=t_{Hi}$ it vanishes.
This proves solvability by ordinary linear duality. Vertex differences
on the component graph further set the pins to zero, without changing
$u$ or any cycle sum.

For fixed $u$, the remaining freedom is exactly $\ker A_0$.
The deleted columns lie in the span of the rest because every
row of $A$ is a circulation on the component graph. Hence
$$
      \dim\operatorname{Hom}(G,\mathbb Q)
          =c(s)+c(H)-o+1-2\operatorname{rank} A_0.
$$
This proves the infinite cases of (3).

In the finite case $A_0$ is square of full rank. For a permutation
$P$ write $(D_P x)_i=x_i-x_{P^{-1}i}$. The first rows of (4)
have matrix $D_s D_H$, with rational kernel precisely the $H$ constants.
The torsion order of its cokernel is $|\det A_0|$. Indeed $D_s$
has saturated image (all integer vectors with zero sums on its cycles),
so this torsion equals the torsion of
$$
 \mathbb Z^m / (D_H\mathbb Z^m +\ker D_s)
           \simeq \mathbb Z^{c(H)}/A^{\mathsf T}\mathbb Z^{c(s)}
$$
by taking $H$ sums. The integral circulations on the component graph
are a saturated sublattice projecting bijectively onto the non-tree
coordinates, by solving at tree leaves. There the index is $|\det A_0|$.

One second row of (4) per $s$ cycle suffices integrally, since on
even cycles the two readings differ by a sum of differences of $u$
at consecutive sites. These $c(s)$ rows and the $o-1$ pins restrict
on the integral kernel of the first rows to a square matrix of
determinant $\pm 2^b\det A_0$. Putting the first rows in Smith form
and using this restricted matrix for the remaining columns proves (3).

## The nonlinear implication

If $G=1$ its quotient $\Pi$ is trivial. If $G\simeq C_2$, (3)
forces $b=1$ and $|\det A_0|=1$. The quotient $\Pi$ surjects onto
$C_2$. Indeed give every arrow sign one modulo two and normalize
on the tree by vertex differences. Every relator is even and the
odd $s$ cycle before doubling witnesses the nonzero sign.

Conversely suppose $\Pi=1$ or $\Pi\simeq C_2$ with $b=1$.
Every even closed walk in the component graph represents the
identity in $\Pi$, since in the second case the sign homomorphism
is an isomorphism. Also $|G_{\rm ab}|$ is respectively $1$ or $2$.
To see this, $\Pi$ has abelianization matrix $A_0$ with $b$ rows
doubled. By the cycle count in the theorem this matrix is square,
so the determinant has absolute value $1$ or $2$ respectively.
In either case $|\det A_0|=1$, and (3) gives the assertion.

In the universal solution to (4) in $G$, put
$u_i=x_{H^{-1}i}^{-1}x_i$. The first equation gives
$$
              u_{si}=x_i x_{H^{-1}i}^{-1}.
$$
The first reading telescopes around $H$ cycles and the second
telescopes on reversing those cycles, which after applying $s$
gives the $r^{-1}$ products. Thus (5) applies. There are constants
$a_j,b_j$ on the $H$ cycles such that
$$
             x_i=a_{j(i)} t_{Hi}=t_{si}^{-1} b_{j(i)}.               \tag{6}
$$
For the second equality use
$t_{Hsi}=t_{r^{-1}si}=t_{sH^{-1}i}$. The second rows of (4)
now telescope to products of
$b_{j(i)}a_{j(s^{-1}i)}$ in $s^{-2}$ order.

Take two copies, $+,-$, of each vertex in the component graph,
making each arrow change sign, and give the lifted arrows starting
at $+,-$ respectively the forward labels $a_j^{-1},b_j^{-1}$.
The products just found, read backwards and inverted, are exactly
the lifts of (2). On even cycles the two $s^{-2}$ readings account
for both starting signs, and on odd cycles one walk visits both.
These labels are therefore vertex differences
$$
           a_j^{-1}=U_{V(i),+}^{-1}U_{V(si),-},\qquad
           b_j^{-1}=U_{V(i),-}^{-1}U_{V(si),+},\qquad j=j(i).         \tag{7}
$$
Indeed a closed walk upstairs projects to an even closed walk
downstairs. The presentation with tree generators killed is just
the group of based walks modulo the relators, by adjoining access
paths in the tree. Free cancellations and insertions of relators
downstairs lift at either starting sign, so the lifted walk has
identity label. Integration along paths separately on each component
proves (7). Take $U_{v_0,-}=1$ at a base vertex.

Set $d_i=U_{V(i),+}t_i U_{V(i),-}^{-1}$. Equations (6),(7) give
$$
      d_{Ki}=d_i,\qquad d_{si}=d_{Hi}^{-1},\qquad
      x_i=U_{V(si),-}^{-1}d_{Hi} U_{V(i),-}.                         \tag{8}
$$
Conversely the group $D$ on the $d_i$ with just the first two
relations of (8) is a free product with one infinite cyclic or
order-two factor for each component of the identifications. In
$D$, the unpinned values $x_i=d_{Hi}$ satisfy both sides of the
first equation of (4) with value one, since
$d_{sH^{-1}s^{-1}i}=d_{r^{-1}i}=d_{Hi}$, and all the other products
are one too. Normalize these values by the last formula of (8)
using potentials on the component graph, uniquely specified by
the pins and the root. This preserves (4), since the two terms
on each side of its first equation have the same outer endpoints
and the second products are closed. We obtain a homomorphism
$G\to D$. The $d$ constructed in $G$ give a map $D\to G$ whose
composition after this map is the identity, by uniqueness of the
normalization in (8).

For clarity, any subgroup of $D$ is a free product of infinite
cyclic and order-two factors. Take the graph of right cosets of
the subgroup with one directed arrow per infinite cyclic generator,
and one undirected edge per involution, allowing a fixed coset to
give an undirected loop. An inverse traversal of a directed edge
uses the inverse letter. Reduced based walks are precisely subgroup
elements by the reduced word rule, with either direction along
an involutive loop giving the same letter. Contract a spanning tree
using tree access paths. The remaining generators are free except
for the squares on the involutive loops. This proves the assertion
also for an infinite graph.
Since $G$ embeds in $D$ and has abelianization of order one or two,
it is trivial or $C_2$ respectively.

The cycle count in the theorem matters. On $H=(1\,2)(3\,4)$,
$s=(1\,3)(2\,4)$ we have $\Pi=1$ but $c(s)=2>1=c(H)-o+1$.
On an odd full cycle $H$ of length at least three with $s$ a
reflection we have $\Pi=C_2$ and one odd cycle of $s$, yet
$c(s)>1=c(H)-o+1$. Both examples satisfy (1).

## Lower count

Thus one can start with any connected directed multigraph and positive
cyclic walks. At every arrow give all of its occurrences a single
cyclic order. At each vertex form the bipartite graph whose two
classes are its incoming and outgoing arrow ends. A visit in a walk
joins its incoming end to the next outgoing end. Require each link
connected plane with the **same** occurrence orders at both ends of
each arrow. Every arrow must occur. Require as many walks as the
cycle rank of the directed graph and one of the following.

* All walks are even and their tree-pinned group is trivial.
* There is just one odd walk. With this word squared, the
  tree-pinned group is $C_2$.

Take the occurrences as sites, $s$ the walk successor, and $H$ the
order of occurrences at each arrow. Then $sHs^{-1}$ is the incoming
rotation on the next occurrence, so the link hypotheses are exactly
(1) with one component per vertex. Connectivity of the graph and
of its links gives transitivity. Conversely the directed graph,
walks and orders are recovered from $H,s$ up to isomorphism by
the construction above. No tree choices need be counted.

For total walk length $m$ before doubling the odd word, and
$d=1$ or $2$ in the respective cases, the number of these systems
up to isomorphism is therefore at most
$$
                 576\,54^{6m}\binom{54md-1}{d-1}\,S_{1296md}
$$
by the commuting mother count. An unbounded logarithmic
rate for this one positive list, including its occurrence orders,
suffices for the superexponential lower bound.

[Direct checks](verify_inverse_registers.py) compare integral orders,
the potential identity, and group solutions on small actions.
