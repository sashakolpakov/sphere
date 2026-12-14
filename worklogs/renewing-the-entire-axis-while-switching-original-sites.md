# Switching arbitrary original sites on a renewed axis

Let $Q$ be a circular list of $3n$ distinct materials. Site $s$ consists of a tip at position $3s+1$ and guards at $3s,3s+2$. Given an ordered list of $d$ disjoint pairs of sites, one can identify each pair of original tips in a triangulation of $S^3$. A fixed true edge $uk$ retains the entire original circular list with exactly the prescribed equalities. There is also a material time path $v,r_0,\ldots,r_{d-1}$. The fused tip $P_j$ at write $j$ is adjacent to $r_j$. No crossing condition on successive pairs is needed.

The raw cost is

$$
N=18n+\sum_{j=0}^{d-1}(3n-2j+30).
$$

Two optional four-edge vertex splits for each $j\ge2$ confine the temporal neighbours of $P_j$ to $v,r_{j-1},r_j$. They preserve its two numerical occurrences and the actual edge $r_jP_j$. On two named size-$d$ banks the independent orders of the banks therefore give $(d!)^2$ different readings with a marked time path and an oriented, based numerical edge. The quadratic raw term remains.

## The working edge

Start with the join of $Q$ to the six-cycle $m,v,u,k,t,H$. This is the sphere chart with the polygonal disk $H*Q$ coned from $m,t$. Initially the working edge is $mv$. The induction keeps a true working edge $mK$ whose link is $Q$ with exactly the spent tips deleted. Its circular rim has distinct materials. In particular its edge star is an embedded ball, regardless of other true edges with the same endpoint materials.

Bisect $mK$ at $r=r_j$. The two half-axes have the same rim. At each selected triple $a,x,b$ flip the face $mrx$, whose opposite vertices are $a,b$. This makes the diagonal $ab$ and the two ear tetrahedra $maxb,raxb$. Flip their common base $axb$. The resulting degree-three edge $mr$ is a private copy at this site. The surviving main $mr$ has $ab$ on its rim. The two private copies are jointly parallel. For each site the faces from its new edge and from the main $mr$ to the same guard $a$ share their true $ma,ra$ sides. Their union is a bigon between the two edges. The two sites give pages with disjoint interiors and common main edge.

Switch the true slit faces $mrx$ from these private edges. The two temporary degree-three edges form one degree-six edge, which is bisected at $h$. The two selected tips become the single material $P$. The compact exterior after switching parallel strands is $T^2\times I$. At $m$ use the seam bigon $h,P$. At $r$ use the four-edge circle $h,a,K,c$ where $a,c$ are guards of the two selected sites. The two guard-to-$K$ segments come from the untouched cone on the rim of the $rK$ half-axis. Their directions at the guards attach to the two distinct cut-open seam positions at $h$. Equivalently, cut the end torus along the seam before forming the four-edge circle. Its complementary path joins opposite copies of the cut point. Thus it has geometric intersection one with the seam. Filling both ends gives $S^3$. The native replay follows true face flags when more than one face has the same three materials. [Compact exterior and slopes](crossing-ear-matchings-with-a-geometric-cost.md#the-compact-exterior-and-the-two-slopes)

Neither cap uses a face at the main $mr$. The circle on this axis now omits precisely the two just-spent tips, and the next step takes $K=r$. The numerical $uk$ is disjoint from these moves. Its two selected positions take the same material under the switch and every other position keeps its material. The initial sphere has $18n$ tetrahedra. Stellar subdivision of the working edge adds its entire degree $3n-2j$. The two pairs of ear flips add four tetrahedra, the private axis bisection adds six and the two caps add twenty.

## Separating the long histories

Fix one of the two original sites of $P_j$. In its vertex link, the old layers contain the disk

$$
\{a,b\} * [v,r_0,\ldots,r_{j-1}].
$$

For each older step, stellar subdivision of the working axis leaves the triangle with either guard and the two successive time directions. A later cap can open a face on a guard but does not touch the star along the true guard-to-virgin-tip rim edge. Thus the adjacent triangles within this strip retain their common edges. Each time direction is different, and the guard directions give its two apices. The other site has its own strip. The $v$- and earlier time-directions in the two strips are distinct true edges to $P_j$, even where their remote endpoint materials agree. The pre-existing faces containing $uk$ and the latest direction to $r_j$ occupy the complementary part of the link.

For $j\ge2$ split $P_j$ along each strip boundary $v_s,a,(r_{j-1})_s,b$. Each split adds four tetrahedra. The central daughter sees both original $uk$ faces and the latest time edge. Older time layers at that site see the corresponding history daughter. The two end directions of a strip survive on both daughters. Thus the latest neighbour along the marked time path identifies the write, including $j=0,1$ where the short histories need no modification.

One palette colours $m$, all guards, all unused tips and all history daughters red. The remaining materials are blue. In every interior layer of a long history the two spatial corners are red, so the only pure blue cells there are temporal edges and their endpoints. Each time step has a bounded number of true copies of its temporal edge: the initial stellar subdivision supplies one, and only that step's local cap at its endpoint can split its direction. The next subdivision and all later caps are on newer working axes. Outside these layers each site contributes boundedly many blue flags at its ends and in the fixed seed chart. Consequently the pure blue complex has $O(n+d)$ simplices. This count concerns the induced complex; the underlying sphere still contains the displayed quadratic number of tetrahedra. Its exterior requires a separately priced filling to transfer the ordered readings to a small sphere.

The checker reports the mod-two red first Betti number separately from sphere recognition. With two additional unused sites, the default random orders of widths four and eight give respectively $4$ and $12$. The blue cell counts are $(33,126,90,0)$ and $(61,250,178,0)$, and the final sphere sizes after the history splits are $424$ and $988$. A rank measurement alone supplies neither a complete exterior disk system nor an inverse through a capped cut.

From the repository root run

```sh
python worklogs/verify_renewed_axis_original_ears.py --width 4 --seed 31
python worklogs/verify_renewed_axis_original_ears.py --width 8 --seed 31
```

The driver checks every intermediate sphere with Regina. It verifies the original numerical circle, the renewed working edge and the four true boundary flags of each history split. Its `construct(sites, jobs)` accepts arbitrary disjoint site pairs directly. [Native replay](verify_renewed_axis_original_ears.py)
