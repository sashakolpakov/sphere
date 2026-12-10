# Circular-interval links in tree-product sphere thickenings

Let \(v_1,\ldots,v_q\), \(q\ge1\), have a common cyclic order. Prescribe
an arbitrary ordered list of \(p\) subsets, each empty, full, or one
cyclic interval of this order. Write \(E\) for the sum of their sizes.
There is an actual sphere chart for their bipartite incidence graph at
cost \(O(p+q+E)\). Each row foot has the induced cyclic column order,
and each column foot has the prescribed row order restricted to its
neighbours. The row order specifies the construction and the local
foot lists. A separate material clock containing all rows is not
required here.

This extends the [permanent-bank Ferrers chart](ordered-ferrers-link-charts-by-prefix-writes.md).
It also replaces the degree-product charge in the
[tree-product thickening](uniform-sphere-thickenings-with-one-trivalent-tree-factor.md)
whenever the local links satisfy the compatible interval condition below.

## A path that selects every predecessor edge

Start with the same native join \(C_4*C_{q+2}\), with helper cycle
\(U,A,V,B\) and source cycle
\[
                 v_0,v_1,\ldots,v_q,v_{q+1}.
\]
Here \(v_0\) is a sentinel and \(v_{q+1}\) is a dummy. The join has
\(4(q+2)\) tetrahedra, including when \(q=1\).

For a proper nonempty interval beginning at \(a\), write its designated
columns in cyclic order as \(a,\ldots,b\). Start the physical path at
\(v_{a-1}\) and advance in the full source cycle until reaching \(v_b\).
If \(b<a\), the path goes through
\[
                    v_q,v_{q+1},v_0,v_1.
\]
For a full row use \(v_0,v_1,\ldots,v_q\), independent of its proposed
starting position. For an empty row use \(v_{q+1},v_0\).
Every path is simple. In particular a wrapped proper row of size \(q-1\)
uses all \(q+2\) source vertices once and still has distinct endpoints.

Apply the native tree write at \(U\), selecting every path face on its
original \(A\)-side bank. Its fresh vertex \(W_i\) is the row vertex.
Designate \(W_i v_j\) as a graph arc exactly for the requested columns.
There can be one additional real neighbour, the starting predecessor
\(v_{a-1}\). This edge is an undesignated mesh edge. Sentinel and dummy
edges are also undesignated.

The physical edge
\[
                         e_j=v_{j-1}v_j
\]
is selected exactly when column \(j\) is designated. Starting one
position before the interval is essential to this statement. It holds
also at \(j=1\) and \(j=q\). Wrapped rows use the two additional helper
edges \(v_qv_{q+1}\) and \(v_{q+1}v_0\). Empty rows select only the latter.

Let \(w\) count proper wrapped rows and \(z\) count empty rows. The total
number of selected path edges is \(E+2w+z\), so the exact raw size is
\[
                         4(q+2)+2(E+2w+z).                 \tag{1}
\]
This is before the bounded port preparation. Full rows are excluded
from \(w\), even if supplied with a starting position other than one.

Every selected face omits \(A,V\), and every old receipt. Consequently
the old \(A\) and \(V\) links and all completed row links stay literal.
The original \(A\)-cone supplies the same coherent physical source
cycle after every write. Each designated \(W_i v_j\) is one actual edge,
of degree at most four, and its entire star is unchanged by later rows.

## Both local foot orders

At column \(v_j\), orient the unsplit \(e_j\) link from the old sector
\(A\) towards its unchanged consecutive sector \(V\). Its receipt
subsequence consists exactly of the rows designating \(j\), in their
writing order. Their actual triangles \(W_i v_{j-1}v_j\) give a spoke
tree in \(\operatorname{lk}(v_j)\). Its small disk neighbourhood gives
the column foot circle. No merge of two independently ordered stacks
is involved, including for rows starting or ending at \(j\).

At a receipt \(W_i\), the actual triangles over its source path give a
simple link path through the visited source directions. A parallel
return and leaf indents produce the row foot. Delete the undesignated
predecessor and helpers from its port list. The result is the designated
cyclic interval in the common cyclic order. A wrapped row simply opens
that cyclic list at a different gap. An empty row has an empty foot.

Prepare disjoint vertex balls and the designated edge tubes as in the
Ferrers proof. The total size of all row links is \(O(E+p)\), all column
spoke charts cost \(O(E+p+q)\), and the designated tubes have bounded
native degree. Thus the surrounding sphere, the actual graph arcs,
and both families of foot charts cost \(O(E+p+q)\).

If a cylinder requires a suspension chart, cut its foot sphere along
the constructed circle into two disks. A relative disk-prism collar,
triangulated by coning its boundary, changes each disk to a fan with
the same ordered marked boundary. The cost is linear in the old foot
mesh and its marked sites. The equatorial collar carries the terminal
connections in order. Summing these costs over all feet stays linear.
This operation preserves the supplied cyclic order of the sites.

The unchanged \(V\) link retains the common column cycle if that clock
is desired. The arbitrary interval list need not have a shared real
column, so this extension makes no claim that one old transverse edge
is a clock containing every row.

## Compatible local intervals give a linear tree-product thickening

Use the actual square complex
\[
 X=\bigcup_{t\in V(T)}\{t\}\times B_t
       \ \cup\!\bigcup_{e=tt'\in E(T)} e\times H_e
       \ \subset T\times B ,
\]
where the nonempty fibres \(B_t\) are subtrees of \(B\), and each
nonempty \(H_e\) is a subtree of \(B_t\cap B_{t'}\). Let \(N\) be its
number of cell flags. Fix a cyclic order of directions at each vertex
of \(T\) and of \(B\).

At a carrier vertex \((t,b)\), the corner link is bipartite between its
actual \(T\)- and \(B\)-directions. Assume that all neighbourhoods in
one of these parts are cyclic intervals in the induced order of the
other part. The choice of which part supplies the rows may vary from
one carrier vertex to another. Use the interval chart above, writing
the rows in the induced cyclic order of their factor, opened at any
chosen gap. If a part is empty, a linear-size sphere with isolated
direction spots supplies the chart directly.

If the two local part sizes are \(p_v,q_v\) and the actual number of
corners is \(c_v\), the vertex chart costs
\[
                              O(1+p_v+q_v+c_v).
\]
At every direction foot, the corner strands occur in the induced
cyclic order of the opposite factor. This remains true when the local
row and column roles have been exchanged.

Along a horizontal carrier edge \(\{t\}\times[b,b']\), the strands are
exactly the \(T\)-directions whose subtrees \(H_e\) contain \([b,b']\).
Both endpoint lists are restrictions of the one cyclic order at \(t\).
Along a vertical carrier edge, both endpoint lists similarly restrict
the order at \(b\). Choose the same present direction as the opening
gap at both ends and reflect a foot parametrization when necessary.
The resulting cylinder transports are order-preserving and cost linear
size. Zero- and one-strand cylinders use fixed templates.

Normalize the foot meshes once using the preceding collars. Their
total size is bounded by the total vertex-chart size. Since
\(\sum_v c_v=4f_2(X)\) and the sums of direction incidences are linear
in \(N\), all vertex charts, cylinders and square-handle charts cost
\(O(N)\). There is no additional \(p_vq_v\) charge.

The same leaf-fibre collapse as in the tree-product theorem cancels the
four-dimensional handle construction to a ball. Each free edge has
one remaining square strand crossing its belt once. Its boundary is
therefore \(S^3\). Fixed roles on the connected vertex, edge and square
pieces recover \(X\), with at most exponential ambiguity on forgetting
the roles. A global chronological row clock at a local chart is
unnecessary for either these cylinder identifications or this inverse.
The result supplies a sphere construction for this interval-compatible
class. It asserts no superexponential count of such carriers.

## Checks

The [native verifier](verify_circular_interval_link_charts.py) imports
the maintained occurrence model, the Ferrers foot-order helpers and the
independent Regina slit. Its default run checks every cyclic interval
type through \(q=6\), interleaved multirow histories, and all two-row
histories at \(q=2\). It verifies both actual foot orders, immutable old
and receipt links, physical edge multiplicities and degrees, formula
(1), validity and sphere recognition.

The completed default run passed **103 cases and 211 native slit
comparisons**, with all 103 final tables recognized as spheres. The
largest table had 288 tetrahedra. These are finite native construction
tests. The all-size proof is the permanent-bank and predecessor-edge
argument above.

With Regina on the import path, replay from the repository root:

    python3 -B worklogs/verify_circular_interval_link_charts.py

The local run used the existing Regina runtime:

    PYTHONPATH=/tmp/tetra-regina-runtime:worklogs /opt/homebrew/bin/python3.14 -B worklogs/verify_circular_interval_link_charts.py

Words independently checked the predecessor-edge correction and the
global cylinder rule. In particular no ordering of start and end
receipts is inferred from two different edge-link stacks.
