# Shared Laurent coefficients on two unlink components

An integral Laurent coordinate can be realized by a single band on two
fixed unlink components without retaining a prescribed word for that
coordinate. Repeated integer coefficients can then be built once, even
when their occurrences are interleaved.

For a nonzero polynomial
\[
 P(t)=\sum_{n=0}^{D}c_nt^n,
\]
let \(r\) be the number of distinct nonzero magnitudes among its
coefficients, and write these magnitudes as \(C_1,\ldots,C_r\). There is
a fusion-number-one knot on the edges of a triangulated \(S^3\), whose
ordinary Alexander polynomial determines \(P\) exactly, at cost
\[
 O\!\left((D+1)\log(r+1)+
                 \sum_{j=1}^{r}\log(1+C_j)\right).                 \tag{1}
\]
All constants are absolute. In particular, for a fixed number of
coefficient magnitudes the cost is \(O(D+\sum_j\log(1+C_j))\), with
arbitrary placement and signs of those coefficients. The material
object is the knot and its ambient sphere. The spanning disks and their
potentially numerous intersections with the band remain topology
witnesses.

## The fixed based chart

Keep two disjoint disks with unlink boundaries, a short band foot on
each, and a common access ball disjoint from the disks. Let \(a,b\) be
their based meridians. For a word \(Q\in F(a,b)\), put
\[
 e(Q)=\text{total exponent of }a,b,
 \qquad P_Q(t)=
 \left.\frac{\partial Q}{\partial b}\right|_{a=b=t}.
\]
Then
\[
 P_{UV}=P_U+t^{e(U)}P_V.
\]
The band relation \(bQa^{-1}Q^{-1}\) has reduced Fox entry
\(1+(t-1)P_Q\). Its ribbon-disk polynomial is this entry, up to its
usual unit, and its boundary polynomial is the reciprocal norm.
[The based two-unlink construction](one-fusion-ribbon-knots-from-disk-visits.md#a-sufficient-construction-using-only-a-two-component-unlink)

Put \(y=ba^{-1}\). It has \(e(y)=0\) and \(P_y=1\). A fixed local
chart contains an embedded meridian representing \(a\), and an embedded
circle representing \(y\): band-sum a positive meridian of the second
disk and a negative meridian of the first, with the indicated based
order. Both circles have short framed tube charts and exposed cut
ports. Separate parallel copies provide as many receiving tubes as
needed. Their attaching intervals can all reach the common access
ball through disk-disjoint paths.

An integer power on either type is installed by the
[unknotted winding pattern with an actual attaching port](binary-gap-linking-registers-via-torus-patterns.md#a-short-unknotted-pattern-with-arbitrary-winding).
It costs \(O(1+\log(1+|c|))\) for exponent \(c\); negative powers
reverse the pattern orientation. The closed pattern represents the
specified power in the receiving tube's infinite cyclic group. Its
based inclusion therefore represents the same power in \(F(a,b)\).
Connections through the access ball add no disk letters or conjugating
words. Grouping any requested list of these two port types needs one
stable binary partition, hence linear cost in the number of factors.
Two parallel strands per factor make the outward and return passages.
No variable-alphabet permutation is required here.

## Sparse coefficients and exponent gaps

Suppose
\[
 P(t)=\sum_{i=1}^{s}c_it^{n_i},\qquad
 n_1<\cdots<n_s,\qquad c_i\ne0.
\]
The literal word
\[
 Q=a^{n_1}y^{c_1}a^{n_2-n_1}y^{c_2}\cdots
                      a^{n_s-n_{s-1}}y^{c_s}a^{-n_s}              \tag{2}
\]
has \(e(Q)=0\) and \(P_Q=P\). Immediately before the \(i\)-th
\(y\)-power the exponent is \(n_i\), so its contribution is exactly
\(c_it^{n_i}\). The final \(a\)-power restores exponent zero.

The preceding physical charts realize (2) at cost
\[
 O\!\left(s+\log(2+|n_1|)+
       \sum_{i<s}\log(1+n_{i+1}-n_i)+
       \sum_i\log(1+|c_i|)\right).                              \tag{3}
\]
The closing power is absorbed: \(1+|n_s|\) is at most
\((1+|n_1|)\prod_{i<s}(1+n_{i+1}-n_i)\).
The initial disks can be extended across each substituted solid torus
by a homeomorphism agreeing with its actual boundary map. They remain
disjoint disks with the same unlink boundary. A narrow ribbon along
the resulting open core gives the required band. Its precise knotting
is allowed to change.

## Scaling a whole zero-exponent coordinate

There is a further physical operation. Suppose a based open core for
\(Q\), with \(e(Q)=0\), is supplied in a sphere chart of size \(T\),
together with its short closing arc in the access ball. Close that arc
and take a regular solid-torus neighbourhood of the resulting embedded
circle. The circle may be knotted. Prepare its lateral chart, cut port,
and one material product framing at cost \(O(T)\).
[Relative tube preparation](prepared-strands-for-composition-and-cabling.md#preparation-and-the-terminal-stars)

Replace this solid torus by the winding-\(C\) pattern with the same
peripheral and port maps, and reopen the marked arc. The new based word
is \(Q^C\) in the unlink group. Consequently
\[
                         P_{Q^C}=C P_Q,                         \tag{4}
\]
at cost \(O(T+\log(1+|C|))\). A chosen material framing suffices:
the group of the receiving tube is cyclic, and its winding fixes the
based power. A preferred zero longitude is not needed for (4).

The replacement is inside the actual receiving solid torus, with its
boundary map retained. Its ambient manifold is still \(S^3\).
Transport the old pieces of the two spanning disks by an extension of
that map into the replacement torus. They remain disjoint, even when
the old core crosses them many times. This argument does not mesh
those transported surfaces. It also does not retain the old core as a
second marked curve.

Thus scaling does not require \(|C|\) physical copies of the old
chart. It costs one preparation of that chart and one logarithmic
winding pattern. This applies to an arbitrary supplied zero-exponent
coordinate, beyond the fixed single-letter powers in (2).

## Sharing a coefficient across its entire support

Write
\[
 P=\sum_{j=1}^{r}C_j A_j,
 \qquad
 A_j=\sum_{|c_n|=C_j}\operatorname{sign}(c_n)t^n.                 \tag{5}
\]
Build the words for all \(A_j\) simultaneously by (2), against the
same two disks. Give each word a separate consecutive block at the
access bank. Its two end ports are adjacent there, so all the short
closing arcs and all receiving solid tori can be chosen disjoint.
The constant-alphabet construction charges the sum of their gap
budgets. It supplies their common meridian basing as part of the chart.

Apply (4) once per \(j\), then concatenate the reopened ports in
coefficient-group order. Every factor has exponent zero, so the result
has coordinate (5). This grouping changes the word while preserving
the required coordinate. It does not require the original occurrences
to be consecutive.

Here is the quantitative bound. Let \(s\) be the number of nonzero
coefficients. In one support, include the initial gap from zero and
the final return to zero. Their sum is at most \(2D\). Across all
supports there are \(s+r\) gaps of total length at most \(2rD\).
Concavity of \(\log(1+x)\) gives the sharper sparse estimate
\[
 O\!\left(
 s\left[1+\log\left(1+\frac{rD}{s}\right)\right]
             +\sum_j\log(1+C_j)\right).                         \tag{6}
\]
Here \(r\le s\). Since \(s\le D+1\), (6) implies (1).
For fixed \(r\), this can save a factor equal to the coefficient bit
length compared with installing that coefficient separately at each
occurrence. The supports themselves still have their stated geometric
cost.

## An exact ordinary-knot readout

For a nonzero polynomial \(P\) of degree \(D\), put
\[
 R=(t-1)P,\qquad M=D+2,\qquad F=1+t^M R.
\]
Conjugating the constructed word by \(a^M\) shifts its coordinate to
\(t^MP\). The same winding charts implement this guard at additional
cost \(O(\log(D+2))\), which is absorbed in (3) or (6). The band on
the two unlink disks now has disk polynomial \(F\), with
\(F(0)=F(1)=1\), and symmetric normalized boundary polynomial
\[
 \Delta(t)=1+t^M R(t)+t^{-M}R(t^{-1})+R(t)R(t^{-1}).
\]
The last term is supported in degrees \([-(D+1),D+1]\).
Every coefficient of \(\Delta\) in degrees at least \(M\) therefore
comes from \(t^M R\). The largest Laurent degree is \(2D+3\), which
first recovers \(D\). The high coefficients then recover \(R\) and
\(P=R/(t-1)\), including all signs and zero coefficients.

There is only one fusion band on an unlink. The nonconstant polynomial
excludes the unknot, so fusion number is exactly one. This decoder
needs no retained lamp labels, support groups, disk markings, framing
choices, or spanning surfaces. It uses the ordinary Alexander
polynomial of the final knot. For a tetrahedral sphere with \(N\)
tetrahedra, forgetting the chosen edge knot has at most \(2^{6N}\)
possible preimages. Thus the construction is compatible with the usual
finite-palette counting transfer to unmarked spheres.

## Scope and checks

This is a literal small sphere construction for signed coefficients and
their shared magnitudes. It supplies an actual geometric improvement
for arbitrarily interleaved repeated coefficients. The logarithmic
count of independent support choices still matches the support term
in (6). These estimates do not by themselves prove a superexponential
sphere count.

Independent direct Fox-word evaluation checked 4,064 sparse
telescopes with one to three nonzero terms, exponents in
\(\{-3,\ldots,4\}\), and coefficients in \(\{-3,-1,1,3\}\).
For each, five signed scalar powers supplied another 20,320 checks of
(4). A separate exact polynomial check verified the guarded norm
inverse for all 3,124 nonzero-leading coefficient lists through degree
four with entries in \(\{-2,-1,0,1,2\}\).
