# Rank of the residual comparison matrix bounds permutation ambiguity

Fix a reading with ordered red and green registers of size \(m\). Let \(S_{j\ell}=\operatorname{sgn}(j-\ell)\), and let \(H\) be the known alternating correction in the [primitive comparison identity](surface-genus-and-sparse-failures-in-green-linking-comparisons.md). Work over \(\mathbf F_3\). Write \(B=S-H\). A permutation \(\pi\) is compatible if the fixed red and mixed arrays \(a,f\) obey
\[
 B_{\pi(i),\pi(l)}
     =a_{il}+f_{i,\pi(l)}-f_{l,\pi(i)}\qquad(i\ne l).
\]
Put \(R=\operatorname{rank}B\). The number of compatible permutations in one reading is at most
\[
            m!\exp\big[-(R/4)\log(R+1)+O(R+1)\big].
\]
In particular \(R\log(R+1)/m\to\infty\) gives a superlinear saving in the logarithm of the factorial. Only the alternating matrix \(B\) must have the indicated rank. The red and mixed arrays are arbitrary.

### A disjoint invertible minor

For \(R=0\) use the trivial bound \(m!\). Otherwise write \(R=2k\). Regard \(B\) as an alternating bilinear form on the coordinate space and take the quotient by its radical. Some \(2k\) coordinate vectors project to a basis. Their index set \(W\) gives a nonsingular principal matrix \(B_{W,W}\), whose Pfaffian is nonzero since its square is the determinant.

For each \(k\)-subset \(I\subset W\), write \(J=W\setminus I\), in the orders inherited from \(W\). Let \(\epsilon(I,J)\) be the sign of the ordering consisting of \(I\) followed by \(J\). Then
\[
 (-1)^{k(k-1)/2}\sum_{I\subset W,\ |I|=k}
        \epsilon(I,J)\det B_{I,J}
   =2^k\operatorname{Pf}(B_{W,W}).
\]
Indeed the signed determinant for one partition is the sum of the Pfaffian terms from the perfect matchings crossing it. Interleaving the ordered row and column lists takes \(k(k-1)/2\) swaps, and the column permutation contributes its determinant sign. Each perfect matching crosses exactly \(2^k\) ordered partitions, obtained by choosing one endpoint of each edge for \(I\). The right side is nonzero in characteristic three. Choose any of the resulting disjoint \(I,J\) for which \(M=B_{I,J}\) is invertible, settling all ties from the reading. This proves the half-rank guarantee. It is sharp when \(B\) is nonsingular and \(m=R\).

### Two counts on the same minor

Guess the red sets \(I',J'\) assigned to \(I,J\), with the remaining red labels assigned to \(T\). There are exactly \(m!/[k!^2(m-2k)!]\) possible triples. Fix an order on each index set, and write \(P_\phi\) for the matrix which puts the rows indexed by \(I\) into the order given by the proposed matching \(\phi:I'\to I\). For this assignment put
\[
             U_\phi=P_\phi M-f_{I',J},
             \qquad s=\operatorname{rank}U_\phi .
\]
For each fixed \(s\), apply both of the following bounds.

* There are at least \(s\) distinct column vectors of \(U_\phi\). For a red label \(l\in J'\), the column required at its green rank is exactly \((a_{il}-f_{l,\phi(i)})_{i\in I'}\). Once \(\phi\) is known, all assignments to \(J'\) must match equal profiles. If the profile multiplicities agree, the number of assignments is the product of their factorials. For at least \(s\) positive class sizes of total \(k\), this is at most \((k-s+1)!\), by transferring all surplus to a largest class. For \(s=0\) the same bound is immediate.
* The matrix \(P_\phi\) has rank distance \(s\) to the fixed matrix \(f_{I',J}M^{-1}\). Whenever this stratum is nonempty, select one such permutation matrix \(P_0\) using only these fixed arrays, the guessed red sets and \(s\). Every other such matrix satisfies \(\operatorname{rank}(P_0^{-1}P_\phi-1)\le2s\). The kernel of a permutation minus the identity consists of vectors constant on each cycle, over any field. A permutation of \(k\) letters with cycle deficit at most \(d\) has at most \(2^k k^d\) possibilities: insert letters in increasing order, choosing a singleton cycle or inserting a letter after a previous one. Exactly its deficit many insertions use a previous letter. Choose these times in at most \(2^k\) ways and their predecessors in at most \(k^d\) ways. Thus the number of candidate \(I'\) assignments in this stratum is at most \(\min(k!,2^k k^{2s})\).

The \((m-2k)!\) free assignments to \(T\) cancel the corresponding factor in the multinomial exactly. The fibre divided by \(m!\) is bounded above by
\[
     \frac{1}{(k!)^2}\sum_{s=0}^k\min(k!,2^k k^{2s})(k-s+1)!.
\]
Each numerator term is at most \(\exp(O(k+1))k^{\min(k,2s)+k-s}\), uniformly in \(s\). Its exponent of \(k\) is at most \(3k/2\), since \(\min(k,2s)-s=\min(k-s,s)\). There are \(k+1\) terms, and \(k!\ge(k/e)^k\). This gives a log saving of at least \((k/2)\log(k+1)-O(k+1)\). Substituting \(k=R/2\) proves the stated estimate, including when the useful minor is sublinear in \(m\).

The sign-order matrix has rank \(2\lfloor m/2\rfloor\) over this field. Hence \(\operatorname{rank}H\le\alpha m\) for a fixed \(\alpha<1\) gives a saving of at least \(((1-\alpha)/4)m\log m-O_\alpha(m)\). The same proof works if there is a known difference of potentials removed from the correction by reassigning it to \(f\). This counting theorem still requires a factorial family, primitive comparisons, sufficiently small sphere meshes and a controlled multiplicity of marked readings for an enumeration conclusion.

### An extremal example at the linear-log-saving threshold

Let \(R\) be any even integer from zero to \(m\). Let \(U\) have entries \(U_{j\ell}=\mathbf 1_{\ell<j}\). Copy its first \(R\) rows and columns as a principal block into \(G\), filling every other entry of \(G\) by zero. Take the red–red block to be \(G\), the green–green block to be \(D=U-G\), and both mixed blocks to be zero. These four arrays are fixed. Every permutation fixing each of the first \(R\) labels gives \(G_{ik}=G_{\pi(i),\pi(k)}\) for all pairs, including comparisons with a rank outside the block. Thus the **full unsigned prefix equation** is satisfied over the integers for at least \((m-R)!\) permutations of one reading. The residual alternating matrix over \(\mathbf F_3\) is
\[
             S-(D-D^{\mathsf T})=G-G^{\mathsf T}.
\]
Its only nonzero block is the sign-order matrix on the first \(R\) labels, of rank exactly \(R\).

In this example the log saving from \(m!\) is at most \(\log(m!/(m-R)!)\le R\log m\). If \(R\log(R+1)=O(m)\), this is \(O(m)\): for \(R\le\sqrt m\) the bound is \(o(m)\), and for larger \(R\) one has \(\log m\le2\log R\). Together with the theorem, this makes \(R\log(R+1)/m\to\infty\), equivalently \(R\log m/m\to\infty\), the sharp order of the threshold for a uniform superlinear saving based on residual rank alone. Equivalently, if this ratio fails to diverge, it has a bounded subsequence on which the displayed readings lose at most a linear amount. For a thin sufficient margin, the least even \(R\ge (m/\log m)\log^*m\) gives at least \((1/4-o(1))m\log^*m\) log saving. These are algebraic readings; realizing comparable rank and prefix data on an economical family of spheres remains a geometric requirement.

### The original prefix equation over any field

There is also a criterion for the original unsigned equation, including over \(\mathbf F_2\). Assume it holds for every two different donors with fixed red–red block \(A\), mixed blocks \(E,F\) and green–green block \(D\):
\[
   L_{\pi(i),\pi(l)}=A_{il}+E_{\pi(i),l}+F_{i,\pi(l)},\qquad L=U-D .
\]
Let \(k\) be the largest size of an invertible \(L_{I,J}\) on disjoint index sets. Once \(\phi:I'\to I\) is chosen, the profile matrix is \(P_\phi L_{I,J}-F_{I',J}\). The demanded column for \(l\in J'\) is \((A_{il}+E_{\phi(i),l})_{i\in I'}\). Both rank-stratified counts and their exact multinomial cancellation above apply unchanged, giving a log saving of at least \((k/2)\log(k+1)-O(k+1)\).

A criterion independent of choices on the untested diagonal is
\[
          \mu=\min_{Z\ \mathrm{diagonal}}\operatorname{rank}(L+Z).
\]
Then \(k\le\mu\le3k\). The first inequality holds since every disjoint minor survives every diagonal change. If \(k=0\), all off-diagonal entries vanish. Otherwise set \(C=L_{*,J}L_{I,J}^{-1}L_{I,*}\) for a largest minor, and let \(T\) be the remaining indices. This rank-\(k\) matrix agrees with \(L\) on all rows \(I\) and columns \(J\). For distinct \(s,t\in T\), the larger disjoint minor on \(I\cup\{s\},J\cup\{t\}\) vanishes, so its Schur complement gives \(C_{st}=L_{st}\). Choose \(Z\) supported on the diagonal of \(T\) to match \(C_{tt}\) there. The remaining error \(L+Z-C\) is supported on the \(k\) rows \(J\) and the \(k\) columns \(I\), giving rank at most \(2k\). Consequently the log saving is at least \((\mu/6)\log(\mu+1)-O(\mu+1)\). This can apply when the alternating residual vanishes: a symmetric \(L\) with disjoint off-diagonal identity blocks of size \(k\) already supplies the indicated profiles.

The threshold order in \(\mu\) is sharp for the original equation as well. For \(2k\le m\), take \(G\) to have ones precisely at \((2i,2i-1)\), \(1\le i\le k\), with one-based indexing. Its disjoint even-row/odd-column minor is the identity, and \(G\) itself has rank \(k\), so its minimum diagonal completion rank is exactly \(k\) over any field. Put \(A=G,D=U-G,E=F=0\). The \((m-2k)!\) permutations fixing these first \(2k\) labels all satisfy the full equation over the integers. When \(\mu=O(m/\log m)\), this family costs at most \(2\mu\log m=O(m)\) in log multiplicity.

The [finite-field check](verify_residual_comparison_rank.py) verifies the disjoint-minor calculation, both counts and the cycle-distance identity on inputs with prescribed compatible permutations.
