# Three-cycle transfer of square words

Take \(q\ge1\) squares with ports \(0,1,2,3\) in cyclic order on each square. Fix the matching \(R=(01)(23)\) and the matching \(B=(03)(12)\) on every square. Let \(\sigma\) be a permutation of all \(4q\) ports. Assume \((\sigma,R)\) and \((\sigma,B)\) are each transitive, with
\[
 c(\sigma)+c(\sigma R)=c(\sigma)+c(\sigma B)=2q+2 .
\]
Here \(c\) counts cycles, including fixed points, and the rightmost permutation acts first. Give each \(\sigma\)-cycle a letter, pinning one letter to the identity. On a square write \(a,b,c,d\) for its port letters in order, allowing equal letters. Its old square relator is \(r=c^{-1}ba^{-1}d\), a cyclic conjugate of the inverse of \(ab^{-1}cd^{-1}\). These are the permutation data in the [fixed Klein action](two-commuting-involutions-and-one-long-cycle-for-every-sphere.md).

There is a lift to \(3q\) indices in the cubic mother \(\Lambda=S_3*_{C_2}S_3\), with one three-cycle of \(\tau\) per square. Its exact filled group has the old cycle letters, one new letter \(z\) per square, and the following relators.

* On each square impose \(z^2=r\). Define \(Q=c^{-1}b\) and \(w=Q^{-1}zQ\).
* Label the four ports \(w^{-1},w,z^{-1},z\) in order. Impose the reverse product of those labels on each \(\sigma\)-cycle.

All four connected permutation Euler tests hold under the stated input hypotheses. The remaining sphere test is triviality of this presentation. Killing all \(z\)'s recovers the old square group. If the exterior rows successively expose a single occurrence of one remaining \(z\), with either sign and allowing conjugation by old letters, they kill all the \(z\)'s they expose. If they expose every square, the lifted group is the old group.

## The packet in the mother action

Use the [four-cycle action](two-four-cycle-rotations-in-the-cubic-mother.md). In one square number its twelve sites by \(4i+j\), with \(i=0,1,2\) and \(j=0,1,2,3\) denoting \(A_i,B_i,a_i,b_i\) in that order. Take \(\tau=(0\,1\,2)\) on the indices. Writing \(i^-=\tau^{-1}i\), the rotations are
\[
 U=\prod_i(A_i\,B_i\,a_{i^-}\,b_{i^-}),\qquad
 W=\prod_i(A_i\,b_i\,a_{i^-}\,B_{i^-}).
\]
Let \(\nu\) advance by \(\tau\) on the \(A,a\) sites and by \(\tau^{-1}\) on the \(B,b\) sites. Use one disjoint copy of the following data per square.
\[
 V_0=(0\,4)(1\,3)(2\,10)(5\,11)(7\,9),\qquad
 (p_0,p_1,p_2,p_3)=(10,5,8,7).
\]
Extend \(\sigma\) to the sites by permuting these ports and fixing all other sites. Take \(V=\sigma V_0\).

For each local permutation \(F\) below, the cycles of \(\sigma F\) meeting the ports come from composing its port return on the left by \(\sigma\). The other cycles persist.

| \(F\) | First return on the four ports | Cycles missing all ports per packet |
|---|---|---:|
| \(V_0\) | identity | 3 |
| \(V_0\nu\) | identity | 3 |
| \(V_0 U\) | \(R\) | 4 |
| \(V_0 W\) | \(B\) | 4 |

Thus \(c(V)=c(V\nu)=3q+c(\sigma)\), \(c(VU)=4q+c(\sigma R)\), and \(c(VW)=4q+c(\sigma B)\). Since \(U,W,U^{-1}\nu,\nu^{-1}W\) are each products of \(3q\) four-cycles, these counts give Euler sum \(12q+2\) for each chart below.

Connectivity can also be checked before \(\sigma\) is chosen. For each pair \((F,G)\) in the next table, remove all arrows of \(F\) arriving at a port and retain every \(G\) arrow. In a single packet the two remaining undirected components are as displayed. For each component the targets of its removed arrows are precisely its own ports.

| \(F\) | \(G\) | Sites in the component containing 10 | Port sets of the two components |
|---|---|---|---|
| \(V_0\) | \(U\) | \(0,1,2,3,4,5,10,11\) | \(\{0,1\},\{2,3\}\) |
| \(V_0\) | \(W\) | \(0,1,2,3,4,7,9,10\) | \(\{0,3\},\{1,2\}\) |
| \(V_0U\) | \(U^{-1}\nu\) | \(0,3,5,10\) | \(\{0,1\},\{2,3\}\) |
| \(V_0\nu\) | \(\nu^{-1}W\) | \(0,1,7,10\) | \(\{0,3\},\{1,2\}\) |

The last column uses the numbering within each old square. Across packets the replacement arrows join each old port component to the component of its \(\sigma\)-image. Hence the first and third connectedness tests are exactly transitivity of \(\langle\sigma,R\rangle\), and the second and fourth are exactly transitivity of \(\langle\sigma,B\rangle\).

## Native reverse words

Each internal \(V_0\nu\)-cycle carries its own letter. In site notation the cycles are
\[
 (0)_u,\ (1\,7)_d,\ (2\,6)_v,\ (3\,5)_b,\ (4\,8)_c,\ (9\,11)_h,\ (10)_a .
\]
On gluing, the four port cycles have the letters of their corresponding \(\sigma\)-cycles. The four-cycle return formula gives the following words. A row that meets a port is started there before reading in reverse. Such a row contributes one factor to the corresponding exterior word.

| \(V_0\)-cycle in starting order | Reverse word |
|---|---|
| \((0\,4)\) | \(a^{-1}d v^{-1}c v^{-1}b a^{-1}u\) |
| \((1\,3)\) | \(d^{-1}a u^{-1}d\) |
| \((6)\) | \(h^{-1}v\) |
| \((10\,2)\), port 0 | \(b^{-1}v d^{-1}a\) |
| \((5\,11)\), port 1 | \(b^{-1}v c^{-1}b\) |
| \((8)\), port 2 | \(v^{-1}h v^{-1}c\) |
| \((7\,9)\), port 3 | \(c^{-1}h h^{-1}v\) |

The second and third internal words give \(u=a\) and \(h=v\). Set \(z=c^{-1}v\). The first internal word now states \(a=d z^{-2}c^{-1}b\), equivalently \(z^2=c^{-1}ba^{-1}d\). Using this equation in the port-0 word gives \(b^{-1}c z^{-1}c^{-1}b=w^{-1}\). The other three port words reduce directly to \(w,z^{-1},z\). A \(V\)-cycle follows the local segments in forward \(\sigma\)-order, so the reverse word multiplies their contributions in reverse \(\sigma\)-order. The substitutions are invertible before or after identifying the old cycle letters.

The index action also retains the square data. The cycles of \(\tau\) recover the packets. Choose their origins at a cost of at most \(3^q\). This identifies \(V_0\), the ports and their old square order, so \(VV_0^{-1}\) recovers \(\sigma\). The unmarked transfer in the four-cycle construction therefore sends a stock of distinct passing square inputs to \(S_{18(39q+1)}\) with total multiplicity at most \(\exp(O(q))\).

## Integral and binary rank

Write \(p=c(\sigma)-1\) and let \(M\) be the \(q\)-by-\(p\) signed incidence matrix with row \(-e_a+e_b-e_c+e_d\). The pinned letter contributes zero. Write \(x\) for the old letters and \(z\) for the square letters in additive notation. The abelianized equations are
\[
                    2z=Mx,\qquad M^{\mathsf T}z=0 .
\]
The omitted exterior equation is the negative of the sum of the others because every square contributes its \(z\) twice with each sign. This omission is used only after abelianization.

With columns ordered as \(z,x\), the integer matrix is
\[
 \begin{pmatrix}2I_q&-M\\ M^{\mathsf T}&0\end{pmatrix}.
\]
Taking its Schur complement over the rationals gives determinant \(2^{q-p}\det(M^{\mathsf T}M)\), including zero when \(p>q\). In particular a balanced input \(p=q\) gives determinant \((\det M)^2\). The binary first Betti number is \(p+q-2\operatorname{rank}_{\mathbb F_2}M\), so even a binary homology sphere in this lift requires balance. Every balanced old square input with unimodular \(M\) gives a lift with trivial integral abelianization. Spherehood still requires the full reverse-word test above.

The verifier checks the permutations, the words in a free group, and the determinant against the exponent sums of the native return rows. With Regina installed, its `--expanded` option checks the full mother table on the single-square examples \(\sigma=(0\,1\,2)\) and \(\sigma=(0\,2)(1\,3)\). The first passes and the second has absolute determinant four after lifting. [Run the verifier](verify_three_cycle_transfer_of_squares.py)
