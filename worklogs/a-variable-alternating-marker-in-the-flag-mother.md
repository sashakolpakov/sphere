# Forcing the alternating modular image with sublinear overhead

Start with any \(n\)-site flag action with free finite factors and transitive \(P=\langle b,t\rangle\), with no bound on the widths of the cycles of \(p=b^{-1}t\). A substitution adds \(O(\sqrt{n\log(2n)})\) sites and gives \(\operatorname{im}(P)=\operatorname{im}(\Gamma)=A_{n'}\) on the resulting sites. It preserves the entire stabilizer quotient by based returns. At each input size the number of possible readings of any output is polynomial in \(n\). An alternative elementary construction adds \(o(n)\) sites with \(\exp(o(n))\) readings.

Thus the upper exponential rate of the one-vertex sphere count, finite or infinite, is unchanged upon restricting to actions with full alternating image already on the modular subgroup. Indeed each such action belongs to the original count, and the forward construction bounds the original count by a subexponential multiple of a sum over \(n'=n+o(n)\). Sizes here are numbers of flags, twelve per tetrahedron. The standard bounded ambiguity of forgetting orientation applies in both counts. The result transfers a growth rate; the proof does not assume that it is unbounded.

## The repeated permutation table

Use \(A=a,B=ab,C=at\) and the literal sixty-site piece, its three exposed pairs at site 37, and its insertion from the [fixed alternating marker](full-alternating-image-already-in-the-modular-subgroup.md). Each insertion preserves the finite factors, modular transitivity and the stabilizer quotient. Start with the piece, insert \(k\) further copies at its original site 1, and one further copy at its original site 0. Keep \(k\ge2\) even. The resulting open marker at the original site 37 has \(60(k+2)\) sites. Put \(q=8k+15\).

Its two long \(BC\) circuits have length \(q\), and all others have length at most nine. The six exposed circuits are unchanged and meet the exposed sites just once each. Let \(R\) act as \(p=BC\) on the two long circuits and identically elsewhere. With \(b=A^{-1}B\) define
\[
    S=bRb^{-1},\qquad T=b^{-1}Rb,\qquad W=S^{-2}TR^3.
\]
The nonfixed cycles of \(W\) have lengths
\[
                   3,\qquad 4,\qquad 12k+4,\qquad 18k+49.
\]
The three-cycle is \((9\ 10\ 11)\), also a cycle of \(b\), and \(p^{4k+8}(10)=11\) on one of the long circuits. Site 1 lies on a long circuit. The open marker can be joined to the host at any named face. All these statements about its internal arrows survive opening at 37.

### A finite proof of the cycle formulas for every even length

The full calculation is given by the [translation and end-table verifier](verify_variable_alternating_flag_marker.py). Here are the translation rules underlying the infinite-length step. Number the copies inserted at site 1 by \(j=1,\ldots,k\) in insertion order. Put \(L=(37,44,45)\), \(M=(54,59,50)\). Between adjacent copies the only changed pairs are \((j,L_i)\leftrightarrow(j+1,M_i)\). The original triple \((1,9,8)\) attaches to \((k,L)\), and its old partners to \((1,M)\). The final copy attaches separately at the original triple of 0. These formulas follow by one induction on the three disjoint pair switches in an insertion.

On a two-sided sequence of identical copies write a permutation arrow as \((j,r)\mapsto(j+d(r),f(r))\), where \(r\) is one of the sixty roles. For each role cycle of \(f\) add up the displacements \(d\). For \(p\) the nonzero totals occur on the following cycles, listed by first role:
\[
\begin{array}{c|rrrrrr}
 \text{first role}&14&21&37&42&44&47\\
 \text{role cycle length}&4&4&2&2&2&2\\
 \text{total displacement}&-1&1&1&-1&1&-1
\end{array}
\]
All other \(p\) cycles stay inside their copy. The long circuits in a finite string traverse exactly these six types in its interior. This follows by following the six one-way paths between the two ends in the finite table: lengthening the string preserves each incoming-to-outgoing connection because their displacements have absolute value one. The end table at \(k=32\) has two such circuits, both of length \(8k+15\). Adding two copies increases each by sixteen, and increases the directed distance from 10 to 11 by eight. The other new circuits have widths at most nine. The boundary reads at 37 occur entirely in the original copy. This also determines \(R\) without doing a length-dependent test: retain the moving role cycles just listed in the interior, and retain the indicated two paths in the end tables.

Computing \(W\) now requires only six applications of \(R^{\pm1}\); \(b\) never changes copy. Outside a fixed margin at each end the table is translation invariant. For \(W\) all zero-displacement role cycles are fixed roles. The other cycles have the following data:
\[
\begin{array}{c|rrrrrr}
 \text{first role}&12&13&21&22&42&43\\
 \text{role cycle length}&6&6&6&6&3&3\\
 \text{total displacement}&-2&2&2&-2&-2&2
\end{array}
\]

For precision, assign each role on a cycle its height, the cumulative displacement from its first role. Subtracting the height from the copy index makes every arrow preserve that adjusted index except the last arrow on the role cycle, which adds the total displacement. In the interior insert two consecutive adjusted levels in every role. A moving cycle of displacement \(\pm2\) traverses the inserted levels with its incoming and outgoing parity unchanged, adding one period of roles on each affected traversal. A moving cycle of displacement \(\pm1\) adds two periods. The connections between the two finite ends, the incoming parity, and the list of such traversals for every end circuit are consequently independent of how many such two-level insertions have been made. Cycles supported entirely inside a new band have total displacement zero. This argument also applies to a specified subarc of an end circuit, such as that from 10 to 11.

The verifier multiplies the permutations at \(k=32,34\), deletes two adjusted levels in the middle, and checks the first-return permutation on every retained site. Its increments on the two nonconstant \(W\)-cycles, in increasing order of their old lengths, are 24 and 36. It also checks the identity of the three-cycle and the two-cycle increments and arc distance for \(p\). The heights in the \(W\) table have absolute value at most two, so this band lies outside both six-step end margins. Repeating the same insertion proves all formulas above for \(k\ge32\) even; direct multiplication for the even lengths from 2 through 30 supplies the remaining cases.

## From an isolated return to the full alternating image

If \(q\) is coprime to every other width then \(R\) is a power of the actual \(p\), by the Chinese remainder theorem. The three lengths besides 3 in the table for \(W\) are prime to three. A power of \(W\) therefore gives the three-cycle or its inverse as an element of \(\operatorname{im}(P)\).

Join the three sites in the support of each \(P\)-conjugate of this cycle. Components are permuted by \(P\). The component containing 9,10,11 is stabilized by \(b\), by \(p^q\) fixing site 10, and by \(p^{4k+8}\) sending 10 to 11. Since \(2(4k+8)-q=1\), it is stabilized by \(p\). Transitivity of \(\langle b,p\rangle\) makes it the whole set. Connected three-cycle supports generate the alternating group, as in the fixed-marker proof. All the original flag generators are even, giving the image assertion.

## A single insertion of order square root times a logarithmic factor

Fix an original site and insert the variable marker there. The old widths are increased at the exposed positions by the same numbers \(2,4,2\) on each side for every \(k\), and any formerly repeated visits are counted with multiplicity. Their total after this change is at most \(n+16\), and the remaining internal widths other than \(q\) are at most nine. For \(x>9\) there are at most \((n+16)/x\) primes above \(x\) dividing the modified old widths. Indeed the sum of the distinct prime divisors of any integer greater than one is at most that integer.

The prime number theorem in the fixed progression \(15\bmod 16\) supplies asymptotically \(x/(8\log x)\) primes in \([x,2x]\). Taking \(x=C\sqrt{n\log(2n)}\) with a sufficiently large fixed \(C\) leaves an available prime \(q\) for all sufficiently large \(n\). The finitely many smaller sizes admit a fixed enlarged bound. For this \(q\), \(k=(q-15)/8\) is even. The preceding isolation proof applies after the single insertion. The asymptotic used here is the ordinary fixed-modulus theorem. [Prime number theorem for arithmetic progressions, Theorem 2.1](https://academic.csuohio.edu/soprunov-ivan/wp-content/uploads/sites/93/2023/02/primes.pdf)

Given the output and input size, \(k\) follows from the size difference. Site 1 of the open marker has at most \(2q\) readings because precisely two circuits have width \(q\). From its image follow the known \(A,B\) and internal \(C\) arrows in the connected open marker to identify every marker site. Restoring the three original pairs recovers the input up to simultaneous renaming. This gives the stated polynomial multiplicity.

## An elementary choice at every input size

Here is an alternative requiring only the elementary primorial estimate. Let \(z=\lfloor\sqrt{\log(n+2)}\rfloor\), \(M=\prod_{\ell\le z,\ \ell\;\mathrm{prime}}\ell\), \(q=16M-1\). Then \(q=8k+15\) for even \(k\), no prime factor of \(q\) is at most \(z\), and \(q=n^{o(1)}\). Also the number \(v\) of its distinct prime factors is \(O(z/\log z)\). For the latter two estimates use \(\log M=O(z)\): the primes in \((2^{h-1},2^h]\) divide the middle binomial coefficient of \(2^h\), whose logarithm is at most \(2^h\log 2\), and summing over dyadic intervals suffices.

Attach the long marker first. Ignore its two long circuits. Any other width sharing a factor with \(q\) now exceeds \(z\). It comes from an original host circuit since the other marker-internal widths are at most nine. For large enough \(z\) it contains an original site off the initial joining face: the original circuit was extended by at most eight and that face has only six exposed sites. Choose such a site on a bad circuit and take its original paired face.

Insert \(j\) copies of the basic sixty-site piece, always at this same host-side site. The affected physical widths are \(w_i+c_i j\), with \(1\le c_i\le8\) and at most six widths, by the six single-exposure paths of the basic piece. In particular each new exposed pair continues along the same old circuit as the pair it just replaced. All new independent widths are at most nine. Among \(1\le j\le6v+1\) there is always a choice making every affected width coprime to \(q\): each prime dividing \(q\) exceeds \(z>6v+1\) eventually and forbids at most one value per affected width. This step removes a bad width without introducing any new one. A previously repaired width remains coprime after all subsequent steps, even when affected again. Thus the old face for a new step has never been chosen previously, since each width on a previously chosen face has already been repaired. All chosen faces are distinct from the initial marker face.

There are at most \((n+16)/z\) initially bad circuits. The total added site count, including the long marker, is \(O(q+n/\log z)=o(n)\). After all repairs \(R\) is isolated and the alternating conclusion follows. For bounded sizes use any fixed available prime and the single-insertion construction.

For recovery, mark a root of the long marker and one root in every repair copy. The total number of repair copies is \(u=o(n)\), so even arbitrary sets of \(u\) sites cost \(\exp(o(n))\) choices at this fixed size. The long root costs a polynomial factor. Each marked copy is read from its root along its own known internal arrows; only its six original exposed sites have been edited externally. Repeated insertions at a face produce a chain, with the same host side at every insertion. After marking all these disjoint copies, bypass each chain from the host side, reversing the pair switches. Equivalently trace the exposed pairs through the identified copies to reconstruct the three old pairs on that face. No ordered list of the \(u\) roots is needed. The long piece is removed by its known connected internal table. This proves the stated reading bound for the elementary construction.
