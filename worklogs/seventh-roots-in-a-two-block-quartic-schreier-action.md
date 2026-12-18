# Seventh roots in a two-block quartic Schreier action

There are at least $b!$ solutions on $28b+2$ sites of the [three-residue permutation equation](three-residue-lifts-of-the-quartic-permutation-equation.md) with the same two noncrossing coefficients, both required full cycles and the prescribed exposed pair. Every one has nonzero native homology modulo seven. Even varying the second coefficient, all passing inputs in this two-block action with $d=|U^{14}|$ have inventory $C^h h^{O(d)}$ on $2h$ sites. Here $U$ is the unknown permutation on the first block and the bars count transposition length.

## The exact induced relations

Number the sites $2i,2i+1$ for $0\le i<h$, and let $\kappa=(0\,1\,\ldots\,h-1)$. The full numerical cycle $S$ sends even to odd by the identity and odd to even by $\kappa$. Take $A$ to swap each adjacent pair. Take the other coefficient to be $B$ on the even sites and the identity on the odd ones. Its noncrossing condition is $D=\kappa B\le\kappa$ in transposition order, since the additional odd sites only insert adjacent pairs in the doubled matching. Let $X$ preserve both blocks with restrictions $U,Y$. Products of permutations act from right to left.

The even starting rows of $S=X^{-3}B_{\rm fine}X^2 A X^{-3}$ give $Y^{-1}U^{-3}=1$. They all end on odd sites, so the same holds with arbitrary, noncommuting sheet updates. Eliminate $Y=U^{-3}$. The odd starting rows now give
$$
       \kappa=(U^{-3})^\circ B U^{11},\qquad
       V=\kappa U^3,\quad W=U^{-3},\quad
       D=V^2 U^{-14},\quad Q=\kappa U^{-4}=VU^{-7}.
$$
Here the circle suppresses the three final updates on the trajectory ending at zero. The second return $SX^2$ is full exactly when $Q$ is full, by taking its return to the even bank.

For the exact stabilizer put independent letters on the $h$ forward $U$-arrows. Write $F_j(i)$ for the right-multiplication word on the $j$-step forward walk from $i$, and write $v_i=F_3(i)$. The native presentation has one relation for each $i$.
$$
       F_{14}(i)=
       \begin{cases}
       v_i v_{Vi},&Vi\ne 0,\\
       v_i,&Vi=0.
       \end{cases}                                                     \tag{1}
$$
Indeed the odd row starting at coordinate $j$ says $F_{11}(j)=F_3(\kappa j)$, with right side empty if $\kappa j=0$. Substitute $j=U^3i$ and multiply on the left by $v_i$. This derivation keeps the full noncommutative relator, including the exceptional row.

## A genus bound from the length of the fourteenth power

Write $c(P)$ for the number of cycles, $e(P)$ for the number of even cycles, and $c_7(P)$ for the number whose lengths are divisible by seven. With $d=|U^{14}|$, the rank over $\mathbb F_7$ of the linear map $z\mapsto(F_{14}(i))_i$ on abelianized arrow labels is $d+c_7(U)$. On an $n$-cycle it is multiplication by $1+x+\cdots+x^{13}=(x-1)^6(x+1)^7$ modulo $x^n-1$. If $7\nmid n$ the degree of the common factor is $\gcd(n,14)$. Otherwise it is $\gcd(n,14)-1$. Sum the ranks, using $d=\sum(n-\gcd(n,14))$.

Before the exceptional omission, the map $v\mapsto(v_i+v_{Vi})_i$ has rank $h-e(V)$, as one alternating assignment survives on each even cycle. The omission can raise its rank by at most one. Subadditivity of rank applied to the difference in (1) gives a necessary condition for zero native homology modulo seven:
$$
                         e(V)\le d+c_7(U)+1.                            \tag{2}
$$

Let $P=V^{-1}W$. The pair $(V,P)$ acts transitively since $V^2P=\kappa$ is full. It specifies a connected bipartite rotation map with $h$ edges, vertex cycles $V,P$ and face cycles $W=VP$. Define $g$ by $c(V)+c(P)+c(W)=h+2-2g$. The noncrossing condition gives $c(D)+c(D^{-1}\kappa)=h+1$. Changing $D$ to $V^2$ has distance $d$, hence changes each of these two cycle counts by at most $d$. The changed second permutation is $P$. Since $c(V^2)=c(V)+e(V)$, this gives
$$
        2g\le 1+e(V)-c(W)+2d,\qquad
        2g+c(W)-c_7(U)\le 2+3d.                                        \tag{3}
$$
Every $U$-cycle supplies at least one $W$-cycle, so $g\le 1+3d/2$. When $d=0$, if $u_j$ counts length-$j$ cycles of $U$, (3) gives $u_1+u_2+2g\le2$.

Encode the rooted rotation map in $C^h h^{O(g)}$ possibilities. A tree in the map and a disjoint dual tree reduce its one-face core to a plane tree and $2g$ additional edge pairs. Record their attachment slots, then restore the deleted dual-tree edges by a noncrossing chord diagram. The root supplies the numerical origin in the recovered full cycle $V^2P$. Record also $Z=U^{14}$ as $d$ transpositions, costing at most $h^{2d}$. Then $U=W^9Z^2$, and $B=\kappa^{-1}V^2Z^{-1}$. This proves the count, including the exponential bound whenever $d=O(h/\log(2h))$. [Tree and cotree count](paired-contours-in-the-three-layer-braid.md)

## A factorial family with both clocks full

Fix $B=\kappa^{-1}$. Then $D=1$ and $V^2=U^{14}$. The doubled matching of the fine coefficient has the outside edge from 0 to $4h-3$. All the other edges ending on doubled odd ports of even sites are enclosed by that edge. Thus the exposed condition is $U^3(0)=h-1$, or $V(0)=0$. The permutation $U^{14}=V^2$ commutes with $U,V$ and hence with the full clock $\kappa$. Its fixed site 0 forces it to be the identity. In particular $T=U^7,V$ are involutions with $VT=Q$ full.

For an explicit stock take $t=7b$, $h=2t+1$. Start in $Q$-coordinates
$$
             (*,r_0,\ldots,r_{t-1},l_{t-1},\ldots,l_0).
$$
Let $T$ exchange $r_i,l_i$ and fix $*$. Then $V=QT$ is an involution whose sole fixed site will be our numerical origin. On the $t$ indices choose a permutation $E$ as follows. At index $7j+a$ advance the residue $a$ by two modulo seven. The $j$-transport is any chosen permutation $H\in S_b$ at residue 0, its inverse at residue 1 and the identity at the other five residues. Therefore $E^7=1$. If $L$ is the full $t$-cycle in increasing order, both $LE$ and $L^{-1}E$ are full. They advance residue by three and one respectively. Each first return contains $H,H^{-1}$ and a single full $b$-cycle from the wrap in $L^{\pm1}$, so is conjugate to that full cycle or its inverse.

Use the same $E$ on the two banks $r,l$ and fix $*$, writing this extension as $E_0$. Set $W=TE_0, U=W^9$. Then $W^{14}=1, U^{-3}=W, U^7=T$. The numerical $\kappa=VW=QE_0$ is full. Indeed $Q$ is formed by splicing the fixed point $*$, the increasing $r$-cycle and the decreasing $l$-cycle at one output each. After composition with $E_0$ those three pieces are still full cycles by the preceding two tests, and the same three-output splice joins them. Label in $\kappa$-order starting at the $V$-fixed site. Both clocks, the entire quartic equation and the special exposed pair now hold. A relabelling of these data preserves $Q,T,V$ and the $V$-fixed site, hence fixes all sites pointwise, as $Q$ is full. Thus all $b!$ choices give different numerical inputs for the same coefficients.

In fact no action with $B=\kappa^{-1}$ passes (1). Since $Q$ is a full cycle and $VQV=Q^{-1}$, the permutation $V$ is a reflection fixing the origin, with one fixed site in odd degree and two in even degree. The complementary reflection $T=VQ$ has one fixed site in odd degree and none in even degree. In particular $U$ has no length-seven cycle, since that would give seven fixed sites of $T=U^7$. Write $k$ for the number of its length-fourteen cycles and $t=\lfloor h/2\rfloor$. Then $7k\le t$. Over $\mathbb F_7$ set the $k$ individual orbit sums at these cycles to zero. This kills every $F_{14}(i)$, the ones on one- and two-cycles already being zero. The remaining equations (1) yield at most one constraint per $V$-orbit, as the exceptional row is at a fixed site. The resulting space of characters has dimension at least
$$
                        h-k-c(V)=
           \begin{cases} t-k,&h\text{ odd},\\t-1-k,&h\text{ even}.\end{cases}
$$
It is positive for every $h\ge3$. In the factorial stock it is at least $6b$. At $h=1$ the single native row is the eleventh power of its letter. At $h=2$ necessarily $V=1$ and $U$ is the transposition. With the two arrow letters $a,b$, the rows in additive form are $5a+6b$ and $5a+3b$, of determinant $-15$. These small cases also have a nontrivial abelian quotient.

The verifier compares (1) to the original ordered words and checks the two full returns, exposure and distinct readings directly in the explicit construction. [Verification script](verify_two_block_quartic_returns.py)
