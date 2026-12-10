# Noncrossing factorization of pure-triple sphere records

On the named contour \(\gamma=(0\,1\,\ldots\,3m-1)\), let \(y\) consist
of \(m\) oriented triples and put \(x=\gamma y^{-1}\), using left
composition. Write \(a_m\) for the number of such \(y\) whose filled
group is trivial, and put \(a_0=1\). The filled group is the sheet
stabilizer modulo the based first returns of \(x,y,[x,y]\).

Draw the triangle of each triple on the circular contour. Join two triples
in their **crossing graph** when two sites of one alternate cyclically
with two of the other. Let \(c_m\) count the successful named records
with connected crossing graph. Then, as formal power series,
\[
 A(z)=\sum_{m\ge0}a_mz^m,\qquad C(t)=\sum_{m\ge1}c_mt^m,\qquad
                      A(z)=1+C\bigl(zA(z)^3\bigr).
\]
The first six connected counts are \(1,1,12,85,1534,18438\).
They give a certified exponential rate greater than \(15.7805\) per
triple. Superexponential growth of the full family is equivalent to
superexponential growth of the crossing-connected sphere records.

## Inserting an interval changes one face pairing

For a sphere record the exponent of \(y\) modulo three vanishes on the
stabilizer, since it vanishes on every return used in filling. Colouring
a sheet by this exponent along a path from zero assigns it its contour
position modulo three. Thus \(x\) preserves each phase and \(y\) advances
it. For any record with this property, use the \(y\)-triples as column
indices. The action of \(x\) on phase \(j\) gives a permutation \(P_j\)
of the columns. The four matchings \(1,P_0,P_1,P_2\) glue \(m\) black to
\(m\) white tetrahedra along the faces of their respective colours,
matching all vertex ranks. This connected table is a manifold away from
its vertices. After contracting the \(y\)-triangles, the \(x\)- and
commutator returns give exactly the six types of bicoloured dual faces.
The group of the vertex truncation is therefore the filled group, and the
record is successful precisely when the table is a triangulation of
\(S^3\). [Four-matching construction and truncation proof](recoverable-mergers-and-the-pure-triple-sphere-fraction.md#the-exact-fraction-in-two-independent-permutations)

Insert the nonempty contour of one phase-compatible record into one gap
of another. Carry both sets of oriented triples along unchanged. Shift
the phase origins of the inserted record so that its first site \(t\)
has the phase of the old successor \(s\) at the gap. Its size is
divisible by three, so all phases agree with the joined contour up to
one common choice of origin. On the disjoint union, the new contour is
\((s\,t)(\gamma_1\sqcup\gamma_2)\). The new horizontal permutation is
therefore \((s\,t)(x_1\sqcup x_2)\). Exactly one nonreference matching
exchanges the two white targets of its selected black faces.

Here this exchange gives a sphere **if and only if both summands give
spheres**, including when the input tables are allowed singular vertices.
To check the reverse direction first, the selected facet in each table
is an embedded triangular disk because its three vertices have distinct ranks
and its three edges have different pairs of ranks. At the three vertices
of that facet, the exchange joins the links of the two corresponding
vertices. In each link the two incident link triangles had met along an
embedded edge with distinct endpoints. Slitting the two surfaces along
their selected edges and joining the two banks crosswise makes their
connected sum. A disk neighbourhood of each selected arc gives this
description also in a generalized face table. All links are closed
orientable surfaces, so at each affected vertex the two genera add.
All other vertex links retain their original surfaces. If the joined
table is a sphere, every link in both summands must therefore have genus
zero, and both summands are closed orientable manifolds.

For manifold summands, slitting along each embedded triangular disk
opens a boundary two-sphere made of its two copies. Within a PL ball
neighbourhood of the disk this is the usual puncture of the manifold.
Exchanging the two face partners glues the two punctures along those
spheres. The joined manifold is consequently the connected sum, with
fundamental group the free product of the two summand groups.
Triviality forces both groups trivial, hence both closed manifolds are
\(S^3\). Conversely the connected sum of two spheres is a sphere.

## Recovering the component and all of its gaps

The sheet sets of different crossing components form a noncrossing
partition. Indeed, the union of the filled contour triangles of one
component is connected, and these unions are disjoint for different
components. Two disjoint connected polygonal sets in a disk cannot
connect alternating pairs of boundary points. A simple arc joining
one pair separates the other pair after a small push of its interior
off the boundary if necessary.

For a nonempty record retain the component containing site zero, with
\(k\) triples. Every other component lies within one of the \(3k\)
ordered gaps between its consecutive sites, including the gap after
the last site. Reading retained sites in contour order recovers the
root component as a named record with its original triple orientations.
Each gap recovers another named record by starting at its first site.
Each nonempty gap has size divisible by three. Deleting the gaps thus
preserves phases on the retained component, and renumbering a gap
changes its phases only by a constant. In particular, factors of a
successful record are phase-compatible.

Reinsert the gap intervals one at a time. The face switch proves that
success is equivalent to success of the component and every gap record.
Conversely, any such choices build one named successful record. The
root component and its gaps recover every choice without a symmetry
factor, even if several gap records agree. This proves the stated
equation with the summand \(c_k z^k A(z)^{3k}\).

## Direct counts and the exponential rate

| Triples \(m\) | All named sphere records \(a_m\) | Crossing-connected \(c_m\) |
| ---: | ---: | ---: |
| 1 | 1 | 1 |
| 2 | 4 | 1 |
| 3 | 33 | 12 |
| 4 | 356 | 85 |
| 5 | 5,082 | 1,534 |
| 6 | 81,108 | 18,438 |

The checker enumerates the two independent phase bijections, tests the
filled group and recognizes distinct small four-coloured tables with
Regina. It computes the crossing graph of each successful cyclic orbit
and weights it by its actual number of contour numberings. Independently,
through five triples it tests all 479 phase-compatible cyclic orbits
with more than one crossing component directly on the native tables,
before any homology sieve. The 268 with exclusively spherical factors
give spheres. Each of the other 211 contains a nonspherical factor and
gives a nonsphere. Run the census with the options
\(\texttt{--pure-census 6 --unmarked-small --check-crossing-factors}\).
[Enumeration, native factor checks and rational certificate](verify_lossless_origami_mergers.py)

Retain only connected types of sizes at most six and write
\[
 B(t)=t+t^2+12t^3+85t^4+1534t^5+18438t^6 .
\]
The generating function for their recursive insertions satisfies
\(A_6=1+B(zA_6^3)\). Its radius is
\[
 R_6=\max_{t\ge0}\frac{t}{(1+B(t))^3}.
\]
Indeed, any finite positive solution gives \(t=zA_6^3\) and therefore
that value of \(z\). Conversely for any \(t>0\), at
\(z=t/(1+B(t))^3\) the iteration starting at \(1\) stays bounded by
\(1+B(t)\). Its coefficients increase to the formal solution, proving
convergence there. The maximum occurs at the unique positive root
\(t_6\) of \(3tB'(t)-B(t)=1\), since the left side has strictly positive
coefficients in positive degrees. With \(l=10081142/10^8\) and
\(h=10081143/10^8\), exact rational arithmetic gives
\[
 3lB'(l)-B(l)<1<3hB'(h)-B(h),\qquad
 \alpha_6=R_6^{-1}\ \ge\ \frac{(1+B(l))^3}{h}
                        \ >\ \frac{157805}{10000}.
\]
Named records concatenate injectively at any prescribed division into
two sizes, preserving both crossing-component lists. Thus both the truncated
and full counts are supermultiplicative, and their exponential rates
exist as limits, with infinity allowed. The full rate is at least
\(\alpha_6\). Forgetting all markings in the direct \(2m\)-tetrahedron
table costs at most \(48m\), giving a per-tetrahedron rate at least
\(\sqrt{\alpha_6}\) along even sizes. [Unmarking bound](recoverable-mergers-and-the-pure-triple-sphere-fraction.md#the-exact-fraction-in-two-independent-permutations)

Finally, let \(R_A,R_C\) be the two full radii. If \(R_C>0\), the analytic
implicit function theorem at \(z=0,A=1\) gives \(R_A>0\).
Conversely, for \(0<z<R_A\) the positive series identity gives
\(R_C\ge zA(z)^3\). Since \(R_A\le R_6<\infty\) and \(A(z)\ge1+z\),
passing to the endpoint yields the strict gap
\[
                  R_C\ \ge\ R_A(1+R_A)^3>R_A \qquad (R_A>0).
\]
Hence the full series has zero radius exactly when its connected
component series has zero radius. The finite census certifies the
displayed positive rate.

## What a size-preserving enrichment would prove

In the four-colour graph, a proper contour interval that is a union of
triples gives a cut of exactly two edges of one nonreference colour.
Indeed, the interval consists of entire columns, so the reference
matching stays inside on both shores. On the contour there is one
entry and one exit from the interval. The vertical permutation
preserves its set of sites, so these two transitions are exactly the
two edges of the horizontal permutations that cross the cut. The two
target sites have the same phase, because the interval has length a
multiple of three. Conversely, on one side of any such two-edge cut,
the reference matching identifies complete columns. The contour enters
and leaves this nonempty proper side exactly once, so its sheets form an
interval. A proper interval of this kind disconnects the crossing graph.
When the crossing graph is disconnected, the component containing zero
has at least one nonempty proper gap of this kind.

Consequently, a construction taking every successful named record of
size \(m\) to a sphere record with no such cut, at size \(m+o(m)\)
with at most \(\exp(o(m))\) preimages per output, would prove
superexponential sphere growth. Indeed, if \(R_A>0\), this recoding
would imply \(1/R_A\le1/R_C\) by counting outputs in that size
window and taking \(m\)-th roots. The strict gap gives the opposite
inequality. The construction of a recoding with this cost remains open.
The [four-colour atomization criterion](sphere-atomization-and-the-strict-radius-gap.md)
treats cuts of all four colours. Here cuts in the reference colour
are allowed, and the full product permutation must stay a single cycle.

The [Euler-tour construction](reference-splices-and-directed-euler-tours.md) retains every directed tour of a sphere atom as a crossing-connected sphere record. For independent exchanges, the [weighted tree identity](reference-face-switches-and-the-sphere-fraction.md) gives the exact successful fraction. The [pointed two-triple insertion](pointed-two-triple-insertions-and-colour-switches.md) retains an indicated second site without an inverse loss. Moving only the attachments onto reference edges of an unchanged host incurs an [exponential loss at sparse fixed density](reference-port-volume-for-pure-triple-spheres.md).
