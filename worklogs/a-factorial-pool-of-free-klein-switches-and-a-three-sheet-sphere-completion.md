# A factorial pool of free Klein switches and a three-sheet sphere completion

Fix one numerical full cycle \(X\) on \(4k\) named sheets. Exactly
\[
                          \frac{(2k)!}{k!}
\]
fixed-point-free involutions \(s\) generate a free Klein four action together with \(b=XsX^{-1}\). For a fixed-point-free involutive difference between barbell readings this first test is necessary. The remaining tests require \(YsY^{-1}=s b\), planar restriction and the native filled group. A twelve-sheet example below gives an actual sphere on one side and a closed manifold with fundamental group \(C_3\) on the other, at the same fixed restriction. A bounded-degree universal cover suffices for the latter. [Fixed-action switch law](switches-and-cyclic-fibres-over-the-fixed-barbell-action.md) · [Native group and inverse](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md)

## Counting before the second conjugator

For two perfect matchings \(s,b\) of an even \(n\)-point set, exactly \(1/n\) of the permutations conjugating \(s\) to \(b\) are full cycles. To prove this, let \(W\) be the real zero-sum coordinate hyperplane. The determinant \(\det(I-g|W)\) equals \(n\) on a full cycle and zero on all other permutations. An additional cycle supplies an additional fixed direction. On a single cycle the determinant is the value at one of \((x^n-1)/(x-1)\).

For \(H=C(s)\), no positive exterior power of \(W\) has an \(H\)-invariant vector. Indeed \(W\) splits into the zero-sum space of pair sums and the space of pair differences. Flipping each matched pair independently forces every invariant wedge to involve only pair sums. The symmetrical group on the pairs has no invariant vector in their zero-sum space. In exterior degree two and above, the transposition of two indices in a wedge changes its sign without changing its index set, ruling out every invariant coefficient even in the full space of pair sums. Expanding the determinant as the alternating sum of exterior traces and averaging over the conjugator coset leaves only the constant term. The average determinant is one, proving the fraction.

On \(n=4k\) sheets there are \(n!/(4^k k!)\) free actions of a Klein group with its two ordered generators. Its equivariant automorphism group permutes the \(k\) regular orbits and translates each one independently. For every such ordered pair \(s,b\) there are \(2^{2k}(2k)!/n\) full cycles conjugating the first to the second. Division by \((n-1)!\), since the number is the same for each specified full cycle, gives the formula.

## An actual switch at fixed restriction

In degree twelve use sites from zero and the following image lists:
\[
\begin{aligned}
s&=(2,5,0,10,9,1,8,11,6,4,3,7),\\
Y&=(0,9,6,5,4,11,2,1,8,7,3,10),\\
Y'&=(8,7,2,10,11,4,6,3,0,9,1,5),\\
Z&=(5,1,0,3,2,4,11,7,6,10,9,8).
\end{aligned}
\]
Here \(X\) advances one position. Direct substitution gives \(YsY^{-1}=s b\) and \(Y'=bY=sYs\). In both cases \(T=X^{-1}Y\) (using \(Y'\) for the second reading) gives \(Z=T^{-1}YT\). Its nontrivial cycles \((0,5,4,2),(6,11,8),(9,10)\) are reverse noncrossing.

Write the twelve heights as \(a,b',c,d,e,f,g,h,i,j,k',l\) in numerical order. The native rows are \(h_{Zu}=h_u h_{Tu}\). On the first reading, the rows fixed by \(Z\) give \(i=e=a=1\). The others give \(f=l\), \(c=f^{-1}\), \(d=c\), \(k'=f^{-1}\), \(j=l^{-1}\) and \(j=k'c\). Thus \(c=c^2\) and all these letters vanish. The remaining rows \(k'=jg,\ l=gb',\ g=ih\) kill the last generators.

On the second reading the fixed rows give \(g=j=c=1\). The others give \(a=b'\), \(e=(k')^{-1}\), \(k'=i\), \(l=i^{-1}\), \(l=f\), \(a=i^{-1}\), \(f=ah\), \(e=fd\) and \(i=le\). Hence \(h=d=1\), and \(i^3=1\) is the one remaining relation. Conversely substituting these values with \(i\) a generator of \(C_3\) satisfies every native row. The second group is exactly \(C_3\).

The three planar residues in the auxiliary table give the compact orientable truncated manifold. Finite first homology forces spherical boundary by half-lives/half-dies. Capping by balls yields the closed triangulated manifold with the same fundamental group. Thus the first output is a 144-tetrahedron sphere and the second has a simply connected three-sheet universal cover, giving a 432-tetrahedron sphere. If a family of such \(C_3\) outputs is counted, an unmarked lifted triangulation on \(N\) tetrahedra has only \(O(N)\) possible quotient readings by a cyclic deck group of order three. Its automorphism is determined by the image of one ordered tetrahedron, and a single generator determines the deck group. [Native truncation and group criterion](proper-normally-generating-folds-and-the-small-barbell.md#transferring-the-local-gluings-to-an-auxiliary-face-table)

The [literal verifier](verify_free_klein_barbell_switches.py) checks the Klein actions, common restriction and both native tables. Regina 7.4 independently gives the two displayed groups and recognizes the first sphere. The factorial count here precedes the \(Y\)-conjugator and group tests; the displayed finite-group completion certifies one of those readings.
