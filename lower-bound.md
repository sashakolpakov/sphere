# A covering construction for uncoloured manifold triangulations

Let $U_N$ count connected generalized closed 3-manifold triangulations up to combinatorial isomorphism at exactly $N$ tetrahedra. The following construction lies in its orientable subclass. It gives
$$
 \liminf_{N\to\infty}\frac{\log U_N}{N\log N}\ge\frac4{15}.
$$
Different triangulations counted by this bound can have homeomorphic underlying manifolds.

## A family of fixed bases

Fix $g\ge3$. The connected sum of $g$ copies of $L(5,2)$ has fundamental group $C_5^{*g}$. The lens space has a one-tetrahedron, one-vertex triangulation. Barchechat's Construction 4.6 gives this connected sum a one-vertex triangulation with exactly $3g$ tetrahedra. Map each factor isomorphically to $C_5$. The kernel acts freely on the Bass–Serre tree, since it misses all conjugates of the factors. Its index is five and its free rank is $r=1-5(1-4g/5)=4g-4$. Take the corresponding ordinary cover $B_g$ of that connected sum, with its lifted triangulation on $15g$ tetrahedra. [Barchechat, Construction 4.6](https://arxiv.org/pdf/math/0404309#page=15) · [One-tetrahedron lens spaces, §3.2](https://ora.ox.ac.uk/objects/uuid%3Ad746a72a-e1b9-4b8c-8726-020d3f457f7f/files/dh989r4114#page=46)

## Many triangulations above each base

Index the sheets by $1,\ldots,d$. Of the $r$ free generators of $\pi_1(B_g)$, map the first to any $d$-cycle and the others independently to arbitrary permutations. This gives $(d-1)!(d!)^{r-1}$ transitive representations. Conjugation of sheet labels costs at most $d!$, leaving at least $(d!)^{r-1}/d$ inequivalent connected covers over the base. These cover the manifold itself, so every lifted triangulation has spherical links.

On a fixed source triangulation distinguish one complete flag. A combinatorial covering map to fixed $B_g$ is determined by the image of that flag. The flag determines the vertex map on the first tetrahedron and the pairings propagate it across every face. Thus forgetting the covering map and orientation costs at most $24(15g)$. Consequently
$$
 U_{15gd}\ge\frac{(d!)^{4g-5}}{360g\,d}.
$$
With $g$ fixed and $d\to\infty$, the lower coefficient is at least $(4g-5)/(15g)$. Letting $g$ grow afterwards gives $4/15$ along a subsequence.

## Every sufficiently large size

For fixed $g$, gaps between consecutive multiples of $15g$ are bounded. A stellar subdivision of a tetrahedron adds three tetrahedra. A two-tetrahedron triangular pillow inserted across an embedded face adds two: glue the three lateral faces of one tetrahedron to the corresponding faces of another to obtain a ball with two triangular boundary faces. Inserting the ball thickens the old face and preserves the PL manifold. One can arrange an embedded patch even when every original vertex is identified. Select a tetrahedron and subdivide its interior four times, each time continuing inside a child that drops one remaining original corner. The final child and all its faces are contained in the original open tetrahedron. This initial cost is twelve tetrahedra.

Given a sufficiently large target $N$, choose $d$ so $15g+12\le N-15gd\le30g+11$. Create the patch, use a stellar subdivision if needed to correct parity, and reach the prescribed size by inserting two-tetrahedron pillows, reusing an embedded boundary face. Each inverse move has polynomially many choices, by naming its local tetrahedra and corner maps. The bounded sequence of moves costs at most $N^{O(g)}$ in the count for fixed $g$. This leaves the limiting coefficient unchanged, proving the liminf assertion.

Chapuy–Perarnau’s coloured construction gives lower coefficient $1/6$ after forgetting the colours. For the same counting convention, the [three-tetrahedron branched-cover construction](branched-lower-bound.md) gives $1/3$ and the [planar vertex-link separator argument](planar-link-growth.md) gives the matching leading upper coefficient.
