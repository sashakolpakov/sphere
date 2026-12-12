# Saving an entire edge star per sphere and a second star per grid entry

Let $d\ge4$. For ordinary simplicial triangulations $H$ of $S^3$ with an oriented edge $e=ab$ of degree $d$, write $M_{n,d}$ for the sum of $1/|\operatorname{Aut}(H,e)|$ over their isomorphism classes of size $n$. The stabilizer fixes both poles in order. Sphere words of arbitrary length can use **all donor sizes in any interval of $d$ consecutive integers**, saving all $d$ edge-star tetrahedra per donor. A single output flag reads the word and the registrations up to the donor automorphisms. Consequently for each nonempty finite inventory $L\le n<L+d$ the unrestricted sphere rate is at least the positive solution of
\[
                    2d\sum_{n=L}^{L+d-1}M_{n,d}\lambda^{-(n-d)}=1.           \tag{1}
\]
For two successive perpendicular stacks, a stock of $F_{n,d,h}$ flag simplicial spheres of size $n$ with a fully ordered tetrahedron and the opposite edges of the flagged tetrahedron of degrees $d,h$ in order, gives the lower bound
\[
                            F_{n,d,h}^{1/(n-d-h+1)}.                            \tag{2}
\]
Thus the exponent's denominator in (2) counts exactly the tetrahedra incident to neither marked edge. Both results use actual outputs at native tetrahedron size. The [single vertex-star weld](negative-cost-simplicial-sphere-joins.md#one-weld-registers-a-complete-vertex-link) uses a different interface and allows an exponential number of side marks.

## Joining spheres along the rim

In $H$ the closed edge star is the ball $ab*C$, with $C$ the length-$d$ link cycle. Its closed exterior is a simplicial ball (PL Schoenflies) with two boundary disks $a*C,b*C$, sharing exactly the rim $C$. The edge $ab$ has been removed. Flagness of $H$ and absence of ambient chords of $C$ are unnecessary here.

Stack these exterior balls in order by matching each exit disk to the next entrance disk. Each junction admits the $2d$ dihedral matches of its two rims, propagated over the cone centres. Every step glues two balls along a boundary disk and leaves a ball with the two remaining end disks as boundary. All the rims have become a single ordered cycle up to dihedral symmetry. The end tips stay distinct. Cap the suspension boundary by the single fan on the edge joining those tips and $C$. This is $S^3$ with
\[
                          N=d+\sum_{i=1}^t(n_i-d).
\]
Parallel edges or faces on rim vertices can occur if initial rims have chords. The quotient is a valid generalized triangulation. Mark a tetrahedron in the cap, designating the first two corners as the entrance and exit tips. The last two corners give a directed rim edge. The physical cap axis, its link, and all of the cap are recovered from this flag.

After removing the cap, every candidate interior seam is a cone disk $x*C$ on the *marked physical edges* of the known rim. The cone tip is an interior vertex of the stack. Every off-rim vertex is either private to a single donor or is the identified tip of two consecutive donors. For a private vertex there is at most one possible cone face on any particular rim edge since the donor was simplicial. For an identified tip, every one of the rim cones and their radial edges was explicitly glued at the junction. Simpliciality on each side gives uniqueness there too. Thus there is at most one candidate disk at each vertex. Distinct candidate disks have disjoint interiors. Their interior vertices differ and all their other vertices lie on the rim.

A proper disk in this ball with boundary $C$ separates the two open end disks. For two candidate interiors, disjointness places them in a linear order between the ends. Equivalently, their tetrahedron shores towards the exit are strictly nested. A small open neighbourhood of an interior point of one disk supplies positive volume between the two disks. The intervening region is a ball with boundary the two cones on $C$. To see this, cut the stack along the first disk, obtaining two balls. The second disk remains a proper disk in the appropriate ball, with the same boundary $C$. Cut there as well. The same reasoning applies to an end disk and an interior candidate.

If the intervening ball has $b$ tetrahedra, its $2d$ boundary faces and connected dual give $4b\ge2d+2(b-1)$. Equality at $b=d-1$ would make its dual a tree. In this cut ball the incidence links are connected, so the internal face pairings generate the edge and vertex identifications of its normalized face table. A tree of tetrahedra assembled by these face pairings is a stacked ball. A leaf tetrahedron gives a degree-three vertex of its boundary. This is impossible in the suspension of a $d$-cycle for $d\ge4$. Therefore any two candidate volumes differ by at least $d$, and a candidate differs from either end volume by at least $d$.

Include the two ends as possible boundaries in the search. Read from the entrance in the stack without its cap. The next planted boundary is at volume increment in $[L-d,L-1]$, which contains at most one candidate or end by spacing. The word ends when this boundary is the exit. Cutting the read sequence and capping each letter by the fan recovers all input spheres, marked oriented edges and their rim identifications. No separator list or word length is supplied. For a list of donor types, the product of their edge-stabilizer orders bounds the number of gluing lists giving any one flagged output. Thus before forgetting the flag there are at least $(2d)^{t-1}\prod_i |\operatorname{Aut}(H_i,e_i)|^{-1}$ outputs. Summing over inputs and word lengths gives divergence of the sphere series at $z$ whenever $2d\sum M_{n,d}z^{n-d}>1$. Flags cost at most $24N$ and the [unrestricted rate exists at all sizes](../sphere-growth-alternatives.md). This proves (1).

## Stacking across the first stack

Use flag simplicial donors for this part and denote their fully flagged tetrahedron by $abxy$. Take $e=ab$ as the axis, and $f=xy$ as an oriented edge of its rim. At each interface use the unique dihedral match respecting $xy$. The cap has the new distinguished tetrahedron $a'b'xy$ at the same physical rim edge, with $a',b'$ the end tips of the ordered word. The previous inverse now recovers all four marked corners of each donor with their order.

These aligned stacks are flag simplicial. In an individual exterior the graph is the original graph minus the edge $ab$, and its clique complex is the exterior. Its rim is induced because $H$ is flag. Both cone doors are full subcomplexes of the ball, so their gluings are flag simplicial as well. Capping adds one edge between the two end tips. If there is one letter this restores the donor. In a longer stack the two tips have precisely the rim vertices as common neighbours. An off-rim common neighbour would have to be shared between the first and last letters, hence be a sole intermediate tip in a two-letter stack. The old edge to that tip has been removed in each exterior. Thus every new clique is a face of the cap fan, proving flagness after capping.

Around $f$, removing the $e$-fan deletes precisely the tetrahedron $abxy$, so each donor contributes a path of $h-1$ tetrahedra in the $f$-link. The paths concatenate and the cap supplies one closing tetrahedron. A row of $k$ independent donors has size $n'=d+k(n-d)$ and $f$-degree $D=1+k(h-1)$. Its marked cap axis $a'b'$ and $f$ are again opposite in the flagged cap tetrahedron. Form a column of $l$ independent rows along their $f$ axes, registering the marked $a'b'$ in every row. The final flagged sphere has
\[
 N= D+l(n'-D)
   =kl(n-d-h+1)+l(d-1)+k(h-1)+1 .
\]
Using $n',D,n,d,k,l$, the decoder recovers each flagged row and then each flagged donor. The $F_{n,d,h}^{kl}$ input arrays give distinct fully flagged simplicial spheres. Letting $k,l$ tend to infinity proves (2).

There is a geometric cost even when both rebates are taken. Outside the $e$-star each face $a z_i z_{i+1}$ and $b z_i z_{i+1}$ needs its own tetrahedron, where the $z_i$ run around the induced $e$-link. No two faces at one tip can share an outside tetrahedron because that would give a triangle in the induced rim graph, and no outside tetrahedron contains both tips. Exactly one such face at each tip uses the edge $xy$. All the other supporting tetrahedra avoid $f$, since a tetrahedron touching such a face and containing $x,y$ would again give a triangle in the rim. This supplies $2(d-1)$ distinct off-axis tetrahedra. Interchanging the axes supplies $2(h-1)$. The two lists have at most four common members. For any choice of a tip from each axis, only the rim sector incident to that second tip and missing its partner can supply such a tetrahedron from the first list. Hence
\[
                     n-d-h+1\ \ge\ 2(d+h)-8 .
\]
At the end of the first stack, every old rim edge is physically shared by all the input letters. In contrast, internal vertices along the new transverse $f$-link paths are private to one letter, apart from the identified junction tips. Indeed an internal vertex joined to $x,y$ cannot be an old rim vertex, since the old rim is induced. Consequently no second distinct edge of the original common rim belongs to the transverse rim. A third stack along one transverse rim edge therefore does not automatically give another rebate in every original grid entry. An unbounded rate from these rebates still requires a stock with enough intrinsic choices per off-axis tetrahedron.

The [native verifier](verify_edge_star_grid.py) reconstructs a five-letter mixed-size word with different rotations directly from its cone disks. It also recovers each level of four rectangular arrays and checks their cell counts and sphere recognition with Regina.
