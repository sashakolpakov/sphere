# Sparse sheet insertion preserves expansion

Collision-free insertion into the two permutations of a transitive action
preserves edge expansion by an absolute factor. Applied to the explicit
seeds below, it gives exponentially many expanding actions with full
symmetric image and sphere hosts of linear size. The proven logarithmic
count remains proportional to the tetrahedron budget.

## The operation and the cut estimate

Let \(a,b\) act transitively on \(m\ge2\) old sheets. Its undirected
Schreier graph \(G\) retains one physical edge for every directed
generator arrow. Thus it is a 4-regular multigraph. Loops count twice
in degree and never cross a cut. Write
\[
 h(G)=\min_{\varnothing\ne A\subsetneq V(G)}
       \frac{|\partial_G A|}{\min(|A|,m-|A|)}.
\]

Choose \(s\le m\) distinct old \(a\)-arrows and \(s\) distinct old
\(b\)-arrows. Subdivide each selected arrow once. Match the resulting
\(a\)-midpoints bijectively with the \(b\)-midpoints and identify each
matched pair as one new sheet. The successor maps are permutations
\(a',b'\) on \(d=m+s\) sheets. First returns to the old sheets recover
\(a,b\). The graph \(G'\) is connected and 4-regular. Its new vertices
form an independent set, and every old edge has an edge-disjoint route
of length one or two in \(G'\).

Then
\[
 \boxed{\displaystyle
 h(G')\ge \frac{4h(G)}{8+h(G)}\ge \frac13 h(G).}                 \tag{1}
\]
For a cut \(S\), put \(A=S\cap V(G)\), \(a_0=|A|\),
\(b_0=|S\setminus V(G)|\), and \(\delta=|\partial_{G'}S|\).
Every old edge crossing \(A\) has a crossing on its route, and those
routes have disjoint edges. Hence
\[
 \delta\ge h(G)\min(a_0,m-a_0).                              \tag{2}
\]
All four incidences at a new vertex lead to old vertices. At most
\(4a_0\) of the incidences from the \(b_0\) new vertices in \(S\)
can stay in \(S\). Therefore
\[
 b_0\le a_0+\delta/4,\qquad
 s-b_0\le m-a_0+\delta/4.
\]
It follows that
\[
 \min(|S|,|S^c|)
 \le 2\min(a_0,m-a_0)+\delta/4
 \le (2/h(G)+1/4)\delta.
\]
This proves the first inequality in (1). The second uses \(h(G)\le4\).
The argument includes fixed points and parallel arrows. It requires
each new vertex to subdivide one old arc of each colour, with at most
one insertion per old arc.

## Actual relative sphere hosts

Suppose the old physical multigraph has a material sphere host of size
\(t\). The selected slots and a bijection between the two slot sets
have a sphere host of size
\[
                       O(t+s+t_s),                         \tag{3}
\]
where \(t_s\) is the size of an actual permutation-ball port for that
bijection in the orders described next. Constants are absolute.

This is the collision-free case of the
[general material insertion construction](first-return-sheet-insertions-in-sphere-hosts.md#the-material-graph).
It normalizes whole old tubes once, exposes the two sets of midpoint
stubs through one dual-tree ball, inserts the port, and contracts its
disjoint matching paths inside four-port balls. The old frontier is
charged once for the whole insertion. The two bank orders are induced
by a contour chosen from the base host and unlabelled slot positions
before the matching is selected. Stable binary partition retains those
orders within the banks. All \(s!\) bijections occur, and generic
binary stable sorting gives \(t_s=O(s\log(s+1))\). Successive rounds
require their own connector-tree frontier accounting.

## Explicit expanding seeds and port choices

Suitable seeds follow directly from the registered Margulis ports in
the repository. Take the
[seven-layer two-generator construction](two-generator-expanding-sphere-hosts-with-permutation-readout.md)
with payload permutation equal to the identity on \(n\ge4\) sites.
Its degree is exactly
\[
                            m=7n+2.
\]
On old sites \((j,x)\), \(j\in\mathbb Z/7\), the generator \(a\)
cycles the seven layers. It exchanges two additional tags \(u,v\).
The restrictions of \(b\) to the seven layers, before its tag splice,
are the numerical cycle, four fixed Margulis permutations, and two
identities. The tag \(u\) is inserted in the numerical cycle, and
\(b(v)=v\). These are actual linear-size permutation ports, so the
named graph has a material sphere host of size \(O(n)=O(m)\).

For completeness, the four fixed ports act on the
\(\lfloor\sqrt n\rfloor^2\) old square sites by the horizontal and
vertical shears with offsets zero and one. The extra sites are fixed
and attached to distinct old sites by the numerical cycle. Shears
use cyclic shifts of rows and a rectangular transpose, all with
linear relative meshes. The Margulis gap, the adjacent extra-site
attachments, seven-site connected clusters and the bounded tag
replacement give an absolute \(h_0>0\) for these 4-regular seed
graphs. [All-size square backbone and its ports](expanding-actions-from-link-partitions.md#four-fixed-permutations-on-exactly-n-stations)

There is a convenient fixed choice of slots that also preserves full
symmetric monodromy. Take an even \(s\le n\). In each of the first
\(s/2\) seven-cycles of \(a\), select its arrows from layer 0 to 1
and from layer 2 to 3. For \(b\), select the loops at the first \(s\)
sites of identity layer 6. The tag arrows remain unchanged. Match
these two sets of \(s\) slots arbitrarily.

Each selected \(a\)-cycle now has length nine. The other layer cycles
have length seven. Thus
\[
                         (a')^{63}=(u\ v).
\]
Also \(a'(u)=v\) and \(b'(v)=v\), and the action is transitive.
The orbit of \(u,v\) under the normal closure of this transposition
is invariant under both generators: the first sends \(u\) to \(v\),
and the second fixes \(v\). Transitivity makes that orbit all sheets.
The conjugate transpositions therefore form a connected edge graph
and generate \(S_d\). Expansion is at least \(h_0/3\) by (1),
independently of the slot bijection.

## Exact unbased inverse and independent payloads

All \(s!\) slot bijections give distinct unbased named actions. The
inverse identifies every old and new sheet. The sole 2-cycle of \(a'\)
identifies the tags. Of its two sites only \(v\) is fixed by \(b'\),
so \(u\) is identified as well. The \(b'\)-cycle through \(u\)
still consists of \(u\) followed by all old layer-zero sites in
numerical order. Its first old site \(b'(u)\) fixes the origin.

Every 7- or 9-cycle of \(a'\) contains exactly one of these numbered
layer-zero sites. Read forward starting there, with position zero at
that site. A 7-cycle consists of seven old sites. In a 9-cycle the new
sites are exactly positions 1 and 4. The old layers 0 through 6 occupy positions
\(0,2,3,5,6,7,8\). This identifies every old layer and every new
sheet intrinsically. The \(b'\)-arrow from its old layer-six site
then reads exactly which new \(a'\)-slot was assigned to that loop.

The same proof permits an arbitrary payload \(\pi\in S_n\) in
layer five, with its supplied port cost \(t_\pi\). That layer is
unchanged, so restriction of \(b'\) to its now numbered
sites recovers \(\pi\) literally. Expansion and the full-symmetric
argument are unchanged. Thus a library \(\mathcal L\subset S_n\)
with port costs at most \(t_0\) gives exactly
\[
                       |\mathcal L|\,s!                     \tag{4}
\]
distinct unbased actions, each with sphere-host cost
\(O(n+t_0+s\log(s+1))\). More generally one may use any supplied
library of slot ports in the contour-induced orders. Its cardinality
multiplies \(|\mathcal L|\) exactly.

## An unconditional exponential family at linear size

Take the identity payload again. Fix any constant \(A>0\). For
sufficiently large \(n\), choose the exact even value
\[
 s=2\left\lfloor\frac{A m}{2\log m}\right\rfloor\le n,
 \qquad m=7n+2,\qquad d=m+s.
\]
Here logarithms are natural. Equation (3) and generic slot ports give
at most \(C(1+A)d\) tetrahedra, for one absolute \(C\). The count satisfies
\[
                        \log(s!)=A d-o_A(d).                \tag{5}
\]
Hence on this exact degree sequence there are
\(\exp(A d-o_A(d))\) distinct transitive, expanding two-generator
actions with full symmetric image at that linear host allowance. They give
distinct point-stabilizer conjugacy classes and distinct normal
kernels. For the latter use that automorphisms of \(S_d\), \(d\ne6\),
are inner.

The [one-edge action readout](reading-all-schreier-cycles-at-one-sphere-edge.md)
turns each such host into a triangulated \(S^3\) of size at most
\(C'(1+A)d\), with reading edge degree \(4d+1\). Any output at this
cutoff has at most \(12C'(1+A)d/(4d+1)=O_A(1)\) readings. Hence
the cumulative sphere count through this cutoff is at least
\(\exp(A d-o_A(d))\). Pigeonholing gives the same exponential order
at some single size \(\Theta_A(d)\). Increasing \(A\) also increases
the tetrahedron allowance. A superexponential sphere lower bound by
this route would require an unbounded exponential rate at one fixed
allowance per sheet.
