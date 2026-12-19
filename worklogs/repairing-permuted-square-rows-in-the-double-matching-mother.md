# Factorial registrations satisfying two double-matching tests

Use left composition on sites $l_i,r_i$ for $m$ names $i$ with full successor $t$. Put $C=(l_i,r_i)_i$, $T=(r_i,l_{ti})_i$, $A=F^{-1}$ and $B=TA$. The [square presentation](double-quadrangulations-and-the-two-wheel-pairing-systems.md#the-square-test-on-opposite-corners) requires connected planar pairs $(A,T),(A,C),(B,C)$ and triviality of the based group. We construct at least $r!/(4m)$ simultaneous-conjugacy classes on $m=2r+1$ names satisfying the square presentation and both of the first two planar conditions.

## Group calculation with arbitrary switches

Choose a permutation $\beta$ of the names, a set $S$ and a permutation $\sigma$ supported in $S$. On the two shores take $\bar\beta=(\beta,\beta)$ and $\eta=(1,\sigma)$. For any submatchings $K_C,K_T$ of $C,T$, set $F=K_C\bar\beta\eta K_T$. In row $i$, the positive letters $x_i,x_{ti}$ alternate with the inverses of $x_{\beta\sigma i},x_{\beta ti}$, in either order. The last two names are the cells of the images under $F$ of the ends of $T$-edge $i$. Thus $K_T$ chooses their order and $K_C$ has no effect on the square relations.

Delete the edges $i\mathbin{-}ti$ for $i\in S$ from the numerical cycle. Let $U$ be the union of the remaining components containing a fixed point of $\beta$. If each $\beta$-cycle has at most one site outside $U$, the square presentation is free on the $\langle\beta,\sigma\rangle$-orbits, with the pin orbit set to the identity.

Indeed, off $S$, either order of the negatives makes $x_i=x_{\beta i}$ equivalent to $x_{ti}=x_{\beta ti}$. This gives all equalities on $U$. All but one equality on a $\beta$-cycle imply the last. Substituting in row $i$ leaves $x_i=x_{\sigma i}$. Conversely these identifications satisfy every original row.

Take $t=(0,1,\ldots,m-1)$, let $\beta$ fix 0 with one representative of each other cycle in positions $1,\ldots,r$, and let $\sigma$ be full on $S=\{0,\ldots,r\}$. The remaining path contains $r+1,\ldots,m-1,0$. The hypotheses hold and the presentation is trivial.

If $m-r-1\ge2$, the untouched rows give the unordered pairs $\{\beta i,\beta(ti)\}$ along the path. Consecutive pairs have exactly one common name, recovering $\beta$ on the path. Follow known arrows backwards from each nonzero representative until its chain ends. Its initial vertex is the missing image of that representative since there is one representative per cycle. With $\beta$ recovered, row $i$ gives $\beta\sigma i$ by deleting the known occurrence of $\beta ti$ from its negative names. Rooting and orienting the alternating $C,T$ cycle supplies the numerical names, at cost at most $4m$.

## Two planar tests for every registration

Let $t=(0,a_0,\ldots,a_{r-1},b_0,\ldots,b_{r-1})$. Take $\beta0=0$ and pair $a_i$ to $b_{\pi i}$ by $\beta$ for any permutation $\pi$ of $r$ letters. Use the $a$-representatives and set both submatchings empty. Given $\sigma$ full on the representatives and 0, $L=\beta\sigma$ is full on all the names. Its cyclic order consists of the singleton 0 and an oriented block $(b_{\pi i},a_i)$ per representative, in the order of $\sigma$. Conversely any cyclic order of these blocks is available.

The pair $(A,C)$ is transitive because one shore has full return $L^{-1}$ and $C$ exchanges shores. Its Euler equation is $c(\beta)+c(L\beta)=m+1$, which holds since $\beta$ pairs consecutive sites in $L$. Likewise $(A,T)$ is transitive and its Euler equation is

$$c(\gamma)+c(L\gamma)=m+1,\qquad \gamma=t^{-1}\beta t.$$

It suffices to make $\gamma$ noncrossing in the chosen order of oriented blocks. Contract the $\beta$-blocks and keep each $\gamma$-pair as an edge. The singleton 0 and the block containing the unique $\gamma$-fixed site $b_{r-1}$ have degree one. Every other vertex has degree two. Hence there is one path and a collection of circuits, allowing loops and doubled edges. Each $\gamma$-pair joins a member of $\{0,a_0,\ldots,a_{r-1}\}$ to a member of the opposite shore except for one pair with both ends in that first set. There is no pair with both ends in the second set. Every circuit uses two opposite-shore ports in each block, so its edges are all mixed by counting the two shores. Order a circuit's blocks by following its pairs from an $a$ to the next $b$. These pairs now join successive darts in the circuit order.

For the path, start at 0. Take the next unused pair at the current block. Insert its new block immediately after the current block if the source port is last in its block, and immediately before if it is first. At the initial singleton either side works. The new arc goes over at most one site belonging to the newly inserted block, so no previous arc can cross it. Continue along the path and concatenate the component orders into separate intervals of one cycle. The resulting $L$ makes $\gamma$ noncrossing. For $r\ge2$ the inverse above gives the stated factorial count.

The two shore returns of $BC=T F^{-1}C$ are $tL^{-1}$ and $t^{-1}\beta$. Also $B$ exchanges the shores and its return on the left is $tL^{-1}t^{-1}\beta$. Thus $(B,C)$ requires transitivity of $\langle tL^{-1},t^{-1}\beta\rangle$ and

$$c(tL^{-1})+c(t^{-1}\beta)+c(tL^{-1}t^{-1}\beta)=m+2.$$

The factorial partial count does not estimate the number satisfying this equation. The group proof still applies when both submatchings vary, in which case the cycle tests use the actual $F$.

## Exponential inverse for all cycle lengths and switches under the group criterion

Suppose $\langle\beta,\sigma\rangle$ is transitive and every $\beta$-cycle has at most one site outside $U$, as in the first section. The number of simultaneous classes with all three planar tests is at most $C_0^m$ for an absolute $C_0$. The following proof allows arbitrary placement of the representatives.

For $m>1$ the criterion requires a fixed point of $\beta$; otherwise $U$ is empty and all cycles would have length at most one. Each $\beta$-cycle meets $S$ by transitivity, including all fixed points. Every cut component ends at its unique member of $S$. Hence a nonfixed member of $S$ is outside $U$. Each nontrivial $\beta$-cycle therefore has exactly one representative $a$ in $S$, and its other sites are all in $U$. The predecessor $t^{-1}a$ belongs to $S$ because otherwise it too is outside $U$. The singleton cycles are represented by themselves. Transitivity now says $\sigma$ is full on $S$.

Put $G=K_C\bar\beta\eta$ so $F=GK_T$. Consider $G$ and $CG$ separately. An orbit of $\beta$ is called a packet. At $a$ in each packet of length $d$, the local permutation $K_C\bar\beta$ advances the $\beta$-phase by one with a prescribed possible shore switch. Its cycle through $r_a$ has length $d$ or $2d$. In the first case a second, *private*, cycle of length $d$ contains $l_a$. The joins $\eta$ concatenate the cycles through $r_a$ from all packets into one hub cycle. Its blocks have common cyclic order $\sigma$ and end at $r_a$. The same account applies to $CG$ with every shore-switch bit complemented. At any phase $j$ reached after $j$ local steps from $r_a$, the two walks have opposite shore exactly for odd $j$.

Both $(G,T)$ and $(CG,T)$ are connected. Every private cycle of a nontrivial packet attaches to the hub by the edge from $l_a$ to $r_{t^{-1}a}$, which is a representative. A singleton private cycle at $l_s$ attaches through $r_{t^{-1}s}$, which either lies on the hub or belongs to a nontrivial private cycle. Right multiplication of a rotation by any submatching $K_T$ preserves joint orbits with $T$. Thus $(F,T),(CF,T)$ are connected. On any pass their Euler sums are $m+2$, the second by the three given equalities

$$c(F)+c(FT)=c(F)+c(CF)=c(FT)+c(CFT)=m+2.$$

Record each rooted plane permutation map $(F,T),(CF,T)$ anonymously in exponentially many ways, with a bit per edge indicating $K_T$. Undo the switches to recover $(G,T),(CG,T)$ separately. Mark the hub, a starting block, all packet ends, the shore of each dart, the private representative inside each private cycle, and whether each hub block contains one or two turns of its packet. This costs $C_1^m$. In particular the phase of each dart can now be computed by walking from its representative. Align the two hub lists in the common $\sigma$-order. All $r_a$ are aligned.

For any nontrivial packet, $T$ takes the same marked $r_{t^{-1}a}$ on the two hubs to the two readings of $l_a$. Apply this to all aligned representative darts at once. If only one chart has a private cycle at $a$, this registers it to its packet in the other hub. If both charts have one, it pairs the two private cycles to each other, with common phase origin $l_a$, before their common hub block has been identified. When neither chart has a private cycle the whole packet is already known from the hub blocks.

In such a packet with two private cycles, at each even phase the hub copies of one shore agree across charts and the two private copies of the other shore agree. Thus **all right darts at even phases are already aligned**, independently of the missing identification of the private pair with the hub block. At an odd phase, a corresponding pair of readings of a left dart has one reading on the hub and the other private. This identifies the private pair with its hub block, registering the entire packet. The statements follow from the shore-switch parity above.

Propagate site correspondences along $t$. From any aligned right dart $r_i$, following $T$ aligns the left darts at $ti$. If the right dart at $ti$ was still unknown, this is an odd phase in a nontrivial packet with two private cycles, and its whole packet is now registered. Singleton representatives already have their right darts aligned. The full cycle $t$ therefore gives all right and left correspondences. This also assigns a singleton private $l_s$, if present, to its other chart's known hub block. Every nontrivial packet with two private cycles has an odd phase, so all private cycles have now been assigned to their hub blocks. Read $C$ by pairing the two shores at each phase of each packet. Together with $T,F$ this recovers the unmarked action.

Thus a construction based on the same negative names and switches must use a stronger group argument to produce superexponential growth. A packet with at least two unpropagated equalities in the first section need not have its private cycle synchronized by the predecessor of its representative.

[Verification of the constructive order and independently named chart inverse](verify_permuted_square_rows.py)

