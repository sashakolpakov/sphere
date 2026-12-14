# A band sum of the two spatial packet disks

In the padded on-demand chart below, both slots of a write have six-edge circles comparing their virgin and spent numerical paths. Each circle bounds an embedded fourteen-face disk that meets its own remote numerical register once. The two disks share a six-face subdisk. Removing those six faces from both produces a sixteen-face band sum. Its normalized surface is a disk, and its bounded local separation can preserve the remote register. [Native construction and link checker](verify_spatial_packet_band_sum.py)

## The two spatial paths

Give a potential site four consecutive old numerical positions $G,D,E,F$. In the seed remove $D$ and then $E$ from the working $mv$ rim, by flipping $mvD$ with opposite corners $G,E$ and $mvE$ with opposite corners $G,F$. The virgin working edge is $GF$. On activation flip $vGF$ with $m,E$ opposite. Activate the recovered segment $E,F$ with private left guard $l$, tip $P$ and right guard $r$. The working path first becomes $G,E,l,P,r,u,F$. Flip its particular $mvu$ face with opposite corners $r,F$. This leaves the spent path $G,E,l,P,r,F$. The two slots of the write share tip material $P$. Use the long numerical cap at $m$ and the short seam at $v$. Denote their centres by $C,K$ and the switch midpoint by $h$.

After the writes, print $h$ at the two slots on the remote $uk$ rail through the respective dummies $D$, and make the three local alignment flips. The remote cycle $J$ is the pair of true $kh$ edges. The checker uses the Hamiltonian order $(0,2,4,1,3)$ twice, first with three and then with four original positions per potential site. Spacing four gives disjoint $G,F$ endpoints even for consecutive potential sites. [Remote midpoint print and terminal alignment](verify_dummy_ear_alignment.py)

## A common six-face patch

At either slot set $L=G,E,l,P,r,F,G$. The following eight faces belong to that slot.

\[
 GEF,\quad uEF,\quad uEl,\quad urF,\quad ulh,\quad urh,\quad hlP,\quad hPr .
\]

Write $x_0,x_1$ for the two private detour vertices of the short rear cap. For each $x=x_0,x_1$ add $hPx,Khx,KPx$. These six faces are the same true faces at the two slots. The checker resolves each displayed triangle by its physical face identifier, sews all repeated true edges and checks the projection of every normalized vertex to its ambient vertex. At either slot the resulting fourteen faces form an embedded disk with boundary exactly $L$. At $h$ its trace separates the two true $kh$ directions. The disk meets $J$ only there, and a perturbation of $J$ gives one transverse intersection. Other rows' remote registers miss this disk, as it contains neither their midpoints nor the pole $k$.

The symmetric difference of the two face sets is the union of their sixteen private faces. After sewing equal edges its parameter surface is connected, orientable, has Euler characteristic one and has a single twelve-edge boundary. The boundary switches slots at the two preimages of $P$. The only additional coincident image point is $u$, with two interior preimages. The two traces in the link of $u$ are disjoint circles. For all the bands together at $u$, the native complement has one more component than the total number of circles. The traces at $P$ are disjoint intervals with distinct endpoints. Thus small balls at $u$ and $P$ allow separated sheets: cap the circles at different depths and replace the interval cones by disjoint disks with the boundary arcs pushed slightly apart. The push at $P$ changes the shared boundary point into two nearby points. With spacing four the different writes have disjoint remaining private materials. The sphere chart at $u$ has linear size since no long numerical arm uses $u$.

At $h$ the two $kh$ rays lie in the *same* component of the complement of the sixteen-face trace. The true $hC$ ray lies in the other. Pushing the disk into the $C$ side of the ball at $h$ preserves the remote register. The unchanged edge $hC$ crosses that push. Thus the separation does not supply simultaneous avoidance of the remote register and a time path which reaches the same $h$ through $C$.

## Attaching the spatial endpoint disks

Suppose a spatial interval exchange on a full spent stack has supplied one new edge $e_s=GF$ and its endpoint disk $A_s$ between $e_s$ and $G,E,l,P,r,F$. The virgin edge $b_s=GF$ is the old edge. Suppose also that the two actual endpoint disks attach along their indicated spent paths, have fresh interiors, and otherwise miss the sixteen faces and the remote register. These are hypotheses about the proposed interval exchanges.

Sew $A_s$ for both slots to the sixteen-face band. For instance triangulate each endpoint polygon by a cone on its boundary from a fresh vertex. Sewing the true boundary edges gives a connected orientable surface with Euler characteristic zero and two boundary components, one two-edge circle $b_s+e_s$ for each slot. The two former preimages of $P$ have become a single interior vertex. The only repeated image point is $u$, with the two separable traces described above. Under the stated attachment hypotheses this is an annulus between the two expensive circles in the complement of the remote register. This endpoint calculation is carried out on the attached cells. The checker constructs the native raw disks, and verifies the abstract attachment separately. A controlled realization of the full stack exchange, its final cap, and coexistence with a chronological decoder require further work.

From the repository root, with Regina and the project Python dependencies available, run the checker.

    python worklogs/verify_spatial_packet_band_sum.py

It recognizes spheres of 746 and 914 tetrahedra at the two spacings. Each run checks eight individual disks, four normalized bands, their actual link sectors, and four abstract endpoint attachments.
