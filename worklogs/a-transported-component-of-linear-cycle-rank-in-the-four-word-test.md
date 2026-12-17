# A transported component of linear cycle rank in the four-word test

The [four-word tree test](exact-four-word-stabilizer-test-for-two-independent-monogon-jumps.md) allows an auxiliary site fixed by the involution for every edge of a plane tree. This gives a connected component of the transported permutations \(U,V\) of cycle rank \(m\) on \(2m\) active sites, with the original \(A,B\) incidence graph still a tree. The square equations on this component have two independent involutions as unknowns. Formulas here use ordinary function composition, rightmost first, as in the [rooted census](rooted-tree-square-census-for-the-four-letter-test.md). Inverting the generator images converts between the two permutation conventions.

Let \(A_0,B_0\) be rotations of any bipartite plane tree on \(m\) edges. Thus \(c(A_0)+c(B_0)=m+1\) and \(A_0B_0\) is a full cycle. At both ends of each old edge \(i\) insert a new leaf immediately after its old incidence. Write \(a_i,b_i\) for the two new edges. The new tree rotations are
\[
 A(i)=a_i,\quad A(a_i)=A_0i,\quad A(b_i)=b_i,\qquad
 B(i)=b_i,\quad B(b_i)=B_0i,\quad B(a_i)=a_i .
\]
Set \(U=B^{-1}A^{-1}B\) and \(V=A^{-1}BA\). Both fix every original edge. On the remaining sites use coordinates
\[
 O_i=b_i,\quad I_i=a_{A_0^{-1}B_0i},\qquad S=B_0^{-1}A_0^{-1}B_0,\quad T=B_0.
\]
Direct substitution gives
\[
 U(O_i)=V(O_i)=I_i,\qquad U(I_i)=O_{Si},\qquad V(I_i)=O_{Ti}.
\]
Here \(S^{-1}T\) is conjugate to \(A_0B_0\) and \(c(S)+c(T)=m+1\). The active sites form a single orbit since the two return rotations there include \(S,T\). The incidence graph of their \(U,V\) cycles has \(2m\) edges and \(m+1\) vertices, hence cycle rank \(m\). Every pair \(S,T\) satisfying the two displayed tree conditions is available: set \(B_0=T\) and \(A_0=T S^{-1}T^{-1}\).

## Two independent permutations and the exact group

Fix all original sites under \(n\). On the two active shores choose any involutions \(P,Q\) and put \(n(O_i)=O_{Pi}\), \(n(I_i)=I_{Qi}\). In the necessary tree commutation test, \(W=UnV\) acts by \(C=SQ\) on the first shore and \(D=PT\) on the second. Consequently this test is exactly
\[
                       PC=CP,\qquad QD=DQ .
\]
Write \(X_i,Y_i\) for the corresponding oriented involution arrows, so \(X_{Pi}=X_i^{-1}\), \(Y_{Qi}=Y_i^{-1}\) and fixed arrows equal one. If commutation holds, the entire group has precisely the following relators, given for all \(i\):
\[
 X_iY_{Pi}=Y_iX_{Ci},\qquad Y_iX_{TQi}=X_{Ti}Y_{Di}.
\]
Indeed the two ways round the native square at site \(j\) read the arrows at \(j,Vnj\) and \(Vj,Wj\). Substitution gives the formula; old sites only give empty rows. Equivalently,
\[
        X_{Ci}=Y_i^{-1}X_iY_{Pi},\qquad
        Y_{D^{-1}i}=X_i^{-1}Y_iX_{Qi}.
\]
A trivial group in these equations gives an imprimitive sphere action at degree linear in \(m\). A bounded finite group gives the fixed-cost kernel transfer. The two commuting conditions alone do not certify either outcome.

## When the involution exchanges the two shores

There is an exponential bound for finite residuals when \(n(O_i)=I_{\pi i}\) and \(n(I_j)=O_{\pi^{-1}j}\), for an arbitrary permutation \(\pi\). Now commutation with \(W\) is equivalent to
\[
                    S=\pi^{-3}T^{-1}\pi^{-1}.
\]
There is one generator \(x_i\) at each \(O_i\), and the native rows are the positive words
\[
                   x_i x_{T\pi i}x_{\pi^{-2}i}x_{\pi^{-1}i}.
\]
This follows by evaluating the same two square paths. Write \(h=\pi^4\); the tree constraints become
\[
                 c(T)+c(Th)=m+1,\qquad \pi T\pi^3 T
                    \text{ is a full cycle}.
\]

Let \(K\) be the number of orbits of \(T,h\), and let \(g\) be the sum of the orientable genera of their rotation maps. Euler's formula gives \(c(h)+1=2K-2g\). In the group add the four-term products \(x_i x_{\pi i}x_{\pi^2 i}x_{\pi^3 i}=1\) at all sites. Comparing two consecutive such products forces \(x_{hi}=x_i\). The original positive rows then give \(x_{Ti}=x_i\), by comparing the row at \(\pi^{-1}i\) with the cyclically rotated four-term product starting at \(\pi^{-3}i\). After these identifications the extra four-term products give at most one relator per \(\pi\)-cycle, since successive products are cyclic rotations. The resulting quotient has a presentation on \(K\) generators with at most \(z=c(\pi)\) rows. Finiteness forces \(z\ge K\).

Make a bipartite graph on the \(K\) components of \(T,h\) and the \(z\) cycles of \(\pi\). Its edges are the cycles of \(h\), each incident to the component and the cycle containing it. The full cycle above guarantees connectivity. Its cycle rank is therefore
\[
               0\le c(h)+1-K-z=K-2g-z\le0.
\]
Hence all the \((T,h)\) components are planar and their incidence graph with the \(\pi\)-cycles is a tree.

These data have at most \(C^m\) unlabelled readings for an absolute \(C\). Root the incidence tree and encode each \((T,h)\) component as a rooted planar bipartite map with its two rotation types distinguished. Its traversal orders the \(h\)-cycle attachment sites. At a \(\pi\)-vertex there are at most four incoming \(h\)-cycles of the same length \(L\). Specify their cyclic order and the offsets of \(\pi\) between their chosen origins; at most \(4!L^4\) choices suffice. Their total logarithmic cost is \(O(m)\), since the sum of the cycle lengths of \(h\) is \(m\). An ordered tree with \(O(m)\) edges also has exponential inventory. This recovers \(T,\pi\) up to conjugacy and hence \(S,A_0,B_0\). It leaves the separate \(P,Q\) system and involutions mixing the two types available for the lower-bound search.

The [verifier](verify_decorated_tree_returns.py) enumerates every rooted starting tree through five edges and checks the full commutation tests and all signed rows, including 715 commuting separate-shore assignments and 81 commuting exchanging-shore ones.
