# No component matching loss for full four-block returns

In the [full four-block register](packet-endpoints-for-arbitrary-four-block-transports.md) let $p$ and $Q=p^{-1}rp r^{-1}$ both be full on $d=2m+1$ sites. Permutations act on the right in path order. The phase $w$ is an involution and $r$ is arbitrary. On a binary pass, $w$ has one fixed site and its pairs are noncrossing in both orders. Put
$$
 r'=p^{-1}rp,\qquad s=pw,\qquad t=s^{-1}rs=wr'w,\qquad
 g_0=m+1-c(r),\quad q=d-c(r^2),\quad a=\#\operatorname{Orb}(s,r).
$$
Write $D=(s,r)$ and $L=(r,r',w)$, which also determines $t$. The logarithm of the number of ways to glue anonymous copies of $D,L$ at their common pair $(r,t)$ is $O(d)$ on a pass, including when $r$ has unbounded order. In fact
$$
                 \operatorname{Orb}(r,t)=\operatorname{Orb}(r,s)             \tag{1}
$$
as partitions of the sites. Two consequences for counting the passing simultaneous conjugacy classes, with an absolute $C$, are
$$
   C^d(2g_0)!\,(g_0+a-1)!,\qquad C^d d^{\,2q+4g_0}\le C^d d^{4q}.       \tag{2}
$$
Thus there is an exponential bound for $q=O(d/\log(d+1))$, as well as for $g_0+a=O(d/\log(d+1))$. The first term has a componentwise refinement below.

## An intersection of binary spaces

Use $(Pf)(i)=f(ip)$ and similarly for the other permutation operators. On every binary pass
$$
                        \operatorname{Fix}(R)\cap\operatorname{im}(I+S)=0.        \tag{3}
$$
Indeed $(I+P)y=(I+S)y$ for every $w$-invariant $y$. These vectors exhaust $\operatorname{im}(I+S)$: their dimension is $c(w)-1=m$, since $p$ is full, and $\operatorname{rank}(I+S)=m$ by noncrossing. Suppose such a difference is $r$-invariant. Assign zero to every $p,w$ arrow and $x_i=y_i+y_{ir}$ to the $r$ arrow from $i$. The $r'$ step from $ip$ carries $x_i=y_{ip}+y_{irp}$ by the difference equation. Thus $r,r',w$ all carry gradients of $y$, so all six return families $p,r,w,pw,wr,w^{-1}Q$ have value zero. These assignments inject, as functions of the common difference, into the binary character space of the filled stabilizer. Indeed a character which is zero has zero labels on every $r$ arrow because the full $p$ orbit is already labelled zero. Then $y$ is invariant under $r$ and $r'$ and therefore under full $Q$, giving zero difference. This proves (3).

Consequently the matrix $(|U\cap V|\bmod2)$, on $s$-cycles $U$ and $r$-cycles $V$, has full column rank: a dependence would be an $r$-invariant vector of zero sum on every $s$ cycle. If $f$ is invariant under both $r,t$, then $Sf$ is also $r$-invariant since $rs=st$. Apply (3) to $f+Sf$ to get $f=Sf$. This proves (1). With binary first Betti number $b$, under the same two noncrossing hypotheses, the dimension in (3) and the excess number of $(r,t)$-orbits over $(r,s)$-orbits are each at most $b$.

## Registering the components

The rotation $(r',r^{-1})$ is connected with one face $Q$. Its genus is $g_0$, so a [tree and cotree code](the-binary-incidence-rank-of-the-four-square-returns.md#a-count-by-rotation-genus) uses at most $C_1^d(2g_0)!$ choices. Specify the noncrossing near-perfect $w$ in the resulting $Q$ order at further exponential cost. This encodes $L$, and its labelled $(r,t)$ components can now be canonically listed.

By (1) each component in this list corresponds to exactly one component of $D$. Encode them in this prescribed order. The pair $(r,t)$ is computed on $D$ using $t=s^{-1}rs$; specifying the image of one site determines the identification throughout each common component. The product of the component sizes is at most exponential in $d$. The assembled data recover $p=sw$.

On a component $J$ with $e_J$ sites, $v_J$ $r$ cycles and $u_J$ $s$ cycles, the underlying bipartite rotation graph of $D$ has excess $b_J=e_J-u_J-v_J+1$. Encode a plane spanning tree, positions of the remaining ends, and a matching of its $2b_J$ loose ends, at cost $C_2^{e_J}b_J!$. The values $u_J$ can be transmitted at exponential cost. Alternatively, on the named component of $L$, specify the conjugator $s$ directly by pairing its $v_J$ $r$ cycles to equal-length $t$ cycles and specifying an initial image in each. This costs at most $C_2^{e_J}v_J!$. Hence the factor $(g_0+a-1)!$ in (2) can be replaced by
$$
                         \prod_J \min(b_J!,v_J!),\qquad
                         \sum_J b_J=g_0+a-1 .
$$

## Doubling with arbitrary cycle lengths

Use the [two-matching doubling](two-matchings-over-four-cyclic-blocks.md#the-two-registrations) with $(i,e)\widehat s=(is^e,e)$ and $(i,e)\widehat r=(ir,-e)$. The flip commutes with $\widehat r$ and inverts $\widehat s$, including when $r$ has order greater than two. It can be recorded by one image per connected doubled component at exponential total cost. A component of $D$ has at most two lifts; an odd $r$ cycle joins the two copies. If $u$ components contain only even $r$ cycles, the number $\widehat a$ of lifted components is at most $a+u$. By the full-column-rank matrix above, each $J$ has $v_J\le u_J$. If all its $r$ cycles are even, summing the rows on $J$ gives zero, so $v_J\le u_J-1$. Thus $u\le g_0$.

For any permutations write $g(x,y)$ for the sum of their rotation genera, given by $2g(x,y)=d+2\#\operatorname{Orb}(x,y)-c(x)-c(y)-c(xy)$. We need
$$
                         g(r^{-1},t)\le g_0 .
$$
For an ordered triple $(x,y,z)$ with $a_*$ joint orbits use twice-genus $2d+2a_*-c(x)-c(y)-c(z)-c(xyz)$. Deleting one factor cannot increase the genus: for a last factor add its transpositions successively along a shortest factorization. Each merge of previously distinct components decreases both the component and the face counts by one, and all other steps change the genus by zero or one upwards. Hurwitz exchange $(x,y)\mapsto(y,y^{-1}xy)$ preserves the product, the cycle sums and the orbits, so a factor may be moved to the end first. In particular cyclic resection preserves genus as its product changes only by conjugacy. The triple $(r',r^{-1},w)$ has genus $g_0$ since $Q$ is full and $w$ noncrossing there. Exchange its last two factors and cyclically resect to delete the resulting $w$ factor while keeping the other two in their displayed order. This gives the pair $(wr^{-1}w,r')$, conjugate to $(r^{-1},t)$. Replacing $r^{-1}$ by $r$ can change the product cycle count by at most $|r^2|=q$, since multiplication by any transposition changes it by one. Hence $g(r,t)\le g_0+q/2$.

Let $\omega$ be the number of odd $r$ cycles. Each even cycle lifts to two and each odd one to one, so $c(\widehat r)=2c(r)-\omega$ and $q=2g_0+\omega-1$. Also $(\widehat r\widehat s)^2$ acts by $rt$ on the positive copy. Thus $c(\widehat r\widehat s)=c(rt)$. The doubled genus satisfies, using (1),
$$
 \widehat g=\tfrac12(\omega-1)+\widehat a-a+g(r,t)
             \le\tfrac12(\omega-1)+g_0+g_0+q/2
             = q+g_0 .
$$
A rotation encoding of the doubled components therefore costs $C_3^d d^{2q+2g_0}$. Passing to flip pairs recovers $D$, and (1) gives the gluing just proved. Including the cost for $L$ proves (2).

## The exact positive presentation for $g_0=0$

Here $(r',r^{-1})$ is a one-face tree on its cycle vertices. The full filled group is the presentation with one generator per $r$ cycle and one positive cyclic word per $s$ cycle. At each successive site of such a word, write the generator of its $r$ cycle. This assertion requires $p,Q$ full and $w$ to be noncrossing and near-perfect on both. It does not require vanishing abelianization.

Indeed fill $p,w,pw$ to make all $p,w$ labels one. The $r'$ arrows at $ip$ carry the same label as the $r$ arrows at $i$. Both $r,r'$ orbit words vanish by the $r$ returns. Since the incidence graph of their cycle sets is a tree, these labels admit global site potentials $y_i$ with one pinned and the label at $i\to ir$ equal to $y_i^{-1}y_{ir}$. The $Q=r'r^{-1}$ steps then carry the same gradients. The $w^{-1}Q$ words impose precisely $y_{iw}=y_i$ by successively cutting off innermost chords in the $Q$ order. All $wr$ returns are automatic with these gradients.

Equality of the two readings of the $r$ step says $d_i=y_i y_{ip}^{-1}$ is constant on every $r$ cycle. Since $y_{ip}=y_{is}$, multiplying in $s$ order gives precisely the asserted word relations. Conversely any solution of the positive words determines the $y$ uniquely from the root. Integrate $d_i=y_i y_{is}^{-1}$ around each $s$ cycle, and use equality across the $w$ joins between these cycles. Those joins form a tree since $p=sw$ is full and $c(s)=m+1$ with $m$ pairs. These substitutions are mutually inverse in arbitrary groups. The resulting presentation is a free product over the components in (1) on a pass.

[Independent checker of both overlaps, doubled genera and the positive presentation](verify_component_gluing_for_four_block_transports.py).
