# Factorially many modular registrations of a numerical wheel

In the [compressed square model](restricting-square-registrations-to-the-moving-white-sheets.md), the two noncrossing conditions leave factorially many orders even on one fixed depth-two tree. Their square groups have large abelian quotients. This gives explicit relations that any repair of this stock must remove.

## The fixed black Schreier chart

Take $H=\{O,A_i,B_i:i\in\mathbb Z/k\}$, with $O$ present just once. Put $C(i)=i+1$, $t=C^{-1}$ and $\theta=\prod_i(A_i\ B_i)$. On the $2|H|$ sheets $j,j'$ take $X=\prod_{j\in H}(j\ j')$. Let $U$ have cycles
$$
 (O',A'_0,\ldots,A'_{k-1},O),\qquad(B'_{Ci},A_i,B_i)\quad(i\in\mathbb Z/k)
$$
and take $R=UX^{-1}$. This realizes the depth-two parent map $l(O)=l(A_i)=O$ and $l(B_i)=A_{ti}$. The ordered list at $O$ is $(O,A_0,\ldots,A_{k-1})$. The black chart is connected via its spokes and planar by cycle counts. In fact $UX$ has a singleton $O'$, one cycle on all $B'_i$, triangles $(A'_i,B_i,A_{i-1})$ for $1\leq i<k$, and the last cycle $(A'_0,B_0,A_{k-1},O)$. Thus $c(X)+c(U)+c(UX)=4k+4$ on $4k+2$ sheets.

Read a full permutation $P$ of $\mathbb Z/k$ as $\sigma_0=0,\sigma_1,\ldots,\sigma_{k-1}=k-1$, so $P(t0)=0$. On the path ends take
$$
   \pi=(O,A_{\sigma_0},\ldots,A_{\sigma_{k-1}},
               B_{\sigma_{k-1}},\ldots,B_{\sigma_0}).
$$
The transpositions of $\theta$ are nested in this order. The white map is determined by $S$ closing each path end $j$ to the start of path $\pi j$ and $Y=XS^{-1}R$. The cyclic $S$-order of the $XH$ sheets, named by their preimages, is
$$
         \kappa=(O,A_0,\ldots,A_{k-1},
                    B_{t^{-1}\sigma_0},\ldots,B_{t^{-1}\sigma_{k-1}}).
$$
The condition for white planarity is $q=\theta^{-1}\pi\leq\kappa$. This $q$ pairs $B_0$ with $O$, and every $B_i$ for $i\ne0$ with $A_{P^{-1}i}$, leaving $A_{k-1}$ fixed. Across the two consecutive banks the pairs are noncrossing exactly when their endpoint orders are reversed. On replacing $O$ by the unused anchor label $k-1$, the order induced from the $B$ bank is $P^{-1}t^{-1}PtP$. Its last site is $k-1$ because $t^{-1}\sigma_{k-1}=0$. Therefore reversal is equivalent to $P^{-1}t^{-1}PtP=C^{-1}=t$, or
$$
                              PtP=tPt.                                  \tag{1}
$$

## A factorial subset with a marked fixed return

For each $g\geq1$ we construct at $k=12g-2$ at least $g!/2^{O(g)}$ distinct $P$ satisfying both (1) and the cut condition. Start with the circular permutation $V$ reading the triples $\alpha_i,\beta_i,\gamma_i$ for $i=1,\ldots,g$ and then $\delta_1,\ldots,\delta_g$. Given an arbitrary order $\nu\in S_g$, define an involution $a_0$ pairing $\alpha_i$ to $\gamma_i$ and $\beta_{\nu(j)}$ to $\delta_j$. The product $a_0 V^{-1}$ reads the single cycle
$$
    \alpha_g,\ldots,\alpha_1,
    \beta_{\nu(g)},\gamma_{\nu(g)},\delta_g,\ldots,
    \beta_{\nu(1)},\gamma_{\nu(1)},\delta_1 .
$$

Expand the one $V$-cycle into a fixed trivalent rotation tree with $4g+1$ arms in the given circular order, choosing its orientation to recover $V$ on contraction. Pair its first $4g$ arms by $a_0$ and attach the remaining arm to a univalent vertex. There are $4g-1$ trivalent vertices and one univalent vertex. On the $k$ darts, the edge exchange $a$ is a fixed-point-free involution and the rotation $b$ consists of $4g-1$ triples and one singleton. The product $ab^{-1}$ is still full. Contracting an internal tree edge merges its two separate rotations in contour order; tracing $ab^{-1}$ before contraction gives the same walk after erasing the two contracted darts. Deleting the univalent leaf also erases a single excursion from the face walk. This recovers the one cycle calculated above. Recording the subset of internal tree edges and a first arm suffices to recover the original named chord matching up to reversal of the order, costing at most $2^{O(g)}$.

Use the $b$-fixed site as $0$ and label along the full $ab^{-1}$ so that $t=ab^{-1}=C^{-1}$. Put $P=bt^{-1}=b^{-1}a$. It is full since $P=ata$. We have $Pt=b$, $tPt=tb=a$, and $PtP=bP=bb^{-1}a=a$. Hence (1) holds. The cut $P(t0)=0$ follows from $b(0)=0$. Conversely $P,t$ recover $a=tPt$ and $b=Pt$. Hence the stated multiplicity survives after passing to the wheel orders. The common black chart is connected, so forgetting its root costs at most $4k+2$.

## The remaining native anchor equations

Set $g_O=1$ and write $d_j=g_{l(j)}^{-1}g_j$. The square row with output $j$ is $g_{l(\theta^{-1}j)}^{-1}g_j=d_{\pi^{-1}j}$. On anchors set $x_i=g_{A_i}$. The anchor rows become
$$
       x_0=x_{t0},\qquad x_i=x_{ti}x_{P^{-1}i}\quad (i\ne0).           \tag{2}
$$
On the reverse $B$-bank the row at $B_i$ gives $d_{B_i}=x_{ti}^{-1}d_{\pi^{-1}B_i}$. In descending order these precisely undo the multiplications in (2), determining every leaf generator and ending with $d_{B_0}=1$ as required at $O$. Thus (2) is the whole residual group.

On the modular stock $t=ab^{-1}$ and $P^{-1}=ab$. Abelianize over $\mathbb Q$ and further impose $x_{ai}=-x_i$, leaving $k/2$ variables. On each triple of $b$ the three rows of (2) reduce to the single equation $x_i+x_{bi}+x_{b^{-1}i}=0$. The singleton root gives $2x_0=0$. This quotient has dimension at least $k/2-(4g-1)-1=2g-1$. These particular wheel registrations therefore cannot transfer directly to spheres. The rank obstruction is calculated for the actual square words of these factorially many planar registrations. Even requiring the same white map type leaves factorial multiplicity by pigeonholing over the exponentially many plane maps on $4k+2$ sheets.

## What consecutive-packet repairs retain

Cut the $P$-order into consecutive packets, emitting the anchors of each packet and then its leaves in reverse before starting the next. Allow an arbitrary cut of the numerical circle to form the fixed anchor list. Write $J=(s_1,\ldots,s_m)$ for the packet starts in $P$-order and $T=P^{-1}J$ for their list of cyclic predecessors. The $s_j$ rows now read $x_{s_j}=x_{t s_j}$. Each other row retains the second factor $x_{P^{-1}i}$ of (2). Indeed, the reverse leaf bank undoes its packet's multiplications and resets the incoming difference to $1$.

**Proposition.** For fixed numerical $t$, at most $C^k$ modular cycles $P=ata$ as above can yield a planar white pair with finite square-group abelianization by any such packetization.

The product $q=\theta^{-1}\pi$ now has the cycle $(O,B_{s_1},\ldots,B_{s_m})$. Each nonfirst $B_i$ pairs with $A_{P^{-1}i}$, and the packet ends give fixed anchors. In the $\kappa$-order all anchors follow $O$ in one interval, then all leaves follow in $t^{-1}P$ reading order. For $q$ to be noncrossing, the selected $B_{s_j}$ must occupy a consecutive suffix of that leaf list in the displayed order. A paired leaf in a gap between selected leaves, or after the last one before $O$, could not join its anchor without crossing the selected cycle. The same conclusion for a single selected leaf follows from its chord to $O$. The braid identity says that conjugating the whole leaf cycle $t^{-1}Pt$ by $P^{-1}$ gives $t$. Thus $T$ is a consecutive interval of the numerical $t$-cycle in its $t$-order. It is also in cyclic $P$-order since the starts were read in $P$-order.

Use an antisymmetric edge value $x_{ai}=-x_i$ in the graph of $b$-vertices and require conservation around each vertex. Additionally set $x_e=0$ for every $e\in T$. Every such rational flow satisfies the abelian square equations. Vertex conservation supplies the uncut rows, and vanishing of the deleted predecessor gives each replaced row. Finiteness thus forces the graph remaining after deleting all undirected $a$-edges incident to $T$ to be a forest.

Encode the interval $T$, the subset $a(T)$ of the numerical circle, and a cyclic alignment. Since $P=ata$, the map $a$ carries the cyclic $P$-order of $T$ into the cyclic $t$-order of $a(T)$. This recovers the deleted edge matching $a_D$, extended by fixed points off these edges, using $O(k)$ bits. Write $a'=a_D a$. The incidence graph of the pair $(a',b^{-1})$ is a subdivision of the remaining forest with extra leaves at its deleted halfedges. Each component is a plane tree with one product cycle. Hence $a'$ lies on a transposition geodesic from the identity to $a'b^{-1}=a_Dt$. This last permutation is known from the code. Its cycles admit only noncrossing restrictions, giving at most $4^k$ completions $a'$. This recovers $a$, hence $P$. Recording the packet cut set costs at most another $k$ bits.

[Direct checks of the expanded rotations and full square-group abelianization](verify_modular_wheel_registrations.py)
