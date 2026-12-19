# Rigidity of commuting switches on one return cycle

Use the [pure extension equation in the cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md). Products are functions composed rightmost first. Put
$$
 K^2=yKz,\qquad W=y^{-1}z,\qquad
 Lx=(x_i+x_{Ki}-x_{zi})_i.
$$
Assume $\langle y,z\rangle$ is transitive on $n$ names, $c(y)+c(z)+c(W)=n+2$, and $L$ is invertible over every prime field. All these conditions hold for a passing pure chart at cycle equality.

**Theorem.** Suppose $S$ is a nonempty set of names contained in one cycle of $z$ and one cycle of $W$. Suppose also
$$
                     S\cap KS=\varnothing,\qquad z(KS)=KS .
$$
Then $z$ fixes $KS$ **pointwise**. There is a canonical cutting permutation on $S$. After applying it, the coefficient action has exactly $|S|$ components with one member of $S$ each, and the changed $K$ preserves every one of them.

This rules out a direct factorial construction. One might start with many disconnected coefficient actions, one port each, use $K$ to remember an independent order across them and choose a free cyclic order of ports by switching. Under the hypotheses above the original $K$ already had to act separately on each component. The statement permits arbitrarily many ports on the two selected cycles.

## General switches and left dependencies

The switch extends the [fixed-point switch](long-coprime-changes-in-one-action-of-the-cubic-mother.md#a-switch-on-arbitrary-permutations). Write
$$
 \sigma=(K^{-1}zK)|_S
$$
for the induced permutation of $S$. For any permutation $R$ supported on $S$ commuting with $\sigma$, put
$$
             U=KRK^{-1},\qquad K'=KU,\qquad z'=zR.
$$
Then $U$ commutes with $z$ and with $R$, so $(K')^2=K^2 R U=yK'z'$. Also $K'|_S=K|_S$ and $z'|_{KS}=z|_{KS}$, so $\sigma$ remains unchanged and successive switches compose in the displayed order. The next calculation works even on a disconnected square.

Use the [dual permutations](universality-of-the-pure-twisted-square-in-the-flag-mother.md#the-two-graphs-of-a-square)
$$
              P=K^{-2}zK,\qquad F=zP=K^{-1}WK.
$$
For a scalar function $f$ constant on $\langle z,P\rangle$ orbits, put $b_i=f_i-f_{K^{-1}i}$. Then $b^t L=0$ since
$$
       b_i+b_{K^{-1}i}-b_{z^{-1}i}
              =-f_{K^{-2}i}+f_{K^{-1}z^{-1}i}=0 .
$$
Here $P$ takes the second subscript to the first. The kernel of $f\mapsto b$ consists of functions constant on $\langle K,z\rangle$ orbits. At a port,
$$
                Ps=K^{-1}\sigma s,\qquad
                b_s=f_s-f_{\sigma^{-1}s}.                       \tag{1}
$$

**Persistence.** Whenever $b_{Rs}=b_s$ on $S$, this left dependency survives the switch, over the same field. Set $b'_j=b_j$ off $KS$ and $b'_{Ks}=b_{KRs}$. This only permutes the coefficients. The contributions at rows in $S$ are unchanged in sum by the assumed invariance. On $KS$ the terms involving $x_{K^2 R s}$ are reordered with their coefficients. The remaining discrepancy in the weighted sum of rows is
$$
             \sum_{s\in S} (b_{KRs}-b_{Ks})(x_{Ks}-x_{K\sigma s}).
$$
The coefficient in parentheses equals
$f_{KRs}-f_{Ks}-(f_{Rs}-f_s)$. The first difference is $\sigma$-invariant since $zK=K\sigma$ there and $R$ commutes with $\sigma$. The second is $\sigma$-invariant by (1) and $b_{Rs}=b_s$. The sum vanishes.

## Two first returns

Call a permutation pair $a,d$ at equality if
$$
 c(a)+c(d)+c(a^{-1}d)=n+2\,\#\operatorname{Orb}(a,d).
$$
The inequality with $\le$ always holds by the permutation Euler bound. Taking first returns of both permutations on a subset preserves equality. To see this, erase one name at a time. If the name is fixed by exactly one permutation, the sum drops by one and the orbit stays connected. If fixed by both, remove a singleton orbit. Otherwise erasing the name changes the third cycle count by one in either direction. Indeed if the two successors coincide, a singleton of $a^{-1}d$ disappears. Otherwise the third permutation undergoes deletion followed by a transposition interchanging two successors. If the orbit splits, the two original cycles through the erased name lie on opposite sides after deletion, and the transposition joins two cycles in the reverse operation. Thus the sum increases by one in this case. In a connected remainder equality follows from the inequality. In particular if both first returns are full cycles on the subset, they agree.

Apply this first to $z,W$, an equality pair because $z^{-1}W$ is conjugate to $y^{-1}$. Their first returns on $S$ agree in a single cycle $\alpha$.

The pair $z,F$ is also at equality. Indeed $c(P)=c(y)$ by conjugating $P$ to $K^{-1}z$, and $c(F)=c(W)$. The left dependencies above force transitivity of $z,P$, since $K,z$ are transitive and $L$ has zero left kernel. This proves the assertion.

For the second application we need the $z$ return on $S$ but the $F$ return on $PS=K^{-1}S$, identified by $P$. Insert a new name $\widehat s$ immediately after $s$ in $z$ and immediately after $Ps$ in $F$ for every $s\in S$. The enlarged pair is still transitive. Extending $P$ by fixed points first, the third permutation becomes
$$
          \left(\prod_s(s\,\widehat s)\right)
                          P\left(\prod_s(Ps\,\widehat s)\right).
$$
The right multiplication inserts $\widehat s$ immediately after $Ps$. Each resulting consecutive triple $s,Ps,\widehat s$ has disjoint names from the other triples since $S\cap PS=\varnothing$. The left multiplication cuts off exactly $(s\,Ps)$ from each triple, leaving the new names in the remaining cycles. Thus the third cycle count increases by $|S|$ and equality holds.

Restrict the enlarged pair to the new names. Its first permutation is $\alpha$ and its second is $\sigma^{-1}\alpha\sigma$, by $F=K^{-1}WK$ and $KPs=\sigma s$. Both are full cycles, hence agree. Consequently $\sigma$ commutes with $\alpha$ and is a power of it.

## Cutting and the prime divisor

Switch by $\alpha^{-1}$ on $S$, writing $K_0,z_0,W_0$ for the cut system and $p=|S|$. The first returns of $z_0,W_0$ on $S$ are the identity. Each cycle count increases by $p-1$, so the coefficient cycle sum becomes $n+2p$. There are at least $p$ coefficient components by the Euler bound. Every component contains a port because only successors at ports were changed in $z,W$, and the new successors of those arrows are a permutation of the old ones. Thus there are exactly $p$ components. The original system is obtained by the reverse switch $R=\alpha$.

The cut dual permutations also have cycle sum $n+2p$, so their orbit count is at least $p$. Over **any** prime field the restriction of their invariant functions $f$ to $S$ is injective. Indeed if $f|_S=0$, its left dependency has $b_s=0$ by (1), so persists through the reverse switch. Original invertibility implies $b=0$. Thus $f$ is constant on every $\langle K_0,z_0\rangle$ orbit. Each such orbit contains a coefficient component and hence a port, so $f=0$. By dimension, restriction is an isomorphism onto all functions on $S$.

If $\sigma\ne1$, its cycles have a common length $l>1$ since $\sigma$ is a power of a full cycle. Take any prime divisor of $l$. In that prime field we can prescribe
$$
                       f_s-f_{\sigma^{-1}s}=1
$$
by counting steps along each cycle. Lift the prescribed values to a cut dual invariant function. Now $b_s=1$ on all ports, so this **nonzero** left dependency survives the reverse switch. This contradicts invertibility.

Thus $\sigma=1$. Every cut dual invariant function now gives $b_s=0$ at every port, so the same persistence argument shows that every such function is constant on $\langle K_0,z_0\rangle$ orbits. Since the functions distinguish all $p$ ports, these orbits must coincide with the $p$ separate coefficient components. This proves the theorem.

## The exact remaining choices

For each cut component with port $s$ take its rooted permutation triple $(K_0,y,z_0;s)$. Form $H_s$ from the cut presentation on that component by omitting row $s$. Distinguish the elements
$$
                   a_s=x_s x_{K_0s},\qquad b_s=x_{z_0s}
$$
in this group. For any cyclic ordering $\eta$ of the components use its permutation of ports as the switch. Then the native group is exactly
$$
        \left(*_{s\in S} H_s\right)
                 /\langle\!\langle a_s b_{\eta s}^{-1}:s\in S\rangle\!\rangle.
$$
Indeed $\sigma=1$ means the rows on $K_0 S$ merely permute singleton kills. Only the right sides of the port rows change after this reordering. Every cyclic order gives transitivity and cycle equality since the two first returns had split completely. The full group test still matters.

If one order passes, each $H_s$ has infinite cyclic abelianization. Each component has one more generator than retained rows. For every prime the sum of these component nullities is at least $p$ and at most $p$ by the $p$ added rows. This forces rank one and no torsion in each integral abelianization. Write $A_s,B_s$ for the two marked images in a primitive integer coordinate. A necessary condition, independent of the order, is
$$
                      \left|\prod_s A_s-\prod_s B_s\right|=1 .
$$
This is the determinant of the cyclic system of remaining rows.

With $S$ retained as a subset, simultaneous conjugacy classes of the switched triples are in bijection with cyclic strings of the rooted component types, restricted to the orders that give the desired group. Indeed $S$ recovers the cutting permutation and the order. Conversely rooted isomorphisms in corresponding positions carry the switch to the switch. In particular for multiplicities $m_j$ of the rooted types, the number of unmarked classes is at most $p!/\prod_j m_j!$. If every order passes, removing $S$ costs at most $2^n$ and the number before removal is at least $p!/(p\prod_j m_j!)$.

Even with completely arbitrary sizes, a **single fixed collection of pieces** gives log count at most $O(n\log\log(3n))$ by reordering. For components of size at most $\log(3n)$ give the whole rooted permutation lists in order, costing $O(n\log\log(3n))$ bits. Larger components use indices in the fixed collection and cost $O(n)$ bits in total. Sizes and ordering these two kinds of entries cost $O(n)$ bits. Bounded component sizes give an exponential bound.

For the original disconnected proposal let every component have one port, or let its ports lie in one cycle each of $z,W$ there. Assume cycle equality in every component. Its two port returns agree by the deletion argument. After any commuting switch yielding a transitive action, their common new return is a full cycle, since the old return already cycles all the ports in each old component. The theorem therefore applies to any passing output. In the one-port case the canonical cut simply undoes the proposed switch. More generally the canonical cut recovers the same collection for every passing order, since the composite switch is the inverse of the original port return.

## Why rational rank alone misses the obstruction

On six names take the following image lists starting at zero.
$$
     K=(3,0,5,4,1,2),\quad y=(5,4,3,2,1,0),\quad z=(4,5,0,3,2,1).
$$
The square holds, the coefficients are transitive and the cycle counts are $3,3,2$. Take $S=\{2,4\}$ in the cycles $(0\,4\,2)$ of $z$ and $(2\,5\,4\,3)$ of $W$. Then $KS=\{1,5\}$ is a two-cycle of $z$. The native group is exactly $C_2$. Row 3 kills $x_4$, row 4 gives $x_1=x_2$, row 5 kills $x_5$, and rows 2 and 0 give $x_0=x_2$ and $x_3=x_0^{-1}$. Row 1 leaves just $x_0^2=1$. Thus the square has full rational rank, and the prime used in the proof is essential.

[Permutation, cutting, label and group checks](verify_commuting_port_rigidity.py)
