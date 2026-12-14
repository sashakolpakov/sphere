# Two station receipts with discharge through the previous guard

In the four-block ear construction the previous printed target guard can serve as the only repeated spoke on the working $tk$ circle. Every write produces a blue edge between two distinct, numerically indexed stations. The same rear pole $t$ works for the next write. There are complete exterior disk certificates with 14 faces for an interior row and 12 for the last row. [Native replay](verify_same_pole_guard_discharge.py)

## The two stations and the next contour

Use the unsplit printed-guard chart. For one write let $P$ be the joined tip, $h$ the switch midpoint, $g$ the source guard used in printing, $Q$ the printed target guard and $C$ the other target guard. Let $Z$ be the red centre of the direct rear cap. At this point $P,Q$ each have two positions sharing a single true spoke from $t$ on the $tk$ circle. The two true $kP$ edges belong to the two different slots. Each has the four numerical tetrahedra coming from its two rim neighbours and the two sides $t,u$ of $k$. Virgin-ear bypasses preserve these sectors up to the write. [Printed chart and two-sector incidences](disks-for-the-exterior-of-the-printed-rear-rose.md)

Bisect the two $kP$ edges at $a_s,a_t$, indexed by their source and target positions. Each replaces its own occurrence of $P$ on both $tk$ and $uk$. In the link of the common $tP$ edge there is one direction to each new station. A $0$–$2$ move at these directions produces the actual blue edge $a_s a_t$ and separates the two $tP$ pages. These operations add ten tetrahedra per write. The $tk$ circle now has a single repeated spoke, at $Q$.

Write $e$ for the external numerical neighbour of $Q$ beyond the target ear. The working $tQ$ edge has the consecutive segment below, up to reversal.

$$
                 g,\ k_s,\ a_s,\ P,\ a_t,\ k_t,\ e.
$$

The subscripts distinguish the two positions of material $k$. Bisection inserts the two new directions into the previously verified segment $g,k_s,P,k_t,e$. The $0$–$2$ at $tP$ uses opposite corners $a_s,a_t$ and leaves this $tQ$ segment intact.

At the next write follow the two numerical arms to the previous $Q$, one arm in each bank. Successive root coordinates change in the same direction in the four-block family. The source guard $g$ and target guard $Q$ lie on opposite physical flanks of their ears. Thus the two neighbouring letters of the contour at the previous guard are either $g,a_t$ or $a_s,e$. Either pair separates the two $k$ directions in the displayed link. The direct cap splits their shared spoke. Every other old working spoke occurs just once. The arms use disjoint bank intervals, skip the current $P$ and encounter the new $Q$ at most once. Their virgin-site crossings use the surviving guard diagonals. These are the local conditions for iterating the discharge. At the new switch the small $h,P,Q$ seam circle and the numerical contour have the same single geometric crossing as in the original four-block filling. The first write uses the seed hub. The replay checks simplicity of the true contour, the seven consecutive directions, both spoke profiles and sphere recognition at each rear filling. [Four-block induction and sphere gluing](disks-for-the-exterior-of-the-printed-rear-rose.md)

## The clipped disks

Take the blue faces $mCP,mPQ,mQC,hCP,hCQ$. Adjoin $thP,thQ,tPQ$ and the two $tZh$ faces as in the terminal disk before station printing. The $0$–$2$ separates the $tP$ incidences of $thP$ and $tPQ$. For either station $a\in\{a_s,a_t\}$ the two copies of $tPa$ fill the resulting bigon. This gives the 12-face terminal disk.

For an interior row, the following rear contour separates the $h$ and $P$ sides at its single visit to the old $Q$. With $N$ its new red centre, add the pair of $tNQ$ faces. They share the true $NQ$ edge and meet the two different $tN$ edges. They repair the two split $tQ$ incidences of $thQ$ and $tPQ$. Later passes through an old station or either discharged $Q$ slot peel off its single numerical $k$ sector. The retained side and corner faces lie outside that sector. The replay resolves all true face choices, verifies the 14- or 12-face clipped polygonal disk, and checks the two choices of station in every row. Different rows meet at most at $m$. Their triangular traces in its spherical link are disjoint and admit the usual simultaneous collar separation. [Clipping and separation at the front pole](disks-for-the-exterior-of-the-printed-rear-rose.md)

With red petal $B_i$ on the two true $tZ_i$ edges, the boundary projection is $B_i+B_{i+1}$ over $\mathbb F_2$, and $B_i$ at the terminal row. These independent relative disk classes give a connected cut manifold with sphere boundary. It is a ball by PL Schoenflies in the filled sphere. The blue complex and simultaneous disk charts have linear total flag cost. The long direct caps may still have quadratic total size in the uncompressed triangulation.

## Readout and count

On the labelled rim, width $p$ gives $m=2p$ writes. Four independently chosen permutations of $p$ distinct roots yield $(p!)^4$ chronological inputs. Forgetting time gives $(p!)^2$ spatial matchings, one bijection for each pair of blocks. In the uncut chart $a_s a_t$ reads each spatial pair directly on $uk$.

Cutting the disks can separate a receipt edge from a station's numerical sector. At the station chosen for the terminal repair, the receipt direction and the $k$ ray lie on opposite shores of the two added $tPa$ faces. The numerical $uka$ face puts the $u$ ray on the $k$ shore. The replay also tests the private graph of each row after the complete cut. It uses the three source and three target corners, $h$, the three private front-cap materials and both stations. It resolves every cut vertex by tetrahedron corners and reads the exact bank positions on $vu$ and $uk$. For each of the two consistent choices of repair station, no component of a tested row's private graph carries both bank labels. This leaves open routes through other blue vertices or other choices of disk system.

Guessing all scar partners incurs up to $(2m-1)!!$ choices. Its logarithm and that of the spatial inventory both equal $m\log m+O(m)$. The new edge and the persistent pole alone therefore give no superexponential lower bound for unmarked spheres.

With Regina and OR-Tools installed, run the checker from the repository root.

```sh
python worklogs/verify_same_pole_guard_discharge.py --width 4 --seed 7
```

This gives eight writes and an 882-tetrahedron sphere. Width 3 at seed 4 gives six writes and 586 tetrahedra. Width 5 at seed 2 gives ten writes and 1,228 tetrahedra. The seed selects a reproducible input from the four-permutation stock.
