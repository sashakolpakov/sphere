# The cost of materializing a private cap pairing

The [marked enlarged-page fold](perforated-spatial-page-fold.md#a-full-marked-fold-realizes-the-corrected-strands-directly) has two actual red cap vertices L_small,L_big and a common private ear Q. Its missing connection can be supplied at a cost linear in the degrees of the page-to-ear edges. Thus a bounded-degree dummy chart can carry a physically paired correction when the corresponding working-chart correction was too expensive.

Use two matching pages D_i=[u,v,b_i] with a private attached ear [u,b_i,Q_i], glued along [u,b_i]. Their union with its matching partner must have the full-fold topology already verified for the enlarged-page construction. A source strand pierces the interior of D_i at L_i. Its approach is on the v side of the ear, as in the marked-fold chart. Let d_i be the degree of the actual edge [u,b_i] in the ambient triangulation before folding.

Choose an arc alpha_i in the enlarged page from L_i to Q_i. It crosses [u,b_i] once in its interior and otherwise avoids every reference strand except its endpoint L_i. Subdivide the actual ambient edge [u,b_i] at z_i. This adds exactly d_i tetrahedra. Subdivide the two adjacent page regions so that L_i--z_i--Q_i is a literal edge path; with the initial marked face and ear triangulations this uses boundedly many additional cells. All refinements on the two pages are matching. On each ambient side they extend by the corresponding tetrahedron refinements. Other boundary changes are precisely the subdivisions forced by the incident edge star, whose cost is included in d_i.

Now perform the same full enlarged-page fold on the subdivided pages. This is a subdivision of the original topological operation, so its sphere assertion is unchanged. The interior point z_i has one copy on each cut bank; corresponding copies on the two matching pages fuse to z_small and z_big. The ear tips fuse to a single Q, since they are boundary points of the enlarged page. Consequently there is an actual path

    L_small -- z_small -- Q -- z_big -- L_big.

Its interior misses the two red cap arcs. This is the private green connector required by the [switch inverse](private-switch-witness-inverse.md). After retaining its core and four reference ports, the source correction costs only one of finitely many smoothing choices.

The extra tetrahedron cost is O(d_0+d_1+1) for this fixed tangle. For a fixed bounded number of through-strands a common finite page refinement gives O_R(d_0+d_1+1), provided the boundary tangle charts are supplied with bounded complexity. No high-valence vertex star has to be subdivided: the charge is to the two actual crossed edges.

This does not solve the dummy-pocket construction by itself. The actual operation there must supply these full matching pages, bounded crossed-edge degrees, and a retired location for the connector and its ports. In particular the old working enlarged page crossed its long UB edge; that edge's unbounded degree was the earlier obstruction. One cannot replace it by a different edge on a schematic diagram without verifying the native page and boundary attachments. Nor does creating a connector prove it survives a subsequent front that cuts its core.
