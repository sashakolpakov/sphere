# The true lover's tangle is a prime, constant-size Myers template

The additional local condition needed by the central-cover marker
construction follows from the ordinary exterior already proved simple
by Myers. No hyperbolicity assertion about the tangle's own branched
double cover is needed here.

## Simple ordinary exterior implies prime tangle

Let t=t_1 union t_2 be two proper arcs in a ball B, and suppose their
ordinary exterior E is irreducible and boundary-irreducible and every
proper incompressible annulus in E is boundary-parallel. Then (B,t) is a
prime two-string tangle.

First let S be an interior sphere meeting t transversely in two points.
The ball it bounds inside B contains no endpoints of t, so both
intersections lie on one strand and it contains just that subarc.
Delete the two meridional disks from S to obtain a proper annulus
A in E. Its core is homologous to a strand meridian. These meridians
freely generate H_1(E;Z)=Z^2, by the ball/arc-neighbourhood
Mayer--Vietoris calculation. Hence the core is nonzero in H_1(E), and
A cannot have a compressing disk. By hypothesis A is boundary-parallel.

Its two boundary curves cobound the annulus A_0 on the tube around the
intervening subarc. That is the unique annular region between these
curves on the genus-two surface boundary(E); the other complementary
region has positive genus. Thus the parallelism is to A_0. Reattach
the subarc's product neighbourhood to this parallelism. It is a ball
with a standard spanning arc and boundary S. The subarc is therefore
unknotted. This proves the local-unknotting condition without any
assumption that either full strand was initially unknotted.

Second, a proper disk in B separating the two strands would have an
essential boundary on boundary(E): the two sides of that curve on
boundary(E) are once-punctured tori. It would compress boundary(E),
contrary to boundary-irreducibility. There is no separating disk.
Equivalently the locally unknotted tangle is nonrational; the exterior
of a rational two-string tangle is a genus-two handlebody and has
compressible boundary.

It follows that the double cover of B branched over t is irreducible
with incompressible torus boundary. The precise published criterion,
including its equivariant sphere/loop-theorem proof, is
[Bleiler, *Realizing concordant polynomials with prime knots*,
Pacific J. Math. 100 (1982), Lemma 1.2, pp. 250--251](https://msp.org/pjm/1982/100-2/pjm-v100-n2-p02-s.pdf#page=3).
Bleiler explicitly credits Lickorish for that proof. The boundary is
a torus because it double-covers a sphere branched at four points.

## The exact Myers input

Myers proves that his actual true lover's tangle has simple ordinary
exterior in Proposition 4.1. His properties B' and C' and gluing
Lemma 3.3 are in Section 3; the complementary special-handle pair has
B' by Lemma 5.3; Theorem 6.1 inserts this fixed tangle into the
zero-handles. These are the needed references, rather than an
unspecified homotopy-to-an-excellent-link existence result.
[Myers, *Simple knots in compact, orientable 3-manifolds*,
Trans. AMS 273 (1982), 75--91, original article scan](https://artefacts-discovery.researcher.life/full_text/DA-2/8f/8f67b9d0d8cb3d49a7b16c597e1d4993/full_text/5dbbcba778895c376a91077cc30dfce6.pdf).

For clarity, the standard port surface R is the four-punctured boundary
sphere of the tangle ball; its complement in boundary(E) consists of
the two strand annuli. Their boundary circles are essential in the
genus-two boundary. Thus both subsurfaces are incompressible in E.
The disks and annuli appearing in C' are boundary-parallel because E
is simple. R has no disk, annulus or torus component. Consequently the
actual relative pair (E,R) has C', including the two-arc disk clause.
Combining this with the preceding lemma proves that the same fixed
template has both the Myers gluing property and a prime tangle double.

## Linear-size ambient realization

Fix once and for all a triangulation of this marked ball tangle,
including its four endpoint disks and outer collar. Its size is an
absolute constant. Start from an actual simplicial sphere triangulation
T with N tetrahedra, or a fixed-factor subdivision of a generalized
input. Use its dual special handle decomposition. The connected dual
graph is four-regular, so choose an Euler circuit. It visits each
zero-handle twice and uses every one-handle once.

At each zero-handle, the Euler circuit prescribes one of the three
pairings of its four incident ports. A boundary homeomorphism places
the same two-strand template with that pairing. Only finitely many
port permutations are needed, so these maps and collars belong to one
fixed finite template list. In every one-handle put the single core
arc. Together the local arcs form one knot, because they follow the
chosen Euler circuit.

This is an actual O(N)-size triangulation of the sphere and knot pair.
There are O(N) zero- and one-handle charts. For the remaining handle
charts, charge their boundaries by the original tetrahedron incidences:
edge degrees sum to 6N and vertex-corner counts to 4N. Triangulate the
resulting polygonal/product charts and cone their ball boundaries.
No diagram of all knot crossings is drawn and no arbitrary port
permutation is left unpriced.

The ordinary knot exterior is simple by Myers' special-handle gluing
argument, hence is hyperbolic. Independently, every inserted tangle
double is irreducible with incompressible boundary by the local lemma.
Thus, once the complementary central branched-cover piece has the
claimed hyperbolic structure, its boundary tori remain incompressible
after gluing the tags and separate that canonical hyperbolic piece
from them. The proof of the central piece's hyperbolicity and the full
intrinsic inverse are separate; neither is inferred merely from the
simplicity of the tag exterior.
