# Printing and splitting a guard on the two numerical rails

An ear switch can put the **same target guard** at its source and target positions in the cyclic link of the original edge $vu$. The next switch still has a numerical route at $tk$. There are two versions of that route. One uses a doubled segment, and one splits the guard to obtain a single doubled spoke. In the split version the front ear repairs leave an independent linked loop per write in the checked tables. [Native sequence checker](verify_split_guard_ear_sequence.py)

## The four flips

Use the reflected long-source schedule from the [one-bank cut ball](a-cut-ball-from-one-numerical-ear-bank.md). Write $N$ for the newly identified tips and $h$ for the new ear midpoint. Fill the front pole $m$ on its two-face seam through $h,N$, using the flag cap. At $t$ choose a true face $thN$ whose opposite corners are a source guard $g$ and a target guard $Q$. Make the following four 2–3 moves. Each indicated pair consists of the opposite tetrahedron corners at the time of that move.

| Face | Opposite corners |
| --- | --- |
| $thN$ | $g,Q$ |
| $tgN$ | $k,Q$ |
| $kgN$ | $u,Q$ |
| $ugN$ | $v,Q$ |

In the $vu$ link these moves insert $Q$ between $g$ and $N$ at the source. The target retains its original occurrence of $Q$. All original sites can be read in their numerical order. The source placement and target placement are distinguished by bank. Among the materials seen twice at the source and target, the printed guard occupies a guard position at the target and the paired tip occupies a tip position. The checker reconstructs the entire $vu$ link up to cyclic shift and reversal after each write, including the inserted corner at every earlier source.

## The two rear charts

After the four flips there is a true face $tNQ$ with $k$ opposite on **both** incident tetrahedra. In the numerical link at $tk$, two consecutive spokes have welded occurrences at the latest $N,Q$. The doubled segment through these two spokes is one actual face direction. For the next rear cap insert $Q$ between $g$ and $N$ whenever that directed source segment appears in the old numerical route, reversing the insertion when traversing the opposite way. The route crosses the preceding welded segment as one true edge of the $t$-link. The checker verifies an embedded rear circuit, the two newest repeated true spokes, the common true face with its two $k$ corners and the discharge of all earlier coincidences.

For the single-spoke version, take the source tetrahedron with corners $t,k,N,Q$. The actual $kQ$ edge in the face $kgQ$ identifies which tetrahedron to use. Subdivide its interior at $W$. In the link of $Q$ use the six-edge circuit with directions

$$
t, h, N, g, k_{\mathrm{source}}, W .
$$

Split the vertex along that circuit. This adds six tetrahedra, in addition to the three added by subdivision. One daughter $Q_B$ has both true $vuQ_B$ faces. The other $Q_R$ has the source face $kgQ_R$. The new source route through the affected numerical segment reads $g,Q_R,W,N$. The target uses $Q_B$ in its original place. After closing the rear cap, only the current tip $N$ has a twice-used true spoke among the corners of $tk$. More distant rows can still visit both earlier numerical tip positions, using their distinct true spokes. The subsequent route's existence is checked on the actual link with its specified bypasses for unused tips.

If the rear circuit has length $\ell$, one complete write costs $24+2\ell$ tetrahedra with the doubled segment, or $33+2\ell$ with the split. These counts include the ear preparations, switch, front flag cap, four printing flips and direct rear cap.

## The split surplus and its reader

Colour the source numerical bank and all $Q_R,W$ red. All $Q_B$ are blue. Add the nine-face front disk on each source triple. It spans that triple's numerical guard diagonal and its two edges through $N$. It uses the private front cap vertices and midpoint. The additional red loop has the three edges

$$
Q_R W,\quad WN,\quad NQ_R.
$$

The cone on these three edges from $Q_B$ comprises three true faces. In the $Q_B$ link its boundary circuit puts the two actual directions to $v$ in opposite components. The two-edge blue cycle made of those $vQ_B$ spokes therefore has mod-two linking one with the red triangle. This proof uses true directions at the repeated material $v$. The checks use an embedded fan and its vertex-link components. The other readers miss this private fan, since its red and blue materials belong only to the given row and its interior misses $v$. Thus the pairing with the blue bigons distinguishes the displayed red classes, and any disk spanning an individual triangle must meet its reader. Replacing one route in a small $t$-ball with another having the same endpoints and avoiding the reader preserves its linking parity.

More explicitly, let $b$ be the source guard opposite $g$. Write $T$ for the ordinary source ear triangle boundary and $J$ for the triangular surplus. The true numerical path $\eta=g,Q_R,W,N,b$, closed by its virgin bypass edge $bg$, satisfies

$$
\eta+bg=T+J+\partial(gNQ_R)\pmod 2 .
$$

The front disk for $T$ misses the blue reader. Thus this closed path also links the reader once. An alternative path in the $t$ link with the same true endpoint rays, disjoint from $Q_B,v$, cobounds a two-chain with $\eta$ by coning at $t$. Its closure by $bg$ has the same linking parity.

The red edge inventory also gives a complete geometric disk system if the reader may be cut. Beyond the original source interval and its guard diagonals, the only red edges for a row are $gQ_R,NQ_R,Q_RW,WN$. Its only induced red face is $gNQ_R$. Adjoin both the nine-face front disk and the three-face $Q_B$ disk. The latter disk collapses relative to $Q_R,N,W$ onto $Q_RN\cup NW$, starting at its free edge $Q_RW$. Remove the leaf $W$ with edge $WN$. Collapse $gNQ_R$ across $gQ_R$ and then remove the leaf $Q_R$. What remains is the original interval of filled front ears, whose regular neighbourhood is a ball. Different rows use distinct repair interiors. Clipping the three-face disks against the red neighbourhood after the front repairs therefore gives a complete disk system in the exterior, with the two true blue guard spokes on opposite shores of each cut.

The checker forms the full induced red two-skeleton, adjoins the actual front-disk charts, and computes the rank of the edge-to-vertex and face-to-edge boundary matrices over $\mathbb F_2$. For the split eight-row table it finds rank eight after all front repairs and recognises the final 856-tetrahedron sphere. For the doubled-segment option its red colouring consists of the source bank, $t$, and the direct rear cap centres. It finds rank eight in its final 750-tetrahedron sphere. The two colourings correspond to different true triangulations.

In the split, long-source/short-target colouring an interior tetrahedron on a long part of a direct rear cap has its two numerical edge endpoints red. Its blue cap-centre-to-pole edge is shared throughout that side of the cap. There are boundedly many exceptional end tetrahedra per row, and the initial stock has linear size. The blue induced subcomplex therefore has linear size for such routes. In the doubled-segment chart, colouring the pole and every direct cap centre red leaves only numerical base vertices and edges blue in the long portions. Across all direct caps these edges lie on numerical banks, guard diagonals and the local printed detours. This bounds the blue flags linearly even when both banks have long excursions.

The finite certificate tests the embedded routes and the sphere they produce. Its rank and linking computation concerns the uncut sphere and the red subcomplex with the indicated front disks. The transfer from this marked handlebody to a linear-size sphere retaining both lists still needs a construction for the remaining handles. The earlier [one-bank cut ball](a-cut-ball-from-one-numerical-ear-bank.md) uses its original rear fillings and has its own exterior and readout.

## Reproduction

With Regina installed, run the checker from the repository root.

```sh
python worklogs/verify_split_guard_ear_sequence.py 1
python worklogs/verify_split_guard_ear_sequence.py --unsplit 1
```

Additional positional arguments specify a permutation in chronological order. The default recognises the final closed triangulation as a sphere and checks rank-zero homology at each intermediate stage. The option `--recognise-each` also runs full sphere recognition after every write.
