# The exact rank of extra words in the twisted square

Continue the [extra-word count](the-cost-of-extra-words-in-the-twisted-square.md).
Use rightmost-first products. On $n$ sites take $Y,Z$ prefixes
of the full cycle $L$ in transposition length. Take $S^2=Y S Z$.
The [group test](one-alternating-identity-in-three-imprimitive-blocks.md#keeping-the-extra-words)
uses
$$
 \begin{aligned}
          x_i x_{Si}&=x_{Zi},\\
          \prod_{i\text{ in }I} x_i &=1
                        &&(I\text{ a forward cycle of }W).
 \end{aligned}                                                     \tag{1}
$$
Use both factorizations
$$
 \begin{aligned}
       D&=Z^{-1}S, & E&=Z^{-1} L Y^{-1} Z,\\
       X&=Y^{-1}S, & U&=Z^{-1} L,\\
       W&=ED=UX .
 \end{aligned}
$$

Write $o$ for the number of joint orbits and $c$ for cycle count.
Set
$$
 \begin{aligned}
      j &= o(Y,Z,S), & h&=o(Y,Z), & k&=o(D,X),\\
      a &= o(D,E),   & b&=o(X,U), & p&=o(D,E,X,U).
 \end{aligned}
$$
If (1) has zero additive nullity over **any one field**, then
$$
 \begin{gathered}
    \boxed{k=j+p-1},\qquad
          c(W)=2a-1=2b-1,\\
    \dim\ker M=k-j=p-1,\qquad
          (Mx)_i=x_i+x_{Si}-x_{Zi} .                            \tag{2}
 \end{gathered}
$$
In particular the excess dimension $\beta$ over the gradient
solutions is exactly $k-h$. Both $D,E$ and $X,U$ are plane in
the product convention on each orbit. The components of the
two records described below are joined by a tree. For the
full group test, only $p-1$ additional words are needed,
specified by the graph $G$ below.

## Rank from both sides

By the square identity $X=S Z S^{-1}$ and
$Y=S^2 D S^{-2}$. Thus $c(X)=c(Z)$ and $c(D)=c(Y)$.
The prefixes give
$$
        c(D)+c(E)=c(X)+c(U)=n+1.
$$
The permutation cycle inequalities now read
$$
        c(W)=2a-1-2g_1=2b-1-2g_2,\qquad g_1,g_2\ge0 .
$$

Every solution of the square alone has zero sum on the cycles
of **both** $D$ and $X$. For $D$, put $v_i=x_{Zi}$, obtaining
$x_i=v_i-v_{Di}$. For $X$, sum the square around each $Z$
cycle, using $X=S Z S^{-1}$. Therefore the sums of the $W$ rows
over each $D,E$ component and over each $X,U$ component vanish
on $\ker M$. Make a bipartite graph $G$ with these two sets of
components as vertices and the $W$ cycles as edges, each joining
the two components containing it. It has $p$ components since
its connectivity is the join of the two orbit partitions.
The incidence matrix has rank $a+b-p$ over any field, after
negating one shore. The additional rows on $\ker M$ have rank
at most
$$
                     c(W)-a-b+p=p-1-g_1-g_2.                    \tag{3}
$$

In the opposite direction take a function $f$ constant on the
$D,X$ components. Then
$$
                   M^\top f = f = M^\top (f\circ S).
$$
Indeed $(M^\top z)_i=z_i+z_{S^{-1}i}-z_{Z^{-1}i}$,
$Z^{-1}i=D S^{-1}i$ and $S Z^{-1}i=X^{-1} S i$.
The difference $f-f\circ S$ thus gives $k-j$ independent
transpose-kernel vectors, since $\langle D,X,S\rangle$
is $\langle Y,Z,S\rangle$. So $\dim\ker M\ge k-j$.
This argument uses no additional words.

Now form the second bipartite graph $B$ on the $j$ components
of $Y,Z,S$ and the $p$ components of $D,E,X,U$ with one edge
per $D,X$ component. These edges are well defined since $D,X$
lie in both groups. The graph is connected, since the joint
group contains $L=ZU$. Thus $k\ge j+p-1$.
At an additive pass (3) gives
$$
       p-1\le k-j\le\dim\ker M\le p-1-g_1-g_2 .
$$
This proves (2) and makes $B$ a tree. Equality in the two
cycle inequalities holds on each orbit separately. The
gradients $x_i=f_{Si}-f_i$ for $f$ constant on the $Y,Z$
orbits have dimension $h-j$, giving the formula for $\beta$.
We also have
$$
         c(D)+c(X)+c(DX^{-1})=n+2h,
$$
since $DX^{-1}=Z^{-1}Y$ and two common prefixes are plane
on each joint orbit. For the latter fact their noncrossing
polygons can be drawn on the two sides of their common order,
using opposite rotations. Thus $\beta$ equals the total cycle
deficit divided by two for $D,X$ in the difference convention.

## Keeping just the extra words off a forest

At an additive pass take any spanning forest of $G$. Keep
the square equations and the additional words of (1) off
that forest. This gives the same presentation in every group.
There are exactly $p-1$ retained words, by (2) and (3).

In fact the square equations give
$$
 \begin{aligned}
    x_i &= v_i v_{Di}^{-1} &&(v_i=x_{Zi}),\\
    x_i &= z_i z_{Xi}^{-1} &&(z_i=x_{S^{-1}i}^{-1}).
 \end{aligned}
$$
Thus the positive products on all $D$ and all $X$ cycles
are one. At a vertex of $G$, if all but one of its $W$
cycle words are one, the remaining word is one as well.
Here is the verification at a $D,E$ vertex. The $D,W$
permutations generate transitively there, with
$c(D)+c(W)+c(W D^{-1})$ equal to the number of names
there plus two, using the restrictions.
On the graph of $E$ cycles, give site $i$ the directed edge
from $[i]_E$ to $[Di]_E=[Wi]_E$ with label $x_i$.
The $D,W$ words are closed walks. Both this graph and the
incidence graph of the two lists of walks are connected.
Set labels on a spanning tree of the first graph to one
by vertex changes. The remaining edges connect the incidence
graph. Otherwise a nonempty cut in the latter would use
only tree edges and would have even degree at every $E$
cycle by summing the walks on one side modulo two.
By the cycle equality the remaining edges form a tree.
Root it at the omitted $W$ word and eliminate from the leaves,
using all $D$ words and the other $W$ words. This proves
the omitted word. The argument on the other side uses $X,U$
in place of $D,E$. Peeling the chosen forest of $G$ gives the
assertion. In particular when $p=1$ all the additional words
follow from the square alone.

## Identifying the component records

The cost of joining the following anonymous records is at most
exponential in $n$, even without a bound on $c(Y)-h$.

* For every $Y,Z,S$ orbit give the transitive triple on that orbit.
* For every $D,E,X,U$ orbit give the transitive quadruple there.
  Both pairs $D,E$ and $X,U$ are plane on their own orbits.

Here the second record includes the simultaneous naming of its
two pairs. The argument does not bound the number of such
simultaneous namings within one record.

In both records each incident edge of the tree $B$ is a
specified transitive pair $D,X$. Choose canonical numberings of
the records, root $B$ and order the children by the first names
of their edge pairs. Give the rooted ordered tree and the records
in traversal order, with the parent edge marked at each nonroot
record. Sizes on each shore sum to $n$, so recording sizes,
tree shape and parent marks uses $O(n)$ bits. At an edge,
identifying the names between its two occurrences costs at most
the size of the edge pair in choices. One image determines every
name by transitivity under $D,X$. The sum of these sizes is $n$.
The resulting gluing recovers all permutations including $L=ZU$,
so at most $n$ origins put $L$ in numerical order.

In particular if $a_l$ and $b_l$ count the allowed individual
first and second records of size $l$ up to simultaneous
conjugacy, the total is at most
$$
    C^n\max_{\sum l_i=\sum m_j=n}
         \left(\prod_i a_{l_i}\right)
         \left(\prod_j b_{m_j}\right)
$$
with positive part sizes. This separates the two internal
counting problems from the identifications between them.

[Checks of both ranks, graph counts and the word deletion](verify_exact_extra_word_ranks.py).
