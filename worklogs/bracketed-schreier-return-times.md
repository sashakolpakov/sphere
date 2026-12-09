# Prescribing consecutive return times in the tetrahedron Schreier graph

Let the four generators of \(W=C_2*C_2*C_2*C_2\) be the face crossings of colours K, z, U and b. Fix \(m\ge1\) and \(k\ge3\). For every ordered \(k\)-tuple \((a_1,\ldots,a_k)\) of nonnegative integers summing to \(m\), there is a four-coloured triangulation of the three-sphere on exactly

\[
N=14m+2k
\]

tetrahedra in which the positive return times of the word \(s_U s_b\) at \(k\) consecutive points of a single \(s_U s_z\) orbit, in one of its two orientations, are \(1+a_1,\ldots,1+a_k\). Here the words act from the right. Both words have length two for all parameters. Consequently the number of uncoloured sphere face tables at this exact size is at least

\[
\frac{1}{48N}\binom{m+k-1}{k-1}.
\]

## Arbitrary repeated destinations

In the [double ring](opposite-edge-subset-registers.md) put \(3m+k\) distinct Kz edges in the following cyclic order. The first \(3m\) are consecutive triples consisting of a left guard, a source, and a right guard. The final \(k\) are the destination edges. For each source choose any destination, including one chosen earlier.

Split the current U at its faces on the source and the chosen destination by the four-tetrahedron digon construction. Its new b-colour vertex has exactly these two actual Kz edges in its link. Split the current b at the source's two guards in the same way. Its new U-colour vertex has a Kz face at each guard. Each of the first split's U daughters still has an old face at one guard. At that guard use the [complementary disk identification](simultaneous-station-stars.md#a-complementary-disk-identification) between the corresponding daughter and the second split's new U vertex. Apply this once at each guard. These two identifications add no tetrahedra. They reunite the two U daughters and the new U vertex, identifying the three distinguished KU edges and also the three distinguished Uz edges.

For the induction take the b daughter on the side away from the source. It retains every unused triple and every destination. Its distinguished Kb and zb germs remain common to those sites. All their original Kzb face occurrences persist. At the restored U, each has a face with the common KU and Uz germs. To check that the U slit separates the two guards even after earlier writes, work in the K-link sphere. Take one common U face and one common b face at each of the four distinct Kz directions for the source, its guards and the destination. They give four internally disjoint paths between the KU and Kb directions, each through its own Kz direction. Their rotations at the two ends agree up to reversal. This follows by deleting small disks about the two ends and reading disjoint arcs in the resulting annulus. Thus the two guards straddle the source in the required cyclic order at U. It also applies to a previously used destination with several U face occurrences, by choosing one. The b rotation still has its unused triples in order since the removed interval contained just the processed source among the live sites. A split at U changes only faces through U. The two complementary identifications open KzU faces at guards, and neither operation cuts another destination's Kzb face. This proves the induction. Every step costs eight tetrahedra. Every written pair still has its own b-colour vertex at the end.

## Reading a word on the uncoloured sphere

The destinations remain a consecutive interval of the Kz faces at the distinguished Kb edge. A U split leaves the active b-link face table untouched. A b split changes this rotation only in the source interval and at its two ends. Both rejoin faces omit b. The originals at all \(k\) destinations therefore keep their order with no new face interspersed. Around the Kb edge the other two colours alternate. Starting with the appropriate tetrahedron and advancing by two steps along this edge takes one representative of each consecutive Kzb face. This is precisely iteration of \(s_U s_z\) or its inverse.

Every destination starts with tetrahedral degree two. At its own U split it receives exactly two new incident tetrahedra. None of the other operations changes this degree. Its final degree is thus \(2+2a_j\). The U and b crossings generate the alternating edge-link circle of that Kz edge. Their product returns to the starting tetrahedron for the first time after half its degree, including the initial degree-two case. This proves the return-time formula. No receipt decorations are needed to read it.

An uncoloured table has at most 24 choices for the propagated four-colouring, \(N\) choices for the start and two directions. From each such choice the two fixed words determine one vector. Counting weak compositions gives the bound. With generator names already fixed, at most \(2N\) choices suffice, giving the corresponding lower bound for conjugacy classes of index-\(N\) subgroups of \(W\) whose coset triangulation is a sphere. The [subdivision inverse](matching-schreier-sphere-count.md#the-station-partition-in-the-sphere-subgroup) transfers the statement to ordinary simplicial spheres at size \(24N\) at a further loss of at most 24.

## Exactly what happens to the source permutation

For this seed with a consecutive triple per source, any two histories with the same ordered multiplicities have isomorphic four-coloured outputs. This includes every permutation when \(m=k\) and the multiplicities are all one.

Remove the two face pairings by which the first split's cap meets the old destination face. The detached component has the following ten tetrahedra. At each end \(i=L,R\) take the old guard tetrahedron \(A_i\) on the source side, the adjacent original source tetrahedron \(P_i\), the inner tetrahedron \(X_i\) from the backup split, and the two first-split cap tetrahedra \(P'_i,Q'_i\) in the same sector. Below a pair in a row means that the two tetrahedra meet along the face of that colour. Entries indexed by \(i\) occur at both ends.

| Crossing | Pairs inside the component |
|---|---|
| \(s_K\) and \(s_z\) | \(A_i,P_i\) and \(X_L,X_R\) and \(P'_i,Q'_i\) |
| \(s_U\) | \(A_i,X_i\) and \(P_L,P_R\) and \(P'_L,P'_R\) and \(Q'_L,Q'_R\) |
| \(s_b\) | \(A_i,X_i\) and \(P_i,P'_i\). The two faces at \(Q'_L,Q'_R\) attach to the destination. |

The guard switch gives the \(A_i,X_i\) pairs on both of its indicated colours. The remaining pairs follow from the two cone caps and the original doubled matching. The table has an involution interchanging L and R everywhere, so the two orientations of attachment give isomorphic insertions. Outside this component the two outer guard tetrahedra and the two outer backup tetrahedra reconnect across the vacated source interval in the same way for every destination choice. All source intervals are disjoint, hence after all removals the background has \(4m+2k\) tetrahedra and is independent of the requests.

At the destination Kz edge, following the two alternating colours passes successively through \(Q'_L,Q'_R\) between the two old sides of the cut \(b\)-face. Repeating the write at any of the resulting \(b\)-faces inserts another copy into the same linear sequence. Each destination thus has a chain of \(a_j\) identical components. This gives the asserted isomorphism, without retaining the names of the separated sources. In particular, a single isomorphism type can account for all \(m!\) bijections, even though every individual pair still has a physical witness.

There is a second explanation directly in the action. Initially \(s_K=s_z\). The cap pairs these two faces with the same neighbour, and every switch changes only one of \(s_U,s_b\). Thus \(s_K=s_z\) on the entire final tetrahedron set. Deleting the \(K\) crossing gives the coloured triangle dual of the true K-link. There is one true K throughout, so this link is a single two-sphere and includes one triangle per tetrahedron. Doubling its \(z\) matching reconstructs the full action.

## An independent fourth generator on the very same tetrahedra

For every fixed return-time vector above and even \(m\), one fixed three-generator action on its \(N\) tetrahedra admits at least \(\mathrm{Cat}_{m/2}\) different fourth permutations on that numbered set giving genuine three-spheres. Every period of every word in the fixed three generators stays the same. The uncoloured count over all return-time vectors at this exact size is at least

\[
 \frac{\binom{m+k-1}{k-1}\mathrm{Cat}_{m/2}}{48N^2}.
\]

Start from one construction for the given vector. At each of its \(m\) receipt vertices \(w_i\) take one actual face with vertices \(z,U,w_i\) from its first cap. Its two incident tetrahedra have the same \(zU\) edge. This is the distinguished common edge across all the selected faces, because each restoration identified both daughters' \(Uz\) germs. All opposite vertices \(w_i\) are distinct. Read the faces in the cyclic order of the link of that \(zU\) edge. Take any noncrossing perfect matching of their positions. At each pair switch the two \(K\) face pairings by bipartition. The faces share the actual \(zU\) edge and have distinct opposite tips, so the complementary disk identification preserves the sphere and splits this edge into its two angular intervals. All remaining matched pairs have both positions on one resulting edge by noncrossing. Their opposite vertices are still distinct since earlier switches only identified their own chosen tips. Induction realizes the whole matching without adding tetrahedra.

The three crossings \(s_z,s_U,s_b\) keep their original permutations. They still act transitively on the tetrahedra and give the same connected planar anchor. Distinct matchings change the fourth permutation differently since the switched faces use disjoint pairs of original tetrahedra. For an uncoloured output, at most \(48N\) choices of colouring, start and direction recover its vector. Fix a reference anchored table and the selected faces once for that vector. An isomorphism to its three-coloured anchor is determined by the image of one tetrahedron, giving at most \(N\) alignments. In each alignment the fourth face pairing reads off the full matching. This proves the product bound, including the case of all \(m!\) raw bijections collapsing before the fourth crossing is varied. The Catalan factor is exponential. A larger family of independently variable fourth permutations with a sphere certificate at the same cost is still needed for a superexponential rate.

## The exact sphere condition for arbitrary permutations of those faces

Permit the black sides of the \(m\) selected \(K\)-faces to take their old white partners in any order \(\pi\in S_m\). Write \(R\) for their first-return order around the common \(zU\) edge, following a \(K\) crossing and then a \(b\) crossing. Use ordinary right-to-left function composition for this permutation calculation. With \(c(\sigma)\) counting all cycles including fixed points, the resulting triangulation is a sphere exactly when

\[
                     c(\pi)+c(R\pi)=m+1.
\]

To prove necessity, take the sum of Euler characteristics of all links of vertices of colour \(z\). It starts at two since the original \(z\) is unique. In their three-coloured triangle duals the triangle and edge counts stay fixed. The vertices in these links correspond to alternating circuits of the three pairs of colours from \(K,U,b\). The \(U,b\) circuits stay fixed. On the selected black sites the original \(K,b\) first return is \(R\). Changing the partner at site \(i\) to the old partner at \(\pi(i)\) changes the next return to \(R\pi(i)\). The other \(K,b\) circuits are untouched. The original \(K,U\) return on the selected sites is the identity since each selected \(zw_i\) edge belongs to its own distinct \(w_i\). Its new return is \(\pi\). Therefore the final Euler sum is \(1+c(R\pi)+c(\pi)-m\). It is at most two by the transposition-length triangle inequality. In a three-sphere every such link has Euler characteristic two and at least one exists, forcing equality.

For sufficiency write \(\pi\) as a product of \(m-c(\pi)\) transpositions and apply the factors successively on the right to the white-partner assignment. Every step joins two cycles of the current assignment, since the factorization is minimal. Under the displayed equality every step also splits one cycle of the current \(K,b\) return, since its cycle count increases by the maximum possible amount over the whole factorization. In the geometric induction the true tips on the selected faces are identified precisely in the cycles of the current assignment. This holds at the start. At a step the two faces lie on one actual \(zU\) edge by the second condition, and have different true opposite tips by the first. Their complementary disk switch preserves \(S^3\) and merges exactly those two tips, proving the inductive claim. This supplies a sphere at every equality permutation.

Equivalently \(\pi\) lies on a geodesic for the transposition metric from the identity to \(R^{-1}\). Biane's characterization identifies these permutations with noncrossing partitions of the \(m\)-cycle, with each block given its prescribed cyclic orientation. Thus exactly \(\mathrm{Cat}_m=\binom{2m}{m}/(m+1)\) numbered permutations of this entire face set preserve the sphere. The same anchor inverse gives the stronger lower bound

\[
             S_{14m+2k}\ \ge\
    \frac{\binom{m+k-1}{k-1}\mathrm{Cat}_m}{48(14m+2k)^2}.
\]

This holds for odd and even \(m\). It identifies which of the \(m!\) permutations can enter a sphere lower bound through this particular enrichment. [Biane's characterization, stated in Féray–Kortchemski](https://ahl.centre-mersenne.org/article/AHL_2018__1__149_0.pdf#page=11)

For a bijective assignment, a source classification into \(h\) distinguishable, equally populated classes would suffice if it survived at total cost \(o(m\log h)\), with \(h\) tending to infinity and dividing \(m\). The resulting \(m!/((m/h)!)^h\) ordered class assignments have logarithm \(m\log h-O(m)\). The present unconditional return-time count is exponential in \(N\).

The [face-table verifier](verify_bracketed_edge_register.py) builds the cuts and identifications, recognizes the spheres with Regina, tests the two words, and compares uncoloured isomorphism signatures for all histories in its regression family. It also checks every noncrossing fourth-generator matching for eight selected faces on one anchor and tests all 120 permutations for five selected faces against the geometric sphere criterion.
