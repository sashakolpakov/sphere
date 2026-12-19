# Registering two Schreier actions along common cycle intersections

In the [one-involution count](one-free-involution-in-the-flag-mother.md), write $R$ for the permutation whose cycles are the nonempty intersections of an $A$-cycle and a $B$-cycle, in their inherited order. Put
$$
 t=o(R,C),\qquad
 q=c(R)-c(A)-c(B)+1.
$$
Here $o$ counts joint orbits. In fact $C$ can be arbitrary in this note. We assume pairwise compatibility of $A,B,C$ as defined in that count.

**Bound.** The number of simultaneous conjugacy classes with at most $t$ such orbits is at most $K^n t!$, for an absolute $K$. The same bound holds for named $C$ at fixed $A,B$. More precisely the only factorial in the decoder is
$$
                        \prod_\tau m_\tau!,
$$
where $m_\tau$ counts occurrences of a transitive permutation pair type $\tau$ in the restriction of $(R,C)$ to its joint orbits. Thus the full count in any family with $\sum_\tau m_\tau\log m_\tau=O(n)$ is exponential.

To prove this, put $A,B$ under a common full cycle in the transposition order. The intersection partition is noncrossing and the two inherited orders agree. Thus $R$ is a prefix of both $A$ and $B$. Record the transitive pairs $(A,C)$ and $(B,C)$ independently up to conjugacy at exponential cost by the same full-cycle argument. In the first record mark $R$ as a prefix of $A$, in the second as a prefix of $B$, at total cost at most $4^{2n}$.

Every possible identification of these two records must intertwine both $R$ and $C$. Match isomorphic orbits, contributing the factorials above. For each matched pair of orbits one image of a selected site determines the entire intertwiner by following $R,C$. The product of their sizes is at most $2^n$. Once identified, the records give the whole triple. The named version costs at most another factor $n$ by transitivity of $A,B$.

## The surviving variables

The [overlap presentation](native-sphere-tables-from-three-set-partitions.md#a-free-group-on-the-overlap-components) gives exactly $t-1$ free letters before $q$ relations. In detail, on each joint orbit the value $a_i b_i$ is constant. Make one directed edge per $R$-cycle from its $A$-vertex to its $B$-vertex and label it by that common value. Setting $a_j=b_j=1$ fixes one orbit label. The other variables on vertices are recovered by multiplying labels and inverse labels along a spanning tree containing the reference edge, since $b_i=a_i^{-1}(a_i b_i)$. This leaves the cycle words on $q$ remaining edges. Triviality therefore requires $t\le q+1$.

More precisely, if $D$ is the dimension over any field of the abelianization with coefficients in that field, $t\le q+1+D$. In particular, at bounded $D$, an exponential bound holds as soon as the fixed **simple** incidence graph of $A,B$ has cycle rank $O(n/\log(2n))$. One may also bound the number of fixed-pair solutions by using only the repeated types with high multiplicity. For example if at most $O(n/\log(2n))$ sites belong to types of multiplicity greater than a fixed constant, the factorials together still cost at most exponentially many choices.

## Joint propagation on the smaller system

There is a stronger bound for certificates using any of the three kinds of letters. Write the system before taking the spanning tree as
$$
                             a_i b_i = d_{[i]},
$$
where $[i]$ is the joint $(R,C)$ orbit. Each $R$-cycle supplies one equation. Choose some letters as seeds, then repeatedly take any equation with two known letters and mark the third. This is the ordinary two-known-side rule applied **after** passing to the common intersections. Suppose a complete marking uses $u,v,w$ seeds in the $a,b,d$ families respectively. If no such choice exists, that triple does not contribute. The number of triples admitting such a choice is at most
$$
                            K_1^n u!\,v!\,w!.                    \tag{4}
$$
One may charge factorials separately within each cycle length or joint orbit type.

To see this, record all three transitive pair actions up to conjugacy, with $R$ in the two records using $C$. At each $A$-cycle a registration is the cyclic bijection between its site lists in $AB$ and $AC$. At each $B$-cycle it is the cyclic bijection between $AB$ and $BC$. At each $d$ it is the full intertwiner between the corresponding $(R,C)$ orbits in $AC$ and $BC$. Mark the seeds in both lists of each kind. Record the three seed bijections and one site image per seed. The latter cost at most $2^{3n}$ since the source sets within each kind are disjoint.

Whenever two identified lists meet at a site in their shared record, both images are known. They determine the one site correspondence needed for the remaining list. For instance, known $a,b$ at a site of $AB$ give the site image from $AC$ to $BC$, hence the entire intertwiner on that joint orbit. Known $a,d$ at a site of $AC$ give the image from $AB$ to $BC$, hence the entire $B$-cycle. The third case exchanges $A$ and $B$. The records suffice to find all enabled steps without transmitting an order. This proves (4). In particular, if every member of a family admits $O(n/\log(2n))$ seeds, the family is at most exponential.

Setting a reference edge equal to one need not be free in this decoder. The two pinned vertices can always be charged as two additional seeds. The argument does not infer the existence of a small seed set from triviality of the group.

[Verifier](verify_common_intersection_registration.py) independently renames the three views and reconstructs the site correspondences from mixed seeds.
