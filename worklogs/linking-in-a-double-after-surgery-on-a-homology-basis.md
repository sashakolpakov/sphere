# Linking in a double after surgery on a homology basis

Let \(E\) be a connected compact orientable submanifold of a PL three-sphere, with connected boundary of genus \(g\) and connected complementary manifold \(H\). Let \(J_1,\ldots,J_g\) be disjoint oriented knots in the interior of \(E\) whose classes form an integral basis of \(H_1(E)\). Take two copies of \(E\) and glue them by the identity on the boundary, using the opposite orientation on the second copy. Perform framed surgery on the copy of \(J\) in the second half. Measure its framings in the original oriented sphere before reflection. Let \(L\) be its symmetric integral linking matrix there, with the chosen framing numbers on the diagonal. For disjoint integral one-cycles \(A,B\) in the first half, use columns \(a,b\) for their homology classes in the specified basis. The surgered double is an integral homology sphere and

$$
 \operatorname{lk}_{\rm new}(A,B)
 =\operatorname{lk}_{\rm original}(A,B)-a^{\mathsf T}L b.
$$

Hence all original pairings involving a cycle null-homologous in \(E\) survive. More generally a correction depending only on the known target labels can be subtracted from a reading. This formula does not by itself imply simple connectivity.

## Boundary homology computation

The splitting of the original sphere gives an isomorphism \(H_1(\partial E)\cong H_1(E)\oplus H_1(H)\) by Mayer–Vietoris. These groups are free of rank \(g\) on each side, by Alexander duality and the rank of the boundary homology. Choose boundary classes \(\lambda_i\) mapping to \([J_i]\) in \(E\) and to zero in \(H\). Choose a basis \(\alpha_i\) of the kernel on the \(E\) side so that a two-chain in \(E\) spanning \(\alpha_i\) intersects \(J_j\) by \(\delta_{ij}\). Such a basis exists by integral Poincaré–Lefschetz duality and the pair exact sequence, using \(H_2(E)=0\). Use these same boundary classes on both copies.

Drilling \(J\) in the original copy of \(E\) adjoins its meridians \(m_i\) freely to the lifts \(\lambda_i\) in first homology, by excision and the pair sequence. Give \(m_i\) linking number one with \(J_i\). Then \(\alpha_i=m_i\) in the drilled exterior, by the transverse intersections above. A framed push-off of \(J_i\) represents \(\lambda_i+\sum_j L_{ij}m_j\). Indeed it projects to \([J_i]\) upon filling the drilled tubes, and linking with the original \(J_j\) determines every meridian coefficient since \(\lambda_i\) bounds in \(H\). Surgery therefore makes \(\lambda_i+\sum_j L_{ij}\alpha_j\) bound on the second side. These classes span the full kernel there. Gluing the first copy kills every remaining first-homology generator.

In the first copy take a chain with boundary \(B-\sum_i b_i\lambda_i\). Its intersection with \(A\) measures the original linking, since the \(\lambda_i\) can be capped in the old complementary manifold away from \(A\). To cap in the new double, add chains on the second side with boundary \(\sum_i b_i(\lambda_i+\sum_j L_{ij}\alpha_j)\). On the first side subtract chains spanning \(\sum_{ij} b_i L_{ij}\alpha_j\). Their intersections with \(A\) give the displayed correction.

## Two ways to identify the resulting sphere

If the knots can be simultaneously moved in \(E\) to the complete system of meridian curves of an original complementary handlebody \(H\), the surface framings realize a stronger conclusion. Surgery in the second copy attaches two-handles along those curves to both copies and glues the compressed surfaces. Each copy with these two-handles is the original sphere with an open ball deleted, since cutting \(H\) along its complete disk system leaves a ball. The second such ball caps the first. This identifies the reconstructed sphere with the original sphere **relative to the entire first copy of \(E\)**. In particular any link or graph retained in that copy keeps its original embedding. This applies directly to the simultaneous meridian hypothesis in the [mirrored ear filling](mirrored-sentinel-ears-have-a-dual-unlink.md#conditional-sphere-reconstruction-by-doubling-a-cut-exterior).

There is a separate criterion when \(E\) is a handlebody. Suppose there is a complete system of disjoint meridian disks in \(E\), with each \(J_i\) meeting disk \(i\) transversely in one point and missing all the other disks. The double is the boundary of the four-dimensional one-handlebody obtained by thickening \(E\). Attach the four-dimensional two-handles prescribed by the framed surgeries. Each attaching circle goes geometrically once through its own one-handle and misses all the other one-handles. The disjoint one–two handle pairs cancel successively, leaving a four-ball with boundary a three-sphere. The argument allows mutual linking of the attaching knots as embedded in the original sphere. In this setting the correction matrix above is needed for readings in the first copy.

## The counting test for one signed cycle

For a permutation of \(1,\ldots,b\), let \(d_v\) be the number of smaller values appearing after \(v\). Given its position in the numerical ordering, each \(d_v\) can be read independently. The full vector determines the permutation by inserting \(v=1,\ldots,b\) in turn with exactly \(d_v\) earlier-inserted values to its right. Thus one signed cycle and \(b\) numerically ordered marked components suffice if the corrected pairings recover these integers. A fixed palette recording an oriented integral chain of total multiplicity \(w\) in a triangulation of size \(N\) costs at most \(\exp(O(N+w))\) choices, by distributing the positive and negative occurrences among the oriented edges. The counting gain requires a family for which the corrected readout survives in sphere triangulations of size and marking cost \(o(b\log b)\).

## Splitting the surgeries between the two copies

Partition the basis into two sets of indices \(C,D\). Put the \(C\) surgeries in the front copy and the \(D\) surgeries in the back copy. Assume the sublink within each copy can be moved simultaneously onto the corresponding boundary meridians of the original complementary handlebody, with their surface framings. These curves form one complete disjoint system on the common boundary. Pushing them to the boundary from their respective sides and compressing therefore gives a sphere by the two-ball argument above. The knots in different copies can be moved independently.

Let \(J_d^f\), with \(d\in D\), be a front knot representing \(\lambda_d\) in the unoperated front exterior. Let \(l_{dc}\) be its original signed linking with the front surgery knot for \(c\). For any oriented marked curve \(\tau\) on the gluing surface, the new pairing is, up to the convention for the boundary orientation,

$$
 \operatorname{lk}_{\rm new}(J_d^f,\tau)
 = \pm\left(\lambda_d+\sum_{c\in C} l_{dc}\alpha_c\right)\mathbin{\cdot}_{\partial E}\tau.
$$

Indeed, drilling only the front \(C\) knots gives \([J_d^f]=\lambda_d+\sum_c l_{dc}m_c\), with \(m_c=\alpha_c\). The two sides have boundary kernels generated respectively by \(\{\lambda_c,\alpha_d\}\) and \(\{\lambda_d,\alpha_c\}\), over all indices in the two sets. This follows from the drilling calculation, since the surgery knots within each half have pairwise zero linking and zero surface framing in the original sphere. The displayed boundary class represents the front knot and bounds on the back. Push \(\tau\) into the back collar and intersect with a spanning chain there for that class. This gives the indicated surface intersection. For a boundary probe the contribution of each front surgery involves its **homology coordinate in the original exterior**, namely \(\alpha_c\cdot\tau\). The actual signed clock computations use this coordinate. [Disk and clock charts](disks-and-clock-columns-in-the-mirrored-ear-sphere.md)
