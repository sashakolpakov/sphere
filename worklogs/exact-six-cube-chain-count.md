# Exact counting for chains of six-cube sphere blocks

Join $r\geq1$ copies of the six-cube block along embedded cubes, using the
output of each copy and the input of the next. Number the axes $0,1,2$ at
each port. A word $(g_1,\ldots,g_n)$ in $S_3$, with $n=r-1$, records the
permutations taking the old output axes to the new input axes. Triangulate
each remaining cube by its six maximal chains. The construction gives
$4r+2$ cubes, $24r+12$ tetrahedra and connected normalization of genus
$2r-2$. The seed and its sphere certificate are in
[High-genus normalizations in sphere dipoles](high-genus-normalizations-in-sphere-dipoles.md).

**Theorem.** The number of combinatorial isomorphism classes of unmarked
tetrahedral triangulations in this family is

$$
\frac{6^n+2^n+2\cdot6^{\lfloor n/2\rfloor}
   \begin{cases}1&n\text{ even},\\4&n\text{ odd}\end{cases}}4 .
$$

### An ordered port recovers the word

Each extreme vertex link of the seed is a triangular bipyramid. The
maximal four-cliques in its graph are the two tetrahedra in the filling
by a stacked ball, with their common equator as separator. Its ports lie
in opposite tetrahedra. A splice is a triangular connected sum at each
pole. Its two graphs meet in the three port vertices and have no edge
between the remaining parts. Every four-clique is therefore inherited
from a summand. The port triangle belongs to just one four-clique at either
end. Induction gives a path of $2r$ four-cliques, with the odd-numbered
separators given by the original block equators. Each link is simplicial.

The triangulation has eight vertices of ranks $0,1,2,3$, with class sizes
$(1,3,3,1)$. Exactly the two outside ports are embedded cubes. In the
seed these are cubes 0 and 1, as seen by taking the actual vertex classes
of the eight corners in each cube. At a splice the port contains all eight
vertices on each side. Identifying its boundary therefore identifies the
two vertex sets bijectively. Equality of any two corners of a surviving
cube is unchanged.

Fix the ranks and choose the starting embedded cube. Its port triangle
orients both extreme clique paths. Four-color the vertices of each path
of four-cliques, using all four colors on each clique. The coloring
propagates uniquely because successive cliques share three vertices.
On the starting port assign colors $0,1,2$ to germs in the three axis
directions and assign color $3$ to the remaining vertex in the initial
clique. The axis names themselves can be recovered before coloring. The
vertex of the input triangle outside the first equator is the axis-0 germ
at the lower pole and the axis-1 germ at the upper pole. Parallel edges
identify the axis directions between the two corners of the same cube.
This specifies two distinct axes and hence the third.

Here are the seed charts. The first two columns of data give the color
missing from the equator, and the last column lists the outgoing germ
colors in axis order. The columns use incoming germ colors $(0,1,2)$ at
each pole. Direct germ identifications in the six-cube table give the
entries.

| Port traversal | Lower missing color | Upper missing color | Outgoing colors at either pole |
|---|---:|---:|---|
| $0\to1$ | 0 | 1 | $(0,2,1)$ |
| $1\to0$ | 0 | 2 | $(0,2,1)$ |

Suppose the current output charts are known. The color missing from the
next lower equator identifies the unique old output axis $g_i^{-1}(0)$
carrying that color. The upper equator likewise determines
$g_i^{-1}(1)$. This recovers $g_i$. Transport the two charts through this
permutation and use the outgoing column of the table to continue. Thus a
fixed admissible ranking and starting port recover at most one word.

### The admissible rankings

The four vertex color classes of a connected balanced triangulation are
unique up to permutation. The colors on one tetrahedron determine those
on every tetrahedron reached across a face. Since the extreme classes
have size one, any admissible rank change preserves their unordered pair.
Moreover, the cubes themselves are fixed under every such change. Their
six tetrahedra are precisely the incident tetrahedra of their common
rank-$0$ to rank-$3$ edge. These edge cells are determined even when
several have the same two endpoints.

With the extremes fixed in order, interchanging ranks 1 and 2 would
change how the lower square faces are paired inside each cube. Write
$e_i$ for the old rank-1 cube corner on axis $i$. The proposed lower
square with diagonal $[0,e_i]$ consists of the two boundary triangles
$[0,e_i,e_i+e_j]$ and $[0,e_i,e_i+e_k]$ for the two other axes $j,k$.
These lie in distinct original lower faces. Across those faces lie
distinct cubes, because the triangle of the current cube in the actual
lower link has three distinct neighboring triangles in a simplicial
sphere. A square gluing to one neighboring cube is impossible.

Full reversal of all ranks is always admissible, by complementing all
three cube bits. Applying the preceding argument with this reversed
ranking rules out the remaining candidate which exchanges just the
extremes. Thus the only admissible rankings are the original one and its
full reversal. Together with the two embedded starting ports, they leave
at most four interpretations of an unmarked triangulation.

### The four interpretations and their orbits

Put $a=(0\,1)$, $b=(0\,2)$ and $s=(1\,2)$ in cycle notation. The
following seed maps respect all square gluings. Tuples in the cube column
give images in cube order $0,\ldots,5$. The rank reversal also complements
all three bits.

| Map | Rank action | Cube images | Axis maps by cube |
|---|---|---|---|
| $H$ | Full reversal | $(0,1,4,5,2,3)$ | $(a,b,b,a,b,a)$ |
| $S$ | Preserve | $(1,0,3,2,5,4)$ | $(s,s,s,s,s,s)$ |

Applying $H$ to every copy fixes the starting port and sends each letter
$g$ to $agb$. Applying $S$ to the copies in reverse order exchanges the
starting port, preserves ranks, reverses the word, and changes each letter
to $sg^{-1}s$. These operations commute because $sas=b$. They realize
all four choices of ranks and starting port. The decoder therefore
identifies unmarked isomorphism classes with their four-element group
orbits, including orbits with stabilizers.

In Burnside's formula the identity fixes $6^n$ words. The rank reversal
fixes $2^n$, since $gbg^{-1}=a$ has two solutions. Either operation
reversing the word fixes $6^{\lfloor n/2\rfloor}$ choices of paired
letters. For odd length the middle letter satisfies $g=ug^{-1}u$ for
$u=s$ or $u=as$, respectively. This gives four choices because $gu^{-1}$
is the identity or a transposition. This yields the stated count.

The independent unmarked Regina isomorphism signatures give 4 classes
at $r=2$, 13 at $r=3$, and 68 at $r=4$. At $r=4$ the checker verifies
agreement of the entire orbit partition with Regina over all 216 words.
It also decodes all words from both ends using the two pole links.
[Verification script](verify_embedded_dipole_cube.py)
