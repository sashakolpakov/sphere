# Anonymous linking parity reads the offset clock

Let \(h=bk\), where \(b\geq 3\) is divisible by three. In the
[successor-block offset source](cyclic-offset-and-reversible-birth-clocks-in-sphere-covers.md#a-fixed-set-of-meridian-cycle-types-and-two-full-cycles),
choose arbitrary permutations \(\tau_i\in S_k\), with block indices modulo
\(b\) and ranks \(0\leq r<k\). The final lifted knot \(K\) is an unknot.
Its disjoint guard arcs join \(a_{i,r}\) to \(b_{i,r}\), whose position
is \(\tau_i(r)\) in block \(i+1\). On each block the cyclic station order is

\[
 a_{i,0},\ b_{i-1,\tau_{i-1}^{-1}(0)},
 a_{i,1},\ b_{i-1,\tau_{i-1}^{-1}(1)},\ \ldots .
\]

Old stations have been omitted. No assumption is made that all guard
arcs lie in a ball whose boundary contains \(K\).

Double branch over \(K\). The resulting manifold is again \(S^3\), and
each guard arc lifts to one knot \(L_{i,r}\). Their anonymous, unoriented
linking matrix modulo two retains at least

\[
                  \frac{(k!)^b}{b\,3^h}
\tag{1}
\]

different records as the permutations vary. All same-colour entries of
the matrix can be discarded. Three additional observer unknots make the
colour classes intrinsic when \(b\geq 12\), improving the denominator in
(1) to \(6b\). These observers have linear cost in any supplied material
link chart. None of these claims supplies a smaller chart for the offset
source itself.

## Linking parity for arbitrary branch arcs

Let \(J\subset S^3\) be an unknot and let \(\alpha,\beta\) be disjoint
embedded arcs whose four distinct endpoints lie on \(J\), with their
interiors disjoint from \(J\). In the double branched cover, their full
preimages are disjoint knots. Then

\[
 \operatorname{lk}(\widetilde\alpha,\widetilde\beta)\bmod 2
 =1
 \quad\Longleftrightarrow\quad
 \partial\alpha\text{ and }\partial\beta
 \text{ alternate on }J.
\tag{2}
\]

Here orientations of the lifted knots are immaterial. In particular,
knotted or mutually entangled branch arcs do not change this parity.

To prove this, keep \(J\) and the endpoints fixed and use generic arc
homotopies to reach reference chords near a spanning disk of \(J\).
Interior passages through \(J\) are allowed during this argument; only
the initial and final arcs must avoid it. A crossing of the two arcs
away from \(J\) lifts to crossing changes in two disjoint balls, changing
linking number by an even integer. Self-crossings do not affect linking
with the other lifted component. At a passage through \(J\), the local
branched cover of the event ball is one ball, disjoint from the other
lifted knot. The old and new full preimages agree outside that ball;
their difference as mod-two one-cycles is supported inside it. They
therefore have the same mod-two linking with the other knot. Endpoint
germs may also be changed in private balls. These events suffice for
generic homotopies of paths in \(S^3\), with the other endpoints avoided.

For the reference calculation, put \(\alpha\) on a spanning disk \(D\)
of \(J\). One side of \(D-\alpha\) is a disk \(E\) bounded by \(\alpha\)
and one interval \(I\subset J\). Its two lifted copies glue along \(I\)
to an embedded disk bounding \(\widetilde\alpha\). Put the interior of
the reference \(\beta\) slightly off \(D\). Its lift meets this spanning
disk once modulo two for each endpoint of \(\beta\) in the interior of
\(I\), and nowhere else. This proves (2).

## The three Ferrers interfaces

Temporarily colour \(L_{i,r}\) by \(i\bmod 3\). For successive blocks,
(2) and the displayed endpoint order give exactly

\[
 \operatorname{lk}(L_{i,r},L_{i+1,t})\bmod 2
             =\mathbf 1_{\{t\leq\tau_i(r)\}} .
\tag{3}
\]

The weak inequality matters: the \(a\)-endpoint precedes the
\(b\)-endpoint at the same destination position. Components from blocks
which are neither equal nor neighbours have parity zero. This includes
the cyclic closing interface; \(b=3\) also obeys (3).

For each of the three unordered colour pairs, its bipartite parity
graph is a disjoint union of the individual interfaces (3). Each
interface is connected: its last row in output order is universal, as
is its first column. Consequently its connected components recover the
two \(k\)-vertex shores. The same shore sets occur in the incoming and
outgoing colour-pair graphs. They recover the blocks and their single
directed cycle, with direction fixed by the colour succession
\(0\to1\to2\to0\).

The incoming degree of \(L_{i,r}\) is \(k-r\), so it recovers its rank
\(r\). Its outgoing degree is \(\tau_i(r)+1\), so it recovers the value
\(\tau_i(r)\). Thus a coloured parity graph has at most \(b\) readings,
one for each cyclic block origin. A valid colouring is simply one of
the at most \(3^h\) colourings of the actual component set. There is no
component-labelling factorial. This proves (1), even after ignoring all
entries between vertices of the same colour.

The subfamily in which the successor permutation is one \(h\)-cycle
has exactly \((k!)^b/k\) named inputs. Fixing all original meridian cycle
types loses at most a further \(4^h\). Hence one such fixed sector has
at least

\[
                     \frac{(k!)^b}{bk\,12^h}
\tag{4}
\]

anonymous parity records. In both (1) and (4), the logarithm is
\(h\log k-O(h)\).

## Three intrinsic observers

In any supplied \(N\)-tetrahedron sphere carrying a link with its
components assigned three colours, one can add three disjoint observer
unknots \(O_0,O_1,O_2\), with a chart of size \(O(N+h)\), such that

\[
 \operatorname{lk}(O_c,L)\bmod 2
       =\mathbf 1_{\{L\text{ has colour }c\}},\qquad
 \operatorname{lk}(O_c,O_{c'})=0\quad(c\ne c').
\tag{5}
\]

Take one small meridian disk for each data component. Connect the disks
of each colour by oriented disk bands following a tree in the link
complement. Use three disjoint parallel track copies of a bounded-degree
dual spanning tree, with private terminal tips. There are only three
tracks at an ordinary dual edge and boundedly many at each dual vertex,
so fixed local templates separate the bands. Each colour surface is a
boundary sum of disks along a tree, hence an embedded disk; the three
disks are disjoint. Their intersections with the original link are
exactly the prescribed meridian intersections. This proves (5),
including the unknot and observer-unlink assertions.
An empty colour class instead gets a private split unknot.

For the size assertion, take a derived regular neighbourhood of the
material data link and use the dual tree in its triangulated complement.
The selected meridian circles and all terminal charts have total
incidence \(O(N)\); charge the entire dual-tree frontier once. Three
parallel copies and their disk-band boundaries cost the same order.
No arbitrary ordering of colour terminals is prescribed.

In the present source, a data component has at most \(k-1\) parity
neighbours in its own block and at most \(k\) in each neighbouring block.
After adding observers its parity degree is at most \(3k\). Each observer
has degree exactly \(h/3=bk/3\). For \(b\geq12\), the observers are
therefore intrinsically the three components of degree greater than
\(3k\). Each remaining component is incident to exactly one of them.
Their three names cost at most \(3!=6\), and the preceding inverse now
has at most \(6b\) readings. The analogue of (4) is

\[
                     \frac{(k!)^b}{6bk\,4^h}.
\tag{6}
\]

## Material cost and the remaining lower-bound target

If the original unknot and guard arcs are material in an \(N\)-cell
sphere chart, a fixed local subdivision and the degree-two branched
lift give an \(O(N)\)-cell sphere containing all \(L_{i,r}\). No spanning
disk for the unknot is required in that triangulation; unknottedness is
the topological certificate that its double branched cover is \(S^3\).
The extra observers also have cost \(O(N)\), since the original material
record already has at least \(h\) incidences.

The final record consists only of an unoriented link in a sphere. Its
components, colours and orders need no individual simplex labels.
Marking the union of link edges uses a fixed palette, with
\(\exp(O(N))\) possibilities on an \(N\)-tetrahedron table.

This gives a weaker constructive target than recreating the whole
branched-cover diagram: realize the cyclic sequence of Ferrers parity
interfaces (3), with the three observer incidences (5) if desired.
The cross-colour graphs must be exactly those interfaces, including
the zero entries between nonneighbouring blocks.
Same-colour linking numbers, all even parts of linking numbers, component
knot types and the original covering projection may be arbitrary.
For this broader target, either retain the \(3^h\) colouring bound or
mark the three observers with a fixed palette: the intrinsic degree
test above uses the source's within-colour sparsity.
Any realization of a family with logarithmic size
\(h\log k-O(h)\) in \(o(h\log k)\) tetrahedra would give the required
superexponential sphere lower bound. The known offset constructions
still cost \(O(h\log(k+1))\); this note proves the inverse and the
linear transfer, not that missing saving.

An independent finite check read alternation directly from the cyclic
endpoint tables for all \(18{,}209\) inputs at
\((b,k)=(3,1),(3,2),(3,3),(3,4),(6,2),(12,2)\). It verified (3), the
incoming and outgoing degree inverses, the nonneighbour zeros, the
observer degree bound where applicable, and the exact \(1/k\)
full-cycle fraction. This was a combinatorial check, not sphere
recognition.
