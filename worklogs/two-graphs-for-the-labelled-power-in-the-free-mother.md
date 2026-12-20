# Two graphs for the labelled power in the free mother

In the [three-coefficient test](three-coefficients-and-a-full-order-in-the-free-mother.md)
use the [dual permutations](dual-plane-coefficients-in-the-free-mother.md)
$$
 \begin{gathered}
 V=U^\ell,\qquad W=V^{-1}Y V,\qquad U=J W Z\text{ full},\\
 A=U^{-1}J U,\qquad R=(Z V)^{-1},\qquad B=R W R^{-1},\\
 D=Y^{-1}J Z,\qquad K=Z A B^{-1}=V^{-1}D V .
 \end{gathered}
$$
Assume both triples $J,Z,Y$ and $Z,A,B$ transitive and
$c(J)+c(Z)+c(Y)+c(D)=2b+2$ on the $b$ sites. Write $d=c(D)$.

The group after the power relation has a presentation on exactly
$d-1$ letters with $d-1$ relations. There is a tree certificate
that makes the group trivial independently of the length of the
power word. Both tests are given below.

## The two graphs

In the first graph use the $b$ sites and the arrows of $Z,J,W$.
Drop one arrow of each permutation cycle, including loops.
In the second graph the vertices are $K$ cycles. For each retained
arrow $e:i\to j$ in the first graph put an edge in the second,
using the following direction and word. The letters $f_x$ are
indexed by $K$ cycles with $f_o=1$ for a fixed base site $o$.
$$
\begin{array}{c|c|c|c}
 \text{kind}&\text{second edge}&L_e&T_e\\ \hline
 Z &[i]\to[j]&1&f_i f_j^{-1}\\
 J &[W^{-1}i]\to[W^{-1}j]&1&f_{W^{-1}i}f_{W^{-1}j}^{-1}\\
 W &[R i]\to[R j]& f_{R i}f_{R j}^{-1}&1
\end{array}                                                     \tag{1}
$$
Brackets mean the cycle containing the indicated site. Reverse
arrows use the inverse words. Multiply both columns in traversal
order to obtain $L(P),T(P)$ for any walk $P$.

Indeed the equations of the dual potential are
$$
                      q_j=L_e^{-1}q_i T_e.                     \tag{2}
$$
For the second line use $Z U^{-1}J=W^{-1}$, and for the last
use $R W=B R$. On each omitted arrow (2) follows from telescoping
round its cycle. The first graph is connected since $J W Z$ is
full. There are $3b-c(Z)-c(J)-c(W)=b+d-2$ edges.

## A square presentation

Choose a spanning tree of the first graph. For each vertex $i$
write $P_i$ for the tree path from $o$ to $i$. For each remaining
edge put $C_e=P_i e P_j^{-1}$. Form
$$
       w=\prod_{a=0}^{\ell-1}
                f_{V^{-1} U^a o} f_{B V^{-1} U^a o}^{-1}.          \tag{3}
$$
The group is
$$
   \left\langle f_{[x]}\ ([x]\ne[o])\ \middle|\
                 L(C_e)= w\,T(C_e)\,w^{-1}
                      \quad(e\text{ outside the tree})\right\rangle. \tag{4}
$$
To prove this, follow (2) from $o$. The $q_i$ are
$L(P_i)^{-1}q_o T(P_i)$, and consistency is exactly the
displayed set of equations with $q_o$ for $w$. By the last
line of (1) the $U$ labels are
$$
          p_i=q_{Z i}q_{W Z i}^{-1}
                    =f_{V^{-1} i}f_{B V^{-1}i}^{-1}.
$$
Thus the relation $q_o=p_o p_{U o}\cdots p_{U^{\ell-1}o}$
eliminates $q_o$ by (3). These changes are reversible, with
no requirement on either list of words being a free basis.
Before imposing that relation one may retain $q_o$ as an
independent generator in the presentation.

## Simultaneous trees and a sufficient certificate

Let $N_1,N_2$ be the two edge-by-vertex incidence matrices with
the column of $o$ or $[o]$ dropped. Use $-1$ at a source and
$+1$ at a target. Take $\epsilon_e=1$ for a $W$ edge and $-1$
otherwise. The abelianization after the power relation has the
square relation matrix
$$
                   [\, N_1\mid -\operatorname{diag}(\epsilon)N_2\,].
                                                                    \tag{5}
$$
Indeed (2) gives these rows, with $q_i$ replaced by $q_i-q_o$.
The remaining $q_o$ is eliminated by (3). Thus the abelianization
is independent of how many whole extra turns are taken at fixed
$V$.

Expanding the determinant along the first block of columns gives
a signed sum over partitions of the edges into a tree of the
first graph and a complementary tree of the second. A square
minor on a tree has determinant $\pm1$ by deleting leaves.
A non-tree of the required size misses connectivity, giving
a zero determinant. In particular a pass requires an odd number
of simultaneous tree choices.

Here is a sufficient condition over the full group. Fix a tree
in the first graph. Process its remaining edges in any order.
Initially the $d$ second vertices are separate. For the current
$e$ take the fundamental cycle in the first graph, erasing its
common outgoing and returning stem. If exactly one of its second
edges has endpoints in distinct current classes, merge those
classes. Cycles can be processed in any order that permits this
rule. If it reaches one class the group is trivial.

Indeed start that cycle at any of its vertices $i$. Equation
(2) returns $q_i$ to itself. With the other second edges already
trivial in the group, this forces the unique remaining difference
to be one, on either side of $q_i$. When all classes merge, (4)
has only trivial letters left. For $d=1$ the test is automatic.

This criterion does not require predicting the merging order or
even fixing a tree. At each stage retain the first edges whose
second endpoints have joined. Whenever another first edge has
both ends in a single connected component of this retained graph,
join its second endpoints as well. The same proof uses a path
in that component. In particular a successful closure proves
triviality for every positive offset giving the same $V$.

[Checks of the substitutions, determinants and closure](verify_two_graphs_labelled_power.py)
