# Reordering one return cycle in a cubic mother action

Use the [unrestricted three-bank construction](two-plane-charts-for-unrestricted-dihedral-returns.md) for $\Lambda=S_3*_{C_2}S_3$. Products act on the rightmost argument first. On $m$ sites let $P,L$ be involutions, allowing fixed sites, and put
$$
 T=LP,\quad R=PLP,\quad C=RLR=PT^3,\quad A=FL,\quad B=FP,\quad F'=AC=FT^4.
$$
Require $(F,P),(F,L),(A,C)$ to be transitive at cycle equality $c(X)+c(Y)+c(XY)=m+2$. Here $c$ counts cycles, so $c(F)=c(F')$. The question is which cyclic orders of **one** cycle of $F$ make the peripheral returns normally generate the stabilizer. A pass gives a cubic square on $3(m+1)$ letters.

There is a fourth equality at a pass. The dual pair $(z,K^{-2}zK)$ of the cited proof is transitive at equality on $U\cup W$. On $U$ its squares act by $P$ and $PL\sigma$ respectively, where $\sigma=RAR$. Its product acts by $L\sigma$ on $U$ and fixes $W$. Identifying $W_i$ with $U_i$ along the $z$ arrows gives connectivity of $(L\sigma,P)$, and subtracting the $m$ fixed sites gives its cycle equality. Since $L\sigma=T^2 F'T^{-2}$, the fourth pair is $(F',PT^4)$. Indeed $F'PT^4=B$.

## Splitting and taking three first returns

Mark $t\ge1$ sites $D$ on the chosen root cycle. Write $S$ for its cyclic order on $D$, extended by the identity off $D$. Set
$$
 \widehat F=S^{-1}F,\qquad
 p=(\widehat F P)|_D,\qquad q=(\widehat F L)|_D,\qquad
 r=(\widehat F T^4)|_D ,
$$
where the bar means first return. Each marked site now lies in a separate cycle of $\widehat F$. Holding the split table $(\widehat F,P,L,D)$ fixed, we vary the full cycle $S$ on the marks. The first returns of $B,A,F'$ are $Sp,Sq,V=Sr$.

For $(\widehat F,P)$ the components on the marks are exactly the cycles of $p$, and
$$
                          c(p)+c(Sp)=t+1.                       \tag{1}
$$
In fact every component meets $D$ by connectivity before the split. Write $b$ for their number. The permutation Euler inequality summed over them gives
$$
                   t+1+c(p)-c(Sp)\le 2b\le 2c(p).
$$
The reverse bound $c(p)+c(Sp)\le t+1$ follows from transposition length since $S$ is a full cycle. This proves both assertions. They apply also to $L,q$. Conversely, once these component identities and equalities on the split components hold, (1) and its analogue for $q$ give precisely the first two connected chart tests for a new $S$. Thus in $S$ coordinates each of $p,q$ has at most $4^t$ choices by the noncrossing partition count.

Let $\mathcal J$ consist of the $j$ orbits of $\langle p,q\rangle$, and $\mathcal H$ of the $h$ orbits of $\langle\widehat F,P,L\rangle$ restricted to $D$. Each $J\in\mathcal J$ lies in one part of $\mathcal H$ and $r$ preserves each such part. There is a graph on $\mathcal J$ with one edge per nonroot $F$-cycle. For any site $i$ write $a(i),b(i)$ for the parts of $\mathcal J$ containing the marks in its $(\widehat F,P)$ and $(\widehat F,L)$ components respectively. Give the cycle of $i$ endpoints $a(i),b(i)$. These are constant along the cycle. At every marked site $d$ the two endpoints are both $[d]\in\mathcal J$.

The graph components are exactly $\mathcal H$. Indeed, before identifying the two endpoints at each mark, the incidence graph of the two component systems has one edge per $\widehat F$-cycle and connected components given by $\langle\widehat F,P,L\rangle$. Contracting all the edges with marks makes the vertex set $\mathcal J$. In particular
$$
                         k=c(F)-1\ \ge\ j-h .
$$

## A quotient over arbitrary groups

Take a letter $x_J$ for each $J\in\mathcal J$, setting one per part of $\mathcal H$ to one. Write $x_d=x_{[d]}$. For every $V$-cycle $(d_0,\ldots,d_{\ell-1})$ impose the word
$$
        (x_{d_{\ell-1}}^{-1}x_{S^{-1}d_{\ell-1}})\cdots
        (x_{d_0}^{-1}x_{S^{-1}d_0})=1.                          \tag{2}
$$
This presents a **quotient of the filled stabilizer**. When $k=j-h$ it presents the filled stabilizer itself, so the three chart tests and triviality of (2) suffice for a pass.

To verify the assertion, use the cycle presentation of the three-bank construction. Include the redundant final $F'$ word, which follows from the other words by the connected equality for $(A,C)$. Substitute
$$
 a_i=x_{a(i)},\qquad b_i=x_{b(i)},\qquad u_i=a_i b_i^{-1}.
$$
These are valid $F$ variables with the root variable one. They generate the free group on the normalized $x$ letters by following paths in the graph just constructed. When $k=j-h$ the graph is a forest, and solving for the $x$ letters along its trees is an inverse free substitution.

Now $a_{Pi}=a_i$ and $b_{Li}=b_i$, hence $u_i^{-1}u_{Pi}=b_i b_{Ti}^{-1}$. The native half-word and increment become
$$
 H_i=u_i^{-1}u_{Pi}u_{Ti}^{-1}u_{Ri}=b_i b_{T^2 i}^{-1},
 \qquad E_i=H_{Ci}H_i^{-1}=b_{T^4 i} b_i^{-1}.
$$
Here $T^2 C=PT$ and $b_{Pi}=b_{Ti}$. Since $b$ is constant along $\widehat F$,
$$
                        E_i=b_{S^{-1} F'i}\,b_i^{-1}.
$$
In the reversed product around an $F'$-cycle, cyclically regroup the factors at each arrival site $d$. They read $b_d^{-1}b_{S^{-1}d}$ in that order. Off $D$ they cancel. This gives precisely (2), including trivial words for cycles missing the marks. This calculation also explains the normalization by a common right factor on each part of $\mathcal H$. Consecutive marks satisfy $S^{-1}Vd=rd$, in the same part as $d$, so those factors telescope around each word up to conjugacy.

## Which orders could carry a factorial gain?

The rows of (2) after abelianization are
$$
           \sum_{d\text{ in the cycle}}(e_{[rd]}-e_{[d]}).
$$
At a pass these rows span the integral lattice of differences within the parts of $\mathcal H$. Indeed the normalized columns present the trivial abelian group, and restoring the omitted coordinate in each part by zero sum is an integral isomorphism. In particular
$$
 \operatorname{Orb}(p,q,r)=\mathcal H,\qquad
 c(Sr)\ge j-h+1.                                                \tag{3}
$$
For the first conclusion, every individual difference lies within a joint orbit of $p,q,r$. For the second, the sum of the rows is zero.

Build the bipartite graph on $\mathcal J$ and the cycles of $r$, with an edge per mark. At a pass its cycle rank is
$$
                       e=t-j-c(r)+h.
$$
For the pair $(S,r)$ the Euler deficit satisfies
$$
                   0\le d=t+1-c(r)-c(Sr)\le e.                 \tag{4}
$$
In particular, if the split action is transitive ($h=1$), **for a fixed split table** the number of full cycles $S$ that pass is at most
$$
                      C^t \min\{j!,e!\}.                        \tag{5}
$$
To see this, start the $S$ coordinates at a fixed mark. The two noncrossing permutations $p,q$ cost exponentially many choices. Matching their joint orbits to the known table costs at most $j!$ times the product of their sizes. One image in each orbit determines all images by equivariance. This product is at most $2^t$. Alternatively, encode also $r$ in these coordinates. The [ordered graph bound](six-occurrences-in-the-index-six-cubic-subgroup.md#using-the-cyclic-orders-at-the-joint-vertices) for $(S,r)$ with a distinguished site costs $C_0^t d!$ choices, including the order of the marks supplied by $S$. Summing over $d\le e$ still costs at most $C_1^t e!$. By (3), one fixed mark determines the identification with the given triple $(p,q,r)$ on the table. This proves (5). The first estimate continues to hold for arbitrary $h$. In the second estimate with $h>1$ one can include an additional $h!2^t$ for component registrations.

For instance, if $p=q=1$, (3) forces one $r$-cycle per part of $\mathcal H$, so $e=0$. In this case (4) forces a noncrossing order even with arbitrarily many sites outside $D$. At the opposite extreme, if $p,q$ together are transitive, their own two noncrossing orders already give the exponential count. A superexponential sequence from a single transitive split table at each size would need both $j\log(2j)/m$ and $e\log(2e)/m$ unbounded along that sequence.

[Checks of the free words, the fourth chart and the split tables](verify_split_three_bank_cycle.py)
