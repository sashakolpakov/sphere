# Integrating the return equations in the cubic mother

Use the permutation coordinates of the [cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md)
$\Lambda=S_3*_{C_2} S_3$. The same calculation applies to the
tables before joining the orbits in the substitution from the
flag mother $\Gamma=A_4*_{C_3}S_3$. Write
$$
 K^2=YKZ,\qquad C=Y^{-1}K,\qquad A=K^{-1}Z,\qquad W=CA=Y^{-1}Z
$$
with rightmost-first composition. Denote the orbits of
$\langle Y,Z\rangle$ by $u$, those of $\langle C,A\rangle$
by $g$, and the $W$-cycle of $i$ by $[i]$.

## Exact presentation

Suppose that on each $g$-orbit of size $m$,
$$
                        c(C)+c(A)+c(W)=m+2 .                 \tag{1}
$$
No rank assumption is needed. Take the return group
$$
             G_K=\langle x_i\mid x_i x_{Ki}=x_{Zi}\rangle .
$$
Give each $W$-cycle one generator $w_{[i]}$, abbreviated to
$w_i$. Set one such generator per $g$-orbit to 1. Then **$G_K$
is isomorphic to the group with these generators and the rows**
$$
                  w_i^{-1}w_{Ci}w_{Ki}^{-1}w_{CKi}
                          w_{CZi}^{-1}w_{Zi}=1 .              \tag{2}
$$
Under the isomorphism $x_i=w_i^{-1}w_{Ci}$. Thus the
[six-crossing equations](two-permutation-pairs-and-the-six-crossing-equations.md)
give the whole group, including when it is nontrivial.

Here is the inverse. Given any solution $x$ in **any group**,
label the two directed steps out of $i$ by
$$
             i\to Ci:\ x_i,\qquad i\to Ai:\ x_{Ai}^{-1}.
$$
Multiply along walks in traversal order, inverting labels on
backward steps. Each $W$ step, first $A$ and then $C$, has
label 1. Also $C=KZK^{-1}$, so along a $C$ step out of $Kj$
the label is $x_{Kj}=x_j^{-1}x_{Zj}$. Along an $A$ step out
of $i$ the label is $x_{Zi}x_{ZAi}^{-1}$ by the row at $Ai$
and $KA=Z$. The products around the $C$ and $A$ cycles are
therefore 1 by telescoping.

To see why these checks suffice, work on one $g$-orbit.
There are $m$ vertices and $2m$ directed edges, keeping loops
and parallel edges. Take as words the $C$ and $A$ circuits
and the reverses of the expanded $W$ circuits. Each edge occurs
once each way. The graph on words linked by these edges is
connected. Indeed at $i$ the outgoing $A$ edge and incoming
$C$ edge belong to the same expanded $W$ word, and the $A$
and $C$ words at $i$ link to it. All names are connected by
$A,C$ steps.

Choose a spanning tree on the names and change vertex origins
so all tree labels are 1. Explicitly replace a label $l$ on
$i\to j$ by $b_i l b_j^{-1}$, with $b_i$ the product along
the tree from a fixed origin to $i$. The remaining $m+1$
edges still connect the words. Otherwise the cut of a proper
nonempty word set would be supported on the tree. This cut
is the binary sum of the chosen closed walks and has even
degree at every name, impossible for a nonempty subset of
a tree. By (1) there are $m+2$ words. Thus these $m+1$
remaining edges form a tree on the words. Stripping leaves,
the word equations force each remaining label to 1.
This proves $l=b_i^{-1}b_j$ everywhere.

The potential $b$ is constant on $W$ cycles and is unique
given one origin per orbit. Set $w_i=b_i$. Conversely a
solution to (2) gives a solution $x$, and its step labels are
the differences of $w$ for both $C$ and $A$, since $CA=W$.
The two constructions are inverse and use only words. In
particular they give inverse homomorphisms on the presented
groups themselves.

## Independent trees and the flag stabilizer

Assume the joint action is transitive. In place of fixing
one $w$ per $g$-orbit, fix just one overall and impose
$$
                      w_{Cj}=w_{Kj}\qquad(j\in T_g)           \tag{3}
$$
where $T_g$ is any spanning tree on the $g$-orbits using
edges $g_j,g_{Kj}$. This gives the same group. Indeed the
unfixed origins multiply $w$ on the left by an independent
constant per $g$-orbit. Starting at the fixed origin, (3)
determines the other constants successively by words, since
$g_{Cj}=g_j$. For another independent tree $T_u$ on the
$u$-orbits using $u_i,u_{Ki}$ impose
$$
                      w_i=w_{Ci}\qquad(i\in T_u).             \tag{4}
$$
These are literally $x_i=1$ for $i\in T_u$.

For the [thirty-role permutation table](universality-of-the-pure-twisted-square-in-the-flag-mother.md#realizing-both-trees-in-the-permutation-table)
of a flag action with the stated orbit equalities, killing
these letters gives the point stabilizer modulo the prescribed
first returns by the [original substitution](pinning-the-visible-components-of-a-universal-twisted-square.md#from-a-four-colour-action-to-two-permutations).
Thus (2) with (3), (4) and one origin presents this same
quotient. In particular all cycle values are forced equal
on passing inputs, before choosing any special witnesses.
In binary terms the kernel of (2) before the trees then has
dimension $\#u+\#g-1$. In fact it contains the functions
$f(u_i)+h(g_i)$ since $u_{Ci}=u_{Ki}$ and $K^2=YKZ$.
Their dimension follows by connectivity of the incidence
graph of the two orbit partitions. The two trees and one
origin kill the kernel with just that many equations.


## The quotient as a common quotient of two free groups

In the [five signed lists](the-five-cyclic-lists-on-the-thirty-roles.md#the-two-free-factors-behind-the-squares)
use the independent reference choices there, in particular
the two trees on $BD$ and $AC$. Write $F_1,F_2$ for the
free groups on the omitted $BD,AC$ labels. Label the local
arcs on cross vertices $AB,AD,BC,CD$ by the corresponding
generator in its factor, by 1 for a tree label and by the
inverse on reversal. Let $D\le F_1\times F_2$ be the image
of closed walks at one cross vertex. This image is subdirect,
as shown in the signed-list calculation. Define
$$
            N_1=\{p:(p,1)\in D\},\qquad
            N_2=\{q:(1,q)\in D\}.
$$
The group presented by (2)–(4) with the base cross value
fixed to 1 is **isomorphic** to $F_1/N_1\simeq F_2/N_2$.

Indeed the two normal subgroups give the indicated isomorphism
by pairing coordinates of elements of $D$. An assignment to
the generators of the two factors in any group gives a solution
precisely when the images agree on the two coordinates of
each element of $D$. For a path with label $(p,q)$ starting
at the base, the value at its end has to be $p^{-1}q$ in
the assigned group. Equality on $D$ is exactly independence
of the path, by closing one path against another.
The arcs with first-factor labels act on values by left
multiplication by the inverse, those with second-factor
labels by right multiplication. These are the four signed
squares, and the reference values are recovered by the chosen
local arcs. In reverse the assigned generators are recovered
as endpoint differences on their arcs. The fifth word follows
from the first two squares. This gives inverse word maps and
proves the isomorphism. Hence on these flag actions
$$
               H=R_H\quad\Longleftrightarrow\quad
                        D=F_1\times F_2 .                    \tag{5}
$$
Only the abelianized version of (5) is needed for the following count.

## A counting consequence before insertion

On an input with trivial binary return quotient take **any**
two independent projected spanning trees as above. Start with
the partition in (3),(4) on the product cycles. Apply the
[two rounds of adjacent cancellations](independent-forests-for-the-six-crossing-equations.md).
Alternatively take the [two separate closures and final mixed joins](separate-closure-in-the-six-crossing-equations.md).
One can even use the union of the resulting equivalences.
Write $q$ for the remaining number of blocks.
Up to simultaneous relabelling the count with at most $q$
blocks is bounded by
$$
                  \exp(O(n))\,\lfloor(3q+1)/4\rfloor ! .       \tag{6}
$$
If the initial joins include the type triples $(1,2,5)$
and $(9,10,11)$ on every corresponding class, this improves to
$$
                  \exp(O(n))\,\lfloor(q+1)/2\rfloor ! .        \tag{7}
$$

Indeed the two independent forest choices are the same in
the two records. Use one naming for the two banks from their
rooted orbit trees, and place the marks for both procedures
on those names. Any changes of port order are fixed local
conventions. Both procedures give links with known corresponding
lifts in the two copies before installing any match.
The separate closure supplies its links by local port tables
after the hidden forest scan, so each link counts as one step
regardless of its discovery time. Mark a spanning forest of
the union in both copies. The available links have bounded
degree at each site. The kernel after all these joins is still
just the constants, since this only restricts the allowed
values. This is exactly the starting point of the
[dynamic join argument](dynamic-joins-in-the-six-crossing-equations.md#choosing-rows-and-paying-for-seeds).
Its six-position argument gives (6). With the type triples,
the first four lists shorten to four by a transported internal
arrow already available in the initial blocks. The fifth is
their binary consequence, giving (7).

For the prescribed independent reference choices one may use
$q\le 1+\beta(J_2)$ by the [split star identity](the-five-cyclic-lists-on-the-thirty-roles.md#exact-rank-by-splitting-the-omitted-incidences).
In particular, let $b_N$ be the maximum over passing flag
actions of the minimum of this cycle rank over the two
trees, the reference ports and their endpoint choices. The
thirty-role substitution uses $n=360N$ and its inverse costs
$\exp(O(N))$ choices. Consequently
$$
                 S_N\le \exp(O(N))\,
                            \big(1+\lfloor b_N/2\rfloor\big)! .
$$
The direct product condition in (5) is exact. A bound
$b_N=O(N/\log(2+N))$ would suffice here. The group
identification by itself supplies no such estimate.

[Checks with noncommuting permutation values, changing origins and binary ranks](verify_cubic_integration.py)
