# One bipartite matching on a fixed alternating Schreier polygon

On \(2k\) darts \(u_i,v_i\), with \(i\in\mathbb Z/k\) and \(t i=i+1\), fix
\[
         r=(u_i\ v_i)_i,\qquad s=(u_i\ v_{t i})_i .
\]
The two involutions generate the regular dihedral action of order \(2k\). In the mother \(C_2*C_2*C_2=\langle r,s,a\mid r^2,s^2,a^2\rangle\) choose the remaining involution \(a=(u_i\ v_{\pi i})_i\) by one arbitrary \(\pi\in S_k\). Let \(M_k\) count the named permutations for which the based first returns of
\[
                           ra,\qquad sa,\qquad rsa
\]
normally generate the point stabilizer. Each word contributes one return for each of its cycles on the polygon.

For unmarked sphere triangulations one has
\[
 S_N\le\sum_{12N\le k\le41N} M_k,\qquad M_k\le96k\,S_{4k}.
\]
The forward sum can count orbits under cyclic translation of the index set instead of named permutations. It uses no auxiliary markings of exponential cost. Thus for the success probability \(m_k=M_k/k!\) of a uniform permutation,
\[
 \limsup_N\frac{\log S_N}{N}=\infty
    \quad\Longleftrightarrow\quad
 \limsup_k k\,m_k^{1/k}=\infty .
\]
This follows by Stirling's formula. The numerical polygon, the mother and the three words require no other sampling.

## Reading the sphere from the three involutions

Use the four black-to-white matchings \((1,r,rsa,ra)\) on the \(2k\) darts. The opposite differences are \(r\) and \((rsa)^{-1}ra=a^{-1}sa\). Filling their returns imposes \(r^2=s^2=1\) and their full conjugacy closures. The 13 difference is \(a\), whose returns similarly impose \(a^2=1\). The three remaining differences are exactly the three displayed words. Thus the [native six-return criterion](fixed-closed-manifold-groups-in-the-six-return-count.md) takes all passing inputs to spheres on \(4k\) tetrahedra. An unmarked output has at most 24 propagated colourings and two shores. Writing its normalized matchings \((1,r,B,C)\), read \(a=rC\) and \(s=rBa^{-1}\). The centralizer of the regular dihedral pair has order \(2k\); the image of one dart specifies its whole numerical reading. This gives the second inequality.

For the other direction the last construction of the [intrinsically recoverable circuit merger](recoverable-mergers-and-the-pure-triple-sphere-fraction.md) gives, from each sphere on \(N\) tetrahedra, permutations \(X,Y\) on \(12N\le k\le41N\) sites with \(XY\) a full cycle. The based returns of \(X,Y,[X,Y]\) normally generate the stabilizer. Up to simultaneous renaming the pair recovers the triangulation and the chosen merger sites. The pure-triple merger gives the alternative range \(k=3m,\ 12N\le m\le19N-1\).

Take square coordinates \(R=X^{-1}\), \(S=X^{-1}Y^{-1}X\). Then \(XS^{-1}RY^{-1}=1\). The singleton returns of \(XR=1\) eliminate \(R\) throughout. The square eliminates \(S\); its returns are conjugates of the \(Y\)-returns up to inversion. The last family is \(SY=X^{-1}Y^{-1}XY\). Thus these square returns give exactly the old filled stabilizer. In the [two-grade native table](four-tetrahedra-per-square-schreier-site.md), let \(r\) exchange the grades identically and put
\[
 a(+i)=-Xi,\quad a(-i)=+Ri,\qquad B(+i)=-Si,\quad B(-i)=+Yi.
\]
Here \(a\) is a perfect matching exchanging grades. The native table is \((1,r,B,ra)\). Set \(s=rBa^{-1}\). Since \(rs=Ba^{-1}\) acts on the two grades by \(YR^{-1}=YX\) and \(SX^{-1}=X^{-1}Y^{-1}\), its two rotations are full and inverse. Therefore \(r,s\) give the fixed numerical polygon. Send the original positive grade to the \(u\)-darts and propagate the image of one dart. Then the recovered \(ra\) on this grade is \(X\) and \(Br\) there is \(Y\). A simultaneous numerical translation changes only the reading of the pair. It recovers the same original triangulation. This proves the first inequality.

One can check the grade reduction directly. On the \(u\)-sites \(ra\) acts by \(\pi\), \(sa\) by \(t^{-1}\pi\), and \((rsa)^2\) by \(t\pi^{-1}t^{-1}\pi\). The products \(rs,ra\) freely generate the even subgroup of the three-involution mother. The other grade gives the same first two return families up to conjugacy and inversion. The last word exchanges grades and its square represents the displayed commutator. After filling the first two families the group is free on the cycles of the connected bipartite incidence graph of \(\pi\)- and \(\pi^{-1}t\)-cycles, with one edge per site. Its rank is \(k+1-c(\pi)-c(t^{-1}\pi)\). The remaining commutator readings do the normal generation in this free group. This recovers the clock-and-permutation test without a manifold calculation on individual inputs.

## Allowing an arbitrary polygon permutation

If \(a=A\in S_{2k}\) is unrestricted, take \(G=D_\infty*\mathbb Z\). The native matchings are \((1,r,rsA,rA)\). Now the stabilizer test uses the four returns of \(A,rA,sA,rsA\). The same upper estimate \(E_k\le96k S_{4k}\) applies to the number of passing named \(A\), and \(M_k\le E_k\). This is also the sector of the [three-sheet model](three-sheet-square-packets-and-their-two-red-rotations.md) in which \(P w_i=v_{t i}\). The other raw arrows are freely specified by \(A\). Allowing any \(t\in S_k\) gives independent \((t,A)\in S_k\times S_{2k}\); among uniform three-sheet permutations this larger event has probability \(1/\binom{3k}{k}\).

In the unrestricted mother remove one \(s\)-edge from the fixed polygon to give a Schreier tree. Its stabilizer is free of rank \(2k+1\) on the omitted edge \(z\) and the \(2k\) directed \(A\)-arrows. The \(A,rA\) returns contain no \(z\). Each \(sA,rsA\) step uses one arrow and then crosses the \(s\)-edge at its target. Only the two arrows targeting the omitted edge's ends contribute \(z,z^{-1}\). Each arrow letter occurs positively once per family, and the clock letter occurs just four times across the entire presentation.

The [verifier](verify_fixed_dihedral_four_returns.py) compares the free-basis words with the native group and checks the positive-grade recovery.

## A starting lower count on the numerical polygon

Every noncrossing permutation $\pi$ in the cyclic order of $t$ passes. In the even subgroup use the two permutations $L=\pi$ and $M=\pi^{-1}t$. For each noncrossing partition of the numerical sites, read each block as a cycle in forward circular order to obtain $\pi$. The noncrossing cycle identity gives $c(L)+c(M)=k+1$. The incidence graph of their two orbit partitions is connected, since $LM=t$, and has $k$ edges, one per site. It is therefore a tree. The point stabilizer of the free two-generator action, filled just at the separate $L$ and $M$ first returns, is the group of this incidence graph: collapse each single-generator cycle after capping it. Consequently the stabilizer is already killed at this stage for every such $\pi$.

In particular $M_k\ge \mathrm{Cat}_k=\binom{2k}{k}/(k+1)$, giving $\liminf_k k(M_k/k!)^{1/k}\ge 4e$. The equivalent superexponential target requires this normalized probability to be unbounded along some sequence.
