# Four-face clock disks on the shaved guard bank

Each even row of the shaved four-bank chart has three bounded meridian disks in the blue exterior. Their boundary circuits in the red complex occur at the source guard pair, the target guard pair and two fixed sentinels. The sentinel circuits also give a chronological prefix formula over $\mathbb F_2$. The statements use the true guard edges, pole cones and rank certificate of the [shaved construction](verify_shaved_epoch_disks.py).

## Fixed sentinels and the prefix

Write $m=2r$ for the number of writes, $T_i$ for the archived poles and $T_{-1}=H$ for the seed hub. The guard belt, $H$ and the odd $T_i$ are red. The even poles are blue. Take a red midpoint $a$ on the inter-ear belt edge immediately before the even source bank and a red midpoint $b$ on the inter-ear edge immediately after it. Subdividing these two edges preserves the red regular neighbourhood. It costs $O(m)$ tetrahedra since a reset adds one sector per inter-ear edge. The construction changes guard diagonals inside ears. On these inter-ear edges the seed cap has the $H$ sector, and every archive inserts its new pole next to the active end. Thus each of their edge links contains the uninterrupted track $H,T_0,T_1,\ldots,T_{m-1}$, with the same true chronological pole edges at both ends of the bank. The sentinel midpoints lie outside every fired ear.

For odd $s$ take the four-edge red loop $\beta_s=aT_s bHa$. For an even write $i$ let $B_i^S$ be the two-edge red circuit on the virgin and spent diagonals of its source ear. In the red homology,

$$
   [\beta_s]=\sum_{0\le i<s,\ i\ {\rm even}} [B_i^S].
$$

Indeed cone the $a$-to-$b$ guard subpath at time $s$ to $T_s$, and the initial subpath to $H$. The radial boundary of this pair of chains is the four-edge loop. The two numerical boundaries differ by exactly the diagonal replacements of the even source ears fired before $s$. Both ears of the odd write lie outside the subpath. At that write the red cone includes both versions of its own two diagonals, which consequently introduces no ambiguity here. The complete source-disk system makes the $[B_i^S]$ independent. Thus a marked family of these prefixes in the red handlebody intrinsically orders the even rows by their coordinates in the spatial bigon basis.

## A relative collapse onto the chronological graph

The red regular neighbourhood has an explicit spine. Keep the two sentinels and the $r+1$ paths $aHb$ and $aT_{2j+1}b$. Split the numerical guard belt into its two arcs between $a$ and $b$. The cone sectors on these arcs meet only in their sentinel spokes and common apices. On either arc process the cones in order $H,T_1,T_3,\ldots$. At an odd cone remove, with its incident triangle, the virgin diagonal of each of its own ears on that arc. These edges are free at this stage. Every earlier cone has already been peeled there, and later cones see only the spent diagonal. The remaining portion of the current cone is the ordinary fan on the current arc.

Before the last cone, slit this fan on the virgin diagonal of the next even job on the arc. This is its source ear on the inner arc and its target ear on the outer arc. Its earlier incidents have been removed and all later incidents use the spent diagonal. The current triangle and its base therefore form a free pair. Peel the two remaining portions of the fan towards their respective sentinel, pairing each triangle with the newly free radial spoke at its inward end. This retains both sentinel spokes. At the last cone, make the slit on the first belt edge next to a sentinel and peel the same way. The remaining numerical edges form trees, each meeting just one sentinel. Pruning them gives exactly the stated graph. They can instead be retained as ordered trees on the spent guard edges.

This is a sequence of simplicial elementary collapses relative to the two-sentinel graph. In particular its regular neighbourhood is a handlebody with this actual graph as a spine. The clock order on the sentinel spokes and the original spatial order on the guard edges are distinct registrations in a filling argument.

## The third meridian

For even $i$ put $\alpha_i=aT_{i-1}bT_{i+1}a$. The consecutive prefix formula gives $[\alpha_i]=[B_i^S]$, including the first interval with predecessor $H$. Moreover $T_i*\alpha_i$ is an actual four-triangle disk. Each consecutive pair $T_{i-1},T_i$ and $T_i,T_{i+1}$ is supported by a tetrahedron on each sentinel's original inter-ear edge. Its subdivision supplies the required triangles. At $T_i$ the two sentinel directions and the two chronological directions are distinct. The four interior radial edges each occur twice and the four outer edges once.

Truncate the disk at the red regular neighbourhood. The result is a proper meridian of the blue exterior. For a given row the two spatial two-face meridians and this clock meridian meet at their blue apex before separation. Their three simple link circuits have disjoint vertices because their directions go to the two guards of each of the two ears, or to the sentinels and chronological poles. Replace their cones in a small apex ball by disjoint disks on the same circles, using successive innermost circles in its boundary sphere. Different rows have different blue apices. Any other intersections of their original faces are red and disappear on truncation. The local separation retains the three circles with bounded mesh per job.

The clock disks themselves form a complete system. Their classes on the blue side are independent by the red boundary computation and Mayer–Vietoris for the given sphere. The blue exterior already admits a complete spatial disk system of size $r$. Cutting on the $r$ clock disks accordingly leaves a connected genus-zero boundary and gives a ball by PL Schoenflies.

Cutting all three disks per row gives $2r+1$ balls. Start from the complete source cut and add the other disjoint disks, each of which splits one ball. In their dual graph the three edges of each row form a triangle. The full belt version of the cone comparison identifies the sum of the source and target bigons of row $i$ with zero. To see this without introducing an odd variable, use the two full belt circles before and after the even write. They both bound the neighboring odd pole cones, choosing the pre-write version at the following odd row and the post-write version at the preceding odd row. This leaves just the two changes of the even row. Initial belts use $H$. All three properly embedded disks of the row therefore have the same relative class. Since the source disk classes form a basis, a dual family of blue one-cycles projects to exactly the individual row triples in the graph. Its cycle rank is $r$, so these disjoint triples are a basis and no proper subset of a triple is a cycle. The triangles can meet at cut-ball vertices. In the checked four-, six- and eight-write examples every triangle touches the same numerical ball.

The two neighboring clock rims use the same true red edge $aT_{i+1}$. Its link after inserting the midpoint is the four-cycle on the preceding blue pole, one original guard, the following blue pole and the other original guard. Both guards are red. The two blue clock flags therefore lie in different sectors of the red-edge complement. The prefix proof uses the red homology or a parameterized copy of its boundary. It does not by itself order the two separated flags in the capped blue cut ball.

## Native check

The checker constructs the shaved table directly, inserts both sentinel midpoints, performs the indicated free pairs relative to the chronological graph, verifies the four face boundaries and the three disjoint apex circuits, reduces each proposed prefix modulo the true red triangle boundaries, and computes the dual graph through the tetrahedron sectors. The following inputs give respectively five, seven and nine cut balls.

```sh
python worklogs/verify_shaved_epoch_clock_disks.py --width 2 --seed 1
python worklogs/verify_shaved_epoch_clock_disks.py --width 3 --seed 4
python worklogs/verify_shaved_epoch_clock_disks.py --width 4 --seed 3
```

[Clock-disk and prefix checker](verify_shaved_epoch_clock_disks.py)
