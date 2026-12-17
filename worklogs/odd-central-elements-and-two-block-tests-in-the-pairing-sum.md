# An odd central element certifies a sphere pairing

Fix a connected plane map and pair its edges as in the [one-map reduction of the symmetric conjugate sum](pairing-the-edges-of-one-plane-map-in-the-universal-commutator-sum.md). Write \(P=P_h\), let \(\epsilon:P\to C_2\) send each quartet generator to \(1\), and put \(Q=\ker\epsilon\). The existing [parity-kernel theorem](the-even-subgroup-and-two-fixed-vertices-of-an-edge-pairing.md) identifies \(Q\) with the native filled group. The following sufficient test allows arbitrary additional relators.

1. The only homomorphisms \(P\to C_2\) are zero and \(\epsilon\), and \(\epsilon\) has no lift to \(C_4\).
2. Some central element of \(P\) has odd parity.

Together these conditions are equivalent to the pairing giving \(S^3\). Both hold for \(P=C_2\). The first requires only two binary linear systems. For the second there is a sufficient test using occurrences of powers in the relators, described below.

### Tracking the chamber involution on the actual group

There are two distinguished vertices of colours 0 and 3, one of each. Their three-colour links are the connected plane anchor and its image under the chamber involution. Between the vertices there is one oriented edge \(d_e:3\to0\) per map edge \(e\). The chamber involution takes \(d_e\) to \(d_{p(e)}^{-1}\), where \(p\) exchanges paired map edges. When the links are spheres, thicken the graph of these edges and attach the meridian disks of the complementary graph of colours 1 and 2. The remaining pieces are vertex balls of that complementary graph. This decomposition can also be seen inside each tetrahedron as the join of its 03 and 12 edges. A meridian around a 12 edge crosses black tetrahedron \(i\), then white tetrahedron \(i\) through face 0, then black tetrahedron \(Ki\) through face 3. Its projection onto the 03 graph therefore reads successive factors \(d_{e(i)}^{-1}d_{e(A^{-1}i)}\). Here the white 03-edge name follows by crossing face 1. This gives the based potential presentation of \(Q\).

The involution exchanges the two vertices, exchanges the oriented edges with their reversed mates and exchanges the meridian disks in distinct pairs. In the abstract two-vertex presentation complex just described its action is free, including on open cells. The quotient has one vertex and one edge per quartet, with exactly the chosen meridian words of \(P\). Its connected double cover is the two-vertex complex. Consequently the outer action of an odd element on \(Q\) is precisely the action of the chamber involution on the fundamental group, up to a choice of base path. The chamber involution reverses ambient orientation because it preserves the black and white shores and transposes two colours.

### The two binary systems and the odd torsion

Let \(E\) be the integral exponent-sum matrix of the half presentation with one row per relator and \(m\) columns. Every row has even sum. The first test above reads
\[
 \operatorname{rank}_{\mathbb F_2} E=m-1,\qquad
 E t=-E\mathbf1/2\pmod2\ \text{is inconsistent}.
\]
Indeed the possible images of a generator under a lift are \(1+2t_i\) in \(C_4\). By the structure theorem for finitely generated abelian groups, the two conditions say exactly that \(P_{\rm ab}\) is finite with 2-primary component \(C_2\).

Write \(V=Q_{\rm ab}\) and let \(\alpha\) be odd conjugation on \(V\). Its square acts trivially. There is an exact sequence
\[
 0\longrightarrow V/(\alpha-1)V\longrightarrow P_{\rm ab}
 \longrightarrow C_2\longrightarrow 0 .
\]
For a direct proof, quotient by \([P,Q]\). The resulting image of \(Q\) is central and the quotient by that image is cyclic, so the whole group is abelian. Under the binary test the coinvariants have odd finite order. The coinvariants of \(V/2V\) therefore vanish. In characteristic two, \((\alpha-1)^2=0\), so surjectivity of \(\alpha-1\) forces \(V/2V=0\). Thus \(V\) itself is finite of odd order. This also proves the converse binary implication from \(V/2V=0\).

The truncated orientable native manifold now has rational first Betti number zero. Duality and the pair exact sequence force every boundary component to be a sphere, so the chamber table gives a closed orientable rational homology sphere \(M\). There is a further integral conclusion even without the centrality test. Put \(D=\ker(P_{\rm ab}\to C_2)\). On the odd group \(V\), the two idempotents \((1\pm\alpha)/2\) split \(V=V^+\oplus V^-\), with \(V^+\cong D\). Orientation reversal negates the nonsingular torsion linking form on \(M\). Hence each eigenspace pairs trivially with itself, and the pairing identifies \(V^-\) with the character group of \(V^+\). In particular
\[
                  Q_{\rm ab}\ \cong\ D\oplus D
                  \quad\text{as abstract abelian groups}.
\]
This proves \(P_{\rm ab}=C_2\) if and only if \(Q\) is perfect, for every input. In this slice every map to a solvable group factors through parity. The only use of the linking form here is its elementary bilinearity, nonsingularity and change of sign on reversing orientation. [Hillman, §1.7](https://www.maths.usyd.edu.au/u/jonh/embook.pdf#page=15)

### Why odd centrality suffices

If an odd element is central, the chamber involution \(\tau\) acts by the identity in \({\rm Out}(\pi_1M)\). Take any prime summand \(Y\) of \(M\) with nontrivial fundamental group and let \(f:M\to Y\) be the degree-one pinch. Its group has abelianization a summand of \(V\), so it has neither an infinite cyclic summand in homology nor order two as its fundamental group. In particular \(Y\) is an irreducible orientable prime and \(\pi_2(Y)=0\) by the sphere theorem. [Aschenbrenner–Friedl–Wilton, §§1.2–1.3](https://www.maths.gla.ac.uk/~mpowell/Aschenbrenner-Friedl-Wilton-3-manifold-groups-final-version-031115.pdf#page=13)

The maps \(f\) and \(f\tau\) induce conjugate homomorphisms on fundamental groups. After a basepoint adjustment they are homotopic on the one-skeleton and then on the two-skeleton since \(\pi_2(Y)=0\). Their degree difference is consequently a sum of degrees of maps \(S^3\to Y\), one from gluing the two maps on each oriented three-cell along the common boundary. Every such map lifts to the universal cover of \(Y\). If \(\pi_1Y\) is infinite, this cover has zero ordinary top homology. If it is finite of order \(s\), each degree is divisible by \(s\). Here the difference is \(1-(-1)=2\). The infinite case is impossible, and the finite case would require \(s=2\), already excluded. No such prime exists. Thus \(Q=1\) and \(P=C_2\).

### A sufficient test on the words

On the quartet generators draw an edge for every certified equality \(x_i^u=x_j^v\) with \(u,v\) odd, allowing either sign. A connected component has a common odd power: for each vertex in it an odd power of its generator is the same element \(z\). This follows along a spanning tree by raising the previous common power and the new equality to suitable odd multiples. Each vertex in the component commutes with \(z\). If the component spans all generators, \(z\) is central. More generally it suffices that every generator outside it commute with an odd power of some generator in the component. Taking a further common odd multiple makes one \(z\) commute with all the exterior generators too. These equalities and commutations can be read directly from freely and cyclically reduced relators or certified separately in the presented group.

For a spanning component the comparisons already force rank \(m-1\) modulo two. A known relation \(x_i^{2s}=1\) with \(s\) odd rules out a lift to \(C_4\), so those comparisons and just one such relation certify the sphere regardless of all remaining words. Counting many such pairings on **one** fixed map would give a lower bound with the same entropy.

The [exhaustive checker](verify_odd_central_pairing_certificate.py) used only odd-power equalities and commutators visible in the cyclically reduced input words, without deriving additional identities. It certified all 6 and all 123 successful pairings on maps with two and four edges, respectively. At six edges it certified 7,722 of the 8,032 successes among 248,520 candidates. In all three censuses it also compared the binary test and the full odd-order splitting with the integral abelianizations of the two separate presentations. These small counts do not estimate the asymptotic size of the certified set.

The [Whitehead-graph bound](whitehead-graph-comparisons-in-the-symmetric-pairing-sum.md#a-limit-on-direct-algebraic-certificates) bounds this directly visible certificate by \(C^m\) across all input maps. A superexponential stock applying the centrality theorem would need other evidence for the odd central element.

### What remains detectable by two-block permutation actions

For any finite group \(T\), let \(W_T=(T\times T)\rtimes C_2\) with the two factors interchanged. The exact number of homomorphisms \(P\to W_T\) whose block action is \(\epsilon\) is
\[
                       |T|\,|\operatorname{Hom}(Q,T)|.
\]
Read the \(T\)-transports on the two vertices of the coset graph \(P/Q\). A based return on the first vertex gives a homomorphism \(Q\to T\). Fix an odd element \(w\) as path to the other vertex. One freely chosen \(T\)-transport on this path determines every arrow: close the arrow with the chosen paths to its initial and terminal vertices and evaluate the resulting element of \(Q\). Conversely the return homomorphism and this one transport are recovered from the arrows. Thus each return homomorphism has exactly \(|T|\) labelled extensions.

On the slice \(P_{\rm ab}=C_2\), the pairing fails precisely when a nonabelian finite simple \(T\) occurs as a surjective first-block return in such an action. Indeed \(Q\) is then perfect. If nontrivial, it is residually finite as a compact 3-manifold group, so some nontrivial finite image, and hence a finite simple quotient of that image, exists. Perfectness excludes cyclic simple quotients. Conversely a surjective return excludes \(Q=1\). For a specified simple \(T\), divide the number of labelled transports with surjective return by \(|T|\,|\operatorname{Aut}T|\) to count the distinct kernels in \(Q\) with quotient \(T\). The parity-only actions are the \(|T|\) extensions of the trivial return. [Residual finiteness of compact 3-manifold groups](https://www.maths.gla.ac.uk/~mpowell/Aschenbrenner-Friedl-Wilton-3-manifold-groups-final-version-031115.pdf#page=60)
