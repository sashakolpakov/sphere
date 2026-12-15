# Reading both boundary fillings from one tetrahedron

In the [guarded handlebody construction](a-second-row-on-the-guarded-handlebody-boundary.md) both ends of a triangulated surface times an interval are folded in pairs. The partner order \(\pi\) specifies the first filling and a permutation \(K\) on the addressed boundary triangles specifies the second. Let \(T_g\) count **ordered pairs** \((\pi,K)\) in the prescribed numbering whose union is a sphere. Then

\[
                         S_{144g+24}\ \ge\ T_g/288 .
\]

In particular, a single partner order can carry the entire gain through its different successful fillings. For a family with \(T_g\ge\exp(g f(g))\) along an unbounded sequence and \(f(g)\to\infty\), the inequality gives unbounded logarithmic growth per tetrahedron. The construction only needs to count distinct final permutations \(K\), allowing multiple sequences of switches to give the same one.

## Unique propagation

Use the six corner names \((i,h)\), where \(i=0,1,2\) gives the ordered surface vertex colour and \(h=0,1\) is the interval height. The staircase in one triangular prism has these three sets of corner names, in which subscripts denote height:

\[
 \{0_0,1_0,2_0,2_1\},\qquad
 \{0_0,1_0,1_1,2_1\},\qquad
 \{0_0,0_1,1_1,2_1\}.
\]

Fix any representative of the unmarked connected triangulation and any one tetrahedron in it. Its corner names have at most \(3\cdot4!=72\) choices. The corner names on a paired face transport through the actual face map. The three sets displayed above determine the fourth name in the neighbouring tetrahedron uniquely. In detail, each exterior triangle of the model prism belongs to precisely one of its three cells. The matching across it enters that same type of cell in the neighbouring prism, whether the face is lateral, top or bottom. Each internal triangle belongs to two of the cells. Across it one enters the other cell in the same prism. Internal triangles are recognized from their names alone: they have all three spatial colours and both heights. Lateral triangles have two spatial colours and the horizontal ones have constant height. Hence all remaining labels are forced by walking through the connected dual graph. The assertion concerns local corner names and still holds with repeated global vertices or self-identifications.

Gluing across just the internal triangles recovers each three-tetrahedron prism. The three side matchings are recovered by their omitted spatial colour. The bottom and top matchings are recovered by height. Naming the black shore at the initial prism takes at most two choices, since every pairing between prisms goes between shores. The bottom matching now identifies the white site set with the black site set. We have recovered the entire two-block bottom table **and** the top row on these very sites, up to their common relabelling.

For the prescribed guarded family the old layer is the support of the black red rotation. The old red and blue rotations give the incidence path with distinguished colours and at most two automorphisms. Once its orientation is chosen, every old dart is named and the black blue rotation names the new darts by their old mates. This is the [path recovery](paired-guards-for-chapuy-triple-gluings.md#one-remaining-generator-per-freely-placed-third-partner) on the bottom. Consequently the top matching is also recovered in the prescribed numbering. There are at most \(72\cdot2\cdot2=288\) possible input pairs on the fixed representative, independently of the number of tetrahedra, handles or successful second rows. No root is stored in the count: each realization can be pulled back onto the already chosen representative and read from its already chosen tetrahedron.

The [decoder check](verify_prism_filling_decoder.py) rebuilds four closed examples of genera one through four from their unmarked Regina isomorphism signatures. From tetrahedron zero of each relabelled triangulation it recovers the original five matchings up to a common isomorphism of the two shores, including the second filling of the interleaved order 1302.
