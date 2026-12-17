# Six tetrahedra per letter for a test on one permutation

Let \(S=(0\,1\,\ldots\,n-1)\), choose \(\pi\in S_n\), and put \(B=S\pi\) and \(\eta=\pi^2 B\), composing right to left. Apply these two tests.

1. Require \(c(\eta)+c(S\eta)=n+1\), where \(c\) counts all cycles.
2. Form the \(n\) cyclic triples \((B^{-1}j,j,\pi j)\). Whenever two triples, allowing rotations, agree in their first two entries, identify their third entries. Apply each equality throughout the list. Accept if every letter becomes equal.

If \(P_n\) permutations pass, the number of unmarked spheres satisfies
\[
                             S_{6n}\ge P_n/(288 n^2).                         \tag{1}
\]
Thus even an arbitrarily slowly diverging \(\log P_n/n\) suffices. The second test can also be replaced by proving that the group presented by the positive triples is cyclic of order three.

## The literal chart and group

Put \(2n\) tetrahedra in ring order \(R\), with alternate sites \(A_i,B'_i\), so \(R A_i=B'_i\) and \(R B'_i=A_{Si}\). Define the matching \(E A_i=B'_{\pi i}\) and put \(H=E R^{-1} E R E\). Substitution gives \(H A_i=B'_{\eta i}\). The permutation \(RH\) restricts to \(S\eta\) on the even sites and to \(\eta^{-1}\) on the odd sites. The first test says exactly that \(H\) is a noncrossing chord matching in \(R\)-order. Its one-vertex ribbon map has \(n\) edges and \(c(RH)\) faces. The equality is the genus-zero case, equivalently successive removal of adjacent matched sites.

Name the four faces \(L=0,R'=1,F=2,M=3\). Join \(R'\) at each site to \(L\) at its successor by the vertex permutation \((01)\). Pair the \(F\) faces along \(E\) by \((13)\), and the \(M\) faces along \(H\) by \((01)\). The direct \(L,R'\) strand winds once around the ring and kills its transport. Write \(z_i\) for the \(F\)-transport out of site \(i\), with \(z_{Ei}=z_i^{-1}\), and \(y_i\) for the corresponding \(M\)-letter.

At a spare face name the port meeting the other spare face 0, and those meeting \(R',L\) respectively \(+,-\). The ring rails pair \((i,+)\) with \((Ri,-)\). On \(F\) the phase exchanges 0 and \(+\), fixing \(-\). The path from terminal \(i\) crosses three \(F\) faces, leaving the sites
\[
                 i,\quad REi,\quad R^{-1}EREi=EHi .
\]
It ends at terminal \(Hi\). These \(n\) paths exhaust all \(3n\) crossings. The \(M\) phase joins terminal to terminal, identifying \(y_i\) with the path word up to the orientation of the \(M\)-edge. Its two remaining rails impose the face words of the chord matching \(H\) in the letters \(y\). For noncrossing \(H\) these kill all \(y_i\). An adjacent chord gives a singleton relation, and after killing that letter, deleting its two sites gives the smaller chord matching. Write \(a_i=z_{A_i}\). The word from \(A_i\) is \(a_i a_{B i} a_{\pi^{-1}\eta i}\), with \(\pi^{-1}\eta=\pi B\). The reversed path gives its inverse. Thus the exact remaining group is
\[
       Q_\pi=\langle a_0,\ldots,a_{n-1}\mid a_{B^{-1}j}\,a_j\,a_{\pi j}=1
                  \quad(0\le j<n)\rangle .                                   \tag{2}
\]

The second test uses ordinary group cancellation. If it identifies all letters, (2) reduces to \(a^3=1\); sending each generator to one in additive \(C_3\) gives the reverse surjection. To build the three-sheeted cover, retain the ring and \(M\) gluings in each sheet and lift each even-to-odd \(F\) gluing by adding one modulo three to the sheet. This realizes that epimorphism. The [dual graph group criterion](the-inverse-conjugate-slice-contains-every-sphere.md#the-remaining-test-on-a-graph-including-invariant-triples) applies to the truncated face pairing. Finite group implies zero rational first Betti number, hence every orientable boundary link has genus zero. The original triangulation is therefore closed after restoring its vertices. Its connected three-sheeted cover for \(Q_\pi=C_3\) has trivial group and is a sphere. The ordinary chart uses exactly \(6n\) tetrahedra in the cover.

Choose one ordered tetrahedron of that unmarked sphere above \(A_0\). The face names propagate uniquely because the vertex permutation is specified by the exiting face. Follow the \(R'\) transitions to read all \(2n\) sites in this first ring. The \(F\)-neighbours of the even sites are all on one second ring. Choose its site numbered zero, in at most \(2n\) ways. Reading the odd destinations in that ring recovers the full list of values of \(\pi\). There are at most \(24(6n)\) first choices, proving (1).

## Counts and an arithmetic restriction

The [verifier](verify_positive_triangle_permutation_family.py) exhausts the two tests. For \(n=1,\ldots,8\) the cycle test gives \(1,2,3,6,22,60,177,542\) permutations. Both tests give \(1,2,0,6,17,0,93,270\). It also constructs the three-sheeted triangulations and checks sphere recognition for every accepted input through \(n=7\).

When \(3\mid n\), (2) cannot give \(C_3\). Its exponent matrix has every row sum and column sum equal to three. On the integral lattice of coordinate sum zero it induces an endomorphism \(D\), and on the rank-one quotient it acts as three. Its determinant is therefore \(3\det D\). When \(3\mid n\), the constant vector mod three belongs to the reduced sum-zero lattice and is killed by \(D\bmod3\). The abelianization then has infinite order or order divisible by nine.

At all sizes coprime to three there are explicit successes. Choose \(\pi=S^h\) with \(3h+1=0\bmod n\). Then \(\eta=1\), \(B=\pi^{-2}\), and the rows are cyclic rotations of triples of successive letters in the full \(\pi\)-order. Consecutive rows identify letters at distance three, which connects the whole order. The [exact finite-group criterion](a-catalan-count-for-all-finite-positive-triangle-matchings.md) detects every cyclic outcome by one full-cycle check and bounds their number by the Catalan count, including arbitrary site matchings in this uniform phase.
