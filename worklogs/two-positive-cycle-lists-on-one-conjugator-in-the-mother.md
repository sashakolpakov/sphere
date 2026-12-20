# Two positive cycle lists on one conjugator in the mother

Fix the numerical long cycle $H$ on $n$ names. Write $p\preceq H$
when $c(p)+c(p^{-1}H)=n+1$, with $c$ counting cycles and rightmost
permutations acting first. Fix **any** $p,r\preceq H$ of the same cycle
type and put $q=H^{-1}p$.

Vary just $K$ in the coset
$$
                       K p K^{-1}=r .
$$
For cycle type $(1^{m_1}2^{m_2}\cdots)$ this gives
$\prod_j j^{m_j}m_j!$ choices. Use one group letter for each
$p$ cycle, with $y_i$ denoting the letter of $i$'s cycle. Require
$$
                    W(K;y)=W(q^{-1}K;y)=1                       \tag{1}
$$
as defining words, where $W$ takes one product per cycle in its
forward order. Count the choices giving the trivial group. Even
summing over $p,r$, the number $b_n$ satisfies
$$
                         b_n\le1152 n S_{48n}.                    \tag{2}
$$
The triples sector alone contains the unrestricted growth problem.
In the [two noncrossing triple partitions](two-noncrossing-triple-partitions.md)
take $p=P$, $K=\sigma^{-1}$ and $r=\sigma^{-1}P\sigma$. Invert
all generators. The first family in (1) already presents the trivial
group on each of the successful inputs there. This injects those
inputs and uses the fixed numerical order in that reduction.
Thus unbounded $\log(1+b_n)/n$ suffices and is necessary for
the unrestricted superexponential lower bound by the cited inverse.

## The six returns

In the free mother $F(p,q,K)$ take the words
$$
          p,\ q,\ K,\ p q^{-1},\ q^{-1}K,\ p q^{-1} K p^{-1}K^{-1}.
                                                                  \tag{3}
$$
For each transitive permutation action take the point stabilizer
modulo all transported first returns of (3). For now allow $K$
arbitrary with $p\preceq H$ as above. Write
$$
          D=K^{-1} H K p^{-1},\qquad d_i=y_i^{-1}y_{p^{-1}i}.
$$
Then the quotient has one letter at **each name** and presentation
$$
                W(K;y)=W(q^{-1}K;y)=W(D;d)=1.                   \tag{4}
$$
Indeed $p,q$ have connected cycle incidence since $p q^{-1}=H$.
Their incidence graph has $n+1$ vertices and $n$ edges, hence is a
tree. Their pure returns let us integrate both arrow lists together
and make their labels one by a unique based change of coordinates.
The fourth return is now automatic. Label $K$ by $y$. The last
return takes the name $Ki$ to $KDi$ with label $d_i$, giving (4)
by the [based arrow criterion](dual-equations-for-the-commuting-registers.md#based-arrow-labels).

If $r=KpK^{-1}\preceq H$, then $c(D)+c(p)=n+1$ and the incidence
graph on $D,p$ cycles is a tree since $Dp$ is full. At each $p$
cycle the $d_i$ product in **reverse** order telescopes. At each
$D$ cycle its forward product is imposed. Eliminate leaves of the
tree to obtain $d_i=1$ at every name, exactly (1).

## A direct count

Use the [signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
on the directed Schreier graph with a walk for each cycle of each
of (3). The six walks through the generators in traversal order
have the following roles, distinguished even when a letter repeats.
$$
  (p),\ (q),\ (K),\ (q^{-1},p),\ (K,q^{-1}),\
                    (K^{-1},p^{-1},K,q^{-1},p).
$$
Number positions from 0 through 11. Each role appears once on every
edge of the appropriate generator as each partial word permutes the
names. Use the following rotations of roles at the positive ends
of $p,q,K$ and their reverses at the negative ends
$$
             (0,4,11,8),\qquad(1,6,10,3),\qquad(2,7,9,5).
$$
At each name number the local arrival slot of role $i$ by $2i$,
its departure slot by $2i+1$. A positive traversal has its even
slot at the positive end, a negative one its odd slot there.
Pair arrivals with the next departure in their respective role
lists, wrapping in each list. The local turn graph is connected
since the singletons link opposite ends and the fourth and fifth
walks link all three types. Turning and then rotating gives
$$
\begin{array}{cccc}
 (0,16,14)&(1,8,2,6)&(3,13,4,11)&(5,15,17)\\
 (7,22,18)&(9,20)&(10,21)&(12,19,23).
\end{array}
$$
The six ends and twelve turns therefore give the required Euler
equality. The total length is $12n$.

As in the [commutator calculation](one-commutator-equal-to-a-conjugate-in-the-mother.md#direct-transfer-including-imprimitive-actions)
the walk system is recovered from an unmarked output after at most
48 choices. Choose the local number of one slot in at most 24 ways.
Connectedness propagates this identification around its vertex,
and crossing an edge flips the low bit of a slot number. This
recovers all three directed moves up to simultaneous conjugation.
One origin reads the names in $H$ order, proving (2).

## The conjugator condition is forced by the quotient

For arbitrary $K$ let $Q$ denote (4). Put
$$
 b=o(K,q),\quad
 2e=n+1-c(p)-c(D),\quad
 2h=n+2b-c(K)-c(q)-c(q^{-1}K).
$$
Here $o$ counts joint orbits. For every field,
$$
                 \dim\operatorname{Hom}(Q,\mathbb F^+)\ge e+h.   \tag{5}
$$
Both terms are nonnegative by the permutation Euler inequality.
Thus even zero binary nullity in (4) forces $r\preceq H$ and
the plane equality for $K,q$ on every joint orbit.

In fact there is a third term. Write
$$
  J=q^{-1}K,\quad L=p J p^{-1},\quad D=K^{-1}L,\quad
  a=o(K,L),\quad 2g=n+2a-c(K)-c(L)-c(D).
$$
The first two additive lists have joint rank $c(K)+c(J)-b$ by
bipartite incidence. Summing the last rows over any one $K,L$
orbit gives zero modulo the first two lists. Indeed the negative
terms sum over a union of $K$ cycles, and the positive terms over
its $p^{-1}$ image, a union of $J$ cycles. The $a$ dependencies
in the space of coefficients of the last rows have disjoint
nonempty supports. Thus the dimension in (5) is at least
$$
     n-c(K)-c(J)-c(D)+a+b=e+h+g,
$$
using $c(p)+c(q)=n+1$. This proves (5), and zero nullity also
forces $a=b$ by the two plane equalities and $c(D)=c(q)$.

## A test using differences along a tree

In the plane case for $K,q$, the words of (1) are equivalent
to the following test with a potential $v$ constant on $q$ cycles.
Pin one value per $K,q$ orbit. Require that the differences
$$
                            v_i^{-1} v_{K i}                     \tag{6}
$$
are constant on $p$ cycles. The only solution must be identically
one over every group. Indeed label both $K,J$ by $y_i$ at $i$.
The mixed step $K i\to i\to J i$ has label one. By
[plane integration](dual-equations-for-the-commuting-registers.md#fixing-the-two-permutations)
the two sets of cycle products give one potential per orbit with
$y_i=v_i^{-1}v_{K i}=v_i^{-1}v_{J i}$. This is exactly the stated
constancy on $q$ cycles since $K J^{-1}=q$.

In particular for a $p$ involution there is a tree on the $q$
cycles. Use an edge between the two cycles at each transposition
of $p$. This follows by suppressing the two-valent $p$ vertices
and deleting the $p$ leaves of the original incidence tree.
For every pair $i,j$ the equation becomes
$$
                  v_i v_j^{-1}=v_{K i}v_{K j}^{-1}.             \tag{7}
$$
When $K,q$ are jointly transitive these tree differences are
independent coordinates. Each right side of (7) is the product
along the unique tree path between the two images. In this case
it suffices that the dependencies are acyclic, allowing the empty
path. That condition is only a sufficient one.

[Check of the local turns, the six returns and both tests](verify_two_positive_one_conjugator.py)
