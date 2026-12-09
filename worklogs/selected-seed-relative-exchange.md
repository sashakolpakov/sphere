# Nested seed gates on the branched edge and a relative exchange

## Initializing the physical $bV$ gates

Use the cyclic cover of the station-circle join, branched on the unknot through $b,V$ and the source path. Its cut disk is the fan from $b$. In the link of the true edge $bV$, each cut sheet supplies the station circle opened at the first source. The cyclic gluing concatenates these intervals. Choose one interval away from its division points, with the successive stations

\[
 S_1,\ldots,S_m,\quad\text{fresh guarded query sources},\quad
 g_m,\ldots,g_1 .
\]

Allow fresh target gaps between the $g_i$, reserving both vertices used in any target header. On the chosen sheet insert, in increasing order of $i$, the four-tetrahedron cone from a private tip $X_i$ onto the doubled disk $bVS_i\cup bVg_i$. Its two triangles share the indicated physical edge. Indeed the insertion separates the link interval from $S_i$ to $g_i$ from the complementary interval, and both faces of every later insertion lie on the former rail. The other radial edges lie on the perimeter of the cut disk. Thus the construction creates $m+1$ actual $bV$ edges at these gates in a single chain. It adds $4m$ tetrahedra.

The current lower source face lies on the innermost rail. Following the target bank to a fresh target crosses precisely the gates whose $g_i$ precede that target, in their physical order. Each crossing inserts the two faces $bV^-X_i,bV^+X_i$ in the seam. In the link at $b$ these supply the path from one rail through $X_i$ to the next. In the link at $V$ the corresponding rail directions and private tips are likewise distinct. The two tetrahedra on the $S_i$ side of that gate lie outside the moving ball, and the two on its $g_i$ side lie inside. When a gate is not crossed its entire sleeve is exterior. This follows also by cutting the lower link sector between the current source and the target along the nested intervals. The upper cones and the two banks of the branch-suffix fan over the fresh query sources are untouched. The other sheet orders the actual $S_i$, and the exterior spoke $S_iX_i$ identifies the seed while that source remains outside subsequent cuts. This initializes the desired $b$-side seed state directly. [Branched initializer and lifted section](../two-address-octahedral-mutation.md)

## A boundary-preserving exchange at a previously selected seed

Use $Z$ for its retired source, $X$ for the seed tip, $w$ for its old target, and $s$ for the current source. The subscripts on $s_i,V_i$ distinguish parameter occurrences. Start with the eleven-tetrahedron input and all its gluings in the [selected-seed block audit](selected-seed-rank-block.md). In particular the two $ZV_is_i$ faces are paired, the two $XV_is_i$ faces of the $b$-side donors are paired, and the rank tetrahedron has its two $ZXs_i$ faces paired.

Let $Q=(s_1,V_1,V_2,s_2)$ and $C=(a,Z,X,w)$ be parameter cycles. Seven input tetrahedra are

\[
 [a,Z]*Q\quad\cup\quad [s_1,s_2]*[Z,X,w,a].
\]

Before reapplying boundary identifications these form the complement of the open ball $P*J$ in the join sphere $Q*C$, where $P=[s_1,V_1,V_2,s_2]$ and $J=[Z,X,w,a]$ are paths. The join of two paths is a ball. Its complementary closure in this PL three-sphere is a ball with the same boundary. Replace the displayed seven tetrahedra by the nine of $P*J$ and retain every old identification on that boundary. This applies also to the pairing of the two $ZV_is_i$ faces and the two $ZXs_i$ faces. It is a relative replacement even where distinct parameter vertices project to the same true point.

The new material consists of $ZXV_1V_2,XwV_1V_2,waV_1V_2$, together with $V_is_i$ joined to each of $ZX,Xw,wa$, for both $i$. The rank $ZX$ has degree three, with link $V_1,V_2,s$. Its two mixed tetrahedra inherit the $ZXs_i$ pairing. The old target spoke $Xw$ now has degree five. Its link is the cycle $b,s_1,V_1,V_2,s_2$, using the two old $bs_iXw$ tetrahedra, the two new mixed $V_is_iXw$ tetrahedra, and $V_1V_2Xw$. To spend this seed, replace its parameter bipyramid by the suspension from $X,w$ of the triangulated pentagon with fan point $b$. This exchanges five tetrahedra for six.

The output consists of the four caps $aV_is_iw,bV_is_iw$, the two tetrahedra $aV_1V_2w,bV_1V_2w$, and eight tetrahedra carrying $X$:

\[
 ZXV_1V_2,\quad ZXV_is_i\ (i=1,2),\quad
 bXV_1V_2,\quad
 M_i=bXV_is_i,\quad M'_i=bXV_is_i\quad(i=1,2).
\]

Here $M_i$ is the original $b$-side donor and $M'_i$ is the $X$-cone of the pentagon refill. Their face $bXs_i$ is paired at each $i$. The two $XV_is_i$ faces of the original $M_i$ remain paired across indices. The corresponding face of $M'_i$ meets $ZXV_is_i$. Its $bXV_i$ face meets $bXV_1V_2$, and its $bV_is_i$ face meets the corresponding new $w$-cone. All other face pairings are inherited from the two parameter replacements. The rank survives, the old target spoke is consumed, and the two replacements take the entire block from eleven to fourteen tetrahedra.

The eight tetrahedra carrying $X$ matter for the outer boundary. On that boundary the two $a$-side occurrences of the mixed edge $Vs$ are paired across indices, and the two $b$-side occurrences are paired across indices. Simply installing the five-tetrahedron record and four caps would instead identify $a$ to $b$ separately at each index. The relative exchanges above retain the original pairing. They give a finite alternative local block. A repeated write requires a verified attachment of the surrounding intervals and an accounting of the accumulated material.

## Starting the transfer at its source

Let $r,s,u$ be the fresh predecessor, current source and successor. At the proximal end of the common lower fan take the four physical faces $aVs,asu,bsu,bVs$. The $aVs,bVs$ faces here are the fixed lower faces on the outer seam. On its upper side they are the reflected far $ars,brs$ faces of the donor stacks, using the native face at a pole with no donor. The stacks split radial pole edges. Their perimeter contains the same actual equatorial branch edge $rs$, which the outer reflection takes to $Vs$. On their stationary side the tetrahedra $aVrs,b_LVrs$ share their equatorial $Vrs$ face.

At each pole $p$ the far copy of the disk $p*[H,r,s,u]$ uses the same $ps$ in its $prs,psu$ faces. The reflected $pVs$ and the $psu$ face of the first common fan therefore agree along the corresponding pole edge. In particular the $bs$ on the far upper bank is transported to the lower one by the outer reflection. The folded end changes in an $a$ donor preserve these perimeter and base incidences. The two first common-fan faces $asu,bsu$ come from $aVu,bVu$ on opposite pole cones and use their common equatorial edge. The five true points $s,V,a,u,b$ are distinct, so the four faces give the embedded disk $D=s*(V,a,u,b,V)$.

The moving side can be followed at $a$ without going through an old target. The stationary $aVrs$ and source remnant $arsu$ meet on $ars$ and occupy one side along $as$. The other side is the first donor or terminal attachment at $aVs$ and the common fan at $asu$. The stationary tetrahedra across $Vrs$ put the $bVs$ attachment on this same moving side. At $su$ the two first active fan tetrahedra share their equatorial triangle, so $asu$ and $bsu$ border the same bank. This check works across the different upper and lower $bs$ lift occurrences.

Cut on $D$. Its interior point $s$ gives two boundary vertices $s_+,s_-$ of the doubled disk, with the four rim vertices retained. Refill the doubled disk by the four tetrahedra $[V,u]*\\{a,b\\}*\\{s_+,s_-\\}$. This is a ball with the required boundary, the suspension of the rim square from $s_+,s_-$. On the active bank the two tetrahedra $aVs_+u,bVs_+u$ meet on $Vs_+u$. Their source and fan faces attach to the indicated old $aV$ and $bV$ rails and the first common intervals. This gives a simultaneous proximal cap at a cost of four tetrahedra and splits the true source.

### What happens to the stage reference

Both daughters initially have an edge to the ordered guard $u$. The active edge $s_+u$ can be an **interior** edge of the next interval refill. Its link can consist of the cap steps through $a,V,b$ and the two steps through the next common station. Replacing that capped interval by the restored $V$ fan moves the cap to its other endpoint and removes $s_+u$. A flag on this edge cannot timestamp a final rank.

The unchanged sheet orders the old source on its stationary daughter. A surviving rank at the active daughter can consequently be an unindexed record, even if its seed endpoint remains readable. A factorial count still requires a permanent association of that daughter to a particular stage, or an independent inverse that distinguishes the choices. The four-tetrahedron construction supplies the cap at the source end of the transfer.

## Parking an adjacent pair at a retired guard

This relative filling uses the ball for a write joining two adjacent donor pages. Write its two seed tips as $X,Y$, its terminal stations as $u,v$, and its intervening station path as $I$. The boundary consists of the two pole cones on $I$, the endpoint triangles $aVu,aVv,bV_0u,bV_2v$, and four more triangles. These last four are the two bigons $bV_0X,bV_1X$ and $bV_1Y,bV_2Y$. The subscripts here distinguish the three physical $bV$ rails. They all meet the same true $V$. This is a hypothesis about boundary occurrences, including the common middle rail. In particular no further seed gate may intervene there.

Fill each interval of $I$ with its two native lower tetrahedra, using $V_2$ on the $b$ side. The four bigon faces form an embedded disk $E$. Cone $E$ from $u$ and attach its $bV_2u$ face to the left end of the native fan. Its other triangular end $bV_0u$ is now the required exterior face. The two $ubV_1X,ubV_1Y$ tetrahedra meet along $ubV_1$. The two-to-three move there introduces the true interior edge $XY$. It has exactly three incident tetrahedra $ubXY,uVXY,bV_1XY$. The extra cap uses five tetrahedra regardless of $|I|$. The native strip and cap are balls joined along a boundary triangle, and all named boundary faces and rail identifications are retained.

There is also a seven-tetrahedron cap with the rank off the live pole links. The faces $ubX,ubY$ in $ubXY$ form a disk on the boundary of the three-tetrahedron star just described. Insert the standard two-tetrahedron pillow across this disk and do the three-to-two move on the old $XY$. The new pillow carries the parallel edge $XY$. Its two $ubXY$ tetrahedra meet along $uXY,bXY$. On the parameter pair joined across $bXY$ perform a two-to-three replacement, retaining the other face identification. The result has tetrahedra $u_1u_2bX,u_1u_2bY,u_1u_2XY$. In the last one the $u_iXY$ faces are paired, fixing $X,Y$. Thus the edge $XY$ has degree one and its sole tetrahedron uses the retired guard $u$ at both remaining corners. This replacement keeps the cap boundary.

The seven-tetrahedron construction allows two adjacent seed tags to be retired while exposing the full native target interval. If unused seed gates lie between the two, their intervening bigon disk has two different boundary rails in place of the single $bV_1$. The same five- or seven-tetrahedron cap then lacks the middle attachment required by its proof. An arbitrary-pair operator must also keep those unused seed tips accessible for further choices.

## Moving an ordinary cone column and auditing a proposed global cleanup

Let $c$ be a tip and $u$ the old working apex. Its two ordinary tetrahedra $bV_-uc,bV_+uc$ share $buc,Vuc$. An incoming helper $bV_-ut$ meets the first one along $bV_-u$, where $t$ is the next apex. Do a two-to-three across that face, then a two-to-three across the resulting $buc$ face with the far card. This produces $bV_-tc,bV_+tc$, the outgoing helper $bV_+ut$, and two mixed tetrahedra $B_-=utV_-c,B_+=utV_+c$. The latter meet along $utc$ and, because the old card shared $Vuc$, along $uVc$ as well. Flattening the degree-two edge $uc$ in this pillow leaves the two new $t$-cone tetrahedra and the outgoing helper. The whole operation is three tetrahedra for three. The incoming helper's $utV_-$ face on its external side is inherited by the outgoing $utV_+$ face. Several ordinary cards therefore transmit that face relation through the run.

There is a signed restriction on a proposed cleanup for *used* cards whose $Vuc$ walls have been opened. Suppose an old matched pair $x,y$ uses two connector tetrahedra $uV_i c h$ at each endpoint $c=x,y$, with private payload vertex $h$. Assume the old $huV_i$ faces join opposite endpoints across the two sides of that pair. When the ordinary move encounters $c$, the two new mixed $B$ tetrahedra still share $utc$, but their $uVc$ faces now attach to the old connectors. Their $utV_i$ faces are respectively the incoming and outgoing helper faces, by the same two local changes. Thus after passing the entire list, the outgoing side of each used endpoint joins the incoming side of the *next used endpoint*, skipping every intervening ordinary card.

At an endpoint the four tetrahedra about $uc$ have parameter link $V_1,h,V_2,t$. Changing the diagonal to $ht$ restores the two connectors $tV_i c h$ and produces two residual tetrahedra $utV_i h$. Their $huV_i$ faces retain the old partner matching. Their $utV_i$ faces retain the successor matching just traced. They cancel pair by pair only where those two signed face relations agree.

For example, close the sweep cyclically, assume there are $n$ old matched pairs, and suppose these residuals are the whole side of the old $u$-link. Following the $uth$ joins at each endpoint and the $utV_i$ joins between consecutive endpoints runs once round a single actual $ut$ edge. Its sectors give the subdivision of a $2n$-gon coned from the $t$ direction in the link of $u$. Its sides for each old pair are identified in opposite orientations, subdivided at their common $h$. If there are $c$ remaining equivalence classes of polygon corners, that link has Euler characteristic $1-n+c$. For alternating endpoint pairs $(1,3),(2,4)$ the quotient has one corner and its Euler characteristic is zero. This calculation applies to the specified cyclic join pattern. A different ordering or endpoint pairing needs its own link calculation. It precludes an automatic contraction argument from the tetrahedron names alone. The [whole-bank apex transfer](paired-bank-apex-transfer.md) instead uses the boundary of an entire parameter ball and retains its internal rail splittings.

## An arbitrarily long register on two actual pole edges

Let $C$ be the circle with two true vertices $b,V$ and two distinct edges $R_0,R_1$ between them. Let $J$ be the simple circle on $m$ stations $X_i$ in cyclic order, with $m$ at least three. Their generalized simplicial join $C*J$ is a PL three-sphere, since the join of two circles is a three-sphere.

For each station edge $e_i=X_iX_{i+1}$ the two tetrahedra are $R_0*e_i,R_1*e_i$. They meet on both faces $b*e_i,V*e_i$. At fixed rail $R_j$, the face $R_j*X_i$ pairs the tetrahedra over $e_{i-1}$ and $e_i$. These gluings give $2m$ tetrahedra. The link of either pole edge is the station circle $J$, and the link of every station edge is $C$. Either pole edge, with a rooted and oriented incident sector, therefore reads the station order. The station edges give a second description of that order in this initializer.

For every $i$ the triangles $R_0*X_i,R_1*X_i$ form a disk $D_i$. They share the same two physical radial edges $bX_i,VX_i$ and their boundary is the two-edge circle $C$. Distinct station disks have disjoint interiors. Any two such disks together are an embedded sphere. Its complementary balls are the joins of $C$ with the two station intervals between the selected stations. Thus a traversal through two named disk interiors may encounter the physical rail list $R_0,R_1,R_0$ at any two stations. This realizes the coincidence pattern of two outer rail occurrences and a separate middle occurrence. It does not embed either payload replacement by itself. An iterated readout requires a surviving reference cycle or a decodable graph minor.
