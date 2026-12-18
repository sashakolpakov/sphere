# Two independent packet orders with any number of common ports

In the pure \(C_\infty*S_3\) coset count there is an actual two-component register with independently prescribed orders on \(m\) packets and \(s\) accessible ports in every packet. Write \(n=2sm>2\). The action has \(6n\) sheets and \(n\) regular \(S_3\)-blocks. Each packet has underlying sites \(1,\ldots,2s\); its accessible ports are its odd sites. The first clock visits the packets in numerical order, and the second in any chosen cyclic order. In either case the accessible order within a packet is cyclically ascending. Its origin in the second clock can be chosen independently at each packet.

On the \(sm\) accessible sites choose \(L,M\) so that \(L^{-1}\) is noncrossing in the first induced clock and \(M^{-1}\) in the second. Denote the packet of \(i\) by \([i]\). For these choices the actual filled stabilizer is
\[
 \left\langle z_1,\ldots,z_m\ \middle|\
 z_1,\quad
 \prod_{i\in\gamma}^{\longrightarrow} z_{[i]}z_{[Li]}^{-1}
       \quad(\gamma\text{ a cycle of }M^{-1}L)\right\rangle .
\]
The products are in forward orbit order. Distinct labelled packet orders have at most \(2n\) readings per unlabelled pure coset action; the bound applies when one construction is chosen per order, with independent choices of \(L,M\) and of the local origins. Thus for \(H\) different orders admitting the trivial group in this formula the [pure labelled inventory](discarding-idle-sheets-in-the-two-word-coset-test.md#counting-the-pure-actions-of-one-fixed-mother) satisfies
\[
                 V_n\ \ge\ \frac{6^n n!}{12n^2}\,H .
\]
In particular, \(\log H/(sm)\) unbounded on any family would give the sphere lower bound.

## The three address roles

Use permutations on the \(n\) underlying sites. Let \(T\) be the first full clock, ascending on each packet starting at 1. Let \(U\) be the second full clock, ascending cyclically within each packet starting at any even site. In each packet set
\[
 q=(1\,2)(3\,4)\cdots,\qquad p=(2\,3)(4\,5)\cdots(2s\,1).
\]
Each of \(p,q\) is noncrossing in each of \(T,U\): in one packet they comprise the two alternate sets of consecutive edges of its circular list, and the linear packet intervals are disjoint. Both \(Tq\) and \(pU\) fix every even site. On the odd sites each is a full cycle in its prescribed packet order, ascending cyclically within each packet. In \(pU\) the first odd site of a packet is \(p\) of its even starting site in \(U\). Thus all the stated local origins occur.

Make three roles per underlying site, rotated by \(k\colon 0\to1\to2\to0\). Extend \(L,M\) by fixing the even sites. The native table consists of the four matchings
\[
                   I,\quad k,\quad S=(T,q,L),\quad R=(p,U,M).
\]
The \((k,S)\)-map is connected because \(T\) is full and \(k\) joins the roles. The number of cycles of \(k^{-1}S\) is \(c(qLT)=c(LTq)\), by tracing a return to role zero. On the odd sites the noncrossing hypothesis gives \(c(L)+c(LTq)=sm+1\), with these two counts restricted to those sites. Including all roles and fixed sites gives
\[
             c(k)+c(S)+c(k^{-1}S)=3n+2.
\]
Thus this marginal is planar. The other marginal is connected by \(U\); its return count is \(c(UMp)=c(MpU)\), giving the same equality.

The two marginal complexes are simply connected and meet along their \(n\) individual \(k\)-disks, one per underlying site. Their union gives one letter \(x_i\) per disk, with one base letter set to one. The remaining \(R^{-1}S\)-returns read \(x_i x_{S i}^{-1}\) per step with the role suppressed: the step crosses into the \(S\)-component at \(i\), and back to the \(R\)-component at \(S i\). [Common-disk and return calculation](two-planar-permutation-maps-and-the-remaining-sphere-relators.md)

In role zero the \(S,R\) pair is \((T,p)\). Its map is planar since \(p\) is noncrossing on \(T\). To see what its face equations do to the \(x_i\), form the bipartite graph of \(T\)- and \(p\)-cycles, with edge \(i\) traversed as \(x_i\) from the \(p\) to the \(T\) bank. The displayed words are its facial walks. Their normal closure identifies the labels of any two paths with the same endpoints, since the map is planar. Here there is just one \(T\)-vertex, so this equates \(x_i=x_{pi}\). Conversely those equalities suffice: the two appearances at a \(p\)-vertex give the same edge label, making every facial word trivial. In role one the analogous planar pair \((q,U)\) gives \(x_i=x_{qi}\) since \(U\) has one vertex. The two matching involutions generate precisely the packets. Role two now gives the asserted presentation, the even sites contributing empty words.

## The two components of the pure coset action

Pass to two layers by taking the flip \(d\), the pair \((k,k^{-1})\), and \(u=(S,R^{-1})\). The [two-slot doubling identity](two-variable-colours-over-two-pure-triple-slots-encode-every-sphere.md#exact-group) preserves the filled stabilizer. Rereference at \(d\) and rename the three rows
\[
                    A=du,\qquad C=d,\qquad B=d(k,k^{-1}).
\]
Then \(K=CB=(k,k^{-1})\), \(\langle B,C\rangle\) is regular on each six-sheet block, and \(P=A^{-1}C=(S^{-1},R)\). The two components of \(\langle P,K\rangle\) are exactly the two layers because both marginals above are connected. Choosing either one as the first layer and using \(C\) to identify the other recovers the native three-role chart. The unique length-\(n\) cycle of \(S\) is \(T\), since \(q\) has transpositions and \(L\) moves at most \(n/2\) sites. Its chosen origin fixes all its numerical names, and the roles are recovered through \(k\). Thus at most \(2n\) possible readings give a pair of packet orders. An automorphism of a transitive action acts freely on sheets; the centralizer of the fixed \(B,C\) has order \(6^n n!\), giving the claimed labelled lower count.

## A surviving family of different orders

Take \(s=2\). With the packets numbered \(1,\ldots,m\), choose any subset \(J\) of the middle packets \(2,\ldots,m-1\). The second clock's packet order is
\[
                   1,\quad J\text{ increasing},\quad m,\quad
                             J^{\mathrm c}\text{ decreasing}
\]
with complement among the middle packets. On the two ports per packet use a partial matching connecting the second port of \(i\) to the first port of \(i+1\) for \(1\le i<m\). Take \(L=M\) equal to this matching. It is noncrossing in the first order. In the second order the path \(1\!-\!2\!-\cdots-\!m\) does not cross itself: for each \(i\), the vertices at most \(i\) form one circular interval. Edges with disjoint ends therefore do not interlace. Split each vertex into its two ports in whichever local order preserves the noncrossing path. Both local orders of two ports are available in \(pU\). In the presentation \(M^{-1}L=1\); its rows equate neighbouring packet names along the path. The root letter kills them all. Thus \(H\ge 2^{m-2}\) different packet orders actually pass, with both \(\langle P,K\rangle\) components connected. Faster growth requires more choices passing the signed word above relative to the number \(sm\) of available ports.

[Executable clock, group, orbit and register checks](verify_pure_packet_ports.py)
