# Which corner returns can add relations to the registered prism

In the [uniform trivalent prism](a-factorial-prism-registration-with-explicit-cyclic-and-trivial-quotients.md), use the fixed alternating comparison \(b,p\) and the signed generators \(x_i\) of its native quotient. Index a spare port by the head of the corresponding oriented side of an original boundary triangle. The cycles of \(a^{-1}b\) give the old head-vertex faces. Let \(B_2\) pair spare ports only within those faces. If the second matching is \(p'=a^{-1}p\), every signed return of \(B_2,p'\) is already the identity in the old quotient. This holds for every such \(B_2\), including unrestricted pairings inside the individual faces.

Indeed write \(R i=i+1\), \(V=\sigma^2R^{-1}\), and \(h\) for the common central element. Substituting the native indices in the old presentation gives
\[
                   x_i x_{V i}=h,\qquad
                   x_i x_{\sigma i}x_{\sigma^2 i}=h .
\]
Assign the north and south pole faces the potentials \(1,h\), and assign the equatorial face of index \(j\) the potential \(g_j=x_{Vj}\). The three arrows of \(p'\) starting on triangle \(i\) go from equator \(i\) to the south pole, from equator \(Ri\) to equator \(\sigma i\), and from the north pole to equator \(R\sigma i\). Their respective potential differences are
\[
      x_{Vi}^{-1}h=x_i,\qquad
      x_{\sigma^2 i}^{-1}h x_{\sigma i}^{-1}=x_i,\qquad
      x_{V R\sigma i}=x_i .
\]
The second equality uses the cyclic shift \(x_{\sigma^2 i}x_i x_{\sigma i}=h\). Thus every paired arrow reads a potential difference, and reversing the arrow gives \(x_i^{-1}\). A \(B_2\) step preserves its potential. The signed product around any return telescopes.

More generally \(a^{-1}p\) sends the head corner of an oriented side to its image under the reversing gluing: this is the tail of the partner side, equivalently the head of its predecessor. A return joining corners only inside each old head-vertex face therefore describes a closed path in a single true vertex link of the old face table. It dies if that link is a sphere. Edge-germ paths can be read in the truncated complex by a small push away from the corner. In particular a genuinely new test of this form requires a nonspherical old link if the primary table is retained.

There is an independent homological constraint when the old group is preserved at an intermediate manifold stage. Suppose a compact connected orientable three-manifold \(W\) has fundamental group \(\Gamma\), with \(b_2(\Gamma;\mathbb Q)\ge b_1(\Gamma;\mathbb Q)\). Cap the spherical components of its boundary. If any boundary remains, the surjection \(H_2(W;\mathbb Q)\to H_2(\Gamma;\mathbb Q)\), applied after capping, gives \(\chi(W)\ge1\). But doubling the manifold gives \(2\chi(W)=\chi(\partial W)\le0\). Thus its entire original boundary consisted of spheres. Further disjoint two-handle attachments along that boundary cannot reduce its fundamental group. Every closed orientable aspherical three-manifold group satisfies this Betti condition by Poincaré duality. The indexed central extension has the circle-bundle presentation over the positive-genus surface with Euler class \(\pm(2g-1)\). Its circle bundle has exact central fibre sequence since the base is aspherical, and its universal cover is contractible.

A different offset changes the words. For example, with \(p'=ap\) in the same head convention, the north slot at \(i\) goes directly to the south slot at \(\sigma i\). Each equatorial face has two vertical noncrossing pairs, one between the top and bottom slot of each of its two local indices. Taking this vertical choice at every equator makes the two corresponding return families read \(x_i x_{\sigma i}x_{\sigma^2 i}=h\), imposing \(h=1\). Also, for any edge \(d,Ud\), its two bottom indices are \(d,Ud\) and its two top indices are \(\sigma^{-1}d=RUd,\ \sigma^{-1}Ud=Rd\). Pairing these two top indices together and the two bottom indices together gives the signed relation \(y_d y_{Ud}^{-1}=1\), and hence \(y_d^2=1\) after killing \(h\). This is a calculation with the altered offset. It does not establish that the altered offset is available in the original head-corner construction.
