# The fixed prime monodromy group at asymptotically the original coloured size

Write \(C_s\) for the number of connected four-coloured sphere triangulations with named colours, a chosen black shore, and \(s\) tetrahedra on each shore, up to colour- and shore-preserving isomorphism. Let \(D_p\) count the subclass at prime size \(p\) whose induced flag monodromy is the specified group \(P_p\) of order \(192|A_p|^{24}\), up to the block coordinates used to define it. There is a prime \(p=p(s)\), independent of the input, with \(p/s\to1\), such that for all sufficiently large \(s\)

\[
                 C_s\le 2p^4 D_p,\qquad D_p\le C_p.
\]

Consequently \(\limsup_s s^{-1}\log C_s=\limsup_{p\text{ prime}}p^{-1}\log D_p\), with infinite rates allowed. This preserves the per-tetrahedron rate within the four-coloured sector. For an arbitrary uncoloured triangulation, the prior flag subdivision supplies a four-coloured input. The fixed target has its standard regular \(S_4\) quotient on 24 blocks. [Definition and independence criterion for \(P_p\)](a-single-imprimitive-target-for-sphere-triangulations.md)

## Signs and the calibration sphere

Let \(f_i\) be the black-to-white matching of colour \(i\). Write the sign of the two-colour return \(f_j^{-1}f_i\) additively as \(v_i+v_j\). The vector \(v\in\mathbb F_2^4\) is defined up to its complement, so \(\sum_i v_i\) is intrinsic. A melon on colour \(i\) inserts two opposite chambers joined by the other three colours. Its two external \(i\)-edges replace the original edge. This adds one site per shore, changes \(v_i\) by one, and preserves the represented sphere. Thus \(t=s+\sum_i v_i\bmod2\) is invariant. [Coloured insertion and cycle update](prime-block-symmetric-monodromy-for-all-spheres.md#from-chambers-to-primes)

For a coloured connected sum remove a black chamber from one input and a white chamber from the other and match the four free faces by colour. The number of sites becomes \(s_1+s_2-1\). For any pair of colours, the two circuits through the removed chambers become one circuit and every other circuit persists. Since the new number of cycles is also one less than the sum, the two return signs add. These chambers are embedded tetrahedra because their four vertices have distinct colours. This operation gives the ordinary connected sum.

Take the flag subdivision \(L\) of the boundary of a 4-simplex. It has 60 chambers on each shore. All two-colour return signs are even, since the three nonconsecutive pairs \(02,03,13\) each have 30 transpositions and their pair signs determine the other three. The chamber graph of \(L\) has four different neighbours at every chamber, as its flags are the permutations of five vertices and its moves are the four distinct adjacent transpositions. Use a calibration sphere \(L\) if the input has \(t=1\), and \(L\#L\) if it has \(t=0\). The connected sum with this calibration sphere gives \(t=0\) in both cases. The calibrator has at most 119 sites and its chamber incidences away from the summing faces include many unchanged flags of \(L\).

Protect the four edges along the seam between the original input and the calibrator. Do all later insertions within the calibrator, away from that seam. In particular choose five edges with disjoint endpoints, one each of colours \(3,3,3,1,3\), where the adjacent chambers originally share exactly this one edge. Such edges exist within one copy of \(L\) away from the deleted chambers. For example, in a fixed colour the 60 edges form a matching. Avoid the four neighbours of each possible removed chamber and all endpoints of the four previous chosen edges. This excludes fewer than 60 candidate edges at every selection.

## One prime cycle with arbitrary old cycle types

Set \(w=f_2^{-1}f_0\). A colour-3 melon on a clean edge creates a fixed point of \(w\), the new black chamber with a direct return through colours 0 and 2. For each of the first two selected 3-edges, perform this insertion, then extend the new fixed point by a melon on colour 0 in the first case and colour 2 in the second. This gives two private 2-cycles of \(w\). Each has a chain of one melon on its designated colour, with an external edge ready for further insertions of that same colour. On the third selected 3-edge make only the initial insertion, reserving its fixed point.

Put \(X=\lfloor s^{2/3}\rfloor\). Uniformly for every input, for all sufficiently large \(s\) there exists a prime \(q\in[X/2,X]\) dividing no current cycle length of \(w\). Indeed the total of the distinct prime divisors of any cycle length \(d\) is at most \(d\), by multiplying the primes. Summing over cycles bounds the total by \(s+O(1)\). Consequently at most \(2(s+O(1))/X\) primes in the interval can divide a cycle length. The prime number theorem gives \(\sim X/(2\log X)\) primes there, more than this bound. Choose \(s\) large enough that \(q>16\). On the fresh reserved fixed point insert \(q-1\) melons in a colour-0 chain to obtain a single \(q\)-cycle. All other \(w\)-cycles persist. [Prime number theorem](https://people.math.harvard.edu/archive/113_fall_01/113pnt.pdf)

Let \(p(s)\) be the least prime above \(s+X+200\). The prime number theorem gives \(p(s)/s\to1\), since for every fixed \(\epsilon>0\) there is eventually a prime between \(x\) and \((1+\epsilon)x\). If \(u\) is the current number of sites, the remaining budget \(R=p-u\) exceeds 39. Let \(b_i\) be the actual current number of black-white pairs joined by exactly three edges missing colour \(i\). These counts include all original and newly inserted pairs. In particular the first insertion on a fresh fixed point opens its original three-edge pair. Computing \(b_i\) after this operation incorporates that loss.

Choose a representative of the current sign vector and put \(\epsilon_i=v_i+\mathbf1_{i=0}\bmod 2\). The desired extra counts \(n_i\) of melons have these parities. Their total \(R\) has the required parity because \(u+\sum_i v_i=0\bmod 2\) and \(p\) is odd. Set

\[
 n_i=\epsilon_i+2a_i\quad(0\le i\le2),\qquad
 n_3=R-n_0-n_1-n_2,\qquad 0\le a_i\le6.
\]

All \(n_i\) are nonnegative. Each equation \(b_i+n_i=b_j+n_j\) for \(i<j\) is a nonconstant affine equation in the three \(a_i\), hence excludes at most \(7^2\) of the \(7^3\) grid points. The six equations cannot exhaust the grid. Choose a point for which the four counts are pairwise distinct.

Perform the extra colour-0 and colour-2 insertions on the designated chains of the two private 2-cycles. They only lengthen these cycles to sizes at most \(2+13=15<q\). Perform the extra colour-1 and colour-3 insertions on the last two clean selected edges of those colours, extending on the same external colour each time. They only add fixed points to \(w\). Every padding insertion increases exactly its own missing-colour count by one. In fact its opened edge is initially either a clean single edge or the external connecting edge of an existing homogeneous chain. Thus no triple is opened and exactly one new triple is created. The final sign is \(\chi_0\): a two-colour loop has odd sign exactly when it uses colour 0.

## Block group and decoding cost

The result is connected, giving transitive monodromy on \(p\) sites. No other cycle length of \(w\) is divisible by \(q\), so raising \(w\) to the least common multiple of all the other lengths produces one \(q\)-cycle and fixes its complement. The degree \(p\) is prime and the support has at least three fixed points. Jordan's theorem gives \(A_p\) in the image, and \(\chi_0\) supplies an odd permutation. Thus the image on one block is \(S_p\). Since the four missing-colour triple counts are distinct, no nonidentity deck permutation of the base four edges can identify this cover with its pullback, including a deck permutation interchanging shores. The fixed-target theorem now gives precisely \(P_p\) on the flags. [Jordan's theorem, Theorem 1.1](https://arxiv.org/abs/1209.5169) · [Independence of the 24 alternating factors](a-single-imprimitive-target-for-sphere-triangulations.md#independence-of-the-24-alternating-factors)

Forgetting the seam loses at most \(2p^4\) choices. Select its four edges, one of each named colour, and its original side. Deleting the edges separates the punctured original input from the punctured modified calibrator. Each is face-connected, since removing an embedded chamber from a connected triangulated closed 3-manifold leaves a connected manifold with boundary and a connected dual graph. Reinsert a chamber on each side using its four named colours. This recovers the original on the chosen side, regardless of existing melons or large histogram entries in the input. With unnamed colours and shores one may multiply the decoding cost by 48. This proves the inequalities and the equality of the extended-real limsups.

The [native matching check](verify_asymptotically_isometric_prime_block.py) exercises both calibration choices, inputs with existing melon chains, all six signs, the unique divisible cycle and exact four-colour recovery. The growth transfer does not estimate the number of prime epimorphisms satisfying the sphere relations.
