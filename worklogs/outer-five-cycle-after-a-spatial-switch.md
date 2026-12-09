# Five complete sectors across the outer spatial splice

Use the [open five-cycle bridge](open-five-cycle-spatial-bridge.md) with positive, negative and passive exterior sectors. Write \(x,y\) for the outer copies of the two retired stations, \(B\) for the joined spatial pole, and \(A,C\) for the outer copies of the positive and negative exterior poles. The outer daughter axis has the three tetrahedra
$$
 U_+U_-Bx,\quad U_+U_-By,\quad U_+U_-xy.
$$
Three further tetrahedra surround its \(xy\) edge:
$$
 A U_+xy,\quad A C xy,\quad C U_-xy.
$$
The first and third are the two original skip caps. The complementary switches put their exterior \(Axy,Cxy\) faces against the **same** outer passive pillow tetrahedron. This identifies the cyclic link of the physical outer edge as \((A,U_+,U_-,C)\). The other physical \(xy\) has the six-cycle \((A,T_+,U_+,U_-,T_-,C)\) with the gap-side pole copies. These two links distinguish the banks without naming the station daughters.

The six outer tetrahedra are a parameter ball. Stellar-subdivide its degree-three axis at a fresh guard \(M\). The outer \(xy\) now has the five-cycle \((A,U_+,M,U_-,C)\). Replace its closed star by the two cones from \(x,y\) over the pentagon triangulated from \(M\). This is a relative ball replacement. It adds one tetrahedron after the three added by the subdivision. Equivalently, cone the entire ten-face boundary of the original six-cell ball from \(M\). The resulting ten tetrahedra have the form
$$
    [x,M,y] * (A,U_+,B,U_-,C),
$$
where the second factor is a five-cycle. In particular each new fine edge has both active sheets and the actual passive \(AC\) sector. For either old outer endpoint, all five boundary faces of this replacement attach directly to the five corresponding sectors of its old fine fringe. Those faces were respectively in the degree-three axis star, the skip caps, or the exterior passive tetrahedron; none was an internal face of the six-cell support. The full spatial bridge including the outer cap has a surplus of twelve tetrahedra, independent of both interval lengths.

The guard has precisely the suspension of this five-cycle as its link. This cap supplies an unmarked reusable piece across one gap. It provides no exterior temporal incidence at the guard and contains only the outer daughters. An identity inverse still needs the opposite-bank data or an order transport such as the one required by the [forest trace](noncrossing-recovery-of-spatial-switches.md). Joining every spatial sector on both temporal classes also requires the complementary negative-class bridge and interlevel attachment.

The [native verifier](verify_open_bridge_outer_cap.py) copies exterior face maps, checks both splice-edge degrees, both new five-sector links, and all ten fine-fringe attachments in the resulting sphere. The full sizes were 356 to 368 and 448 to 460 on unequal-width inputs.

## Putting the two actual base witnesses on the working rim

Consider the [refined passive chart](passive-trunk-with-base-paths.md) after flattening the daughter axis. Let $x,y$ be the outer station copies, let $h,k$ be the outer copies of their passive source witnesses, and put $P=[A,U_+,B,U_-,C]$. The four working tetrahedra are $P*xy$. The five passive cells at this splice are $hAxy,hCxy,hkAy,hkCy,hkAC$. The owner cells $D_lhAC,D_rkAC$ lie outside the following supports. The chart requires actual faces and rails, as in the [refined register verifier](verify_refined_open_child_register.py).

The link of $xy$ is the six-cycle obtained by closing $P$ through $h$. Replace its star by the two cones from $x,y$ on the hexagon triangulated from $h$, at a surcharge of two. Its eight new tetrahedra are $P*[x,h,y]$. The edge $hy$ now has six-cycle link given by closing $P$ through $k$, because the two exterior sectors at that edge come from $hkAy,hkCy$. Apply the same move, fanning from $k$. The four resulting active sectors are precisely $P*[x,h,k,y]$. The old $hkAC$ gives the fifth, passive sector on the middle edge $hk$. Both replacements are relative ball moves. The total cost is four.

The guards are the actual source witnesses. The old $D_lh,D_rk$ edges remain. The face $ACh$ has banks $D_lhAC$ and $hkAC$, and $ACk$ has banks $D_rkAC$ and $hkAC$. The $Ah,Ch$ and $Ak,Ck$ used on those pages are the same physical edges used by both adjacent working arms. This follows along the preserved boundary faces of the two hexagon stars. The [occurrence-level check](verify_retired_owner_guards.py) applies the moves to one splice on each parity of a completed refined spatial pass. It verifies source tetrahedra, radial identities, all new working tetrahedra and sphere recognition, with 804 cells becoming 812.

Both supports are interior to the existing outgoing chart. Thus this creates genuine source-owned guard stations, while its old external interfaces are unchanged. A later splitting operation must still carry an original source reference across to the temporal archive. These two moves alone do not establish that transfer.
