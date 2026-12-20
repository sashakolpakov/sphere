# Counting conjugators by the common block orbits

Use the [two independent complements](two-independent-complements-in-the-six-return-mother.md)
in $F(t,p,q)$. Fix the numerical long cycle $S$ on $m$ names, two
prefixes $P,P'$ of the same cycle type, $D\le P^{-1}S$ and
$D'\le (P')^{-1}S$. Put
$$
 E=D'D^{-1},\qquad k=c(P),\qquad \delta=k-o(P,P').
$$
Here $c$ counts cycles and $o$ counts joint orbits. For the
conjugators $\lambda P'\lambda^{-1}=P$ test
$$
                W(\lambda;s)=W(\lambda E;s)=1,
                  \qquad s_i=s_{Pi}.                            \tag{1}
$$
Count those having only the zero solution over $\mathbb F_2$.
This includes all passes over arbitrary groups.

**There are at most $C^m m^{O(\delta)}$ such conjugators.**
In particular a centralizer gives at most exponentially many, even
allowing both complements to vary. The same holds uniformly at
$\delta=O(m/\log m)$. The four prefix choices together cost only
exponentially many possibilities by the noncrossing description.
At equal block counts the quantity $\delta$ is half the transposition
length of the discrepancy $P(P')^{-1}$.

## Exact balance of the two comparisons

Write $|A|=m-c(A)$. For two prefixes $A,B$ of the same long cycle,
$$
          |AB^{-1}|=c(A)+c(B)-2o(A,B).                           \tag{2}
$$
Indeed use the incidence graph with rotations $A,B^{-1}$. On
each side join the sites of each block to one centre in noncrossing
order. The opposite orders give the plane equality on each component.

Put
$$
 S=H P D=H' P' D',\quad J=E^{-1}(P')^{-1}P,\quad
 t=o(P,P',E).
$$
Both displayed factorizations of $S$ are shortest. Before choosing
a conjugator there is an exact identity
$$
                         |E|+|J|=2(k-t).                         \tag{3}
$$

For a permutation $A$ let $V(A)$ be the vector space over
$\mathbb F_2$ of lists summing to zero on each $A$ cycle. It is
the image of $x\mapsto(x_i+x_{Ai})_i$, of dimension $|A|$.
For two prefixes the dimension of $V(A)\cap V(B)$ is
$(|A|+|B|-|AB^{-1}|)/2$ by (2), since the sum is spanned by
differences along the joint orbits.

Take $x$ constant on $P,P',E$ orbits and consider
$$
       u_i=x_i+x_{Di},\qquad v_j=x_j+x_{H^{-1}j}.
$$
Then $u\in V(D)\cap V(D')$ because $x_{Di}=x_{D'i}$. Also
$v\in V(H)\cap V(H')$ since
$x_{H^{-1}Si}=x_{PDi}=x_{Di}=x_{D'i}=x_{(H')^{-1}Si}$.
This is a bijection modulo constant $x$ onto the product of
the two intersections.

Indeed for arbitrary $u,v$ in these intersections solve
$x_i+x_{Si}=u_i+v_{Si}$. This is possible and unique modulo
constants since $S$ is full. The decomposition of any such
difference into three successive differences along
$i,Di,PDi,Si$ is unique as a sum of an element of $V(D)$,
one of $V(P)$ read at $Di$, and one of $V(H)$ read at $PDi$.
They span the zero-sum space by telescoping and their dimensions
sum to $m-1$ by shortest length. The list $v_{Si}$ lies in the
third space. Thus the middle difference is zero and the first
one equals $u_i$. The primed calculation gives the same result.
This makes $x$ constant on $P,P'$ cycles with $x_{Di}=x_{D'i}$
as claimed.

Consequently the intersection dimensions sum to $t-1$. All four
outer factors are prefixes of $S$ since any factor of a shortest
factorization can be moved first by conjugating the earlier factors.
Their lengths sum to $2(k-1)$. Applying the dimension formula
to both intersections gives (3), since $H^{-1}H'=P J P^{-1}$.

## Binary rank forces both plane equalities

Put
$$
 L=c(\lambda),\qquad Y=c(\lambda E),\qquad
 F=o(\lambda,E),\qquad F'=o(\lambda E,J).
$$
Each orbit of $\langle P,P',E\rangle$ is preserved by $\lambda$.
Indeed take $x$ constant on these orbits. Then
$s_i=x_{\lambda^{-1}i}+x_i$ is constant on $P$ cycles by conjugacy.
It satisfies the first list by telescoping and the second because
$x_{Ei}=x_i$. The test forces $x$ constant along $\lambda$ cycles.
In particular $t=o(\lambda,P,E)$ since $P'=\lambda^{-1}P\lambda$.

Rows in (1) have $F+F'-t$ independent dependencies of the following
form. Compare the sums on each joint orbit first for $\lambda,\lambda E$,
then for $\lambda E,\lambda E J$. The last permutation is
$P^{-1}\lambda P$, so its rows are exactly the first rows identified
via $P$. To find the overlap between the two spaces of dependencies,
give coefficients $x,y$ to the respective orbit sets, viewed as
functions on the names. Equality on the middle rows says $x=y$.
On the first rows it says $x_{Pi}=y_i$. Together these say exactly
that $x=y$ is constant on the $t$ components, using also the formula
for $J$. Therefore full rank implies
$$
             k+F+F'-t\le L+Y
                      \le\min\{|E|+2F,\ |J|+2F'\}.              \tag{4}
$$
The two upper bounds are the permutation Euler inequalities on
the successive pairs. By (3) their mean is the lower bound.
Hence **both pairs of rotations $(\lambda,E),(\lambda E,J)$
are plane on every orbit**, and the indicated dependencies are
all the dependencies.

In particular, *the exact rank supplied by the second list* on
any pass is a graph count. Join the $F$ vertices to the $F'$ vertices
using the $Y$ cycles of $\lambda E$ as edges according to containment.
There are $Z=o(\lambda,E,J)$ components. A dependency supported only
on first rows comes from coefficients agreeing on all middle rows,
hence constant on these components, modulo the $t$ common dependencies.
Thus
$$
    \operatorname{rank} W(\lambda)=L-Z+t,\qquad
    k-\operatorname{rank} W(\lambda)=Y-F-F'+Z.                    \tag{5}
$$
The latter is exactly the cycle rank. For a first list already of
full rank this graph must be a forest for **every** allowed choice
of $D,D'$.

## The graph used for counting

Let $G=o(\lambda,P)$. Take a bipartite graph with the $F$ orbits
on one side, the $G$ orbits on the other and one edge per
$\lambda$ cycle. It has $t$ components and cycle rank $b=L-F-G+t$.
Take $x$ constant just on $P,P'$ orbits. The same substitution as
above gives solutions to the first list of dimension $k-\delta-G$.
The kernel consists exactly of the $G$ orbit constants. On each
$\lambda,E$ orbit one sum of second-list rows is already given by
the first list, so $k-\delta-G\le Y-F=|E|+F-L$ by (4).

Since $EJ=(P')^{-1}P$, (2) and the triangle inequality give
$\big||E|-|J|\big|\le2\delta$. It follows by (3) that
$$
                 b\le |E|-k+t+\delta\le2\delta.                   \tag{6}
$$

On each $F$ orbit the pair $\lambda,E$ up to naming costs only
linearly many bits by (4). In the incidence graph with these
rotations record a rooted spanning tree with its vertex classes,
counts of remaining ends in its corners and a noncrossing matching
of those ends in contour order. The tree contour and matching
use two parenthesis words, and the counts have linear unary length.
The code gives a working numbering, including slots for all
$\lambda$ cycles.

## Recording the permutation of blocks

Mark a break at any $i$ with $P\lambda i\ne\lambda P i$.
There are at most $4\delta$ breaks, since they are the disagreements
of $P'$ and $P$ and (2) gives distance $2\delta$.
On a $\lambda$ cycle without a break, $P$ maps that whole cycle to
another cycle of the same length, respecting successors. Distinct
such source cycles have distinct targets. These arrows between
$\lambda$ cycles lie at the corresponding $G$ vertex.

Give the incident edges of each $G$ vertex a cyclic order with the
target of every unbroken cycle immediately next. Any closed chain
of the prescribed arrows already fills a whole $G$ vertex since its
union is invariant under $\lambda,P$. Otherwise concatenate the
directed paths, including isolated edges, in any order.
On a cycle without a break, one rotation offset now specifies $P$.
These offsets cost $O(m)$ bits in total. On the other cycles give
the image of the successor of each break explicitly. The rule
$P\lambda i=\lambda P i$ then recovers the entire map on each
intervening string. Choosing the breaks and recording these images
costs $O(m+\delta\log(m+1))$ bits.

Order the $t$ components of the graph in (6) by the known orbits
of $P,P',E$, which are separately preserved. In each take a spanning
tree rooted at an $F$ vertex. Remove the other $b$ edges in total,
leaving marked slots on both sides.

* At an $F$ vertex record its connected pair $\lambda,E$ by the
  preceding count. In this code each incident edge has a definite
  slot, namely a $\lambda$ cycle. Mark the parent slot where present
  and the removed slots. Visit the children in the remaining slot
  order given by the code.
* At a $G$ vertex give its cyclic order starting with its parent
  edge and specify which slots are removed. Visit the children in
  this order. This records exactly the order used to recover $P$.

Sizes, tree traversal and slot marks cost $O(m)$ bits by unary
lengths. Pair the removed slots explicitly with at most $b!$ choices.
The traversal now gives working numbers for all the letters.
By (6) the total cost
including the recovery of $P$ is $O(m+\delta\log(m+1))$ bits.

Finally recover $P'=\lambda^{-1}P\lambda$. To restore the prescribed
numerical names in each already indexed component, identify one
working name with its original name and propagate along $P,P',E$.
These three permutations are known in both numberings. The product
of the component sizes bounds the number of choices and is at most
$2^m$. This proves the claimed estimate without a factorial loss for
repeated components.

## Exchanging the two lists

One may replace $\delta$ in the bound by the smaller of $\delta$ and
$$
       k-o(D^{-1}P D,(D')^{-1}P'D').
$$
Indeed write $Q=D^{-1}P D$ and likewise $Q'$ on the primed side.
Use the long cycle $S^{-1}$, prefixes $Q^{-1},(Q')^{-1}$ and
complements $D^{-1},(D')^{-1}$. These are admissible because
$S=H D Q$ and its primed version are shortest. The new conjugator
$D^{-1}\lambda D'$ sends $(Q')^{-1}$ to $Q^{-1}$. Its two lists
are the old lists in reverse order, with names changed by $D^{-1}$,
since the new comparison is $(D')^{-1}D$. This transformation is
injective on the conjugators and preserves the entire group.

[Checks of the inequalities and the reconstruction of $P$](verify_common_block_orbits.py)
