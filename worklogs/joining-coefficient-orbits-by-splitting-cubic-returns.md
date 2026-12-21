# Joining coefficient orbits by splitting cubic returns

Use the [simultaneous ternary test](adding-all-cycle-products-to-a-cubic-lift-by-ternary-insertions.md)
and compose rightmost first. On $n$ names take $K^2=YKZ$ with
$\langle Y,Z,K\rangle$ transitive. Let $\mathcal V$ be the $d$
orbits of $\langle Y,Z\rangle$. Write $v(i)$ for the orbit of $i$.
Suppose $J_0$ preserves each orbit and on each we have
$$
        L_0=J_0Z^{-1}Y^{-1}\ \text{full},\qquad
        Y^{-1},\ J_0Y^{-1}\le L_0.
$$
Write $M_0=J_0^{-1}K$. Give the arrow
$v(i)\to v(Ki)$ the letter $u_i$. Set any spanning tree of these
arrows equal to one. Impose
$$
        u_i u_{Ki}=u_{Zi},\qquad W(M_0;u)=1.                      \tag{1}
$$
The first equations are path equalities since $K^2=YKZ$ and
$v(Zi)=v(i)$. The cycle words in the second system are closed paths.

**Theorem.** There is a single $J$ such that
$$
 L=JZ^{-1}Y^{-1}\ \text{full},\qquad
 Y^{-1},\ JY^{-1}\le L
$$
and the group in (1) with the tree set to one is isomorphic to
$$
   \langle u_i\mid u_i u_{Ki}=u_{Zi},\ W(J^{-1}K;u)=1\rangle       \tag{2}
$$
with no tree convention. No additional condition on the orbits or
their order is required. The number of simultaneous conjugacy classes
of $(Y,Z,K,J_0)$ with trivial (1) is at most
$$
                         C^n\sum_{28n+2\le N\le56n+4} S_N.        \tag{3}
$$

## Simultaneous splits and joins

The incidence graph of $\mathcal V$ and the $M_0$ cycles, with one
edge for each site, is connected. Indeed $v(M_0i)=v(Ki)$ and the
$K$ arrows connect $\mathcal V$. Choose a spanning tree in this
bipartite graph. On each $M_0$ cycle list its incident **tree** sites
$a_1,\ldots,a_s$ in the cyclic order of that cycle. Their coefficient
orbits are distinct since the edges belong to a tree.

At this cycle take the transpositions
$$
                 (a_1\ a_s),\ (a_1\ a_{s-1}),\ldots,(a_1\ a_2)
$$
in the order of application, by left multiplication. Each splits
the current cycle. Equivalently these operations cut the cycle just
before every $a_j$ and close the resulting arcs separately. For
$s=1$ there is no change. The $d-1$ transpositions over all cycles
form a tree on $\mathcal V$, because they replace each cycle vertex
of the incidence tree by a star on its incident vertices.

Let $Q$ be their product in the stated convention and put
$J=J_0Q^{-1}$. Now
$$
       J^{-1}K=QM_0,\qquad L=(J_0Q^{-1}J_0^{-1})L_0.
$$
On $L_0$ those conjugate transpositions act as joins. At any step
the two orbits involved lie in different components of the forest
of edges so far. Thus they have different cycles before the join.
The same argument applies to $J_0Z^{-1}$ and $J_0Y^{-1}$ even
though each may initially have several cycles in an orbit. It gives
$$
 \begin{aligned}
  c(L)&=1,\\
  c(Y)+c(JZ^{-1})&=n+d-(d-1)=n+1,\\
  c(Z)+c(JY^{-1})&=n+d-(d-1)=n+1 .
 \end{aligned}
$$
These are the two prefix equalities as required.

## Why the new words remove exactly the tree freedom

At a cycle in the preceding construction put $a_{s+1}=a_1$.
Let $w_j$ be the product of the old arrows from $a_j$ up to but
excluding $a_{j+1}$, going once around when $s=1$. This is a path
from $v(a_j)$ to $v(a_{j+1})$. The new products are exactly
$w_j=1$ for all $j$. Equivalently require the old product
$w_1\cdots w_s=1$ and just $w_j=1$ for $1\le j<s$. The latter
paths, over all cycles, constitute a tree on $\mathcal V$.
They replace each cycle vertex of the incidence tree by a path
instead of a star. These paths can be long and need not be single
$K$ arrows.

Here is the tree change over an arbitrary group, including paths
that repeat arrows. Multiply each arrow label by
$$
                   u_i\longmapsto
           f_{v(i)}^{-1}\,u_i\,f_{v(Ki)}.
$$
Every path product changes only at its endpoints. The cubic equations
and the old cycles are preserved. Fix $f$ equal to one at a root
orbit. There is exactly one such change making a specified tree of
path products trivial. Along a tree edge with old product $w$ and
endpoints $v,v'$ it requires $f_{v'}=w^{-1} f_v$. Propagate from
the root, using the inverse equation when needed. Thus normalization
on the original arrow tree and normalization on the new path tree
are mutually inverse on their respective solution sets. Indeed
composition of two changes is again a change fixed at the root,
and the only change preserving a tree already normalized is the
identity. All these substitutions are words, proving the group
isomorphism including when there are no tree edges.

To recover the original data, take first returns of $L$ to each
$\langle Y,Z\rangle$ orbit. Joining two distinct cycles by swapping
outputs preserves each old cyclic order on restriction. Induction
over the joins therefore recovers $L_0$ and $J_0=L_0 YZ$.
Thus (3) follows by applying the simultaneous ternary test with a
numerical full clock. In particular no cost for naming the incidence
tree or the order of its cuts enters the count.

## The stabilizer form on an imprimitive lift

Take a fixed transitive **coefficient** pair $Y,Z$ on $m$ sites,
a root $K$ and $J_0$ satisfying the full-cycle and prefix tests.
In this subsection these symbols refer to the base. Use the group
before adding cycle words,
$$
                     G=\langle u_i\mid u_i u_{Ki}=u_{Zi}\rangle ,
$$
and the list $\mathcal W$ of conjugacy classes in $G$ given by
the products around $J_0^{-1}K$. For a transitive right action
of $G$ on $d$ letters choose a stabilizer $H$. Test whether $H$
is normally generated by all based first returns of $\mathcal W$.
More explicitly, for each $w\in\mathcal W$ and each cycle of its
action, choose a start $t$ on the cycle, let the cycle length be $a$,
and take $b\in G$ carrying the base letter to $t$. Impose
$b w^a b^{-1}=1$ in $H$. Changing the starting point or $b$ merely
conjugates the relation in $H$. Trivial words and repeated conjugacy
classes up to inversion can be dropped.

The number of passing actions up to relabelling is at most
$$
                m C^{md}\sum_{28md+2\le N\le56md+4} S_N.        \tag{4}
$$
Here $m$ need not be bounded for the inequality. For the proof lift
$Y,Z,J_0$ without changing the second coordinate and put
$$
                      K'(i,t)=(Ki,t\cdot u_i).
$$
The group relations give precisely $K'^2=Y'K'Z'$. The coefficient
orbits are the $d$ copies, joined by all $K'$ arrows by transitivity
of the action. Thus the preceding theorem applies on $md$ sites.

For clarity, use a graph on the $d$ letters with all arrows
$t\to t\cdot u_i$ marked by $i$. Closed walks at the base letter
represent exactly $H$. After setting a tree to one, the lifts of
the cubic relations give exactly a presentation of $H$. Indeed
closed walks in the free letters are read after inserting tree paths
at their intermediate vertices. A word change by a defining relation
of $G$ replaces precisely a translated path by the other side of the
corresponding lifted equation, with the same endpoints. Cancellations
are ordinary backtracks. This proves both directions without a further
generation assumption. The cycles of the lifted $M_0$ are the first
returns of the base words $w$, since one turn downstairs acts on the
second coordinate by $w$. The remaining relations of (1) therefore
give exactly the indicated normal quotient of $H$.

Finally the joined action recovers the unjoined one. A projection of
the latter onto the specified base is determined by its value at one
site, since $Y',Z',K'$ are transitive together. There are at most
$m$ choices. Given the projection, each coefficient orbit contains
exactly one site of every base name, so reading $K'$ reconstructs
the permutations of those orbits by the $u_i$. Their simultaneous
class is the original action. This proves (4).

[Checks of the splits, both tree normalizations and lifts](verify_coefficient_orbit_splits.py)
