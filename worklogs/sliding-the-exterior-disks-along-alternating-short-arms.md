# Sliding the exterior disks along alternating short arms

The two-bank ear chart admits an order with a bounded arm at every transition, alternating between the source and target banks. Its static numerical matching already determines the order up to a starting slot. The bounded arms support simultaneous disk band sums in the blue exterior. Cutting just these band sums leaves a solid torus, with the job sequence represented by the cyclic order of its ball pockets. The numerical registration of those pockets is a further counting requirement.

## The inventory

Put the source slots into successive pairs $A_0,\ldots,A_{p-1}$ and the target slots into successive pairs $B_0,\ldots,B_{p-1}$. Each slot is an ordinary three-position numerical ear. Choose two permutations $a,b$ of $0,\ldots,p-1$, with subscripts read cyclically and $p\ge2$. Order the two slots of $A_{a_i}$ in the direction of $b_i-b_{i-1}$, and the two slots of $B_{b_i}$ in the direction of $a_{i+1}-a_i$. In the order on each pair denote its first and second slots by superscripts 0 and 1. Write the two jobs

$$
 (A_{a_i}^{0},B_{b_{i-1}}^{1}),\qquad
 (A_{a_i}^{1},B_{b_i}^{0})
$$

for each successive $i$. There are $m=2p$ jobs. On the first transition inside a pair of jobs the source moves by one slot and the target moves in the same direction. On the transition to the following pair the target moves by one slot and the source moves in the same direction. Thus successive chords cross, and each ear occurs exactly once. The numerical two-arm induction and the sheltered printed-rose disks apply with the seed entrance through $H$. [Numerical induction and disk flags](disks-for-the-exterior-of-the-printed-rear-rose.md)

To read the two permutations, start at the designated first source slot. Step to its partner in its fixed adjacent source pair, cross its numerical match, step to that slot's partner in its fixed adjacent target pair, then cross the numerical match back. This gives the next first source slot. After $p$ steps the walk returns to its start. It has read both block orders. An unrooted numerical matching therefore has at most $2p$ inputs with the fixed bank coordinates, and the stock contains at least $(p!)^2/(2p)$ numerical matchings. The directions inside the pairs are set by the displayed construction and cost no further choices.

## The two ends of a short arm

Use the names $Z_j,h_j,P_j,Q_j$ and $D_j$ for the rear centre, switch midpoint, joined tip, printed guard and exterior disk of job $j$. Cut the blue exterior $E$ on the complete proper disks $D_j$ to get the ball $B$. The two copies of each disk are its shores. In the suspension link of $Z_j$ the true numerical route is the equator. For $j>0$, $D_j$ meets this equator at its $h_j$ direction, through the two $tZ_jh_j$ faces. The previous disk meets it along the $P_{j-1}Q_{j-1}$ interval through the $Z_jP_{j-1}Q_{j-1}$ face and its two $tZ_j$ corners. The rest of the equator consists of the source and target paths between those two cuts. A step across an equatorial edge $e$ uses one true mixed-face segment in $Z_j*e$. The paths in different caps have disjoint interiors.

The two ends with the same bank name reach the same shore of a middle disk $D_j$. One way to check the side is to follow the unprinted source guard $b$ and the other target guard $C$ at the surviving $h_jP_j$ seam. In the $th_j$ link the two cut directions $P_j,Q_j$ separate the source guards $b,g$ from $C$. When the rear route uses $h_jQ_j$, its source-side lift is on the $g$ side. Thus the source arm of $Z_j$ is on the $b$ side of the surviving seam. The true $h_jP_jb$ face continues this side to $P_jb$, and the numerical $P_j b k$ triangle continues it to the source $P_jk$ direction. At discharge, the two $P_jQ_j$ sectors on the numerical rim have the order $k_s,t_s,Z_{j+1},t_t,k_t$ in the link of that true edge. The two disk faces there are $mP_jQ_j$ and $Z_{j+1}P_jQ_j$. The source rim arm adjoining the latter face is on the $k_s$ side, whether it first reaches $P_j$ or $Q_j$. This identifies the two source ends. The other two ends are on the target shore. These side tests use the native seam faces and the two different $k$ incidences in the disk certificate. [Edge-link lists and discharge](disks-for-the-exterior-of-the-printed-rear-rose.md)

For the adjacent pair of slots, following the short arm from $h_j$ reaches the terminal $P_{j-1}Q_{j-1}$ interval in at most four segments. There is one step to the current flanking guard and one numerical gap to the guard of the preceding slot. The remaining approach uses the preceding tip or its one printed detour. It never passes an intervening site. The two successive **designated** short arms meet different shores of their common middle disk, since the bank changes. Their closed strips can therefore be chosen pairwise disjoint, including at the endpoints.

## The disk slide and its price

For each $1\le j<m$, on the boundary sphere of $B$ join the two incident scar disks by a thin strip about the designated short arm. Their union $W_j$ is a disk. The $W_j$ are disjoint. Push each $W_j$ slightly into $B$ with its rim fixed, giving a properly embedded disk $F_j$ after reattaching the old one-handles. Each $F_j$ is a boundary band sum of $D_{j-1}$ and $D_j$ with the actual two attaching shores. The disjoint strips and the push-offs use $O(m)$ flags altogether because the old clipped disks have bounded size and each strip uses at most four native segments. Thin product collars of the marked disks and strips give a simultaneous refinement at this price. [Relative mesh at the marked windows](compressing-the-two-balls-along-a-scar-forest.md)

Cutting $B$ on the pushed-in disks separates one outer ball and $m-1$ ball pockets. Pocket $j$ contains precisely the two scars joined at transition $j$. Restore the old disk cylinders. An interior cylinder for job $i$ attaches pocket $i$ to pocket $i+1$. The first cylinder attaches the outer ball to pocket 1, and the last attaches pocket $m-1$ to the outer ball. The union of balls and cylinders is a regular neighbourhood of an $m$-edge cycle, hence a solid torus. Leaving any one specified old disk cut breaks the cycle into a tree of balls and gives a ball. Consequently the $m-1$ band sums together with that one old disk form a complete system for $E$. The old cylinder faces can be retained as marks, so the order of the pocket copies of the $F_j$ is readable along this cycle.

The other copy of each $F_j$ lies on the outer ball and carries the two spots at its numerical block. The cyclic pocket order by itself supplies no correspondence with those outer copies. Even with source and target pockets distinguished, a free correspondence of the two lists has factorial cost within each bank. The one residual handle does not give a one-pair inverse for the original matching unless an additional construction restores or registers the band-sum disk pairs.

## Native check

The checker follows the actual $Z_j*e$ segments from the specified source and target flanking guards. It checks both shore labels across each job, disjointness of the designated pairs of shores, and the cycle and tree of restored old cylinders. At width 4 and seed 3 it recognizes the 654-tetrahedron raw sphere and finds short lengths $3,3,3,2,3,3,3$. Widths 6, 12 and 16 with seeds 4, 2 and 4 also passed the shore and pocket checks on stored raw tables, with maximum arm length three.

```sh
python worklogs/verify_alternating_short_arm_slides.py --width 4 --seed 3
```

[Native alternating-arm checker](verify_alternating_short_arm_slides.py)
