# A quartic permutation equation in the flag mother

In the [two-rail stabilizer](two-eulerian-graphs-for-the-quartet-rail-stabilizer.md) of $\Gamma=A_4*_{C_3}S_3$ impose the extra condition that $\pi$ on the $2g$ ordinary sites exchanges the even and odd classes. It still fixes $2g$. This gives an exact smaller test with a single unknown permutation $p$ of $g$ letters, two noncrossing coefficients and an equation with four occurrences of $p$.

Write $R=(0\,1\,\ldots\,g-1)$, and take $a,b$ on the same letters. For a permutation $s$ let $M(s)$ pair $2i$ to $2s(i)+1$ for every $i$. Require $M(a),M(b)$ noncrossing in the ordinary order. The numerical tests are
$$
                   R p^2\text{ is full},\qquad
                   p R p a^{-1}p^2=b .                         \tag{1}
$$
Also require the pair in $M(b)$ ending at $2p(0)+1$ to start at a smaller even site, with no other pair enclosing it.

For each $i$ write one relation on the $g$ generators $u_j$ in this order,
$$
            u_i\,u_{pi}\,u_{a^{-1}p^2i}\,u_{p^{-1}b i}=1 .
                                                               \tag{2}
$$
Omit the **last factor only** at $i=b^{-1}p(0)$. Let $L_g$ count all numerical $(a,b,p)$ satisfying the tests for which (2) presents the trivial group. Then
$$
                        S_{72(4g+1)}\ \ge\ L_g/1728 .
$$
In particular there is no factorial division for the site names. The maximum over fixed $a,b$ suffices for unbounded logarithmic rate, since each coefficient has just $\mathrm{Cat}_g$ choices.

## Inverse on the two parity classes

Put $\pi(2i)=2p(i)+1$ and extend by involutivity. The union of $\pi,T\pi T^{-1}$ is a path precisely when the ordinary matchings of $\pi$ and its cyclic shift on just $2g$ sites are connected. Passing to the longer shift $T=(0,\ldots,2g)$ replaces the shifted edge at 0 by one to $2g$, opening the cycle through 0. The ordinary shifted matching takes odd $2j+1$ to even $2Rp(j)$. Hence the two-step return on even indices is $Rp^2$.

The first noncrossing matching $\delta$ fixes $2g$, so each of its ordinary pairs encloses an even number of sites and it is $M(a)$ there for a unique $a$. Conjugation gives $D=\pi\delta\pi=M(d)$ on the ordinary sites, where $d=p a^{-1}p$. Its shift $E=TDT^{-1}$ takes $2j+1$ to $2(dj+1)$, including the possible terminal $2g$, and fixes 0. Thus $\phi=\pi E\pi$ fixes $2p(0)+1$. It comes from the ordinary $M(b)$, $b=p R d p$, by replacing that odd endpoint by the terminal site. This gives (1).

For clarity, the noncrossing test after replacement is equivalent to the stated test on $M(b)$. In the replaced matching every pair except the terminal pair has endpoints of opposite parity. Such a pair cannot enclose the fixed point, since its open interval has even size and all other enclosed sites are paired internally. The terminal pair has two even ends, so it must enclose that fixed point. Reconnecting it there gives a noncrossing pair with the required direction and no enclosing pair. Conversely such an exposed pair can have its odd end moved to the terminal site without crossing any other pair.

In the two-tree notation set $x_{2j}=u_j$, $x_{2j+1}=u_{p^{-1}j}^{-1}$ and $x_{2g}=1$. On the $D$ pair starting at $2j$ the equation becomes
$$
             u_{p^{-1}dj}^{-1} u_j^{-1}
                      =x_{2(dj+1)}u_{p^{-1}j}.
$$
Put $j=pi$ and rearrange cyclically. The last factor of (2) is $x_{2(dj+1)}$, which disappears at the indicated index. This proves the group identity and the inverse. The count now uses the [four-site transfer](a-free-group-on-a-matching-of-the-steps-of-one-path.md).

Equivalently lift $p$ to $(i,z)\mapsto(pi,z u_i)$ on an arbitrary group of extra sheets. Keep $a,b,R$ pure. In the last application of $p$ in walking order, suppress the sheet update at its source 0. Requiring the lifted equality in (1) imposes exactly (2). Suppressing that one update is essential. With all four updates the constant assignment to an element of order four always survives.

## Consequences for imprimitive actions

Fix $g=d_0 m$ and suppose $a,b$ preserve every residue class modulo $d_0$ individually, while $p$ permutes those classes. These are the only possible blocks of this size for a group containing $R$. At the level of blocks write $R_0,p_0$ for the induced permutations. Equation (1) gives
$$
                              R_0=p_0^{-4}.
$$
Thus $d_0$ is odd and the quotient is forced. In fact $p_0$ commutes with the full cycle $R_0$ and is its unique power with exponent $s$ satisfying $4s=-1\bmod d_0$.

Even before checking (2) the number of these imprimitive inputs satisfies
$$
                       \#(a,b,p)\ \le\ C^g m^{2(m-1)} .          \tag{3}
$$
Indeed $M(a)$ noncrossing implies $c(a)+c(Ra)=g+1$. To see this, complete each side with the boundary pairs $M(1)$ and $M(R^{-1})$. The two counts are the alternating component counts with these respective matchings. Removing an adjacent matched pair of $M(a)$ deletes one digon on one side and shortens a component on the other, down to the two-site case. Since $Ra$ induces a full cycle on the blocks, its cycle count is at most $m$. Thus $g-c(a)\le m-1$, and likewise for $b$.

Now allow arbitrary names within the $d_0$ blocks, also conjugating the full clock $R$. There are $(m!)^{d_0}$ choices of $p$ over the prescribed block action. A permutation preserving the blocks, of transposition length at most $m-1$, has at most $2^g m^{m-1}$ choices. Insert sites one at a time within their blocks, starting a new cycle or inserting after a previous site. Only the latter choices cost an address and their number is the transposition length. Specify $a,b$ this way. The resulting $R$ is forced by $p,a,b$ from (1).

The renaming group has order $(m!)^{d_0}$. Each orbit containing a full $R$ has stabilizer of order at most $g$, by the cyclic centralizer. Each orbit gives at most $g$ concrete readings with the standard full cycle, by choosing its origin. The two polynomial factors are absorbed by the exponential, proving (3). In particular a number of blocks at least a fixed positive multiple of $\log(m+1)$ gives an exponential inventory in this sector, even with arbitrary transport between successive blocks.

## How many parity-exchanging registrations reach the quartic test?

The full-cycle requirement alone lets through exactly
$$
          \#\{p:Rp^2\text{ full}\}
             =(g-1)!\sum_{j=0}^{g-1}\binom{g-1}{j}^{-1}
             =(2+O(1/g))(g-1)! \quad(g\to\infty).                \tag{4}
$$
Thus within this sector too the first test retains a polynomial fraction. To verify (4) directly use the real sum-zero permutation module $V$ on $g$ letters. Put $U_j=\wedge^j V$ and write $\rho_j$ for its orthogonal action, of dimension $d_j=\binom{g-1}j$.

The commuting operators of $\rho_j$ are scalars. For $1\le j<g$ consider first the exterior power of the whole permutation module. In the signed subset basis, a commuting matrix entry on two $j$-sets must vanish if there are at least two elements in the first outside the second. Swapping them negates that entry. There are at most two orbits left, by intersection size, so the commuting space has dimension at most two. But the whole module at that degree splits orthogonally as $U_j\oplus U_{j-1}$, since the constant line splits off before taking exterior powers. Both projections commute and are nonzero, proving the assertion. Degree zero is immediate.

For uniform $p$ we have $\mathbb E\,\rho_j(p)^2=I/d_j$. Indeed averaging $\rho_j(p) A\rho_j(p)^\top$ gives the scalar $\operatorname{tr}(A)/d_j$ times the identity. Taking $A$ to be a matrix unit gives
$$
       \mathbb E\,\rho_j(p)_{ab}\rho_j(p)_{cd}
                         =\frac{[a=c][b=d]}{d_j}.
$$
Setting $c=b$ and summing over $b$ gives the stated square average.

The characteristic polynomial of $R$ on $V$ is $1+t+\cdots+t^{g-1}$, hence $\operatorname{tr}\rho_j(R)=(-1)^j$. The [exterior-power full-cycle indicator](two-eulerian-graphs-for-the-quartet-rail-stabilizer.md#exact-inventory-of-the-numerical-matching-before-registration) now gives probability $\frac1g\sum_j 1/d_j$. The two extreme degrees contribute 2 for $g>1$. The next two contribute $O(1/g)$, and each remaining term is at most $1/\binom{g-1}2$. This proves (4).

[Checks of the quartic equation, opening of the last pair, positive relators and the path inventory](verify_quartic_rail_equation.py)

## An additional saving from two permutation cycle counts

Let $h=g-c(b a^{-1})$ be the transposition distance and write $d=p a^{-1}p$ as above. Put $Q=R d$ and $l=c(Q)$. The full passing inventory at fixed $h,l$ is bounded by
$$
                        C^g g^{h+1-l},\qquad l\le h+1 .        \tag{5}
$$
In fact put $J=d R d$. Then
$$
       b a^{-1}=(p d^{-1}) J (p d^{-1})^{-1},\qquad R=Q^2 J^{-1}.
$$
Indeed $b a^{-1}=p R d^2 p^{-1}$ by $b=p R d p$, and $d^{-1}J d=R d^2$. Thus $c(J)=g-h$ and $|J|=h$. From $g-1=|R|\le|Q^2|+|J|\le g-l+h$ we get the indicated constraint.

For fixed $a,b$, knowing $Q$ determines $D,E,\delta,\phi$ in the longer register. The [four-matching recovery](two-eulerian-graphs-for-the-quartet-rail-stabilizer.md#counting-through-a-centralizer) is applicable since passing forces connectivity. Hence there is at most one $p$ per $Q$. To count $Q,J$, first allow arbitrary site names. A permutation on $g$ sites with $k$ cycles has at most $2^g g^{g-k}$ choices by insertion. Therefore $Q,J$ have at most $4^g g^{g-l+h}$ choices before requiring their product $Q^2J^{-1}$ to be full. All $(g-1)!$ full products occur with equal multiplicity by simultaneous conjugation. Dividing by this number for the given $R$, and then allowing all $a,b$, proves (5). This argument uses an actual fixed product, so no free-action assumption is needed.

For $a=b$ there is an even simpler description. $J=1$ forces $Q^2=R$, which has no solution at even $g$ and one solution at odd $g$. Thus for any such fixed coefficient at most one $p$ passes.
