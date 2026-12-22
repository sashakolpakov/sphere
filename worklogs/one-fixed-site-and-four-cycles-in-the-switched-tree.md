# One fixed site and four-cycles in the switched tree

Compose rightmost first. Fix a full $S$ on $d=4m+1$ sites. Choose two
prefixes $q,q'\le S$ in transposition length, with
$p=q'^{-1}q$ an involution having just one fixed site $o$. Count the
square roots $r^2=p$ passing the following test. Each $r$ fixes $o$ and
has four-cycles everywhere else. Put
$$
          t=S^{-1}q,\qquad u=r^{-1}qr,\qquad K=t^{-1}u.
$$
Use letters $x_i$ subject to $x_o=1$ and $x_{ri}=x_i^{-1}$.
For every cycle of $K$ impose
$$
                \prod_{i\text{ around the cycle}} x_i x_{ui}^{-1}=1.       \tag{1}
$$
Require the group to be trivial. Write $E_d$ for the maximum count at
one fixed pair of prefixes. Then for an absolute constant $C$,
$$
             E_d\le C^d S_{128d},\qquad S_N\le C^N E_{24N+1}.             \tag{2}
$$

Even for the second inequality the varying square root may be required
to exchange two fixed sets $I,J$ of size $2m$ off $o$. They are unions
of $p$-pairs. The $(t,p)$ orbit of $o$ is $I\cup\{o\}$ and the $(q,p)$
orbit of $o$ is $J\cup\{o\}$. Each remaining orbit on either side
consists of one pair. In particular all the words (1) on $J$ cancel.

## From the test to packets

In the [cycle-power criterion](cycle-powers-and-a-switched-tree-in-the-free-mother.md)
use two forward moves, the first everywhere and the second off $o$.
Thus the exponent is two on each four-cycle and **one** on the fixed
site. The numerical endpoint is $q r^{-2}=q'$. The endpoint windows
make the labels of the forward $r$ arrows exactly $x_i$ as above.
The residual walks are (1), including their displayed orientation.
In the [packet transfer](open-chains-of-matchings-and-four-permutation-substitutions.md)
there are three lists of $4d$ positions and two probe lists of $2d$
positions, giving the first inequality of (2). A bounded palette for
the packet roles and choices of cyclic origins suffice to read the
named data.

The exceptional exponent is necessary. With exponent two everywhere,
$x_o$ would only satisfy $x_o^2=1$ and taking every $x_i$ equal to the
nonidentity element of $C_2$ would solve all the relations.

## The construction

Use the [free involution test](one-free-involution-in-the-flag-mother.md)
on $n=12N$ names. Thus $A,B,M$ are pairwise connected plane in the
difference convention, $M$ is a perfect matching, and the group is
$$
 a_{Ai}=a_i,\qquad b_{Bi}=b_i,\qquad a_j=b_j=1,\qquad
                 a_i b_i = a_{Mi}b_{Mi}.                              \tag{3}
$$
Here $j$ is the chosen reference name. Regard the $M$ pairs as edges
between cycles of $A$ and independently as edges between cycles of $B$.
Choose a spanning tree in each graph, denoted by $T_A,T_B$.

Use the original names $I$, a copy $J=I^*$, and $o$. Take
$r(i)=i^*$ and $r(i^*)=Mi$ for $i\in I$, and fix $o$. Thus $p=r^2$
is $M$ on both copies. Define two permutations $t,u$.

* On $I\cup\{o\}$ use $A,B$ respectively, inserting $o$ immediately
  after $j$ in both.
* On the copy of each pair, $t$ interchanges the two sites if the pair
  belongs to $T_B$ and fixes both otherwise. Independently $u$ interchanges
  them if the pair belongs to $T_A$ and fixes both otherwise.

Set $q=rur^{-1}$ and $S=qt^{-1}$. On $J\cup\{o\}$ the permutation $q$
is the copy of the augmented $B$. On $I$ it interchanges precisely the
pairs in $T_A$.

To verify the clock, take vertices the cycles of $t$ and of $q$ on
opposite sides and edges the sites. On $I$ this gives the tree $T_A$
with each tree edge subdivided once and one pendant edge at each end of
each unused pair. The $J$ edges give the analogous tree from $T_B$.
The edge $o$ joins their two vertices containing the insertions. Thus the
whole incidence graph is a tree. In particular $c(t)+c(q)=d+1$ and
$S=qt^{-1}$ is full, by the transitive permutation Euler inequality.
Hence $q\le S$.

Both $(t,p)$ and $(u,p)$ are plane on each orbit. On the original sites
the extra $p$ singleton increases the size and $c(p)$ by one, preserving
the two other cycle counts in each plane equality by insertion. On each
copy pair the equality is immediate. Conjugation by $r$ preserves $p$,
so $(q,p)$ is plane too. Each of $(t,p),(q,p)$ has $1+n/2$ orbits and
$c(p)=n+1$. Adding the two plane equalities gives
$$
               c(tp)+c(qp)=2d+2-c(t)-c(q)=d+1.
$$
This says precisely $q'=qp\le S$.

## The group and recovery

On each copy pair $u$ either fixes both sites or interchanges them, so
the two factors in (1) cancel at each site there. The relations along
$r$ leave a single letter per original $M$ pair and determine the copy
letters as inverses. On $I\cup\{o\}$ the permutation $K$ fixes $j$,
giving $x_j=x_o=1$. Its other cycles are those of $A^{-1}B$ with
$j$ replaced by $o$. After this equality the remaining relations are
exactly (1) on $I$ with $u=B$ and $K=A^{-1}B$.

By [integration on a plane pair](a-third-plane-pair-from-the-switched-return-rank.md#integrating-the-labels),
these walks are equivalent over every group to $x_i=a_i b_i$ with $a$
constant on $A$ and $b$ constant on $B$, uniquely normalized by
$a_j=1$. Indeed the first potential there is $a_i^{-1}$ and the second
is $b_i$. Then $x_j=1$ pins $b_j=1$ and $x_i=x_{Mi}$ gives exactly (3).

Name the full clock $S$ in the fixed cyclic order. From the output the
$(t,p)$ orbit of $o$ recovers $I\cup\{o\}$. Delete $o$ in the restrictions
of $t,u$ to recover $A,B$, with $j=t^{-1}o$, and restrict $p$ to recover
$M$. At fixed named $A,B$ there are at most $n$ simultaneous namings of
this reading since their joint centralizer acts freely. The two prefixes
have at most $4^{2d}$ choices. Applying the free involution count for
each vertex count $V$ and summing over $V\le4N$ proves (2).

One can instead use the
[four-regular doubling](a-four-regular-plane-map-in-the-universal-matching-count.md)
before this construction to require that all $A$ cycles have length
four and all $B$ cycles have length eight, at $d=96N+1$. Then $t,q$
have bounded cycle lengths as well.

[Construction, readback and word checks](verify_switched_four_cycles.py)
