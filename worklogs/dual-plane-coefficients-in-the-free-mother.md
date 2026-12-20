# Dual plane coefficients in the free mother

Use the [three coefficients](three-coefficients-and-a-full-order-in-the-free-mother.md)
$J,Z,Y$ on $b$ names, with
$$
       c(J)+c(Z)+c(Y)+c(D)=2b+2,\qquad D=Y^{-1}J Z .
$$
Here $c$ counts cycles including fixed sites. Let $U$ be full,
$V$ commute with $U$ and
$$
             W=V^{-1}Y V,\qquad U=J W Z.
$$
Compositions act rightmost first. The numerical version for
a prescribed positive offset $\ell$ uses $V=U^\ell$.

There is a second triple of permutations
$$
 \begin{aligned}
       A&=U^{-1}J U,\\
       B&=(Z V)^{-1} W (Z V),\\
       K&=Z A B^{-1}=V^{-1}D V .
 \end{aligned}                                                  \tag{1}
$$
If the labelled commutation group below can be killed by one
additional relation, then **$Z,A,B$ are transitive together**.
They have the plane equality
$$
                   c(Z)+c(A)+c(B)+c(K)=2b+2 .
$$
This is immediate from (1). Indeed $B=V^{-1}Z^{-1}J^{-1} U V$,
so $Z A B^{-1}=Z U^{-1}J V^{-1}J Z V=V^{-1}D V$.

## The orbit bound

Give the $V$ arrows group labels $q_i$ and take the $U$ labels
from the displayed expression for $U$ with identity labels on
$J,Z,Y$. In traversal order they are
$$
             p_i=q_{Zi}q_{J^{-1}U i}^{-1}.
$$
Use the labelled commutation relations
$$
                         p_i q_{U i}=q_i p_{V i}.             \tag{2}
$$
For $V=U^\ell$ the single additional relation at any site $o$ is
$q_o=P_\ell(o)$ with
$P_\ell(i)=p_i p_{Ui}\cdots p_{U^{\ell-1}i}$. Indeed (2)
propagates $q_i=P_\ell(i)$ to $U i$, so substitution gives
$p_i P_\ell(J^{-1}U i)=P_\ell(Z i)$ everywhere. Conversely
these equations recover all $q_i$ by the same products, giving
the three-coefficient presentation.

Put
$$
 \begin{aligned}
       t_i&=q_i^{-1}q_{Zi},\\
       s_i&=q_{J^{-1}U i}^{-1}q_{U i},\\
       w_i&=p_{V i}=q_{Z V i}q_{Z V B i}^{-1}.
 \end{aligned}
$$
Then (2) is exactly
$$
                            t_i s_i=w_i .                    \tag{3}
$$
The products of $t_i$ on $Z$ cycles, $s_i$ on $A$ cycles and
$w_i$ on $B$ cycles all telescope, even before using (3).
For the middle identity use $J^{-1}U A=U$.

Write $o'$ for the number of joint orbits of $Z,A,B$.
Over any field the additive rows $t_i+s_i-w_i$ sum to zero
on each joint orbit separately. These $o'$ row dependencies
are independent since their supports are disjoint. There are
$b$ variables $q_i$ and $b$ rows. Thus even after an arbitrary
one extra relation the dimension of additive solutions is at
least $o'-1$. In particular the claimed transitivity follows.

## A single potential on the $K$ cycles

Suppose $Z,A,B$ are jointly transitive. Let $t_i,s_i$ be
arbitrary group elements satisfying the product identities
$$
 \prod_{i\in C} t_i=1\ (C\in Z),\qquad
 \prod_{i\in C} s_i=1\ (C\in A),\qquad
 \prod_{i\in C} (t_i s_i)=1\ (C\in B),                       \tag{4}
$$
all read in forward cycle order. These are equivalent to the
existence of labels $f_i$, constant on $K$ cycles, with
$$
        t_i=f_i f_{Z i}^{-1},\qquad
        s_i=f_{Z i} f_{Z A i}^{-1},\qquad
        t_i s_i=f_i f_{B i}^{-1}.                             \tag{5}
$$
The labels are unique upon setting one $K$ cycle label to one.

For a proof use a directed multigraph whose vertices are the
$K$ cycles, denoting the vertex of $i$ by $[i]$. Use all $2b$
distinct edges
$$
         t_i:[i]\longrightarrow[Z i],\qquad
         s_i:[Z i]\longrightarrow[Z A i].
$$
There is no identification of parallel edges or loops. Since
$[Z A i]=[B i]$, the three kinds of products in (4) are closed
walks, proving (4) from (5). This graph is connected. The
$t_i$ links give $Z$ moves, the $s_i$ links together with
$t_i$ give $A$ moves, and the two-step paths give $B$ moves.

Consider the graph with one vertex per product of (4).
For each variable join its two product vertices, thus a $Z$
or $A$ vertex to a $B$ vertex. This graph is also connected,
since indices in the same cycle of any one of $Z,A,B$ give
incident links and the two variables of each index meet at
a $B$ vertex. Use opposite signs at the ends of these links
by taking the $B$ walks in reverse with inverse edge labels.

Choose a spanning tree in the first graph. The complementary
links in the second graph form a spanning tree. Indeed, if
they were disconnected, take a nonempty proper union of
their components. Sum the signed edge counts of the associated
closed walks. Each crossing link of the cut contributes a
coefficient $1$ or $-1$ and all other coefficients vanish.
There is at least one crossing link by connectivity. This
would give a nonzero integral circulation supported in the
first tree, impossible by deleting leaves. Thus the complement
is connected. It has $2b-c(K)+1=c(Z)+c(A)+c(B)-1$ links,
as required.

Now solve (5) along the first tree starting at the normalized
vertex. Replace an edge value $x$ from $[i]$ to $[j]$ by
$f_i^{-1}x f_j$. These replacements preserve (4) by conjugating
the closed products. All first-tree values become one. At each
leaf of the complementary tree only a single unremoved factor
remains, occurring once in that product. It is forced to one.
Deleting the leaves proves (5) everywhere and the first tree
already gave uniqueness.

In particular, for the $q$ labels of (2) the identities (4)
follow from (3). Equations (2) are therefore equivalent to
$$
 \begin{aligned}
  q_i^{-1}q_{Zi}&=f_i f_{Z i}^{-1},\\
  q_{J^{-1}U i}^{-1}q_{U i}&=f_{Z i} f_{Z A i}^{-1},\\
  q_{Z V i}q_{Z V B i}^{-1}&=f_i f_{B i}^{-1}
 \end{aligned}
$$
using just $c(D)-1$ new letters after normalization.
All the substitutions hold without commutativity.

[Checks of the actions, additive rank, products and tree inverse](verify_dual_plane_coefficients.py)
