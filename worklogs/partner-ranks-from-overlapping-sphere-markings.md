# Reading partner ranks from overlapping sphere markings

A marking can give a different ordering of the target bank for each source. The inverse can use the ranks of true partners even when it cannot tell which sites have a correct first choice.

Suppose a sphere with a fixed finite palette determines two ordered banks of $j$ sites and one weak ordering of the targets at each source. For target $t$ at source $i$, let $r(i,t)$ be the number of targets ranked at least as highly as $t$, counting every tie. For an input permutation π define its score on this sphere by

\[
 Q(\pi)=\sum_{i=1}^j\log\frac{j}{r(i,\pi(i))}.
\]

For any fixed sphere and $0<\theta<1$, the fraction of the $j!$ inputs with score at least $s$ is at most

\[
 \exp\!\left(j\log\frac{e}{1-\theta}-\theta s\right).                 \tag{1}
\]

Indeed break ties arbitrarily. The target in sorted position $k$ has upper rank at least $k$, so the sum of $(j/r)^\theta$ in any row is at most $j^\theta\sum_{k=1}^j k^{-\theta}\le j/(1-\theta)$. In the product of the row sums retain just the terms using distinct columns. These include all permutations, each with weight $e^{\theta Q}$. Divide by $j!\ge(j/e)^j$ and apply the elementary exponential moment inequality. No independence of the rows of a random permutation is used.

Consequently, if at least $j!e^{-L}$ inputs each give some marked sphere of size at most $N$ with score at least $s$, the logarithmic count of **unmarked** spheres at one size at most $N$ is at least

\[
             \theta s-L-O_\theta(j+N)-\log N.                          \tag{2}
\]

There are only exponentially many finite-palette markings per unmarked sphere. A free choice of bank names or target rankings beyond what that marking determines would need its own multiplicity allowance. With $N=O(j)$ and $L=O(j)$, a mean score of order $\Omega(\log^*j)$ therefore retains the proposed iterated logarithm. When this holds on all sufficiently large powers of two, the [flagged sphere word padding](marking-budget-for-iterated-log-sphere-growth.md) gives the bound at every sufficiently large output size.

One geometric reading orders targets by distance in any subgraph that the marked sphere determines. Unreachable targets are tied at infinity. Many sources can share a hub or the entire rest of a path, including when their true target partners differ. The number of *targets* in a distance ball controls the score even at high-valence vertices. For a maximum-degree Δ graph with fixed Δ ≥ 3, a target at finite distance $d$ has rank at most \(\min(j,C_\Delta(\Delta-1)^d)\), by counting nonbacktracking paths. Thus an aggregate positive distance saving

\[
     \sum_i\big(\log_{\Delta-1}j-d(i,\pi(i))\big)_+
\]

of order $\Omega(j\log^*j)$ suffices under the same population and size hypotheses. Set the summand to zero at infinite distance. Only the output graph and its banks are read. The paths and their orders at a junction are never encoded. Ranks should be computed on the decoded graph if the palette is subsequently removed by subdivision.

A version allowing a large set of tied candidates needs only the *total* number of list entries. Let the lists on a fixed sphere contain at most $jw$ source-target incidences in all. The fraction of permutations hitting at least $k$ lists is at most $w^k/k!$. To prove this, count all subsets of $k$ hit rows. For a particular subset with lengths $a_i$, the expected indicator is at most \(\prod a_i/(j)_k\), since column repetitions cannot give a permutation restriction. The elementary symmetric sum of order $k$ is at most \(\binom jk w^k\). Replacing a pair of lengths by their mean preserves their sum and can only increase their product, hence the symmetric sum is maximized at equal lengths. Divide by $(j)_k$. In particular at linear size it suffices to hit \(k\asymp j\log^*j/\log j\) unspecified lists even with average length \(w\le j^{1-\epsilon}\) for fixed \(\epsilon>0\), on a population of at least \(j!e^{-O(j)}\).

## Using only unnamed hubs

Take $j=pb$ and use the given consecutive equal blocks of the *input* permutation to form its matrix $M$ of contact counts. Suppose the sphere singles out just $p$ source hubs, $p$ target hubs, and a weak ordering of target hubs from each source hub. The hubs have no individual names and the sphere need not carry fine terminal sites. Write $r_{uv}$ for the upper rank of a target hub relative to a source hub. For a proposed naming of the hubs, repeat row $u$ on every input in block $u$, giving all targets of block $v$ the same preference. The upper rank on the fine sites is exactly $b r_{uv}$. The score of the permutation is consequently

\[
                Q_M=\sum_{u,v}M_{uv}\log(p/r_{uv}).
\]

If *some* naming gives the required score, apply (1) to each naming and take their union. The only extra cost in (2) is $2\log(p!)$. Every within-block permutation leaves the full candidate ordering unchanged. For $b\asymp\log j$ the loss for the two sets of unnamed hubs is $O(j)$. Thus a linear-size sphere with these $2p$ hubs suffices whenever such an assignment gives $Q_M=\Omega(j\log^*j)$ on $j!e^{-O(j)}$ original permutations. Neither arcs realizing the $j$ contacts nor the ordering of their individual ends forms part of this geometric hypothesis.

### Two perfect matchings and a sparse surplus

At the other extreme take constant packet width $b=3$, so $j=3p$. The sphere now only needs a relation $E$ consisting of at most $Dp$ pairs on the two shores of $p$ unnamed hubs each, for fixed $D$. The relation can be computed from the marking and may include false pairs. A contact contributes one hit when its block pair is in $E$, with distinct original contacts counted separately even if they share their block pair. Lifting each pair to its two full blocks gives at most $9Dp$ list entries across $3p$ rows. The fraction of all inputs giving at least $k$ hits under any naming of the hubs is therefore at most

\[
                (p!)^2(3D)^k/k! .
\]

For $k=2p+r$, $0\le r\le p$, its logarithm is at most $-r\log p+O_D(p)$, using $(2p+r)!\ge(p!)^2p^r$. Hence if at least $(3p)!\exp(-O(p))$ inputs each admit a sphere marking of size $O(p)$ with $2p+r$ hits, the unmarked count at one size up to $O(p)$ has logarithm at least $r\log p-O(p)$. The latter constant also depends on the input fraction, palette and sphere-size constants. Every surplus with $r\log p/p\to\infty$ gives an unbounded logarithmic count per tetrahedron along the realized sizes. A surplus of order $p\log^*p/\log p$ gives the iterated-log rate. If this is achieved on every sufficiently large dyadic $p$, choose the largest dyadic $p\le\sqrt N$ and repeat the resulting stock in a [padded sphere word](marking-budget-for-iterated-log-sphere-growth.md) to obtain $\log S_N=\Omega(N\log^*N)$ at every large $N$.

More generally, let \(f_p(r)\) be the fraction of inputs for which a proposed linear-size marking achieves at least \(2p+r\) hits with \(|E|\le Dp\). For each \(r\) the same union bound gives
\[
 \log\sum_{n\le Cp}S_n\ \ge\
        r\log p+\log f_p(r)-O(p).
\]
One may optimize over both the surplus and its frequency. A rare family still gives the iterated-log gain whenever \(r\log p-\log(1/f_p(r))=\Omega(p\log^*p)\). This also follows from the complete distribution of the achieved surplus. Write \(R(\pi)\) for its nonnegative integer value, choosing the best available marking for each input and setting \(R=0\) if no marking reaches \(2p\). Then \(\max_{0\le r\le p}p^r f_p(r)\) and \(\mathbb E_\pi[p^R]\) agree within a factor \(O(p+1)\) when one includes the trivial lower bound 1 in the maximum. For the upper estimate sum \(p^r\Pr(R=r)\) over its \(p+1\) values. The lower estimate follows by restriction to \(R\ge r\). Thus a lower bound on the exponential moment automatically accounts for the loss from selecting atypical inputs.

Every input already admits the first $2p$ hits at linear cost. Apply the same Hall argument successively to find two disjoint perfect matchings of the cubic bipartite contact **multigraph**, deleting the occurrences of the first matching before finding the second. Their union is a disjoint family of alternating cycles, including cycles of two parallel edges. Realize the cycles as marked polygons in disjoint disks on a two-sphere, using a constant subdivision per edge to accommodate two-edge cycles. Mesh their exterior with linear size, for instance by arranging the disks along a strip, and cone both sides. The resulting three-sphere has $O(p)$ tetrahedra and two sets of alternating, unnamed hub vertices. Read $E$ as simple cycle adjacency after suppressing marked subdivision vertices. It has at most $2p$ pairs and hits every one of the $2p$ selected original contacts, including both contacts of a repeated pair. To obtain the surplus, an enlarged relation may use any sphere-determined rule with at most $Dp$ pairs. Its extra true incidences need not be identified, paired with individual paths, or distinguished from its false positives.

There is a uniform geometric surplus. Let $c$ be the number of cycles of the two selected matchings and $c_0$ the number of connected components of the full cubic multigraph. On contracting those cycles, choose $c-c_0$ occurrences of the remaining matching that form a spanning forest of the resulting component graph. The cycles together with these bridges are outerplanar. One can put every original vertex on a common circle, with all retained edges on one side, by drawing a leaf cycle in a fresh boundary interval and inserting its bridge at its point of attachment, then concatenating the separate component drawings. Subdivide parallel edges individually. Mesh the marked drawing with $O(p)$ triangles.

Choose any further $k$ occurrences of the remaining perfect matching. Its selected edges have distinct ends. Keep only their $2k$ sites in their order on the common circle. An [arbitrary rim pairing](euler-pattern-pruning-by-unmarked-ball-replacements.md#a-relative-pairing-ball) on those sites costs $O(k\log(2+k))$ tetrahedra. A collar expands from the compressed site circle to the prescribed circle, keeping the $2k$ sites in order and inserting all inactive vertices in their gaps. Mesh the intermediate annulus and the two disk transitions at $O(p+k)$ cost. The marked exterior disk contains the whole outerplanar graph; the selected pairing arcs are on the ball side and meet this graph only at their ends. Coning the other side closes up to a sphere. The marked edge paths give the relation of *simple* adjacency on the hubs; a marked pair automatically hits all its original occurrences. There are at most $3p$ such pairs, and at least $2p+c-c_0+k$ true incidences. Here $0\le k\le p-(c-c_0)$ and the cell count is $O(p+k\log(2+k))$. Consequently every input has at least $2p+\min(p,c-c_0+\lfloor p/\log(2+p)\rfloor)$ hits at linear cost. The uniform part of the surplus has order $p/\log p$.

One can test the supply of forest bridges even after optimizing over both perfect matchings. There are at most $C^p$ distinct unnamed outerplanar simple relations on the two shores: put the $2p$ vertices around a polygon, complete its noncrossing edges to a polygon triangulation, specify the edge subset and the shore colours, then forget the vertex positions. The Catalan bound for triangulations and the linear number of available edges give the count. Hence the fraction of the original permutations hitting $2p+r$ contacts on **any** such relation is at most $\exp(-r\log p+O(p))$, by summing the preceding list estimate. In particular free forest bridges alone cannot give an iterated-log surplus on the required population. This bound concerns the planar part of the construction.

In the [fixed-knot family](positive-genus-sphere-covers-of-one-fixed-hyperbolic-knot.md) take \(j=3p\) extra contacts and \(m=12p+4\) original modules. Its prescribed co-core cuts give a sphere of size \(O(p)\), with the contacts erased. One may retain this capped sphere as the first flagged letter and append the sphere carrying the packet relation as the second. The [recoverable sphere word](two-pillows-for-flagged-sphere-words.md) costs four tetrahedra per letter beyond their sizes. Thus the displayed linear-size constructions can be added to the original capped record. A counted hit records adjacency between packets under a common naming of the hubs. The \((p!)^2\) factor above pays for precisely these two namings.

## Choosing any cycle lengths without losing the surplus

The input fraction can be evaluated under a distribution where the layout of the first two matchings is entirely at our disposal. Restrict to inputs sending slot \(a\) in every source packet to slot \(a\) in a target packet for \(a=1,2,3\). Their fraction \((p!)^3/(3p)!\) is at least \(3^{-3p}\). A uniform input on this class consists of three independent uniform permutations \(\sigma_1,\sigma_2,\sigma_3\). After identifying the target shore by \(\sigma_1\), the permutations \(\nu=\sigma_1^{-1}\sigma_2\) and \(\eta=\sigma_1^{-1}\sigma_3\) stay independent and uniform. The first two matchings have one polygon for each cycle of \(\nu\). A cycle of length \(\ell\) gives a polygon of length \(2\ell\).

Prescribe **any** profile \((a_\ell)\) with \(\sum_\ell\ell a_\ell=p\), so that the number of polygons is \(c=\sum_\ell a_\ell\). Its probability for uniform \(\nu\) is \(1/z\), where \(z=\prod_\ell\ell^{a_\ell}a_\ell!\). The ratio of the reward for these cycles to the reciprocal of their probability satisfies
\[
        1\ \le\ \frac{p^c}{z}\ \le\ \binom{2p-1}{p}.
\]
For each nonempty class use \(\ell^{a_\ell}a_\ell!\le(\ell a_\ell)^{a_\ell}\le p^{a_\ell}\). Summing \(p^c/z\) over all profiles gives the right side, since \(\mathbb E_\nu x^{c(\nu)}=x(x+1)\cdots(x+p-1)/p!\). Insert the largest letter as a singleton or after one of the existing letters to prove this identity. Equivalently, the probability measure weighted by \(p^{c(\nu)}\) gives every *individual profile* mass at least \(4^{-p}\); the third matching stays uniform. The mean \(c\) in that measure is \(\sum_{i=0}^{p-1}p/(p+i)=p\log 2+O(1)\), by logarithmic differentiation.

Let \(U\) be the number of additional true contact incidences above the \(2p+c-c_0\) supplied by the cycle forest, achieved with \(O(p)\) tetrahedra and \(O(p)\) candidates. Set \(U=0\) on any failed attempt by using the forest construction there. The components counted by \(c_0\) are the common orbits of \(\nu,\eta\), so \(c_0\) is at most the number of cycles of \(\eta\). Its mean is at most \(H_p=\sum_{i=1}^p1/i\) even after fixing the profile of \(\nu\). The moment bound and convexity now give
\[
 \log\sum_{n\le Cp}S_n
 \ \ge\ \bigl(\mathbb E[U\mid(a_\ell)]-H_p\bigr)\log p-O(p).
\]
Indeed the subset of inputs contributes at least \(3^{-3p}(p^c/z)\,\mathbb E[p^{U-c_0}\mid(a_\ell)]\) to the moment on all inputs. The constants are uniform in the profile for fixed palette, candidate and tetrahedron constants. Thus the target average surplus can be sought on an arbitrarily chosen cycle profile. Only the third permutation and the placement of labels within the prescribed profile remain random.

For example take \(s\) transpositions and \(p-2s\) fixed points in \(\nu\), with \(0\le2s\le p\). After contracting the polygons, \(\eta\) pairs one outgoing to one incoming position at each of its \(p\) labels. Suppress the single-position polygons. The next return under \(\eta\) to the \(2s\) remaining positions is a uniform permutation on those positions, since inserting the deleted labels back into cycle notation gives the same number of extensions for every return permutation. The two positions in each transposition are now the two outgoing and two incoming positions of one vertex. The remaining geometry is a uniform directed configuration on \(s\) such vertices, together with the suppressed paths and the cycles avoiding these vertices. Already the cycle forest captures \(3p-s-c_0\) contacts in a linear-size sphere. Taking \(s\asymp p\log^*p/\log p\) leaves that many contacts, up to the component count, and retaining a fixed positive fraction of \(s\) above the forest on average would give the full gain. At this choice of \(s\), the linear-size budget allows an average of order \(\log p/\log^*p\) additional tetrahedra per remaining branch vertex.

### Assigning the available space to individual gaps

Further require \(\eta\) to be a single \(p\)-cycle, at probability \(1/p\) independently of the chosen profile. Then \(c_0=1\). In the transposition profile with \(s\ge1\), root its oriented tour at one of the \(2s\) paired positions chosen from \(\nu\). Conditional on \(\nu\), the other \(p-1\) labels occur in uniform linear order. The cyclic order induced on the \(2s\) paired positions is uniform. The numbers of singleton positions in its \(2s\) successive gaps form an independent uniform weak composition of \(p-2s\). Indeed every such composition and active order admits exactly \((p-2s)!\) orders of the singleton labels. The \(s\) transpositions in this order give a uniform rooted chord matching, since every numbered matching in the tour order has the same number of assignments of the active labels with the root fixed.

One may now **prescribe every gap length as a function of the chord matching**. That choice costs only a factor \(\binom{p-1}{2s-1}\le 2^{p-1}\) in input frequency. It leaves the chord matching uniform, even for a rule that concentrates the singleton modules next to selected chords. The cycle-forest sphere for every such input already hits \(3p-s-1\) contacts on the unnamed packets. Substituting the additional conditioning factors \(1/p\) and \(1/\binom{p-1}{2s-1}\) into the moment argument gives
\[
          \log\sum_{n\le Cp} S_n
             \ \ge\ \bigl(\mathbb E_{\rm chords} U-1\bigr)\log p-O(p).
\]
The geometric forest can respect this allocation. The kernel has \(s\) vertices and \(2s\) edges and is connected because its tour visits every position. Choose any spanning tree of the kernel. Keep each of its edge paths in full. In each of the other \(s+1\) edge paths omit any one link, chosen independently at any gap position, and keep the two remaining tails. The retained links connect all contracted polygons in a tree, so the preceding outerplanar construction applies with precisely these omissions, including when a kernel edge is a loop. Thus even the location of the break inside each selected chain can be chosen after seeing the matching.

Here \(U\) is the extra incidence count obtained by a linear-size sphere on this prescribed layout, averaged also over any unforgotten labels. There are exactly \(s+1\) incidences beyond the guaranteed count. With \(s\asymp p\log^*p/\log p\), any fixed positive fraction of \(s\) in this estimate pays for the target growth. The construction still needs a way to use those assigned modules to represent that many additional incidences.

## A physical marking with shared hubs

Partition each bank into $p$ successive packets of $b$ sites, with $j=pb$. Form the $p\times p$ matrix of contact counts $M$. Its support admits a perfect matching since a set of $a$ source packets sends $ab$ contacts to target packets of capacity $b$ each. Select a permutation σ on the packets maximizing \(K=\sum_u M_{u,\sigma(u)}\). In particular $K\ge p$ for every input.

Build the [registered permutation ball](matching-conjugator-cost.md) for σ on $p$ sites of each bank at $O(p\log(2+p))$ cost. At each end of a coarse strand attach a fan to $b$ new consecutive bank sites. The fan is a star in a disk with its leaves in order along the boundary bank. Its triangulation and a collar on its two sides cost $O(b)$. Use disjoint disks at the old sites and retain the coarse strand between the two star centres. The global bank order extends by the consecutive local leaf orders. Cone the boundary to close the ball to a sphere and mark the forest and banks by their roles. All newly added leaves in the same component on the opposite bank form a source's list. The resulting sphere costs $O(j+p\log(2+p))$ and returns $b$ tied candidates per source. The $K$ hits jointly score $K\log p$, with all other targets tied last. These trees allow $b^2$ candidate pairs per packet connection and do not mark which contacts were correct.

For example $p=2^a,b=a$ gives linear cost and score at least $p\log p=\Theta(j)$ on every input. The score at this choice of parameters can be checked without a distributional assumption on the maximizing packet permutation. Put \(D=\sum_{uv}\binom{M_{uv}}2\). Always $K\le p+D$. Under a uniform input permutation,

\[
         \mathbb E D=p\binom b2\frac{b-1}{j-1}=O(b^2).
\]

This counts pairs of sources in one packet and tests whether their targets lie in one common packet. At least half of all inputs consequently have $K\le p+2\mathbb E D$. More strongly, this construction has only $p!$ possible list systems. The preceding list bound gives a fraction at most \(p!b^k/k!\) of inputs with $K\ge k$ after maximizing over the packet permutation. At $k\asymp j\log^*j/\log j$ this is \(\exp(-\Omega(j\log^*j))\), even when all coarse tangle choices are allowed. This settles the single packet-permutation test at the threshold. A sphere containing more informative overlapping hub neighbourhoods on a sufficiently large input population would use (1) directly, without conversion to a disjoint matching tangle.
