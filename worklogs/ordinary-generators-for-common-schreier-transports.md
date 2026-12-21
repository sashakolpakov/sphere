# Ordinary generators for common Schreier transports

Consider the [partial table decoder](quotients-of-partial-schreier-tables-by-common-transformations.md)
with total maps, local quotient sets, and free identifications across
orbits. The following necessary condition applies when the total maps
also lift **walks**. The walks can use arbitrarily many steps. The
condition allows block systems and many-to-one maps inside the partial
table. The number charged is the number $s$ of extra identifications
after allowing all the free rules.

## The path hypothesis

Write $X$ for the $m$ sites upstairs, $Y$ for a transitive target and
$\pi:X\to Y$ for the given projection. Use $R$ for the graph of
supplied arrows on $X$, and $D$ for the total maps upstairs. Each
generator arrow of $Y$ is represented by a supplied arrow.
An element $d\in D$ induces a permutation $\bar d$ on $Y$.

Fix a group $G$ and label each target generator arrow by an element of
$G$, traversing backwards with the inverse. Assume labels on closed
walks at a fixed root give all of $G$. Multiply in traversal order.
One obtains such labels from any quotient of the group of based walks
by pinning a spanning tree. Give each supplied arrow its target label.

For each $d\in D$ and $y\in Y$ fix a label $b(y,d)$. Require that
for **every** $i\in X$ there is a walk in $R$ from $i$ to $di$
with label $b(\pi(i),d)$. The walks need not be specified to the
decoder. The graph $R$ may include auxiliary edges, labelled by target
walks, to realize these paths. Include these edges when computing
components and loop groups of $R$.

For instance the hypothesis holds when each total map follows a common
mother word by paths in $R$, and the target labels respect the mother
relations. It also holds if the paths agree only in the indicated
quotient. Equality of endpoints downstairs alone does not imply it.

For each component $P$ of $R$ let $H_P$ be the group of labels of
loops in $P$ at one site. Its conjugacy class is independent of
the choice of site. Write $p$ for the number of such components.
Each weak component $C$ of the $D$ arrows is in some $P(C)$.
Its image is one orbit $O_C$ of the induced permutations. Set
$$
                 f_C=\min_{y\in O_C}|C\cap\pi^{-1}(y)|.
$$
In particular $f_C\ge1$. Write $d(G)$ for the least number of
ordinary generators.

**Theorem.** Suppose $G$ is torsion-free. If $s$ supplied point
identifications and the free rules align all the local quotient sets
above each orbit, then
$$
 d(G)\le s-p+1+\sum_P d(H_P)
      +\sum_{C:\,H_{P(C)}\ne1}\lfloor\log_2 f_C\rfloor .           \tag{1}
$$
For arbitrary $G$ include all $C$ in the last sum. This applies also
with $s=c-o$ for $c$ weak components and $o$ target orbits, by
identifying one point per nonrepresentative component. In a genuine
transitive cover of one orbit the extra term is at most the binary
logarithm of the covering degree.

## One weak component

Give the $D$-orbit graph on $O_C$ the labels $b(y,d)$ on its arrows.
Choose $i_C\in C$ over a minimizing $y_C$. Denote the group of labels
of based walks of the orbit graph at $y_C$ by $K_C$. Base $H_{P(C)}$
temporarily at $i_C$. Then
$$
                [K_C:K_C\cap H_{P(C)}]\le f_C .                   \tag{2}
$$

Indeed follow any positive closed walk at $y_C$ starting upstairs at
$i_C$. The sequence of maps is always defined. Its witnessing walks
in $R$ stay in $P(C)$, and its final point is in the designated
fibre in $C$. Two positive walks ending at the same lift have labels
$u,v$ with $uv^{-1}\in H_{P(C)}$. Thus the positive walks reach at
most $f_C$ right cosets $H_{P(C)}u$. Their coset set is invariant
under right multiplication by positive loop labels. Finiteness and
injectivity make it invariant under the inverses as well.

Positive loop labels generate $K_C$ as a group. To see this, choose
a positive path from the root to each site of the orbit and one
back, possible since the generators are permutations of a finite
set. Write $a_y$ for the outward path and take $a_{y_C}$ empty.
For an arrow $y\to z$ the based loop $a_y(y\to z)a_z^{-1}$ is a
product of one positive loop and the inverse of another, using the
same return path from $z$ in both. These loops and their inverses
generate by telescoping. This proves (2), without reversing a map
upstairs.

If $H_{P(C)}$ is trivial and $G$ torsion-free, (2) makes $K_C$
trivial. Otherwise at most $\lfloor\log_2 f_C\rfloor$ extra elements
together with $K_C\cap H_{P(C)}$ generate $K_C$. Adjoin an element
outside the current subgroup until it equals $K_C$. Each such step
reduces the remaining index by at least a factor of two.

## Paid and free identifications

Add to $R$ the $s$ paid identifications as edges with label one,
giving a graph $R^+$. This graph is connected. In fact local
identifications within $C$ stay inside a component of $R^+$.
Extending the identification of one point by equivariance stays
inside too, since $D$ steps have witnessing walks there. Composing
identifications and propagating along two supplied arrows with
the same generator, forwards or backwards, preserve this property.
At completion every fibre lies within one component. Coverage of
the arrows of the connected target proves connectivity.

Take a root of $R^+$ above the chosen target root. For each $i$ choose
a path in $R^+$ from this root to $i$ and let $h_i$ be its label.
Use the empty path at the root. Let $H$ be the group of loop labels
in $R^+$ based there. A tree inside each $P$ extended by $p-1$
paid edges gives
$$
                      d(H)\le s-p+1+\sum_P d(H_P).
$$
Let $H^+$ be generated by $H$ and the groups
$h_{i_C}K_C h_{i_C}^{-1}$ for all $C$. Since $H$ already contains
the similarly conjugated groups of loops in $P(C)$ at $i_C$,
(2) gives the claimed budget for $H^+$.

To see that this suffices, give site $i$ the right coset $H^+h_i$.
Any path of label $u$ in $R^+$ from $i$ to $j$ gives
$H^+h_j=H^+h_i u$. We claim that **every pair aligned during
decoding has equal cosets**.

* Within $C$, follow weak $D$ paths from $i_C$ to the two points,
  using the witnessing walks in $R$ in either direction. Equal
  target points mean the first projected orbit walk followed by
  the reverse of the second is a loop in the orbit graph. The
  inclusion of $h_{i_C}K_C h_{i_C}^{-1}$ gives the claim.
* A paid edge preserves the coset. Extending an aligned pair by
  positive $D$ steps right multiplies both cosets by the same labels
  $b(y,d)$. All local quotient points are reached this way.
* Propagation across two equally labelled generator arrows from
  aligned points right multiplies both cosets by the same target
  arrow label. In the backward direction the two target sources
  also agree, since the generator acts by a permutation, and the
  inverse labels agree. Composition preserves equality.

At completion the coset depends only on $y\in Y$. Every generator
arrow carries its source coset to its target coset by its label.
All loops at the target root therefore fix $H^+$ under right
multiplication. Their labels generate $G$, so $H^+=G$, proving (1).

## Application to vertex charts of the flag mother

Use the [packet quotients](normal-generation-and-the-cost-of-packet-squares.md)
$G_L$ obtained by keeping all returns except those of a set $L$ of
original edges. On the target flags label the steps inside a packet
by one and a crossing by the corresponding oriented edge of $Q$,
using a tree to read these in $G_L$ or a quotient thereof. These
labels respect the mother relations. The $A_4$ factor stays in a
packet, and the $S_3$ factor uses just the two ends of one face,
so a closed word in that factor crosses the face equally often in
the two directions. The labels of loops generate the whole quotient
since any packet walk lifts by using the $A_4$ moves at each packet.

Suppose every component of $R$ reads within a vertex chart $Q_x$
for a single $x$ assigned to that component. This includes all
auxiliary edges. Its loop image in $G_L$ is trivial when $x$ is not
incident to $L$, since the face circuits of that plane chart are
precisely the returns at $x$.

Use the family in the linked proof with $t$ vertex-disjoint supports
$L_j$, $N=\Theta(t)$ and the full normal generation test satisfied.
For each $j$ use the quotient
$$
              J_t=\langle a,b_1,\ldots,b_t\mid
                         ab_i a=b_i a b_i\rangle
$$
of $G_{L_j}$ **before** taking its finite affine quotient.
The affine quotient proves $d(J_t)=t+1$ as there. The group $J_t$
is torsion-free. Each two-letter factor is
$\langle u,v\mid u^2=v^3\rangle$ by $u=ab_i a$, $v=ab_i$ with
$a=v^{-1}u$, $b_i=u^{-1}v^2$. This amalgamates two infinite cyclic
groups along an infinite cyclic subgroup. The $t$ factors in turn
amalgamate along $a$, of infinite order by exponent sum. In a free
product with amalgamation any element of finite order is conjugate
into a factor, since a cyclically reduced word of length at least
two has reduced powers of unbounded length. This proves the claim.

Assume the path hypothesis in all $t$ quotients, in particular if
the maps follow common mother words using paths in $R$. Each
component $P$ can contribute to the last two sums of (1) for
at most one $j$. Its group needs at most $\beta(P)$ generators.
Also $\lfloor\log_2 f_C\rfloor\le |C|-1$. Thus
$$
             t(t+1)\le t(s-p+1)+\beta(R)+m-c.
$$
For linear-size charts with linearly many arrows this forces
$s\ge t-O(1)=\Omega(N)$. This rules out obtaining the unrestricted
exponential bound by making $s$ sublinear on such charts.

The path hypothesis matters. For a target directed $n$-cycle take
as $R$ the directed path of length $n$ going once around it. Use
one total map following the path except at its end, which maps to
the first positive position. It induces the cyclic shift, has
one weak component and needs no paid alignments. In the additive
group $\mathbb Z$ label the first target step by $1$ and all
others by zero. The two lifts
of the start then require labels differing by one on their paths
to the same next position, violating the hypothesis. The sole
chart is a tree with trivial loop image. Applying (1) to arbitrary
induced permutations without compatible transports would give the
false bound $1\le0$ here.

[Transport and coset checks](verify_common_schreier_transports.py)
