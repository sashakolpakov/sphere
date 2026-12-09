# Relative collapse does not amplify a precomputed three-dimensional spine

This is a restriction on a proposed **lower-bound construction**, not an upper
bound for all sphere triangulations. It isolates what a new contractible-spine
source must add beyond the existing thickening theorem.

Let $C$ be a fixed connected finite simplicial complex of dimension at most
two, with $L_0$ simplex incidences. Count pairs $(P,C\hookrightarrow P)$, where

* $P$ is a finite simplicial two-complex with at most $L$ incidences;
* $P$ has a compatible orientable three-dimensional thickening chart: each
  vertex link is supplied as a graph in a sphere, and the sheet orders at the
  ends of each edge agree with its product neighbourhood;
* $P$ simplicially collapses onto the indicated copy of $C$.

Finite colours on cells, links or ports are allowed. There are absolute
constants $a,b$, depending only on the palette, for which the number of such
records up to isomorphism is at most

\[
                 \exp(aL)(L+1)^{bL_0}.                 \tag{1}
\]

The constants do **not** depend on maximum degree, on $C$, or on a collapse
schedule. The counted chart is its finite incidence/rotation data, not an
ambient isotopy class of an embedding. Unrecorded tangles or extra mesh choices
are not included in (1).

## The local record

At a vertex $v$, the graph $\operatorname{lk}_P(v)$ has one node for each
incident edge and one arc for each triangle corner. It is planar by the
thickening hypothesis. Complete it to a marked triangulated sphere with
linearly many flags, marking the added material. This also handles disconnected
link graphs and isolated nodes. The sum of these sizes is $O(L)$.

Rooted plane maps, including their finite marks, have exponentially many
records in their total flag count. One elementary encoding uses a plane
spanning tree, the positions of the remaining half-edges on its contour, and
their noncrossing pairing in the complementary disk. A list of the vertex
charts and their sizes therefore costs $\exp(O(L))$, once the vertices are
visited in a specified rooted-forest order.

For each edge direction, mark a starting incident sheet, when there is one.
At the two ends of a true edge choose these starts to correspond. Its sheet
matching is then the order-reversing correspondence in the two oriented
vertex spheres. Equivalently one may store an orientation bit when using
unoriented charts. Choosing the starts costs at most

\[
 \prod_{\text{edge ends }h}\max(1,\deg h)
       \le \exp\!\left(\sum_h\deg h\right)=\exp(O(L)).
\]

Thus, **after two edge ports have been paired**, every triangle-corner
correspondence across that edge is known. A factorial sheet permutation is
not available: it would violate the supplied three-dimensional product chart.

## The forest and the unchanged core

The vertex--edge pairs in a collapse onto $C$ give a forest spanning all
vertices of $P$, with exactly one vertex of $C$ in each component. Direct
each such edge from its deleted vertex toward the vertex that survives its
deletion. The deletion order excludes cycles and every directed path ends in
$C$. An edge not paired with a vertex is either already in $C$, or is paired
with a triangle.

Give the vertices of the fixed $C$ any fixed order. At each forest vertex,
order the children by a deterministic traversal of its recorded planar link
chart. A plane rooted forest, with its link-chart records in traversal order,
has exponential cost. Mark the parent and child ports by subsets of the chart
ports; this again costs $\exp(O(L))$. These data install all forest edges
with their actual end maps, without naming a general permutation of vertices.

Name in the vertex charts the ports and triangle corners belonging to the
fixed, already known $C$. There are $O(L_0)$ such incidences, so an upper
bound for this part is $(L+1)^{O(L_0)}$. This deliberately generous bound
also specifies the copies of the core vertices and every required local
identification. All edges of $C$ are now installed. No enumeration of the
core's possible presentations is needed: $C$ is fixed in this statement.

## Deterministic recovery of every remaining edge

Suppose a triangle corner in the chart at $v$ joins the already installed
edge ports $vu$ and $vw$. Its corner has a known continuation across $vu$,
so the chart at $u$ identifies the precise still-unpaired port for $uw$.
Continuation across $vw$ likewise identifies the precise port for $wu$.
Pair them, using their recorded sheet starts. In valid input these are the two
ends of the same true edge. Reject inconsistent records.

Scan available implications in a fixed order and repeat. Every implication
installs a true edge of any completion of the record; extra implications
cannot obstruct later ones. Reversing the triangle--edge collapse pairs gives
an order in which the other two sides of each restored triangle are already
present. The initial forest and $C$ can only supply additional known edges.
Consequently the scan installs the entire one-skeleton.

The link arcs then give all the actual triangles. Since $P$ is simplicial,
three vertices determine at most one triangle, so there is no remaining
triangle pairing. Thus the record has at most one decoded pair $(P,C)$.
Multiplying the preceding costs proves (1). The proof does not record or
count collapse histories.

The same argument gives the useful variable-core formulation. If the graph
can be generated from a spanning tree and $r$ extra edges by adding third
sides of actual triangles, the count is at most

\[
                         \exp(O(L))(L+1)^{2r}.
\]

This is the two-dimensional planar-chart version of the propagation method in
[the cylinder count](../collapsible-spine-cylinder-count.md) and
[the native seed count](../sphere-seeds.md). It removes the degree dependence
from the abstract collapsible-carrier code, because compatible planar charts
replace arbitrary port words. It does not assert that a contractible complex
has a small generating set of this kind.

## Consequence for an amortized word or subgroup library

Fix an alphabet size $g$, and prepare a possibly very large contractible
spine $C_g$ of size $B(g)$, together with its three-dimensional charts.
Suppose a family of enriched spines $P_w\searrow C_g$ intrinsically records
at least $\exp(c m\log g)$ different length-$m$ word types, or the same
number of subgroup-conjugacy types. If their incidences are bounded by $L$,
(1) implies

\[
 c m\log g\ \le\ aL+bB(g)\log(L+1).                 \tag{2}
\]

For fixed $g$, let $m\to\infty$. If $L\le A(g)m+B'(g)$, (2) forces

\[
                         A(g)\ge(c/a)\log g.
\]

Thus even a noncollapsible precomputed library, arbitrary valence, and
unbounded reuse do not give a sublogarithmic cost per letter when **all the
new material collapses back onto that fixed library**. The inverse is the
essential hypothesis: different word names assigned to the same marked
spine do not count.

For $C$ a point, (1) says that charted collapsible two-spines themselves have
only exponential multiplicity in their incidence size. This statement does
not need a claim that a particular triangulation of their neighbourhoods is
collapsible or constructible.

If $C_g$ is contractible, every $P_w\searrow C_g$ is contractible. Its
compatible orientable three-dimensional thickening is a ball: it retracts
onto $P_w$, has Euler characteristic one and trivial fundamental group,
and its boundary is one sphere. The existing
[regular-neighbourhood construction](../embedded-room-complexes.md) makes
this ball and its capped sphere with $O(L)$ tetrahedra and recovers the
marked spine. Formula (2) is therefore a limitation on using this particular
family as an entropy source, not a failure to certify spherehood.

## What remains available to a new construction

The standard triangular definition $x_i=w_i$ with $x_i$ new is an
elementary expansion when its attaching cell is genuinely geometrically
realized with a free $x_i$-edge. If its word program and later deletions
amount to an actual relative collapse onto a fixed core, (2) applies. Algebraic
Tietze elimination alone does not establish such a collapse or supply planar
charts, so it is neither ruled out nor converted to geometry by this lemma.

A new positive spine construction must therefore make its word-dependent
noncollapsible core grow with the word, or retain information in some
additional priced geometric structure. The natural concrete target is a
family of contractible, compatibly thickened complexes with linearly many
unresolved edge registrations, whose independent choices survive in the
intrinsic spine. Spherehood then follows from the existing linear thickening
theorem. No such factorial family, or superexponential sphere lower bound,
is established here.

## Independent words review

The encoding passes under the stated simplicial and discrete-chart
hypotheses. The decisive recovery rule uses TWO installed triangle sides,
not one: their known fan maps determine the two endpoint germs of the
third side. Installing the entire vertex-edge collapse forest in advance
only adds available sides, so a reversed collapse certifies eventual
completion without being part of the code. The deterministic planar-link
traversal supplies the order of forest children; no cyclic order of
arbitrary points in a sphere is assumed. Product-compatible fan starts
cost exponentially in total incidence and remove an arbitrary edge-page
permutation. This review does not extend the bound to unrecorded ambient
tangles or to noncollapsible word-dependent cores.
