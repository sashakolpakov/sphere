# Repeated blocks in the four-cycle rotation

A single pair of connected plane charts in the [four-cycle action](two-four-cycle-rotations-in-the-cubic-mother.md) admits factorially many registrations that also satisfy the two remaining numerical requirements. For blocks of $m$ slots repeated $k$ times the actual group in this example is free of rank $(m-1)k$. Allowing arbitrary rotations of the slots of each half of the repeated block gives an exponential upper bound on registrations passing the group test. The registering permutation can have any cycle lengths.

## Two sets of opposite pairs

Write $n=mk$. An index is a pair $(j,s)$ consisting of a packet $j$ and a slot $0\le s<m$. Let $H$ be a full cycle on the packets, $C$ the forward cycle on the slots, and $\phi$ the full cycle that moves forward one slot and applies $H$ at the wrap. Let $\tau(j,s)=(\sigma j,s)$ for any permutation $\sigma$ of the packets. A permutation on the slots acts identically in every packet.

Use the four marks $A_i,B_i,C_i=a_{\tau^{-1}i},D_i=b_{\tau^{-1}i}$ in the [dual equations](the-dual-words-and-the-fixed-involution-of-the-four-cycle-action.md). Here $C_i$ is a mark and $C$ is the numerical slot cycle. The $\alpha$ darts are $A_i,C_i$ and the $\beta$ darts are $B_i,D_i$, in each case positive and negative respectively. The involution $I$ exchanges the signs at the same index. In these coordinates
$$
 U=\prod_i(A_i\,B_i\,C_i\,D_i),\qquad
 K=\prod_i(A_i\,D_{\tau i}\,C_i\,B_{\tau i}),\qquad
 J=\prod_i(A_i\,C_{\tau i})(B_i\,D_{\tau i}).
$$
Set $V=XU^{-1}$ and $W=UJ$. Choose three slot permutations $P,u,v$ and define
$$
                X_\alpha=I(\phi,P),\qquad X_\beta=(u,v)
$$
where each ordered pair acts separately on the positive and negative darts. The known plane chart $(X,U^{-1})$ and these permutations are fixed as $\sigma$ varies.

Identify both dart sets with the same $2n$ signed indices. The permutation $V$ exchanges the two sets and its square on $\alpha$ is $X_\alpha X_\beta I$. Transitivity of $(X,U^{-1})$ is equivalent to transitivity of $(X_\alpha,X_\beta,I)$ on the $2n$ signed indices, by transporting $\beta$ across $U$ and using $U^2=I$. In fact $(X_\alpha,I)$ alone is transitive because $\phi$ is full. Thus the first chart is plane exactly when
$$
       c(X_\alpha)+c(X_\beta)+n+c(X_\alpha X_\beta I)=4n+2.
$$
Write $M=I X_\alpha=(\phi,P)$. The permutation Euler inequality gives $c(X_\alpha)+n+c(M)\le 2n+2$ and transposition length gives $c(MX_\beta)\le c(M)+|X_\beta|$. Equality in the chart is equivalent to equality in both bounds. The first says $P$ is an inverse noncrossing prefix of $C$ on the slots since $c(X_\alpha)=c(\phi P)$, and the $k$ packet intervals occur successively in $\phi$. The second says $u$ is an inverse noncrossing prefix of $C$, and $v$ of $P$. We assume these conditions from here on. In particular, writing $s=c(P)$ on the slots,
$$
                     c(X_\alpha)=(m-s)k+1 .
$$
The second chart $(X,K)$ is isomorphic to $(X,U^{-1})$ by applying $\tau$ to both $\beta$ signs and fixing the $\alpha$ darts. This conjugation fixes $X$.

## The cycle equality for arbitrary registrations

On $\alpha$, $X_\alpha J$ is conjugate to $MJI$. The permutation $JI$ moves the packet by $\sigma^{-1}$ on the positive signs and by $\sigma$ on the negative signs. Its positive return through $\phi$ has $c(H\sigma^{-m})$ cycles. On a negative $P$ cycle of length $a$ the first return is $\sigma^a$. On $\beta$, $X_\beta J$ exchanges signs and its square reads $uv$ on the positive slots, with no packet shift. Hence the necessary equality $c(XJ)=c(X)$ reads
$$
 k\bigl(c(u)+c(v)+m-2s-c(uv)\bigr)
     =c(H\sigma^{-m})-1-\sum_{a}|\sigma^a|,                       \tag{1}
$$
with multiplicity in the list of $P$ cycle lengths $a$. The left side is at least $2k(c(v)-s)\ge0$, since $c(uv)\le c(u)+m-c(v)$ and $v$ preserves every $P$ cycle. The right side is at most $|\sigma^m|-\sum_a|\sigma^a|\le0$, since $H$ is full and $\sum_a a=m$.

Consequently $v=P^{-1}$ since it is an inverse prefix with just one cycle in each $P$ orbit. Equality also gives
$$
 P\le u\le C^{-1},\qquad \sigma^m\le H,\qquad
                     |\sigma^m|=\sum_a|\sigma^a|.                  \tag{2}
$$
The order here is the absolute transposition-length order. For the first assertion use $c(uP^{-1})=c(u)+|P|$. On each $\ell$-cycle of $\sigma$, equality of lengths in (2) gives an additional restriction. At most one $P$ length $a$ can fail to be divisible by $\ell$. Two nonidentity powers on this cycle would have total length at least $\ell$, whereas the length of a single power is at most $\ell-1$.

## The exact free group for one factorial family

Take $P=u=C^{-1}$ and $v=C$. Now (1) is exactly $\sigma^m\le H$. All permutations satisfying $\sigma^m=1$ qualify. For example with $m=2$ the fixed-point-free matchings for even $k$ already give $(k-1)!!$ choices. On fixed marked coordinates $J$ recovers $\sigma$. An isomorphism between inputs respects the connected chart $(X,U^{-1})$ and its choice of one marked image determines it. Forgetting the coordinates costs at most $4n$.

The original pair $(V,W)$ is connected as well. Its orbits are the joint orbits of $V$ and $XJ$. On $\alpha$ the square $V^2$ fixes the positive darts and acts on negative darts by $\phi C^{-1}$. This applies $H$ to all negative darts at slot zero. The negative action of $X_\alpha J$ advances one slot at a time, and therefore all negative $\alpha$ darts communicate. Conjugating $X_\beta J$ across $V$ exchanges the two $\alpha$ signs. Finally $V$ joins the two dart sets. Since $VW=XJ$ and $c(XJ)=c(X)$, the first chart Euler sum gives plane equality here. Likewise $V\nu=XK$ and the two isomorphic charts give $c(V\nu)=c(V)$. These are all the numerical tests of the original action.

For the group, use the normalized letters $t_i,y_i$ of [the common equations (4)](the-dual-words-and-the-fixed-involution-of-the-four-cycle-action.md#a-shorter-local-system). Their values on $A_i,B_i,C_i$ are $t_i$ and the value on $D_{\tau i}$ is $y_i$. For general $P,u,v$ substitution gives
$$
\begin{aligned}
 y_i &=t_{Pi}\,t_i^{-1}\,t_{\tau Pi},\\
 1 &=t_i^{-1}t_{Pv i}t_{v i}^{-1}t_{\tau Pv i}
               t_{\tau Pi}^{-1}t_{\tau u i}t_{\tau i}^{-1}t_{\phi i}.       \tag{3}
\end{aligned}
$$
Indeed $X C_i=A_{Pi}$, $X D_{\tau i}=D_{v\tau i}$, $X B_{\tau i}=B_{u\tau i}$ and $X A_i=C_{\phi i}$. All slot permutations commute with $\tau$. The second word has already eliminated $y$ using the first. One $t$ is normalized and one redundant second word can be retained. These formulas are also the repeated-block case of the [mixed permutation equations](mixed-permutations-in-the-four-cycle-action.md).

For $P=u=C^{-1},v=C$, all the second words freely reduce to $t_{Ci}^{-1}t_{\phi i}$. They identify the slot-zero letters along $H$ and impose no relation on any other slot. The normalized group is $F_{(m-1)k}$. This calculation uses the native noncommutative presentation.

## What the remaining rotations can eliminate

In any numerical pass (2) gives $v=P^{-1}$. A free quotient of (3) can be obtained by imposing
$$
 t_{Ci}=t_{P^{-1}i},\qquad t_{ui}=t_{Pi},\qquad t_{(j,0)}=1
                      \quad\text{for every packet }j .             \tag{4}
$$
Indeed $t_{\tau u i}=t_{\tau P i}$ by the second identification in the packet $\sigma j$. The second word in (3) then reduces to $t_{P^{-1}i}^{-1}t_{\phi i}$. At a wrap both $t_{\phi i}$ and $t_{Ci}$ are pinned. All $y$ values follow from the first word.

In a packet the two identifications together have at most
$$
       |CP|+|uP^{-1}|=(s-1)+(s-c(u))
$$
independent edges. The equality uses both prefix conditions. After pinning slot zero there is still a free generator in each packet if $2s-c(u)<m$.

Otherwise $P$ has at least $2s-m\ge c(u)\ge1$ singleton cycles. If it has two, (2) forces $\sigma=1$. If it has exactly one, $2s-m=c(u)=1$ and every other $P$ cycle has length two. For $m>1$ the divisibility condition in (2) then forces $\sigma^2=1$. Since $m=2s-1$ is odd, $\sigma=\sigma^m\le H$. The same prefix conclusion holds directly at $m=1$. Thus at most $4^k$ registrations remain for fixed slot data. The three nested choices of slot permutations together cost at most $4^{3m}$, and a rooted full packet cycle has no additional registration cost. This bounds the entire repeated-block family exponentially in $n=mk$. The argument uses a single wrap in $\phi$ and the same packet permutation on every slot.

## Arbitrary packet transports along the positive rotation

The exponential bound still holds if $\phi(j,i)=(T_i j,Ci)$ with arbitrary permutations $T_i$ of the packets, provided $\phi$ is full. It even holds for $\tau(j,i)=(\sigma_i j,i)$, with independent packet permutations subject to commuting with the two $\beta$ rotations $u,v$. Here $\sigma_i$ is constant along their local orbits. The negative rotation $P$ and the two $\beta$ rotations are still repeated identically in the $k$ packets. Both the transports $T_i$ and the registering permutations may vary in the count.

First the same chart argument on the $2mk$ signed indices shows that the repeated $u,v$ are inverse prefixes of $\phi,P$, respectively, and that the repeated $P$ is an inverse prefix of $\phi$. These conclusions descend to the slots. For instance $c(\phi u)=1+k(m-c(u))$ and every cycle projects to a cycle of $Cu$, giving $1+k(m-c(u))\le k c(Cu)$. Thus $c(Cu)\ge m-c(u)+1$, with the reverse inequality coming from transposition length on the slots. In particular the $u$-blocks are noncrossing in the numerical slot order. The same reasoning applies to $P$ on the slots.

Write $H_\tau$ for the positive first return of $MJI$ to slot zero. In slot traversal order its factors are $T_i\sigma_i^{-1}$, with later steps acting on the left. Let $\delta$ be the sum of transposition lengths of the negative first returns of $MJI$, one packet permutation per $P$ cycle. No commutation of $\tau$ with $P$ is assumed here. The positive and negative contributions to $c(X_\alpha J)$ are $c(H_\tau)$ and $ks-\delta$. Commutation on $\beta$ gives the same $k c(uv)$ as before. Therefore (1) becomes
$$
 k\bigl(c(u)+c(v)+m-2s-c(uv)\bigr)=c(H_\tau)-1-\delta .
$$
The left side is a nonnegative multiple of $k$ and the right side is less than $k$. Both vanish. The equality analysis on the left gives $v=P^{-1}$ and $P\le u$. In particular $\tau$ now commutes with $P$. Write $\sigma_B$ for its value on a $u$-block $B$. Then
$$
            c(H_\tau)=1+\delta,\qquad
            \delta=\sum_B\sum_{a\text{ in }P|_B}|\sigma_B^a|.       \tag{5}
$$

### A native condition on each block

Equation (3) remains valid with the new $\phi,\tau$, since $P,u,v$ commute with $\tau$ after (5). Impose instead the two sets of identifications
$$
                    t_{\phi i}=t_{P^{-1}i},\qquad t_{ui}=t_{Pi} .
$$
The second word in (3) is then one, and the first defines all $y$ letters. The resulting normalized free quotient has one generator fewer than the number of joint orbits of $\phi P,uP^{-1}$ on the $mk$ sites. A pass therefore forces transitivity of these two permutations.

Lengths on the $mk$ sites satisfy
$$
        |\phi P|=|\phi u|+|u^{-1}P|,\qquad
        |\phi u|=k c(u)-1 ,
$$
where $c(u)$ on the right counts slot cycles. In a length-additive product the product cycles are the joint orbits of the two factors. Indeed consecutive transpositions in a shortest decomposition each merge two previous cycles. We may consequently replace $\phi P$ by the two permutations $\phi u$ and $u^{-1}P$ in the transitivity test. The pair $u^{-1}P,uP^{-1}$ acts inside individual copies of individual $u$-blocks. It initially has at least $k c(u)$ components. The remaining permutation $\phi u$ can merge at most $k c(u)-1$ pairs of components. Thus $u^{-1}P,uP^{-1}$ must already act transitively *inside each block* $B$. Both have length $p_B-1$ there, where $p_B$ is the number of $P$ cycles in $B$, by $P\le u$. It follows that $|B|\le2p_B-1$. In particular **each $B$ contains a singleton cycle of $P$**.

### Normalizing the packet names

Consider a graph on the $u$-blocks, with one directed edge $i:[i]\longrightarrow[Ci]$ carrying $T_i$, where $[i]$ denotes the block containing $i$. It is connected since $C$ is full. Each cycle of $Cu$ traverses a closed list of edges, using edge $u i$ at slot $i$. These lists partition the edges. Delete one edge from each list. The remaining portion of the same list still connects its endpoints, and the total number of remaining edges is $m-c(Cu)=c(u)-1$. They therefore form a tree.

Rename packets separately at each $u$-block so that the transports on this tree become the identity. An edge transport changes to
$$
                      T'_i=g_{[Ci]} T_i g_{[i]}^{-1}.
$$
The transport on each deleted edge is conjugate to the original first return of $\phi u$ around its $Cu$ cycle. Hence
$$
                 \sum_i |T'_i|=k c(Cu)-c(\phi u)=k-1.              \tag{6}
$$
The product of the $T'_i$ in traversal order is a full cycle because $\phi$ is full. The permutations $u,P,v$ are unchanged as repeated slot rotations since all their arrows stay within $u$-blocks. Put $q_B=g_B\sigma_B^{-1}g_B^{-1}$. The normalized positive return $H'_\tau$, conjugate to $H_\tau$, is the product of $T'_i q_{[i]}$ in descending slot order.

### An invertible plane factorization on the packets

Move the factors $T'_i$ to the front without changing their relative order. The new factor $\widetilde T_i$ is $T'_i$ conjugated by the ordered product of those $q$ letters preceding it in the original word. The product left behind is the descending slot list of the $q_{[i]}$.

The intervals spanned by the successive occurrences of different blocks in this list are nested or disjoint by noncrossing. Each immediate child interval lies in a single gap of its parent block. Within an interval for $B$, move the $|B|$ copies of $q_B$ to the front. A whole child interval gets conjugated by $q_B^{-e}$, where $e$ is the number of parent letters strictly to its right. Recursing writes the remaining product in preorder as powers $\widetilde q_B^{|B|}$. Here $\widetilde q_B$ is $q_B$ conjugated by a known word in its ancestors. In particular the procedure can be inverted outside-in from the individual $\widetilde q_B$.

In each such power retain a separate factor $\widetilde q_B^a$ for each $P$ cycle of length $a$ inside $B$, in a fixed slot-determined order. Their product is still $\widetilde q_B^{|B|}$. The proved singleton condition reads off $\widetilde q_B$ itself from one of the factors. Undo the conjugations in preorder to recover all $q_B$. These in turn undo the first conjugations and recover all $T'_i$. The decoded permutations specify the entire table in the normalized coordinates.

The tuple of factors $\widetilde T_i,\widetilde q_B^a$ is transitive since the group they generate contains all the recovered $T'_i$, whose product is full. By (5) and (6) its total length plus the length of its product $H'_\tau$ is
$$
                     (k-1)+\delta+|H'_\tau|=2k-2 .
$$
Such tuples have exponential inventory in the number of incidences. Explicitly, for an ordered tuple $g_1,\ldots,g_L$ on $k$ sheets put one white vertex per sheet and one coloured vertex per cycle of each $g_i$, joining each sheet to its cycle for every $i$. Rotate the white stars in fixed colour order and the coloured stars by their permutations, choosing the white order so that face returns read the tuple product. This connected bipartite rotation system has $kL$ edges and Euler characteristic $2$ by the displayed length identity. A rooted plane map has at most exponentially many descriptions in its edge count. Mark its white vertices and a first colour in each white star to recover all colours at cost at most $2^{O(kL)}L^k$. Here $L=m+c(P)\le2m$. The slot data have exponential cost in $m$ by their prefix conditions. This proves the claimed $\exp(O(mk))$ inventory, including variable windings and independent registrations commuting with the two $\beta$ rotations.

[Replay of the native words, component tests and factorization](verify_repeated_four_cycle_blocks.py)
