# Factorial inverse fibres for a planar braid comparison

Consider the [two-permutation native test](two-permutations-and-the-moving-braid-relator.md). There are factorially many inequivalent inputs with the same connected planar comparison on a fixed long cycle. The exact residual detects each paired root as a free generator. Allowing a third, independently matched row of sites gives a signed test with genuinely finite examples.

Arrange the sites in cyclic order
\[
             0_i,1_i,2_i,0_{Ri},\qquad R=(0\ 1\ \ldots\ m-1).
\]
Let \(x\) advance around this cycle. Let the involution \(y\) send \(1_i\) to \(2_{\pi i}\) and act by the involution \(\mu\) on the zero sites. The permutations on the index set in the formulas below compose rightmost first.

### The inverse and its group

Conjugate the comparison to a matching \(p\) on the fixed \(x\)-circle. For each pair \(y(i)=j\), the matching \(p\) pairs \(y(xi)\) to \(y(xj)\). This follows by conjugating the \(y\)-matching first by \(x\), then by \(y\). Thus the comparison is connected, and is planar precisely when its chords do not cross. On the three rows its pairs are
\[
      1_j\longleftrightarrow 0_{Kj},\qquad
      2_j\longleftrightarrow 2_{\rho j},\qquad
      K=\mu R\pi^2,\quad \rho=\pi\mu\pi^{-1}.
\]
In particular the inverse equation for fixed \(K,\rho\) is
\(\pi R\pi=\rho\pi K\pi^{-1}\), together with \(\mu=\pi^{-1}\rho\pi\).

On a planar comparison, let \(e_i\) be the generator at each site in the triangular presentation. Its row is \(e_{x^{-1}q}=e_{yq}^{-1}e_q\). This kills the predecessor letter of every fixed site of \(y\) and identifies the two predecessor letters of a transposition as inverses. Put
\[
      e_{0_i}=g_i,\qquad e_{1_{\pi i}}=g_i^{-1},\qquad
      e_{2_{R^{-1}i}}=h_i.
\]
The zero-site rows read \(h_i=g_{\mu i}^{-1}g_i\), including \(h_i=1\) at fixed sites, so eliminate all of them. The rows at the other pairs give exactly
\[
              g_{R\pi i}\,g_i
                    = g_{K\pi^{-1}i}\,g_{\pi^{-1}i}^{-1}.
\]
Sending all \(g_i\) to the generator of \(C_2\) always gives a quotient. Thus an input with exact group \(C_2\) qualifies for the [bounded-degree sphere transfer](sphere-growth-from-triangulations-with-finite-fundamental-group.md).

### A factorial inverse fibre and a finite input

Set \(\mu=1\) and let \(\pi\) be any involution. Then \(K=R\), \(\rho=1\), and the chords \(1_i\leftrightarrow0_{Ri}\) enclose only \(2_i\). All choices have this same planar comparison. From the triangular rows before eliminating the zero-site letters one gets \(g_i=g_{\pi^{-1}i}^{-1}\). Equivalently, the reduced displayed equations cancel their common \(g_{R\pi i}\) term on the left. Each transposition in \(\pi\) gives one infinite cyclic free factor and each fixed site gives one \(C_2\) free factor. In even degree the fixed-point-free choices alone number \((m-1)!!\), and dividing by \(3m\) bounds the loss to simultaneous conjugacy since \(x\) is a named full cycle.

For a finite input take \(m=11\), \(K=(0\ 1)\), \(\mu=(0\ 2)\), and let the values of \(\pi\) in order be
\[
             (1,0,6,7,8,9,10,2,3,4,5).
\]
Here \(\rho=(1\ 6)\), whose chord is in the exterior region of the \(K\)-matching. Away from indices \(0,1\) the equations identify consecutive letters as inverses on the path
\[
               2,7,3,8,4,9,5,10,6,0.
\]
Its nine steps give \(g_2=g_0^{-1}\). The remaining rows are \(g_2g_0=g_0g_1^{-1}\) and \(g_1^2=g_1g_0^{-1}\), yielding \(g_1=g_0=g_0^{-1}\). This certifies exactly \(C_2\) at 33 sites, before doubling into the fixed four-word construction.

### A second factorial fibre, with varying zero-site matching

Now let \(m=6t+1\) and put \(u_j=3j, a_j=3j+1\) for \(0\le j<t\). Fix \(K=\prod_j(u_j\ a_j)\). For any involution \(s\) on the \(t\) labels match \(\mu(a_j)=u_{sj}\). Let \(\phi\) permute the \(a_j\)'s by \(s\) and fix all other sites. Directly,
\[
     \mu K R^{-1}=\phi R^{-1}\phi^{-1},\qquad
     \pi=R^{-1}\phi R^{3t}\phi^{-1}R .
\]
The half-cycle on the right squares to \(R^{-1}\), hence \(\mu R\pi^2=K\). To compute \(\rho\), first conjugate \(\mu\) by \(R\), obtaining the pairs \((Ra_j,a_{sj})\). Conjugation by \(\phi^{-1}\) changes these to \((Ra_j,a_j)\). Their translates by \(3t\) miss all the \(a_j\), so the final \(\phi\) fixes both ends. Translating back by one shows \(\rho=R^{3t}KR^{-3t}\). These are adjacent pairs outside the interval of the \(K\)-swaps, hence all comparisons are planar. The original input recovers \(s\) from its zero-site matching with at most \(3m\) possible origins. This gives another factorial fibre even if the inverse of the comparison is required to vary on the zero row.

One can read the residual explicitly. Write \(\tau=R\pi R^{-1}\), \(\delta=\tau^2=\mu K R^{-1}\), and \(q_i=g_{R^{-1}i}\). The equations become
\[
         q_{\tau^{-1}k}q_{\tau^{-2}k}=q_{Rk}^{-1}q_{R\mu k}.
\]
For each \(j\), \(\delta a_j=u_{sj}\). Put \(w_i=1\) off the set of \(a_j\), and let \(w_{a_j}\) be independent. Then the left-hand sides must equal \(w_k w_{\delta^{-1}k}^{-1}\): they are trivial at a fixed site of \(\mu\), and the values at the two ends of each transposition are inverse. These constraints alone give
\[
                   q_i=w_{\tau i} z w_i^{-1},\qquad z^2=1 .
\]
Indeed substitute \(q_i=w_{\tau i} z_i w_i^{-1}\); the left-side equations now give \(z_i=z_{\tau^{-1}i}^{-1}\). The permutation \(\tau\) is a single odd cycle. For \(k=a_j\) and \(k=u_{sj}\), the sites \(\tau Rk\) lie outside the \(a\)-set. Substituting in the remaining right-side equations gives precisely \(w_{a_j}=w_{a_{sj}}^{-1}\). Thus the group is the free product of \(C_2\) and the same factors indexed by the involution \(s\) as above.

### The cost of a sparse comparison

Write \(|P|=m-c(P)\). In the reduced group impose \(g_{Kj}=g_j\) for all \(j\). The result has one cyclic factor, either infinite cyclic or \(C_2\), for each orbit of \(R\pi,K\): the former generator inverts letters and the latter identifies them. A finite residual therefore requires a single orbit. In particular \(c(R\pi)\le |K|+1\), since adjoining \(|K|\) transpositions can join at most \(|K|\) pairs of cycles. Also
\[
                  (\pi R)^2=\rho(\pi K\pi^{-1})R.
\]
In a planar comparison \(\rho\) is a noncrossing matching on its own row, which gives \(c(\rho R)=1+|\rho|\) by successively removing an innermost pair. Multiplication by a conjugate of \(K\) can change the cycle count by at most \(|K|\), and squaring splits each cycle into at most two. Hence \(|\mu|=|\rho|\le 3|K|+1\) for finite residual. It follows that \(\pi^2=R^{-1}\mu K\) agrees with \(R^{-1}\) away from the support of \(\mu K\), of size \(O(|K|+1)\). Commutation of \(\pi\) with its square implies that \(\pi\) commutes with the cyclic successor except at \(O(|K|+1)\) positions: for the predecessor the exceptional set is contained in the support just described and its inverse image under \(\pi\). Thus each finite inverse rearranges at most \(O(|K|+1)\) cyclic intervals.

The [checker](verify_three_layer_braid_inverses.py) compares the reduced equations with the native first returns on small inputs and on the 33-site example, and verifies the fixed comparison and exact residual counts for the second family.
