# Opposite pages on two blocks of the full positive cycle

All permutation products act rightmost first. On a common set of
$2m$ names, take two full cycles $L,R$ and two perfect matchings $E,F$,
each separately noncrossing in **both** orders. They may share pairs.
Write $[i]$ for an orbit of $E,F$, with $k$ orbits in total. Use one
letter $z_{[i]}$ per orbit, pin any one letter to $1$, and impose
$$
           \prod_{i\text{ around }\delta}
                z_{[i]}^{-1} z_{[Li]}=1
                \qquad (\delta\text{ a cycle of }RL).            \tag{1}
$$
Call triviality a pass. The pin is immaterial by a common left
multiplication. Count simultaneous classes, or fix the orders and
matching pairs on two **separately named** lists and count
registrations carrying both matchings to their counterparts.

The sphere growth problem is equivalent to this count, even with
the following additional restrictions.

* Every $E,F$ orbit is a four-set. In each four-set, the two
  pairs of one matching are adjacent in $L$ and the two pairs
  of the other are adjacent in $R$.
* There is a canonically determined common tree of the two lists,
  defined below. It can be required to be a star.

For a quantitative version, let $D_m$ count the unrestricted simultaneous
classes here and let $D_m^*$ impose the two restrictions. The
[connected strict matching](connecting-both-projections-of-a-strict-matching.md)
count and the sphere count satisfy, with an absolute $C$,
$$
        L_h^{\rm conn} \le 2^{4h}(2h)D_{2h}^*,\qquad
        D_m^* \le D_m \le C^m S_{192m}.                            \tag{2}
$$
Together with the [strict comparison](a-single-strict-matching-in-the-free-mother.md)
this gives both growth implications. For the separately named version
there are at most exponentially many list types, by parentheses on
each of the two full orders. Each simultaneous class has at most
$(2m)^2$ registrations at such fixed lists, since a full order has
only $2m$ automorphisms. These observations also apply with the extra
restrictions.

## Two blocks and an explicit single join

Use the [block construction](crossing-components-of-the-full-positive-cycle.md)
with opposite pages on blocks $U,V$. On the slots
$H_i^U,P_i^U,H_i^V,P_i^V$ take the two rotations $\mathcal R$ that
place $H_i,P_i$ consecutively and advance the index by $L^{-1}$ in
$U$, by $R^{-1}$ in $V$. Put the following matching $\mathcal E$
on two pages:
$$
 \begin{array}{c|cc}
        & U & V\\ \hline
  0 & E\text{ on }P^U & E\text{ on }H^V\\
  1 & F\text{ on }H^U & F\text{ on }P^V .
 \end{array}
$$
Each page is noncrossing within each block. Match $P_i^U$ with $H_i^V$
and $P_i^V$ with $H_i^U$ by $M$. It commutes with $\mathcal E$.
Equivalently, in separate names the two cross transports are inverses
and the first transports each of $E,F$ to its mate. The graph of
the four-sets of $\mathcal E,M$ has two vertices, a forward edge $e_i$
per $E$ pair and a reverse edge $f_i$ per $F$ pair. Use the same
notations for their labels.

On the $P$ bank all cycles of $\mathcal R M$ are transpositions,
giving $e_i f_i=1$. Thus $e_i=f_i^{-1}=z_{[i]}$. On $H$ read
the inverse walks. From $H_i^U$ they go to $H_{Li}^V$ and then
$H_{RLi}^U$, reading $e_{Li}f_{RLi}$. Moving the last factor to the
front of the cyclic product gives exactly (1), without commuting
letters.

To pin the edge at $j$ set
$$
      C=(P_j^U\ P_j^V)\mathcal R .
$$
This is one full alternating order and the pages remain noncrossing
since the blocks have been concatenated. In $CM$ this cuts the
indicated transposition into two singletons, precisely replacing
$e_j f_j=1$ by $e_j=f_j=1$. This is the
[full numerical cycle](a-full-numerical-cycle-for-two-positive-lists.md)
at $d=4m$ with no length restriction needed for the forward bound.
The two singleton $P$ positions recover the cut itself. Thus
$C,\mathcal E,M$ and the bank and page marks recover $\mathcal R$
and its two blocks, distinguished by the pages on $P$. Read $U$
as the common names, carry them to $V$ by $P_i^U\mapsto H_i^V$,
and read both orders. No hypothesis about the crossing components
within a block is needed. The exponentially many fixed numerical
page data and the bound $1152 d S_{48d}$ at each give the last
inequality in (2).

## One tree edge per alternating polygon

Here full binary rank of (1) is sufficient. Put
$$
    T=FE,\qquad X=EL,\qquad Y=RE .
$$
Then $TX=FL$, $YT^{-1}=RF$ and $YX=RL$. Each of
$X,Y,TX,YT^{-1}$ has $m+1$ cycles by noncrossing. Write
$$
 a=o(X,Y),\qquad b=o(TX,YT^{-1}),\qquad v=o(X,Y,T)
$$
for joint orbit counts. In each $X,Y$ orbit the sum of the rows
of (1) is zero since $[Li]=[Xi]$. Likewise for $TX,YT^{-1}$,
using $[Li]=[TXi]$. The two spaces of orbit indicators on the
$YX$ cycles intersect in dimension $v$, since the two generating
pairs together generate $X,Y,T$. The permutation Euler inequality
on each family gives $c(YX)\le2a-2$ and $c(YX)\le2b-2$. Hence
$$
       k-1\le c(YX)-a-b+v\le v-2 .
$$
Each alternating $E,F$ polygon, including a common pair, consists
of two cycles of $T$ exchanged by $E$. Make one edge for each
polygon, with ends the $X,Y,T$ orbits of the two cycles. This graph
is connected since $EX=L$ is full. Thus $v\le k+1$, proving equality
and a tree. Both plane inequalities above are also equalities.

Crucially the same vertex partition can be read **separately** as
the orbits of $X,T$ on the first list, or of $Y,T$ on the second.
Indeed the same graph proof using $EX=L$ or $YE=R$ bounds either
finer orbit count by $k+1$. Thus the matching of the alternating
polygons between the lists is a tree isomorphism. For each matched
edge, once one slot image is chosen, $E,F$ propagate all slot images
on that polygon, at total cost at most $2^{2m}$. The choices of tree
isomorphism are bounded by $(k+1) \prod_w (\deg w)!$ using a root.
In particular bounded degree gives an exponential bound. The
argument does not assert that $X,Y$ alone are transitive on each
vertex or that the tree isomorphism has to preserve a cyclic order.

The group on a tree of this type is a free product of local
groups. At each vertex use the same equations restricted to its
slots, one letter per incident edge and one local pin. Indeed, root
the tree at one endpoint of the globally pinned edge. At each
nonroot vertex choose its parent edge as local pin, and at the
root choose the global pin. Replace each incident label by its
left quotient by the local pin value. Every factor of (1) stays
unchanged. In the reverse direction, knowing the parent edge
value determines all descending edge values from these ratios,
starting with the pinned edge. This is an invertible free-group
substitution.

In particular the local words at a vertex with $d$ incident edges
have binary rank exactly $d-1$ if the global rank test holds.
The pairs $X^{-1},T$ and $Y,T$ are connected plane there: for
instance the first global Euler sum is
$c(X)+c(T)+c(TX)=2m+2(k+1)$, tight over the $k+1$ orbits.
Writing $a_w,b_w$ for the restrictions of the two orbit counts
$a,b$ at the vertex, there are $a_w+b_w+d-2$ local $YX$ cycles.
To see this add the two local Euler equalities for the pairs
$X^{-1},Y$ and $(TX)^{-1},YT^{-1}$ and subtract those for
$X^{-1},T$ and $Y,T$.

## The universal star

Begin on $m$ sites with $X_0^{-1},Y_0,T_0$ pairwise connected
plane in the difference convention, with their cycle counts adding
to $m+2$. Require the [triangle presentation](native-sphere-tables-from-three-set-partitions.md)
on these cycle sets to be trivial. We may take $T_0$ perfect.
Here is an explicit input from the connected strict matching count
at $m=2h$. Denote its permutations by $P,W,Q$, with $Q$ the matching,
and put
$$
         X_0^{-1}=QP^{-1},\qquad Y_0=QW^{-1},\qquad T_0=Q .
$$
Indeed $P,Q$ and $W,Q$ are connected plane, $c(P)+c(W)=h+2$,
and $PQ,WQ$ are connected plane by the
[opposite-pair observation](a-single-strict-matching-in-the-free-mother.md#two-choices-of-the-moving-matching).
This gives the stated compatibilities and balance by taking cycle
counts, since the difference with $Q$ gives $P$ or $W$.
By [integration on a plane pair](one-bijection-between-a-tree-and-its-complement-in-the-free-mother.md#a-group-substitution-and-one-missing-equation)
the positive word variables have the forms
$x_i=g_i^{-1}g_{Qi}=h_i^{-1}h_{Qi}$ with $g,h$ constant respectively
on $QP^{-1},QW^{-1}$ and one value of each pinned at a common slot.
Equating them says $g_i h_i^{-1}=g_{Qi} h_{Qi}^{-1}$, precisely the
triangle presentation after eliminating the $Q$ letters.

In each $T_0$ cycle choose a path of consecutive transpositions
spanning that cycle. Partition all these edges into a tree on the
$X_0$ cycles and a tree on the $Y_0$ cycles, projecting the endpoints
to the indicated cycles. To obtain the partition, eliminate the
$T_0$ variables in the abelian triangle equations and subtract
successive rows along the paths. With one $X_0$ and one $Y_0$
variable pinned, the resulting matrix is square of order
$m-c(T_0)$ and nonsingular. Expanding on the two column sets gives
a nonzero product of reduced incidence minors, hence the two trees.

Use a second copy $i^*$ of each site. Define $X,Y$ by $X_0,Y_0$ on
the original sites and by $X',Y'$ on the copy. Use for $X'$ the
permutation cycling each component of the first edge set in $T_0$
order, and for $Y'$ use the second edge set in reverse order.
Consequently
$$
 X'\le T_0,\quad Y'\le T_0^{-1},\quad
 |X'|=c(X_0)-1,\quad |Y'|=c(Y_0)-1
$$
in transposition length. With $E$ exchanging $i,i^*$, set
$$
 T=T_0\sqcup T_0^{-1},\qquad F=TE,\qquad L=EX,\qquad R=YE .
$$
Then $F$ is a perfect matching since $ETE=T^{-1}$ and $F$ changes
copies. The returns of $L,R$ on the originals are $X'X_0,Y_0Y'$.
These are full since their transpositions join the cycles of the
respective permutations by spanning trees. Both orders have
$c(EL)=c(RE)=m+1$. Also
$$
 c(FL)=c(TX)=c(T_0 X_0)+c(T_0^{-1}X')=m+1
$$
by compatibility of $X_0^{-1},T_0$ and the prefix length of $X'$.
Similarly $c(RF)=c(YT^{-1})=m+1$. These are precisely the four
noncrossing tests.

The polygons correspond to $T_0$ cycles. The rows on copy sites
are individually empty after reduction since $X'$ preserves these
cycles. On the originals the products are
$\prod z_{[i]}^{-1}z_{[X_0 i]}$ along $Y_0 X_0$.
They express precisely that $z_{[i]}$ has a factorization
$a_i b_i$ with $a_i$ constant on $X_0$ and $b_i$ constant on $Y_0$.
For example the product condition in
[plane integration](a-third-plane-pair-from-the-switched-return-rank.md#integrating-the-labels)
on $Y_0^{-1},X_0$, with label $z_{[i]}^{-1}$, gives this assertion
by taking inverses of the factors. The factorization is unique
after normalizing $a_j=1$, and $z_{[j]}=1$ then pins $b_j=1$.
Thus (1) gives exactly the original trivial triangle presentation.

The $X,T$ orbits are the originals together as one vertex, and
the copy of each $T_0$ cycle as a separate leaf. The result is
the advertised star. When $T_0$ is perfect, along each copy pair
one of $X',Y'$ fixes both sites and the other interchanges them.
From $L=EX,R=YE$ the two $E$ pairs are adjacent in $L$ if $X'$
fixes, the two $F$ pairs otherwise. In $R$ the roles are exchanged.

For recovery mark the original half by at most $2^{2m}$ choices,
or recover the centre from the tree when it is unique. Read
$X_0,Y_0,T_0$ by restricting $EL,RE,FE$. This recovers $P,W,Q$
up to names without marking how the two trees were selected.
At a fixed named $P,W$ there are at most $m$ identifications since
$P,W$ are transitive together. This proves the first bound of (2).

[Checks of the two banks, tree, matching special case and noncommuting words](verify_positive_dipole.py)
