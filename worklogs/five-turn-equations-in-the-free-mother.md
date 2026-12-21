# Five turns and a commutator in the free mother

Permutations compose rightmost first. Use $m$ sites, four jointly
transitive coefficients $U,V,W,Z$, and an unknown $T$. Require
$$
 T U^{-1} T^{-1} U T^{-1} Z^{-1} T W T^{-1} Z=V.                 \tag{1}
$$
A label on a $T$ arrow is an element of an arbitrary group. On its
inverse use the inverse label. Multiply in traversal order, reading
the permutation product right to left and giving every coefficient
arrow the identity label. Require that only trivial labels solve (1),
in every group. This is a presentation on $m$ letters with $m$ words
of length five.

Each of the following choices for $R$ gives a direct transfer. Use
either one and impose
$$
 c(U)+c(V)+c(W)+c(Z)+c(R)=3m+2,
 \qquad
 R=U^{-1} V Z^{-1} W^{-1}\quad\text{or}\quad R=Z V^{-1} U W.
                                                                    \tag{2}
$$
For the union of these two tests the count of simultaneous
conjugacy classes is at most $96\cdot240^m S_{20m}$.

## Turns, circuits and recovery

Use a single vertex with one loop per $T$ arrow. Write $I_i$ for
its outgoing end and $O_{Ti}$ for its incoming end. Number the five
occurrences of $T$ or its inverse from 1 to 5 in traversal order.
Each occurrence uses every loop once across the list of equations.
The turn involution on the end slots has the following pairs.
$$
\begin{array}{c|c}
 \text{first slot}&\text{paired slot}\\ \hline
 I_i,1&I_{Wi},2\\
 O_i,2&O_{Z^{-1}i},3\\
 I_i,3&O_{Ui},4\\
 I_i,4&I_{U^{-1}i},5\\
 O_i,5&O_{ZV^{-1}i},1
\end{array}                                                       \tag{3}
$$
In particular the last turn closes through $V^{-1}$ then $Z$.
The graph is connected. Contract the third type, then the generators
one can follow on $I$ names are $W,U^{-1},U^{-1} Z^{-1} U$ and
$U^{-1} Z V^{-1} U$. They generate the coefficient action.

At $I$ rotate the slots by $(1,4,5,3,2)$ for the first $R$, or
$(1,2,3,5,4)$ for the second. At $O$ reverse the chosen order.
Follow a turn and then a rotation. Writing $j$ for $I,j$ and $-j$
for $O,j$, the circuits on slot types with their return permutations
are
$$
\begin{array}{c|c|c|c}
\text{first order}&\text{return}&\text{second order}&\text{return}\\\hline
 (1)&W&(1,3,-5,-4,5)&ZV^{-1}UW\\
 (-2,-5)&ZV^{-1}Z^{-1}&(-2)& Z^{-1}\\
 (3,-1,-4,2,4)&U^{-1}W^{-1}U^{-1}VZ^{-1}U&(4)&U^{-1}\\
 (-3)&Z&(2)&W^{-1}\\
 (5)&U&(-3,-1)&V
\end{array}
$$
The long first-order return is conjugate to the first $R$.
Thus (2) is precisely the plane equality on $2m$ ends and $5m$
turns. Apply the [signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
with total length $5m$.

Mark the order choice once. Orient each recovered loop and mark
its five occurrences, at cost at most $2\cdot5!$ per loop.
Name the $I$ ends arbitrarily. The fourth pair in (3) recovers
$U^{-1}$ on these names, so the third aligns every $O$ end with
its site name. Now the loops give $T$, and the three remaining
pairs determine $W,Z,V$. This recovery does not require distinct
neighbours or distinct visits of a word to a loop. Combining with
the factor 48 in the transfer proves the count.

## A tree and a commutator

In the first order take
$$
 U^2=1,\qquad Z=U,\qquad V=U W U .
$$
Here $R=1$, so the coefficient condition just says the incidence
graph of $U$ cycles and $W$ cycles with one edge per site is a tree.
Equivalently $U,W$ are jointly transitive and $c(U)+c(W)=m+1$.
The equation, including labels, becomes
$$
                  W T W^{-1}=M=[UTU,T^{-1}],                     \tag{4}
$$
where $[a,b]=aba^{-1}b^{-1}$. Indeed one multiplies (1) on the left
and right by $U$, leaving $M W T^{-1}=W$.

Write $o(A,B)$ for the number of orbits of the indicated pair.
There is a second incidence graph, with vertices the $(U,T)$ orbits
and the $(T,W)$ orbits, and one edge per $(T,M)$ orbit. This makes
sense by the two expressions for $M$ in (4). It is connected by
transitivity of $U,W$. Over every field the solution space of the
linearized label equations has dimension at least
$$
                 o(T,M)-o(T,W)-o(U,T)+1.                          \tag{5}
$$
In particular every pass makes the second incidence graph a tree.

For the proof take a potential $f$ constant on $(T,M)$ orbits.
Then $a_i=f_{Wi}-f_i$ is constant along $T$ since $WT=MW$.
These vectors $a$ have dimension $o(T,M)-o(T,W)$, by the kernel
of the difference map. Integrate $a_i=g_{Wi}-g_i$ with $g$
constant on $U$. To do so, first take any integration around each
$W$ cycle, possible by telescoping. Choose additive constants on
the $W$ cycles and desired values on the $U$ cycles. The required
difference at each site is specified, so the incidence tree solves
uniquely up to a global constant.

Give $T$ the labels $g_{Ti}-g_i$. The right side of (4) now
telescopes since $U$ preserves $g$. On the left the $T$ step at $i$
has the same label as the required difference from $Wi$ to $WTi$,
because $a_{Ti}=a_i$. The kernel of this label construction consists
of potentials $g$ constant on $(U,T)$ orbits modulo a global
constant and therefore has dimension at most $o(U,T)-1$. This
proves (5).

## Exact positive products on the second side

In the same tree setting, assume (4) numerically. Give each $T$
cycle a letter $a$, writing $a_i$ at all its sites. Impose the
cyclic products of these letters along $W^{-1}$. On a pass the
resulting group is free of rank $o(U,T)-1$. More precisely fix an
origin $j$ and let $h_i$ be one free letter per $(U,T)$ orbit,
with $h_j=1$. The isomorphism is
$$
                          a_i=h_{Wi}h_i^{-1}.                    \tag{6}
$$
For any such $h$ these expressions are constant on $T$ since
$WT=MW$ and $M$ is a word in $U,T$. The reverse products
telescope.

Conversely, in the group on the $a$ letters, solve
$$
         g_{Wi}=a_i g_i,\qquad g_{Ui}=g_i,\qquad g_j=1 .
$$
The cycle products give a solution of the first equations with
one arbitrary right factor per $W$ cycle. Starting at $j$, a
known value determines all values on its $W$ cycle and separately
on its $U$ cycle. The incidence tree ensures consistency and
uniqueness. Give $T$ the label $g_i^{-1}g_{Ti}$ at $i$. As
before, the right side of (4) telescopes. On the left the required
comparison is
$$
            g_{Wi}^{-1}g_{WTi}=g_i^{-1}a_i^{-1}a_{Ti}g_{Ti}
                              =g_i^{-1}g_{Ti}.
$$
Passing thus implies that $g$ is also constant on $T$. Sending $h_i$
to $g_i$ reverses (6) by the uniqueness of the based solution.
This also works for the additive version over a field under just
the corresponding rank hypothesis.

## Cost of registering the two sides

Suppose the local records on the $(U,T)$ and $(T,W)$ orbits are
given up to renaming, each in a list whose order may be chosen
by the encoder. Registration across the second incidence tree
costs $O(m)$ bits, including the matching of its ports.

Indeed each record determines all its $(T,M)$ orbits using the
appropriate side of (4). Choose a representative of each record
and an order of these ports. Root the incidence tree and order
the children using those port orders. Send the ordered tree, the
local records in this order, and the parent port in every nonroot
record. The ordered tree costs a balanced parenthesis string.
The parent marks cost at most a constant times the sum of the
degrees. Now the two ports at each edge are specified. To identify
a pair of ports of size $k$, name the image of one specified
site in the first. Propagation by $T,M$ and their inverses
determines every other image. Thus the remaining number of
choices is at most $\prod k\le 2^m$, since the port sizes over
tree edges sum to $m$. This bound concerns the identifications
alone. The local records can still carry information.

When $W$ is involutive, a $(T,W)$ record has at most two
$(T,M)$ ports. Indeed $W$ exchanges the generators $T,M$ by
conjugation, so it permutes their joint orbits and acts
transitively on those in this record. Its restriction from a port
to its destination is determined by one site image with the two
generators exchanged. Thus in this case the same assembly needs
only the ordered $(U,T)$ records and $O(m)$ further bits.

Even in a hierarchy of binary joins between disjoint records, the
total cost of a single origin per join is linear if its possible
images lie in an identified port of size at most the smaller
child size. In fact for smaller size $s$ with
$2^j\le s<2^{j+1}$, charge $(j+2)/2^j$ bits per site of a
smaller child chosen at this join. No site receives that charge
twice at the same scale since its parent has size at least
$2^{j+1}$. Summing over scales gives a constant per site. This
does not bound the cost of finding the ports in a general
hierarchy. In the incidence tree above the port orders already
specify them.

## Regular blocks illustrate the rank cost

Use $b$ odd regular blocks of the alternating group on five names,
with $U,T$ acting by left multiplication by
$u=(0\,1)(2\,3)$ and $t=(0\,2\,4)$. Then
$[utu,t^{-1}]=(1\,2\,4)$. The first two generators act transitively
on each block and $t,[utu,t^{-1}]$ generate the subgroup fixing 3,
of order 12. The latter two are exchanged by conjugation by $(0\,1)$.
These generation assertions also follow by computing the two orbit
sizes on the regular action.

Thus there are $5b$ intermediate orbits. Pair all but one arbitrarily,
using $W$ on each pair to exchange the orbits by a bijection swapping
the two order-three generators and its inverse. On the remaining
orbit identify its elements with the order-12 subgroup and let $W$
act by conjugation by $(0\,1)$. There are two fixed points there,
as the centralizer of $(0\,1)$ in the subgroup has order two.
This gives (4) numerically with $W$ an involution, and the first
tree condition amounts to transitivity. However
$o(T,W)=(5b+1)/2$, so whenever that condition holds, (5) is
$(3b+1)/2$. None of those pairings passes the label test.

[Exact checks of the turns, inverse, label equations and rank](verify_quintic_turns.py)
