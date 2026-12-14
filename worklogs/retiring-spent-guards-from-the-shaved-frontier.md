# Retiring spent guards from the shaved frontier

Both guards of a newly spent site can be removed immediately from the working contour. The two local moves per guard preserve the numerical $vu$ edge, the existing blue receipt at its archived time, and the active fan at every remaining site. The new guard diagonal of each spent site has final degree four, independent of the number of subsequent writes. Its star therefore admits a bounded subdivision or local replacement even at an early write. [Shaved chart](shaving-both-tip-slots-and-cutting-the-alternating-pole-exterior.md)

## The two moves

Use the fully normalized and shaved write. Split the active pole on its current guard frontier, keeping its $k$-side daughter $t$ and calling the archived pole $T_j$. Let $x,a,b$ be consecutive on that frontier, with $a$ the guard to be retired. At a spent site its numerical tip has been shaved. Consequently the link of the true $ta$ edge is the quadrilateral $k,x,T_j,b$, up to reversal. The two inside triangles come from the $k$-star, the other two from the just-created pole bridge. This description requires an actual spent guard and four distinct directions. Leave spare sites so the working circle stays simple.

Flip the true $tka$ face, whose opposite corners are $x,b$. This puts the fresh edge $xb$ in the $tk$ rim and shortens the $ta$ edge link to the triangle on $x,T_j,b$. The $3\to2$ move on $ta$ removes that edge. The resulting tetrahedra include $tkxb,T_jtxb,kaxb,T_jaxb$. The two poles now cone the same shortcut $xb$. The last two tetrahedra keep the spatial triangle $xab$ on the retired side. This pair of moves has zero net tetrahedron cost. Perform it again at $b$, using its **current** two neighbours. Retire both flanks at the other spent site in the same way. No remaining virgin ear or original $vu$ face is used in any of these moves.

With $n$ initial sites and $m$ writes, and a reset after the last write, the raw size without an additional clock is

$$18n+83m+\sum_{j=0}^{m-1}(2n-4j).$$

The summand is the number of edges in the frontier immediately before its $j$th reset. Two spare unused sites suffice when all the other sites are fired. The four-write ten-site example ends with 568 tetrahedra and four surviving frontier guards.

## Degree and side of the numerical midpoint

At the target let $a,b$ be the left and right guards, in that retirement order. Let $x$ be the neighbour before $a$ when its retirement starts. The old $ab$ is still distinguished by the original $Hab$ face. The new $ab=e^+$ has final link $k,P,T_j,x$ up to reversal, where $P$ is the target numerical tip. At the source the off-belt daughter of the printed guard takes the place of $P$ when the tip is shaved before that guard. To see the degree bound, the last shave at this site creates the new diagonal with three sectors. The archive inserts the time-pole bridge between its $k$ and outer sides. Retiring $a$ replaces the active-pole sector by $x$. The new diagonal is then off the working frontier. Later writes, splits and retirements use different true edges. In particular the ring contains exactly one archived time pole.

Bisect $e^+$ at a blue midpoint $z$. The $kzP$ and $kuP$ faces at a target register the direction from $k$ to $z$ at its actual target slot. This does not put the marked direction on the opposite shore of the target meridian. For the precise test, start with the old two-face disk on $T_j$ and the two $ab$ diagonals. Continue it across the retirement triangle $xab$ on the new diagonal. After subdivision it has five faces

$$T_j e^-,\quad T_jza,\quad T_jzb,\quad xza,\quad xzb.$$

Its red boundary, when $T_j$ is blue, consists of $e^-$ and the path $a,x,b$. All corners on that boundary are the indicated physical guards. The $T_jz$ edge identifies the normal sides at the two interior vertices. Around $z$ the $k$ direction is on the side of $P$ opposite the small sector between $x$ and $T_j$. Transport along $T_jz$ places it on the same side as the target receipt at $T_j$, and on the opposite side from the source receipt. The native check performs the transport using the tetrahedra incident to the actual common edge. This remains a local two-sided comparison at red archived times; the blue exterior disk statement concerns blue times.

The extra spatial triangles form a sequence of elementary expansions of the guard graph. At retirement a shortcut $xb$ has the replacement path $x,a,b$. Whenever $T_j$ is red its cone also contains the tetrahedron $T_jxab$ and face $T_jxb$; these account for the coned expansion. For an all-width homology calculation, first take the complex of the $H$ disk, the spent diagonal edges and all spatial retirement triangles. Reversing their order collapses each triangle against its shortcut edge. The resulting graph over the $H$ disk has one generator for every changed diagonal. Adding the cone of an odd $T_j$ kills both individual changes of that odd row and the class of the preceding full frontier. The triangles of the retirement strip identify this last class with the total of all earlier changes. No other classes occur in that link: each retirement triangle enlarges the previous guard graph along a connected two-edge path. The cone graphs of distinct odd poles meet in the spatial complex. Taking differences of successive full-frontier relations leaves the sum of the two changes at each preceding even row. Thus $2p$ writes again give red first Betti number $p$.

A blue bisection of $e^+$ preserves that number. At a blue archived time the red part of its link is the single point $x$. At a red archived time it is the edge $xT_j$. Both are contractible. Removing the radial red edge neighbourhood by subdividing its centre blue consequently preserves the homotopy type: the former red piece is the join of the edge with this contractible link, and it attaches along the suspension of the same link, also contractible. At different $e^+$ these changes affect disjoint edge interiors.

## A clock on a fixed virgin site

A separate virgin site $a,P,b$ can be fired as a clock without performing an ear switch there. Its original blue $P$ is an independently specified and unique $vu$ occurrence. Perform $3\to2$ on $tP$ immediately before the scheduled archive. Its edge link is the triangle $k,a,b$, so the result uses the original guard diagonal in the tetrahedra $tkab$ and $Pkab$. Archive $t$ along the usual frontier. Flip $tab$ with opposite corners $k,T_j$, then $kab$ with opposite corners $P,T_j$. The second flip prints the true $P T_j$ edge. The $ta$ and $tb$ edges now have degree three. Remove them in turn and flip $tkT_j$ with the outer neighbours of the clock site as opposite corners. The active fan is restored on their new shortcut. These six moves have total net cost zero. The subsequent reset price decreases by two guard letters per retired clock site. The four-write fixture has 612 tetrahedra for clocks at its two even times and 616 for clocks at its two odd times.

Relative to ordinary guard retirement the clock inserts the new red shortcut without the two-triangle spatial filling. At a blue time this contributes one free spatial cycle. At a red time the two paths around that cycle lie on the coned guard chart at its own $T_j$ and the cone kills the extra class. With $2p$ writes the rank is $p$ plus the number of blue-time clocks. At a red time the original clock-slot ray to $P$ is isolated from the two receipt rays and both time neighbours by the guard graph in its pole link. The clock incidence and the spatial midpoint incidence therefore have different uses; neither of the tested placements provides the desired full chronological decoding below its scar cost.

The verifier compares true edge links, counts the native triangulation after every write, checks both archived $vu$ tips, and bisects all spent diagonals. Optional even and odd clocks have independent numerical position and link-chamber checks. [Native verifier](verify_retiring_shaved_guard_sites.py)

```sh
python worklogs/verify_retiring_shaved_guard_sites.py --width 2 --seed 1 --recognise
python worklogs/verify_retiring_shaved_guard_sites.py --width 2 --seed 1 --clock odd
python worklogs/verify_retiring_shaved_guard_sites.py --width 3 --seed 0 --clock even
```
