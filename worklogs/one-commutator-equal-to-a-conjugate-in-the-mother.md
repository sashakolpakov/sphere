# One commutator equal to a conjugate in the mother

Consider the mother and the three return words
$$
  \Gamma=\langle T,K,J\mid T K^{-1} T^{-1} K=J^{-1} T J\rangle,
                   \qquad T,\ K,\ J.                             \tag{1}
$$
Composition acts rightmost first. For a transitive action on $n$
names let $U$ be a point stabilizer. In $U$ take the normal closure
of the first returns at all names transported to the base, or
equivalently of all the subgroups
$$
            U\cap g^{-1}\langle A\rangle g
                     \quad(A=T,K,J,\ g\in\Gamma).
$$
Call the quotient $Q$. If $b_n$ counts index $n$ subgroup conjugacy
classes with $Q=1$, then
$$
                        b_n\le 960 S_{40n}.                      \tag{2}
$$
This holds with no assumptions on cycle types. At a prescribed
numerical long $T$ the bound for numbered pairs $K,J$ is $960n S_{40n}$.

## Three equal cycle types

Write $p=K^{-1}T^{-1}K$ and $q=J^{-1}T J$. Then $Tp=q$ and the
three permutations $p,q,T$ have equal cycle type. Conversely, for
any $T,p$ with $p,q=Tp$ of that type, choose $K,J$ independently
in the two conjugator cosets. For type $(1^{m_1}2^{m_2}\cdots)$
the number of choices before the group test is
$(\prod_j j^{m_j}m_j!)^2$. This is an exact count of raw homomorphisms
at fixed $T,p$, before transitivity and simultaneous conjugation.

If $T$ is full the quotient has the following presentation on lists
$s,t$. As usual $W(A;s)$ denotes all forward cycle products.
$$
 W(K^{-1};s)=W(J^{-1};t)=1,\qquad
       s_i^{-1}s_{p i}=t_i^{-1}t_{q i}.                           \tag{3}
$$
Indeed label the arrows by group elements in traversal order. By the
$T$ return make all its labels one with a unique based change of
coordinates. Label $K,J$ at $i$ by $s_i^{-1},t_i^{-1}$. Their
returns give the displayed products and the two readings in (1)
give exactly the displayed differences. This is reversible by the
[based arrow calculation](dual-equations-for-the-commuting-registers.md#based-arrow-labels).

For any finite $Q$ in this case, $n$ must be odd and
$$
 c(K)=c(J)=(n+1)/2,\qquad K\preceq q,\quad J\preceq p.             \tag{4}
$$
In fact $q=T K^{-1}T^{-1}K$ and $p=T^{-1}J^{-1}T J$ are full, so
$n-1\le2(n-c(K)),2(n-c(J))$ by transposition length. In (3) the
$n$ additive differences sum to zero. Zero rational nullity thus
forces $c(K)+c(J)\ge n+1$, giving both equalities. Each factor of
a shortest two-factor product is a prefix, since moving the right
factor to the left requires only conjugating the other factor.

For example, take $T=(0\,1\,2\,3\,4)$ and
$$
     K=(1\,2\,4),\quad J=(1\,4\,3),\qquad
     p=(0\,2\,3\,1\,4),\quad q=(0\,3\,2\,4\,1).
$$
Here $s_0=s_3=t_0=t_2=1$. Put $s_2=u$. The differences at
$0,2,3$ give $t_3=u$ and $t_4=s_1=u^{-1}$. The $K^{-1}$ word
gives $s_4=1$, the last difference gives $t_1=t_4$, and the
$J^{-1}$ word gives $u=1$. Thus (3) is trivial already in the
nonabelian calculation.

## Two roots of one permutation equation

There is a bijection with quadruples $(K,D,X,W)$ satisfying
$$
             X^2=K X D,\qquad W^2=K W D.                        \tag{5}
$$
It is equivariant for simultaneous conjugation. Use
$$
 W=J^{-1}K,\qquad X=pW,\qquad D=W^{-2}J^{-1}W^2.
$$
Then $p=W^{-1}q^{-1}W$ and hence
$$
       p=XW^{-1},\qquad q=W^2X^{-1}W^{-1},\qquad T=W^2 X^{-2}.
$$
These give $K W D=W^2$ and $K X D=K p K^{-1}W^2=X^2$.
Conversely use the three displayed formulas for $p,q,T$ and put
$J=K W^{-1}$. The second equation in (5) gives the original
formula for $D$. The first now gives $K p K^{-1}=T^{-1}$ and
$J q J^{-1}=T$, proving (1). The generated permutation group is
the same in both descriptions. The full-cycle test is simply
$XW^{-1}$ full.

In this last case, put $a_i=s_i$, $b_i=t_{W^2 i}$. The entire
test on the two roots is
$$
  W(K^{-1};a)=W(D;b)=1,\qquad
  a_{X i} b_{X^{-1}i}^{-1}=a_{W i} b_{W^{-1}i}^{-1}.             \tag{6}
$$
This is (3) at $Wi$, preserving word order. The cycle count in (4)
applies to $D$ as to $J$.

## A tree forced on the components of the two roots

Assume (4) and a full $p$. Write
$$
 r=o(K,D),\quad x=o(K,X),\quad w=o(K,W)
$$
for numbers of joint orbits. Make a bipartite graph with the
$K,X$ orbits and $K,W$ orbits as vertices and the $K,D$ orbits as
edges. Each edge belongs to a unique vertex on either side by
(5). It is connected since $XW^{-1}$ is full. Over every field,
$$
             \dim\operatorname{Hom}(Q,\mathbb F^+)
                     \ge r+1-x-w.                               \tag{7}
$$
In particular this graph must be a tree for a pass.

For a root $Y=X,W$ define the square linear operator
$$
         (N_Y c)_i=c_i+c_{Y^{-1}i}-c_{Y^{-1}K i}.
$$
Every vector in its kernel has zero sums on every $K$ and
$D$ cycle. For $K$ sum the equation directly. For $D$ take the
equation at $K^{-1}Y i$ and use $K^{-1}Y=Y D Y^{-1}$ to get
$$
                    c_{K^{-1}Y i}+c_{D Y^{-1} i}=c_i.
$$
Putting $i=Yj$ gives $c_{Y D j}+c_{D j}=c_{Yj}$, so summation
on $D$ cycles proves the claim. The common space of zero sums
has dimension $n-c(K)-c(D)+r=r-1$ by bipartite incidence.

For $h$ constant on $K,D$ orbits one has
$$
             N_Y^\top h=N_Y^\top(h\circ Y^{-1})=h
$$
by the same permutation identity. This gives $r-o(K,Y)$ independent
transpose-kernel vectors, since $h\circ Y^{-1}=h$ exactly on the
subspace constant on $K,Y$ orbits. Thus the two kernels intersect
in dimension at least $(r-x)+(r-w)-(r-1)$. For any $c$ in that
intersection take $a_i=c_{K^{-1}i}$ and $b_i=-c_{Di}$. Both
additive sides of (6) are $c_i$, and the cycle sums vanish.
This is injective, proving (7).

## Direct transfer, including imprimitive actions

Use the [signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
on the Schreier graph with its $3n$ directed edges. At each site
take the closed walk in traversal order
$$
                 K,\ T^{-1},\ K^{-1},\ T,\ J,\ T^{-1},\ J^{-1}
$$
with roles $0,\ldots,6$. Take each cycle of each generator as one
more walk, with roles $7,8,9$ for $K,J,T$ respectively. Killing
a spanning tree of arrows and reading all these words gives
exactly $Q$ by the based arrow calculation, now allowing multiple
$T$ cycles.

Use orders of the roles at the positive ends of $K,J,T$ edges
$$
                (0,2,7),\qquad (6,4,8),\qquad (1,3,5,9)
$$
and the reverse orders at the negative ends. Each role appears once
on every appropriate edge because each partial word permutes all
starting sites. At any one site name the arriving slot of role $i$
by $2i$ and the departing slot of the same role there by $2i+1$.
At the positive end take the even slot for a positive letter and
the odd one for an inverse. Pair arriving slots with the next
departing slots, using successor modulo seven on the first seven
roles and the identity on the others. Following this pairing then
the rotation gives
$$
\begin{array}{ccc}
 (0,6,12,15)&(1,17,13,7)&(2,14,4)\\
 (3,5,19)&(8,18,10)&(9,11,16).
\end{array}
$$
The turn graph is connected. The two $T$ ends are linked and
each other end has a turn to one of them. There are six vertices,
ten turns and six circuits, giving the plane equality. Total length
is $10n$.

After at most 48 readings from the output the signed walk system
with rotations is recovered, without edge names. Fix any one
incident slot and specify its local name among the twenty above.
This identifies the entire diagram at its vertex by connectivity
under the turn and rotation. Across an original walk occurrence
the other slot is determined by interchanging $2i$ and $2i+1$.
Propagation by connectedness recovers all three directed generators
up to simultaneous renaming. This proves (2). If $T$ is the
prescribed long cycle there are at most $n$ choices of origin.

[Checks of the transfer, conjugators, root equations and ranks](verify_one_commutator_conjugate.py)
