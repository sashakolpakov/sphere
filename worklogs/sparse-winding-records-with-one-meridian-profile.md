# Sparse winding records with one meridian profile

There is an explicit fixed-profile subfamily of the cyclic-offset sphere
covers whose sparse records have at least

\[
 \frac{t}{t+1}\frac{(tk)!}{(t!)^k}\frac1{2tk}
 \tag{1}
\]

different anonymous spatial graphs, for every \(k\ge3\) and \(t\ge1\).
All the covers have full symmetric monodromy and a single full old return.
The same sparse linking records have an **alternative** sphere realization
with \(O(tk\log k)\) tetrahedra. This realization need not be isotopic to
the actual lifted graph and does not retain the covering projection.
Its cost is still comparable to the logarithm of (1); no superexponential
sphere lower bound is asserted.

The construction also gives an aggregate way to install integer graph
cohomology without paying the lengths of fundamental cycles.

## One explicit meridian profile

Put \(b=tk\) and \(h=bk\). In the
[successor-block source](cyclic-offset-and-reversible-birth-clocks-in-sphere-covers.md),
let block \(i\) send rank \(u\) to rank \(u+d_i\pmod k\) in block
\(i+1\). Thus \(0\le d_i<k\). The offset word on the old \(h\) sites is,
inside a block of digit \(r>0\),

\[
             (k+r)^{k-r}\,r^r;
\]

a zero-digit block contributes \(k^k\). Exponents here denote repeated
letters, not powers of a permutation.

Start with \(t\) copies of every digit. Define

\[
 a=\left(1-\frac{tk(k-1)}2\right)\bmod k,
 \qquad n_0=t-1,\quad n_a=t+1,\quad n_r=t\ (r\notin\{0,a\}).
 \tag{2}
\]

The residue \(a\) is nonzero. It is \(1\) when \(k\) is odd or \(t\)
is even, and \(k/2+1\) otherwise. Every word with histogram (2) has
\(\sum_i d_i\equiv1\pmod k\). Its old return is therefore one
\(h\)-cycle: the first return to a block is translation by one on its
\(k\) ranks. The number of named digit words is exactly

\[
 M_{t,k}=\frac{b!}{(t-1)!(t+1)!(t!)^{k-2}}
        =\frac{t}{t+1}\frac{(tk)!}{(t!)^k}.
 \tag{3}
\]

The corresponding old offset word is aperiodic for **every** ordering of
this histogram. For each \(r>0\), the high colour \(k+r\) has precisely
\(n_r\) cyclic runs, each of length \(k-r\). The low-colour suffix of
length \(r\) prevents two such runs from merging. Choose
\(r\in\{1,\ldots,k-1\}\setminus\{a\}\), which is possible because
\(k\ge3\). A proper cyclic repetition number would divide the numbers
of proper runs of both colours \(k+r\) and \(k+a\), namely \(t\) and
\(t+1\). This is impossible. The
[aperiodicity criterion](symmetric-monodromy-and-expansion-in-the-offset-clock.md)
therefore gives branch image \(S_{3h}\).

All branch meridians have fixed cycle type throughout this family.
Besides the fixed clock and guard types, the colour involutions have
the following numbers of transpositions:

\[
 |s^{-1}(r)|=r n_r,\qquad
 |s^{-1}(k+r)|=(k-r)n_r\quad(1\le r<k),\qquad
 |s^{-1}(k)|=k n_0.
 \tag{4}
\]

Every other sheet is fixed by the relevant involution. At \(t=1\), the
zero-digit class is absent; the corresponding empty meridian action is
allowed in the unlink-cover model. Formula (3) counts named inputs,
not distinct abstract copies of the same symmetric group.

## A single unknot recording a graph cohomology class

Suppose an actual triangulated \(S^3\) of size \(N\) carries a finite
oriented graph \(G\) as a material subcomplex. Assign integers \(n_e\)
to its oriented edges. There is another sphere chart carrying the same
abstract graph, unchanged outside private edge-interval balls, and an
unknot \(Z\) disjoint from it, such that every integral graph cycle
\(\gamma\) satisfies

\[
 \operatorname{lk}(Z,\gamma)=\sum_e n_e[\gamma:e],\qquad
 N'=O\left(N+\sum_{e:n_e\ne0}(1+\log(1+|n_e|))\right).
 \tag{5}
\]

The constants are absolute. In particular, one may set the cochain to
zero on a chosen spanning forest. Its remaining values are then read
from the associated fundamental cycles without constructing long
material routes along those cycles. An arbitrary cochain is visible
only through its cohomology class; exact vertex potentials are not
additional recorded information.

For the proof use the
[binary two-unknot winding gadget](binary-gap-linking-registers-via-torus-patterns.md).
For \(w\ne0\) it supplies unknots \(J,M\) with linking \(w\), in
\(O(1+\log(1+|w|))\) cells; reverse an orientation for a negative value.
Expose a short arc of \(M\) by the paid dual-path hairpin from that
construction. Delete a small ball meeting only that arc. The remaining
ball contains \(J\) and one proper data arc. It is an actual relative
interval gadget, not a full high-linking cuff on a sphere. The data arc
is unknotted when \(J\) is ignored: its closure with the trivial missing
arc is the unknot \(M\). A short attaching arc of \(J\) can likewise
be exposed in a boundary collar with a linear-cost hairpin.

Insert this gadget into a private ball about an interior point of edge
\(e\). All such balls are disjoint. Preparing their old interfaces
costs \(O(N)\) in total, since the sum of tetrahedral edge incidences is
\(6N\). Finite relative collars match the new ball boundaries. A closed
graph cycle visits the proper data arc with algebraic multiplicity
\([\gamma:e]\); the private axis \(J_e\) therefore pairs with it by
\(n_e[\gamma:e]\). All other graph edges miss this gadget ball.

Join the private axes by standard connected-sum bands outside their
balls, avoiding the graph. Route the bands on a bounded-degree dual
spanning tree and merge subtrees as they meet. There is only a bounded
number of tracks on each tree edge; no order of the terminal axes is
prescribed. The whole tree frontier is paid once, at the size of the
assembled chart. This is the same aggregate construction as the
[observer disk-band trees](anonymous-linking-readout-of-the-offset-clock.md#three-intrinsic-observers).
The private axes are a split unlink. Their spanning disks in the gadget
balls, together with the outside tree bands, give an embedded disk, so
the resulting \(Z\) is an unknot. These disks may intersect \(G\);
they are topology witnesses, not requested disjointness certificates.
Band sum in the complement of \(G\) adds the corresponding homology
classes, proving (5). For the zero cochain use a split unknot.

The interval substitutions also preserve the original spatial graph
up to ambient isotopy when the new observer is ignored. No claim is
made to preserve all its old interior simplices.

## The sparse necklace at logarithmic cost per digit

Keep only the rank-zero guard of each block. Write its endpoints as
\(a_i,b_i\), with indices modulo \(b\). Along \(K\) their cyclic order is

\[
       \ldots,a_i,b_{i-1},a_{i+1},b_i,a_{i+2},\ldots .
\]

The guard joins \(a_i\) to \(b_i\). This fixed abstract graph has an
\(O(b)\)-cell sphere host with \(K\) unknotted: put the rim in a fixed
necklace, and route each guard beside its three-edge rim interval.
Only boundedly many guards use any local necklace box.

Orient the rim forward and assign cochain weights

\[
 \begin{aligned}
 a_i\longrightarrow b_{i-1}:&\quad U_i=3d_{i-1}+1,\\
 b_{i-1}\longrightarrow a_{i+1}:&\quad V_i=3k-U_i,
 \end{aligned}
 \tag{6}
\]

and weight zero on every guard. Apply (5). Since
\(1\le U_i\le3k-2\) and \(2\le V_i\le3k-1\), the total mesh is
\(O(b\log k)\). Both \(K\) and \(Z\) are unknots. Equivalently, one
can start with a split two-strand necklace and insert the punctured
two-unknot gadgets into its \(2b\) local two-strand boxes, leaving all
guards outside the boxes. This uses short arc ports, never full
high-linking sphere cuffs.

The full rim has linking \(3bk\) with \(Z\). The forward interval
from \(a_i\) to \(b_i\), closed by its guard, has linking

\[
 U_i+V_i+U_{i+1}=3k+3d_i+1.
 \tag{7}
\]

Its complementary interval has linking \(3bk-3k-3d_i-1\). These are
exactly the two sparse winding values in the
[actual lifted record](radial-braid-mesh-for-the-actual-offset-lift.md#reading-an-individual-offset-from-the-braid-axis).

This is an anonymous inverse. The graph has one separate circle
component, \(Z\). In the other component, \(K\) is the unique simple
cycle maximizing absolute linking with \(Z\): every rim edge in (6)
has positive weight, guards have zero weight, and every other simple
cycle omits a rim edge. After recovering \(K\), the remaining edges
are the guards. Read their number \(b\), then
\(k=|\operatorname{lk}(Z,K)|/(3b)\). For each guard, the complementary
absolute linking values are \(1\) and \(2\) modulo three. The first
selects (7), and hence determines
\(d_i=(|\operatorname{lk}|-1)/3-k\). An orientation of \(K\) and one
starting source endpoint give at most \(2b\) readings. This proves (1)
without individual station names or edge roles.

The new chart matches these graph and linking invariants. Matching them
does not prove isotopy to the actual offset lift, preservation of its
other link data, or retention of its meridian profile as a covering
structure. The original covers certify the fixed-profile source; (5)--(7)
give an alternative sphere realization of its sparse readout.

## Shared coefficients, with prepared ports

There is a useful fixed-rank variant of (5). Fix \(r\) and a bound \(A\).
For cochains \(a^{(1)},\ldots,a^{(r)}\) with
\(|a_e^{(j)}|\le A\), one can record
\(\sum_j c_j a^{(j)}\) by an unknot at cost

\[
             O_{r,A}(N)+O\left(\sum_j\log(2+|c_j|)\right).
 \tag{8}
\]

First build \(r\) disjoint observer disks from local meridian disks and
parallel dual-tree band systems, with signed intersections prescribed by
the bounded cochains. They give an unlink with material zero-framed
tubes. Prepare standard connected-sum bands between these components,
with one or two reserved attaching-arc feet per component. Substitute
the unknotted winding-\(c_j\) pattern in its tube, using the actual
preferred peripheral chart and attaching-arc port from the binary
gadget. Linking with every outside graph cycle is multiplied by
\(c_j\). The retained standard bands then sum the coordinates and
preserve the unknot, as in the relative band-tree proof for the
[binary-gap register](binary-gap-linking-registers-via-torus-patterns.md).

Thus a large coefficient shared by many edges need only be built once.
The preparation is essential: a bare material unknot does not by itself
supply a short preferred framing or an arbitrary collection of ports.
For growing \(r\), the parallel tree tracks must be charged; (8) has
no uniform constant in \(r\). With fixed \(r,A\), the possible bounded
support cochains contribute only \(\exp(O_{r,A}(N))\) choices.

## Quantitative scope and checks

Uniformly for \(t\ge1\), Stirling's bounds and \(\log(t+1)\le t\) give
\(\log M_{t,k}=b\log k-O(b)\). The \(2b\) inverse ambiguity is small,
but the new \(O(b\log k)\) host remains at that same entropy scale.
A superexponential consequence still requires a further geometric
saving for an unbounded alphabet.

An independent temporary standard-library check verified (2)--(4),
the nonzero residue, the run-count gcd and the exact multinomial
identity for all \(3\le k\le64\), \(1\le t\le40\): 2,480 parameter
pairs. This is finite arithmetic validation, not native recognition of
the new assembled sphere charts. A second temporary check enumerated all
5,955 fixed-profile words at \((k,t)=(3,1),(4,1),(5,1),(6,1),(7,1),
(3,2),(4,2),(3,3)\). It checked the literal offset runs, absence of a
proper cyclic period, the full old return, and both necklace winding
formulas. All local Markdown targets were also checked.
The all-size geometric arguments above use the existing relative binary
gadgets and disk-band tree constructions.

## Genus-one knots recording an individual winding

For every integer \(w\ge1\), the binary gadget also gives an ordinary
knot \(Q_w\) in an \(O(1+\log(1+w))\)-tetrahedron sphere, with a
material genus-one Seifert surface and Alexander polynomial

\[
 \Delta_{Q_w}(t)
   =-[w-(w+1)t][w+1-wt]
   =-w(w+1)t^2+[2w(w+1)+1]t-w(w+1).
 \tag{9}
\]

This polynomial determines \(w\). The construction does not require
finding a preferred zero framing for both gadget components.

Start with the binary pair \(J,M\), oriented so that
\(\operatorname{lk}(J,M)=w\). Its size is
\(L=O(1+\log(1+w))\). The deepest-core end chart supplies an actual
meridian and preferred zero longitude for \(J\), as in the
[binary pattern construction](binary-gap-linking-registers-via-torus-patterns.md#a-short-unknotted-pattern-with-arbitrary-winding).
Give \(M\) any material normal ribbon, with integer framing \(b\).
Its value will disappear from (9).

Here both strand ports are prepared geometrically. Choose a small
transverse disk at a short interval of each component. Join the disks
by a ribbon along an embedded dual path whose interior misses the
link. The disk orientations and the band are chosen so that both
components cross the resulting disk positively. A bounded refinement
meshes its boundary collar and its product neighbourhood in \(O(L)\)
cells. This is the paid two-component version of the dual-path
hairpin: carry the supplied zero push-off of \(J\) along its parallel
track and retain the chosen ribbon of \(M\). The product neighbourhood
is a ball containing two trivial through-arcs. Its complementary ball
contains a pure framed two-strand tangle. The two end disks have the
same two-site order, and closure through the removed ball recovers
\(J,M\) with their original framings and linking number. Relative disk
collars reconcile these charts with fixed two-site banks at \(O(L)\)
cost.

Thicken the two tangle strands to bands and apply the fixed
disk-with-two-bands closure, with alternating feet. Choose its clasp
sign so that, in the oriented band-core basis, the Seifert matrix is

\[
                  V=\begin{pmatrix}0&w\\w+1&b\end{pmatrix}.
 \tag{10}
\]

The first diagonal entry is the transported zero framing of \(J\).
One off-diagonal entry is the linking number of the two framed
closures. Their difference is the intersection number of the two
band-core curves, fixed here by the positive clasp convention.
This is the standard spine-tangle formula
\(V=\left(\begin{smallmatrix}n&\ell\\\ell\mathbin{\pm}1&m\end{smallmatrix}\right)\).
[Ito, p. 3](https://www.ams.org/proc/2022-150-02/S0002-9939-2021-15654-2/S0002-9939-2021-15654-2.pdf#page=3).
The closure has a fixed four-end chart, and the two normal ribbons
have bounded width along the supplied strands. The whole sphere,
surface and boundary knot therefore retain size \(O(L)\).

Taking \(\det(V-tV^{\mathsf T})\) proves (9), independently of \(b\).
Its value at \(t=1\) is one. Its two rational roots are
\(w/(w+1)\) and \((w+1)/w\), so the unique root \(r\) in \((0,1)\)
recovers \(w=r/(1-r)\). Its degree is two. Since the degree of a knot's
Alexander polynomial is at most twice its Seifert genus, the displayed
genus-one surface is minimal. Reversing knot orientation or mirroring
does not change this polynomial readout.

For a list of positive weights, put these knots in split balls
and take their connected sum using short arc ports. Preparing a port
in each supplied chart and installing the fixed sum neck costs its
chart size once. The resulting single knot has

\[
 \Delta(t)=\prod_{i=1}^{n}\Delta_{Q_{w_i}}(t),\qquad
 N=O\!\left(n+\sum_{i=1}^{n}\log(1+w_i)\right).
 \tag{11}
\]

Its roots in \((0,1)\), with multiplicity, recover the unordered
weight list. Its constructed Seifert surface has genus \(n\), and
the degree \(2n\) proves that this genus is exact.

In particular take \(w_i=i+(n+1)\pi(i)\), \(1\le i\le n\), for
\(\pi\in S_n\). The weights are distinct and at most \(n^2+2n\).
Their residues modulo \(n+1\) recover \(i\), and their quotients
recover \(\pi(i)\). Thus (11) gives \(n!\) distinct Alexander
polynomials of genus-\(n\) knots at \(O(n\log(n+1))\) sphere size.
Only the boundary knot needs to be retained for this inverse.
The logarithm of this count remains comparable to the proved mesh
cost. A superexponential sphere bound requires a further size saving.

A finite arithmetic check verified the factorization, normalization and
determinant \(|\Delta_{Q_w}(-1)|=(2w+1)^2\) for \(1\le w\le99\).
