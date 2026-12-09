# An invariant disk system obstruction for any number of signed copies

Let V be the mod-two homology of a closed genus-g surface, g positive,
with its nonsingular intersection form omega. A connected sum of m
copies with arbitrary orientation signs has homology

    W = V tensor F_2^m,       intersection form = omega tensor dot.

The dot product on the second factor is the usual coordinate dot
product. The signs disappear in characteristic two. Suppose two
handlebodies are glued on the chart. Their meridian kernels K_+, K_-
are the subspaces of boundary homology killed by the two inclusions.
Assume both are invariant under the same group acting diagonally on
the V factors, with V simple over F_2 and End_G(V)=F_2. Then the
resulting closed three-manifold satisfies

    dim H_1(M; F_2) >= 2g,             for every m >= 1.

The assumption holds for the full diagonal symplectic action. It is
a condition on the two meridian kernels, not a consequence of the
signed-copy construction alone.

Indeed W is a direct sum of copies of a simple module and hence every
submodule is a direct sum of simple modules isomorphic to V. Each
equivariant map V -> W is v -> v tensor l, for a scalar coefficient
vector l: every coordinate map is a multiple of the identity by the
endomorphism hypothesis. Thus each invariant kernel has the form
V tensor L. Meridian kernels are isotropic. Taking v,w in V with
omega(v,w)=1 gives l dot l=0 for every l in L. Over F_2 this is
exactly sum_j l_j=0. Both kernels therefore lie in the SAME codimension
2g space, the kernel of the coordinate sum W -> V. The sum induces a
surjection W/(K_++K_-) -> V. Mayer--Vietoris identifies its domain
with H_1(M;F_2), proving the result.

There is a quantitative version for arbitrary kernels. Let C_+ and
C_- denote their largest invariant submodules (the intersection of
all their translates), and d_+,d_- their codimensions within K_+,K_-.
The coordinate-sum images of C_+,C_- vanish by the same argument.
After quotienting V by the two images of K_+,K_-, the coordinate sum
still factors as a surjection from H_1(M;F_2). Consequently

    dim H_1(M;F_2) >= 2g - d_+ - d_-.

A homology sphere requires at least 2g such dimensions across its two
kernels, independently of the number of signed copies. This is a
homological dimension bound. It supplies no tetrahedron cost for
breaking the action in those directions.

For the full symplectic group the module facts also have a direct
proof. Transvections in nonzero vectors and transitivity on such
vectors imply irreducibility. Any commuting endomorphism preserves
each line because it commutes with its transvection, whose difference
from the identity has that line as image. Preserving every line over
F_2 forces the endomorphism to be zero or the identity.

For a connected sum of an even number of copies this includes all
pairs of disk systems defined by integral linear combinations of
matching homology classes across the copies, independently of a
surface basis. It extends the two-copy [diagonal/antidiagonal index
calculation](fast-skew-form-realization-and-packet-basis-obstruction.md)
to arbitrarily many copies and to every pair of invariant meridian
kernels. A successful sphere construction on these copies must break
the common action on at least one kernel. The rooted ribbon chart
contains data capable of breaking it, so the obstruction places no
upper bound on general mirror-bridge sphere extensions.
