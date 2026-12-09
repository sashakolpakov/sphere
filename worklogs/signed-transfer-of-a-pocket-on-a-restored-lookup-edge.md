# Moving a private pocket and restoring its lookup edge

Start with one physical edge UV and pages UVs, UVy with distinct old names U,V,s,y. A two-tetrahedron single-face insertion at UVs replaces s on the edge circle by s,c,s for a fresh c. Repeat at the new UVc face with fresh t. The five source occurrences read s,c,t,c,s. The two UVc faces share the same physical Uc and Vc.

Pillow at UV from t to the chosen y. The material edge ty is now present. Each daughter UV has one of the two UVc faces, still on the same physical Uc and Vc. Their arcs form an embedded bigon in the sphere link of c. Split c along that bigon. The bridge between its two new vertices has degree two, and its opposite edges are the two distinct UV daughters. Flatten the bridge. Its two distinct c-side vertex names separate its opposite banks. Hence the two UV daughters fuse into a single physical edge. This uses the [bigon fusion](wall-axis-fusion-by-splitting-the-bin-vertex.md).

The split and flatten have zero net cost. Including both preparations and the primary pillow, the operation adds six tetrahedra independent of the distance from s to y. It preserves the four old true names. The new vertices are t and the two descendants of c. Every old lookup still appears on the single continuing UV; the t–y edge survives.

There is an exact normal form for the empty pocket. Keep one single-face insertion with c_out at UVs. In the otherwise original table insert t on the selected UVy face, then c_in on its new UVt face. The two source cells UVsc now contain c_out and are closed together across UVc_out. The UVct pair contains c_in and is enclosed by the primary pair UVty at the destination. The old sectors reconnect with the same corner maps. Thus the local words change by

    s → s,c_out,s          y → y,t,c_in,t,y.

The moved t sees the indexed y, but its c neighbour differs from the c still attached to the source s. This normal form loses the pairing of occupied sources to occupied destinations.

The [native verifier](verify_moving_bracketed_pockets.py) checks the physical bigon and flattening. After every move the full isomorphism signature agrees with an independently built direct normal form. Six transfers at a 48-tetrahedron seed end at 84 tetrahedra. Four transfers to the same destination end at 72. All twelve indexed sites keep their lookup, the index link is literally unchanged, and each transported vertex has exactly its own destination among those sites.

## A linear-size run with Θ(q log q) total angular release

Let q be divisible by four. Start with C₄*C_q. It has 4q tetrahedra; the helper edge UV sees the q distinct rim sites in order. Use the first quarter as sources and the opposite quarter as destinations. Put k=q/4 and perform one transfer per source, in fixed order, to the k destinations in an arbitrary permutation.

The normal form preserves every old sector and inserts new blocks only at the chosen occurrences. At every query, both old cyclic arcs from its source to its destination contain at least q/4−1 old intermediate sites. Consequently the positive cut makes two UV daughters of degree Ω(q). The bigon vertex split adds one sector on each daughter. The subsequent flatten removes those sectors and fuses the two physical directions. For degrees d₁,d₂ immediately before this flatten, the fused degree is d₁+d₂−2. Its contribution to the decrease in the [physical angular potential](angular-cost-and-reverse-decoding-for-pillow-runs.md) is

    log(d₁d₂/(d₁+d₂−2)) ≥ log(min(d₁,d₂)/2).

The bridge is deleted, transverse edge degrees decrease, and no compensating new edge is born in this flatten. Equivalently, it reverses a pillow with four distinct true corners. Each of the k flattens therefore releases at least log q−O(1). Each affects a bounded number of edges of degree O(q), giving the matching upper estimate for these flattens. The final size is exactly 4q+6k. Thus the required scale of accumulated signed angular decrease is geometrically attainable with linearly many cells.

The k! source choices in this example realize no additional sphere types: because all source faces and destination faces are distinct, the direct normal form makes one simple insertion at each source and the same nested insertion at every destination independently of the pairing. This is an actual factorial collision even with the original tetrahedra fixed. A counting enrichment must keep a separate association while performing the fusions; the availability of angular release no longer needs to be conjectured. See the [full relative face-table comparison](bracketed-pocket-reset-is-a-source-and-destination-factorization.md).
