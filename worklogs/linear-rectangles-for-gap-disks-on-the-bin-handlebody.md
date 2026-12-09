# A linear rectangle description on the boundary of the bin handlebody

Let G consist of the original bin path and every physical birth chord.
Write E for its edge count. Work in the embedded sparse-run gap
complex before any other contraction. The boundary of a thin regular
neighbourhood V of G is a surface made of punctured vertex spheres
and edge annuli. Removing int(V) from each gap disk leaves a disk
with a simple boundary trace on this surface. Distinct traces are
disjoint. Allow t additional marked points on the punctured vertex
spheres away from the traces, for example marked source directions.

On the vertex sphere at b the trace arcs join two different foot
circles since each polygon boundary is simple at its bins. Treat
marked points as extra punctures. Pairwise disjoint arcs connecting
distinct boundary circles fall into O(d_b+t_b) parallel families,
where parallel means cobounding an unmarked rectangle with freely
moving ends on the foot circles. For the bound, collapse the foot
circles and added puncture boundaries to marked points on a sphere.
Keep one representative per arc class and include isolated marks
as vertices. This gives a loopless planar multigraph without an
empty unmarked bigon. For at least three vertices it has at most
3(d_b+t_b)-6 edges, by extending the disjoint essential arcs to
a triangulation of the punctured sphere. Two punctures permit at
most one class. The strands of each class have a rectangular
neighbourhood, with the annular case opened beside a chosen strand.
The rectangles are disjoint apart from their foot boundaries.
Their complementary regions admit triangulations with O(d_b+t_b)
triangles in total.

On an edge annulus, each incident disk passes once longitudinally.
The arcs at its two ends match in cyclic order, with reversal
according to the foot conventions. Transfer the breaks between
rectangular families at one foot to the other, and take the union
of the two sets of breaks. If both are empty, take one matched
gap. The groups between breaks cross the annulus as product strips.
A framing can be chosen along an actual arc, so a common twist
does not permute the other arcs. Each vertex-rectangle end
supplies at most two breaks. Summing over all annuli gives
O(E+t) strips. Refined ends can meet an unsplit rectangle at
a switch. The order and integer width of the subintervals specify
the continuation of all parallel strands. No subdivision has to
propagate across a second vertex rectangle to count the switches.

This supplies O(E+t) rectangles, strips and switches for the
unweighted boundary description. With a seam wherever the order
is cyclic, their widths and ordered attachments recover the full
disjoint trace curves by order within each strip. The number
and bit cost of strands still require estimates. A triangulation
making every attaching curve material can pay its full perimeter.
The construction gives a small surface description. A small
three-ball carrying the working tree and rank path remains open.
