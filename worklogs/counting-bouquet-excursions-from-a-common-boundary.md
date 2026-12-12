# Counting bouquet exteriors with only one common boundary

Let $\mathcal W$ be a family of pairwise nonisomorphic marked triangulated exteriors of bouquets. Each consists of a genus-$g$ handlebody with the interior of a regular neighbourhood of a $g$-loop bouquet removed. Require each loop to cross its own member of a complete disk system exactly once and miss the others. On the incoming boundary retain the unoriented set of disk boundaries in a common mesh. On the outgoing boundary the chart can vary freely. Count only finite-alphabet markings recoverable from the actual exterior, and include both boundary triangulations in the size bound $n$ per exterior. Suppose the incoming surface and the meridian curves have total chart size at most $K n$ for fixed $K$.

Two consequences of the [complementary filling construction](complementary-caps-for-marked-turn-graph-cobordisms.md) make this a lower-bound source. Filling the outgoing boundary by the bouquet neighbourhood gives back the original handlebody with its prescribed boundary parametrization. Filling the incoming boundary by a second copy of that handlebody gives a handlebody on the outgoing boundary with the actual bouquet meridian disks. Hence traversing any marked exterior and its own reverse sends the specified incoming handlebody filling to itself. The outgoing surfaces of different choices are never glued to each other.

For some constant $C$ depending only on the fixed chart conventions, some *one* incoming chart and meridian system consequently admits at least

$$
        D\ \ge\ \frac{|\mathcal W|}{C^n(2g-1)!!}
$$

different excursions, with the convention $(-1)!!=1$. To count the incoming data, cut the marked surface on the complete system. The result is a connected punctured sphere with $2g$ boundary circles. Cap them with marked disks. Its rooted, finite-coloured plane map has $O(n)$ incidences and at most $C_0^n$ descriptions. Pair the cap circles and choose a shift and orientation for their cyclic boundary charts. The product of these latter choices is at most exponential in the total boundary length. These data recover the incoming surface with its literal mesh and its disk system. A boundary isomorphism preserving the disk curves extends over their handlebodies by first extending over the disks and then over the cut ball. Thus one parameterized filling works for every excursion in the chosen class. This is the connected planar case of the [multicurve registration count](multicurve-piece-registration-and-the-refined-genus-budget.md).

There is a sharper version. Suppose the cut sphere admits a common $O(n)$-size overlay of disjoint arcs each joining the two cap circles of one of $g-k$ distinct pairs, with one arc for each such pair. The arcs may be witnesses chosen for this estimate. Encode them in the capped plane map, marking the original mesh for recovery. Following their endpoints identifies all these pairs. Only the $2k$ remaining circles have to be paired, so the denominator improves to $C^n(2k-1)!!$. For example, dual curves on the incoming surface which cross their individual disk boundaries once and avoid all other disk boundaries give these arcs when their total overlay has the required size.

Fix a representative of the common wall. Choose one combinatorial attachment to it for each member of the selected class. Concatenate any ordered word of $t$ excursions. Use one copy of the specified handlebody and a complementary handlebody of a Heegaard splitting of $S^3$ as end caps. Their joint registered size $B$ may depend on this one wall and on $n$; it is paid once. The repeated relative filling identities give $S^3$ for every word. The cost is at most $2nt+B$ tetrahedra when common subdivision has already been included in $n$. Distinguish the starting cap and the intermediate surfaces by a finite palette. Their chain in the connected assembly recovers the ordered excursions and hence the first exterior in each one. Mark the relevant subcomplexes and roles on cells or on a bounded flag subdivision; this supplies at most $C_1^N$ possible decorations at size $N$, with absolute $C_1$ for a fixed palette. Thus the log count of the $D^t$ words loses only $O(nt+B)$ on forgetting the markings.

In particular, along any sequence of stocks with $n\to\infty$ the condition

$$
 \frac{\log |\mathcal W|-\log( (2k-1)!! )}{n}\longrightarrow+\infty
$$

would give a superexponential sphere lower bound. Take arbitrarily long words at each fixed wall before passing to the next stock. The number of possible sizes through $2nt+B$ contributes only a logarithm when selecting a single size. If all charts already have one common incoming filling, there is no pairing subtraction. If only the unassisted wall count is known, take $k=g$. No count establishing this excess for an actual stock of bouquet exteriors is known here.

## An actual factorial input and the fraction of disk pairs still needed

The [two-order word handlebodies](two-order-words-in-a-linearly-triangulated-handlebody.md) give at least $g!$ marked exteriors of size $O(g)$ to which the construction applies. Start with their genus-$g$ handlebody $K_\pi$, containing the marked old surface with the two words $a x_1\cdots x_g$ and $b x_{\pi(1)}\cdots x_{\pi(g)}$. Its complete disks $E_i$ already have a common linear mesh. To get a simultaneous geometric basis, take the core of each original donor handle and join its two ends to a single common point in the interior of the original vertex ball. Use radial spokes in the coned ball, with a distinct endpoint in every donor spot. Subdividing the spot disks at these points and the product handles along their cores has total cost $O(g)$. Apart from the common vertex these circles are disjoint. The core in the $i$-th donor handle crosses its own original transverse disk once. The private disk copies and their attaching rectangles are away from these cores and from the open vertex ball. Thus it meets $E_i$ once and all other $E_j$ zero times. Drill a small regular neighbourhood in a bounded derived subdivision. The old marked surface, its disk boundaries and its two oriented words remain in the exterior, since the bouquet is in the interior of the original handlebody. Reading the words there recovers $\pi$ without any individual donor labels. Their number is factorial before matching the incoming boundary.

Consider a substock of at least $g!\exp(-L_g)$ permutations, admitting incoming charts with $r$ pairs recoverable from disjoint arcs of total overlay size $O(g)$. The cut system used to group incoming states may be any complete system defining the same relative handlebody, even if the bouquet certificate used different disks. For $r=o(g)$,

$$
 \log(g!)-\log((2(g-r)-1)!!)=r\log g+O(g).
$$

This follows from Stirling's estimates; the factor $2^{g-r}$ only changes the linear term. It would suffice to prove $[r\log g-L_g]/g\to\infty$. For example, on a stock of size $g!e^{-O(g)}$, recovering $r=\lceil g\log^*g/\log g\rceil$ such pairs would give an unbounded log count per tetrahedron. The construction above proves the radial bouquet and the factorial input. The radial spokes run through the three-dimensional interior and supply no estimate on these arcs on the incoming boundary.

There is also a test that does not require identifying individual pairs. Suppose a cut-sphere code of size $O(g)$ in a fixed finite alphabet identifies groups of cap circles of sizes $2s_1,\ldots,2s_j$ and each actual partner lies in the same group. The groups may be intrinsic to the planar map. If they depend on extra data, the code must specify them for the stated cost. Only $\prod_i(2s_i-1)!!$ matchings remain. Writing $p_i=s_i/g$ and $H(p)=\sum_i p_i\log(1/p_i)$ gives, uniformly over group sizes,

$$
 \log(g!)-\sum_i\log((2s_i-1)!!) = gH(p)+O(g).
$$

Thus $H(p)-L_g/g\to\infty$ would also suffice. When the profile varies one may use a uniform lower bound on $H(p)$ on the retained stock; once the planar code is fixed its profile and hence the applicable matching bound are known. Merely naming a group independently at each circle could spend the whole proposed saving. No family of such cheap boundary codes with unbounded net saving has been established.
