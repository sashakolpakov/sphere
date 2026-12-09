# Growing a planar Schreier table by a pair of tetrahedra

Fix a connected planar bipartite three-coloured anchor, with matchings \(C_0,C_1,C_2\) from the black to the white sites. Number the two parts independently by the same set. Let \(D\) be a fourth matching giving a closed three-sphere, and let \(q\) be the old size of each part. Write \(F_i(a)\) for the cycle of \(C_i^{-1}D\) through black site \(a\). Write \(V_{jk}(a)\) for the black sites in its three-coloured component on \(C_j,C_k,D\). These are orbits of the two permutations \(C_j^{-1}D,C_k^{-1}D\). Write products right to left. Extend every old permutation to fix a new letter \(x\).

## A single subdivided anchor edge

Cut the colour-\(i\) edge at \(a\), replacing its row by \(C_i(a\,x)\). The other two anchor rows fix \(x\), so the new anchor contains a digon. Over the given old \(D\) the number of named sphere matchings is exactly
\[
                         1+|F_i(a)|.
\]
They are the extended \(D\) itself and \(D(b\,x)\) for each \(b\in F_i(a)\). Deleting \(x\) from the cycle notation of the fourth matching recovers \(D\). This describes every lift, including when the return has length one.

The singleton choice inserts a proper three-dipole. For a different choice of \(b\), the complementary colours of the new digon are \(i,D\). Cutting the two selected edges on the same old alternating circuit splits it into two, putting the black and white ends of the digon in distinct circuits. This is a proper two-dipole. If the selected edges belonged to different circuits, their replacement joins those circuits. Now black sites \(b,x\) belong to the same return in all three colours. In the full positive edge-return presentation send the generators indexed by \(b,x\) to \(-1,+1\) in the additive group of integers and send the others to zero. Every relation vanishes and the character is onto. The connected planar anchor is what permits this presentation on the moving edges. This proves the exclusion as well as the construction. [Return presentation](one-colour-sphere-switch-action.md#the-full-positive-presentation-in-the-rooted-anchor) · [Proper dipoles and cut circuits](../positive-dipole-descendants.md#the-attachment-sites-of-a-proper-dipole)

## Cutting two anchor edges

Choose distinct colours \(i,j\), let \(k\) be the third, and choose edges of colours \(i,j\) on a common alternating \(i,j\) circuit in the anchor. Let \(a,c\) be their respective black endpoints. The enlarged anchor has rows \(C_i(a\,x), C_j(c\,x), C_k\). It stays connected and planar. It splits the old two-colour face, extends each of the two other incident faces, and adds a black-white pair along colour \(k\). The new black and white sites can be joined to the two cut edges in a disk in the old face.

Put \(I=F_i(a)\), \(J=F_j(c)\). The exact number of sphere lifts **of this spherical parent** is
\[
 d(D)=1+|I\cap J|+
        |I\setminus V_{jk}(c)|+
        |J\setminus V_{ik}(a)|.
\]
The initial one is the singleton at \(x\). Every other term is indexed by a black site \(b\) in the indicated set and gives the matching \(D(b\,x)\). These sets are disjoint since \(J\subseteq V_{jk}(c)\) and \(I\subseteq V_{ik}(a)\).

With the singleton matching the black-white pair is a proper two-dipole of colours \(k,D\) by the common-face hypothesis. In the enlarged return of colour \(i\) the letter \(x\) is inserted into the old cycle through \(a\). The same holds for \(j,c\). The \(k,D\) return at \(x\) is a singleton. Thus the two fourth edges at \(b,x\) share exactly the circuits counted by membership in \(I,J\). Sharing both allows the direct sphere-preserving \(\rho_2\)-switch. Sharing only the \(i\)-circuit allows its inverse precisely when \(b,x\) lie in distinct \(j,k,D\) components. Before the switch the black sites in the component of \(x\), other than \(x\), are exactly \(V_{jk}(c)\), since the inserted piece simply extends the old \(j\)-edge in this residue. The same proof applies with the two colours reversed. If neither circuit is shared and the proposed endpoint were a sphere, the inverse would be a \(\rho_3\)-switch on that sphere with connected result. The connected case of the switching theorem would give an orientable handle summand in the sphere, contradicting its first homology. Connectivity in both tables follows from their common anchor. [Direct and inverse switch tests](one-colour-sphere-switch-action.md) · [Bandieri and Gagliardi, Theorems 4 and 8](https://arxiv.org/pdf/1105.0507)

The two set differences give moves beyond a proper addition at the new black-white pair. In either difference the pair shares just its colour-\(k\) edge. In the \(i,j,D\) residue the switch splits one return and joins one return. The two cut edges belong to a common alternating circuit before the switch, and the two replacement edges belong to a common alternating circuit after it. All four cut ends remain in one connected component, so the new pair lies in the same complementary residue. In particular its colour-\(k\) edge cannot be cancelled as a proper one-dipole. When \(b\in I\setminus V_{jk}(c)\), the \(i,D\) return splits, the \(j,D\) return through \(c\) joins the one through \(b\), and the two distinct \(j,k,D\) components unite. The change consumes one true vertex of colour \(i\). The symmetric statement holds for the other difference.

## A long return pays for genuinely different placements

Take \(D=C_k\) on any connected planar anchor. This is a sphere since its \(k,D\) returns kill all the generators. Here \(V_{jk}(c)=J\) and \(V_{ik}(a)=I\). Thus the number of lifts for any two-edge cut is \(1+|I\cup J|\), of which \(|I\mathbin{\triangle}J|\) have a noncancellable new pair. In the bipartite plane graph with vertices the \(i,k\) and \(j,k\) faces and an edge for each \(k\)-site, the construction folds the new edge onto an old edge incident to either endpoint.

There can be linearly many choices on a fixed enlarged anchor with no anchor digons. Start with a prism whose two rims have length \(2m\), \(m\ge4\). Give the rims the same alternating colours \(i,k\) and the vertical edges colour \(j\). Every \(i,j\) or \(j,k\) face is a square and each \(i,k\) rim has \(m\) black sites. Take the coloured connected sum of this planar graph and a cube at opposite-part vertices, splicing edges by colour. The incident \(i,j\) and \(j,k\) square pairs become hexagons and the incident rim becomes two edges longer. All other faces persist. On the new \(i,j\) hexagon select an \(i\)-edge on a rim or its continuation and the opposite \(j\)-edge. The cut creates two squares in that face and lengthens the selected \(i,k\) and \(j,k\) faces. No digon appears. The set \(I\) has at least \(m\) sites and \(J\) has at most three. At least \(m-3\) noncancellable placements are available at the same two-tetrahedron increase for every \(m\).

The fixed enlarged anchor has at most six colour- and side-preserving automorphisms. Before the last cut there is a single \(j,k\) hexagon and all other \(j,k\) faces are squares. Afterwards the exceptional faces are either one octagon or two hexagons. The image of a black root chosen on an exceptional face has at most six possibilities. Root propagation fixes the rest. At most 48 assignments of colours and sides give one uncoloured table. Consequently at least \((m-3)/288\) of these placements survive all unmarking.

## Counting over many steps

Fix a sequence of such planar anchor cuts in advance. Their endpoint addresses can be given in the rooted coloured anchors, which grow independently of the fourth matching. Start with any nonempty set of named sphere matchings on the same anchor. Distinct choices, including from different parents, give distinct named final matchings. Deleting the new letters in reverse order recovers each parent and each inserted predecessor, with a singleton distinguished. The exact named count of the constructed family after one step is the sum of the displayed branching numbers over its parents.

After \(s\) two-edge cuts, choose each lift uniformly over the displayed options conditional on its parent, starting from a fixed sphere. If \(D_t\) is its random matching before cut \(t+1\), the number of pairwise nonisomorphic uncoloured, unoriented spheres at exactly \(2(q+s)\) tetrahedra is at least
\[
 \frac{1}{48(q+s)}
 \exp\!\left(\sum_{t=0}^{s-1}\mathbb E\log d_t(D_t)\right).
\]
This follows from the entropy chain rule and unique reversal. To recover a named state from one uncoloured output choose a colouring, bipartition and anchor root. There are at most \(24\cdot 2(q+s)\) such choices since a frame propagates across paired facets and an automorphism of a connected labelled anchor fixing a root fixes it pointwise. Arbitrary a priori names for sites are equivalent to naming them by a traversal from the root in that one fixed anchor.

A concrete superexponential target is a family with \(q=O(s)\) and a diverging average of these expected log branching numbers. A linear number of stages with a return offering an unbounded number of legal choices at positive probability suffices if their logarithmic contribution per stage diverges. A long return at the seed only estimates the first summand. The second move above allows one long return to grow while another splits. Sustaining profitable choices in the indicated **different three-colour components** is a remaining geometric and group-action condition.

There is an exact form in the symmetric group algebra that also counts rare successful histories. Number the new letters consecutively. At step \(m\) use the insertion element
\[
               1+J_m=1+\sum_{b<m}(b\,m)\quad\text{in }\mathbb Z[S_m].
\]
Starting at a fixed \(D_0\), the unrestricted ordered product for \(q<m\le q+s\) has coefficient one on each permutation that deletes to \(D_0\). Indeed deleting its last letter uniquely determines the preceding permutation and the final transposition or singleton. Normalize each factor by \(m\) for the uniform measure on this fibre. With \(p_s\) the probability that the orbit test accepts at **every** step, the exact number of named spherical endpoints produced by the accepted histories is
\[
                         \frac{(q+s)!}{q!}\,p_s .
\]
This can be evaluated by the same multiplication with the displayed old-action membership tests applied at each factor. In particular, for \(q\asymp s\), even \(p_s\ge s^{-(1-\varepsilon)s}\) along a sequence, for fixed \(\varepsilon>0\), would retain \(\exp(\varepsilon s\log s-O(s))\) distinct uncoloured spheres. A thinner sufficient estimate is \(\log p_s\ge-s\log s+s\,u(s)\) with any \(u(s)\to\infty\). It allows the successful histories to have vanishingly small measure in the full symmetric-group fibre.

The [independent Regina check](verify_planar_anchor_schreier_lifts.py) tested all 120 named sphere parents on three sites with the first anchor matching fixed to the identity. Across all allowed anchor cuts and fourth-edge placements it recognized 3,096 of 4,320 one-edge lifts and 6,534 of 9,360 two-edge lifts as spheres, agreeing with both formulas on every placement. It also checked the complementary-component and single-shared-edge assertions for all 1,548 placements in the two set differences.
