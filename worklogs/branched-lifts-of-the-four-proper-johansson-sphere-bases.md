# Lifting the four proper subgroup images in the degree-twelve sphere census

In four untyped sphere diagrams with twelve crossings the map from the planar
corner graph to the graph of long diagonals has proper, normally generating
image. One of those bases supplies a sphere tower in every degree and an
exact trefoil branched-cover specialization. For its wider family of plane
lifts a permutation equation retains the remaining choices. Transitive
cyclic restrictions alone give only polynomially many sphere actions on all
four bases. [Base construction and graph criterion](planar-permutation-extensions-for-johansson-spheres.md#an-explicit-graph-subgroup-that-certifies-the-sphere)

## The two groups in a lift

Let \(F=\pi_1 G\), \(H=\Phi_*\pi_1\Gamma\le F\). Take a \(d\)-sheeted
connected cover of \(G\), with point stabilizer \(K\le F\), and pull it back
to \(\Gamma\). The corner graph is connected precisely when \(H\) acts
transitively. In that case the image of its fundamental group upstairs is
\(H\cap K\). For a planar face word \(w\), write \(c(w)\) for the number of
cycles in its sheet permutation, including fixed points. Capping the lifted
face boundaries gives a sphere precisely when
\[
                 \sum_{\rm faces}\bigl(d-c(w)\bigr)=2d-2 .
\]
This counts the lifted vertices and edges before capping, with \(c(w)\)
disks above the indicated face. All extreme vertex links are still copies
of the base spheres. For such a connected planar lift the sphere-output
group test is
\[
                   K/\langle\!\langle H\cap K\rangle\!\rangle_K=1.
\]

There is a useful quotient rule. Suppose an action factors through
\(Q=F/N\), where \(N\) is normally generated *in \(F\)* by elements of
\(H\). Then \(N\subset K\), and \(F=KH\) by transitivity of \(H\). An
\(F\)-conjugate of any of those elements is a \(K\)-conjugate of an element
of \(H\cap N\). Killing \(H\cap K\) in \(K\) therefore kills all of \(N\).
The test is exactly the same quotient in \(Q\), using the stabilizer
\(K_Q=K/N\) and the image of \(H\).

## The rank-two base

Choose the spanning trees and the positive chord orientations of the
verifier. Write \(F=\langle x,y\rangle\), and put
\[
      u=xy,\qquad C=x^{-1}yx=x^{-2}ux,\qquad D=x^2yx^{-2}=xux^{-2}.
\]
The image is \(H=\langle C,u,D\rangle\). The four planar face conjugacy
classes in \(F\) are \(y,y^{-1},w,w^{-1}\), with \(w=Cu\).
In particular, the two long peripheral words impose just one
cycle-count constraint. For any representation the planar Euler condition
is
\[
                        c(C)+c(Cu)=d+1.                            \tag{1}
\]

* If \(y\) acts trivially and \(u\) is a full \(d\)-cycle, (1) holds and
  \(H\) is transitive. Quotient by \(y\), a conjugate of \(C\), using the
  quotient rule with generator \(C\). In the resulting infinite cyclic
  group the stabilizer is \(\langle u^d\rangle\) and the image of \(H\)
  is the entire group. The lift gives \(S^3\) for **every** \(d\ge1\),
  with \(24d\) tetrahedra in the monotone construction.
* If \(Cu\) acts trivially, \(uxu=x^2\). The word \(Du\) is a cyclic
  permutation of \(Cu\) in the free basis \(x,u\), so both \(C,D\) act
  as \(u^{-1}\). In \(Q=F/\langle\!\langle Cu\rangle\!\rangle\) set
  \(z=ux\). This is exactly the presentation
  \(\langle x,z\mid z^2=x^3\rangle\), with meridian \(u=zx^{-1}\).
  Transitivity requires \(u\) to be one \(d\)-cycle; (1) then holds.
  By the quotient rule the output group is precisely
  \(K_Q/\langle\!\langle u^d\rangle\!\rangle_{K_Q}\). Topologically
  this fills the single lifted boundary torus of the trefoil exterior
  along the lifted meridian. It is the group of the corresponding
  branched cover. Simple connectivity is still required for a sphere.
  [Trefoil group, meridian and center](https://numdam.org/item/10.5802/tsg.307.pdf#page=8)

These two alternatives exhaust transitive **cyclic** restrictions to \(H\)
at \(d>1\). If \(C\) and \(Cu\) are powers of a regular cyclic generator,
their cycle counts are divisors of \(d\). Two proper divisors sum to at
most \(d\), so (1) forces one of the two permutations to be the identity
and the other to be a full cycle. At \(d=1\) the alternatives coincide.

The tree test does not require the image of \(H\) to be cyclic. Let
\(L=\langle C,u\rangle\) in the permutation action and suppose (1) holds.
The bipartite ribbon graph with black and white rotations \(C^{-1},Cu\)
has one edge per sheet and face permutation of cycle type \(u\). If it has
\(k\) components and total genus \(s\), Euler gives \(c(u)=2k-1-2s\).
For transitive \(L\) this graph is a plane tree, and \(u\) is a full cycle.
For a prescribed contour cycle \(u\) there are at most Catalan-many choices
of \(C\): root the tree at the first contour label, which then determines
all the edge names. For each such tree the remaining equation is
\[
                             x^2 C=u x.
\]
Every solution specifies \(y=x^{-1}u\). Its \(H\)-action is transitive
and its lifted normalization is a sphere. The normal-generation test above
still applies to the output. The number of sphere-producing solutions to
this equation remains open in general. Noncrossing partial matchings
on alternating sites give an exponential lower count with noncyclic
monodromy. The case of intransitive \(L\) with transitive \(H\) also
remains open. [Partial-matching sphere lifts and their unmarked count](noncyclic-sphere-lifts-from-disjoint-partial-matchings.md)

For full-cycle \(u\), one fixed pair of plane trees supports at least
\(2^{\lfloor d/8\rfloor}\) sphere-producing registrations. The triangular
presentation gives an exact test for every registration on every such
pair. [Count and group presentation](two-plane-trees-and-the-sphere-registration-group.md) ·
[Construction on a fixed pair](fixed-peripheral-permutations-with-distinct-sphere-registrations.md)

## Counting the trefoil sector

Let \(h=x^3=z^2\), the central element. Its sheet permutation commutes with
the \(d\)-cycle \(u\) and is therefore \(u^j\). Write \(b=\gcd(d,j)\) for
its number of orbits and \(\ell=d/b\) for their common length. On these
\(b\) blocks the action factors through
\(Q/\langle h\rangle=C_3*C_2\), with the image of \(u\) one \(b\)-cycle.
This is the modular orbifold with one cusp and cone orders two and three,
and \(u\) is a primitive peripheral loop up to conjugation and inversion.
The image of \(K_Q\) is the entire block stabilizer: compose a map
preserving the base block with a central power to fix the base sheet.

The resulting degree-\(b\) orbifold cover has one cusp. Its Euler
characteristic is \(-b/6\). Filling the cusp as an ordinary point gives
\(1-b/6\); the other cone points retain their orders. The branched-cover
group above surjects onto this filled orbifold group, because \(u^d\)
projects to a power of the primitive lifted cusp loop \(u^b\).
For \(b>6\) the closed orbifold has negative Euler characteristic and
infinite fundamental group. Thus a sphere needs \(b\le6\); this
necessary bound already suffices for counting. With \(u\) fixed as the
standard cycle, there are at most \(d\) choices of \(h\), and \(x\)
centralizes \(h\). Rotating and permuting its \(b\) cycles gives at
most \(\ell^b b!\) possibilities for \(x\); \(z=ux\) is determined.
Hence the number of sphere actions up to sheet relabelling here is
\(O(d^7)\). The argument includes nonregular actions and makes no
sufficiency claim for \(b\le6\). [Modular subgroup signature and cusp formula](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr29.pdf#page=64)

## The three rank-three bases

For the third base in the census, setting \(b=1\) realizes the
sphere test for every transitive pair of permutations at a cost of
24 tetrahedra per sheet. [Six facial words and unmarked count](origami-sphere-lifts-on-one-four-cube-base.md)

The verifier lists these in order after the rank-two base. Here \(a,b,c\)
are oriented free generators. In a transitive cyclic action with sphere
normalization and \(d>1\), exactly two face permutations are nonidentity
and both are full cycles. Indeed the capped cover of spheres is regular
cyclic. Pulling back the complex structure makes its deck generator a
finite-order Möbius transformation. Its nonidentity powers fix the same
two points, giving the two full branch values.

* In bases 2 and 3, the planar face words include \(a,a^{-1},b^{-1}\)
  up to conjugacy. If \(a\ne1\), this forces \(b=1\). In base 2 the
  subgroup then contains \(a,c^{-1}ac,c^{-1}a^{-1}c^2\), so it contains
  \(c\). In base 3 its generator \(c^{-1}b^{-1}c^2\) directly gives
  \(c\). In either case the full action is cyclic.
* In base 2 when \(a=1\), the subgroup contains \(b\) and
  \(b^{-1}c\), the latter coming from \(c^{-1}a^{-1}c b^{-1}c\).
  Again the full action is cyclic.
* In base 3 when \(a=1\), put \(u=b^{-1},t=c,k=t^{-1}ut^2\).
  The subgroup is \(\langle u,k\rangle\), and the only possibly
  nonidentity peripheral classes are \(u,k,(ku)^{-1}\) up to conjugacy.
  One of the three must be the identity. If \(u=1\) or \(k=1\), the
  full group image is cyclic. If \(ku=1\), one obtains the trefoil
  presentation \(ut^2u=t\), with \(z=ut^2,\ z^2=t^3\). Here
  \(u=zt^{-2}=z^{-1}t\), conjugate to the inverse of a standard
  meridian. Both \(a\) and a lift of \(ku\) are in \(H\), so the
  quotient rule and the preceding trefoil count apply, with at most
  the same centralizer bound for \(t\).
* In base 4 the faces include \(b,c,ba^{-1},ca^{-1}\) up to conjugacy.
  If \(b,c\ne1\), these force \(a=b=c\). If exactly one of \(b,c\)
  acts nontrivially, one of the other two displayed words must be
  trivial, so \(a\) equals the identity or the nontrivial permutation.
  If \(b=c=1\) only \(a\) remains. All cases give cyclic full image.

For a transitive cyclic full action, putting its regular cyclic generator
in standard order leaves at most \(d^{\operatorname{rank} F}\) choices of
generator images. Thus at each of the four bases the cyclic-restriction
sector has only polynomially many sphere actions. The counting question
for actions with noncyclic transitive restriction stays available.
[Exact graph bases, both sets of face words, and finite permutation checks](verify_proper_johansson_cover_bases.py)

The finite check exhausts arbitrary images of every free generator through
four sheets, retaining connected cyclic restrictions with planar domain.
It tests 43, 19, 61 and 19 such named actions on the four bases in the
order above. A separate native check put voltage one on the first target
chord and zero on all other edges of the rank-two base. Regina recognized
the resulting \(24d\)-tetrahedron triangulations as \(S^3\) at
\(d=1,2,3,5,8\).
