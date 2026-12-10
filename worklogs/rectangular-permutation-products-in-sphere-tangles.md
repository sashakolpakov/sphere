# Independent row and column permutations in a single ball

Let $t_m(\pi)$ be the minimum tetrahedron count of a ball containing disjoint proper polygonal strands that realize $\pi$ between two ordered banks of $m$ sites. Use one fixed triangulated boundary for each $m$. Take a circle with consecutive source and target banks, reading the target bank backwards around the circle, and triangulate its two complementary disks as fans. Distinguish the starts and the two banks with finitely many roles. A bounded subdivision handles $m=1$. The strands are subcomplexes and their knot types are free. Standardizing the boundary of a supplied material tangle costs at most a constant times its size plus $m$. In the inequalities below the individual minima already use the fixed boundary. [Relative ball conventions](one-normalized-quarter-row-and-registered-matching-cost.md#input-and-the-distinction-between-a-matching-and-its-knotting)

There is an absolute $C$ with the following property. Index $n=ab$ sites by $(i,j)$ in ordinary row-major order. Take arbitrary $\alpha_i\in S_b$ in the $a$ rows and $\beta_j\in S_a$ in the $b$ columns. Their composite is

$$
\pi(i,j)=\bigl(\beta_{\alpha_i(j)}(i),\ \alpha_i(j)\bigr).
$$

All $(b!)^a(a!)^b$ choices give distinct permutations, and

$$
t_{ab}(\pi)\ \le\ Cab+\sum_{i=1}^a t_b(\alpha_i)+\sum_{j=1}^b t_a(\beta_j). \tag{1}
$$

The coefficient of each supplied tangle size is **one**. From an input and its output one reads the intermediate position as (input row, output column). This recovers every row and column move. The image consists exactly of those permutations with one input from each row landing in each output column. For $a=b=q$ the image fraction is $(q!)^{2q}/(q^2)!=\exp(-q^2+O(q\log q))$. Thus independent subfamilies occupying fractions $u,v$ of $S_q$ in the two sets of rooms give exactly that image fraction times $u^q v^q$ of $S_{q^2}$, at the sum of the chosen budgets plus $Cq^2$.

## The relative construction

Use $a$ by $b$ cubical cells in one slab of a three-ball. Place three disjoint path systems in the slab, one path per row, one per column and a single path visiting all positions in row-major order. Use different heights for the three systems. The global path can return along a parallel empty track at the end of each row to start the next one. This costs $O(ab)$ and keeps both the order and the number of tracks per cell fixed. Extend the slab across its exterior by a ball, giving a sphere at linear cost.

Reserve two terminal sites at every visit of a path to a cell. Take disjoint small tube neighbourhoods of all the paths, including their end caps. They are balls. Each has a boundary circle through its terminals in two banks, along one side of the path and back along the other. In the remaining part of each cell insert three disjoint stubs. They join the global input to the row input, the row output to the column input, and the column output to the global output. This is a fixed finite local routing problem. More explicitly, reserve distinct points on the tube cross-sections at the two banks, extend them by short radial segments, and connect the three pairs by polygonal arcs missing the other spines and each other in the cell. Finite paths and arcs in a three-ball admit such choices by general position. Take tube radii sufficiently small before relative triangulation. Fix the locations of tracks on shared cell faces once. End cells, turns and unused faces give finitely many further templates. The entire arrangement has $O(ab)$ tetrahedra.

Remove the interiors of the global, row and column balls. The complement of the global ball in the sphere is a ball by PL Schoenflies. The row and column balls are holes in this ambient ball. Their boundary circles have exactly the required site orders. Attach collars to make every boundary the designated triangulation, including the global boundary. To price a collar, match the marked sites along the two equators using a triangulated annulus of linear size, allowing different numbers of unmarked subdivisions. On each side the two disk caps and the appropriate annular strip bound a disk prism. Cone its boundary to an interior vertex. The equatorial annulus contains the parallel terminal connections. This uses linear size in the two boundary meshes and changes the shell alone. Total boundary size is $O(ab)$ because every spatial path has bounded cross-section and total length $O(ab)$. Insert each supplied ball along its literal boundary chart. The stubs concatenate its strands into the displayed composite. This proves (1), including the additive cost in a repeated construction.

There is also a shell for direct sums on disjoint consecutive blocks, with cost at most $C\sum_i n_i$ in addition to the supplied balls of sizes $n_i$ in letters. Place these balls along one global path, with two parallel banks of stubs from each block of the global bank to the matching block ball. The paths make disjoint visits in their block order. The same collars give the fixed boundary, with coefficient one on all supplied tetrahedron counts. Increase the single constant $C$ to cover both shells.

## Sparse choices survive composition

On $n=b^h$ addresses change each of the $h$ digits once, in order. A move on a digit uses an independent element of a library $A\subset S_b$ for each fixed choice of the other $h-1$ digits. From an input and its output, the address after pass $i$ has the first $i$ output digits and the remaining input digits. All $hn/b$ choices can be decoded. Equation (1), splitting off one digit at a time, gives total shell cost at most $Cn(h-1)$ plus the sum of the actual library costs. At the induction step take the first digit as the row index if it moves last. Reading the coordinate sequence in the other direction gives the same assertion for the prescribed pass order.

For binary addresses there are $nh/2$ independently visible switches. Even exactly $\ell$ active switches give $\binom{nh/2}{\ell}$ different terminal permutations. Switches in different passes may act on a common address. In particular $\ell=n$ gives $\log(\#)=n\log h+O(n)$ as $h$ tends to infinity. A realization of a fixed positive fraction of these endpoints with $o(n\log h)$ tetrahedra would suffice for superexponential sphere growth.

### A mesh for the active switches

The sparse case has a cheaper geometric implementation than the full array of rooms. Let $\ell_j$ count active switches in pass $j$ and, for $\ell>0$, put $p_j=\ell_j/\ell$. Every choice has a registered endpoint tangle of size

$$
O\bigl(n+\ell+\ell H(p)\bigr)\ \le\ O\bigl(n+\ell\log(h+1)\bigr). \tag{4}
$$

Make one slot for each end of each active switch. Order the $2\ell$ slots by *wire address*, and within an address by increasing pass. Pair the two slots belonging to each switch. There is an actual ball tangle for these pairs at cost $O(\ell+\ell H(p))$. To construct it, first stably partition the slots into pass classes. Use a binary prefix tree on the nonempty classes with code lengths at most $\lceil-\log_2 p_j\rceil+1$. At each node use a linear-cost stable binary partition of its list, in the child interval inherited from the previous partition. Only the order within a final class matters. The untouched strands outside a child interval use the surrounding parent shell. Equivalently, substitute the two ordered child balls into consecutive output ports of the parent's relative partition tangle, paying for the actual list at that node. The sum of all visited list lengths is $O(\ell+\ell H(p))$. The binary partition is the two-bundle ball construction with an actual ordered rim. [Stable binary partitions and one-coordinate pairing](matching-conjugator-cost.md#one-bit-involutions)

Within a single pass $j$, the surviving list is still in address order. Within each binary address interval of length $2^{j+1}$, with bits indexed from zero, the selected addresses in its low half and high half have exactly the same suffixes, in the same order. One stable interleaving in each nonempty interval therefore puts the partners next to each other. The aggregate cost is linear in that pass's list size. Join adjacent partners by disjoint boundary caps to get matching arcs on the original slots.

Replace each matched arc by two parallel passages in its private tube. At its two ends $x,y$ use distinct before and after feet, joining before-$x$ to after-$y$ and before-$y$ to after-$x$. These are fixed local endpoint patches. Along each address block join each after foot to the before foot at the next pass, in a collar of the ordered rim. The first and last feet connect to the external input and output for that address. An empty address block uses a single through strand. All these connections stay in their own consecutive blocks and have bounded load. Expose the external inputs in address order and the outputs in reverse boundary order on a return track, or use one stable binary separation of the two banks. Cabling, these collars and boundary standardization cost $O(n+\ell)$ in addition to a constant times the supplied matching mesh. Following a strand encounters strictly increasing pass numbers after every crossing, so the concatenations give exactly the required $n$ proper arcs. This proves (4) for general switch supports.

At $\ell=n$ the resulting host bound is $O(n\log\log n)$ for all $\binom{nh/2}{n}$ endpoints. A sublogarithmic gain over the pass-grouping cost for sufficiently many of these matchings is still needed. The only connectivity to realize within the ball of active slots is the pairing of equal-suffix partners in their respective pass classes. The connections along each wire are already paid linearly.

## A limit for the weighted count at every size

For $\lambda\ge0$ set $Z_m(\lambda)=\sum_{\pi\in S_m}\exp(-\lambda t_m(\pi))$. Every summand is positive. By injectivity and (1),

$$
Z_{ab}(\lambda)\ \ge\ e^{-\lambda C ab}\, Z_b(\lambda)^a Z_a(\lambda)^b.
$$

In particular the following ordinary limit exists and equals a supremum over finite alphabets:

$$
\Phi(\lambda)=\lim_{n\to\infty}\frac{\log Z_n(\lambda)}{n\log n}
 =\sup_{b\ge2}\frac{b^{-1}\log Z_b(\lambda)-C\lambda}{\log b}. \tag{2}
$$

Indeed $u_n=n^{-1}\log Z_n-C\lambda$ satisfies $u_{ab}\ge u_a+u_b$. For each fixed $b$, iteration gives $u_{b^i}\ge i u_b$ for $i\ge1$. To handle every integer $n$, write $n=\sum d_i b^i$ in base $b$ and take independent direct sums on $d_i$ blocks of length $b^i$. The direct-sum shell costs $O(n)$ only once. The at most $b-1$ singleton blocks have bounded cost for fixed $b,\lambda$. Writing $h=\lfloor\log_b n\rfloor$, we have

$$
0\le nh-\sum_i i d_i b^i
\le (b-1)b^h\sum_{j\ge0}j b^{-j}=O_b(n).
$$

This gives $\liminf \log Z_n/(n\log n)\ge u_b/\log b$ for every $b$. The limsup is at most the right side of (2) because $C\lambda/\log n$ tends to zero. The identity has a linear-size host and $Z_n\le n!$, so $0\le\Phi(\lambda)\le1$. In particular, a single finite library with $Z_b(\lambda)>e^{C\lambda b}$ already gives a strictly positive $n\log n$ coefficient for this weighted count at **all** sufficiently large degrees.

## The transfer to unlabelled spheres

Let $S_j$ count unlabelled generalized triangulations of $S^3$ with $j$ tetrahedra, and let $g=\limsup_j j^{-1}\log S_j$. For absolute $D,C$ there is a lower bound for every probability distribution $\nu$ on any finite $S_b$:

$$
g\ \ge\ \frac{H(\nu)}{D\bigl(\mathbb E_\nu t_b+Cb\bigr)}. \tag{3}
$$

Use the $hn/b$ independent choices just proved, with integer frequencies approximating $\nu$. For fixed $b$ and $h\to\infty$ the multinomial count has logarithm $(hn/b)(H(\nu)-o(1))$. The ball budget is at most $(hn/b)(\mathbb E_\nu t_b+Cb+o(1))$. A registered ball gives a spatial cubic graph with numerical rim by the linear-cost bank conversion. Padded normalization to three full returns increases the degree from $n$ by $O(1)$, loses at most $\exp(O(n))$ readings, and costs a constant times the supplied budget plus $O(n)$. The symmetric marker and connected marked handlebody then give an unlabelled sphere of size at most $D$ times the ball budget plus $O(n)$. On a $j$-tetrahedron sphere the inverse loses at most $j\exp(O(n))$ including normalization. Summing over sizes and selecting one $j$ adds $O(\log(nh))$ to the logarithmic loss for fixed $b,\nu$. After division by $hn/b$ all these inverse losses vanish. For $H(\nu)>0$ the selected sizes tend to infinity. [Bank conversion](local-adjacent-pair-normalization-and-permutation-fibres.md) · [Normalization, marker and unmarked inverse](three-full-returns-at-nearly-the-original-schreier-degree.md#the-fraction-needed-for-a-sphere-lower-bound)

In particular a library $A$ with cost at most $t$ gives $g\ge\log|A|/[D(t+Cb)]$. More generally choose $\nu(\pi)=e^{-\lambda t_b(\pi)}/Z_b(\lambda)$. Its entropy is $\lambda\mathbb E_\nu t_b+\log Z_b(\lambda)$. Equations (2) and (3) show that $\Phi(\lambda)>0$ implies $g\ge\lambda/D$.

Conversely, if $g=\infty$, the Euler matching record and adjacent-pair normalization send all size-$N$ spheres to permutations at $b=4N+1$ with $t_b=O(b)$, losing at most $\exp(O(b))$ records. For every fixed $\lambda$ this gives some $b$ with $\log Z_b(\lambda)>C\lambda b$. Hence **superexponential sphere growth is equivalent to $\Phi(\lambda)>0$ for every finite $\lambda>0$**. The implication holds even for a lower bound that exceeds exponential by an arbitrarily slowly diverging factor in the exponent per tetrahedron. Establishing positivity for unbounded $\lambda$ remains open. [Euler record](four-site-euler-records-in-one-boundary-matchings.md) · [Adjacent-pair fibres and registered ball charts](local-adjacent-pair-normalization-and-permutation-fibres.md)

The independent verifier enumerates all 720 permutations on the $2$ by $3$ rectangle and recovers exactly the 288 products. On the binary three-dimensional cube it checks all 40,320 permutations, finds exactly 4,096 endpoints and recovers the binomial weight distribution of the twelve switches. These tests exercise the inverse and counts. The mesh bounds use the relative ball construction above. [Exhaustive verifier](verify_rectangular_permutation_products.py)
