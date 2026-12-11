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
