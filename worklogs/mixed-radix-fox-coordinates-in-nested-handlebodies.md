# Recovering mixed-radix products from a knot in a triangulated sphere

Let \(c_0,\ldots,c_{h-1}\) be arbitrary signed integers, including zeros.
There is a fusion-number-one edge knot in a triangulated \(S^3\) with
\[
       O\!\left(1+h+\sum_{i<h}\log(1+|c_i|)\right)
\]
tetrahedra whose ordinary Alexander polynomial determines the length and
every \(c_i\). Inside its ribbon-disk polynomial it carries the product
\[
                     P(t)=\prod_{i<h}(1+c_it^{2^i}).
\]
When all digits are nonzero this coordinate has \(2^h\) nonzero
coefficients. For bounded digits the tetrahedron cost is optimal up to a
constant factor in \(h\), even for an individual output. The proof uses
one fixed two-component unlink and a finite list of handlebody pieces.

## Substitution inside an actual handlebody

Use a marked genus-two handlebody with free basis \(a,y\), and the map
\(e(a)=1,\ e(y)=0\). For a word \(W\) write
\(p(W)=(\partial W/\partial y)|_{a=t,y=1}\).
Embed this handlebody once in the exterior of the two-component unlink.
Take a regular neighbourhood of a based embedded bouquet representing
\(a\) and \(y=b a^{-1}\), where \(a,b\) are the unlink meridians with
their fixed basing. General position separates the two loop interiors.
Reserve a small access ball and paths to the two band feet. This is a
fixed stock. The derivative with respect to \(b\) after this embedding
is exactly \(p(W)\), since the derivatives of \(a,y\) are zero and one.
The band with core word \(W\) therefore has reduced disk entry
\(1+(t-1)p(W)\), whose reciprocal norm is the ordinary knot polynomial.
[Two-unlink construction and Fox relation](one-fusion-ribbon-knots-from-disk-visits.md#a-sufficient-construction-using-only-a-two-component-unlink)

For a homomorphism from a free group of rank \(s\) to one of rank \(r\),
draw a based bouquet for the \(s\) specified images in a marked
genus-\(r\) handlebody \(H\). Perturb its edges rel basepoint to embed
the bouquet. Its closed regular neighbourhood \(H'\) in the interior of
\(H\) is a ball with \(s\) handles. Equip it with the actual
parametrization given by its vertex ball and the edge tubes. Mark a
basing arc from the outer boundary to the vertex ball, cut off at
\(\partial H'\), and use its inward continuation as the inner basing.
The shell is \(H\setminus\operatorname{int}H'\), with both boundary
maps and the arc. Gluing back the marked genus-\(s\) handlebody
reconstructs \(H\), including when the inclusion has a kernel.

For a fixed finite set of such homomorphisms choose these PL models
once. Each boundary of each rank can be given the same parametrized
triangulation, by inserting a triangulated product collar. There are
only finitely many collars and basing-arc tubes to prepare. A sequence
of \(L\) matching shells and a final filling now costs \(O(L+1)\)
tetrahedra. Successively filling the innermost hole proves the ambient
manifold is the original \(H\). The concatenated basing arc carries
two parallel band-core tracks to the final based loop. The tracks are
prepared once in each piece, with fixed end patterns. This realizes
the composed word at the original feet without drawing its expanded
letters. Thickening the core to a band and meshing the band boundary
costs a bounded number of cells per local template. The unlink disks
can be kept as topological witnesses.

If a genus-two shell sends \(a\) to a word of height \(m\) and \(y\) to
a zero-height word with coordinate \(p\), it sends a zero-height input
of coordinate \(q\) to
\[
                             p(t)\,q(t^m).
\]
Indeed the conjugates \(a^jya^{-j}\) generate the height-zero subgroup,
their coordinates are \(t^j\), and the coordinates of their images
are \(t^{mj}p(t)\). Coordinates add on this subgroup. In particular
serial shells with \(m=1\) multiply coordinates with additive cost in
their prepared sizes. A variable-size input requires its actual
parametrized shell and basing tracks for this accounting.

## Digit costs and an inverse without cancellation

Use the shell homomorphism
\[
             a'\longmapsto a^2,\qquad
             y'\longmapsto y a y^{c_i}a^{-1}.
\]
Its multiplier is \(1+c_i t\). Even for unbounded digits this map has a
construction using a fixed finite set of pieces. First include a
genus-three bouquet with images \(a,y,1\) for its generators \(a,y,z\).
A nullhomotopic embedded loop in a ball supplies the last handle. For
the binary digits of \(|c_i|\) in order from most significant to least,
use a genus-three shell fixing \(a,y\) and sending \(z\) to
\(z^2 y^\epsilon\), with \(\epsilon\) equal to the signed bit.
If the previous image of \(z\) was \(y^n\), the new image is
\(y^{2n+\epsilon}\). Finish with the two images \(a^2,yaz a^{-1}\)
in the last genus-three handlebody. The resulting genus-two shell has
the claimed map and costs \(O(1+\log(1+|c_i|))\). For zero, use no
bit shells.

Put the shell for \(i=0\) outermost. Cap the innermost shell with the
based word \(aya^{-1}\), of coordinate \(t\). Make one additional
conjugation by \(a\) in the fixed outer stock. With \(S=2^h\), the
output coordinate is \(t^{S+1}P(t)\). The initial shift has been
multiplied by two in every shell, so it costs no long outside path.
Put \(M=S+1\), \(R=(t-1)P\), and \(D=\deg P\). Since \(P(0)=1\),
we have \(0\le D\le S-1\). The symmetric knot polynomial with value
one at one is
\[
         \Delta(t)=1+t^M R(t)+t^{-M}R(t^{-1})+R(t)R(t^{-1}).
\]
The central term \(R(t)R(t^{-1})\) has top degree at most \(S\). The
largest Laurent degree \(n\) of \(\Delta\) is \(S+D+2\), so
\(h=\lfloor\log_2(n-2)\rfloor\), even for trailing zero digits.
All terms in degrees at least \(S+1\) now give \(R\) exactly, hence
\(P\). Binary uniqueness gives \([t^{2^i}]P=c_i\), with arbitrary
signs. The positive top degree excludes the unknot, and the supplied
single fusion band gives fusion number one. If \(h\ge1,\ c_0=-1\) and
every digit is nonzero, then \([t^{2j+1}]P=-[t^{2j}]P\ne0\) for
\(0\le j<2^{h-1}\). Thus \(R\) has a nonzero coefficient in each
such odd degree, and the knot polynomial itself has at least
\(2^{h-1}\) distinct nonzero high coefficients.

More generally a prepared sequence of shells of heights \(m_i\ge2\)
and multipliers \(p_i(0)=1,\ \deg p_i<m_i\), with \(p_i\in\mathbb Z[t]\),
has the same inverse for prescribed radices. Put
\(s_i=\prod_{j<i}m_j\), \(S=\prod_i m_i\). The coordinate before the
shift is \(\prod_i p_i(t^{s_i})\), of degree less than \(S\). The same
initial and final conjugations produce the shift \(S+1\).
At degrees \(u s_i\) for \(0\le u<m_i\) the coefficient is precisely
\([t^u]p_i\), by uniqueness of the mixed-radix expansion and the
constant terms of the other factors. For prescribed radices, choosing
each multiplier from a library of distinct polynomials therefore gives
as many distinct knot polynomials as the product of the library sizes.

## What the size estimate measures

For any knot carried by edges of an \(N\)-tetrahedron sphere,
\(\log(1+\operatorname{span}\Delta)=O(N)\), where span is the difference
between largest and smallest exponents. To see this, triangulate its
exterior with \(O(N)\) cells by removing a regular tube in a fixed
derived subdivision. Contract a maximal tree in the 1-skeleton.
The resulting presentation has \(g=O(N)\) generators and triangular
relators of length at most three. Their exponent matrix has rank
\(g-1\), since the exterior has first homology \(\mathbb Z\).
Take \(g-1\) independent rows. Their signed maximal minors form a
nonzero kernel vector. Dividing out its content gives the primitive
abelianization weights. Every row has Euclidean norm at most three,
so each weight is bounded by \(B=3^{g-1}\) by Hadamard's inequality.
Every Fox entry evaluated at these weights has exponents in
\([-3B,3B]\), by the prefix formula. A nonzero minor of order \(g-1\)
exists already on evaluation at one, where the Fox matrix is the
exponent matrix. Its span is at most \(6(g-1)B\), and the knot
polynomial divides it. For \(g=1\) the order-zero minor is one.
This proves the estimate. [Fox minors from a knot group presentation, §5.2](https://stanford.edu/~sfh/knot.pdf)

The guarded binary construction has \(\operatorname{span}\Delta\ge2^{h+1}\).
It follows that its bounded-digit outputs require \(\Theta(h+1)\)
tetrahedra individually. There are exponentially many independent
bounded-digit strings at this cost. A superexponential lower bound
would require libraries whose logarithmic cardinality grows faster
than the cost of placing their shells. The radix construction removes
cancellation and makes the shift free within the composition. The
displayed digit costs still charge for the choices themselves.

Direct expansion of the based free words, Fox evaluation, formation of
the reciprocal norm and decoding recovered all 3,906 signed strings on
the alphabet from −2 to 2 of lengths zero through five. A separate
coefficient check recovered the factors in 729 three-stage mixed-radix
products with radices two through four. These checks exercise the
algebraic inverse. The shell argument supplies the sphere realization.
