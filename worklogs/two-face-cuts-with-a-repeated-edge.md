# Spherical caps for two-face cuts with a repeated edge

Suppose deleting the dual edges of two physical triangles $F,G$ separates a generalized triangulation of $S^3$ into two nonempty tetrahedron shores. If either triangle uses some physical edge twice or three times, both shores can be capped to triangulated three-spheres with at most two new tetrahedra each. No old tetrahedron is subdivided. The cap charts and the original two face maps require only a bounded number of choices once the cap positions are specified.

Together with the [three-distinct-edge classification](splitting-matched-singular-triangles-in-sphere-tables.md), the sole remaining topological case is a genuine embedded two-triangle torus. In particular a pinched torus can occur in the repeated-edge case, even around a knot, and still admits spherical caps.

## Choosing the smoothing

Orient the tetrahedra coherently. The boundary of one oriented shore is the sum of the two suitably oriented faces. Around a physical edge the sheets occur at transitions between the two shores, which alternate in the transverse disk. Their induced signs along an oriented edge alternate as well. Pair consecutive transitions through the sectors of either one of the two shores, making one choice per physical edge. This is an orientation-compatible matching of the six parameter sides of $F,G$. Its abstract surface is connected, since a single triangle has an odd number of sides. It is an orientable closed surface with two faces and three edges. It has either one vertex and genus one or three vertices and genus zero.

If two sides of the same parameter triangle are paired, their common corner is isolated from all its other corners by the orientation-reversing side identification. There is a second vertex, so the surface is spherical. If all three pairs go between the triangles, the six possible edge bijections divide equally. The three that extend to an orientation-reversing bijection of whole triangles give the double of a triangle. The other three identify all three parameter vertices on either sheet. Transposing two partners interchanges the two cases.

Modulo two, the sets of odd-occurrence edges of $F,G$ agree. When one triangle repeats an edge this odd set is a single loop $x$, since its boundary as a mod-two one-chain vanishes. The occurrences are of the forms $(x,y,y)$ and $(x,z,z)$, allowing equalities among the names.

* At an edge with just two occurrences from the same triangle, the unique local pairing is a self-pair.
* At an edge with four occurrences, any consecutive same-face pair can be selected. Otherwise the face labels alternate, with two occurrences of each face. The other physical edge then has two occurrences. If those are a self-pair we are done. Otherwise the two choices at the four-occurrence edge transpose two partners in an all-cross-face matching. One choice is spherical.
* If all six occurrences are on $x$, a consecutive same-face pair again suffices. In the remaining cyclic order $F,G,F,G,F,G$, all three occurrences of $F$ have the same sign along $x$. Its one-face subcomplex has one vertex, one loop and one disk attached by degree $3$ or $-3$, so $H^2(F;ℤ)=ℤ/3$. Integral Alexander duality would identify this with the reduced zeroth homology of its complement in $S^3$, a free abelian group. Thus the alternating order cannot occur.

If all occupied edges have just two occurrences, the repeated side in one of the triangles is automatically self-paired. This exhausts the edge multiplicities.

## From the smoothing to actual sphere tables

Use disjoint small vertex balls and edge tubes. In each transverse edge disk replace the sheet germs by disjoint arcs connecting the consecutive partners chosen above. Near each vertex the resolved sheet ends form disjoint circles in its link sphere. Span them by disjoint disks in the vertex ball, for example by removing innermost circles successively. Together with the truncated faces these disks give an embedded representative $Σ$ of the chosen abstract sphere $S$. Both sides of $Σ$ are balls by PL Schoenflies.

Unpair $F,G$ in the original face table. For each shore attach the two-tetrahedron cone on $S$, matching the two exposed parameter faces in their original corner orders. To check the resulting space, remove a smaller open ball about the centre of this cap. Its remaining collar has its inner faces joined to the old shore. Along face interiors this gives a collar of the corresponding smoothed side. At an edge with $2h$ transitions, the edge links from the shore are the intervals between the two ends of each of its $h$ sectors. The cap supplies intervals according to the chosen pairing. If the pairings agree, the joined links are $h$ separate circles, one for each sector. If the opposite pairing was chosen, they form one circle. The corresponding transverse disks are exactly the separate sectors or the single joined region on that side of the smoothed edge disk.

After those edge identifications, the shore portions of a true vertex link are the complementary planar surfaces cut out by the smoothed circles in the old link sphere. Each boundary circle corresponds to its own vertex of $S$ above this true vertex and acquires a separate cap-link disk. Each component with its disks filled is a two-sphere. The disjoint spanning disks used to define $Σ$ cut the ambient vertex ball into balls with the same boundary regions. Inserting a disk splits one ball and divides the corresponding region of the link sphere in two. The matching boundary charts extend over these balls. This identifies the truncated capped shore with the actual side of $Σ$. Restoring the central ball produces $S^3$.

When there is a self-pair, $S$ consists of two triangular disks with one-edge common boundary and distinct apexes. The tetrahedron $ABCD$ with $ABC$ glued to $ABD$ fixing $A,B$ is a ball with precisely this boundary. Its two boundary triangles each have their two radial sides identified. It can replace the cone relative to the same boundary chart, at one tetrahedron per shore. Its Regina isomorphism signature is `bGab`.

## A knot exterior at a singular interface

Take a tubular neighbourhood of a knot $K$ and taper its meridional disks to radius zero at one point $p$ of its core. Its pinched boundary is a sphere with two points identified. Take a one-edge equator $x$ based at a second point $q$. Cone this circle from each of the two parameter apexes that map to $p$. The two triangular sheets have edges $(x,y,y)$ and $(x,z,z)$, with $y,z$ separate edges from $p$ to $q$. Following $y$ and returning on $z$ gives a longitude isotopic to $K$. On the exterior shore the link of $p$ is an annulus. Truncating the pinched interface recovers the exterior of $K$.

There is a native chart for this example. Triangulate an ordinary boundary torus with two levels around its longitude and one edge around each meridian. The two annuli between levels have two triangles each. Collapse the meridian at one level to $p$. In each annulus one triangle maps to an edge and the other to its triangular sheet. Attach this map's mapping cylinder to the knot exterior with that marked boundary triangulation, then attach a ball with the two-triangle parameter sphere as boundary. In the cylinder every parameter triangular prism remains a ball when its lower face has an edge collapsed. Triangulate its side faces compatibly and cone its prescribed boundary, keeping the noncollapsed lower triangles whole. The local model at $p$ joins the two disks to the exterior link annulus, as in the tapered solid torus. The two sheet pairings separate the inside ball tetrahedra from the exterior shore. This example shows why the cap assertion concerns the resolved shores.

## Reduction to spheres with only small or torus cuts

Let $a_j$ count flagged sphere triangulations in which every dual two-edge cut either has a shore of at most three tetrahedra or gives a genuine embedded torus. Let $b_N$ count all flagged sphere triangulations. There is an absolute constant $C$ such that, with $M_N=\max(1,\max_{j\le N} a_j^{1/j})$,

$$
                         b_N\ \le\ C^N M_N^{5N}.
$$

In particular these two stocks have an exponential bound simultaneously. Any unbounded rate in the full stock forces an unbounded rate in the restricted stock, even if that rate grows arbitrarily slowly.

Split any sphere-type cut with at least four tetrahedra on each shore. Use the one-tetrahedron folded cap when the smoothing self-pairs sides. Otherwise use the cone on the double of a triangle, whose two tetrahedra share three internal dual edges. This also applies to a spherical cut on three distinct physical edges. A previously added cap always survives intact in exactly one child. A one-tetrahedron cap cannot be split, and a separating two-edge cut cannot put the endpoints of three parallel dual edges on opposite shores. In both cases every internal cap pairing survives. Only the exterior faces of an earlier cap can be affected later.

Each new child has at least five tetrahedra and strictly less size than its parent. If a component of size $n$ splits into children of sizes $n_1,n_2$, then $(n_1-4)+(n_2-4)\le n-4$. Thus for $N\ge5$ the number of terminal blocks is at most $N-4$. Each terminal size is at most $N$, and the total terminal size is at most $N+4(N-5)\le5N$. The smaller sizes can be absorbed in the absolute constant.

The terminal blocks and splits give a tree. Whenever a current block is split, replace its tree vertex by two vertices joined by a new edge, and attach each previous incident edge to the child containing its surviving cap. At termination every tree edge therefore has a disjoint marked cap at each end, with two exterior parameter faces per cap. The top block retains the input flag. Flag each other block at its incoming cap and order its children by the canonical tetrahedron and face names obtained from that flag. A bounded alphabet per tetrahedron and face specifies all cap cells, the internal cap pairings and their incoming or outgoing roles. The two cap types are included in this data. A bounded number of corner and bank maps per tree edge specifies the two original cross-shore pairings in the exterior cap coordinates.

This encoding also handles two caps sharing an exterior face pairing. Treat the two exterior facet occurrences of each cap as terminals and discard its internal facets. Retain the terminal blocks' face pairings, including pairings between terminals. For each tree edge, add the two recorded links between the terminals of its two caps. Each terminal now has degree two. Each facet occurrence of a retained original tetrahedron has degree one. Follow from such an occurrence to the other end of its path and compose the triangle maps to recover its original mate. Undoing one split merely shortens these paths by substituting its cross-shore pairings. Induction in reverse split order proves the recovered table is the input. A cycle consisting entirely of terminals contains no original facet occurrence and contributes no pairing. This description requires neither a chronology on the tree nor a clearance condition between caps.

There are at most exponentially many plane tree shapes, positive compositions of total size at most $5N$, bounded decorations and tree edge maps, all with exponent $O(N)$. For any specified list of sizes, the product of terminal inventories is at most $M_N^{5N}$. The displayed estimate follows.

## Same-cutoff recovery with a vanishing additive error

Allow one more tetrahedron on a small shore. Write $a^{(4)}_n$ for the flagged spheres whose two-edge cuts either give an embedded torus or have a shore of at most **four** tetrahedra. At any finite cutoff $L$, put

$$
 Q=\max\left(1,\max_{n\le L}(a^{(4)}_n)^{1/n}\right),\qquad
 T=\max_{n\le L} b_n^{1/n}.
$$

Uniformly over cutoffs with $Q$ tending to infinity,

$$
                             Q\le T\le Q+O(1/Q).
$$

Split only when both shores have at least five tetrahedra. Every child then has size at least six and smaller than its parent. In a terminal table of size $n$ there are at most $Cn$ candidate cap positions for an absolute integer $C$. A folded cap is determined by a tetrahedron and a specified internal self-pair. A cone cap is determined by one tetrahedron and its three specified pairings to a common neighbour. These descriptions include the actual bank locations. A child record has a full flag in its incoming cap. Given the flag, the incoming cap position and the corner maps across the split have at most a constant number of possibilities, charged on the edge from its parent. All outgoing sites are listed in canonical order from the flag. Thus no per-tetrahedron decoration is needed when a block has no occupied sites.

Give a size-$n$ block weight $z^{n-4}$ for $0<z<1$. The sum of terminal weight exponents is at most $N-4$ for each tree representing an input of size $N$. For $6\le N\le L$ each such tree therefore contributes at least $z^{N-4}$. Increasing the absolute $C$ to include the corner maps, the positive tree series is bounded by the iteration from zero of

$$
 \Phi_L(X)=\sum_{n=6}^L a^{(4)}_n\,z^{n-4}(1+CX)^{Cn}.
$$

The terminals with no children and the original flag at the root use the same inventory. The decoder above ensures that for any $u>0$ with $\Phi_L(u)\le u$ we have $b_N z^{N-4}\le u$ for each $6\le N\le L$. This weighted assertion needs no equality between $N-4$ and the sum of terminal exponents.

For brevity write $q_n=(a^{(4)}_n)^{1/(n-4)}$ for $n\ge6$ and $Q'=\max_{6\le n\le L}q_n$. The [manifold counting bound](../sharp-multiscale-planar-links.md) gives $a^{(4)}_n\le(K_0 n^{1/3})^n$, absorbing the flag into $K_0$. Consequently $q_n\le K n^{1/3}$ for an absolute $K$, since $(K_0 n^{1/3})^{4/(n-4)}$ is bounded. For $n\le(Q/K)^3$ this gives $q_n\le Q$. Above that threshold, $q_n\le Q\exp(4\log Q/(n-4))$. For all sufficiently large $Q$, one of the sizes $n\ge6$ attains the unshifted maximum. It follows that

$$
                       Q\le Q'\le Q+O((\log Q)/Q^2).
$$

Set $u=(a^{(4)}_6+1)/Q^2$ and $z=1/(Q'+H/Q)$, where $H$ is a sufficiently large absolute constant. Since $Q'/Q\to1$, taking logarithms gives $Q'w\le1-Q^{-2}$ for $w=z(1+Cu)^{3C}$. Also $n/(n-4)\le3$, so $\Phi_L(u)\le\sum_{n=6}^L a^{(4)}_n w^{n-4}$. The terms through nine contribute at most $a^{(4)}_6/Q^2+O(Q^{-3})$. For $10\le n\le\sqrt Q$ bound each term by $(KQ^{-5/6})^{n-4}$, whose sum is $O(Q^{-5})$. For $\sqrt Q<n\le (Q/(2K))^3$ use $2^{-(n-4)}$. Beyond that threshold the sum is $O(Q^2\exp(-cQ))$ for an absolute $c>0$, by summing $(Q'w)^{n-4}$. These bounds prove $\Phi_L(u)\le u$ for large $Q$.

Now $u,z<1$, so $b_N^{1/N}\le1/z$ for every $6\le N\le L$. The finite rates through size five are eventually below $Q$. Together with inclusion of the restricted stock this proves the claim at the same cutoff.

## Native verification

The [Regina census verifier](verify_repeated_edge_sphere_caps.py) tests all 2,141 unoriented sphere tables through five tetrahedra. It groups repeated-edge triangles by their odd physical edge, unpairs each candidate, and retains the two-edge bonds. For each trial cap it compares the directed edge occurrences and verifies that its pairing at each old edge is one of the actual two shore-sector matchings. All 6,325 bonds admitted a cap producing two recognized three-spheres. The one-tetrahedron folded cap worked for 6,054, and the other 271 used the cone on the doubled triangle. Distinct face pairs in one representative contribute separately.
