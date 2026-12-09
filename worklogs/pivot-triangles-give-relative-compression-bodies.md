# Pivot triangles give actual relative compression bodies

Use the notation of
[the cubic edge-triple model](cubic-plane-edge-triples-and-the-sphere-group.md).
The first map \(G=(A,U)\) is connected and planar. Its edge set is
partitioned into path packets and cycle packets by the alternating
\(U,T\) components, and \(C=UT\). The second map \(K=(A^{-1},C)\)
is connected, but is allowed to have arbitrary genus \(h\).

Assume there are \(r\) cycle packets and distinct faces
\(f_1,\ldots,f_r\) of \(G\), such that the boundary walk of \(f_i\)
uses exactly one edge occurrence of cycle packet \(i\) and no edge
occurrence of any other cycle packet. All its remaining edge
occurrences belong to path packets. This is a geometric occurrence
condition, not a condition after free reduction.

Then the four-coloured table \((I,A,U,C)\), with its vertex
neighbourhoods truncated, is a compression body up to spherical
punctures, after filling the already spherical vertex links on the
packet side and the \(G\) side. Its positive boundary is the actual
surface \(K\). Consequently it admits a topological completion to
\(S^3\) by attaching handlebodies to its remaining vertex links.
The assertion does not give a bound for triangulating those fillings.

## The relative handlebody and its physical disks

Use colours \(0,1,2,3\) for \(I,A,U,C\), respectively. In every
tetrahedron the level

\[
                    t_1+t_2=\tfrac12
\]

is the usual jacket quadrilateral separating the primal edge \(12\)
from the primal edge \(03\). These quadrilaterals glue to an embedded
closed surface \(\Sigma\). The \(12\) side is the regular
neighbourhood of the primal \(12\) graph, with the vertex links
retained as negative boundary where necessary.

There is one primal colour-2 vertex, whose link is \(K\).
There is one primal colour-1 vertex for every packet. Each of those
links is a sphere: the \((I,U,C)\) component of a path is the capped
disk obtained from one boundary circle, whereas the component of a
cycle is the capped annulus obtained from two boundary circles.
Equivalently, for a packet of \(\ell\) edges the return-cycle counts
are \((\ell,\ell+1,1)\) for a path and \((\ell,\ell,2)\) for a
cycle, on \(2\ell\) black sites; both Euler characteristics are two.
These components are connected by construction.

Fill the packet vertex spheres by balls. Each physical \(C\)-cycle
is a primal \(12\) edge and supplies a 1-handle from the \(K\) vertex
collar to its packet ball. A path packet has one such edge. A cycle
packet has two parallel such edges. Cancel the packet balls with the
single edges of path packets and one chosen edge of every cycle
packet. The remaining manifold \(W\) is \(K\times[0,1]\) with
exactly \(r\) 1-handles, one per cycle packet. In particular
\(g(\Sigma)=h+r\).

Retain the co-core \(D_i\) of the unchosen physical \(C\)-edge in
cycle packet \(i\). These disks are pairwise disjoint and cut \(W\)
back to \(K\times[0,1]\). They are a relative complete disk system;
they do not require any choice of a complete meridian system on
\(K\). No normal word cancellation is used in their construction.

## Exact intersections with the facial curves

The opposite primal \(03\) edges supply disjoint 2-handle attaching
curves \(\beta_f\) on \(\Sigma\), one for each \(AU\) return,
equivalently each face \(f\) of \(G\). In a tetrahedron the boundary
of a \(12\) co-core and the boundary of a \(03\) co-core cross once
in its jacket quadrilateral. This is the physical intersection
convention for the following count.

Let \(P_i\) be the positive darts of cycle packet \(i\). Its two
\(C\)-cycles have index sets \(P_i\) and \(UP_i\). A native
\(IC\) circuit has precisely the black and white chambers whose
indices are in its \(C\)-cycle. Meanwhile an \(AU\) circuit has
successive steps

\[
       \text{black }x\longrightarrow\text{white }Ux
       \longrightarrow\text{black }A^{-1}Ux.
\]

If \(x\) is a dart of cycle packet \(i\), exactly one of \(x,Ux\)
lies in \(P_i\), and the other lies in \(UP_i\). Therefore one
edge occurrence in the facial walk crosses each of the two physical
packet co-cores exactly once. Keeping just \(D_i\) gives exactly
one geometric intersection, with the sign specified by the oriented
edge. An edge of another packet misses \(D_i\). Path packets have
no retained co-core. Thus

\[
 |\beta_f\cap\partial D_i|
   =\#\{\text{edge occurrences of packet }i
                         \text{ in the boundary walk of }f\}.
\]

This counts parameter occurrences, including repeated true vertices
or edges. It is unaffected by the cancellations of the packet balls:
the selected co-cores and their boundary curves are transported by
those cancellations. Their simultaneous intersection pattern stays
the same. In particular the pivot hypothesis gives the literal
identity matrix
\[
                 |\beta_{f_i}\cap\partial D_j|=\delta_{ij}.
\]

## Cancelling the added handles and completing to a sphere

Attach the \(r\) 2-handles at \(\beta_{f_i}\) first. They cancel
the \(r\) added 1-handles, leaving \(K\times[0,1]\), relative to
its negative copy of \(K\). This is the ordinary geometric 1/2-handle
cancellation: each attaching circle goes once over its chosen handle
and misses every other chosen handle. The identity intersection
pattern allows the cancellations to be made successively. Other
attaching circles may require slides or become longer; no claim
about their lengths is being made.

The remaining \(AU\) attaching curves are still disjoint curves on
the other boundary copy of \(K\). Attaching their 2-handles and
capping the sphere belonging to the unique colour-3 vertex is a
reverse compression body. Any additional spherical boundary
components may be left as punctures or filled by balls. The other
boundary components are exactly the remaining colour-0 vertex
links. This identifies the actual truncated three-manifold, rather
than just its group or a quotient of its group.

To obtain a sphere completion, fill every negative-boundary
component of this compression body by a handlebody, and fill its
spherical punctures by balls. The result is a handlebody with
boundary \(K\). Glue a complementary handlebody using a standard
Heegaard splitting of \(S^3\). The original truncated table is
therefore an actual embedded submanifold of a sphere. Its original
marked face table survives as a subcomplex after a suitable
subdivision, but the required amount of subdivision is not bounded
by this topological argument.

## The truncated-prism family

For the parent's construction, the \((n-1)\)-prism starts with
\(2n-2\) vertices and \(3n-3\) edges. Truncating \(n+1\) vertices
gives a cubic plane graph with \(4n\) vertices, \(6n\) edges and
\(2n+2\) faces. The \(n+1\) new triangular faces are disjoint in
their edge sets. Reserve two edges of each for path packets, and
make the third a distinct cycle-packet pivot. After erasing another
\(n-5\) ordinary edges, there are \(3n-3\) path edges and
\(2n+2\) ordinary cycle edges. Any partition of the former into
\(n-1\) triples and any distribution of the latter in pairs among
the \(n+1\) pivots meets the geometric pivot hypothesis above.

With fixed local order and orientation conventions this gives
\[
 \frac{(3n-3)!}{6^{n-1}(n-1)!}\,
 \frac{(2n+2)!}{2^{n+1}}
       =\exp\bigl(4n\log n+O(n)\bigr)
\]
distinct named packet partitions, all admitting topological sphere
completions. Their facial packet groups are trivial and hence their
second maps \(K\) are connected. The genus of \(K\), the cost of
its completing handlebodies, and the inverse cost after any proposed
compression remain quantitative obligations.

This is the full leading entropy of unrestricted typed triple
partitions: their total number before bounded orders and signs is
\((6n)!/[6^{2n}(n-1)!(n+1)!]\), whose logarithm is also
\(4n\log n+O(n)\). Thus the trivial packet-group requirement alone
loses no leading factorial entropy in this family.

If \(K\) is planar, each pair of degree-three cycle-packet centres
has distance at most six through its pivot triangle and the two
erased edges. Since \(\Delta(K)\le6\), only constantly many partner
centres are possible for each one. A degree-six path centre has
only three reflection alignments; a paired pair of degree-three
centres has only three reverse cyclic alignments. Hence planar maps
plus these local choices encode only \(\exp(O(n))\) members. The
unrestricted factorial count does not establish a linear-cost sphere
count.
