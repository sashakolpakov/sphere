# The common square of the two four-cycle rotations

In the [four-cycle family](two-four-cycle-rotations-in-the-cubic-mother.md) of $\Lambda=S_3*_{C_2}S_3$, the number of passing data $(V,\tau)$ up to index relabelling is at most $C^n$ **whenever $V$ preserves the four sets of marks** $A,B,a,b$. The index permutation $\tau$ is unrestricted. In particular it can consist of many equal-length cycles. The proof works under a weaker balance condition.

Use the [dual permutations](the-dual-words-and-the-fixed-involution-of-the-four-cycle-action.md)
$$
 X=VU,\quad
 U=\prod_i (A_i\, B_i\, a_{i^-}\, b_{i^-}),\qquad
 K=\prod_i (A_i\, b_i\, a_{i^-}\, B_{i^+})
$$
where $i^\pm=\tau^{\pm1}i$. A pass requires $(X,U^{-1})$ and $(X,K)$ to be connected at cycle equality. We use only these two requirements. The following common involution is the key.
$$
                I=U^2=K^2=\prod_i(A_i\,a_{i^-})(B_i\,b_{i^-}).
$$
Call an $X$ cycle balanced if its $A$ and $a$ counts agree and its $B$ and $b$ counts agree. This holds for every cycle when $V$ preserves types, since $X$ then advances the four types in cyclic order.

## Counting by the common orbits

Let $h=\#\operatorname{Orb}(X,I)$. For fixed $h$ the inventory is at most $C^n h!$. Indeed each of the two plane pairs has an exponential count up to renaming by the [ordered tree bound](six-occurrences-in-the-index-six-cubic-subgroup.md#using-the-cyclic-orders-at-the-joint-vertices). Each pair carries the same subaction $(X,I)$. Matching components costs at most $h!$. The image of one mark determines the whole identification on its component, and the product of the component sizes is at most $2^{4n}$. Marking the types also costs only exponentially many choices. Once identified, $U K$ gives $\nu$ and hence $\tau$ on the $A$ marks, $U$ identifies $B_i$, and $K$ identifies $b_i$ from $A_i$. The $a$ names follow from $U^2$. Finally $V=XU^{-1}$.

## Balance forces connectivity

Suppose every $X$ cycle is balanced. We show $h=1$ by a calculation on the finite permutation tables.

For a connected plane pair $(X,K)$ a rational vector $e$ on marks has zero sums on all $X$ and $K$ cycles precisely when
$$
                    e_d=v_d-v_{Kd},\qquad v_{KX d}=v_d.              \tag{1}
$$
The right side sums to zero since $v_{Kd}=v_{X^{-1}d}$. Indeed $KX$ fixes the values of $v$, so applying it at $X^{-1}d$ gives that identity. The kernel on $v$ is one-dimensional by connectivity. The space of vectors with both zero sums has dimension $4n-c(X)-c(K)+1$ by the incidence matrix of the connected bipartite graph of cycles. This equals $c(XK)-1$, proving the claim.

Choose one component $H$ of $(X,I)$. Take $e$ supported on $H$, with $+1$ at the $A$ marks, $-1$ at the $a$ marks and zero elsewhere. Balance gives zero sums on $X$, and opposite marks in each $K$ cycle lie in the same component, giving zero sums on $K$. Take $v$ from (1).

For a $K$ cycle $(A_i,b_i,a_{i^-},B_{i^+})$ we have
$$
                 v_{B_{i^+}}-v_{b_i}=e_{A_i},
$$
since $e_{B_{i^+}}=0$. Take any other component $H'$ of $(X,I)$ and sum over those cycles whose $B,b$ pair is in $H'$. The left side vanishes. Indeed $e=0$ throughout $H'$, so $v$ is constant on each of its $X$ cycles by (1), and their $B,b$ counts agree. The right side counts how many $K$ cycles join the $A,a$ pair in $H$ to the $B,b$ pair in $H'$. There are none. Applying this to every ordered pair of different components shows that $K$ preserves each component. Connectivity of $(X,K)$ proves $h=1$ and the exponential bound.

The argument is local in the two components. There is no such directed connection from a component balanced in $A,a$ to a different component balanced in $B,b$. Thus any attempt to use the factorial term in this family needs components with imbalance.

## Joining two positions, even with a new index permutation

Suppose $X_0$ advances each mark by one type in the order $A,B,a,b$. Let $X$ be obtained by swapping two images of **different types** on a common $X_0$ cycle. If the two necessary plane tests hold for $X$, they hold for $X_0$. Indeed undoing the split joins two $X$ cycles and therefore preserves connectivity with either second generator. The products $X_0 K$ and $X_0 U^{-1}$ preserve types, so the swap joins two of their cycles. Thus undoing it exactly offsets the change of $c(X)$. In particular $X_0$ has balanced cycles and gives only exponentially many possibilities. The swap costs at most $(4n)^2$ choices. The same argument works successively whenever the two product counts and connectivity are restored at every step.

For example, start with the [alternating-path matching](normal-generation-for-the-alternating-path-rotation.md) and form the unjoined $X_0=V_0 U$ using its numerical cycle. Keep $X$ from its two-position join. Now replace the numerical cycle by an arbitrary permutation $\tau$ and use the **new** $V=XU^{-1}$, retaining $X$. The preceding bound applies uniformly over all the original matchings and replacements. The cycle condition of the original matching alone would control only the case with the original numerical cycle. In the larger family it is the common involution that bounds the simultaneous registrations.

[Verification of the common orbits and an unbalanced pass](verify_common_four_cycle_square.py)

## A test on individual arrows

On the $X$ cycles form two directed graphs using the opposite pairs. The first has arrows from the cycle of $A_i$ to that of $a_{i^-}$. The second has arrows from the cycle of $B_i$ to that of $b_{i^-}$. Write $r$ for the number of arrows, in both graphs together, that lie on no directed cycle of their own graph. Loops count as directed cycles.

In any $K$ cycle joining two different components of $(X,I)$, at least one opposite pair gives such an arrow. Indeed, if both arrows lie on directed cycles, take a directed cycle through the first arrow and give $e$ the values $+1,-1$ on the two ends of each of its arrows. This still has zero sums at every $X$ cycle and every $K$ cycle. For the opposite pair on each arrow of a directed cycle through the second arrow, sum $v_B-v_b=e_A$. The left side telescopes around this directed cycle since $v$ is constant at each of its vertices. The right side is nonnegative with at least one positive term. This is impossible. As the graph joining the $h$ components is connected and each opposite pair occurs in just one $K$ cycle, $h-1\le r$. In particular the bound is exponential for $r=O(n/\log(2n))$.
