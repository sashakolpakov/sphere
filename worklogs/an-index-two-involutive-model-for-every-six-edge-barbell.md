# An index-two involutive model for every six-edge barbell

Every degree-\(d\) reading of the six-edge barbell gives a degree-\(2d\) reading of the same barbell with a fixed-point-free involution as second generator. This conversion preserves the components and genus of the restricted pages and the entire native group on planar inputs. Forgetting the choice of layer costs at most two original action classes. It explains exactly where the full-clock hypothesis enters the exponential theorem. [Involutive counting theorem](an-exponential-bound-for-involutive-full-cycle-barbell-readings.md)

Use abstract group words in this derivation. Let
\[
 G=\langle A,B\mid B^2=1\rangle,\qquad
 F=\ker(G\to C_2),\qquad A\mapsto0,\ B\mapsto1 .
\]
The index-two subgroup \(F\) is free on \(u=A,\ v=BAB\), as follows directly from the free-product normal form. Put \(x=u^{-1},y=v^{-1}\), also a free basis. In \(G\) the barbell's second registered word and the restricted subgroup are
\[
 z'=B A^{-1} B A B=(v^{-1}u)B,\qquad L'=\langle A,z'\rangle.
\]
Since \(z'\) is an odd involution and \(A\) is even, its even-word subgroup is
\[
 L'\cap F
 =\langle u,z'u z'\rangle
 =\langle u,(v^{-1}u)v(v^{-1}u)^{-1}\rangle
 =\langle x,(yx^{-1})y(yx^{-1})^{-1}\rangle=L .
\]
In fact the two displayed even generators are the inverses of the original registered \(x,z\), respectively.

Given an original transitive action \(K\backslash F\), take \(K\backslash G\). Here \(B\) exchanges the two layers without fixed points, \(A\) acts separately by \(x^{-1}\) and \(y^{-1}\), and its number of cycles is \(c(x)+c(y)\). The \(L'\)-orbits meet the first layer in exactly the original \(L\)-orbits. On each such pair of layers \(z'\) is fixed-point-free, and \(A z'\) switches layers with square \(u z'u z'=x^{-1}z^{-1}\) on the first layer. Thus the page Euler sum on an original orbit of size \(d_i\) is identical after doubling:
\[
 c(x)+c(z)+c(xz)-d_i
 =c(A)+c(z')+c(Az')-2d_i .
\]
The second layer of this restricted orbit is reached from the first by \(z'\), so \(A\) there acts as \(z' A z'=z^{-1}\) under that identification.

The stabilizer quotient may be computed in \(G\). In the free mother on \(A,B\), every conjugate of \(B^2\) belongs to the stabilizer, acts trivially on the sheets and is a conjugate of \((z')^2\) before imposing \(B^2=1\) (with \(z'\) read as the original conjugate of \(B\)). These elements therefore already die in the normal closure of the registered stabilizers. Since \(G=F L'\), every double coset in \(K\backslash G/L'\) has a representative \(g\in F\), and for these representatives \(K\cap gL'g^{-1}=K\cap gLg^{-1}\). The denominator in the native stabilizer quotient and the numerator \(K\) agree exactly with the original ones. [Stabilizer formula](pulling-a-normally-generating-plane-edge-map-back-to-schreier-actions.md)

Conversely the induced action has precisely two \(F\)-orbits, and either one recovers the old \(x,y\) reading by the displayed basis once the layer is chosen. Thus an exponential upper bound for involutive readings with arbitrary first permutation would imply one for the entire six-edge barbell at only a factor of two in degree. The construction generally creates many cycles in \(A\), even when \(x\) was full.

The genus deficit persists even in this induced family. Take an original full \(d\)-cycle \(x\) and \(y=1\). This gives a sphere by the native rows. The involutive model has \(s=d+1,\ l=1\). In the notation of the involutive counting theorem \(b\) is full, because its square restricts to a full cycle on one layer and \(b\) exchanges layers. Thus \(p,c\) are full and the second map is connected. The permutation \(a\) has two length-\(d\) cycles exchanged by \(Y\); in the explicit layer chart these are opposite shifts. Consequently \(g=d-\gcd(3,d)\) and \(J=\gcd(3,d)-1\). In particular \(g+J=d-1\) on actual spheres. An argument for arbitrary first permutations must account for this genus in the enumeration.

The [checker](verify_index_two_involutive_model.py) verifies the induced word identities, the page Euler characteristics, the orbit count and the full binary stabilizer rank on 11,702 transitive inputs. It tests the displayed genus and cycle-rank formulas through \(d=39\).
