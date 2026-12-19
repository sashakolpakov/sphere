# When the second return is an involution on the cubic clock

Let \(L\) be a full cycle on \(n=2k>0\) sites and \(M\) a perfect matching. Compose rightmost first and put \(Z=ML,\ Y=LML^{-1},\ W=YZ\). Assume the coefficient Euler equality and the triviality of the native group \(\langle x_i\mid x_i x_{Li}=x_{Zi}\rangle\).

**Theorem.** If \(W^2=1\), then \(n=2\). The two-site matching does pass. Thus any larger passing chart requires a \(W\)-cycle of length at least three. [Full-clock formulation](one-perfect-matching-on-the-full-cubic-clock.md)

We use a potential on a cyclic group. In any square \(D^2=A D B\), suppose a function \(f\) into an additive cyclic group satisfies \(f(Ai)=f(i)+a,\ f(Bi)=f(i)+b\). Then
\[
                      v_i=f(Di)-f(i)-a-b
\]
satisfies \(v_i+v_{Di}=v_{Bi}\), by substituting the square. If the native group is trivial this forces \(f(Di)=f(i)+a+b\) at every site.

The involutions \(Y,W\) act transitively together. Indeed their orbits are the coefficient orbits of \(Y,Z\). For a function constant on these orbits the potential calculation with \(D=L,\ A=Y,\ B=Z,\ a=b=0\) gives invariance under \(L\), so the full cycle makes every such function constant. The graph of the two matchings, omitting fixed points as edges, is consequently an alternating path or an alternating circuit. Parallel edges are allowed on two sites.

On a path, the product \(Z=YW\) is a full cycle. In path order the \(Y\)-pairs are \((0,1),(2,3),\ldots\) and the \(W\)-pairs are \((1,2),(3,4),\ldots\). Their product traverses the odd sites in increasing order and the even sites in decreasing order. Its sole cycle therefore has even length. A passing perfect matching requires at least two odd cycles of \(Z\). [Parity obstruction from the successor matrix](the-successor-matrix-and-signed-interlacement-on-the-cubic-clock.md)

On a circuit label the two banks \(U_i,V_i\) for \(i\in\mathbb Z/k\), with \(t(i)=i+1\). Then \(Y\) exchanges \(U_i,V_i\), and \(Z\) acts by \(t\) on \(U\) and \(t^{-1}\) on \(V\). Apply the potential calculation to the bank index modulo two. Its increments under \(Y,Z\) are \(1,0\), respectively. Hence \(L\), and therefore \(M=LZ^{-1}\), exchanges banks. Write \(M U_i=V_{p i}\). On \(U_i\) the identity \(MYM=ZMZ^{-1}\) now gives
\[
                        p^2=t^{-1}p t^{-1}.
\]

The smaller square also has trivial native group. In the signed matching presentation give the letter \(u_i\) to \(U_i\) and \(u_i^{-1}\) to \(V_{p i}\). The row at \(U_i\) reads \(u_i u_{p^{-1}t^{-1}p i}^{-1}=u_{t i}\). Since \(p^{-1}t^{-1}p=pt\), renaming \(j=ti\) gives precisely \(u_j u_{p j}=u_{t^{-1}j}\). This is the [two-bank reduction](regular-block-quotients-and-the-two-bank-matching.md#the-universal-two-bank-exception).

In this smaller square take \(f(i)=i\) in \(\mathbb Z/k\). Both coefficient increments are \(-1\), so the potential calculation forces \(p=t^{-2}\). But \(L=MZ\) has square \(p^{-1}t^{-1}pt=1\) on the \(U\) bank. Since \(L\) is a full \(2k\)-cycle, its square must be a full \(k\)-cycle there. This gives \(k=1\). Conversely, for \(M=L=(0\,1)\) we have \(Z=1,\ W=Y=M\). The Euler equality holds and the two rows \(x_i x_{Li}=x_i\) kill both letters.
