# Pair the short central caps before joining the long arms

The prepared native chart admits a bounded-cost cap connector and one outer disk that preserves it. This avoids carrying a subdivision of the short central spoke onto a long working spoke. The source-strand continuity and the manufacture of the prepared chart from a prior shield remain separate obligations.

Use the interval pattern

    X | dL | cL | d0 | cR | dR | Y

with X,Y the long main-parity arms, cL,cR short main-parity arms, and dL,d0,dR short opposite-parity dummy intervals. Each of the five short intervals has two fine edges in the checked native table. Work with the actual passive A/C pages, not just parameter names.

First perform the marked main-parity fold across d0, joining cL,cR. Its two caps have the usual small-cap-to-Q incidence. Crucially, the actual private U+ B_centre edge has degree 12, and its link contains both Q and the large cap. Subdivide that whole physical edge at a new green vertex. This adds 12 tetrahedra and gives the actual edges Q--green--L_large. Together with the existing small-cap--Q edge it pairs the cap cores. The whole short edge star is used; no partial subdivision of a high-degree long spoke is being assumed.

Prepare the passive A/C apertures at dL and dR, but do not perform independent outer main-parity folds. Instead use one disk

    Dmega = {U+,U-} * J.

The path J starts at B_X, runs over the left outer skip, the fine cL arm, the live d0 skip, the fine cR arm and the right outer skip, and ends at B_Y. It has nine edges in the displayed table. Its station occurrences are read from their bordering fine tetrahedra. In particular the two endpoints of the live central skip are the true copies bordering cL,cR. The exact verifier checks that every common edge germ agrees throughout the 18 triangular faces of Dmega.

The central spoke subdivision has changed tetrahedra containing B_centre. The Dmega faces are the opposite U± flanks; they survive unchanged. Neither B_centre nor green is a vertex of Dmega. Inflate this disk, cut its two terminal U+U- pages at B_X and B_Y, and perform the complementary endpoint-page fold. In the native table the cut is a ball and the folded result is S³. The real U+ B_X and U+ B_Y rails become one physical edge, and the same holds in the minus sheet. The central green vertex remains a single vertex adjacent to Q and to the large cap. B_centre has not been absorbed into either long working spoke.

The supports just described depend on the fixed dummy arms, with the long arms entering only through their endpoint pages and unchanged boundary germs. Lengthening X or Y does not increase the central edge degree or the number of Dmega faces. The prepared relative operation therefore has constant local cost with respect to those data widths. This does not assert that preparing its old marked source track has constant cost.

Root read and independently reran [the exact face-table verifier](verify_dummy_chain_disk.py) on 8 December 2026. It reports degree 12, nine boundary-chain edges, 18 disk faces, a surviving private connector, coincident real rails in both sheets, and S³. The verification starts with refined passive pages already installed at all relevant stations.

## What this does not yet establish

Dmega has internal fine stations. Cutting the disk can split those vertices, even though the cap and green cores lie outside it. Thus the old source-to-guard track and all red cap ports must be followed through the actual copies; retaining green alone is not a reference inverse. The next clean front must also preserve the cap cores, the intended source continuations and the appropriate future working strips. Finally, the five short intervals and their passive pages must be created inside the preceding shield while carrying the old witness track. These checks are required before this operation can be used as a terminating cleanup in the lower-bound construction.

The extended checker now includes the next outer guarded front. Root read and reran that extension: the green connector survives, and all four physical working rails agree from the left long arm through the new bridge to the right long arm. However, both ordinary endpoint source charts fail their live-bank test. At each central endpoint the original gap-side D/H source still reaches the large cap, while the original live-side H--station edge and its intended Z--station edge attach to different true daughter vertices. The reported pairs are `(False, True)` for both endpoints, ordered as `(live, gap)`. Thus the ordinary endpoint source cannot be used in this cleanup. This is an actual obstruction in that chart, not an untested continuation assumption.

The separate [private passive chart](private-disposable-passive-chart.md) supplies a single old witness track through the interior of a C-side switch page, with bounded support and unchanged exterior boundary. Its coupling to the central marked fold must enter away from the live stations cut by Dmega. That coupling remains the active unresolved step.

## A transverse skip fixes the prepared endpoint defect

The prepared chart now has a corrected alternative, also independently read and rerun by root. Choose disposable stations a in cL and b in cR, outside the two central cut endpoints. Across the transverse path U+--A--C--U- insert a doubled front K′. At each end its AC station triangle has the old H subdivision, so the cut disk has ten actual triangles. The two explicit seven-tetrahedron fillings in [refined_transverse_skip.py](refined_transverse_skip.py) supply U+ab and U-ab on the same new edge, at cost 14. All triangle occurrences and their banks are checked before the cut.

Use this shortcut in Dmega, omitting the central l0,r0 stations and their source ports. Its path now has seven edges and its disk has 14 faces. The following endpoint fold and outer guarded front preserve both ordinary D/H source banks at both central endpoints: the verifier reports `(True, True)` twice. It also preserves the six-edge private side-source path, the cap connector, all four real working rails and S³. The original 18-face variant remains in the verifier and still reproduces `(False, True)` at both endpoints, so this check distinguishes the repaired geometry from the failed one.

This establishes the correction on the prepared page table. In a fresh connector, supplying the common AC pages at a,b is an additional marked operation. Those pages can themselves separate the inherited old witness from the central guard. Their construction must therefore be checked with that whole old source present. K′ also has A,C in the interior of its cut disk and can split them; inherited unspent source pages must be compared to the resulting working A/C germs. Passing the prepared endpoint tests does not discharge either requirement.

## The assembled exterior source still separates

The [full-frame source checker](verify_full_frame_private_source.py) now supplies three actual private passive windows, the central C switch and correction, and an explicit older receipt vertex Q_old joined to the exterior u. It uses the genuine transverse path U+--A--u--b--v--C--U-, so no nonexistent common AC shortcut is assumed. After this 12-cell front, the outer fold and the final working front, the sphere has 499 tetrahedra.

Root read the assembled table and independently reran it. The internal u daughter and both m copies can reach g within the supplied dummy support, but the u daughter attached to the actual Q_old edge cannot. The two relative dual regions share precisely the five current working poles and the four active physical rails, with degrees 25,25,30,30. In this check the allowed support includes all dummy arms and two fine-edge collars at the real-arm ends, and excludes the new active front. It proves failure of the intended bounded retired routing in that supplied support. It is not a global nonexistence theorem for arbitrary alternative charts.

Thus this full-frame insertion repairs the inner source halves while splitting the attachment to the older witness. It transfers one pending record instead of removing it. Further repetitions of this single-record wrapper have been set aside. The next target is a [two-receipt contraction](two-receipt-contraction-by-one-bank-record.md), in which two processed receipts leave only one new usable bank-pair record.

Separately, the prepared corrected chart does retain all 30 owner pages at 15 unspent original stations: both source-owner pages have the actual A/C station rails of their working fine arms, and all lie on one physical passive AC. The prepared source success does not supply the missing older-receipt association in the assembled chart.
