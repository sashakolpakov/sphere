# Merging two front fans across a meridian bank with private supporting poles

Suppose a front edge \(cd\) has two incident front triangles \(cdv_1,cdv_2\). Its link in the three-dimensional filling is the interval

\[
                   v_1,u_1,x_1,\ldots,x_k,u_2,v_2,\qquad k\ge1 .
\]

The \(v_i\) are distinct front fan apices. The \(u_i\) are **distinct true interior vertices**, each backing its corresponding side of the bank. Assume that the displayed edge star and the following local bipyramid are embedded parameter balls, with distinct polygon vertices; the changes to the front take place in its free interior. Under these hypotheses the two front triangles can be merged into one common fan across this bank. The directions to the primary backing poles on the two sides become a *single* direction in the link of the merged front apex. The local number of tetrahedra touched is \(O(k+1)\).

First attach the boundary-flip tetrahedron \(cdv_1v_2\). The old edge \(cd\) now supports the bipyramid given by joining it to the displayed link closed by \(v_2v_1\). Refill the same ball by coning a polygonal disk from \(c\) and \(d\). In the disk use triangles

\[
        v_1v_2u_1,\qquad v_2u_2u_1,\qquad u_1u_2x_1.
\]

Fill the remaining region by a fan from \(x_1\) over the path \(x_2,\ldots,x_k,u_2\). For \(k=1\) this region contributes no triangles. The external faces agree, including the front after its flip.

The fresh interior edge \(u_1u_2\) has exactly four tetrahedra, with link the cycle \(c,x_1,d,v_2\). Collapse it. Locally this removes its four tetrahedra and pairs the opposite remaining faces along each equatorial edge, preserving that edge and identifying the two backing-pole corners. The nonloop edge is an embedded interior arc with distinct interior endpoints. Collapsing it preserves the underlying manifold: a regular neighbourhood of the arc is a ball and its quotient by shrinking the arc is again a ball relative to its outer sphere. The four-tetrahedron table gives the corresponding flattening on its link; extra common neighbours elsewhere need not merge. In particular an older *different* edge between the same backing poles can survive as a loop. The local octahedron and true endpoint hypotheses can be checked as in the [crossed fan repair](crossed-fan-clocks-after-an-arc-weld.md).

Write \(U\) for the merged backing pole. The front edge \(v_1v_2\) now has precisely two tetrahedra, \(cv_1v_2U\) and \(dv_1v_2U\), sharing their \(v_1v_2U\) face. Its link is the interval \(c,U,d\). The inverse of a [front vertex split along that interval](splitting-a-meridian-fan-along-two-link-edges.md) merges the two true front apices. In their new link the two occurrences of the path \(c,U,d\) are paired edge for edge. In particular the backing direction on its interior is the same on both retained front sectors. Supports at other slots depend on the earlier fan split.

For example, before splitting a front fan at rim slots \(a,b\), suppose an interior backing pole has two fans over the same parameter rim, one in front and one behind. A whole interval between \(a,b\) can be assigned its own true backing pole by the [two-sided private pole replacement](private-poles-from-double-fans.md), at cost four when its hypotheses hold. Splitting the front via this private pole leaves the two old rim sectors backed by distinct poles. At an original meridian bank with one occurrence in each sector, the present local repair can restore the common front support. After the merge the rear pole can have two different directions in the new backing link. An iteration of the [single-spoke exchange sequence](guard-spokes-and-spatial-blocks-in-the-exchange-disk.md) would also need to supply or price access in this rear link. The local repair alone gives no bound on that cost.

The [Regina checker](verify_distinct_pole_seam.py) completes the displayed edge star to a ball with both backing poles interior. It constructs both bipyramid triangulations, verifies that both actual edge contractions are legal and checks the intermediate and final balls. It covers link paths with one, three and five interior \(x\)-directions, plus a case with an extra pole-to-pole edge. After both contractions that extra edge is a degree-three loop.

## A forest of banks with disjoint interiors

Start with disk faces \(F\), each with its own front and interior backing pole \(v_F,u_F\). Suppose the banks to be erased have disjoint star interiors, the above embedded polygon charts, and form a forest on the faces. Assume their \(c,d,x_j\) corners are outside both pole sets and the unused charts retain the stated physical faces under the other folds. This last condition holds for disjoint closed supports apart from common main poles with disjoint angular patches. Disjoint intervals of a single initially double-backed rim can be privatized first using the two-sided fan construction, and each front ear can then be split toward its own pole. The complementary face keeps its original backing pole.

Apply one seam repair per forest edge in any order. The two ends of every pending repair still lie in different forest components, so their two true front apices and their two true backing poles are still distinct. At each join, the two primary backing directions become a single direction in the merged front link. Inductively all untouched slots supported by those primary directions in a component remain supported by its one direction. The total edit cost is the sum of the old bank link lengths. No rear path for an additional vertex split is needed between the merges in this forest.

One can also keep short explicit paths *behind* the merged front. Suppose the old seam chain begins with a rear corner \(y_L\), ends with \(y_R\), and has a distinct intermediate corner \(x_*\). The two parameter occurrences of \(cd\) can, in a fresh rear face fan, have their respective rear triangles subdivided from private \(y_L,y_R\). They then remain adjacent to their individual rear poles, and to the original rim corners. Use \(x_*\) in place of \(x_1\) in the central triangle \(u_1u_2x_*\), and fan each remaining polygon from \(x_*\). In particular the triangles \(u_1y_Lx_*,u_2y_Rx_*\) remain after the two folds. In the link of \(U\) the two local directions toward \(x_*\) are identified by the backing fold, while the front fold has no face involving \(x_*\). Thus the rear cores, understood as actual directions even when their physical vertex names agree, are connected by the path

\[
       b_L,\ y_L,\ x_*,\ y_R,\ b_R .
\]

With private unexposed chain corners this path runs in the interior of the rear disk in the backing link. It avoids the front rim even where an old rim slot has high valence. The checker verifies the physical equality of the two \(Ux_*\) edges for the longer chains. With independently reserved old seam charts these paths connect rear cores along the entire forest. For two ordinary rim slots whose respective rear cores still reach them, there is a rear walk of length at most two plus four times the forest distance of their faces. Removing repetitions gives a simple path between distinct slots. This supplies a short side for a subsequent split when its endpoints lie in nearby forest faces. A global application still needs those slot accesses and the distances through successive batches.
