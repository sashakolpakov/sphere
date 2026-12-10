# Detecting chords in two- and three-sheet sphere covers

An unlink and one distinguished unknot give a basis-free covering test for
the intersection graph of a registered chord matching. The construction
has linear size in the supplied matching-ball mesh. Its inverse uses
only the link, without the spanning disks, meridian names or a chosen
sheet numbering.

Consequently these sparse covering tests are universal for sphere
counting up to linear size and exponential marking ambiguity. This is a
transfer theorem. It does not supply inexpensive realizations of
arbitrary chord matchings.

## The link and its disk witness

Let
\[
                 K\sqcup U_1\sqcup\cdots\sqcup U_m\subset S^3
\]
be an embedded link. Suppose the \(U_i\) bound mutually disjoint
embedded disks \(D_i\), and \(K\) meets each disk transversely in
exactly two points. Read these points around \(K\). The two points on
\(D_i\) are the ends of chord \(i\). Write \(A\) for the symmetric
zero-diagonal matrix over \(\mathbb F_2\) whose \(ij\) entry is one
when the two chords alternate.

The construction below makes \(K\) an unknot. The local covering
identities do not need that additional condition. They use the unlink
condition on the branch components and the two-intersection disk
witness. The algebraic linking number of \(K\) with each \(U_i\) is
even. The two intersection signs may be opposite or equal.

## The canonical three-sheet test

For distinct \(i,j\), forget every branch component except
\(U_i,U_j\). There is a unique connected three-sheet simple branched
cover of this two-component unlink, up to isomorphism over the base.
Its total space is \(S^3\). Let \(c_{ij}\) be the number of connected
components in the complete preimage of \(K\). Then
\[
                    c_{ij}=3-2A_{ij}.                 \tag{1}
\]

To prove uniqueness, use the free meridians of the two-component unlink
as a temporary basis. Their images must be transpositions in \(S_3\).
Connectedness forces the transpositions to be distinct. All ordered
pairs of distinct transpositions are simultaneously conjugate. This
proves uniqueness without retaining that temporary basis. The two
transpositions are the edges of a tree on three sheets. The unlink
cover is the double of the corresponding tree-branched ball and is
therefore a sphere. The same disk-cover argument is recorded in
[the tree-branched sphere construction](one-probe-knot-for-tree-branched-sphere-covers.md#reading-the-assignment-upstairs).

Cutting along \(D_i,D_j\) computes the monodromy of \(K\). Call the
two transpositions \(a,b\). Their inverses equal themselves, so the
intersection signs disappear. Up to cyclic rotation, the remaining
four-letter word is \(aabb\) in the nonalternating case and \(abab\)
in the alternating case. The first is the identity, and the second is
a three-cycle. Components of the lifted loop are the cycles of its
monodromy permutation. This proves (1).

Thus the Boolean rule

> Join \(U_i\) to \(U_j\) exactly when \(K\) has a connected complete
> preimage in their connected three-sheet simple sphere cover.

recovers the unlabelled chord-intersection graph from the link alone.
There is no choice of meridian accesses, disk witness, orientation or
sheet names in the rule. Extra knotting of \(K\) and its arcs does not
alter the proof.

## A canonical two-sheet test reads one row

Fix \(i\), and take the double cover of \(S^3\) branched over
\(U_i\). This is \(S^3\), since \(U_i\) is an unknot. The complete
preimage of \(K\) consists of two components, denoted temporarily by
\(K^0,K^1\). For every \(j\ne i\), the complete preimage of
\(U_j\) consists of two components \(U_j^0,U_j^1\). For every choice
of the two superscripts,
\[
       \operatorname{lk}(K^\epsilon,U_j^\eta)
                     \equiv A_{ij}\pmod2.              \tag{2}
\]

Indeed, construct the double cover by cutting on \(D_i\). The disk
\(D_j\), which is disjoint from \(D_i\), has two disjoint disk lifts.
Following one lift of \(K\) switches sheets at each of the two
\(D_i\)-intersections. The two \(D_j\)-intersections therefore occur
on different disk lifts exactly when one lies on each of the two arcs
of \(K\setminus D_i\). This is precisely alternation. Counting
intersections with a disk lift modulo two gives (2). In the
nonalternating case one disk lift receives both intersections and the
other receives none.

The row is indexed by the original components \(U_j\), through the
canonical covering projection. A bare collection of lifted components
without their projection is not asserted to retain that indexing.
Exchanging either pair of lifts leaves the parity in (2) unchanged.
For a material cover, the deck involution can also be retained by one
ordered tetrahedron image, giving only linearly many choices in the
size of the connected table.

Both (1) and (2) concern fixed-degree covers. A fixed subdivision of a
material edge link supplies the standard local branch charts, after
which either complete cover has \(O(N)\) tetrahedra for a base with
\(N\) tetrahedra. Reading all pair tests as invariants of one link
does not require retaining all their covers simultaneously. No linear
bound for the disjoint union of all pair covers is claimed.

## The actual linear insertion from a matching ball

Suppose a triangulated ball of size \(T\) carries \(m\) mutually
disjoint proper arcs with distinct endpoints on a registered boundary
rim \(C\). Their actual edge paths, endpoint charts and rim are part
of the supplied mesh. The arcs may be knotted. Double the ball and use
the rim as \(K\). It is an unknot because it lies on the common
boundary sphere.

Take a private ribbon disk about each proper arc. Near its endpoints,
extend the ribbon slightly across the boundary sphere into the other
ball. A constant local rectangular patch makes the old rim pass
transversely through the interior of the extended disk at its endpoint
station. The boundary of that disk stays disjoint from the rim. These
patches occupy disjoint station neighbourhoods. Elsewhere the disks
stay in disjoint regular tubes about the original proper arcs.

Call the resulting disks \(D_i\) and their boundaries \(U_i\). They
are mutually disjoint embedded disks, so the \(U_i\) form an unlink.
Each disk meets \(K\) at exactly its two original stations. The
ordering and matching of those intersections are therefore the
supplied ones. Knotting of the core arcs creates no obstruction to a
ribbon disk: the ribbon runs out and back along the same private arc
tube.

One derived refinement of the old arc, rim and endpoint charts, followed
by bounded local ribbon templates, makes the disks and their boundary
link material at total cost
\[
                            O(T+m).                    \tag{3}
\]
Every old incidence is used boundedly many times. The construction
does not sort endpoints or copy a long common route once per arc.
The disks are proof witnesses and may be forgotten after marking the
link.

## Sphere-count equivalence

Let \(S_{\le n}\) count unlabelled generalized sphere triangulations
with at most \(n\) tetrahedra. Let \(Q(N)\) count unlabelled graph
types obtained by rule (1) from edge links in spheres of size at most
\(N\), with \(K\) distinguished, \(K\) an unknot, and the
two-intersection disjoint-disk witness stated above. The disks are not
part of the counted record. There are absolute constants \(C,c\) such
that
\[
        Q(N)\le e^{cN}S_{\le N},\qquad
        S_{\le n}\le e^{cn}Q(Cn).                     \tag{4}
\]

For the first inequality, give edges the three roles unused, \(K\),
and \(\bigcup_iU_i\). A table of size \(j\) has at most \(6j\)
physical edges and at most \(3^{6j}\) such assignments. Discard those
which do not form a valid link with the required witness. Every accepted
assignment gives one graph by the basis-free rule. No component names
or spanning-disk choices are charged.

For the second inequality, use the existing
[sphere-to-Euler-matching construction and intrinsic guard gadget](guarded-circle-graphs-recover-linear-cost-sphere-matchings.md).
A sphere with \(s\) tetrahedra gives a registered matching ball of
linear size. Its guarded chord-intersection graph has \(11s\)
vertices and determines the original matching up to dihedral symmetry.
The matching determines the dual graph, with at most \(864^s\)
possible original face tables under the stated flag convention. Apply
(3) to the guarded matching. Rule (1) recovers exactly its guarded
graph. Its number of vertices also recovers \(s\), so summing over
\(s\le n\) preserves (4) after enlarging the absolute constants.

In particular, the new sparse test has the same counting universality
as the existing
[linking-parity transfer through the rim-branched double cover](guarded-circle-graphs-recover-linear-cost-sphere-matchings.md#independent-audit-of-the-branched-cover-parity-transfer).
Here the branch components themselves form an unlink and the readout
uses connectedness in a canonical three-sheet cover. These are
different topological witnesses for the same guarded matching source.
Neither transfer supplies a superexponential lower bound without a
new inexpensive family of input matchings or link witnesses.

## An optional disk-chart-dependent rank identity

Retain the chosen disjoint disk chart and choose \(s\) of its branch
components. Assign their meridians the star transpositions
\((0,1),\ldots,(0,s)\) on \(s+1\) sheets. This gives another sphere
cover, with
\[
       \#\pi_0(\widetilde K)
                    =s+1-\operatorname{rank}_{\mathbb F_2}(A_S).       \tag{5}
\]

For a proof, realize the double-occurrence monodromy word by an
orientable ribbon surface with \(s+1\) sheet disks and two bands from
the central disk to each leaf disk. Contract one band to each leaf.
The result is the usual one-disk chord ribbon surface, with its feet
in the original cyclic order. Its first homology has the chord cores
as a basis and mod-two intersection matrix \(A_S\). If the genus is
\(g\) and the number of boundary components is \(b\), then
\(\operatorname{rank} A_S=2g\) and \(b=s+1-2g\). The boundary
components are the cycles of the star-word monodromy, proving (5).

For \(s\ge3\), this star assignment uses the cut chart and is not
asserted to be the unique cover of the bare unlink. It is not needed
for the basis-free definition of \(Q(N)\).

An independent standard-library check enumerated every chord matching
through six chords. All \(11{,}464\) cases satisfied (5) by comparing
literal star-permutation cycle counts with binary matrix ranks. The
two- and three-sheet identities also have the direct all-size proofs
above. The general forest test also has a [reproducible verifier](verify_tree_cover_probe_rank.py).
