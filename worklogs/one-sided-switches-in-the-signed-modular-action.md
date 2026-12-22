# One-sided permutations in the signed modular action have an exponential bound

This uses the [signed action equations](even-signed-actions.md). The result
counts the actions passing both a cycle condition and a binary rank condition,
before testing triviality of the presented group. Permutations act right to
left. Write \(|a|=d-c(a)\) on \(d\) sites.

Choose \(q^3=r^2=1\) on \(d\) sites. Put
\[
 w=rq,\qquad v=rq^2,\qquad t=wv.
\]
Require \(w,t\) to be full cycles. Then \(v\) is full since it is conjugate
to \(w^{-1}\). Also \(r\) has exactly one fixed point. Indeed \(t\) is a
product of the involutions \(r,q r q^{-1}\). It is even, so \(d\) is odd.
The two sets of transpositions together connect all sites, requiring at least
\(d-1\) transpositions, so each involution has only one fixed point.

Choose any permutation \(\tau\) of the sites. Use \(m=2d,\ k=4d+1\)
in the signed action. Start the \(t\)-cycle anywhere and number the \(2d\)
symbols in order \(U_i,V_i,U_{ti},V_{ti},\ldots\). Thus the numerical
successor \(h\) takes \(U_i\) to \(V_i\) and \(V_i\) to \(U_{ti}\). Take
\[
 \begin{array}{ll}
 p(U_i)=V_{q\tau i},&p(V_i)=U_{q^2i},\\
 \sigma(U_i)=V_{qri},&\sigma(V_i)=U_{rq^2i}.
 \end{array}
\]
The permutation \(\tau\) changes the entire \(U\)-side of \(p\) freely.
Use either first sign and put \(s_{2j}=-2\sigma(j)\),
\(s_{2j+1}=2p(j)-1\).

**Theorem.** There are at most \(\exp(O(d))\) resulting signed lists with
\(c(PX)+c(PT)=k+2\) and full binary rank. More precisely, for every such
list
\[
 |\tau^2|=c(r)-c(q).
\]
In particular the number of actions up to conjugacy passing these tests
is at most exponential. Arbitrarily long cycles of \(\tau\) are allowed.

## Exact equations

Write \(q'=\tau q\tau\). For \(s_1=-k\), the two counts are
\[
 c(PX)=1+d+c(rq')+c(v),\qquad c(PT)=d+2c(\tau).
\]
Indeed \(c(\sigma)=d,\ c(p)=c(\tau)\). The permutation
\(\sigma p h^{-1}p\) restricts on the two sides to
\(r\tau q\tau\) and \(v\). Direct substitution gives
\[
 U_i\xrightarrow{p}V_{q\tau i}\xrightarrow{h^{-1}}U_{q\tau i}
 \xrightarrow{p}V_{q\tau q\tau i}\xrightarrow{\sigma}U_{r\tau q\tau i}.
\]
On the second side the return is \(q r q^2 t^{-1}q^2=rq^2\).
The other permutation \(\sigma h^{-1} p h^{-1}\sigma h\) has one
identity restriction and one conjugate of \(\tau\), since it is the
identity at \(\tau=1\) and the changed \(p\) occurs only once. Hence
the cycle condition becomes
\[
 c(rq')=1+2|\tau|.                                               \tag{1}
\]
As in the signed action equations, a full-rank list with first sign
positive satisfying the cycle count must also satisfy (1). More precisely,
for a start at \(U_i\), the positive sign preserves the negative-sign
cycle count exactly when \(q r i=r i\). Indeed \(B=h^{-1}\sigma h\)
sends the \(V\)-side to the \(U\)-side, and \(\Pi B\) from the signed
equations is the identity on that \(U\)-side. The common-cycle test is
therefore \(B(V_{t^{-1}i})=B(p^{-1}U_i)\), or \(t^{-1}i=q i\).

The group for the negative initial sign reduces to
\[
 \left\langle X_i\ \middle|\
 X_i X_{qi} X_{q^2i} X_{\tau i} X_{ri}=1,\quad 1\le i\le d
 \right\rangle.                                                  \tag{2}
\]
Indeed the equations on \(x_j=a_{2j-1}\) imply
\(x_{\sigma j}=x_j^{-1}\), since \(\sigma^2=1\). Conversely, after
that identification one row per \(\sigma\)-pair suffices, as the two
right sides of the eliminated equations are mutual inverses. Use
\(x_{U_i}=X_{ri},\ x_{V_i}=X_{q^2i}^{-1}\) and read the \(U_i\)
row. It gives
\(X_{ri}=X_{\tau i}^{-1}X_{q^2i}^{-1}X_{qi}^{-1}X_i^{-1}\),
equivalent to (2). The positive first sign changes one exponent,
which does not affect binary rank.

## Rank constraints from both sides of an incidence matrix

Write
\[
 j=c(r)-c(q),\qquad n=o(r,\tau).
\]
The \(n\) binary variables constant on \((r,\tau)\)-orbits satisfy
(2) whenever their sum on every \(q\)-cycle vanishes. This also holds
for a fixed point of \(q\), where the term occurs three times. Let \(M\)
be the \(c(q)\)-by-\(n\) matrix of intersection sizes between these two
partitions, reduced modulo two. Full rank of (2) forces \(M\) to have
full column rank, so its left kernel has dimension
\[
 c(q)-n\ \le\ |\tau|-j.                                         \tag{3}
\]
Here \(n\ge c(r)-|\tau|\), by adjoining a shortest transposition
factorization of \(\tau\) to \(r\).

Set
\[
 \begin{gathered}
 u=o(r,q'),\quad k_0=o(q',\tau),\quad k_2=o(q',\tau^2),\quad
 \Delta=k_2-k_0,\\
 a=c(q)-k_0,\quad b=c(q')-k_0,\quad b_0=b-u+1.
 \end{gathered}
\]
Then \(b_0\ge0\). The incidence graph of \((r,q')\)-orbits and
\((q',\tau)\)-orbits with one edge per \(q'\)-cycle is connected
since \(r,q',\tau\) generate a group containing \(rq\).
Also \(0\le\Delta\le e\), where \(e\) is the number of even
\(\tau\)-cycles. Restoring one connection between the two halves
of each such cycle restores the full orbit relation.

Let \(f\) be a binary function invariant under \(r,q',\tau^2\) and
zero at the unique fixed point of \(r\). Then \(f\tau\) is constant
on \(q\)-cycles, since \(f\tau q=f\tau^{-1}=f\tau\). Its sum on each
\((r,\tau)\)-orbit is zero, by summing \(f\) there in \(r\)-pairs.
It therefore supplies a left dependency of \(M\), injectively in \(f\).
In the \(c(q')\)-dimensional space of \(q'\)-invariant functions the
two subspaces invariant under \((r,q')\) and \((q',\tau^2)\) have
dimensions \(u,k_2\). Their intersection with the one vanishing
condition has dimension at least \(u+k_2-c(q')-1\). By (3),
\[
 \Delta-b_0\le |\tau|-j.                                         \tag{4}
\]

## Equality in two permutation Euler inequalities

For \((q',\tau^{-2})\), the product is \(\tau q\tau^{-1}\).
Its Euler inequality, using \(|\tau^2|=|\tau|-e\), gives
\[
 a+b\le |\tau|-e+2\Delta.
\]
The Euler deficit for \((r,q')\) is therefore bounded as follows,
using (1), \(2c(r)=d+1\), and finally (4).
\[
 \begin{aligned}
 0\le d+2u-c(r)-c(q')-c(rq')
   &=j-2|\tau|+a+b-2b_0\\
   &\le j-|\tau|-e+2\Delta-2b_0\\
   &\le \Delta-e-b_0\le0 .
 \end{aligned}
\]
Thus both pairs attain Euler equality on every joint orbit,
\(b_0=0,\ \Delta=e,\ |\tau|-j=e\). This proves the claimed identity.

## Reconstruction and counting

Use one node per orbit of \((r,q')\) and one per orbit of
\((q',\tau^{-2})\). Join the two kinds by their common \(q'\)-cycles.
Add one edge for each even \(\tau\)-cycle, joining the nodes containing
the two cycles into which it splits on squaring. These edges restore
the orbit relation for \((q',\tau)\) on the second kind of node, so
the resulting graph is connected. Its edge count is
\[
 c(q')+e=u+k_2-1.
\]
It is a tree.

Record each node as a rooted transitive pair attaining Euler equality.
These have at most exponentially many descriptions in the number of
sites. Indeed a transitive pair gives a bipartite rotation system with
one edge per site and vertex rotations the two permutations. Euler
equality means the rotation system is plane. Recording a rooted plane
spanning tree, the positions of the remaining half-edges in its contour,
and a noncrossing matching of these half-edges in the cut-open order
costs linearly many bits. Colors and a root also cost at most linearly
many bits.

Each site occurs at exactly two nodes. At a node use the rooted
description to order the local cycles canonically. Mark the
\(\tau^{-2}\)-cycles which belong to an even \(\tau\)-cycle. The
attachment positions are now the \(q'\)-cycles and these marked
cycles. Indicate the parent position, if any, and read children in
the induced order. All such choices cost \(O(d)\) bits in total.
Across a shared \(q'\)-cycle of length \(l\) the identification has
\(l\) possible phases. Across a pair of marked cycles of length \(l\),
one value of \(\tau\) also fixes the entire interleaving, since
\(\tau^2\) is known. The sum of these lengths is \(O(d)\), so all
phases cost \(O(d)\) bits. On an unmarked odd cycle there is a unique
square root acting on that cycle. This recovers \(r,q',\tau\) and hence
\(q=\tau^{-1}q'\tau^{-1}\) up to joint relabeling. Choosing the starting
point of \(t\) and the first sign costs at most \(2d\) possibilities.
This proves the theorem.

[Verifier for the counts, ranks, and two Euler equalities](verify_signed_modular_switches.py)
