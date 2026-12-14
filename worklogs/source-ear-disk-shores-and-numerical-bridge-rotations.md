# Source ear disks and numerical bridge rotations

In a native ear sphere with an arbitrarily ordered source bank and a short target bank, the two target guards of an ear approach the same side of its nine-face source disk. The pole turn through $t,k,u,v$ at either source guard approaches the other side. Replacing the nine faces by the three faces from $t$ puts one true ray from the ear midpoint into its own private chamber at $t$ and the other into a common exterior chamber. These two kinds of cuts retain different local data. The costs below distinguish a turn along one inter-site edge from a proposed simultaneous shortening of many such turns. [Native checker](verify_source_ear_disk_shores.py) · [Numerical ear and rear patches](mirrored-sentinel-ears-have-a-dual-unlink.md)

## Fixture and local cuts

For $b$ data rows take $p=2b+2$ heights $b+1,b+2,\pi(1),b+3,\pi(2),\ldots,\pi(b),2b+2$. Write $a_i=3(p-h_i)$ and $y_i=6p+6(p-1-i)$. The numerical ear roots of the successive jobs are

$$
 (a_i,y_i),\qquad (6p-3-a_{i+1},y_i+3),
$$

with the subscript cyclic. Use the direct lower cap on the numerical boundary arms and the standard rear seam. Each ear has source guards $a,b$, paired tip $P$, target guards $c,d$, midpoint $h$ and rear apex $R$. Take the raw caps before the run exchanges. The red vertices are all source-rim vertices, including the paired tips. The two guards of a source site are joined to the preceding and succeeding sites by true numerical edges, called bridges below.

For the nine-face source disk use the three faces of the ear against $h$ and the six faces of the rear repair. Its boundary is the circle of three true numerical edges through $a,P,b$. In the link of $h$ the disk cuts a circle. The checker takes the components after this cut and compares the actual rays $hc,hd$ with the first turn from $h$ at each of $a,b$. On the 231 stock both target rays have the same component at every job. The turn to $t$ at either source guard is on the other shore. The numerical pole chain starting there passes successively through $k,u,v$. The opposite-sector test includes the identity of the $h$-ray in its corner triangle.

For the alternative disk take $taP,tPb,tba$. Each radial edge occurs twice, with the same true index in its two faces. At $t$ the three directions make a circle. Circles for different ears are disjoint, so the cone points can be separated in a small ball. On 231 there are sixteen such circles, with seventeen complementary components. In each job precisely one of the two $th$ rays and one of the two $tR$ rays enters its private component. Their other rays, the target-guard rays and $tk$ enter the common component. Each source-guard ray lies on the boundary of its private component. Pushing the disk copies to different depths in the ball preserves which components contain these directions on the boundary sphere. This observation alone makes no identification between the two copies of a cut disk.

For each of the three low events, test its two participating jobs and both source guards. Cut the triangulated guard link into sectors along the three-face disk traces, and delete red directions. The shortest remaining path from the $h$ direction to the $k$ direction has between 8 and 14 edges on this fixture. Thus the original pole edge $tk$ and the presence of both $th$ rays do not supply the proposed two-step turn at the source guard. The test uses the actual link one-skeleton with cut sectors. Other ambient paths and other triangulations have their own costs.

## Rotating along a true bridge

For a bridge between two spatially consecutive ears, allow a two-edge turn at each end in its guard link. The first step leaves $h$ on the target shore of the nine-face disk through a nonred direction. The second reaches the bridge direction. Keep every possible end sector, then measure the minimum circular distance between the two sets in the true link of the bridge. On 231 all fifteen bridges have such turns. Their total distance is 62. The two bridges on the first data bank connecting chronological rows $(4,8)$ and $(4,12)$ have link sizes 30 and 34 and minimum distances 4 and 14, respectively. This counts intervening tetrahedral sectors. The local turns are additional.

Before an ear cap visits a bridge its polar link has a fixed part through $v,u,k,t,H$. Each traversal splits the structural $m$ occurrence and installs the two sectors at its new cap centre $z_r$. Later visits always enter on the structural shore. Thus the rest of the final link alternates true $m$ occurrences with the $z_r$ of the covering rows in chronological order, up to reversal. Each high visit to the first data bank extends beyond every low bridge. Both rows at that high traverse the interval. The same argument applies to the second bank with the shifted high indices.

Here is the counting consequence for an individual-bridge construction. Suppose at each data site the chosen bounded corner reaches an angular position at most $C$ high visits from its own chronological time. Suppose the cost charges the intervening angular sectors separately on different bridges. Write $t_i\in\mathbb Z/b$ for the time rank of the data site of spatial rank $i$. With $L$ the total rotation cost on these bridges,

$$
 \sum_{i=1}^{b-1} \operatorname{dist}_{\mathbb Z/b}(t_i,t_{i+1})
       \leq L + O_C(b).
$$

Indeed either arc around the bridge encounters the high visits in the corresponding chronological interval, with at most $2C+O(1)$ lost at the ends. The fixed polar part can be used to pass through the time wrap. The two-edge turns in the listed data examples meet this temporal condition. The statement for a different class of shortcuts requires that condition to be checked.

An initial rank, the signs of the $b-1$ shortest cyclic increments and their nonnegative magnitudes specify the entire permutation. Stars and bars consequently bounds the number of possible records by

$$
 b\,2^{b-1}\binom{b+\lfloor L+O_C(b)\rfloor}{b}.
$$

With separate charges for the bridge sectors this is at most exponential in $b+L$. If a construction instead charges at least a constant times the sum of $\log(1+d_i)$ for the chronological increment magnitudes $d_i$, a prefix code for the signed magnitudes gives an exponential bound in that charge plus $b$ as well. These bounds permit arbitrary partial choices of signs and ties. They do not price a joint move sharing the cost of many different bridges.

A long rotation projects to a sequence of pole-to-centre bigons, one per covering cap. For a fixed row these are the same two true $mz_r$ edges at every visited bridge. They miss all the nine-face source disks. If those disks form a complete system in the blue exterior, each such loop lies in the cut ball and is nullhomotopic there. Replacing parallel copies at many bridges by a shared filling still requires a relative construction that preserves the ordered target marks and the ports at both ends. The rotation count does not settle this simultaneous case.

## Two source ears sharing a guard

There is also a raw 1,448-tetrahedron 231 fixture with source roots twice their spatial indices, so the last guard of each source ear is the first guard of the next. The target ears retain separate guards. For adjacent source sites write $P_l,P_r$ for their tips, $g$ for their common guard and $a,b$ for their other guards. In the true link of $tg$ the eight directions, up to cyclic order and reversal, are

$$
 P_l,k,P_r,h_r,b,H,a,h_l .
$$

The four radial faces of the two $t$-cone disks meet that link at $P_l,P_r,b,a$. The sector containing $h_l$ and the sector containing $h_r$ are distinct. The intervening sectors contain $k$ on one side and $H$ on the other. In the full $t$-link the two $h$ sectors belong to distinct private components, while the $k$ and $H$ sectors belong to the same outside component. The true $tg$ germ is on the boundary of all three. A passage using the common material name $g$ therefore needs an actual continuation at one end of this radial edge. In the cut link of $g$, with red directions deleted, the shortest $h_l$ to $h_r$ paths have 6 and 16 edges at the data gaps of 4 and 8 chronological rows. These paths use the lower pole and the intervening cap centres. Consecutive high sites have a two-edge turn in this example.

Locally the two ear pages define nonalternating pairs of radii in a disk normal to $tg$. The disjoint rounding that joins the two radii of each original ear encloses its own private sector. Joining across the two ears instead can open a passage between those sectors. A cap enclosing the two islands then has the band sum of their circles as boundary. Replacing both source disks by this single band sum only supplies one linear relation on their two original red cycles. Retaining a second relation and a common passage requires another attachment outside this local cap.

## Propagating a source contact through the polar strip

There is a local obstruction even when a blue midpoint is made incident to the numerical edge $uv$. Write the source triangle as $T=(g,P,b)$, and bisect the true $tg$ edge at a new red $x$. Suppose the face $xgP$ has opposite vertices $h,k$. A $2$–$3$ move adds $hk$ and leaves the red cycle $U=(x,g,P)$. The true link of $xP$ consists of the three sectors $(t,h),(h,k),(k,t)$. Its meridian is parallel to the corresponding blue triangle boundary. Its $th$ edge is the source occurrence. The $tk$ corner in this meridian lies in the source numerical sector.

The three faces $h*U$ span $U$. They meet the original source nine-face disk in $hgP$. Replacing that face of the source disk by $hgx,hxP$ gives a ten-face disk $D'$ spanning the symmetric difference of the two red cycles. In the link of $h$ its arc runs through $x$ between $g$ and $P$. In the native 231 chart, after all sixteen such flips, $hk$ belongs to the same $D'$ shore as both target guards at each of the six tested low jobs. The source $th$ direction remains on the other shore.

Now suppose the face $kgP$ has opposite vertices $h,u$ and, after its flip, the face $ugP$ has opposite vertices $h,v$. The two moves add the blue edges $hu,hv$ and the blue face $huv$ at that source position of $uv$. They leave the target guard $c$ and the true edges $hc,vc$ available. The resulting three-edge loop $J=hvc$ has mod-two linking number one with $U$. Indeed the disk $h*U$ meets $J$ only at $h$. In the link of $h$ this disk traces the triangle of directions $x,g,P$. The two polar moves successively insert $u,v$ inside this triangle, on its $k$ side. The original direction $c$ lies outside. Thus $J$ crosses the spanning disk once. This calculation does not require choosing the full system of cut disks.

One can see the two losses separately. To span $U$ downstream, use $kxg,kxP$, the two $ku$ faces toward $g$ and the source occurrence of $P$, the two $uv$ faces toward those same directions, and $vgP$. The $h$ shore retains both the target and the new $huv$ face. The two radial $uv$ faces cut its source occurrence off on a private copy of the numerical edge. An upstream disk uses $kxg,kxP,hkg,hkP,hgP$. At $h$ the $u,v$ directions are separated from the target guard. Each behavior occurs at all three lows of the 231 native chart. The linking calculation applies whenever the stated local moves and true incidences hold, including other choices of complete disk basis. It leaves open fillings on a second copy that preserve all front marks.

Run the checker with a Python interpreter containing Regina, from the repository root.

```sh
python worklogs/verify_source_ear_disk_shores.py 2 3 1
python worklogs/verify_source_ear_disk_shores.py --shared 2 3 1
python worklogs/verify_source_ear_disk_shores.py --polar 2 3 1
```
