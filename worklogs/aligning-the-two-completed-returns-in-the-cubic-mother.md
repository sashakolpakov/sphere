# Aligning the two completed returns in the cubic mother

This gives a simultaneous construction for the [component tree completions](the-component-tree-for-marked-permutation-returns.md). It uses one pair of involutions in the cubic mother and keeps the three projected orders $Sp,Sq,Sr$. We allow the fourth order, the first return of $F$, to change. The exact test for a pass below uses the resulting $F$ cycles.

Take fixed $p,q,r$ on $t$ marks with $\langle p^{-1}r,q^{-1}r\rangle$ transitive. Vary a full cycle $S$ such that both $(Sp,p^{-1}r)$ and $(Sq,q^{-1}r)$ are plane on components. Keep a class of size at least $4^{-t}$ times the original size on which both component trees are fixed as in the cited proof. More precisely their cut partitions are fixed, and the incidences with projected components may vary.

## Independent choices in the marked intervals

Take the two separate cut completions from that proof. In the $q$ completion write $C$ for the involution and $Z_q=q X_{0,q} C$. In the $p$ completion use $D$ and $Z_p=p X_{0,p} D$. Extend permutations on the marks by the identity outside. The first return of either $Z$ is $r$. Every cycle meets the marks, since in the construction all vertex cycles before multiplication by $p$ or $q$ contain marks. Also $C,D$ fix the marks.

Between a mark $i$ and the next mark $ri$ each permutation thus gives a list of extra sites. Merge the two lists in **any** order preserving both given orders. A step of this merge can take one site from each list, identifying them. The merged lists give a common permutation $Z$. Each involution extends by fixing all sites taken only from the other list. The total number $m$ of sites is at most $9t$.

Put $F'=SZ$. Both $(F',C)$ and $(F',D)$ are connected at cycle equality. Indeed before merging this follows from the component trees and the identity $F'=S q X_{0,q}C$ on the first completion, with the analogous identity on the second. In either permutation chart the extra sites from the other list are insertions of fixed darts. Each such insertion preserves transitivity and both the rotation and product cycle counts, increasing the involution cycle count and size by one. A joint step in the merge is just a renaming in each separate chart. Moreover
$$
         (F'C)|_{\rm marks}=Sq,\qquad
         (F'D)|_{\rm marks}=Sp,\qquad F'|_{\rm marks}=Sr .
$$
Inserting a fixed dart in $F'$ only subdivides a step in $F'C$ or $F'D$ for the corresponding chart.

## Returning to one pair of involutions

Take
$$
  T=CD,\qquad P=C T^{-3},\qquad L=C T^{-4},\qquad F=F'T^{-4}.
$$
These are the original [three-bank coordinates](two-plane-charts-for-unrestricted-dihedral-returns.md). Indeed $CTC=T^{-1}$ gives $P^2=L^2=1$, $LP=T$, $PT^3=C$, $PT^4=D$ and
$$
                        FL=F'C,\qquad FP=F'D.
$$
Thus the two completions share a single mother-group table for every merge.

The following is an exact pass criterion for this table.

1. Require $c(F)=c(F')$.
2. Put $u_i$ equal to the variable of the $F$-cycle of $i$, normalized to one on one cycle. Put
$$
      w_i=u_i^{-1}u_{Pi},\qquad H_i=w_i w_{Ti},\qquad E_i=H_{Ci}H_i^{-1}.
$$
Require the reversed products of $E_i$ around the $F'$ cycles to present the trivial group on these variables.

To prove sufficiency, note that $c(C)=c(L)$ and $c(D)=c(P)$ by conjugacy by powers of $T$. Thus condition 1 supplies the required Euler sums for $(F,L)$ and $(F,P)$. Triviality in condition 2 forces their connectivity even using just the abelianization. For $(F,P)$ a nonconstant function constant on components, shifted by its value at the root, would give nonzero $u$ with $w=0$ additively. For $(F,L)$ such a function would satisfy $u_{Pi}=u_{Ti}$, so the additive increment
$$
               \sum_{j=0}^3(u_{T^ji}-u_{PT^ji})
                      =u_i-u_{T^4i}=u_i-u_{F'i}
$$
telescopes on every $F'$ cycle. This is again a contradiction. With connectivity proved, the three-bank theorem gives the full nonabelian criterion in both directions. The extra final word there is redundant.

## Multiplicity and the effect of overlaps

The input cycle $S$ is recoverable from the unmarked triple $(F,P,L)$ with at most $2^m t$ ambiguity. Choose the marked subset and compute the three first returns above. The inverse products give $p^{-1}r,q^{-1}r$ in the new names, so a single marked image specifies the entire identification with the fixed table by transitivity. Then $Sr$ gives $S$. In the [auxiliary matching construction](auxiliary-matchings-in-a-split-return-cycle.md) this transitivity always holds. The generated group contains $p^{-1}q$, which traverses all copies of each name of each type. The permutation $q^{-1}r$ joins $B_i^1$ to $A_i^1$ and $A_i^1$ to a copy of $B_{T_0^{-\epsilon}i}$, where $T_0$ is the numerical clock there. These moves connect all names.

Consequently a superexponential number of distinct $S$ admitting successful merges at linear size would transfer to unmarked spheres by [bank recovery](dihedral-packets-with-one-open-return-in-the-cubic-mother.md#closing-the-three-bank-square). There are only exponentially many separate merge records given the cut tables, since each step has three types. One may group by size and by a single merge if desired.

If the two supports are disjoint then $T^2=1$, $F=F'$, and $P=D,L=C$. All four charts pass their connectivity and Euler tests, even for the factorial projected family. But every increment is one. On a two-site component either $P$ is the identity or $T=P$, and the two factors of $H_i$ cancel. Thus the group is free of rank $c(Sr)-1$.

A first genuinely interacting case occurs when each component of the two matchings is an isolated site, a single edge of one colour, or a path on three sites. Call the $C$ edges of the three-site paths active. Then condition 2 reduces to reading
$$
                       u_{Ci}^{-1}u_i
$$
on the active ends in reverse $F'$ order, with no other increments. Indeed on a path $T^3=1$, $P=C$, and the three successive $w$ values consist cyclically of a letter, its inverse and one. The increment $E_i$ is the inverse of $w_i w_{Ti} w_{T^2i} w_{T^3i}$, giving the stated formula. In particular the active edges must connect the $F$ cycles and the $F'$ cycles separately. The first necessity follows from potentials and the second from the vanishing sum of the exponent rows on each active component of $F'$.

When the active edges form a spanning tree on both sets of cycles, the group is trivial. A leaf $F'$ word kills the difference on its one active edge. Proceeding up the tree kills all the differences, forcing equality on the connected $F$ graph. This case alone has an exponential count. To see this, let $C_*,D_*$ retain just the two matchings on these active paths. Then $F=F'D_* C_*$, since on each active path $T^{-4}=T^{-1}$. The pair $(F,C_*)$ is a tree, so $FC_*=F'D_*$ is a full cycle. Thus $(F',D_*)$ is also a tree by edge count. Record the ordered tree $(F',C_*)$, retaining all site positions, at exponential cost. Since $F'C_*$ is one full cycle, the involution $C_*D_*C_*$ must be noncrossing there to give the required $c(F)$ cycles. Recover $D_*$ by conjugation. Both remaining matchings can now be restored noncrossingly in the product cycles of their respective connected trees, at exponential cost. Thus a larger count requires surplus active edges or longer alternating components.

[Alignment, group and component tests](verify_component_tree_returns.py)
