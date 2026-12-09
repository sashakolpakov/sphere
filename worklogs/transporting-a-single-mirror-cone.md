# Transporting one coherent backing cone across a query gate

Use the parameter ball conventions of [the native pool operation](one-sided-pool-splits-and-joins.md). Let a pool backed by a single cone with apex O be split along an existing mirror diagonal f=ac. Its retained and transferred mirror triangles at f have third corners l and r. A fresh query mirror D is any triangulated polygon with n boundary edges, including f. Its triangle at f has third corner t. The fresh backing apex is N. Write P for the near pool centre and F for the joined far centre. All letters here designate occurrences. Old interface cells and their unperformed exterior pairings are retained.

The physical link of the gate edge after the join has the circuit

    P — N — t — F — r — O — l — P.

In particular Of occurs between the old l and r columns, while Nf occurs between the P and t columns. Even when O and N denote the same true pole, the new far mirror need not have a coherent opposite cone. The new near and far mirrors of a complementary combinatorial cut inherit this same issue.

## A relative repair with one old donor

In this chart the old cells supported by the repair are exactly

    NPf, Plf, lOf, and N*D.

The first three form the join of f and the path [N,P,l,O]. The last ball is attached along its triangle Nf. Make this as a parameter ball, deferring every exterior face pairing. A physical chart is required to have these interior pairings, and its interior must be private. It may have noninjective exterior attaching faces. In particular the old far O*r*f and F*r*f lie outside the repair.

Use a second parameter edge f' with the same endpoints a,c. The output cells are

    NPf', Plf', lOf', ONf', and O*D,
    plus ONxy for every boundary edge xy of D other than f.

The four f' cells form its full circular star with link (N,P,l,O). Every triangle incident to f' is paired there. The O*f triangle in O*D is exposed to the old far O*r*f. Other pairs of equal facets join by their labels, distinguishing the f' and f facets. Thus O now backs D and the whole transferred old mirror across the SAME physical Of. The near P still has its old two faces along either side of the diagonal and its contiguous O-backed mirror. The physical near edge f' has become private and distinct from the far edge. The old transferred mirror, its far cones and every older exterior attachment stay in place.

To prove ballhood, cone O over its boundary antistar in the input ball. Its boundary link originally bounds the triangular disk at the terminal O corner. The antistar is consequently a disk. The four re-coned near cells are P*N*a*O, P*N*O*c, P*O*l*a and P*O*l*c. In the latter pair flip Ol to a fresh ac in the mirror of P using the two-to-three move. The three resulting cells are PacO, Pacl and Oacl. Prune O from the near front by three-to-two on its private PO in P*N*a*O, P*N*O*c, PacO. This gives PNac and ONac, and completes the displayed table. Equivalently these two steps fill the same boundary by the cyclic f' star. The two physical ac edges are required by this proof.

The entire labelled boundary consists of the triangles of D, the triangles Nxy for boundary edges xy different from f, the single Of and the six triangles xuv with x in {a,c} and uv successive on [N,P,l,O]. Each boundary identification is cornerwise the identity. If s=n−2, the inputs contain s+3 tetrahedra and the outputs s+n+3. The surcharge is exactly n, independent of either old daughter size. The permanent file [verify_single_mirror_transport.py](verify_single_mirror_transport.py) checks both balls, the entire labelled boundary and edge/vertex partitions, the private degree-four edge, and the physical old/new mate at Of for all choices of fan centre with n=3,6,13. The proof allows every polygon triangulation.

Several donors on the same fresh query can present *different parameter O corners*. A cone over the entire fresh disk uses one corner only. Identifying these distinguished vertices changes the boundary map of the naïve many-donor support even when their true vertex names agree. An enlarged relative support would need real connecting sectors in the link of the backing apex. Their existence and total mesh are undetermined here.

## Several backed patches and a literal seam flip

Suppose the fresh mirror has several pairwise vertex-disjoint donor gates on its rim. Their incident fresh triangles are then distinct. Apply the one-donor repair on each such triangle in place of the whole D, leaving the other fresh triangles backed by N. The interiors of the repair balls are disjoint, and their labelled boundary maps are the identity, so common boundary pairings can be restored. The fresh-rim surcharge is three cells per donor. On an interior diagonal separating a repaired triangle from an unrepaired one, the two backing sheets meet through the actual tetrahedron ONuv left by the repair. When two separately repaired triangles meet, the two bridges O_i Nuv and N O_j uv meet on Nuv. Hence the joined far mirror gets a patchwise backing with physical connector facets, requiring no identification among the old O_i. Each donor has a coherent old backing along its chosen gate as in the preceding theorem.

More generally consider an active diagonal uv with third corners x and y, active-front centre P, and backing apices O_0 and O_d. Assume its entire actual star, against the outside parameter boundary, is the join of uv with the circle

    (P,x,O_0,O_1,…,O_d,y).

The interior sequence represents d actual connector tetrahedra uv O_i O_(i+1). One can change the active diagonal to xy, backing both new triangles by O_0, and move the connector path out to uy and yv. To see this, triangulate that displayed circle by the triangles Pxy, xyO_0 and yO_iO_(i+1) for 0≤i<d. Cone the resulting polygon disk separately from u and v and glue the two cones along the whole disk. This is a parameter ball with the old boundary, the two cones from u,v over the original circle. The old star had d+4 tetrahedra and the new one has 2d+4. In particular a single real connector has a relative five-to-six move and a coherent backing has a zero-net four-to-four. For each i the new u and v connector tets pair with each other on yO_iO_(i+1): those triangles are internal faces. Interchanging x and y gives the opposite patch choice. A physical application must retain all old interior matches and restore the same corner maps on the boundary.

This prices one mirror flip by the number of connector sectors on its diagonal. Future lookup may cross several earlier patch boundaries. Their total path length and a shared repair across spatial gates are still open.

Two distinct gate triangles may share one fresh diagonal xy. Before either repair their N-cones meet on Nxy, a boundary face of each support. The two relative repairs both fix that face cornerwise. The outgoing connector tetrahedra O_i Nxy and O_j Nxy then pair on the old Nxy and form a two-sector path. This assumes the old donor strips have disjoint interiors and meet the fresh backing only at their listed gates.

Connecting k terminal corner charts by a tree of sectors in the link of the true backing pole need not consolidate them in a ball. For example remove the k terminal tets O_i l_i f_i from the old support, and replace them, together with proposed corridor tets, by one ball O*D_link, where D_link is a disk containing the old terminal link triangles. If this ball attaches to the old remaining ball only on the k disjoint base triangles l_i f_i, the union is a handlebody of genus k−1. The first disk joins two balls; each additional disjoint disk adds a one-handle. A usable near-side corridor must instead attach on a single disk (or include cancelling two-handles). This condition involves the base faces as well as their pole-side links.
