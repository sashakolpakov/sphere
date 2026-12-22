# A positive triple from the extra square words

Use the [exact rank theorem](the-exact-rank-of-extra-words-in-the-twisted-square.md)
for
$$
 S^2=Y S Z,\qquad Y,Z\le L,\qquad
 D=Z^{-1}S,\quad X=Y^{-1}S,\quad
 U=Z^{-1}L,\quad E=Z^{-1} L Y^{-1}Z,\quad W=ED=UX ,
$$
where $L$ is full. Put $F=Y^{-1}Z=X D^{-1}=U^{-1} E$.
We assume the two plane equalities for $D,E$ and $X,U$ from
that theorem. They are necessary for an additive pass over
any field. Write the orbit partitions as follows, using the
same lower-case letters as in the exact rank theorem for their
sizes.
$$
 \begin{array}{c|c|c}
 \text{partition}& \text{generators}&\text{number of parts}\\ \hline
 \mathcal H&Y,Z&h\\
 \mathcal J&Y,Z,S&j\\
 \mathcal A&D,X&k\\
 \mathcal T&U,E&t\\
 \mathcal P&D,E,X,U&p
 \end{array}
$$

Here is an exact test for all square solutions obtained by
vertex changes, using only the second records $\mathcal P$.
It applies also when $k>h$. The three permutations are
$$
                              E,\quad U,\quad W .                 \tag{1}
$$
All three pairs satisfy the plane equality in the difference
convention on each joint orbit. The fourth pair $D,X$ may have
positive cycle deficit. Use one letter $y_i$ per name and the
positive words in forward order on the cycles of (1).

At a pass of the full [extended square](one-alternating-identity-in-three-imprimitive-blocks.md#keeping-the-extra-words)
the positive words of (1) **force**
$$
                y_i=f_{U^{-1}i} f_i^{-1}
                 \quad(f\text{ constant on }\mathcal A).          \tag{2}
$$
These are the natural vertex changes. In particular on one
$\mathcal P$ part there is a free group on one fewer letters
than the number of $\mathcal A$ parts it contains. Pinning a
spanning tree on them gives the trivial group. When $j=1$ no
pins are required anywhere. This conclusion concerns the
vertex changes in the square test. The full square test can
have other solutions to check.

## The correspondence before pinning

Use any group. Give each $\mathcal H$ part a value $w_i$ and
consider
$$
       x_i=w_i^{-1}w_{Si}=w_i^{-1}w_{Xi}.                        \tag{3}
$$
These labels satisfy $x_i x_{Si}=x_{Zi}$ since $S^2=Y S Z$.
Require also the products of $x$ around every $W$ cycle to be
one. Then the map
$$
                        y_i=w_{U^{-1}i}w_i^{-1}                  \tag{4}
$$
is a bijection from these $w$ modulo common right multiplication
to the solutions of the positive words of (1).

First observe that $U,E$ are both prefixes of the full
$Z^{-1}L Z$. For $U$ use $L=Z U$ with additive lengths, and
for $E$ conjugate the prefix $L Y^{-1}$ of $L$. Common prefixes
are plane in the difference convention on each joint orbit,
by placing their noncrossing cycles on opposite sides of the
common order. Thus $U,E$ and likewise $Y,Z$ have the stated
equality. Also $U,W$ are plane by the product equality for
$X,U$, and $E,W$ by that for $D,E$.

There is a tree on $\mathcal H,\mathcal T$ with one edge
per $F$ cycle. It is connected since the joint group contains
$ZU=L$. Write $n$ for the number of names. The equalities
$$
     cY+cZ+cF=n+2h,\qquad cU+cE+cF=n+2t,\qquad
     cY+cE=cZ+cU=n+1
$$
give $cF=h+t-1$, proving the tree claim. Consequently any
function $g$ constant on $F$ cycles has a factorization
$g_i=w_i q_i$ with $w,q$ constant on $\mathcal H,\mathcal T$
respectively. Propagate values along the tree from any one
vertex.

We use the [two-list elimination](matching-layers-in-the-prism.md#relation-to-the-contracted-free-mother)
on each joint orbit. For a plane pair $P,Q$ in the difference
convention the positive words give precisely the labels
$d_i=d'_i{}^{-1}d'_{P i}$ for $d'$ constant on $Q P^{-1}$.
In (3) the $X$ words already hold. The $W$ words are therefore
equivalent to
$$
              w_i=H_i a_i,\qquad H\text{ constant on }X,
                           \quad a\text{ constant on }U .         \tag{5}
$$
Indeed two-list elimination on $X,W$ gives
$x_i=a_i^{-1}a_{X i}$ with $a$ constant on $WX^{-1}=U$,
and comparison gives (5).

On the other hand the positive words for $U,E$ say
$$
                      y_i=g_{U^{-1}i}g_i^{-1}
                  \quad(g\text{ constant on }F).
$$
This uses $d'_i=g_{U^{-1}i}^{-1}$ in the elimination.
For $U,W$ the same description holds with $H$ constant on
$X$ in place of $g$. Thus all three lists give exactly
$g_i=H_i b_i$ for $b$ constant on $U$, with $g$ constant on
$F$. Factor $g=w q$ by the tree. Right multiplication by $q$
does not affect $y$ since $q$ is constant on $U$. We now have
(5) with $a=b q^{-1}$. Conversely (5) with $g=w$ gives all
three lists. Finally if two choices $w,w'$ give the same $y$,
the ratio $w_i^{-1}w'_i$ is constant on $U$ as well as on
$\mathcal H$, hence on $L=Z U$. This proves the bijection.
All choices can be implemented by word substitutions after
one $w$ is set to one.

## Which solutions survive the pins

At a full square pass, (3) is always one, so $w$ is constant
on $\mathcal J$. Each $\mathcal A$ part lies in a single
$\mathcal J$ part. This proves (2). Conversely (2) always
gives positive solutions since $U^{-1}i,E^{-1}i,W^{-1}i$
lie in a common $\mathcal A$ part. The graph of their
vertex changes has one edge from $[U^{-1}i]_{\mathcal A}$
to $[i]_{\mathcal A}$ per site. Its components are exactly
$\mathcal P$. Thus one arbitrary value of $f$ on each component
can be fixed to one with all others free. Reading the labels
along a spanning forest recovers these values in every group.

When $k=j+p-1$, (2) as a necessary form for every positive
solution is also **sufficient** to kill all solutions (3).
Indeed the $\mathcal A$ parts are the edges of a tree on
$\mathcal J,\mathcal P$ by the exact rank theorem's connectivity
argument and the count. Factor $f_i=l_i r_i$ with $l,r$
constant on $\mathcal J,\mathcal P$ respectively along that
tree. Then (2) equals (4) for $w=l$, so uniqueness in (4)
makes the original $w$ constant on $\mathcal J$. If $j=1$
the identity $k=j+p-1$ makes every $\mathcal P$ part a
single $\mathcal A$ part, explaining the unpinned assertion.

[Checks of the nonabelian correspondence and the pins](verify_positive_triple_extra_square.py).
