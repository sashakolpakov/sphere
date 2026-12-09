# Sphere thickenings of a product of two stars

Let T_r and T_s be stars with r and s leaves. Use 0 for each centre. Take their full square product with r even. In each row y≠0 choose a perfect matching M_y of the r column leaves. For each matched pair {i,i′} add a private edge between (i,y) and (i′,y) and a triangle via (0,y). This complex has O(rs) flags. Collapse each triangle across its private edge, then each square across its edge (i,0)(i,y). What remains is a tree consisting of the spokes at the origin and all edges (0,y)(i,y).

The squares recover the entire star product, and one fixed role distinguishes the row factor. For r,s≥3 its origin and the two sets of neighbours identify the two common alphabets. Each pair of leaves determines a unique square and hence its opposite ordinary site. The row triangles then recover the matching array up to a global column permutation and a row permutation. Starting with all labelled arrays gives at least ((r−1)!!)ˢ/(r!s!) isomorphism types. Taking even s=r gives logarithmic count Ω(r² log r). Starting with a family of different row multisets costs at most r! in the inverse.

## A single chart for all rows

The origin link graph is K_(s,r). Its edge at a row and a column represents the corner of their square. At the foot towards (0,y) put the r corner germs in an order in which M_y consists of consecutive pairs. At (0,y) the link is a star from the inward direction to all r column germs, with the matching added among the latter. Draw the star on one side of their rim and the matching on the other. The link at (i,0) is just a star, allowing any order at its inward foot. At each (i,y) the two corners form a path of length two. All ordinary charts therefore have linear total size O(rs). The outward edges of the row centres have two strands, the outward edges of the column centres have one, and the private edges have one. The spokes at the origin can use monotone product cylinders with the assigned rotations at their two ends.

To construct the origin chart, use any disk tangle from a list of all sr incidences in prescribed row packets to the same incidences in column packets. Each list has one diameter carrying all its terminal sites. A linear end collar gives each consecutive packet a small separate rectangular subdisk with its terminals on a diameter. Attach a 3-ball at each such subdisk. Cone its meshed boundary from an interior point. Its radial edges to the terminals form the packet's star. The point link is the triangulated boundary of this ball; complete the terminal diameter to a circle along the rest of that boundary at linear cost. Thus the direction point comes with an explicit rim giving the prescribed order. The collection of end balls and the disk product is a ball because every added ball is attached on one boundary disk. Cone its outer boundary on the other side to get a 3-sphere. The stars joined by the tangle strands form a subdivision of K_(s,r). Its mesh has size O(rs+T) when the tangle costs T including the end meshes.

Thicken the vertices, edges and polygons with four-dimensional handles. Each triangle crosses its private edge handle once, and no other polygon uses that handle. After those cancellations each square crosses its free edge handle (i,0)(i,y) once with no competitor. These are geometric belt-sphere intersections in monotone product cylinders. All the complicated tangles lie inside the origin vertex chart. Cancellation leaves the 4-ball on a tree. The boundary handle pieces have connected interiors and their adjacencies recover the cell incidences once handle dimensions and the row role are marked. Taking a fixed subdivision for tubes, then encoding the fixed palette by bounded-size facet subdivisions, gives uncoloured unoriented sphere triangulations of size O(rs+T) with the stated inverse. [Handle charts and reconstruction](variable-degree-theta-telescope.md#the-actual-three-dimensional-port-charts) · [Fixed-palette subdivision, Theorem 33](https://arxiv.org/pdf/2509.06275#page=23)

## Row matchings from group multiplication

Use r=2d columns in two banks, and encode a permutation γ of d sites by pairing L_x with R_γ(x). Let (α_i) and (β_j) be two ordered lists of permutations. Use one row for each occupied cell (i,j) of a nonempty set E and give it the matching γ_ij=α_i∘β_j. Write p_d for the geometric disk-tangle cost on d ordered sites. Let t(E) be the minimum tangle cost from the occupied cells in lexicographic (i,j) order to those same cells in lexicographic (j,i) order. Both global factor orders are free when pricing t(E). The resulting sphere has at most an absolute constant times

$$
d|E|+t(E)+\sum_{i:\deg_E i>0}p_d(\alpha_i)
             +\sum_{j:\deg_E j>0}p_d(\beta_j)
$$

tetrahedra. For the proof start with d-site packets in (i,j) order. Cable the completed t(E) tangle with width d, putting the rows of equal j together. For a group of b such rows, transpose its b-by-d grid. The b copies of each site are now consecutive. Apply a single tangle for β_j with cable width b, preserving the individual row identities in each packet. Transpose back. The whole group costs O(bd+p_d(β_j)). Return the row packets to (i,j) order with the reflected coarse cable. All groups of equal i are now consecutive, so apply the same construction to α_i in each group. The composed tangle sends (i,j,x) to (i,j,α_i(β_j(x))). Both global coarse cables cost O(t(E)+d|E|) by the additive cabling construction. [Cabling a completed port and linear grid transpose](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order)

At the row foot use the order L_1,R_γ(1),…,L_d,R_γ(d), which makes the required pairs consecutive. Use linear stable partitions to separate the two banks, keeping row order within each. The left bank is vertical. In the right bank input position x carries label R_γ(x); the joint tangle carries this incidence to output position γ(x), giving increasing right-column order in each row. Stable partitions recombine the banks in fixed row order and one fixed rectangular transpose gives the column packets. These operations cost O(d|E|) in total. Every stage takes place in the one origin chart.

If all candidate products α_iβ_j are distinct, different supports E give different multisets on the named columns. The inverse permits at most (2d)! such multisets per uncoloured sphere, uniformly in the number of occupied cells.

## Routing the complete symmetric group

For a full rectangle, t(E)=O(|E|) by the grid transpose. Take H=S_⌊d/2⌋ on the initial letters and one representative β_j per right coset Hβ_j in S_d. Use the elements of H as the α_i. The products list every permutation exactly once. A generic individual factor can be routed in O(d log(d+1)). Both dimensions |H| and [S_d:H] exceed log(d+1) for sufficiently large d. The total cost for one occurrence of every permutation of d sites is thus O(d·d!) tetrahedra. The linear average cost per terminal holds for this full catalogue. It gives one row multiset. A superexponential counting gain requires a sufficiently numerous family of varying multisets with comparably shared routing.

There is also a square-array criterion. Let Q_r(C) count labelled arrays of r row matchings on r columns whose origin admits a chart of size at most Cr² with the required feet. Write S_n for the number of uncoloured unoriented sphere triangulations of size n. Then

$$
\limsup_n \frac{\log S_n}{n}=\infty
\quad\Longleftrightarrow\quad
\exists C:\quad \limsup_{r\,\mathrm{even}}\frac{\log Q_r(C)}{r^2}=\infty .
$$

Sufficiency follows from the sphere construction because log((r!)²)=o(r²). For necessity the Euler circuit extraction and the matching grouping criterion give A_r different numbered perfect matchings of r sites with a common linear bound C₀r on their grouping cost and unbounded (log A_r)/r along a sequence. Choose each of the r rows freely from these matchings. A reflected grouping tangle in each row disk carries its consecutive-pair order to canonical column order. One rectangular transpose supplies the whole origin chart. This gives Q_r(C)≥A_r^r at an absolute C. [Matching grouping and Euler extraction](matching-conjugator-cost.md#a-uniform-coupling-and-an-exact-counting-criterion)

A pair of jointly routed factor libraries can also be charged once each on arbitrary sparse supports, including supports that expand uniformly. [Variable-width catalogue theorem](product-star-sparse-catalogues.md)
