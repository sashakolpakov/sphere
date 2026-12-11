# Native sphere cores with several persistent vertices

The unrestricted count satisfies \(\lim S_N^{1/N}>9.33367634\). The final certificate uses edge-degree moments at all sizes and identifiable cores with several vertices.

Take a generalized sphere triangulation with at least two true vertices, each of corner degree at least six. Require every triangular face with three distinct vertices to be unique on its three physical edges. These are cores in the [native substitution identity](closed-sphere-cores-and-unrestricted-triangular-insertions.md). Allow the [stellar and pillow operations](recursive-stellar-cores-and-the-sphere-growth-rate.md) in this order: subdivide tetrahedra for at most eight stellar generations, then decorate faces with one or two distinct vertices by the corresponding pillow trees. Finally open each three-distinct-vertex face independently to any bank-framed sphere slit.

Every old vertex retains at least its initial degree until the base is restored. Strip the degree-two pillow centres, recording their three side decorations and their order on each restored face. On a face with exactly two true vertices the singleton vertex determines the two distinct rim spokes of every inner embedded face. On a monochromatic face the pillow has three distinct spokes to the same old vertex. These local observations depend only on the formal corners of the face. Then strip stellar leaves of degree four. An unstripped stellar descendant in an immediate child raises its parent's degree, and a genuine leaf restores the parameter tetrahedron with its four old boundary face maps. The vertices that survive are exactly the original ones. Thus the decorated stock is disjoint from the stock grown from a one-vertex base, and the recovered multi-vertex base is unique. The two previously counted isolated simplicial cores have vertex degrees two and four, respectively. New native faces have unique rims because the distinct radial edges to the fresh vertex specify their old parameter corners. Old faces keep their outside vertex and edge data through stellar moves and singular-face pillow insertions.

For a profile write \(f_i\) for its number of physical faces with \(i\) true vertices. The five tetrahedron patterns \(aaaa,aaab,aabb,aabc,abcd\) have counts \(n_A,n_B,n_V,n_C,n_F\), summing to \(n\). Use \(e=1+u\), where \(u\) counts bank-framed slit spheres. The face multipliers are \(I,J,e\) for one, two and three distinct vertices. For the previously unused \(aabb\) pattern the stellar multiplier satisfies
\[
 V'=1+z^3J^2 e^4 C^4 .
\]
The two edges between equal parameter labels give repeated-vertex internal faces. The four others give native internal faces, and every child has pattern \(aabc\). The other four stellar multipliers are those already used for the one-vertex stock. All start at one and use values from the preceding generation.

If \(w\) is the number of tetrahedron flags of the base profile up to isomorphism, add the term
\[
 G_{\rm profile}=\frac wn z^n I^{f_1}J^{f_2}e^{f_3}
       A^{n_A}B^{n_B}V^{n_V}C^{n_C}F^{n_F}.
\]
Its contribution to the lower estimate for the native fixed-point operator is \((e/2)\partial_e G_{\rm profile}\). Indeed \(w/n\) weights each unflagged base by \(24/|\operatorname{Aut}|\). After augmentation, marking one of the two banks of a native face and ordering its three corners gives the required \(12r/|\operatorname{Aut}|\) for \(r\) native faces.

The census groups connected closed orientable tables by their numbers of faces and tetrahedra of each type. It tests the true vertex degrees, the distinct physical edge triples and Regina sphere recognition directly. Each surviving table contributes \(24n/|\operatorname{Aut}|\) flags. At sizes three through six the numbers of flagged inputs are 27, 360, 8,745 and 140,697. The 20 profiles contain 149,829 flags in total. The census can be regenerated with the verifier's `--census` option. [Profile table](multivertex_native_sphere_profiles.tsv) · [Verifier](verify_multivertex_native_sphere_rate.py)

Combining these profiles with the [two-native-move one-vertex inventory](verify_unrestricted_child_sphere_rate.py) gives
\[
               \liminf_{n\to\infty} S_n^{1/n}>8.99961765 .
\]
At the reciprocal of the stated base, the four rational evaluation points are \(0.4881613+j(0.0000015)\) for \(j=-2,-1,1,2\). Outward rational evaluation and two exterior secant bounds for the convex native-operator difference give a uniform positive margin exceeding \(5.63\cdot10^{-9}\). The finite-witness argument for the native substitution identity yields strictness, and the flag-forgetting and all-size growth inequalities transfer the radius estimate to unflagged counts. This is an exponential lower bound.


## A two-vertex inventory at sizes eight and nine

Every two-vertex sphere is a native core because it has no face with three distinct true vertices. At size n take all such spheres except those produced from a one-vertex sphere by a single triangular-face pillow insertion or tetrahedral stellar subdivision. The sum of these two excluded flag stocks is at most \(2n a_{n-2}+n a_{n-3}\). In a one-vertex source of size m there are 2m face sites or m tetrahedron sites, respectively, and transfer from source flags to final flags multiplies the marked mass by n/m. This upper bound allows an output to have several readings.

Start with the lower bound for all sphere flags, subtract the upper bound \(24n C_{n,1}\) from the one-vertex unflagged sphere count, and subtract every ambient flag with three or more true vertices. The census through seven gives the two smaller one-vertex stocks in the exclusion exactly. This gives the following lower counts. [Census and symmetry computation](census-and-symmetry-lower-the-sphere-series-radius.md) · [Ambient flag inventory](../schreier-mirrors.tsv)

| Size | All sphere flags, lower | One-vertex flags, upper | All ambient flags with ≥3 vertices | Two-vertex flags after excluding the two moves, lower |
|---:|---:|---:|---:|---:|
| 8 | 591,874,139 | 411,301,824 | 74,979,390 | 74,348,829 |
| 9 | 9,276,454,653 | 6,197,288,400 | 1,337,019,618 | 1,221,438,243 |

Permit only pillow insertions in this additional stock before native faces are opened. These bases are recovered by stripping genuine degree-two pillow leaves. An old looped vertex cannot be a new pillow centre. For an old vertex of degree two without a loop, its two tetrahedra are distinct. If they exhibit the three matched side faces of a pillow, their two outer faces are also distinct: otherwise the connected triangulation would have only two tetrahedra. This would be a legal two-to-zero vertex move, the inverse of a pillow on a one-vertex sphere, which was excluded. Until all pillows incident to an old vertex are gone, its corner degree has strictly increased. If none are incident, its local link and the distinctness of its two original tetrahedra stay intact. Thus no old vertex can be lost in the stripping. [Regina's vertex move conditions](https://regina-normal.github.io/engine-docs/classregina_1_1Triangulation_3_013_01_4.html)

The remaining two-vertex base is distinct from all the sources of size at most seven in the profile library. If a table from that earlier library or the one-vertex library had nonempty stellar history, it would retain a proper stellar leaf after stripping its pillows. For an earlier multi-vertex base, a nonempty stellar history leaves at least three vertices. For a one-vertex base, having two vertices after pillow stripping would require exactly one stellar subdivision, already excluded. The isolated two- and five-tetrahedron cores have more than two vertices.

Write h for the number of mixed physical faces. If all tetrahedra are mixed, there are at least \(3n/2\) such faces. Otherwise the connected dual connects a monochromatic tetrahedron to a mixed one, so some mixed tetrahedron has three corners equal. With y tetrahedra of type aaab and w of type aabb one has \(2h=3y+4w\); positive y is therefore at least two. Thus h≥3 in both cases. The raw face weight of a base is \(I^{2n-h}J^h\). Both I and J dominate \(K=(1-z^2)^{-1}\) coefficientwise as series in z and u: bare unfilled pillows can be stacked at every such face. Consequently the raw weight dominates \(K^{2n-3}J^3\), without making any choice of distinguished faces in an unflagged parent.

For the lower counts \(v_n\) in the last column, add to the native operator the terms
\[
     \sum_{n=8}^9 \frac{v_n}{n}z^n K^{2n-3}J^3\,(3j),
       \qquad j=\frac e2\partial_e\log J .
\]
Coefficientwise domination in u persists after \((1+u)\partial_u/2\). The rational secant test now gives

\[
                 \liminf_{n\to\infty}S_n^{1/n} > 9.09339130 .
\]

The four test points are \(0.4972224+k(0.0000015)\) with \(k=-2,-1,1,2\), and the certified uniform margin exceeds \(2.79\cdot10^{-9}\). The unrestricted all-size transfer also follows directly from the sphere-word inequality: a stock of \(b_m\) flagged spheres gives at least \((6b_m)^k\) words with k letters of size m, using m+4 tetrahedra per letter. One additional letter of bounded size in each residue modulo m+4 reaches all sufficiently large sizes; polynomial flag loss does not change the rate. Letting m run along an unrestricted limsup sequence gives the asserted liminf. [Flagged word construction](two-pillows-for-flagged-sphere-words.md)


With the [improved one-vertex stock from marked edge degrees](counting-native-moves-on-all-one-vertex-spheres.md), the same profiles and the same two-vertex lower inventory give the stronger bound

\[
                \liminf_{n\to\infty} S_n^{1/n} > 9.26718929 .
\]

The evaluation uses eight stellar generations and the stock through size 75. The four points are \(0.50718742+k(0.0000015)\), \(k=-2,-1,1,2\). The rational margin exceeds \(4.96\cdot10^{-9}\).

## Complete seven-tetrahedron profile census

At seven tetrahedra the same degree, edge-triple and sphere tests select 13,416 unlabelled triangulations. Their 20 profiles contribute 2,149,014 flags. Including sizes three through six gives 40 profiles and 2,298,843 flags. Distinct base sizes stay distinguishable when pillow and stellar subdivisions are stripped. Thus the new size-seven stock can be added to the previous certificate in full. [Profile data](multivertex_native_sphere_profiles.tsv)

With all 40 profiles, the degree-moment one-vertex inventory and the two-vertex inventory at sizes eight and nine, the unrestricted count satisfies
\[
                \liminf_{n\to\infty} S_n^{1/n}>9.33367634 .
\]
At \(z=1/9.33367634\) the four test points are \(0.46883388+k(0.0000015)\), \(k=-2,-1,1,2\). The rational secant test gives a uniform margin greater than \(5.41\cdot10^{-9}\). The three earlier certificates use only the profiles through size six and remain reproducible in the same script. [Rational verifier and optional census regeneration](verify_multivertex_native_sphere_rate.py)
