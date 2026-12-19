# Products of changes of the last cubic generator

Consider the maximum $E_q$ of the [fixed epimorphism problem for the cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md). Its free choice is the transport $K$ of $t$ from block 3 to block 0. It satisfies
$$
                    K^2=Y K Z,\qquad Y^2=1
$$
in ordinary function notation. The following estimates hold even before testing normal generation.

## Simultaneous choices

Fix a solution $K$. For lists $\mathcal C_1,\ldots,\mathcal C_m$ of permutations including the identity, assume $K h$ is a solution for each listed $h$, and $K h_i h_j$ is a solution whenever $i<j$ and $h_i\in\mathcal C_i,h_j\in\mathcal C_j$. Count distinct products in $\mathcal C_1\cdots\mathcal C_m$. In particular the estimates apply when all these products give passing changes.

**Binary choices.** If each list contains only one alternative to the identity, the bound is $3^{q/3}$, independent of the number of lists. The alternatives can overlap and have arbitrary orders. This also holds for any one coset $K H$ of solutions with $H$ a subgroup.

**Arbitrary lists.** There are explicit quotient actions of the individual lists, on $d_i$ points for list $i$, with $\sum_i d_i\le q$, such that
$$
 \left|\mathcal C_1\cdots\mathcal C_m\right|
       \le e^{O(q)}\prod_i |\overline{\mathcal C}_i|
       \le e^{O(q)}\prod_i\min\left\{|\mathcal C_i|,d_i!\right\}.
$$
Here the bar denotes restriction to the specified quotient actions, with $d_i=0$ allowed. Over each orbit of the group of all changes it suffices to retain the quotient action of **one** list. In particular, if this group is transitive then up to an exponential factor the count is at most the size of the largest single list. This limits amplification by multiplying families on overlapping sets of letters.

To prove the statements put $J=Z^{-1} K$. The square implies $K Z^{-1}=K^{-1} Y K$, so $J$ is an involution. For any admissible change $h$, the permutation $J h$ is again an involution. Thus $J h J=h^{-1}$. Applying this to $h_i,h_j$ and $h_i h_j$ gives $h_i h_j=h_j h_i$. Hence the groups $H_i=\langle\mathcal C_i\rangle$ commute elementwise for distinct indices. In the binary case they generate an abelian group. For a single coset, inversion on $H$ is an automorphism, again giving an abelian group. The order of an abelian permutation group is at most the product of its orbit sizes by regularity on each orbit. Use $v\le3^{v/3}$ for every positive integer $v$.

## One quotient per orbit

On any orbit $\Omega$ of $H=\prod H_i$ write $n=|\Omega|$, $M_i=\prod_{j\ne i}H_j$, and let $a_i$ count the $M_i$-orbits in $\Omega$. Each has $n/a_i$ points since $M_i$ is normal. Each $H_i$ acts transitively on the set of these orbits, fixing all the other quotient coordinates. Consequently the simultaneous map from $\Omega$ to the product of these sets is onto. In particular
$$
                             \prod_i a_i\le n .
$$
Designate an index $i_*$ with largest $a_i$. Assign this quotient to list $i_*$, of size $a_{i_*}$, using disjoint sets for the different $\Omega$. This defines the $d_i$ and gives the asserted sum.

On $\Omega$ the kernel of $H_i$'s action on its $a_i$ parts has order at most $(n/a_i)^{a_i}$, since it centralizes $M_i$ and preserves each part. A commuting permutation on a transitive set is determined by one point image. Thus even for the designated index its kernel contributes at most $\exp(n/e)$ choices. For an undesignated index $a_i\le\sqrt n$. Including the permutation of parts, its whole image on $\Omega$ has order at most $a_i!(n/a_i)^{a_i}\le n^{\sqrt n}$.

These last estimates need to be multiplied for at most $\log_2 n$ indices. Indeed build a transitive subproduct, starting with the designated factor. If its orbit of a chosen point is proper, some new factor enlarges it. The old product is normal in the enlarged one, so the orbit at least doubles. After transitivity is reached the remaining factors together centralize that transitive group and contribute at most $n$ choices. The total cost beyond the designated quotient on this orbit is at most
$$
                 \exp(n/e)\, n^{1+\sqrt n\log_2 n} = e^{O(n)} .
$$
Counting all orbits proves the claim. The estimate needs no closure within any one list.


## Without an involution assumption

There is an analogous $3^{q/3}$ bound for any coset of solutions to $K^2=YKZ$, with arbitrary $Y,Z$. More generally take changes from one list for which every pair product, including squares, is admissible. Let $H$ be the group they generate. The exact change equation is
$$
                Z^{-1}hZ=(K^{-1}hK)h .
$$
Comparing it on two changes and their product gives $[H,K^{-1}HK]=1$ elementwise. The right side is now a homomorphism, so the change equation holds on all of $H$.

For any subgroup $L\le H$, the two commuting actions $L,K^{-1}LK$ and their diagonal action have the same number of moved points, since the diagonal is conjugate to $L$ by $Z$. For $L\ne1$ the two moved sets overlap, as otherwise the diagonal would move twice as many points. At an overlap point choose the action with smaller orbit length $m\ge2$ and replace $L$ by the point stabilizer in this action, of index $m$. It fixes the whole orbit of the other action through the point, by commutation. Every one of these at least $m$ points was moved before, because the other action preserves the moved set. The number of common fixed points of $L$ in the chosen action has therefore increased by at least $m$. Both actions have identical fixed-point counts for each subgroup, so we can switch between them in successive steps.

Iterating to the identity gives $|H|=\prod m_j$ and $\sum m_j\le q$, proving the bound. For the bare equation equality occurs on disjoint triples with $K=1$, $Y=Z$ reversing each triple and $H$ the product of the groups of rotations. This last example makes no claim about transitivity or the return test.
