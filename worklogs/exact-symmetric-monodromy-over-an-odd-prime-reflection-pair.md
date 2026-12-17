# Exact full symmetric sphere counts in prime degree

Let \(p=2m+1\ge5\) be prime. Fix \(a(i)=-i,\ b(i)=1-i\) on \(\mathbb F_p\) and allow every involution \(x\). The counts of sphere completions \((1,a,b,x)\) up to simultaneous relabelling are as follows, with \(M=\binom{2m+1}{m}\).
\[
\begin{array}{c|ccc}
 & S_p & A_p & D_{2p}\\ \hline
 m\text{ odd} & M-3&0&3\\
 m\text{ even}&mM/p&(m+1)M/p-3&3 .
\end{array}
\]
Here \(D_{2p}\) has order \(2p\). The three dihedral connectors are \(1,a,b\). The centralizer of the retained pair is trivial, so these counts also give the exact conjugate-record contributions. Forgetting colours and shore costs at most 48 readings. At \(p=3\) the retained group itself equals \(S_3\).

Put \(\delta=ab,\ y=ax,\ G_0=\langle\delta,y\rangle,\ G=\langle a,b,x\rangle\). Spherehood and involutivity require \(y\) noncrossing on \(\delta\) and \(aya=y^{-1}\). The permutations \(y,y^{-1}\delta,\delta^{-1}\) have product one, the last is full and their transposition lengths sum to \(2p-2\). Thus \(G_0\) is a polynomial monodromy group in characteristic zero. Indeed the connected cover specified by the tuple has genus zero and one point over infinity, giving a polynomial after choosing that point as infinity. Prime degree implies primitivity. Müller's complex classification in §2 gives cyclic, dihedral, alternating or symmetric image, except in a finite list of degrees. The only exceptional prime degrees are 7, 11, 13, 23 and 31. [Müller, *Primitive Monodromy Groups of Polynomials*](https://ypfmde.github.io/Papers/mon.pdf)

A cyclic or dihedral \(G_0\) normalizes the translation group, as does \(a\). In its affine normalizer the only involutions \(x\) are the identity and the reflections \(i\mapsto c-i\). For \(c\notin\{0,1\}\) both \(ax\) and \(bx\) are nonidentity translations, so their cycle counts sum to two rather than \(p+1\). The three other connectors pass and give \(D_{2p}\).

At the five exceptional primes apply Jones's regular-cycle classification to the completed \(G\), which contains both \(\delta\) and \(a\). At 7, 11, 23 and 31 the nonaffine ambient possibilities missing \(A_p\) are respectively \(\mathrm{PGL}_3(2)\), \(\mathrm{PSL}_2(11)\) or \(M_{11}\), \(M_{23}\), and \(\mathrm{PGL}_3(5)\) or \(\mathrm{PGL}_5(2)\). They are simple nonabelian and so consist of even permutations. The retained \(a\) is odd in all four degrees. [Jones, Theorem 1.2(1)](https://arxiv.org/pdf/1209.5169)

At 13 the only nonaffine alternative missing \(A_{13}\) is \(\mathrm{PGL}_3(3)\). Its 13-cycle has a linear lift of order 13 since the scalar kernel has order two. The eigenvalues of this lift are \(\lambda,\lambda^3,\lambda^9\) for a primitive thirteenth root in \(\mathbb F_{27}\), since 3 has order three modulo 13. A projective conjugation to the inverse would conjugate the lift to its inverse times a scalar. The negative scalar gives order 26 and the positive scalar gives a different eigenvalue set. Yet \(a\delta a=\delta^{-1}\). This exhausts the exceptional primes.

Every remaining completion therefore contains \(A_p\). For odd \(m\), \(a\) is odd. For even \(m\), only \(x\) can be odd and all three discarded connectors are even. With \(2t+1\) fixed points, \(x\) has \(m-t\) transpositions. The signed difference \(\sum_t(-1)^t B_{m,t}\) in the [fixed-point inventory](counting-the-whole-involution-slice-over-two-reflections.md) equals \(\operatorname{Cat}_m=M/p\), proving the table.

The [GAP enumeration](verify_reflection_monodromy_gap.py) obtains symmetric counts 4, 32, 459 and 792 at 5, 7, 11 and 13 sites. At nine sites it finds 48 symmetric, 60 alternating and 18 smaller images. The prime-degree theorem classifies this retained pair. The [universal pair](the-inverse-conjugate-slice-contains-every-sphere.md) has a different relative cycle structure.

## The entire sum with arbitrary third permutation

Let \(C_j=\operatorname{Cat}_j\). There are exactly \(C_p\) sphere connectors among all \(p!\) permutations \(x\). The exact monodromy counts are
\[
\begin{array}{c|ccc}
 & S_p & A_p & D_{2p}\\ \hline
 m\text{ odd} & C_p-p-2&0&p+2\\
 m\text{ even}&(C_p-C_m)/2&(C_p+C_m)/2-p-2&p+2 .
\end{array}
\]

Changing reference colour to \(a\) gives matchings \(1,\delta,a,y\), where \(y=ax\) now ranges over all permutations. The reflection \(a\) is noncrossing because its chords are nested in the cyclic order of \(\delta\). The [two-page criterion](two-planar-permutation-maps-and-the-remaining-sphere-relators.md) therefore gives a sphere exactly when \(y\) is noncrossing on \(\delta\). This gives the total \(C_p\). The preceding classification applies to every such \(y\), so any completed group missing \(A_p\) is affine. Write an affine page as \(y(i)=u i+v\). For \(u=1\), both \(y\) and \(y^{-1}\delta\) are translations. Their cycle counts sum to \(p+1\) precisely for \(y=1,\delta\). For \(u\ne1\), each map has one fixed point and \((p-1)/\mathrm{ord}(u)\) further cycles. The sum is \(p+1\) exactly for \(u=-1\). This gives the \(p\) reflections in addition to the two translations. Each completed group is \(D_{2p}\).

For odd \(m\) the retained \(a\) is odd. For even \(m\) all affine exceptions are even, and the symmetric count equals the number of odd noncrossing permutations \(y\). The signed Catalan difference is \((-1)^m C_m\) by the root-block series in the [monodromy estimate](typical-monodromy-of-a-noncrossing-sphere-connector.md). Thus the unrestricted symmetric contributions at 5, 7, 11 and 13 sheets are 20, 420, 58,773 and 371,384.
