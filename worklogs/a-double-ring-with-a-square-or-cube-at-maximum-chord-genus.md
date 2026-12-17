# A double ring with a square or cube at maximum chord genus

For every \(n\ge2\), the half-turn matching on \(2n\) circularly ordered sites can be recovered from a two- or three-sheeted sphere construction of linear size. Every two chords cross, and the orientable chord-diagram genus is \(\lfloor n/2\rfloor\). The signed return group before taking the universal cover is exactly \(C_2\) for even \(n\) and \(C_3\) for odd \(n\). The half-turn gives one matching at each size. The algebra below also specifies the group and an obstruction to counting arbitrary matchings in this sector.

## The literal two-level return

Let \(R=(0\,1\,\ldots\,2n-1)\). Use one cyclic ring of tetrahedra with previous/next faces labelled 0 and 1. Pair every successive pair by \((01)\). The strand from face 0 directly to face 1 winds once, killing the ring generator. The other two bridge strands run in parallel around the remaining face types, called \(F\) and \(M\). On each such triangle call its slots \(0,+,-\), with 0 towards the other unused face and \(+, -\) giving the forward and backward rail slot. Using these slot coordinates at both face types introduces no condition on a paired face map: every reversing bijection of triples has the form below (this remains true if the common coordinate on one face type has the opposite orientation).

Pair the \(F\) sites by an arbitrary perfect matching \(E\), each pair with phase \(p\in\{0,1,2\}\). Write numeric slots \(0,1,2\) for \(0,+,-\). Crossing this pair sends \((i,k)\) to \((Ei,p-k\bmod3)\) and reads the letter \(z_i\), with \(z_{Ei}=z_i^{-1}\). Rail continuation sends \((i,1)\) to \((Ri,2)\) and \((i,2)\) to \((R^{-1}i,1)\). Trace each path from terminal \((i,0)\) across a pair and then its rail until it reaches another terminal \((Hi,0)\). This gives a perfect matching \(H\) and a word \(w_i\), with \(w_{Hi}=w_i^{-1}\). The unoriented closed circuits avoiding the terminals give a collection of internal words \(B\).

On the \(M\) triangles use the same site matching \(H\), pairing terminal to terminal, \(+\) to \(-\) and \(-\) to \(+\). Each terminal path then closes with the corresponding opposite \(M\) letter. Eliminate all these letters. The remaining \(M\) rail cycles read one product of the \(w_i\) for each orbit of \(RH\), together with opposite readings of the same words. The actual group becomes
\[
 Q=\langle z_i\ (z_{Ei}=z_i^{-1})\mid B,\quad
              \prod_{i\in C}^{RH} w_i\ (C\in\operatorname{Cyc}(RH))\rangle.             \tag{1}
\]
If \(H\) is noncrossing the exterior relations kill each \(w_i\) individually. Indeed the one-vertex ribbon graph with rotation \(R\) and edges \(H\), capped on all its faces, is a sphere. Its face words normally generate the free group on the \(H\)-pair letters. Apply the substitution sending those letters to the \(w_i\).

This is a full signed face-pair table before any normal-generator argument. In particular the table is already an ordinary gluing of exactly \(2n\) tetrahedra. Marking four face roles in each base tetrahedron costs at most \(24^{2n}\) readings, and a starting site and direction recover a ring order. A bounded-degree universal sphere cover has only polynomially many quotients of that bounded degree, by recording the deck transformations in its flag action. Hence an unbounded family of inequivalent successful matchings per unit size in (1) would transfer to sphere triangulations. [Inverse-slice construction](the-inverse-conjugate-slice-contains-every-sphere.md) · [Bounded-cover count](normal-torsion-and-consecutive-power-tests-in-the-inverse-slice.md)

## Maximum crossing in every size

Take \(Ei=i+n\bmod 2n\), call its \(n\) letters \(g_0,\ldots,g_{n-1}\) in the first half, and give pair \(j\) phase 1 for even \(j\) and phase 2 for odd \(j\). Within either half a 1-to-2 adjacency between \(j,j+1\) gives a terminal path across the \(j\) edge and back across the \(j+1\) edge. It pairs these adjacent sites and gives \(g_j g_{j+1}^{-1}=1\), up to inversion, once terminal words are killed. At every 2-to-1 adjacency a closed internal two-letter circuit gives the same equality up to inversion and cyclic rotation. Thus every consecutive pair within the half is identified.

For even \(n\) the terminal matching consists entirely of those adjacent 1-to-2 pairs. The 2-to-1 wrap at a half boundary is an internal circuit traversing the last and first generators in the same direction, so it adds \(a^2=1\) on the common generator \(a\). For odd \(n\) all internal 1-to-2 adjacencies give the same adjacent pairs, leaving just sites \(n-1,2n-1\) paired to each other. This matching is again noncrossing. From site \(n-1\), the two successive 1-to-1 seams give the remaining terminal word \(g_{n-1}g_0g_{n-1}\). This imposes \(a^3=1\). These are all the terminal paths and all the internal circuits: each remaining rail corner occurs at one of the stated 2-to-1 adjacencies. Consequently the orders are exactly two and three, respectively. The half-turn has \(c(RE)=\gcd(n+1,2n)\) faces, which gives the claimed genus.

For the alternate three-chord phases \((1,1,2)\), in letters \(A,B,C\) the internal word is \(AC\). The three terminal words are \(AB^{-1}A, BC^{-1}, B^{-1}C\), and \(H=(0\,3)(1\,2)(4\,5)\) is noncrossing. These set \(B=C=A^{-1}\) and \(A^3=1\).

## Arbitrary matchings with globally alternating phases

Arrange the sites as \(+i,-i\) in the cyclic \(S\)-order of \(n\) indices. Assume every positive site has phase 1, every negative site phase 2, and \(E\) pairs sites of the same sign. Thus \(n\) is even. Write \(P,Q'\) for the positive and negative matchings and put \(T=Q'P\). Use the letters \(x_{Pi}=x_i^{-1}\), \(y_{Q'i}=y_i^{-1}\) on the two sets. Every terminal path now has two crossings,
\[
 H(+i)=-Ti,\qquad b_i=w_{+i}=x_i y_{Pi},\qquad w_{-Ti}=b_i^{-1}.
\]
The exterior rows give the forward products of \(b_i\) on every \(T\)-cycle and on every \(ST\)-cycle. This is the usual one-vertex orientable surface presentation of genus \(g=(n+1-c(T)-c(ST))/2\), as is also seen directly from the chord matching \(H\). The internal cycles number \(q=c(SQ'S^{-1}P)/2\): the other rail pairing joins \(+i\) to \(-(S^{-1}i)\). Alternation crosses first \(P\), then the transported \(Q'\).

Before adding the internal rows the group is **exactly** \(\pi_1(\Sigma_g)*F_r\), where \(r=c(T)/2\). Eliminate \(y_{Pi}=x_i^{-1}b_i\). The opposite-letter relation on \(y\) together with \(x_{Pi}=x_i^{-1}\) gives
\[
 x_{Ti}=b_i^{-1} x_i b_{PTi}^{-1}.
\]
Around a \(T\)-orbit the left transport is the inverse of its forward \(b\)-product. On the right the indices \(PTi,PT^2i,\ldots\) traverse the opposite \(T\)-cycle in reverse; this transport is the inverse of that cycle's forward product. Both vanish. The matching \(P\) exchanges the two distinct \(T\)-cycles in each alternating \(P,Q'\) component. One freely chosen \(x_i\) per component determines all the rest by the transport and inversion. The displayed transport at the opposite site is the inverse of the original one, so no extra consistency condition remains.

Finally write \(|U|=n-c(U)\). Since \(SQ'S^{-1}P=(ST)(PS^{-1}P)\), the triangle inequality gives \(n-2q\ge n-1-|ST|=n-2r-2g\). Killing \(q\) words therefore leaves first binary Betti number at least \(2g+r-q\ge g\). Finiteness forces \(g=0\) and \(q=r\). In particular both \(T\) relative to the chord circle and \(ST\) relative to the transported full cycle \(PSP\) attain the corresponding planar permutation factorizations. In that case (1) reduces to a balanced presentation on one signed root per alternating \(P,Q'\) component. Its internal words still have to be imposed as group relations; the two planar equalities alone only give the correct number of rows.

The [literal checker](verify_double_ring_power_donors.py) builds the ordinary tetrahedron face pairings, checks closed orientable manifold validity and recognizes the cyclic presentation through \(n=20\). It also builds the explicit cyclic voltage lift, with one sheet advance on each positively oriented \(F\) pair and the signed exponent sum of the terminal word on each \(M\) pair. Regina recognizes all nine actual universal covers through \(n=10\) as spheres. The lifts have exactly \(4n\) tetrahedra for even \(n\) and \(6n\) for odd \(n\).
