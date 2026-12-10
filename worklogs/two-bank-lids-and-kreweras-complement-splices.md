# Alternating-run splices using both sides of the boundary cycle

Consider two triangulated 3-balls whose oriented boundary cycles carry the member sites of two cyclic words. Choose $q\ge1$ disjoint break windows on each cycle. The aim is to join the balls and read the runs in the order $A_0 B_0 A_1 B_1\cdots$, retaining their marked interior forests. A splice can use tiles in both hemispheres of each child. There is an exact test for doing this with **only the four sets of tiles already touching the chosen windows**. It uses two connectivity tests and two comparisons of noncrossing partitions. When it passes, the net tetrahedron cost is linear in the number and combined length of the windows, independent of the length of every retained run.

Across successive splices the locations of the next windows matter. Reusing only new bridge windows fails at the second level of the binary source. A [sparse perturbation of the equal-length cuts](#perturbations-with-a-controlled-number-of-inherited-cuts) nevertheless gives at least $\exp((1-o(1))k\log d)$ different cyclic partitions on $O(k)$ sites at depth $d$, even after all colour names and run lengths are erased. Efficient geometric realization of these perturbed partitions remains open.

## The four owner partitions

Use the ready tiles of the [ball splice construction](splicing-sparse-run-partitions-in-triangulated-balls.md). A tile is an embedded polygonal disk with a fan triangulation and a disposable cone ball behind it. Its lower interface and the entire polygon boundary can be kept fixed when the fan is replaced. Assume the interiors of these cone balls are disjoint, the member forest is in the protected part, and each chosen window is a nonempty boundary edge path in one tile on each bank. On each tile its chosen intervals have distinct endpoints and are buffered from other attachment intervals. Write $a_i^-,a_i^+$ for the before and after endpoints of the window following run $A_i$. Use the same convention for $B$. Indices are cyclic modulo $q$.

Let $U_A^+,U_A^-,U_B^+,U_B^-$ partition the $q$ window labels by actual owning tile on the indicated bank. Distinct tiles cannot connect alternating intervals in a disk by disjoint interior arcs. The owner partitions are therefore noncrossing. For one embedded tile, its intervals occur around the tile in the same cyclic order as around the bank, up to reversal. Indeed, disjoint arcs from an interior point to the intervals give the same peripheral order in the two disks. These observations also apply when other intervals of the tile boundary are far from the cycle.

Order partitions by refinement. Write a noncrossing partition as the permutation that cycles each block in increasing cyclic order, put $c(i)=i+1$, and compose permutations right to left. Set

$$
                  K(p)=p^{-1}c,\qquad K^{-1}(u)=cu^{-1}.
$$

This is the right Kreweras complement. Below we derive the placement of $c$ from the physical endpoints. [Permutation convention](https://www.sciencedirect.com/science/article/pii/S019688582200080X)

**Criterion.** For a child, form a bipartite graph with one vertex for each nonempty owner in each bank. Each window gives an edge between its two owners. In the construction below, there are compatible disk lids, with every patch in one owning tile, if and only if

1. The owner graph is connected in each child.
2. In each sign $s\in\{+,-\}$, the partitions satisfy $K^{-1}(U_B^s)\le U_A^s$.

The criterion concerns lids paired by Kreweras complementation in the indicated bank correspondence. It allows many separate patches in one tile. A failed test leaves open splices that reach other tiles.

## Cutting patches and gluing a ball

On one bank specify a noncrossing partition $p$ refining its owner partition. In each visited tile, make one patch disk for every block it owns. For a block, join the after endpoint of each of its windows to the before endpoint of its next window by an interior arc with one private midpoint. At a singleton this cuts off a tongue. All arcs can be drawn disjointly. For example, place the endpoints on a strictly convex polygon, draw the successive sides for each block, and push any side coinciding with a boundary edge slightly into the interior. Noncrossing and the disjoint endpoints ensure all the resulting patch disks are disjoint.

If a tile has perimeter $p_0$ and $a$ marked windows, its $a$ two-edge arcs give $a+1$ disk regions. Fan each from a private vertex. The sum of their perimeters is $p_0+4a$, since each new edge occurs twice. Cone these fans from the old backing vertex in place of the old tile ball. This keeps its lower faces and all boundary edges, costs exactly $4a$ net tetrahedra, and leaves every complementary polygon with its own ready fan. The total number of selected fan triangles on the bank is the total window length plus $2q$. This count also applies when a complementary polygon contains several long runs.

Choose the A-bank partitions $\alpha_+,\alpha_-$. Paste the patch disks from opposite banks along their common window paths. The resulting surface retracts to the bipartite graph of blocks and windows, as each disk can be contracted to a star meeting its attaching intervals. It is an embedded disk precisely when that graph is a tree. In the forward construction this also follows by stripping leaf disks. Parallel window edges count as a cycle. When the lid is a disk, its closed complement in the boundary sphere is another disk.

To find the corresponding B patches, follow the complementary region boundary on one A bank. Run $A_i$ ends at $a_i^-$. The arc there leads back to the after endpoint of window $\alpha^{-1}(i)$, and the next run is $A_{c\alpha^{-1}(i)}$. Thus the complementary regions partition the runs by the cycles of $c\alpha^{-1}$. A region may contain many actual tiles. Here we use only its topological boundary data. Transport run $A_i$ to the position of B window $i-1$. Conjugating by that shift gives $\beta=\alpha^{-1}c=K(\alpha)$ on the B window labels. The complementary disks and the intervening runs of A have the same incidence pattern as the B patches and their windows. In particular, if A has a disk lid, using $\beta_s=K(\alpha_s)$ produces a disk lid in B. This argument applies to each child even when their tile shapes differ.

The matching across the bridge annulus is

$$
             f(a_i^-)=b_{i-1}^+,\qquad f(a_i^+)=b_i^- .
$$

It preserves cyclic order up to reversal on the **actual lid contours**, which need not follow equatorial order. To check this, traverse an A lid using the successor of endpoint $(i,+)$ given by $(\alpha_+(i),-)$, and of $(i,-)$ by $(\alpha_-^{-1}(i),+)$. Substituting $\beta_s=\alpha_s^{-1}c$ in the corresponding B successor gives $f\,\mathrm{succ}_A^{-1}f^{-1}$. Thus all $2q$ longitudinal connections can be disjoint. Starting with $A_i$, the connections lead along $B_i$ and then $A_{i+1}$, so each retained run occurs once with its original orientation.

Take five edges per longitudinal arc, reserving its middle three edges as a guarded future window. Fan the $2q$ annular sectors separately and cone the whole bridge boundary sphere. Glue the bridge on its two disjoint lids to the separate children. Each attachment is along a boundary disk, so the result is a ball. All old marked forests survive and the new simple equator divides its boundary into two disks of ready tiles.

Write $L$ for the sum of the window lengths in both children, counting each equatorial window once. The four bank replacements add $16q$ net tetrahedra. The two lids together have $2L+8q$ triangles and total perimeter $8q$. The annular sectors have total perimeter $8q+2(2q)5=28q$. Hence the net increase over the two input balls, with these guard and fan conventions, is exactly

$$
                              2L+52q .
$$

This counts all bridge tetrahedra and retains the actual old lower interfaces. Any work required to supply guarded windows or nonlocal routes in an input must be charged separately.

## Why the owner test is exact

For each sign, fitting A and B is equivalent to choosing an A partition in the interval

$$
       L_s\le\alpha_s\le U_A^s,\qquad L_s=K^{-1}(U_B^s).
$$

Indeed $K$ reverses refinement. In the interleaved picture its blocks are the maximal groups of complementary positions connectible without crossing the original blocks. Joining original blocks can only refine the complementary partition, and the permutation formula gives the inverse.

For a pair of partitions, draw a spanning tree inside every block on the $q$ labels and keep the two signs' edges distinct. This graph and the bipartite block-window graph have the same number of components and the same cycle rank. With $k_+,k_-$ blocks the former has $q$ vertices and $2q-k_+-k_-$ edges, and the latter has $k_++k_-$ vertices and $q$ edges. Call the two graphs built this way from the lower and upper A bounds the lower graph and the upper graph.

If a disk pair exists, the upper graph must connect all labels. The lower graph must be a forest, since inside each sign its block trees can be extended to trees of the chosen larger blocks. Conversely, start with the lower forest. Whenever two global components remain, upper connectivity supplies two cyclically consecutive vertices of some upper block in different global components. Add that polygon side and merge its two current same-sign blocks. A side on the perimeter of an upper block cannot cross a finer block. Equivalently, join the two finer block disks by a narrow strip along this side. The new partition stays noncrossing and inside the same interval. Each edge joins different global components. After reaching connectivity there are $q-1$ edges, and the chosen block-window graph is a tree.

Finally the lower forest condition has a symmetric interpretation. Draw the $L_+,L_-$ patches on the two hemispheres of an abstract sphere, whether or not their union $P$ is connected. Its first Betti number equals the cycle rank of the lower graph. Its complementary patches, glued at the intervening runs, have partitions $K(L_s)=U_B^s$ after the common shift of labels. Thus the number of complementary components is the number of components of the B owner graph. For a compact subsurface $P\subset S^2$, the number of complementary components is $1+b_1(P)$. This follows by successively cutting the sphere along its disjoint boundary circles, or by Alexander duality. Hence the lower graph is a forest precisely when the B owner graph is connected. The upper connectivity condition is exactly the A owner graph test. This proves both directions.

## A bounded patch size at every arity

Label windows by $\mathbb Z/q$ and let $r_t(i)=t-i$. Choose $\alpha_+=r_t$, $\alpha_-=r_{t+1}$, partitioning into fixed points and pairs. Each reflection gives a noncrossing partition, since its chords in a regular polygon are parallel. Applying the two reflections successively gives the unit cyclic shift, so the two sets of pairs jointly connect the labels. The two reflections have two fixed points in total, counting multiplicity, for odd and even $q$ alike. Thus their two sets contain $q-1$ pair edges altogether. The incidence condition follows. Moreover $K(r_t)=r_{t-1}$, so *all four banks* use patches on at most two windows. This includes $q=1$. In any mosaic where these specified pairs are cofacial in their respective banks, the displayed tetrahedron price applies for every $q$.

## Following the owners into the next splice

The two ends of a used window need not end up in the same ready tile. To compute their new owners, number the selected window occurrences *on a single old tile* in its boundary order, use $p$ for the local patch permutation, and $c_T$ for the cyclic successor on these occurrences. Everything on the old perimeter **after** window $j$ and **before** its next window belongs to the new complementary tile indexed by the cycle of $p^{-1}c_T$ containing $j$. This follows from the region walk above after shifting the run indices. Consequently the two surviving stubs of window $j$, where present, have the same owner on this bank exactly when $j$ is a singleton of $p$. If $j$ is fixed, $p^{-1}c_T$ carries the preceding index to $j$. If $j$ belongs to a larger block, its patch contains a crosscut to another window separating the two stubs. In particular, when all the local blocks are singletons a single complementary polygon retains every surviving old perimeter interval of this tile.

On a new longitudinal arc, its two owners are the fresh sectors adjoining that arc in the lid contour order. They can differ from the owners of either surviving stub in the same logical gap between member sites. The parent banks are recovered by taking the two components of boundary faces joined across edges *off* the new equator. This procedure keeps distinct the physical owners of different candidate windows. It gives no rule for identifying adjacent tiles merely because they were coned from the same vertex.

## Successive cuts with windows on the new bridge

Suppose each transition gap uses its designated window in the middle of its new bridge arc, and each gap internal to a retained run keeps its old window. Suppose also that every splice uses only the tiles owning its chosen windows. In the [binary sparse-run source](splicing-sparse-run-partitions-in-triangulated-balls.md#a-population-with-uniformly-long-runs-and-few-breaks), the connectivity part alone allows at most $(s+1)^2$ named words over the entire tree, for any depth $d\ge1$. Under the fixed packet-width rule the bound is $s+1$. The refinement test then rules out a second successive level with this choice of windows.

To see why, take a nonleaf child made from $k$ pairs of $3s$-site input packets. Its output consists of $2k$ packets and has $4k$ fresh transition gaps, including the one at the end of each $6s$-site pair. Its parent must choose $4k$ distinct breaks in this child, since it needs one interior and one terminal cut per packet. A mandatory packet end is fresh. Along a fresh window both owners are new annular sectors. Along an inherited window both owners are complementary or untouched tiles of the input children. These two sets of physical tiles are disjoint. A selection mixing both kinds has a disconnected owner graph. Thus **all** $4k$ chosen breaks must be fresh, and the whole break set is forced. This argument includes the cyclic gap at the end of the word.

In one packet pair let $a,b\in[s,2s]$ be the lengths of the two prefixes. The four transition positions are $a,\ a+b,\ 3s+b,\ 6s$. The next splice requires position $3s$. The only possibility is $a+b=3s$. This forces the fixed-width rule at every nonroot merge, even in the unrestricted source. The two outgoing packets then have their forced interior cuts at offsets $a-s$ and $2s-a$ from their minimum permitted prefix length.

For an array of input offsets define

$$
     F(x_1,\ldots,x_k)=(x_1,s-x_1,\ldots,x_k,s-x_k).
$$

At every nonroot merge the right input array must be the entrywise complement of the left array $x$, and the outgoing forced array is $F(x)$. The map $F$ is injective and commutes with entrywise complementation. Inductively, all the chosen cuts in a nonroot subtree of height $j$ are determined by one scalar $t\in\{0,\ldots,s\}$, with outgoing array $F^j(t)$, interpreting $t$ as a one-entry array. At a leaf, $t$ is the cut requested by its parent. At the induction step, if the left scalar is $t$, injectivity forces the right scalar to be $s-t$. At the root there are at most two independent scalars, one for each child. If the root also uses the fixed-width rule, its right scalar is forced as well. Choices of patch shapes realizing the same cuts add no named words.

There is a further obstruction even when all the source cuts align. On the $m=2q$ fresh rungs of a completed splice, the owner partition in **each** bank is a noncrossing perfect matching. Indeed the annular sectors alternate sides of the equator, each owns the windows on its two bounding rungs, and those sectors are separate ready tiles. A noncrossing perfect matching $U$ exchanges even and odd positions in cyclic order, since the number of points strictly between the endpoints of each chord must be even. If both children present all their fresh rungs, $K^{-1}(U_B)=cU_B^{-1}$ preserves parity. Its $m/2+1$ blocks include a nonsingleton for $m\ge4$. That block cannot refine any opposite-parity pair of $U_A$. Even the first sign's interval is empty. The first merge of the packet family already makes four rungs, so no two successive levels can use this entirely local construction with the designated bridge windows in both children. The $m=2$ case does permit complementary cofacial partitions.

Using a guarded old stub in a transition gap, or paying for a connection between a new sector and an old tile, changes the owner data to which these obstructions apply.

## Perturbations with a controlled number of inherited cuts

There is a way to tune the number of places where the *source* leaves the preceding level's transition positions. Take $s=d$ even and use the fixed-width rule. Start with offset $s/2$ at every packet switch. Fix any $k$ of the $T=nd/(6s)$ switches and replace their offsets independently by any of the $s$ other values. The inverse from the named word recovers all $k$ choices, giving exactly $s^k$ named words for this fixed set of switches.

In every resulting word at most $4k$ interior cuts requested in nonleaf children lie off the preceding transition positions. Changing a switch requests a potentially different interior cut in each of its two input packets. It also moves the transition within each of its two output packets, whose positions may be queried at the next level. Each output packet is queried just once there. These four incidences per changed switch cover every disagreement with the constant array. Terminal cuts stay at transition positions because the packet width is fixed.

For example, with $k=\lfloor n/\sqrt{\log d}\rfloor$ along sufficiently large even $d$, this gives $\exp(\Theta(n\sqrt{\log d}))$ named records with $o(n)$ off-transition cuts. Erasing the colour names costs $\exp(O(n))$ as before. This counts independent changes in the source. A sphere lower bound using it would require a geometric construction for the aligned cuts too, because the all-rung matchings just exhibited fail the refinement test. The useful cost target in this regime is $o(n\sqrt{\log d})$ including the baseline and all repairs.

The unperturbed record itself has a direct linear-size ball realization for every depth. Regard a monochromatic interval of $3s/2$ sites as a unit. Immediately above the leaves each word is two copies of the same sequence of units. At each subsequent merge the cuts split each two-unit packet between its units. Combining equal periodic halves in the two children gives equal halves in the parent. Each half lists every leaf colour once in units. To realize this word, take a disk with a diameter containing one interior site per member of the first half and a spare endpoint at each end, and fan each side of the diameter separately. Take its product with an interval using bottom, middle and top copies of the disk, triangulating each triangular prism by a consistent vertex order. Traverse the diameters on the top and bottom disks in the same direction. Join the top right end to the bottom left end along one half of the side annulus, and the bottom right end to the top left end along the other half. These paths can follow vertical edges at the two opposite peripheral fan vertices and yield a simple equator. Along the middle diameter mark the chain within each colour interval. At every site mark the two vertical edges to its copies on the equator. Each colour is one tree, all the sites are read in the required order, and the entire ball has $O(n)$ tetrahedra. Keeping only one site per interval gives the contracted constant record on $O(h)$ tetrahedra.

The perturbation entropy also survives erasing **all** monochromatic run lengths. Just above the leaves there are $2h$ monochromatic runs in total, where $h=2^d$. At later merges the terminal cuts and every aligned interior cut separate two already distinct colours. Each of the at most $4k$ off-transition cuts can split at most one old monochromatic run. Thus the final cyclic word has at most $2h+4k$ runs. Contract each run to a point and remember only the anonymous cyclic partition of those points. A contracted record of length $r$ has at most $2n\,h!\binom{n-1}{r-1}$ named, rooted length-$n$ expansions, by choosing a cyclic reading, the colour names and the positive run lengths. In the displayed regime $h=o(k)$, $\log(h!)=O(n)$ and $\log\binom{n-1}{r-1}=O(k\log(n/k))$. Both losses are $o(k\log d)$. Consequently there are at least $\exp((1-o(1))k\log d)$ distinct contracted records on $O(k)$ sites. This leaves the geometric problem of realizing those partitions efficiently even when the long constant-colour intervals are discarded.

## Implication for the sparse-run count

For $s=d$, the binary [run construction](splicing-sparse-run-partitions-in-triangulated-balls.md#what-would-suffice-for-the-sphere-count) has $n=3d\,2^d$ member sites, $O(n)$ total breaks and $\exp(\Theta(n\log d))$ named records. With $O(n)$ initial stock and uniformly bounded guarded windows, a history that passes the owner test at every node has $O(n)$ tetrahedra. Capping the final ball gives an actual sphere and its marked forest recovers the cyclic partition. Forgetting the markings and colour names then costs $\exp(O(n))$. For a superexponential bound it would suffice to realize $\exp(\Omega(n\log d))$ records with total stock and splice cost $o(n\log d)$. The forced-cut estimate rules out obtaining that many records from the designated bridge windows alone with this test. The remaining question is whether other representatives, or affordable routes at failed nodes, retain enough independent cuts.

The [partition verifier](verify_kreweras_splice_intervals.py) compares the interval construction with direct existence and checks the endpoint orientation. Through $q=5$ it covers 77,708 pairs of nonempty intervals, of which 42,949 admit a disk pair. It also checks the two-reflection construction for all axes through $q=32$. The [word verifier](verify_bounded_run_shuffle_words.py) checks the forced-cut recurrence before the geometric refinement test. The [Regina verifier](verify_two_bank_splice.py) constructs seven splices. The multi-owner case starts with five separately backed tiles in each of the four banks and goes from 744 to 968 tetrahedra, exactly the predicted increase of 224. The verifier checks the glued ball, the alternating order of the data sites, the two output disks and the protected interior stars.

The subsequent [relative track filling](threading-slit-ports-for-sparse-interval-exchanges.md) removes the charge for passing an unused part of an active switch. In a [one-sided variant](bounded-clock-flows-on-a-fixed-ribbon-surface.md#two-tokens-per-colour-and-independent-commuting-squares), independent integer circulations on commuting squares give factorially many anonymous perfect matchings with only two tokens per colour.
