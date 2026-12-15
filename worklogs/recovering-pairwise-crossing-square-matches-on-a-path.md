# A recoverable matching in the first block and simultaneous repairs in the second

Put \(2j\) red edges on an ordered path. Each has a left dart \(L_i\) and a right dart \(D_i\), indexed by \(0\le i<2j\). The \(4j\) sites of the first block are these darts. The red involution \(R\) exchanges \(L_i,D_i\). The blue involution \(V\) exchanges \(D_i,L_{i+1}\) for each internal adjacency and fixes \(L_0,D_{2j-1}\). The black incidence graph is a path. In the [doubled construction](two-return-stars-in-one-imprimitive-parent-suffice.md) the complete triangulation uses \(16j\) tetrahedra.

Choose any perfect matching of the \(2j\) red edges. On each matched pair \(i,k\), the first-block transport \(A\) exchanges their dart sets with either of the two offsets. The paired darts make a four-site orbit of \(\langle A,R\rangle\), and \(A\) commutes with \(R\). Consequently the white shore remains a tree regardless of the second-block permutation \(B\). Its reduced old tree is given by \(R,AVA^{-1}\), conjugate to the black tree. There is an independent choice of \(B\) for each input matching.

**Counting.** If \(M_j\) different path matchings each admit one choice of offsets and one \(B\) giving a sphere, then
\[
                            S_{16j}\ \ge\ M_j/96 .
\]
Indeed the doubled black template intrinsically distinguishes the old block. Its full face cycle has a unique invariant partition into two equal blocks, and its red rotation moves only the old one. The centralizer acts there through automorphisms of the original path, of order at most two. Its action on the new block is determined by commutation with the blue rotation. The marked output therefore determines the matching up to path reversal. There are at most 48 colour and shore choices on an unmarked connected output. This argument also bounds the loss when counting different \(B\)'s on one fixed matching.

The possible matchings number \((2j-1)!!\). Even restricting to matches from the first \(j\) edges to the last \(j\) leaves \(j!\) possible inputs. Thus the lower-bound question in this family concerns **existence of a repair per matching**. Multiplicity among the repairs of a single matching is unnecessary. This is a sufficient construction for the unrestricted problem.

## Simultaneous operations on paired darts

Write \(P=AV\) and use an old generator \(a_s\) and a new generator \(b_s\) per dart \(s\). The within-old families \(\mathcal W(A),\mathcal W(AR)\) give one infinite cyclic generator per square, freely across squares: both darts of its first red edge carry \(z\), and both of its matched edge carry \(z^{-1}\). This follows from the two distinct perfect matchings \(A,AR\) of the four darts. In particular \(a_{Rs}=a_s\).

Let \(B\) switch an arbitrary subset of the **two-cycles of \(P\)** and fix the other darts. Write \(J\) for its moved sites. The complete [positive presentation](positive-cycle-presentations-on-tree-shore-maps.md) reduces to

1. the old square generators above and all the old \(P\)-cycle words in \(a_s\),
2. one word per cycle of \(PBR\), read in its actual cyclic order, using \(a_s\) at \(s\) if \(Rs\notin J\), and the empty word otherwise.

For the proof, \(\mathcal W(B)\) kills every inactive new letter and makes each switched pair inverse. Before switching, the first alternating family on the old sites reads \(a_s b_{Bs}\) along \(PB\). If \((u,v)\) is switched, the old return \(P\) had the two-cycle \((u,v)\), and \(PB\) now fixes both sites. The new equations \(a_u b_v=a_v b_u=b_u b_v=1\) are equivalent to the original \(a_u a_v=1\) together with \(b_u=a_u,\ b_v=a_v\). Different switches use different letters. The second alternating family reads \(a_s b_{BRs}\) along \(PBR\). When \(Rs\) is active this product is \(a_s a_{Rs}^{-1}=1\). This proves the reduction for every matching and every simultaneous subset of switches. Triviality of the resulting group is equivalent to spherehood.

## All \(j\) matched pairs cross one another

Take the matching \(i\leftrightarrow i+j\), with offsets preserving left and right. All \(j\) chords cross each other in path order. We now give simultaneous repairs for every \(j\), with at least \(2^{j-2}\) distinguishable labelled repairs for \(j\ge2\).

Indices in the formulas that follow are taken modulo \(2j\). Except at \(i=j-1,2j-1\), the permutation \(P\) has a two-cycle
\[
                           E_i=(D_i,L_{i+j+1}).
\]
This follows by applying \(V\) and then the shift \(A\) to both darts. The \(P\)-words for \(i=0,\ldots,j-2\) identify all \(j\) square generators with one generator \(z\), for every permitted set of switches. Thus an occurrence with index \(i<j\) reads \(z\), and one with index \(i\ge j\) reads \(z^{-1}\).

For odd \(j\), before any switches the opposite return \(H=PR\) has one cycle on all the \(L_i\) with even \(i\). On these indices it advances by \(j+1\) modulo \(2j\); the terminal exception \(i=2j-1\) never occurs, and \(\gcd(2j,j+1)=2\). The cycle has one more occurrence of \(z\) than of \(z^{-1}\). Now independently switch any of the \(E_i\) with \(i\) odd and \(i\ne 2j-1\). A switch changes only the successors and the letters at \(L_i,D_{i+j+1}\) in the opposite family. Hence the entire displayed old cycle survives with exactly the same word. Its relation kills \(z\). This gives \(2^{j-1}\) sphere repairs at once.

For even \(j\), first switch \(E_0\). There is then a cycle starting
\[
 L_0,\ D_0,\ L_j,\ L_1,\ L_{j+2},\ L_3,\ \ldots,\ L_{2j-2},\ L_{j-1},\ L_0 .
\]
Indeed the first switch sends \(L_0\) to \(D_0\), the left endpoint of the path gives \(D_0\mapsto L_j\), and thereafter the left indices advance by \(j+1\). There are \(j\) terms starting with \(L_j\), alternating between the two banks. The switch suppresses the letter at \(L_0\); the other suppressed dart \(D_{j+1}\) is outside this cycle. The relation thus reads \(z\) from \(D_0\), with zero net exponent from the alternating terms. Independently switch any \(E_i\) with \(i=2,4,\ldots,j-2\) or \(i=j+1,j+3,\ldots,2j-3\). Their changed darts avoid this cycle, and its relation still kills the last generator. There are \(j-2\) such independent switches.

The first-block construction therefore supports arbitrarily many mutually interleaved pairs, all readable on the output. It also retains an independent binary choice per selected second-block switch. The matching \(i\leftrightarrow i+j\) specifies a single relative order of the two banks. To get the desired divergent logarithmic rate from this register one needs sufficiently many different relative orders, for example \(\exp(j f(j))\) with \(f(j)\to\infty\), that each admit a sphere repair.

The [verifier](verify_crossing_square_path_repairs.py) checks the protected cycle, exponent and native sphere recognition on every prescribed subset through seven matched pairs. The [quartet-local search](quartet-local-phases-over-paired-red-positions.md) includes certificates for all 105 ordered matchings of eight positions.
