# Sharing free products over arbitrarily interleaved permutations

Use the [one-walk test](one-walk-in-a-free-group-for-the-unrestricted-mother.md)
in the mother $F(t,p,q)$. One expensive free identity for a
permutation can serve any number of copies. With many different
permutations the copies can occur in arbitrary interleaved order.
The extra price is a walk with just **one word per permutation**
currently in use. In particular its cost has no multiplier equal
to the number of letters of the permutation.

## Statement

Fix $r$ different permutations $\pi_c$ of $1,\ldots,m$ fixing
the first position. Any permutation can be padded by one such
position. Let $w_1,\ldots,w_k$ be any sequence in $1,\ldots,r$.
In a free group with independent generators $P_1,\ldots,P_k$,
measure lengths in any common free basis.

Keep $r$ registers $Z_c$ initially empty. At $s$ replace
$Z_{w_s}$ by $P_s$. Just before this replacement write
$$
        V_s=\left(\prod_{c>w_s} Z_c\right)^{-1},\qquad
        \Delta_s= Z_{w_s}^{-1}P_s .
$$
The product reads increasing indices. Define
$$
       R=\sum_s|\Delta_s|,\qquad
       B=\sum_{s=1}^{k-1}|V_s^{-1}V_{s+1}| .
$$
For a setup cost $A$ depending only on the distinct permutations,
one obtains $n=m(k+r)$ pairs in the one-walk test at cost at most
$$
                         A+12n+4R+B.                              \tag{1}
$$
The first $k$ groups of $m$ sources read precisely the successive
permutations $\pi_{w_s}$ by the relative order of their partners.
This recovers the word. For the **same** permutation repeated
$k$ times one can take $B=0$ and $R\le 2k$, irrespective of the
permutation. For arbitrary mixtures the price (1) leaves an
interleaving problem at the level of the registers.

## One identity per permutation

Within a group use the order $\pi_c$ on the sources and numerical
order on the targets. Make a separate set of $m$ free generators
$H_{ci}$ for each $c$. Choose a basis $J_{ci}$ on this set such that
$$
        \prod_{i\text{ in }\pi_c} J_{ci}
               =\prod_{i=1}^m H_{ci} J_{ci} H_{ci}^{-1}.          \tag{2}
$$
For example, on inserting $i$ into the list of smaller indices,
write $W$ for the product of the earlier factors after this
insertion position and set $J_{ci}=(W H_{ci})^{-1}$.
Indeed $J_{ci} W=W H_{ci}J_{ci} H_{ci}^{-1}$, and this
triangular substitution gives a basis. Take $A=\sum_{c,i}|J_{ci}|$.

## Updating all letters of one permutation

Append $r$ final steps, updating groups $1,\ldots,r$ in this
order. For every group $c$ maintain words $Y_{ci}$, all initially
one. At ordinary step $s$ in group $c=w_s$, give $Y_{ci}$ for
$i>1$ fresh individual free letters. Put
$$
                    Y_{c1}=P_s
                     \left(\prod_{i\ne1\text{ in }\pi_c}Y_{ci}\right)^{-1}.
$$
Thus the whole product in source order is $P_s$. At the final
step of group $c$ set $Y_{ci}=J_{ci}$. The ambient rank is
$k+k(m-1)+rm=n$. At each step the $m$ pair words are
$$
                  L_i=Y_{ci,\mathrm{old}}^{-1}Y_{ci,\mathrm{new}} .
$$
They form a basis. Indeed from the $L_i$ one recovers all $Y$
states, hence all $P_s$, fresh letters and $J_{ci}$. These
generate, and the number is the free rank.

On the source side carry out the steps in chronological order
including the final steps. The product being updated is the list
of all $Y$ in group order and within group in $\pi_c$ order.
On the target side **group all steps by $c$**, keeping the order
of occurrences within each group. Visit the sites there in
numerical order and update the list of $H_{ci}Y_{ci}H_{ci}^{-1}$.
Pair the two visits making each particular change.

Here is the walk value at a visit. If $S$ is the product of the
current entries strictly after the changing one in its list,
use $S^{-1}$ on the source side and $S^{-1}H_{ci}$ on the target
side. Indeed right multiplication of the entire product by
the conjugate of $L_i$ by this walk value makes exactly the
prescribed change. Both lists start with product one and end
with the same product by (2). Use all sources then all targets.
The initial walk value is one. From the conjugated source words
one recovers the $L_i$ in order, since $S$ uses only known
states at each step. They therefore give joint generation, and
normal generation holds already for the $L_i$ themselves.

## Why the large intermediate words are charged only through differences

The first letter of a group never occurs in a suffix **within
that group** in either order. In particular $Y_{c1}$ can be
long. In $L_1$ the intervening factor at ordinary steps is exactly
$\Delta_s$, with at most $2(m-1)$ surrounding letters. The last
update of each group can also charge the length of its last
$P_s$. These lengths sum to at most $R$, since the changes
telescope in each register. All pair words together cost at
most $A+4n+2R$.

Within a step the source walk values are $V_s$ times inverse
local suffixes of length at most $m-1$. Here and in the final
steps use the actual products of the later groups as registers.
The first local suffix costs at most $m-1$ and consecutive
differences remove one letter each. The last suffix is empty.
The global values cost $B$ through the ordinary steps. The
transition to the first final step costs at most $R$, since
the two products are nested suffixes of the last register list.
During the final steps removing one register at a time costs
at most $R$ in total. At the end the source value is one.

On the target side all later groups still have empty states.
The local suffixes use only old $Y_{ci}$ for $i>1$, each
conjugated by one letter. The initial walk value in any step
has length at most $3(m-1)+1$ and the last has length one.
A consecutive difference within the step is
$H_{ci}^{-1} H_{c,i+1} Y_{c,i+1,\mathrm{old}}$ of length at
most three. Thus the walk costs at most $2n+B+2R+6n$.
Together with the pair words this gives (1).

[Checks of the products, permutation recovery and price](verify_shared_free_products.py)
