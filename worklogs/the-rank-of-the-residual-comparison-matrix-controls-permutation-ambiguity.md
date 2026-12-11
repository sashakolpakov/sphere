# Rank of the residual comparison matrix bounds permutation ambiguity

Fix a reading with ordered red and green registers of size \(m\). Let \(S_{j\ell}=\operatorname{sgn}(j-\ell)\), and let \(H\) be the known alternating correction in the [primitive comparison identity](surface-genus-and-sparse-failures-in-green-linking-comparisons.md). Work over \(\mathbf F_3\). Write \(B=S-H\). A permutation \(\pi\) is compatible if the fixed red and mixed arrays \(a,f\) obey
\[
 B_{\pi(i),\pi(l)}
     =a_{il}+f_{i,\pi(l)}-f_{l,\pi(i)}\qquad(i\ne l).
\]
Put \(R=\operatorname{rank}B\). The number of compatible permutations in one reading is at most
\[
            m!\exp\big[-(R/12)\log(R+1)+O(R+1)\big].
\]
In particular \(R\log(R+1)/m\to\infty\) gives a superlinear saving in the logarithm of the factorial. Only the alternating matrix \(B\) must have the indicated rank. The red and mixed arrays are arbitrary.

### A disjoint invertible minor

Choose disjoint green index sets \(I,J\), each of size \(k\), for which \(M=B_{I,J}\) is invertible, maximizing \(k\). Fix any deterministic tie rule based only on the reading. If \(k=0\), all off-diagonal entries vanish and \(R=0\). For \(k>0\) let \(T\) contain the remaining indices and form
\[
                 C=B_{*,J}M^{-1}B_{I,*}.
\]
For different \(s,t\in T\), the determinant on rows \(I\cup\{s\}\) and columns \(J\cup\{t\}\) vanishes by maximality. Its Schur complement gives \(B_{st}=C_{st}\). Antisymmetry and the invertibility of two imply
\[
              B_{T,T}=(C_{T,T}-C_{T,T}^{\mathsf T})/2.
\]
This includes the diagonal since both sides vanish there. A row vector \(x\) annihilating \(B_{T,I\cup J}\) therefore kills all columns of \(B_{T,*}\): it kills \(C_{T,T}\) through the factor \(B_{T,J}\), and kills \(C_{T,T}^{\mathsf T}\) through the factor \(B_{I,T}^{\mathsf T}=-B_{T,I}\). Thus the rows indexed by \(T\) have rank at most \(2k\). Adding the \(2k\) remaining rows gives \(R\le4k\). Also \(k\le R\).

### Two counts on the same minor

Guess the red sets \(I',J'\) assigned to \(I,J\), with the remaining red labels assigned to \(T\). There are exactly \(m!/[k!^2(m-2k)!]\) possible triples. Fix an order on each index set, and write \(P_\phi\) for the matrix which puts the rows indexed by \(I\) into the order given by the proposed matching \(\phi:I'\to I\). Define
\[
             U_\phi=P_\phi M-f_{I',J},
             \qquad q=\lceil k/3\rceil .
\]

* If \(\operatorname{rank} U_\phi\ge q\), at least \(q\) column vectors of \(U_\phi\) are distinct. For a red label \(l\in J'\), the column required at its green rank is exactly \((a_{il}-f_{l,\phi(i)})_{i\in I'}\). Once \(\phi\) is known, all assignments to \(J'\) must match equal profiles. If the profile multiplicities agree, the number of assignments is the product of their factorials. For at least \(q\) positive class sizes of total \(k\), this is at most \((k-q+1)!\), by transferring all surplus to a largest class. Thus the count on \(I',J'\) is at most \(k!(k-q+1)!\).
* If \(\operatorname{rank} U_\phi<q\), then \(\operatorname{rank}(P_\phi-f_{I',J}M^{-1})\le q-1\). Whenever this case is nonempty, select one such permutation matrix \(P_0\) using only these fixed arrays and the guessed red sets. Every other such matrix satisfies \(\operatorname{rank}(P_0^{-1}P_\phi-1)\le 2(q-1)\). The kernel of a permutation minus the identity consists of vectors constant on each cycle, over any field. A permutation of \(k\) letters with cycle deficit at most \(s\) has at most \(2^k k^s\) possibilities: insert letters in increasing order, choosing a singleton cycle or inserting a letter after a previous one. Exactly its deficit many insertions use a previous letter. Choose these times in at most \(2^k\) ways and their predecessors in at most \(k^s\) ways. Taking all \(k!\) possible assignments to \(J'\) gives at most \(2^k k^{2(q-1)}k!\) in this case.

The \((m-2k)!\) free assignments to \(T\) cancel the corresponding factor in the multinomial exactly. The fibre divided by \(m!\) is bounded above by
\[
 \frac{(k-q+1)!}{k!}+
 \frac{2^k k^{2(q-1)}}{k!}.
\]
Stirling's bounds give a log saving of at least \((k/3)\log(k+1)-O(k+1)\). Substituting \(R/4\le k\le R\) proves the stated estimate, including when the useful minor is sublinear in \(m\).

The sign-order matrix has rank \(2\lfloor m/2\rfloor\) over this field. Hence \(\operatorname{rank}H\le\alpha m\) for a fixed \(\alpha<1\) gives a saving of at least \(((1-\alpha)/12)m\log m-O_\alpha(m)\). The same proof works if there is a known difference of potentials removed from the correction by reassigning it to \(f\). This counting theorem still requires a factorial family, primitive comparisons, sufficiently small sphere meshes and a controlled multiplicity of marked readings for an enumeration conclusion.

The [finite-field check](verify_residual_comparison_rank.py) verifies the disjoint-minor calculation, both counts and the cycle-distance identity on inputs with prescribed compatible permutations.
