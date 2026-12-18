# Factorially many inequivalent rigid second cubic transports

For every $k\ge 1$ there are at least
$$
        \frac{(k!)^5}{13 k^2(3k)!}
        =\exp\bigl(2k\log k-O(k)\bigr)
$$
pairwise nonisomorphic triples $(s,B,U)$ on $39k$ sites in the [thirteen-residue chart](a-thirteen-site-triangular-chart-for-the-universal-twisted-square.md). Each has transitive pure group $\langle s,B\rangle$, a path forest for $s,B^{-1}sB$, and trivial universal group of labels on $U$ with $s,B$ pure. The pure pair varies across the stock. The formula is a lower bound on genuinely distinct unmarked finite permutation actions. To obtain a sphere count from this stock one still needs the full flag-stabilizer transfer.

## A one-row change kills the last generator

On $3k$ named indices use three banks $I,J,K$ of size $k$. Choose $D$ to send $I$ bijectively to $J$, $J$ to $K$, and $K$ to $I$, requiring $D^3|_I$ to be a full cycle. Choose $P_0$ fixing every member of $I$ and exchanging $J,K$ by two arbitrary bijections, subject to one condition. The permutation of $K$ taking $Di$ to $P_0i$ for $i\in J$ must be full. Fix $b\in J$, take $c=P_0 b\in K$, and form $P$ by exchanging the images of $b,c$ in $P_0$. Put $H=D P D^{-2}$, so $D^2=H^{-1}D P$ in function order.

Read the full nonabelian relations $x_i x_{Di}=x_{Pi}$ of the thirteen-site chart. On $I$ they kill all $J$ generators. The $J$ rows other than $b$ now identify successive $K$ generators along a full cycle with just one arrow deleted. Row $b$ has target $P_0 c\in J$ and kills $x_{Db}$, hence all $K$ generators. Each $K$ row now kills $x_{Di}$ on $I$, since its target lies in $J$ or is the distinguished fixed site $c\in K$. This eliminates every generator. Before the target change the same calculation leaves one infinite cyclic generator.

The permutation $D$ is full. Consequently $\langle P,H\rangle$ is transitive. In fact for any rigid square give the $\langle P,H\rangle$-orbits independent free letters $g$, writing $g_i$ for the letter on the orbit of $i$. The assignment $x_i=g_i^{-1}g_{Di}$ satisfies each row, since $g_{D^2i}=g_{DPi}$ and $g_i=g_{Pi}$. Rigidity forces $D$ to preserve every such orbit. The [path calculation](a-thirteen-site-triangular-chart-for-the-universal-twisted-square.md#fixed-arrows-and-the-four-triples) then supplies the claimed transitivity and forest on $39k$ sites.

## Counting after forgetting every site name

There are $(k!)^3/k$ choices of $D$. Once its first two bijections are given, the third amounts to the specified $k$-cycle on $I$. There are $(k!)^2/k$ choices of $P_0$ for each $D$. Its first bijection is prescribed by one arbitrary $k$-cycle on $K$, and its second remains free. The changed row $c$ is recognizable from $P$ as the only member of $K$ whose image also belongs to $K$. Exchanging the images again recovers $P_0$. Thus all $(k!)^5/k^2$ named pairs $(P,D)$ differ. Forgetting names on the $3k$ indices loses at most $(3k)!$.

For an abstract resulting action $(s,B,U)$, a projection onto the thirteen coarse residues respecting the two named permutations $s,B$ is fixed by the image of a single site, by transitivity. There are at most thirteen choices. After choosing a projection, identify the copy indices on one fibre up to simultaneous relabelling. The $B$-arrows and the four unit $s$-pairs in the chart propagate these identifications to every residue. The remaining $s$ arrows then read $P,H$ and the $\langle U,B\rangle$-orbits read $D$ as in the thirteen-site construction. This gives the extra factor thirteen and proves the asserted count.

## The precise numerical condition for the existing prefix transfer

For this stock one can compute exactly which members have a common full clock above $P,H^{-1}$ in transposition length. Identify the three banks by the first two $D$-arrows and write
$$
    D:I_i\to J_i\to K_i\to I_{t i},\qquad
    P_0:J_i\to K_{p i},\quad K_i\to J_{q i}.
$$
Here $p,t$ are full. Put $h=qt^{-1}$ and write $c(a)$ for the cycle count of a permutation $a$. Then the criterion is
$$
                  q^{-1}\le p,\qquad h^{-1}\le q .
$$

Indeed for $H_0=D P_0D^{-2}$, on $I$ it acts by $tpt^{-1}$ and on $J,K$ it sends $J_i\to K_{h i}$ and $K_i\to J_i$. Thus the three cycle counts of $P_0,H_0,H_0P_0$ are
$$
 k+c(qp),\qquad 1+c(h),\qquad 2+c(hq).
$$
The target transposition defining $P$ splits a $P_0$-cycle because $c=P_0 b$, increasing the first count by one. Its conjugate by $D$ joins the $I$ and $K$ banks of $H_0$, decreasing the second count by one. For the third count, write $\tau$ for the target transposition. In $HP=(D\tau D^{-1})(H_0\tau H_0^{-1})H_0P_0$, the right transposition joins a $J$-cycle to a $K$-cycle, and the left then joins an $I$-cycle. This decreases the third count by two.

For the transitive pair the [common-clock criterion](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions) is $c(P)+c(H)+c(HP)=3k+2$. The counts just computed give
$$
               c(qp)+c(h)+c(hq)=2k+1 .
$$
The triangle inequality gives $c(h)+c(hq)\le k+c(q)$ and $c(q)+c(qp)\le k+1$. Equality in both gives exactly the two prefix inequalities. After fixing the full $p$ up to conjugacy, there are therefore at most $\operatorname{Cat}(k)^2$ choices of $(q,h)$ in this direct transfer, with $t=h^{-1}q$ recovered, and at most $k$ origins for the changed row. The factorial relative theorem uses the freedom outside these prefixes.

The same numerical condition follows from the fixed two-permutation rotation on $39k$ sites. On the thirteen residues the $s$-then-$B$ cycles are $(1),(2),(0\,12\,5\,6\,10\,7\,9\,3\,8\,11\,4)$. Their copy returns are respectively $P,H$ and the two inverses once each in cyclic order. Since $s$ has seven cycles and $B$ has five per copy, the cycle equality for this connected planar rotation again reads $c(P)+c(H)+c(HP)=3k+2$.

## All target choices on the last two banks

Keep any $D$ cycling the three banks in order and allow every $P$ fixing $I$ pointwise and permuting $J\cup K$. On $K$ make a partial permutation by putting $Dj\to Pj$ for each $j\in J$ with $Pj\in K$. Its components are directed cycles and directed paths, including singletons. The exact group of the square is free on one generator for each directed cycle. Indeed the $I$ rows still kill $J$. The internal $J$-rows equate the generators along each path or cycle; a path terminal $Dj$ has $Pj\in J$, so its remaining $J$-row kills that component. The $K$ rows each solve for a different $I$ generator, imposing no further condition.

In the rigid case every component is a path. Then the pair $P,H$ and the three bank masks determine the entire $D$, even if none of its individual arrows were supplied. First $H|_K=(D|_J)^{-1}$ since $D^{-2}K=I$ and $P$ fixes $I$. The equation $H D^2 j=D Pj$ determines $D(Dj)$ at a terminal $Dj$ because $D|_J$ is known. Along a partial arrow $Dj\to Pj$, the same equation recovers $D(Dj)$ from $D(Pj)$. Working backwards recovers $D|_K$. Finally $H D^2 a=D Pa$ for $a\in K$ gives $D(Da)$ because $Pa\in J\cup K$. These are all arrows out of $I$.

Thus this broader family has at most $3^{3k}$ rigid solutions on any fixed named $P,H$, including the cost of all possible bank masks. The factorial gain proved above is in inequivalent joint actions with varying pure pair.

## A factorial stock at prescribed sublinear genus

Take $k\ge2$, set $q=1$, and fix $p$ as the numerical successor. Here $t$ can be an arbitrary permutation on the $k$ indices. The earlier requirement that $t$ be full was only a convenient way to guarantee transitivity. Indeed $\langle P,D\rangle$ already contains every $K$ site in one orbit: along the comparison path $Dj\to Pj$, its endpoints are in the same orbit. The $D$ bijections then reach both other banks. The orbit-potential proof gives transitivity of $\langle P,H\rangle$ again.

For $2\le j\le k$, let $t$ be any $j$-cycle supported on one fixed set of $j$ indices. The relative group is trivial and the genus of the connected pure $(s,B)$ rotation is exactly
$$
                 k-c(t)=j-1 .
$$
This follows by substituting $q=1$, $h=t^{-1}$ in the three cycle counts, including the two-cycle decrease at the target switch.

There are at least $(j-1)!/[13(k+1)]$ nonisomorphic actions at these parameters. Before the switch $P_0$ has a full $2k$-cycle on $J\cup K$, since $P_0^2$ acts as $p$ on $J$. The switch leaves a $(2k-1)$-cycle and fixes $c$ as well as $I$. Given abstract $P,D$, choose $c$ among these $k+1$ fixed sites. The rest give $I$, and $D$ then gives $J,K$. The unique $J$ target of a $J$ row identifies $b$, so the switch can be reversed. The full $p$-clock and this origin identify all $k$ indices, recovering $t$. At most thirteen choices of the coarse chart were needed to read $P,D$. This proves the count without an exponential loss.

In particular $j=\lceil k\log^*k/\log k\rceil$ gives $\log(\#\text{actions})\ge(1-o(1))k\log^*k$ while the pure rotation genus is $o(k)$. The data causing the entire genus are confined to one permutation of $j$ specified sites. This remains a count of relative actions.
