# A signed surface curve from paired target heights

Pair consecutive lows in time and pair consecutive lows in target height. On the mirrored ear interface the two kinds of bands reach opposite sides of the 28-face disks. When the two matchings make one circuit, their bands give one oriented surface curve $B^*$. Its signed red-edge counts distinguish $n!(n-1)!$ schedules on $4n$ lows, under the port and column conditions below. These are counts on the original interface. A final sphere filling preserving them at the required size remains open. [Mirrored ears and red meridians](mirrored-sentinel-ears-have-a-dual-unlink.md) · [28-face disks](disks-and-clock-columns-in-the-mirrored-ear-sphere.md) · [Native checker](verify_paired_height_surface_curve.py)

## The arcs and their sides

Write $j=4,8,\ldots,4b$ for the low rows, $H_j$ for their distinct heights, $c_j=3(3p-H_j)$, $g_j=q_{c_j+2}$, and $z_r=Z_r^C$. The last red row is $N$. A mixed vertex $(z_r,x)$ is the midpoint of a *true* edge joining $z_r$ to a blue vertex $x$. Distinct spokes with the same endpoints are distinguished. A triangle with mixed colours gives the step between its two mixed vertices. Cut the interface along all the boundaries of the normalized disks $\Delta_j$ to distinguish the sectors at each endpoint. The target side is the one containing the $z_j$ tetrahedron at the face $m,w_j,h_j$. The local port conditions are the following.

- At a time pair $j,k=j+4$, put $s=j+2$. The two true mixed steps at triangles of type $m,w_s,z_s$ join two distinct pole spokes through $(z_s,w_s)$. One spoke is on the outer side of $\partial\Delta_j$ and the other on the outer side of $\partial\Delta_k$.
- At each $j$ start on the target side of $\partial\Delta_j$. The true steps run from $(z_{j-1},m)$ to $(z_j,m)$, then to $(z_j,h_j)$ and $(z_j,g_j)$. Their interiors miss the scar curves.
- From $(z_j,g_j)$ use the sequence of future rows on the C side whose intervals cover $g_j$. Consecutive covering rows give a true triangle at $g_j$ after exchanging the maximal shared fan. The mixed steps follow them in increasing order, ending at $(z_N,g_j)$. Their mixed vertices lie on one embedded path at this blue guard. On the last bar all low sites are spent. Adjacent low heights have guards three numerical positions apart and their spokes there are joined by the three successive true numerical-rim triangles.

For the second band take the target port, its column, these three last-bar steps and the other column and port in reverse. The $g_j$ are distinct. The interiors of different columns have distinct blue ends. A last-bar interval has, besides its ends, exactly two interior numerical positions that belong to no chosen guard. The pair intervals are disjoint. The local time bands use only their respective high centres with blue end $m$ or $w_s$. The only contacts of a port with a scar are at its initial point. Pairwise disjoint native arcs with these properties thicken to bands in the cut surface.

To obtain $B^*$ on the original interface, join the ends of the two kinds of band at each rim. Use a small annular collar of that rim, crossing it once along the connecting arc. Its red projection runs only on the four outer edges of the low. The rims are disjoint after the prescribed normalization. Each rim needs one such joining arc, so no ordering of several through-arcs on a single rim is required. The resulting components are exactly the alternating circuits of the two matchings.

A time band or a height band, together with one-sided collars of its two rims, is a pair of pants. Its third boundary is the boundary of the band sum of the two corresponding disks. The centre line of $B^*$ enters and leaves this pair of pants through the original two boundary circles, missing the third. All the pairs of pants have disjoint interiors because at each rim the two bands use different sides. For a single alternating circuit, omit any one band sum. The other $b-1$ sums correspond to a path. Together with one original root disk they are obtained from the original disk system by disk slides, working from the leaves towards the root. At each internal vertex the two required copies of its original disk can follow its opposite sides. Thus $B^*$ can miss all $b-1$ sum boundaries and meets the remaining root rim once.

## Integer red coordinates

Orient the circuit and put $s_j=+1$ if it follows $j$'s column towards the last bar, and $s_j=-1$ otherwise. Paired endpoints have opposite signs in each matching. Orient the common central red edge at low $i$ from $z_{i-1}$ to $z_i$. Normalize the geometric red meridian $K_i$ by linking $+1$ with its forward chronological lobe. The intersection of the meridian on the interface with $B^*$ equals the signed traversal count of this edge under red projection. Equivalently this is linking after the knot is placed as the meridian just outside the red neighbourhood, with the curve displaced to the red side of its boundary. It is this calibrated interface quantity that an eventual filling would need to retain.

The time bands and last-bar steps project to single red vertices. The rim closures avoid every central edge. The first step of a port at $i$ contributes $s_i$ to its own edge. At a guard $g_j$ with $j<i$, the two chronological rows on either side of the edge at $i$ both cover this guard precisely when $H_j<H_i$. This follows directly from $c_i<c_j$ in that case. The C arm starts at $c_i$ on one row and ends there on the other, while the opposite numerical endpoints are beyond the pivot. When $c_i>c_j$ both rows miss $g_j$. The run on consecutive covering rows crosses the selected edge once forward in the former case. A column starting later cannot return to this edge. Consequently the formula, for any width satisfying the chart conditions, is

$$
d_i^*=s_i+\sum_{j<i,\ H_j<H_i}s_j .
$$

The column length in the uncompressed red triangulation can grow with width. Each column projects to its single blue guard, where it prescribes one embedded arc with two ends. Short ports, time bands, last-bar runs and rim closures require boundedly many blue flags per low. Counting these traces alone does not supply a filling that retains the entire surface curve and all meridians.

## Schedules distinguished by the digits

Use $b=2k$ lows in time pairs $(+_a,-_a)$ for $1\le a\le k$. Give $+_a$ height $2\pi(a)-1$ and $-_a$ height $2a$. Following a height band from a positive to its paired negative and then a time band to the next positive sends $a$ to $\pi(a)$. Thus each $k$-cycle gives one component, oriented with $s_{+_a}=1$. The height-labelled positive digits alone suffice for the following family.

Write $C_a$ for the number of earlier positive positions with value below $\pi(a)$, $A_a$ for the number of earlier larger values, and $L_a$ for the number of later smaller values. The preceding negative rows of height below $2\pi(a)-1$ number $\min(a-1,\pi(a)-1)$. It follows that

$$
1-d^*_{+_a}=\min(a-1,\pi(a)-1)-C_a=\min(A_a,L_a).
$$

Take $k=2n$. Require the first $n$ values of $\pi$ to lie in the upper half of the ranks and its last $n$ values in the lower half. For an upper value the displayed minimum is $A_a$. Insert upper values in decreasing rank, placing each where $A_a$ previously inserted larger values precede it. For a lower value the minimum is $L_a$. Insert lower values in increasing rank, placing each where $L_a$ previously inserted smaller values follow it. The two lists give the original one-line permutation. This decoding uses only the target height of each positive meridian, its signed digit and the common orientation.

A permutation exchanging the two halves is specified by a bijection from the first to the second and a bijection back. It is a $2n$-cycle exactly when the composite is an $n$-cycle on the first half. There are $n!(n-1)!$ such schedules. The checker exhausts $n=1,2,3,4$ independently of the native 3-manifold tests.

## Native checks and remaining transfer

The checker constructs the complete ear sphere and exchanges all maximal target-bank runs. It cuts sectors using tetrahedron and true-edge pairs, orients both sides of every scar triangle, and certifies that all band interiors miss every scar and all other bands. It reads each arm's signed integer count directly on every common edge before comparing with the displayed formula. It also checks that no boundary segment of a scar can contribute a central edge. Run it with an even permutation length, for example

```sh
python worklogs/verify_paired_height_surface_curve.py 2 4 1 3
```

| Low heights | Raw tetrahedra | Distinct band vertices | Digits in increasing height |
| --- | ---: | ---: | --- |
| $2,4,1,3$ | 2148 | 56 | $-1,1,1,0$ |
| $3,2,1,4$ | 2148 | 56 | $1,-1,1,0$ |
| $3,5,2,6,1,4$ | 3310 | 101 | $1,-1,1,0,0,0$ |

The coorientation of the raw aggregate of rear bigons matters if one tries to transfer the surface digits by subtraction. Orient a bigon to enter its rear apex on the outer side of the normalized disk and leave on its target side. In the $2,4,1,3$ fixture its signed linking with $K_i$, relative to the above forward lobe, was $-1$ at each qualifying pair $(i,j)=(4,12),(8,12),(8,16)$. The signed future-smaller contribution there has the opposite sign to the past-smaller term of $B^*$. After matching their root-disk charges, subtracting the surface curve from the raw bigon sum gives a static signed rank contribution on that fixture. A filling preserving the individual digits requires an independent geometric transfer. [Raw rear-bigon crossing](mirrored-sentinel-ears-have-a-dual-unlink.md#reading-the-permutation-by-integral-linking-in-the-original-sphere)

## A solid torus for each alternating circuit

Let $E$ be the blue exterior before any of the band sums are cut. For each row $j$ of a single alternating component $O$, take a small disjoint product $D_j=\Delta_j\times[-1,1]$ in $E$. Its trace on $\partial E$ is the annulus $\partial\Delta_j\times[-1,1]$. For each band attach a boundary-parallel three-dimensional 1-handle joining its two specified disk products. The rectangle visible on $\partial E$ is the given band. Take all products and handles small enough to miss the data knots in the interior. Denote their union by $L_O$. The following conclusions use the actual, disjoint, specified-side bands.

1. Contract the disk products to vertices and their handles to edges. The result is the alternating circuit, so $L_O$ is a solid torus. Its trace $U_O=L_O\cap\partial E$ consists of one annulus per row and one rectangle per band.
2. The closure in $E$ of $\partial L_O\setminus\partial E$ consists of *one disk* $F_e$ per band $e$. The two flat faces of each disk product lie on opposite sides of $\Delta_j$. Each face is used exactly once, since the two bands at $j$ leave on opposite sides. The interior side of a boundary-parallel handle joins the participating faces at its two ends by a strip. This is their band-sum disk $F_e$. There are no unused flat faces. Equivalently $U_O$ is a torus with one open disk removed per band. Its boundary circles are the $\partial F_e$.
3. Let $X$ be the closure of the complement of the interiors of all these blocks, splitting along their full relative frontiers. If all $F_e$ in $O$ except $F_{e_0}$ are cut, the solid torus remains attached to $X$ along the single disk $F_{e_0}$. The other disks each have one copy in $\partial X$ and a different copy in $\partial L_O$. This is a boundary connected sum along $F_{e_0}$. It physically retains that attaching station. Identifying the two copies of any of the other disks would require an additional registration.

There is a corresponding oriented identity for the rear bigons. Form a simple oriented circuit $B_O$ by connecting their source rays at $t$ according to the time pairs and their target rays according to the height pairs. Assume these returns are disjoint and that $L_O$ is thin enough to meet the circuit only near the rear intersections with the original disks. There is then a subarc $x_e$ of $B_O$ in $X$ at each matched pair. Its endpoints $p_e,q_e$, taken in its induced orientation, lie on the *same* $F_e$. This last assertion depends on using the matching of the band on that side for the corresponding rear return. Denote the sum of the interspersed arcs in $L_O$ by $y$, so that $B_O=y+\sum_e x_e$. Choose an arc $a_e$ in $F_e$ directed from $p_e$ to $q_e$.

For $e\ne e_0$, let $a_e^X,a_e^L$ be the two copies after cutting. Pair the punctures at the cut by the induced orientation. The resulting outside circle and remaining circle are

$$
S_e=x_e-a_e^X,\qquad
C_O=y+x_{e_0}+\sum_{e\ne e_0}a_e^L .
$$

Here $C_O$ is connected because each $a_e^L$ replaces one subarc of the original single circuit, with the same endpoints and orientation. Rounding the corners gives an oriented link. Under regluing,
$$
[C_O]+\sum_{e\ne e_0}[S_e]=[B_O]
$$
in the complement of the data knots. The small parallel copies of each $a_e$ cobound a strip disjoint from the knots. This identity controls the *sum* of the linking numbers. It also locates the individual components. The $S_e$ are in $X$. The only part of $C_O$ in $X$ is $x_{e_0}$ at the omitted station. A mark indicating that a particular collection of outside circles belongs to this $C_O$ must be supplied by a further part of the construction. Recording that partition as an unlabelled list of sets could itself store the proposed matching.

The same disk distinguishes the local surgery question in a double. If $E'=X\mathbin{\natural}L_O$ and the double glues corresponding disk and surface pieces, doubling the attaching disk gives a separating sphere. The $L_O$ side is the punctured double of a solid torus, hence a punctured $S^1\times S^2$. The surface curve $B^*_O$ in this region runs once along the core of the solid torus. If its back push-off is boundary parallel to that primitive slope, its chosen framing is a parallel on the torus and all other surgery tubes miss the separating sphere and this region, surgery replaces the punctured summand by a ball relative to its boundary. To see this, a meridian disk in each solid torus doubles to a sphere meeting the pushed-in curve once. Equivalently surface-framed surgery compresses both tori along a slope intersecting a meridian once, yielding two balls. The separating sphere stays fixed. The marked arc $x_{e_0}$ can still attach to the ball at the omitted station. This local surgery supplies no identification of marks at any of the other exterior faces.

These frontier and chain arguments also apply with other choices of band sides if every disk has one handle at each side and the resulting attachment graph is a circuit. The geometric solid-torus statement depends only on that graph. The decomposition into the individual outside circles additionally requires the two ends of each $x_e$ to belong to the same $F_e$. For an arbitrary side pattern each unused flat face is another relative-frontier disk, and a path component of the attachment graph gives a ball. An uncut negative row outside these disk products and handles does not alter the local block. A marked route through it may join *different* frontier disks or attach from elsewhere in $X$, in which case its incidence must be traced separately. In particular the local theorem by itself gives neither a match nor an obstruction for such an extra route.

For example, suppose $\pi$ is an involution with $\pi(a)=b$ and $a\ne b$. The positive row $+_a$ has source index $a$ and target-pair index $b$, whereas $+_b$ has source $b$ and target-pair index $a$. A single mixed band joining the source side of $+_a$ to the target side of $+_b$ joins two index-$a$ faces. Its block is a ball with three frontier disks, the band sum and the two unused faces. Both unused faces have index $b$. A negative row $-_u$ has index $u$ at both of its own stations. These local indices explain which entries a reporter attached to the opposite faces can see. Any proposed extra route using an uncut negative must give its two actual incidences outside the ball before it can identify $a$ with $b$.
