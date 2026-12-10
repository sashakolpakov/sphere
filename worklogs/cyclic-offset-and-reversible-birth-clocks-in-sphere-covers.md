# Cyclic offsets and reversible birth stages in sphere covers

For \(2\le q\le h\) there is one unlink, one probe knot and one access interval, depending only on \(q\), for which a degree-\(3h\) family of sphere covers gives at least

\[
                    \frac{q^h}{2h}
\]

different records. The record is a single lifted knot with paired stations and a set of single stations. It retains neither the projection nor the branch components. The fixed probe uses a meridian word of length \(4q+1\). Thus one can let \(q\) grow as slowly as desired. For example \(q=\lfloor\log_2 h\rfloor\) gives logarithmic cardinality at least \(h\log\log h-O(h)\) on \(3h\) sheets. The material cost to beat is \(h\log q\).

## The fixed branch model and what is marked

Take \(h\) original sheets \(v\in\mathbb Z/h\) and two further sheets \(a_v,b_v\) for each \(v\). Choose any function \(s:\mathbb Z/h\to\{0,\ldots,q-1\}\). The meridians \(c,p,x_0,\ldots,x_{q-1}\) of a fixed unlink have the following images. Products of permutations act right to left.

\[
 C(v)=v+1,\qquad P=\prod_v(a_v\ b_v),\qquad
 X_j=\prod_{s(v)=j}(v\ a_v).
\]

Here \(C\) fixes all new sheets. Empty products act trivially. The action is transitive. In the disk covering the base meridional page, the single \(h\)-cycle of \(C\) connects all original sheets. Each remaining active transposition attaches one fresh sheet, first \(a_v\) and then \(b_v\). Equivalently, the page is connected and its Euler characteristic is \(3h-[(h-1)+h+h]=1\). It is an oriented disk. Realize the branch components as stationary fibres in the preferred zero-framed \(D^2\times S^1\) in \(S^3\). The covering solid torus is the covering disk times the same time circle. The exterior solid torus lifts to one solid torus since the page has one boundary circle, and its meridian is the time direction. Filling gives \(S^3\) for every \(s\). [Unlink covers and the disk condition](composition-and-fibre-products-in-the-unlink-disk-sector.md)

Realize any prescribed meridian word by a loop in the punctured disk and take its graph over the time circle. The resulting downstairs knot meets one page in a chosen basepoint. Choose the access interval from that point to the branch value for \(p\) on the page, giving the basing used for \(P\). The preimage of the interval has an arc pairing \(a_v,b_v\) through a simple ramification point for every \(v\), and one ordinary tail for each \(v\). Keep the knot, the pair arcs, and the attachment sites of the ordinary tails. The tails may then be discarded. These are finitely many **kinds** of mark, independent of \(q,h\). The general offset decoder uses the ordinary sites. A permutation subfamily below can discard them.

## A word that reads an arbitrary cyclic offset at every site

Put \(A=\prod_j X_j\). This exchanges each \(v\) with \(a_v\). In the sheet action define

\[
 B=\prod_{j=0}^{q-1} C^j P X_j P^{-1}C^{-j},\qquad W=CBA ,
\]

with factors displayed in increasing \(j\) from left to right. Each transposition in \(B\) joins the sheet \(b_v\) to the original site \(v+s(v)\). Hence \(B\) is a product of disjoint cycles, one star product at each destination, with its own order on incoming leaves. Since \(P\) commutes with \(C\) in the sheet action, a **single fixed base word** for \(W\) is

\[
 c\;p\;
 [x_0\,c\,x_1\,c\cdots c\,x_{q-1}\,c^{-(q-1)}]
 \;p^{-1}\;[x_0x_1\cdots x_{q-1}].
\]

Its expanded length is \(4q+1\). The simplification uses the permutations when moving \(P\) outside the product. No commutation of free base meridians is required. Choose the traversal convention for the section accordingly.

Follow the resulting permutation from an original \(v\). Its next station is \(a_v\). It then visits precisely those \(b_u\) for which \(u+s(u)=v\), in the order determined by \(B\), before going to \(v+1\). These packets exhaust every sheet once. Thus the entire preimage of the probe is a single knot. This argument includes empty destinations and destinations receiving several leaves.

Read the knot in an orientation and root its old sites. The first paired station following old site \(v\) is \(a_v\). Follow its physical pair arc to \(b_v\) and read the last old site before that endpoint, say \(t\). The forward offset \(t-v\) modulo \(h\) is \(s(v)\), since \(0\le s(v)<q\le h\). There are at most two orientations and \(h\) roots. This proves the stated count. It uses the cyclic order observed in the covering space. [Literal word and anonymous packet decoder](verify_cyclic_offset_cover_records.py)

## A fixed set of meridian cycle types and two full cycles

Let \(h=bk\) with \(b,k\ge2\), and put \(q=2k\). Partition the oriented old cycle into \(b\) consecutive blocks of \(k\) sites. For every block independently choose a bijection to the successor block, using the first block after the last. These choices give \((k!)^b\) different permutations \(f\) of the original sites. Set \(s(v)=f(v)-v\bmod h\). If the within-block positions are \(i,i'\), the forward displacement is \(k+i'-i\in[1,2k-1]\), also across the closing gap.

Now each packet on the full lifted knot has the form \(v,a_v,b_{f^{-1}(v)}\). **Discard all old sites and all ordinary interval lifts.** Along the knot, \(a\)- and \(b\)-endpoints alternate. Choose a cyclic direction, which alternating class is the \(a\)-class, and its starting endpoint. There are at most \(4h\) choices. Label the \(a\)'s in order; the arc from \(a_v\) ends immediately after \(a_{f(v)}\). This recovers \(f\) and hence the offsets from the unlabelled circle and its chords alone.

Write \(\tau_i\in S_k\) for the successive block bijections in within-block indices. On block zero the first return of \(f\) is \(\tau_{b-1}\cdots\tau_0\). The product is uniform on \(S_k\). Exactly \(1/k\) of the inputs therefore make \(f\) a single \(h\)-cycle, in addition to the probe already being a single \(3h\)-cycle. In this subset also fix every meridian's cycle type. The clock and the guard already have fixed types. For all the other meridians it suffices to fix the numbers \(|s^{-1}(j)|\), which sum to \(h\). There are at most \(\binom{h+q-1}{q-1}\le 4^h\) possibilities. Some one such choice retains at least

\[
                 \frac{(k!)^{h/k}}{4h\,k\,4^h}
\]

different projection-forgotten records. Its logarithm is at least \(h\log k-O(h)\) uniformly for \(2\le k\le h/2\) dividing \(h\). This is a count among actual spheres with the same peripheral cycle data. It also gives at least as many conjugacy classes of the associated transitive monodromy actions over this fixed base, since an isomorphism of covers over the base carries the lifted knot and active intervals to one another.

## The size estimate for the offset records

The literal section can be meshed in \(O(q\log(q+1))\) tetrahedra downstairs. Use a bounded-valence balanced access chart of the punctured disk, tracing each of its \(4q+1\) letters in \(O(\log(q+1))\) triangle passages. The adaptive prism mesh, the filled exterior, the stationary fibres and the single cut-page interval have this total size. The ordinary lift costs \(O(hq\log(q+1))\). [Section and filled ambient mesh](permutation-graphs-from-four-component-hopf-sublinks.md#an-explicit-subfamily-and-its-ambient-cost)

The radial construction gives the **actual lifted knot with its guard arcs and stations** an \(O(h\log(q+1))\) mesh. The direct section construction below gives the earlier \(O(hq)\) estimate. [Radial braid mesh](radial-braid-mesh-for-the-actual-offset-lift.md) In the disk upstairs, take the standard rotation on a central disk around the order-\(h\) ramification point. The \(h\) original fibre points occur in cyclic order around it. Each point has a private pair of arcs in its outer sector, one from \(v\) to \(a_v\) and one from \(a_v\) to \(b_v\). This is the plane tree of active lifts of the base access fan, with only one old-to-new arc at each old point; no order of many colours at a single outer vertex has to be registered. Over \(p\) the moving basepoint gives simultaneous half twists on the second arcs, and over \(x_j\) it gives simultaneous half twists on the first arcs for its colour class. A common \(O(h)\) disk chart has a local piece per outer sector. A one-place rotation of the central points has a relative cylinder of size \(O(h)\): rotate the inner polygon and use one sector of shear across each panel of its outer annulus, returning the unmarked point set and the working page chart to the same layout. Each simultaneous local twist stage has a relative cylinder of the same size, using disjoint bounded patches and ordinary prisms elsewhere. The displayed word uses \(4q+1\) such stages including inverse rotations. The first page keeps the guard arcs and old points, and the complementary solid torus fills along the time meridian at linear boundary cost.

The lifted knot itself is an unknot in this chart. Denote its elementary outer arcs by \(\alpha_v=(v,a_v)\) and \(\beta_v=(a_v,b_v)\). In the lifted braid the half twists around the \(\beta_v\) commute with the central rotation, since their supports are disjoint. Expanding the product \(CBA\) as braids therefore gives one half-twist band ending at \(b_v\), supported along the image of \(\alpha_v\) under the guard twists followed by \(C^{s(v)}\), and one at \(a_v\) from the untransported \(\alpha_v\). Put \(b_v\) at the outer tip of its private sector. All factors except its sole band are supported in a disk containing the other punctures and omitting a pocket from the outside boundary to \(b_v\). Its band crosses that disk boundary once. Move the band to the end by cyclically permuting factors. A homeomorphism of the smaller punctured disk carries an ordinary arc to the last puncture to the inside part of this band, so the last half twist is \(g\sigma_n g^{-1}\) with \(g\) supported in the smaller disk. The closure of \(Dg\sigma_n g^{-1}\) is the closure of \((g^{-1}Dg)\sigma_n\); removing its last strand by braid destabilization leaves the closure of \(D\). The cyclically reordered remaining factors have the same closure as their original order with the one band omitted. Remove all \(b\)-tips, then all \(a\)-tips. The remaining rotation closes to the \((h,1)\) torus unknot. These knot isotopies can move the guard arcs on the cut page.

The same cyclic record has an independent construction in \(O(h\log(q+1))\) tetrahedra. Put an unknotted rim through all the old sites and the named positions of its packets on a ball boundary. It suffices to match the \(a\)-port of each packet to the corresponding \(b\)-port. Split the circle of old sites into cyclic consecutive blocks of lengths between \(q\) and \(2q\), using one block when appropriate. An offset is less than \(q\), so each source sends only into its own block or its successor. Each block receives at most its own length plus \(q-1\) ends. Use a private ball per block and one short connecting box to its successor, laid out in cyclic order beside the rim. Divide the terminals at the box into incoming and outgoing lists in chosen orders. The pairs now needed inside each ball are prescribed on \(O(q)\) ports. Any registered matching on \(k\) cyclic ports has a relative ball mesh in \(O(k\log(k+1))\) tetrahedra by binary stable grouping. A grouping layer costs linear size; the box ends can be given the grouping's two matching end charts. For the within-block balls one can first expose the local rim interval and two box-end lists around the boundary of a disk in their prescribed cyclic order. Place the private balls and the product connecting boxes in a fixed necklace in the large ball, and fill the complementary collar and central region with linear stock in the exposed boundary sizes. Equivalently use a product solid torus around the rim, one constant-cross-section block and connector per segment, followed by the complementary solid-torus fill in the standard coordinates. The single-block case uses the generic ball directly. Summing the block costs gives the estimate, including the sphere. This realizes the required order and pairing; the actual spatial lift can have different knot data. [Relative grouping meshes](../fixed-scaffold-word-enrichment.md)

With fixed edge and vertex roles there are \(\exp(O(N))\) ways to mark a triangulation of size \(N\). Thus if \(\exp(\Omega(h\log q))\) offset records can be realized in \(o(h\log q)\) tetrahedra for some unbounded \(q\le h\), the unlabelled sphere count is superexponential. The existing readout construction reaches \(O(h\log(q+1))\).

## A second probe whose insertion stages can be undone

Keep the same branch action, now with odd \(h\ge3\), and number the colours \(1,\ldots,q\). Use the recursively specified probe word

\[
 W_0=C,\qquad W_j=W_{j-1}^2(P X_jP^{-1})X_j .
\]

At any stage the active sheets form a single odd cycle, and all unused leaves are fixed. The right two factors are the disjoint triples \((v\ a_v\ b_v)\) for the current colour. In the square of the old cycle they insert \(a_v,b_v\) consecutively after each such \(v\). Thus the final probe again lifts to one knot, and the same single interval supplies precisely its paired and single stations.

For \(2^{q-1}<h+1\) the stages admit an intrinsic inverse. A newly born pair is adjacent. On its odd cycle of length \(L\ge h+2\), the next squaring sends its endpoints to smaller circular distance \((L-1)/2\). Under any subsequent squaring the smaller circular distance decreases by at most a factor of two, since a shortest path of \(r\) new steps is an old walk of \(2r\) steps. Inserting extra leaves cannot shorten either old arc between its endpoints. After \(a\ge1\) further stages an older pair is therefore at distance at least \((h+1)/2^a>1\). Exactly the newest pairs are adjacent, even when their number is zero.

Delete all adjacent paired leaves, assigning their preceding old anchors the current stage. The remaining odd cycle is the square of its previous order. On \(L'\) remaining sites its unique full-cycle square root is its \((L'+1)/2\)-th power. Indeed a root commutes with the given full cycle, whose centralizer is its cyclic group. Run this inverse for the specified number of stages, including empty ones. At the end the initial old cyclic order and the colouring are recovered with at most \(2h\) orientation/root choices on the unbased record. At \(q=\lceil\log_2(h+1)\rceil\) this gives the same thin entropy gain by a different mechanism, with no labels on the batches in the final knot.

The range matters for the last-pair decoder. When \(h=2^r-1\), a batch containing just one pair increases the clock length to \(2^r+1\). After \(r\) further squares that pair is adjacent again because \(2^r\equiv-1\pmod{2^r+1}\). One can leave intervening batches empty and insert the remaining pairs after other old anchors at the end. The older adjacent pair can then survive among the latest ones. The offset construction has no such restriction. [Independent sheet-permutation and inverse check](verify_odd_clock_birth_batches.py)
