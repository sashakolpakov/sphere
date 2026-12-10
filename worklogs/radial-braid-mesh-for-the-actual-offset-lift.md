# A radial braid mesh for the actual cyclic-offset lift

The actual lifted probe, its guard arcs, and its ordinary stations in the
[cyclic-offset construction](cyclic-offset-and-reversible-birth-clocks-in-sphere-covers.md)
have an ambient sphere mesh of size

\[
                         O(h\log(q+1)).                    \tag{1}
\]

This holds for every function \(s:\mathbb Z/h\to\{0,\ldots,q-1\}\), with
\(2\le q\le h\), including repeated destinations
\(f(v)=v+s(v)\bmod h\). The constants are absolute. The construction preserves
the spatial lifted knot and the page guard. Its registration includes the
order of the events at a shared destination.

There is a sparse refinement. If
\(m=|\{v:s(v)>0\}|\), the size is

\[
                 O\bigl(h+m\log(1+\min(q,m))\bigr),          \tag{2}
\]

where the second term is zero for \(m=0\). For the block-successor family with
\(h=bk\) and independently chosen bijections between consecutive blocks of
width \(k\), the bound is \(O(h\log(k+1))\). These estimates reach the known
entropy scale of the dense sources. They leave a subentropy realization as
the remaining lower-bound target.

## The actual bands and their time order

Use the disk upstairs and the outer fork chart from the cyclic-offset note.
The old points \(v\) lie on a circle around the order-\(h\) branch point.
Each outer sector has its private points \(a_v,b_v\) and its two fork arcs.
Write \(\alpha_v=(v,a_v)\), \(\beta_v=(a_v,b_v)\). The guard consists of the
\(\beta_v\) arcs on the fixed cut page. Keep that page and its collars literal.

The \(A\)-part of \(W=CBA\) is the simultaneous collection of half twists on
the disjoint \(\alpha_v\). It has a linear relative chart. The \(C\)-part is
one central rotation, with a linear annular shear chart. The part to mesh is
\(B\). For each \(v\), its single half-twist band has one end at \(b_v\) and
the other at \(f(v)\). Its page arc is the image of \(\alpha_v\) under the
guard half twists and the central rotation \(C^{s(v)}\). The guard conjugation
has a fixed local bypass around \(a_v\), which stays in that private outer
sector.

On the universal cover of the working annulus let \(x\) be its angular
coordinate, with period \(h\), and let \(y\in[0,1]\) run from the outer forks
to the central circle. Choose the rotation isotopy so that
\(C(x,y)=(x+y,y)\). After the private fork bypass, the band core for source
\(v\in\mathbb Z\) therefore has the exact projection

\[
                   x_v(y)=v+y\,s(v),                       \tag{3}
\]

with \(s(v+h)=s(v)\). Assign its event a height \(t_{s(v)}\), increasing
strictly with the offset. Distinct events at the same offset are disjoint
and can be simultaneous. A small generic perturbation is also possible.

Displayed permutation products act right to left. Thus
\(B=T_0T_1\cdots T_{q-1}\) is traversed in decreasing offset order. We take
physical time to run downward in the height coordinate. Reversing the time
coordinate reverses every height inequality together. This fixes the sign
of every crossing and the chronological order at a repeated target.

## A periodic reduced router

Lift each source and destination to the real line, using

\[
                    f(x)=x+s(x),\qquad f(x+h)=f(x)+h.       \tag{4}
\]

Partition the circle into consecutive blocks of integer widths between
\(q\) and \(2q\). One block is allowed. For example, take width \(q\)
blocks and merge a final shorter remainder with its predecessor. Extend
the blocks periodically. Since every displacement is less than \(q\), a
source enters its own block or the next block.

In a source block, stably partition its sources into stayers followed by
outgoing sources. A pair crossed in this partition has an earlier outgoing
source \(x\) and a later stayer \(z\). The destination block boundary lies
strictly between \(f(z)\) and \(f(x)\), so this pair is a final inversion.

Next group, for each destination block, the outgoing sources from its
predecessor followed by its own stayers. This list is already in increasing
unwrapped source order. The regrouping changes only the divisions between
consecutive packets. It is an order-preserving strip chart and creates no
crossing. At the closing seam use sources in the previous periodic copy.
If there is only one block, this is the same cyclic regrouping between two
consecutive copies of that block.

Finally stably sort each destination list by
\((f(x),x)\). The second coordinate orders repeated destinations. A block
of width less than \(2q\) receives at most its own width plus \(q-1\) sources.
Thus each sort has fewer than \(3q\) strands.

Every strict inversion appears exactly once in these stages. Inversions
whose endpoints have different destination blocks are resolved by the
first partition. The remaining inversions lie in a single destination
list and are resolved there. Neither stage crosses a noninverted pair.
For every crossed pair \(x<z\),

\[
 f(x)>f(z)
 \quad\Longrightarrow\quad
 s(x)-s(z)>z-x>0.                                           \tag{5}
\]

In particular the earlier source has the larger offset. Equal-offset
strands never cross. These assertions refer to integer lifts, so they
include wraparound inversions.

## Controlled sorting meshes

Use the relative stable binary partition chart of
[fixed scaffold word enrichment](../fixed-scaffold-word-enrichment.md).
For a list of \(n\) sites its two monotone classes lie on opposite spanning
disks. The disks and the prescribed end charts have \(O(n)\) triangles.
Their complementary balls are coned, giving an \(O(n)\) relative mesh.
The class that must pass above is chosen in this chart. Source and target
diameters and the lateral frame remain prescribed.

Sorting by successive target bits, within the already formed prefix
intervals, gives a radial-monotone router of size \(O(n\log(n+1))\).
Each final inversion crosses at the first bit that distinguishes its two
destinations, then the strands belong to separate prefix intervals.
Tie order is retained. In every partition that crosses a pair, the
earlier-source strand is in the larger-target class. Put that class above.
Equation (5) says this is exactly the event-height priority.

Apply these charts in disjoint block boxes. The outgoing-to-next packet
strips have linear total size. They are arranged periodically in a fixed
annular product, with the integer lift specified on every connector. The
single-block connector also keeps that lift, so no winding is discarded.
The total source partitions, end lists and connector boundaries have
\(O(h)\) size. The destination sorts have total size

\[
                     O\left(\sum_i n_i\log(n_i+1)\right)
                       =O(h\log(q+1)),                    \tag{6}
\]

where \(\sum_i n_i=h\) and \(n_i<3q\). Empty packets need only their
bounded coarse frame. Ordinary relative end collars glue these charts
additively. The
[prepared terminal construction](prepared-strands-for-composition-and-cabling.md)
supplies bounded site stars when a further local band chart is attached.

The crossing priority is part of this construction. A port supplied only
with the same endpoint bijection would not determine the spatial braid
used here.

## Isotopy to the offset bands, including the frames

Parameterize every router core by its radial coordinate \(y\). Give its
source and target short collars with the actual event height
\(t_{s(v)}\). At every projected crossing of two cores, the height
difference already has the sign of the difference of those event heights.

First interpolate each height function to its constant value
\(t_{s(v)}\), retaining the endpoint collars. At a projected intersection,
the old and new height differences have the same strict sign. Thus this
is an isotopy of the disjoint cores. Equal-offset cores have disjoint
projections throughout this step.

Now keep those constant heights and interpolate the projected paths to
(3):

\[
 x_{v,u}(y)=(1-u)x_v^{\rm router}(y)
                         +u\bigl(v+y\,s(v)\bigr),
 \qquad 0\le u\le1.                                        \tag{7}
\]

Different offsets are separated by height. For two equal offsets, the
router paths are strictly ordered at every \(y\), as are their affine
targets. Their convex interpolation remains strictly ordered. The same
argument applies to every periodic copy. Equation (7) consequently
descends to an isotopy in the annulus, relative to the registered collars.
It is an existence proof of the equivalence of the two spatial charts.
The mesh is the controlled router mesh from (6), so an overlay of all
projected crossings is never required.

This also controls the ribbon framing. Each core is a graph over \(y\),
so its tangent has nonzero \(y\)-component. The height direction is a
nowhere-tangent vector throughout both isotopies. It supplies the normal
framing, matched to the original page framing in the endpoint collars.
Keep the specified local half twist when thickening the framed core to
its half-twist band. All private outer bypasses remain literal. Thus the
isotopy preserves the actual band attachments, including their signs,
without an additional integer twist.

If several sources have the same lifted destination \(z\), then
\(s(v)=z-v\) on those sources. Increasing unwrapped source order is
therefore decreasing event-height order. End the router first at distinct
nearby ports in that source order. A short collar connects these ports to
the common destination vertical line at their actual event times. The
orders agree up to the fixed reversal just stated, so the collar consists
of disjoint monotone arcs and has linear size. The stationary vertical
line is subdivided once per incident event. Summed over all destinations
there are exactly \(h\) events. There is one source port per outer fork,
so its time collar is private. These constructions include empty
destinations and repeated targets across the periodic seam.

## Completion of the actual sphere and its retained data

Thicken the routed framed band cores and use the fixed local half-twist
template in each of their product tubes. Keep the central vertical lines,
the outer fork lines and their event subdivisions. Their total boundary
and event stock is linear in the router size plus \(h\). Fill the remaining
product regions using the same relative block charts. Add the linear
\(A\)- and \(C\)-stages and close the time cylinder with its prescribed
cut page.

The enclosing disk and the central annular coordinates are the actual
ones in the covering disk. The complementary solid torus is attached
along the original time meridian, with its registered zero-framed chart.
Coning disk-prism pieces and the usual solid-torus product pieces costs
linear size in their boundary charts. The ambient manifold is the same
\(S^3\) as in the original covering construction.

The first cut page, its guard arcs \(a_vb_v\), and its ordinary sites were
fixed throughout. We retain only the finite kinds of marks needed by the
offset decoder. This realizes the actual lifted knot with those marks at
the cost in (1). It requires no marking of the whole covering projection.

For block-successor bijections, each source block sends all its \(k\)
ports to the next block. There is no source stay/outgoing partition.
The periodic connector preserves their source order and each destination
box performs the chosen \(k\)-site stable sort. This gives
\(O(bk\log(k+1))=O(h\log(k+1))\), with the same isotopy and collars.
Equivalently the block boxes can be cut along the slanted periodic seams
\(x=ik-\tfrac12+ky\). Repeated targets are absent in this subfamily.

## Sparse nonzero offsets

Call a source active if \(s(v)>0\). In each original block stably separate
the active ports from its zero-offset ports, with every active strand
above every zero-offset strand. The zero-offset strands follow their
stationary channels. Apply the preceding stay/outgoing regrouping and
destination sorting only to the active lists. At each destination merge
the sorted active ports with the stationary port, if present, retaining
the prescribed order at repeated destinations.

The extraction and insertion charts have joint size \(O(h)\). They may
make a projected active-stationary pair cross twice. Both crossings have
the same active-above-stationary priority. The height interpolation proof
uses this priority at each crossing and remains valid. Equal-offset
strands still do not cross, so (7) also applies. These extra projected
crossings introduce no additional braid winding.

If destination block \(i\) receives \(m_i\) active sources, then
\(\sum_i m_i=m\) and \(m_i<3q\). The active sorts cost
\(O(\sum_i m_i\log(m_i+1))\). This is bounded by the second term of (2),
up to an absolute constant. The untouched stationary stock and all
source, destination and annular frames are already included in \(O(h)\).

## Entropy-sensitive grouping by occupied offsets

The exact lifted braid has a sharper estimate in terms of the multiplicities
of its occupied offsets. For each positive offset \(j\), put
\(n_j=|s^{-1}(j)|\), and put \(m=\sum_{j>0}n_j\). Then its actual knot,
guard and ordinary stations have a sphere mesh of size

\[
             O\left(h+\sum_{j:n_j>0}n_j\log\frac{m}{n_j}\right).       \tag{8}
\]

The sum is zero when \(m=0\). In particular, if \(r\) positive offset values
occur, the size is \(O(h+m\log(r+1))\), independently of the largest offset.
One can use the smaller of this bound and (2). The improvement comes from
retaining each class's circular order and meshing its annular winding
directly.

### The two groupings have zero lifted winding

Fix an angular cut bar in a gap between old sites, and use coordinates
\(0,\ldots,h-1\) after that gap. Stably extract the positive-offset sources
from the zero-offset sources at linear cost, putting the positive-offset
class above the stationary class at each crossing. Group the active
sources by increasing offset. Each individual group retains increasing
source order.

At the other end first specify the final circular list: sort ports by
destination modulo \(h\), with repeated destinations in decreasing offset
order. This is the order needed by the common-target event collars. Group
that list by increasing offset, retaining its order within each class.
The output part of the router is the inverse of this second grouping.

Both groupings are performed in the rectangle obtained by cutting the
annulus at the chosen bar. All their angular coordinates stay strictly
between its two sides. Thus their integer lifted winding is zero for
every individual strand. Their source and destination packet intervals
can be chosen to be the same consecutive intervals in offset order.
These intervals include a separate zero-offset packet when it is present.
The two fixed bar copies and the terminal frames are included in the
relative charts.

In every binary grouping partition, put the larger-offset class above.
The inverse partitions have this same height priority. These stages can
produce extra projected crossings, but each agrees with the global
priority \(t_j\). They never cross two strands of the same offset.

### Exact class rotation and individual winding

For one occupied class \(j\), list its sources after the cut as

\[
                 v_0<v_1<\cdots<v_{n_j-1},\qquad
                 w_j=|\{i:v_i+j\ge h\}|.                 \tag{9}
\]

The wrapped sources are precisely the last \(w_j\) entries. The increasing
list of destination representatives \((v_i+j)\bmod h\) starts with those
entries and then the others. Consequently source rank \(i\) must go to
target rank

\[
 k_i=(i+w_j)\bmod n_j,\qquad
 \epsilon_i=\left\lfloor\frac{i+w_j}{n_j}\right\rfloor
            =\mathbf 1_{\{v_i+j\ge h\}}.                  \tag{10}
\]

The required middle transport is the positive annular rotation through
\(w_j\) positions, including its integer lift. In the packed charts, if
\(z_0<\cdots<z_{n_j-1}\) are the angular packet sites in \((0,h)\), it sends
the lift \(z_i\) to \(z_{k_i}+\epsilon_i h\). After the inverse destination
grouping the endpoint is exactly

\[
          ((v_i+j)\bmod h)+\epsilon_i h=v_i+j.              \tag{11}
\]

This formula includes \(w_j=0\), \(w_j=n_j\), and singleton classes. In
particular, a class all of whose sources wrap makes one full annular turn
even though its finite packet permutation is the identity. Changing the
cut changes (9) and its packet starting ranks together. Equations
(10)--(11) give the corresponding registered lift at the new cut.

### A linear joint mesh for the class annuli

Put class \(j\)'s middle transport on a horizontal annulus at its actual
height \(t_j\), between two fixed radial walls. For the standard model
with \(n=n_j\) equally spaced sites, its cores are

\[
                  x_i(y)=h\frac{i+\eta+w_j y}{n}\pmod h,
                  \qquad 0<\eta<1,                        \tag{12}
\]

with a generic small common \(\eta\). They are disjoint proper arcs in the
annulus. A radial cut bar misses their end sites and meets exactly \(w_j\)
cores, counted with their lifted orientation. Cutting there gives a disk
with a noncrossing arc system and \(O(n_j+w_j+1)\) boundary and arc flags.
Triangulate its complementary polygons, then reidentify the two bar
copies. This gives a triangulated annulus carrying all its cores at cost
\(O(n_j+w_j+1)=O(n_j+1)\).

An orientation-preserving circle map fixing the bar sends the model end
sites to the prescribed clustered packet sites. Make this map separately
on the two end circles and interpolate their increasing lifts across the
annulus. It is a degree-one annulus homeomorphism, fixes the cut bar, and
preserves the integer lift in (10). The transported triangulation gives
the required actual end charts at the same cost. No relative cyclic
registration of a class is discarded.

Now mesh the region between each two consecutive horizontal annuli.
Cut it along the common bar rectangle. It is a disk product, hence a ball.
Its top and bottom disks have the just-constructed charts. Each vertical
side rectangle has a triangulation linear in its two boundary chains.
Use the same triangulation on the two copies of the bar rectangle.
Coning this entire boundary gives a relative mesh of size
\(O(n_j+n_{j'}+1)\) for consecutive classes \(j,j'\). Reidentifying the bar
rectangles restores the actual annulus product and its frames. The two
end regions are treated in the same way.

Each class chart is charged at most twice. Thus the entire middle stage,
its complementary regions and both radial walls cost \(O(h+r)\). The
zero-offset class, if present, has rotation zero and contributes only its
own site count. In particular, the other \(h-n_j\) sites are not installed
on the height-\(t_j\) annulus.

On a radial wall the class packets occur on disjoint height levels and
in their common angular packet order. In the cut wall rectangle connect
successive packet intervals through their intervening empty angular gaps.
This gives a simple staircase interval through all the ports. It has
\(O(h+r)\) flags. Its disk neighbourhood and the ordinary two-sided disk
collar identify it with the grouping port's terminal diameter. These
collars stay in the cut wall and have zero angular winding. Refine each
adjacent product rectangle only at its incident staircase segment, so
the total interface cost remains \(O(h+r)\). This specifies the gluing of
the differently registered class annuli to both grouping stages.

All cores remain graphs over the radial coordinate. The frame supplied
by the height direction therefore continues through these attachments.
After setting each class to its constant event height, its middle arcs
and the affine arcs (3) have the same endpoints and the same individual
integer windings. Within one class they preserve the same circular order.
Choose coherent lifts, including their translates by \(h\). For two
consecutive such lifts the angular difference lies strictly between
\(0\) and \(h\) in both drawings, and convex interpolation retains that
inequality. Different classes remain separated by height. The isotopy
(7) thus applies to this grouped router as well. The original half-twist
bands, fork bypasses and guard page are retained with their actual frames.

### Cost of grouping unequal classes

For the active classes in increasing offset order, partition \([0,1]\)
into intervals of lengths \(n_j/m\). Take the midpoint of each interval
and a binary prefix of length

\[
                     \ell_j=\left\lceil\log_2(m/n_j)\right\rceil+1.
\]

Its dyadic interval lies inside that class interval: its width is at most
half the class width. These prefixes are disjoint and alphabetically
ordered. Their binary trie supplies the stable grouping tree. Suppress
empty and unary nodes. At every remaining node perform the linear
two-class partition on its actual list. The sum of list lengths is at
most

\[
       \sum_j n_j\ell_j
          \le 2m+\sum_j n_j\log_2(m/n_j).                 \tag{13}
\]

The destination grouping has the same multiplicities and the same tree.
The initial extraction, final stationary merge, middle annuli and
remaining sphere stock cost \(O(h)\). Equations (12)--(13) prove (8).
The fixed complementary solid-torus core can also be retained at this
cost. This refinement charges the entropy of the actual colour
multiplicities. A further saving for a sufficiently numerous source is
still required for superexponential growth.

## Reading an individual offset from the braid axis

Suppose \(f(v)=v+s(v)\pmod h\) is bijective. Retain the core \(Z\) of the complementary solid torus, the lifted knot \(K\), and any nonempty subset of the page guards. This gives a spatial graph with one separate circle component \(Z\). Each retained guard determines its own offset, even if all old stations and the other guards are erased.

Orient \(K\) by increasing time. Its degree over the time circle is \(3h\), so \(|\operatorname{lk}(Z,K)|=3h\). Number the crossings of the initial page from zero, beginning at the old site zero. The packet above old site \(v\) consists of \(v,a_v,b_{f^{-1}(v)}\). Thus \(a_v\) has index \(3v+1\) and \(b_v\) has index \(3f(v)+2\) modulo \(3h\). Each interval between consecutive crossings makes one positive turn about \(Z\). A guard lies on a single page and contributes zero turns. The two simple cycles obtained by closing the complementary subarcs of \(K\) along the guard have absolute linking numbers with \(Z\) equal to

\[
                     3s(v)+1,\qquad 3h-3s(v)-1 .
\]

The first is \(1\) modulo three and the second is \(2\) modulo three. This picks the correct subarc even when it is the longer one. Once an orientation of \(K\) is chosen, the start of that subarc gives a candidate source endpoint.

This inverse also works without edge roles. Among the simple cycles in the component meeting the guards, \(K\) uniquely maximizes absolute linking with \(Z\). Subdivide at the retained endpoints. Every oriented edge along \(K\) then has strictly positive time winding, and every guard has zero winding. Every other simple cycle omits at least one edge of \(K\), so its absolute winding is strictly smaller by the triangle inequality. The graph therefore identifies \(K\) and all its guards.

For an explicit sparse family put \(h=bk\) with \(b,k\ge2\). From block \(i\) to its successor take the cyclic shift \(r\mapsto r+d_i\pmod k\), and keep only the guard at rank zero of each block. Its offset is \(k+d_i\). One can read \(b\) from the number of guards and \(k=|\operatorname{lk}(Z,K)|/(3b)\). Choose an orientation of \(K\) and a starting source endpoint. In the original orientation the sources occur in cyclic block order, so the graph has at most \(2b\) readings of the entire digit string. The first return to block zero is a shift by \(\sum_i d_i\) modulo \(k\). Exactly \(k^{b-1}\varphi(k)\) strings give a single full return cycle, where \(\varphi\) is Euler's totient function. The number of embedded graph types in this subfamily is at least

\[
                       \frac{k^{b-1}\varphi(k)}{2b}.
\]

For this shift family the actual mesh costs \(O(bk)\). Each block permutation exchanges two increasing runs, so one stable binary partition with the prescribed crossing sign suffices. The standard product filling marks its core \(Z\) at linear cost. The sparse record removes the need to materialize \(k\) station marks per digit in a different realization. To obtain a superexponential sphere count by this inverse one still needs \(o(b\log k)\) tetrahedra for sufficiently many digit strings with \(k\) unbounded.

## Checks and scope

The [periodic combinatorial check](verify_radial_offset_routes.py)
enumerates all offsets with \(2\le q\le h\le6\), then tests deterministic
random larger inputs. It
compares the exact crossing pairs in the two routing stages with the
strict inversions of the lifted map (4), verifies that every inversion
occurs once, and checks the source and event orders at repeated targets.
The check includes the one-block case and wraparound. Its scope is the
ordering assertions. The relative mesh and framed isotopy are the
geometric argument above.

```sh
python3 -B worklogs/verify_radial_offset_routes.py
```

The default run passes 72,486 inputs, including 70,144 wrapped inputs and
71,174 inputs with repeated destinations. It also checks the active-list
restriction used in the sparse construction and the exact class-rotation
and individual-winding formulas (10)--(11), using two cut bars on every
input.

The existing
[literal word and packet verifier](verify_cyclic_offset_cover_records.py)
checks the actual base-word action and the anonymous inverse, including
even \(h\), \(q=h\), repeated destinations and reversal. Its command is

```sh
python3 -B worklogs/verify_cyclic_offset_cover_records.py
```

The dense bound improves the previously stated material cost of the actual
lift from \(O(hq)\) to \(O(h\log(q+1))\). The source has
logarithmic cardinality \(\Theta(h\log q)\), so this alone does not establish
superexponential sphere growth.
