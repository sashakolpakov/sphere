# Two initial fibre identifications determine all three banks of clock offsets

In the [three-offset section](three-independent-offsets-with-eight-fixed-permutation-models.md), take the full free quotient on $t,u,v,w$. Suppose the action projects onto a $k$-cycle in which $t$ advances and $u,v,w$ fix every site. Let $l$ be the fibre size. Allow arbitrary permutations above every old return, with arbitrary holonomy of the three clocks.

For any fixed connected local models of the first three packets the number of simultaneous-conjugacy classes is at most
$$
                            k^2(l!)^2.
$$
This already counts all compatible actions before the last five packets or global normal generation are tested. For $l=2$ the bound sharpens to $k^2$, attained by the passing family in the cited construction. Thus even activating arbitrarily many of the old cycles gives exactly the same maximal fixed-model count at binary fibre size.

## Propagation along the clock

The relevant pairs of named permutations in the three packets are $(u,t)$, $(v,wtv^{-1})$ and $(w,tv^{-1}u)$. Each second permutation advances the coarse clock, while each first permutation preserves its coarse sites. On a connected local model, an equivariant projection onto the coarse $k$-cycle is determined by the image of one site, so there are at most $k$ projections. If there is one, all its shifts are projections. Fix a copy of the first local model, and shift the global clock origin so that its projection is a prescribed one. There are at most $k^2$ choices for the projections from the other two local models.

Use the sheets of the first local model as the common sets. Write $U_i,T_i$ for its known within-fibre map and its step to the next fibre. In the second local model denote the two known maps by $B_i,P_i$; in the third denote them by $C_i,Q_i$. Write $G_i,H_i$ for the unknown bijections from those two $i$-fibres to the first model's $i$-fibre. The global actions of $v,w$ are then
$$
            V_i=G_i B_i G_i^{-1},\qquad W_i=H_i C_i H_i^{-1}.
$$
The named clock words give the following reconstruction in **this order**:
$$
\begin{aligned}
  H_{i+1}&=T_i V_i^{-1} U_i H_i Q_i^{-1},\\
  W_{i+1}&=H_{i+1} C_{i+1}H_{i+1}^{-1},\\
  G_{i+1}&=W_{i+1} T_i V_i^{-1}G_i P_i^{-1}.
\end{aligned}
$$
Indeed the third packet step in common coordinates is $T_i V_i^{-1} U_i$, and the second step is $W_{i+1}T_i V_i^{-1}$. Once $G_0,H_0$ are selected, these equations visit every site of the coarse clock. At the final step a mismatch with the chosen initial bijections discards the candidate. There were at most $(l!)^2$ initial choices. Together $t,u,v,w$ now determine the entire action since they freely generate its quotient.

For a binary fibre any two bijections from a given two-element set induce the same conjugation on its permutation group. Thus $V_i$ and $W_i$ are independent of the chosen $G_i,H_i$ as soon as the three model projections are known. The bound is $k^2$. The construction with one exceptional $u,v,w$-loop each supplies $k^2$ genuinely different passing actions for one prescribed list of all eight local models.

There are $\exp(O(kl))$ possible triples of connected planar local models. For example each is a planar constellation of bounded arity with $O(kl)$ darts, encoded by a rooted plane spanning tree, the cut ends of the other edges and their noncrossing matching. Hence even after allowing the planar models to vary, this whole projection sector has at most $\exp(O_c(kl))$ classes whenever $k\ge c\log(l+1)$ for fixed $c>0$. A superexponential subsequence within this four-letter route requires unbounded $\log(l+1)/k$.

## Abelian relative monodromy

Suppose the group $A$ acting on a chosen fibre, from all words of coarse displacement zero, is abelian. It is transitive, hence regular. Identify the fibres by transporting along the first clock, with a possible step in $A$ at the wrap. Transport along the other named clocks differs from this transport by elements of $A$. Conjugation of fibre permutations in $A$ by these differences is trivial. Each of the three local models is connected, so its displacement-zero subgroup acts transitively on its fibre and maps onto the entire regular $A$. It follows that the projected first model fixes a copy of $A$, and the projected second and third models contribute one group isomorphism to it each. In particular the full lists of $V_i,W_i$ are determined by two choices of isomorphism: in coordinates propagated along their own clocks their conjugations in $A$ do not change from site to site. The bound becomes $k^2|\operatorname{Aut}(A)|^2$.

If the first packet is planar, its relative regular cover of the base packet has genus zero. The active return orders $e_j$ satisfy $\sum(1-1/e_j)=2-2/l$, and their corresponding elements generate $A$ with product one, by the punctured plane rotation. If there are two, $A$ is cyclic. With three, the spherical signatures are $(2,2,s)$, $(2,3,3)$, $(2,3,4)$ and $(2,3,5)$ by the displayed equation. The abelian triangle group in the first case is a quotient of $C_2^2$; in the other cases its abelianization is cyclic (generated by eliminating the product relation). These are the only possibilities for $l>1$. The bound for an abelian relative fibre is therefore polynomial jointly in $k$ and $l$.
