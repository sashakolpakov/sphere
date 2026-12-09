# The group retained by a native row cut

Use the notation of the [native capped extraction](marked-native-caps-for-opposite-row-components.md). Cut the beta handlebody along the disjoint delta disks. Its components H_C are handlebodies of genera b_C. The graph describing the reattachment of these disks has cycle rank a. Attach the retained alpha two-handles R_C inside their respective components, obtaining the actual submanifolds X_C. Before the excluded alpha handles are attached, the resulting connected manifold W has

    pi_1(W) = (free product over C of pi_1(X_C)) * F_a.

This follows directly by taking a spanning tree of the disk-gluing graph. Gluing two components along a disk gives their free product; each remaining disk attachment adds one free generator. Attaching the R_C handles imposes only relations in that component's factor. No boundary-curve labels or isomorphism choices are needed for this group statement.

For the sphere input the abelianization is

    H_1(W; Z) = (direct sum over C of Z^(h_C)) + Z^a
             = Z^(p-1),

where h_C=b_C-|R_C|. To check torsion, omit one of the excluded alpha meridians. The other k-1 meridians give a complete disk system on the opposite handlebody; their intersection map onto H_1 of the beta handlebody is unimodular because the original manifold is an integral homology sphere. The retained columns are a subset of this integral basis, so their quotient is torsion-free. The free-product splitting localizes this primitivity to every X_C. This recovers the exact identity a+sum h_C=p-1 group-theoretically.

The remaining p-1 meridian relations normally generate pi_1(W), since filling them and the final sphere boundary recovers S^3. This number is minimal by the displayed abelianization. Every h_C=0 component in the construction is an actual ball, hence contributes the trivial factor. The surviving information is a free product of positive-boundary-genus submanifold groups, with a free factor of rank a, together with a minimal normal-generating family.

Minimal normal generation does not bound the ordinary number of generators of those factors by their boundary genus. The [fixed-periphery knot construction](../many-nonlocal-face-pairings.md) has one boundary torus and first homology Z, admits one normal meridional killer producing S^3, and has group rank growing linearly in its triangulation size. Thus replacing the remaining groups by free groups of ranks h_C would discard essential information. A successful upper code must encode that information economically or extract it into separately priced sphere pieces. For the lower search, the same observation identifies a route where sphere topology is certified by an actual meridional filling, but a superexponential count of the possible marked exteriors at linear cost is still required.
