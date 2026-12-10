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
restriction used in the sparse construction.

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
