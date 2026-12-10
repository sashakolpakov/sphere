# Two-sided Schreier hubs with one cubic graph to host

The two-centre arm construction admits a bounded-degree resolution on both
sides. Its connector assignments have an exact restriction: the two halves
of each connector must be matched to fresh leaves with the **same parent**
on the other side. Within this construction that condition is both necessary
and sufficient for realizability by two transverse spheres.

For a concrete family, let \(G\) be the bipartite cubic multigraph with
matchings \(\mathrm{id},c,\pi\), where \(c\) is a fixed full cycle on \(m\)
letters and \(\pi\in S_m\). The resolved tree pair has \(22m-4\) edges,
maximum degree seven, and recovers \(G\) without vertex names. All its
chamber graphs except one are planar graphs of bounded size per component.
The remaining graph is \(G\) with at most three parallel copies of each
specified old edge. Consequently a supplied material sphere host of \(G\)
of size \(t\) gives a realization of this tree pair in \(O(m+t)\) tetrahedra.

There are at least \(m!/2\) different unlabelled records in this family
for \(m\ge2\); the connector paths retain the numerical coordinates even
after all names are forgotten. The shorter arm described below reduces
the edge count to \(16m-4\). These counts require no mesh estimate.
The realization cost still includes the supplied host of \(G\); no
subentropy host bound or superexponential sphere lower bound is asserted.

## The two-sided construction

Use the arm and matching conventions of
[the paired-sphere construction](paired-sphere-trees-and-independent-chamber-fillings.md#two-permutations-with-every-chamber-graph-planar).
Let \(\sigma,\tau\in S_p\), let \(\mathcal S\) be the \(s\) cycles of
\(\sigma\), and let \(\mathcal T\) be the \(t\) cycles of \(\tau\).
All cycles, including fixed points, are nonempty.

The first tree has a positive hub \(q_C\) for each \(C\in\mathcal T\).
For each letter \(i\in C\), attach

\[
q_C-x_i-y_i-z_i-w_i
\]

and a pendant edge at each of \(x_i,y_i\). The second tree has the same
arms, attached instead to its positive hubs \(r_D\), \(D\in\mathcal S\).
The four core edges of arm \(i\) match the four core edges of arm \(i\).
The first tree's \(x_i\) pendant matches the second tree's
\(y_{\sigma(i)}\) pendant, and its \(y_i\) pendant matches the second
tree's \(x_{\tau(i)}\) pendant. The arm names describe edge occurrences;
they do not identify vertices belonging to the two different trees.

Choose an arbitrary tree \(Q\) on \(\mathcal T\), and an arbitrary tree
\(R\) on \(\mathcal S\). Subdivide every connector edge once. For an edge
\(e=CC'\) of \(Q\), match its two halves to two new pendant edges in the
second tree, whose parents are chosen hubs \(b_e^-,b_e^+\in\mathcal S\).
For an edge \(f=DD'\) of \(R\), match its two halves to two new pendant
edges in the first tree, with parents \(a_f^-,a_f^+\in\mathcal T\).
All fresh leaves and subdivision vertices are distinct. The order of the
two endpoints is chosen just to specify these two matches.

Each resulting object is a tree. Each has

\[
n=6p+2(t-1)+2(s-1)
\tag{1}
\]

edges. All hubs are positive, all connector midpoints and fresh leaves are
negative, and the old arm colours are \(x_i,z_i\) negative and
\(y_i,w_i\) positive.

## Exact deficit and the same-parent criterion

Write \(K_{ab}\) for the four chamber incidence graphs. The
[component criterion](paired-sphere-trees-and-independent-chamber-fillings.md#a-linear-time-test-of-a-specified-bijection)
says that the matching is realizable exactly when their total cycle rank
is \(n-1\).

Define a bipartite multigraph \(E\) on
\(\mathcal T\sqcup\mathcal S\). For each old letter \(i\), put an edge
between its \(\tau\)-cycle and its \(\sigma\)-cycle. A connector
\(e=CC'\in Q\) adds the two edges \(Cb_e^-\), \(C'b_e^+\). A connector
\(f=DD'\in R\) adds \(a_f^-D\), \(a_f^+D'\). This is precisely the
hub part of \(K_{++}\).

Let \(L_T\) be the graph on \(\mathcal T\) with one edge
\(a_f^-a_f^+\) for each \(f\in R\), and \(L_S\) the graph on
\(\mathcal S\) with edges \(b_e^-b_e^+\) for \(e\in Q\). Loops are
allowed, and isolated hubs are retained. Put

\[
u=c(E),\qquad r_T=t-c(L_T),\qquad r_S=s-c(L_S).
\]

Then the exact deficit is

\[
n-1-\sum_{a,b}\beta_1(K_{ab})
   =r_T+r_S-(u-1).
\tag{2}
\]

Here cycle ranks of a disconnected graph are summed over its components.
To check (2), the hub graph \(E\) has \(p+2(t+s-2)\) edges and \(t+s\)
vertices, so its cycle rank is \(p+t+s-4+u\). Before adding connectors,
the relevant part of \(K_{+-}\) is one wheel per \(\tau\)-cycle, of
total rank \(p\). The connectors from \(R\) join their roots according
to \(L_T\), by paths with one new midpoint each. Their final total rank
is therefore

\[
p+s-1-t+c(L_T).
\]

Similarly the wheel part of \(K_{-+}\) has rank
\(p+t-1-s+c(L_S)\). The remaining components contribute exactly \(3p\):
the \(p\) old \(y\)-bigons in \(K_{++}\), and the \(2p\) old \(x,z\)
bigons in \(K_{--}\). Fresh leaves give pendant edges or two-leaf stars,
and the remaining old matches give isolated edges. Summing proves (2).

There are also the two inequalities

\[
r_T\ge u-1,\qquad r_S\ge u-1.
\tag{3}
\]

Indeed every component of \(E\) contains a hub of each kind, because
every hub has an old incidence edge. For \(e=CC'\in Q\), the added
edges of \(E\) put \(C,b_e^-\) in the same \(E\)-component, and likewise
\(C',b_e^+\). Consequently the projection of \(L_S\) to the
\(E\)-components contains the connected projection of the tree \(Q\).
A spanning forest of \(L_S\) still has connected image after this
projection, and hence has at least \(u-1\) edges. This proves its
inequality; the tree \(R\) gives the other.

Zero deficit in (2) and (3) forces \(u=1\) and \(r_T=r_S=0\). Thus
every edge of \(L_T,L_S\) is a loop:

\[
a_f^-=a_f^+\quad(f\in R),\qquad
b_e^-=b_e^+\quad(e\in Q).
\tag{4}
\]

Conversely, under (4), the two new central edges of every \(Q\)-connector
give a path between its two \(\mathcal T\)-hubs. They connect all those
hubs, and the old incidences reach every \(\mathcal S\)-hub. Thus \(E\)
is connected, \(r_T=r_S=0\), and the deficit is zero. This proves the
criterion, including cases where the original incidence graph of
\(\sigma,\tau\) is disconnected. A connector tree on one hub is empty;
the same argument includes that case.

## What the connector choices record

Under (4), colour the edges of \(E\) as old, \(Q\)-connector, or
\(R\)-connector. At a \(\tau\)-hub record the cyclic order of its old
edges and pair the \(R\)-connector half-edges assigned there. At a
\(\sigma\)-hub record the cyclic order of its old edges and pair the
assigned \(Q\)-connector half-edges. These local data reconstruct
\(\sigma,\tau,Q,R\), every fresh leaf, and the full paired trees.
There is no additional order of the construction to recover.

For a fixed coloured \(E\), an upper bound for the number of such
annotations is

\[
\prod_v(d_0(v)-1)!
\prod_{v\in\mathcal T}(d_R(v)-1)!!
\prod_{v\in\mathcal S}(d_Q(v)-1)!!.
\tag{5}
\]

Here \(d_0\) counts old incidences, and \(d_R,d_Q\) count the indicated
assigned half-edges. The latter counts are even, and \((-1)!!=1\).
Some annotations do not reconstruct connector trees, which only reduces
the count. With bounded cycle lengths and bounded assignment loads,
(5) is exponential in the number of edges. This statement does not need
bounded degrees of \(Q,R\) at their endpoints. In particular connector
permutations do not create an extra factorial fibre invisible to \(E\)
in that regime.

## A cubic core and bounded parallel additions

Fix \(m\ge2\), use indices modulo \(m\), and set \(c(i)=i+1\). Let
\(G_\pi\) have black vertices \(B_i\), white vertices \(W_j\), and three
named edge occurrences out of every black vertex:

\[
e_{i,0}=B_iW_i,\qquad
e_{i,1}=B_iW_{i+1},\qquad
e_{i,2}=B_iW_{\pi(i)}.
\tag{6}
\]

Parallel edges are allowed. The identity and \(c\) edges form one
Hamiltonian circle, so \(G_\pi\) is connected for every \(\pi\).
Use its \(p=3m\) edge occurrences as the arm letters. Let \(\tau\)
rotate the three edges at each black vertex in colour order \(0,1,2\),
and let \(\sigma\) rotate the three edges at each white vertex in the
same colour order. These are products of \(m\) disjoint 3-cycles, and
their orbit incidence graph is exactly \(G_\pi\).

For \(Q\), connect the black hubs in the path
\(B_0,B_1,\ldots,B_{m-1}\). Assign both halves of its connector
\(B_iB_{i+1}\) to fresh leaves at \(W_{i+1}\). For \(R\), use the white
path \(W_0,W_1,\ldots,W_{m-1}\), assigning both halves of \(W_iW_{i+1}\)
to fresh leaves at \(B_i\), for \(0\le i<m-1\). These assignments satisfy
(4).

In \(E\), a black connector adds parallel copies of \(e_{i,1}\) and
\(e_{i+1,0}\). A white connector adds parallel copies of \(e_{i,0}\)
and \(e_{i,1}\). Thus no new pair of vertices is joined, and no chosen
physical old edge has more than three copies in \(E\). This is a
statement about edge occurrences even when different colours in (6)
already have equal endpoint pairs.

Every hub has three old arm incidences, at most two connector endpoint
incidences, and at most one assigned pair of fresh leaves. Its degree
is therefore at most seven. All other tree vertices have degree at
most three. The exact size is

\[
n=6(3m)+4(m-1)=22m-4.
\tag{7}
\]

The central graph \(E\) has \(2m\) vertices, \(7m-4\) edges, and rank
\(5m-3\). Each other wheel contains three old edge letters and at most
one additional bigon attached at its hub, together with pendant tails.
It is planar and has bounded size. The entire chamber-rank profile is

\[
0^{\,11m-2},\quad 1^{\,9m},\quad
3^{\,2},\quad 4^{\,2m-2},\quad (5m-3)^{\,1},
\tag{8}
\]

where exponents denote multiplicities. Its sum is \(22m-5=n-1\), as
also follows from the same-parent criterion.

## Actual host cost

Suppose a subdivision of \(G_\pi\) is material in a triangulated sphere
of size \(t\). Take derived vertex balls and edge tubes. Along each
chosen identity or \(c\) edge put at most three parallel tracks, with
the prescribed bounded endpoint forks in its two vertex balls. No tube
needs an unbounded-width packet, and every original incidence is used
boundedly often. This gives a material host of \(E\) in \(O(t+m)\)
tetrahedra, with its required vertex and edge roles.

The complementary exterior of a regular neighbourhood of this graph
is the cap for the central component; it is not the graph neighbourhood
itself. All other components have the fixed bounded planar models just
described, with total size \(O(m)\). Since the tree degrees are at most
seven, their planar patch and cuff charts have only finitely many local
types. Long subdivided tube sides are reconciled along their actual
longitudinal seams at linear total cost. The
[independent-chamber filling argument](paired-sphere-trees-and-independent-chamber-fillings.md#what-can-fill-each-chamber-independently)
therefore produces an actual \(S^3\) with the two marked intersecting
spheres in

\[
O\bigl(m+t\bigr),\qquad\text{or }O\bigl(m+h(G_\pi)\bigr)
\tag{9}
\]

when \(h\) denotes minimum material sphere-host size. Arbitrary knotting
of the supplied graph is allowed. The surrounding sphere and relative
boundary charts, not merely the abstract handlebody, are included.

## Unlabelled inverse and multiplicity

The host estimate also has a converse for this cubic family. Given an
\(N\)-tetrahedron sphere with the two spheres marked as triangle
subcomplexes, take the boundary chart of their regular neighbourhood
after a fixed derived subdivision. The central component has one planar
patch per hub and an annulus per edge of \(E\). Draw a star from an
interior point of each patch to one point on each cuff. To mesh it,
connect these at most seven sites by a tree in the patch, and run the
star arms in a thin neighbourhood of this tree, with parallel tracks
in boundary order. A patch triangle carries only boundedly many tracks,
so all such stars fit in \(O(N)\) cells. Join the endpoints by one
spanning arc per annulus. This puts a material subdivision of \(E\)
in the original sphere at linear cost. Deleting the extra parallel
edges gives \(G_\pi\). Moreover \(m=O(N)\), since the marked sheets
meet in linearly many edge occurrences. Thus the least size for a
material two-sphere realization of this record is
\(\Theta(m+h(G_\pi))\), in either arm version.

For \(m\ge2\), every hub in either tree has degree at least four; every
non-hub has degree at most three. Hubs are intrinsic. From a hub, an arm
starts at a degree-three \(x\), continues through degree-three \(y\)
to the degree-two \(z\) and terminal \(w\), with its two pendant leaves.
A connector instead starts at a degree-two midpoint leading to another
hub, and a fresh leaf ends immediately. Thus the arm roles are intrinsic.
The matched four core edges identify the same arm on the two sides.
The pendant matches recover \(\sigma,\tau\) on the arm set, up to
simultaneous relabelling and possible exchange of the two trees.
Their cycle incidence graph recovers the uncoloured \(G_\pi\), including
parallel edge occurrences. No original vertex names, edge colours, or
connector history are needed for this readout.

For a fixed connected uncoloured cubic bipartite multigraph on \(2m\)
vertices, there are at most two choices of which shore is black and at
most \(6^m\) choices for the three named edge colours: assign the three
colours to the germs at each black vertex and discard inconsistent
choices. If the identity and \(c\) matchings form a Hamiltonian circle,
choosing one of its \(m\) black origins determines all numerical labels
in (6). Hence at most \(2m6^m\) permutations \(\pi\) yield that graph.
The \(m!\) inputs consequently give at least

\[
\frac{m!}{2m6^m}=\frac{m!}{\exp(O(m))}
\tag{10}
\]

different unlabelled paired-tree records. This is an input multiplicity
bound, not an assertion that their arbitrary ambient sphere
triangulations are pairwise different or uniformly inexpensive.

In fact the connector paths give a stronger inverse for this particular
construction. In the first tree the two hub-path endpoints have degrees
six and four, and all interior hubs have degree seven. Orient the path
from degree six to degree four. This recovers \(B_0,\ldots,B_{m-1}\).
In the second tree orient its hub path from degree four to degree six,
recovering \(W_0,\ldots,W_{m-1}\). The matched hub-to-\(x\) spokes
recover the numerical incidence matrix of \(G_\pi\). Subtract one
identity edge \(B_iW_i\) and one successor edge \(B_iW_{i+1}\) in every
row. The remaining edge gives \(\pi(i)\) exactly, including cases where
these edges have coinciding endpoint pairs. Thus ordered bare tree-pair
records distinguish all \(m!\) inputs.

Exchanging the two trees reverses both recovered numerical orders. If
\(r(i)=m-1-i\), its possible effect on the recovered input is
\(\pi\mapsto r\pi^{-1}r\): transposing the incidence matrix and reversing
both indices preserves the identity and successor summands. Hence each
unordered bare record has at most two input permutations, and every
subset of the input family retains at least half its cardinality.
In particular there are at least \(m!/2\) unordered records. No exact
orbit count under exchange is needed here.

## A four-edge arm

For the cubic specialization one can delete the \(y_i-z_i-w_i\) tail
from every arm. An arm then consists of the four edges
\[
q_Cx_i,\qquad x_iy_i,\qquad
x_i\ell_i^x,\qquad y_i\ell_i^y
\]
on the first side, and the corresponding four edges on the second.
Keep the same spoke and \(xy\) matches and the same pendant permutation
matches. All connector data remain unchanged.

This removes \(2p=6m\) edges from each tree and \(6m\) rank-one chamber
components. The new size and rank profile are
\[
n=16m-4,\qquad
0^{\,11m-2},\quad 1^{\,3m},\quad
3^{\,2},\quad 4^{\,2m-2},\quad (5m-3)^{\,1}.
\]
They again have total cycle rank \(n-1\). The central graph, its bounded
parallel repetitions, and the \(O(m+t)\) host construction are unchanged.

The shorter arms still have intrinsic roles when \(m\ge2\). Hubs are
exactly the vertices of degree at least four. An arm begins at a
degree-three \(x\), with one leaf neighbour and one degree-two \(y\)
ending at a leaf. A connector midpoint instead has two hub neighbours.
Fresh leaves are adjacent directly to hubs. The hub degrees and the
numerical-coordinate inverse just proved are unchanged. Thus the same
\(m!/2\) count holds with this shorter gadget.

The sphere-to-cubic-host reductions are pre-existing:
[ordinary uncoloured cubic hosts](cubic-configuration-fractions-for-unmarked-sphere-hosts.md)
and the [three-full-return transfer](three-full-returns-at-nearly-the-original-schreier-degree.md)
already supply the relevant geometric dictionaries, including versions
with all three two-colour returns Hamiltonian. The result here is the
new bounded-degree two-sphere representation and its connector
criterion. It does not improve the cost of hosting the difficult cubic
graph.

## Checks

The deficit formula and exact same-parent criterion were independently
compared with the literal checkerboard test and all four graph ranks
using [the existing checker](verify_two_sphere_chamber_ranks.py). The run
covered all 144 assignments for pairs of fixed-point-free involutions
on four letters, followed by 500 deterministic random split-parent
assignments for two three-hub permutations on six letters. All 644
cases agreed; exactly 43 were realizable. The proof above, rather than
the finite checks, includes arbitrary connector trees and all sizes.
An independent audit also checked the two projection inequalities in
(3) and both directions of the criterion.

An independent literal-table replay checked the cubic specialization
for every \(\pi\) through \(m=4\), and eight choices at each of \(m=5,6\):
49 cases for each of the six-edge and four-edge arm versions. A separate
run checked the numerical inverse and the exchange formula on 320 tables
after independent random vertex renumberings on both trees and a common
random edge reordering.

The durable [two-sided verifier](verify_two_sided_schreier_hubs.py) checks
the shorter construction. Its default run passes 53 tables, including
the full rank profile, the direct checkerboard and component tests,
central multiplicities, degree bounds, and the anonymous inverse under
renumbering and tree exchange. The inverse is asserted for \(m\ge2\);
\(m=1\) is only a topology/profile check. Run it with

~~~sh
python3 -B worklogs/verify_two_sided_schreier_hubs.py
~~~
