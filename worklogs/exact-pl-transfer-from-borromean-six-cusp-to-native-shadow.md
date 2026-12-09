# Exact marked PL transfer from the six-cusp Borromean block

The fixed six-cusp partial filling in
[the exact cover and slope audit](exact-borromean-441-cover-and-rectangle-slope-transfer.md)
is PL homeomorphic to the native two-chamber fundamental shadow block,
with every retained source meridian sent, up to sign, to a native meridian
\(\beta\). The assertion is a **marked PL comparison**, not a conclusion
from equal numerical volume.

The reproducible checker is
[verify_native_two_chamber_shadow_target.py](verify_native_two_chamber_shadow_target.py).
Its current successful certificate is
[native-two-chamber-shadow-transfer-certificate.json](native-two-chamber-shadow-transfer-certificate.json).
The certificate records the complete final source and target affine face
tables, the source peripheral normal chains, the target integer graph
cocycle, and one explicit tetrahedron/corner map. The source-to-final
retriangulation uses the checked PL moves discussed below.

## Native target and meridians

Take four octahedra, indexed by a chamber bit and a doubling bit. Identify
an octahedron's six ideal vertices with the six edges of an abstract
tetrahedron. A triangular face is either the three edges through one
tetrahedron vertex, or the three edges of one tetrahedron face. Across
the first kind toggle the doubling bit; across the second kind toggle
the chamber bit. Match every edge-name literally. Subdividing each
octahedron along its \(01\)--\(23\) diagonal gives the explicit 16-tetrahedron
table in the checker. This is the native doubled two-chamber block.

The dual graph has two vertices joined by four edges. Give one edge
weight zero and the other three the standard basis of \(\mathbb Z^3\).
Across chamber-changing faces use these weights with the appropriate
sign; all internal subdivision and doubling faces have weight zero.
The checker verifies antisymmetry across every facet pairing and zero
sum around every tetrahedron-edge circuit. Thus these are three
literal closed integral face cocycles.

Pairing the cusp's two marked normal curves with these cocycles gives
the six pairs printed in the certificate. Each pair has rank one,
and its primitive kernel is exactly the meridian of the native drilled
curve. The other direction follows the nonzero dual graph edge-cycle.
In the checker's target basis the six primitive kernels are

    (0,1), (1,-1), (1,0), (1,-1), (1,0), (1,-1).

This identifies the slopes geometrically through the drilled block,
not merely as unspecified null-homologous curves in the exterior.

## Source marking custody

The source is the degree-16 cover and specified 18-cusp partial filling
constructed in the linked cover audit. The six survivor indices are
\([8,16,18,19,20,22]\), named
\([r_{00},r_{20},r_{22},r_{23},r_{30},r_{32}]\).
Their inherited meridian slopes are \((1,0)\), up to reversal.

The cover audit checks this on actual lifted normal chains and audits
the permanent-filling implementation: subdivide copies peripheral
chains; close_cusps keeps surviving cusp-list order;
remove_finite_vertices preserves known curves. A separate regression
tags the survivors with six distinct slope pairs and verifies their
unchanged order and coordinates after filling the other 18 cusps.
No shortest-curve reset is used.

## Why the preliminary numerical routine is a PL operation

The checker calls C.canonize() on the six-cusp source, solely to find a
more convenient triangulation. **Its claim of geometric canonicity is
not used.** It then compares the resulting 16-tetrahedron table directly
with the explicit target; neither side undergoes a canonical
retriangulation.

For the audited SnapPy 3.3.2 source:

* cython/core/manifold.pyx, lines 146--168, calls proto_canonize
  on the existing marked triangulation. The wrapper itself warns that
  rounding can affect geometric canonicity.
* kernel/kernel_code/canonize_part_1.c runs cancellation, 3--2, and
  2--3 moves; a restart uses the same topological simplification and
  randomization moves. Numerical tilts decide **which** move to try.
* kernel/kernel_code/simplify_triangulation.c, lines 25--46, states
  the local move interface: a topological or geometric obstruction
  returns failure without mutation. The 2--3 move requires distinct
  tetrahedra; the 3--2 move requires a genuine three-tetrahedron edge
  star. The degree-two cancellation has its separate annulus/Möbius
  obstruction checks, described at lines 688--704.
* The same file explicitly transports the integer peripheral chains:
  cancellation at lines 869--899, 3--2 at 1349--1364, and 2--3 at
  1804--1827. These copy exterior normal flows and solve the interior
  conservation equations by integer operations. They do not choose a
  new peripheral basis.

Consequently every completed move preserves PL type and the peripheral
marking, irrespective of the accuracy of the numerical heuristic that
selected it. The source header of canonize_part_1.c explicitly
distinguishes its topology guarantee from termination/geometric issues.
The comparison does not require an interval-certified hyperbolic
structure or an exact tilt test.

The software trust here is the stated local PL-move implementation and
its exact curve transport, as for the permanent filling. This is not a
claim of formal verification of the C kernel. A move-by-move exported
Pachner trace is not currently part of this certificate.

## Independent affine map and normal-chain verification

Starting with each of the \(16\cdot24\) possible images of source
tetrahedron zero and its four corners, the checker propagates across
every face pairing. In notation \(p\) for a source gluing, \(q\) for
the target gluing and \(r_t\) for the current corner map, the next
corner map is
\[
 r_{t'}=q\,r_t\,p^{-1}.
\]
It rejects any inconsistent or nonbijective propagation. There are
64 literal face-table isomorphisms.

For each surviving map, push the source normal meridian and longitude
flows through its literal corner permutations and evaluate the target
\(\mathbb Z^3\) cocycle. Exactly 32 maps send all six source meridians
to zero while sending their complementary longitudes nontrivially.
Since a PL homeomorphism sends a primitive peripheral slope to a
primitive slope and the target kernel has rank one, each source
meridian maps to the corresponding \(\pm\beta\).

The independent propagation uses no SnapPy isometry/cusp-map routine,
no shapes, and no tilts. Its counts agree with the library's direct
combinatorial maps and integral cusp matrices. The separate
[81-diagonal verifier](verify_native_octahedron_diagonal_choices.py)
independently reproduces 64/32 for each of the three uniform diagonal
choices.

When --candidate is supplied, any missing or inconsistent map, any
missing marked match, or any exception exits nonzero. A negative
regression replacing just one source meridian by \(\mu+\lambda\)
retains the unmarked homeomorphism but fails the marked assertion
and exits 1.

## Scope for the all-size transfer

The homeomorphism extends over filling all six meridians, giving a
homeomorphism of the restored \(\#^3(S^2\times S^1)\) blocks. Hence it
induces some automorphism of \(F_3\). No individual portal generator
needs to be fixed: precomposition by this one automorphism is a
bijection on finite transitive actions and their conjugacy classes.
The fixed marked homeomorphism therefore lifts to every corresponding
finite cover with linear geometric cost.

The remaining counting problem is to prove that superexponentially many
of those actions give the sphere certificate. This base transfer alone
does not establish that entropy claim.
