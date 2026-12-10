# Three full returns in a spatial cubic graph at nearly the original degree

Fix $\gamma=(1\,\cdots\,L)$, with $L\ge5$ odd and coprime to three. Let
\[
 \mathcal U_L=\{b:\ b\text{ and }\gamma^{-1}b\text{ are both }L\text{-cycles}\}.
\]
The bipartite cubic graph $G(\gamma,b)$ has the three named edges from $B_i$ to $A_i,A_{\gamma i},A_{b i}$. All three bicoloured subgraphs are Hamiltonian circles. The population is exactly $2(L-1)!/(L+1)$ because $b$ corresponds to the long-cycle factorization $\gamma=b(\gamma^{-1}b)^{-1}$. [Cangelmi, Theorem 3](https://kam.mff.cuni.cz/~ksemweb/clanky/Cangelmi-permutations_factorizations.pdf)

Every spatially hosted permutation on $m$ sites can be moved into this population at $m\le L\le m+4$, at linear cost in the supplied host size plus $m$. At fixed $m$ the same output has at most $L2^L$ inputs. A further three sites give two full cycles on $d=L+3$ letters which generate $S_d$. Their difference consists of one $L$-cycle and one 3-cycle. Distinct members of $\mathcal U_L$ give distinct unrooted named actions, point-stabilizer conjugacy classes and normal kernels. All these statements use graph subdivisions embedded in triangulated spheres and allow arbitrary knotting.

In graph terminology the three colours form a perfect 1-factorization, so these are bipartite Kotzig graphs with a specified colouring and root. In the terminology of coloured triangulations they are contracted cubic graphs for the orientable surface of genus $(L-1)/2$. The genus follows by treating the three bicoloured circles as faces, giving Euler characteristic $2L-3L+3=3-L$. Known cut-and-glue moves classify these abstract surfaces. The host budget here charges the surrounding triangulated three-sphere. [Perfect 1-factorizations of cubic graphs](https://iris.univr.it/handle/11562/927936) · [Basak, contracted 3-regular coloured graphs](https://arxiv.org/abs/1602.07400)

## Two operations along material circles

Use composition from right to left. Pad the data permutation $\sigma$ by fixed points and extend the numerical rim successively, taking the least admissible $L\ge\max(5,m)$. A bounded patch in a rim gap inserts each fixed site as two new vertices with parallel identity and data edges.

Write each cycle of the padded $\sigma$ with its minimum first and order these blocks by decreasing minima. Flatten them into the word $w$ and use $w$ as the cyclic order of a permutation $\beta$. Equivalently, left-multiply $\sigma$ by the cyclic permutation of its minima in decreasing numerical order. This redirects the last input of each block to the first member of the next. Choosing a start in the resulting full cycle gives a linear word whose successive record minima recover the blocks. The map from all permutations of $L$ sites to full cycles is exactly $L$-to-one. Restricting the domain by the padding preserves the fibre bound $L$.

In the host, the identity and numerical successor edges form a circle containing the targets $A_i$ in cyclic numerical order. At each selected target send its incoming data edge along a parallel copy of the reverse rim interval ending at the next selected target. These intervals have disjoint interiors and cover the rim once if there is more than one selected site. For a single site leave the data edge in place. Each rim edge carries at most one added track, and the joins in each vertex ball have boundedly many ports. Local 3-dimensional patches realize the joins with disjoint interiors. These patches charge each incidence of a supplied subdivision boundedly often. The new graph therefore has a sphere host of size $O(t+m)$ whenever the input has a $t$-tetrahedron host.

For the second operation put $\delta=\gamma^{-1}\beta$ and take one representative from each of its $f$ cycles, forming $X$. For example take the numerical minima. The two full cycles have the same sign, so $\delta$ is even. Since $L$ is odd, its cycle count $f$ is odd. Set $Y=\gamma X$ and let $c$ be the first return of $\beta$ to $Y$, extended by the identity on the complement. Put $b=c\beta$. Then $\gamma^{-1}b=(\gamma^{-1}c\gamma)\delta$ joins all $f$ cycles of $\delta$ into one because the left factor cycles exactly their representatives. On $Y$ the first return of $b$ is $c^2$: follow the original $\beta$ interval to its next target and apply $c$ there. Every orbit meets $Y$ and $\gcd(f,2)=1$, so $b$ is still full. Use the actual identity-and-$\beta$ circle for this forward reconnection. An incoming data edge may itself lie on the rim used for the new passage. Its tube then carries at most two tracks, one for the original passage and one for the extra interval. Bounded local patches distinguish every physical germ of parallel edges. This costs $O(t+m)$.

Given $b$ and $Y$, recover $c$ on $Y$ by taking the $(f+1)/2$ power of the first return of $b$. Thus $\beta=c^{-1}b$ is unique. At prescribed $f$ the number of possible records is at most $\binom Lf$, and without prescribing $f$ at most $2^L$. The two operations together have at most $L2^L$ input permutations per output, uniformly in host size. The reverse shift also admits a bounded-load geometric route. The full cycle $\gamma^{-1}b$ encounters $X$ in the order of $\gamma^{-1}c\gamma$. On the $\gamma,b$ bicoloured circle the $A$-targets in $Y$ therefore occur in $c$-order. Reverse intervals of this circle implement $c^{-1}$ with at most one extra track per edge.

## A three-site marker for full symmetric monodromy

Prepare three new letters $u,v,w$ with $\alpha=(u\,v\,w)$ and choose the old origin $x=1$. Splice both successors with the same left transposition:
\[
 \Gamma=(x\,u)(\gamma\sqcup\alpha),\qquad
 B=(x\,u)(b\sqcup\alpha^{-1}).
\]
Both become full cycles. Their difference is exactly
\[
       \Gamma^{-1}B=(\gamma^{-1}b)\sqcup\alpha .
\]
Its $L$th power singles out the three consecutive $\Gamma$-sites $u,v,w$. The $\Gamma$-translates of the resulting 3-cycle generate $A_d$, since consecutive 3-cycles generate the alternating group. The full $d$-cycle $\Gamma$ is odd. Hence $\langle\Gamma,B\rangle=S_d$. The splice replaces boundedly many incoming edge germs at $A_x$ and a disjoint three-site chart installed in its vertex ball. Its cost is linear in the actual chart at that port, already included in the host budget.

The marker support determines $u$ as the site with predecessor outside the support, and $x=\Gamma(w)$. Deleting the marker sites from both cycles recovers $\gamma,b$ with the original origin. Unbased isomorphism of the named $F_2$-actions therefore forces equality of the data, so the point stabilizers give distinct conjugacy classes. Equal normal kernels would induce an automorphism of $S_d$ intertwining both surjections. Here $d\ge8$, so that automorphism is inner, yielding the same unbased action. This counts each member of $\mathcal U_L$ once. A four-site variant gives alternating monodromy: use $(u\,v\,w\,z)$ and $(u\,v\,w\,z)(u\,v\,w)$ as the two tag cycles. Their difference is $(u\,v\,w)$, the fourth site is fixed by the difference, and the new degree $L+4$ is odd. Both generators are even and the same consecutive-triple argument gives $A_{L+4}$.

The [permutation verifier](verify_full_cycle_monodromy_weld.py) exhausts 46,234 full second cycles through nine sites with the first cycle fixed. It checks both parities of the first-return calculation, the subset inverse, the track load and the symmetric marker. For padding already full cycles it uses the equivalent common splice before $x$ in both cycles, which adds a fixed point to their difference. These finite checks exercise the algebra; the spatial cost is established by the tube construction above.

## The fraction needed for a sphere lower bound

Let $u_L(t)$ be the fraction of the uniform population $\mathcal U_L$ having an actual spatial host of size at most $t$. For absolute constants,
\[
 \sum_{j\le C(L+t)} S_j\ \ge\
  \frac{2(L-1)!}{L+1}\,\frac{u_L(t)}{(L+t)\exp(O(L))}.                 \tag{1}
\]
Each tagged graph has the [two-strip sphere construction](two-bridge-ports-and-doubled-cyclic-graph-hosts.md). Its connected marked handlebody has $O(L)$ tetrahedra and recovers the input cycles. Keep that coarse subcomplex intact, using the collar in the [connected-subcomplex inverse](symmetric-monodromy-on-the-one-face-chord-sector.md#a-fraction-of-the-factorial-population-after-forgetting-the-marks). A $j$-tetrahedron sphere permits at most $j\exp(O(L))$ such readings. This preserves the leading factorial term for unmarked sphere outputs.

At linear host size, $L\,u_L(KL)^{1/L}$ unbounded for some constant $K$ is sufficient and necessary for superexponential $S^3$ growth. For necessity encode a sphere by its [rooted matching on $2m$ sites with $m=4N+1$](four-site-euler-records-in-one-boundary-matchings.md), in a material ball of size $O(N)$. Pair adjacent rim sites into fixed blocks. The input matching and the fixed pairs form alternating circuits. Orient each circuit canonically and swap the two sites within each block if required, obtaining an alternating permutation matching. The input is recovered from the permutation and at most one bit per block. Numbering the alternating circle as $A_1,B_1,\ldots,A_m,B_m$ gives $G(\gamma,\sigma)$ in $O(N)$ tetrahedra, using an inverse permutation if the outgoing role is $A$. The two operations above then give at least $S_N/\exp(O(N))$ cheaply hosted members of $\mathcal U_L$. Use the exact population and Stirling's formula. For sufficiency use (1), selecting one exact size from the sum. At sublogarithmic overhead, $u_L(t)\ge L^{-(1-\epsilon)L}$ for fixed $\epsilon>0$ and $t=o(L\log L)$ also suffices. [Local swap and exact fibre count](local-adjacent-pair-normalization-and-permutation-fibres.md) · [All-size growth transfer](../sphere-filling-growth.md#existence-of-the-limit)

## Transfer of moderately rare probabilities

For uniform rooted chord matchings before imposing the third long return, the adjacent-pair normalization has exact fibre $2^{L-c(\sigma)}$, where $c(\sigma)$ counts its alternating components. Composing it with the degree-preserving word construction above compares the cheap fractions for uniform matchings and uniform full permutations in **both** directions with only an $O(\sqrt L)$ factor, after a constant host-size rescaling. The sharp fibre estimates are proved in the [local normalization](local-adjacent-pair-normalization-and-permutation-fibres.md). The maximum-first convention in that note and the minimum-first convention here are related by reversing numerical labels.

Write $a_L(t)$ for the fraction of all full cycles $\beta$ whose $G(\gamma,\beta)$ has a $t$-tetrahedron sphere host. For each fixed $c>0$, if $a_L(t)\ge e^{-cL}$ then
\[
 u_L(C(t+L))\ \ge\ a_L(t)\,
              \exp\!\left(-O_c\!\left(\frac{L\log\log L}{\log L}\right)\right).
\]
For $a_L(t)\ge L^{-c}$ the loss here can be replaced by $\exp(-O_c(\log^2 L))$. These estimates apply to an arbitrary set of input cycles of the stated mass. No independence of cheap hosting and cycle structure is assumed.

Indeed, before conditioning an arbitrary uniform permutation $\beta$ to be full, $\gamma^{-1}\beta$ is uniform as well. For its cycle count $F$, the insertion recurrence for permutations gives $\mathbb E(1+z)^F=\prod_{i=1}^L(1+z/i)$. Taking the coefficient of $z^j$ yields $\Pr(F\ge j)\le \mathbb E\binom Fj\le (eH_L/j)^j$, where $H_L=\sum_{i=1}^L1/i$. Conditioning on $\beta$ full costs a factor $L$. With $j=\lceil D L/\log L\rceil$ and $D>2c+2$, the exceptional probability is less than $a_L(t)/2$ for all sufficiently large $L$. In the polynomial case take $j=\lceil D_c\log L\rceil$ for $D_c$ sufficiently large. On the surviving inputs the inverse needs only one of $\sum_{i<j}\binom Li$ subsets. Divide the number of good inputs by this bound and then by $|\mathcal U_L|$. This gives both estimates. For arbitrary rarer events the uniform $2^L$ inverse still applies.

For fixed-boundary permutation balls a further construction compares even arbitrarily rare fractions at the original odd degree, with additive $O(L)$ cost on the supplied ball and logarithmic loss $O(L^{3/4}\log L)$. With $O(L^{3/4})$ additional sites it records every input injectively. [Same-degree comparison and injection](same-degree-three-return-fractions.md)

## Expansion in the uniform population

All but an $O(L^{-9})$ fraction of this population have a uniform positive edge-expansion constant on their natural Schreier graph. Count undirected edges of each generator cycle with multiplicity. Before imposing the one-face condition, $b$ is a uniform full cycle. For a size $s\le L/2$, write $A_s$ for the number of $s$-sets with at most $hs$ boundary edges on the numerical circle, taking $h=1/256$. The set of boundary edges and a starting colour determine its vertex partition, so
\[
 A_s\ \le\ 2(1+hs)(eL/(hs))^{hs}.
\]
For $hs<2$ there are none. By permutation symmetry, the probability of any $s$-set with boundary at most $hs$ on both circles is at most $A_s^2/\binom Ls$. The binomial lower bound $(L/s)^s$ gives at most
\[
 4(1+hs)^2 \bigl((e/h)^{2h}(s/L)^{1-2h}\bigr)^s
 \ \le\ 4(1+hs)^2(s/L)^{0.9s}.
\]
The last inequality holds on $s/L\le1/2$ with the stated $h$. For $512\le s\le\sqrt L$ the sum is $O(L^{-10})$, and the remaining terms are exponentially small in $\sqrt L$. Failure of $h$-expansion for the union requires one of these sets. Conditioning on $\gamma^{-1}b$ full multiplies the bound by at most $(L+1)/2$. Adding the consecutive marker preserves a positive absolute expansion constant: contract its three sites with $x$, using the consecutive $\Gamma$ path to keep this four-site part connected. All old generator edges survive in the quotient, up to the added loops, and every part has size at most four.

The expansion estimate concerns the full sampling population. A joint estimate is needed to infer expansion in a particular rare cheap-host event from this probability. The universal routing bound supplies hosts for the full population at $O(L\log L)$ tetrahedra. A large enough fraction at smaller cost remains unproved. [Generic permutation route](entropy-priced-recursive-merging-of-registered-tangle-banks.md)

## A constructive fraction which is simultaneously cheap and expanding

Let $k\ge2$ be fixed. There are arbitrarily large admissible $L$ such that, simultaneously for all integers $1\le b\le (k-1)n$ with $L=kn+O(1)$, at least
\[
                \exp\bigl((1-1/k)L\log b-O_k(L)\bigr)                 \tag{2}
\]
different members of $\mathcal U_L$ have edge expansion at least $h_k>0$ and a sphere host of size $O_k(L\log(2+b))$. Thus the fraction of the full population with **both** properties is at least
\[
                  e^{-O_k(L)}\left(\frac{b^{1-1/k}}{L}\right)^L .
\]
The exponent $1-1/k$ can be chosen as close to one as desired with $k$ fixed. At the displayed cost (2) still gives only exponential growth in the tetrahedron budget.

For the construction, take a sequence of fixed pairs $(\gamma_n,\pi_n)$ on $n$ letters whose undirected two-generator graphs have uniform expansion and whose bipartite cubic graphs have $O(n)$-tetrahedron sphere hosts. Here and below the generator graph is the union of the two generators' edge sets; neither individual cycle needs an expansion estimate. Such pairs are obtained from the [two-cycle encoding](alternating-two-full-cycle-actions-with-sparse-sphere-hosts.md) and its [material cubic host](exact-sectors-of-the-doubled-two-strip-roots.md#a-linear-genus-sector-already-carries-the-full-sphere-problem), applied to [sphere seeds with expanding duals](expanding-sphere-enrichment.md). If expansion is stated with the relative generator instead of the second generator, the two generating sets express each other by words of length at most two. Every generator edge then uses a path of bounded congestion, since the words act as permutations. Number the letters in $\gamma_n$-order.

Put $m=kn$ and retain the $n$ old letters as anchors spaced $k$ apart on a new numerical circle. On the anchors use $\pi_n$. Partition the remaining $v=(k-1)n$ letters in their own increasing order into groups of size $b$, with one final remainder $r<b$. On each group choose an arbitrary permutation independently. These permutations on disjoint sets, together with $\pi_n$, define the single data permutation $\sigma$. The exact number of choices is $(b!)^{\lfloor v/b\rfloor}r!$ for $1\le b\le v$. Its logarithm is $v\log b-O(v)$, including the remainder because $r\log(b/r)\le b/e$.

Here one can merge the two spatial hosts without routing the independent permutations through the anchor graph. Turn the anchor rim with its matching chords into a proper ball tangle by removing a neighbourhood of the rim with one gap opened; its path visits all terminals in order. The complementary ball and the ordered frontier have linear size. The other bank has a ball tangle for its matching in the order $A_i,B_i$ on its own subset. Make one generic permutation port per group, interleave its two lists with an inverse stable partition and concatenate the group balls at rim gaps. The sum of these costs is $O(v\log(2+b))$. Insert the dormant rim sites in each of the two balls in a fresh boundary collar. Glue the balls on opposite sides of the full common rim, interpolating the two hemisphere disk meshes at linear cost. Their arcs have disjoint interiors and recover exactly the two restrictions of $\sigma$. This gives a sphere host of $G(\gamma_m,\sigma)$ of size $O(m\log(2+b))$. [Opening a spatial rim](../edge-partition-forest-routing.md) · [The two actual matching balls and their common boundary](two-bank-matching-hosts-without-a-ribbon-cap.md)

The sheet graph on $m$ letters expands uniformly for fixed $k$ for every choice of the internal permutations. Contract the $k$-site consecutive path beginning at each anchor. The quotient contains both original anchor generators and its parts have size $k$. The standard cut estimate applies: for the smaller shore $S$, write $p$ for the number of split parts. At least $p$ edges cross inside them. If $p$ is small compared with $|S|/k$, both shores contain at least $|S|/k-p$ whole parts. Round all split parts to one side, apply expansion in the anchor graph, and subtract at most $4p$ for the rounded anchor incidences. This gives a positive lower bound depending only on $k$ and the anchor expansion. Padding by at most four sites uses the same bounded-part argument.

Both cycle reconnections preserve a positive edge-expansion constant on the sheet graph. To see this, route every old edge through the new graph, on the same vertex set. The unchanged $\gamma$ edges use themselves. For the first reconnection undo the shift of minima along the numerical circle. For the second use the reverse intervals of the new $\gamma,b$ circle as proved above. In the bipartite description each data edge has one initial data passage plus at most one of the intervals. Their internal edges have bounded total load since the intervals partition one circle. Contracting identity edges gives walks on the sheet graph with bounded congestion on the remaining edges, independent of their lengths. Thus each old cut edge charges a new cut edge with bounded multiplicity. The same argument in the forward direction compares the expansion constants both ways. After the second reconnection divide the original permutation count by at most $L2^L$ and use $m=L-O(1)$. This proves (2). Tagging the outputs gives the same count of expanding full-symmetric actions, with the unmarked sphere estimate (1).

The same preservation gives the linear-size necessity statement even if one requires a positive expansion constant. First apply the [expanding-dual enrichment](expanding-sphere-enrichment.md) to an unbounded-rate sphere family, then use its two-cycle encoding above, which preserves the input record and expansion. Apply the two reconnections and the marker. The constant size factors, exact-size choices and exponential inverse bounds preserve any unbounded logarithmic count per site. Conversely the expanding subfamily is included in (1).

An independent permutation can prescribe the order in which the old return cycles are joined. Counting every possible marked representative on each return gives a positive product of two cheap-host fractions, with loss at most $f+1$ at $f$ return cycles. [Return-cycle composition and its polynomial density loss](positive-sum-over-return-cycles-for-sphere-hosts.md#marking-one-site-per-return-cycle-brings-the-loss-down-to-a-polynomial)
