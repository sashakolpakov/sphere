# Two independent signed return families on the same packet generators

In the pure coset action of \(C_\infty*S_3\), one can visit *all* packets twice in each long port clock. This gives two independently programmable families of return words on a common set of generators. In each phase \(a=0,1\) prescribe any positive port count \(w_{ia}\) in each packet \(i=1,\ldots,m\). The number of regular \(S_3\)-blocks is
\[
                     n=2\sum_{i,a}w_{ia}.
\]
Let \(\tau\) be the numerical circular order of the packets and \(\pi\) any second packet order, rooted at packet one. Use linear lists starting there, with the reversed list in phase one. The first port clock visits all phase-zero ports in packet order \(\tau\), followed by all phase-one ports in the reverse order. The second does the same with \(\pi\). Within each visit both list its ports in the same order.

For each phase independently choose \(L_a,M_a\) on its port set, with \(L_a^{-1}\) noncrossing on the first induced order and \(M_a^{-1}\) noncrossing on the second. Write \([i]\) for the packet containing a port \(i\). The filled stabilizer has presentation
\[
 \left\langle z_1,\ldots,z_m\ \middle|\ z_1,\quad
   \prod_{i\in\gamma}^{\longrightarrow} z_{[i]}z_{[L_a i]}^{-1}
     \quad (a=0,1;\ \gamma\text{ a cycle of }M_a^{-1}L_a)\right\rangle .
\]
This allows noninvolutive moves and different port counts in either phase. If \(H\) choices of the second order admit trivial presentations, the pure named inventory again satisfies \(V_n\ge 6^n n!H/(12n^2)\). The two \(\langle A^{-1}C,CB\rangle\)-components are connected individually, so the relative order remains registered in the actual coset action.

## Building and reading both sweeps

In packet \(i\), suppress the packet index and write \(d=w_{i0}+w_{i1}\). Use \(u_j,v_j\) for \(j\) cyclically numbered modulo \(d\). Define two matchings
\[
 q:u_j\leftrightarrow v_j,\qquad
 p:v_{j-1}\leftrightarrow u_j .
\]
Their joint orbit is the whole packet. Divide the \(j\)-list into the consecutive intervals \(I_0,I_1\) of the prescribed lengths. On all underlying sites use the following two full cycles.

* For \(T\), list phase zero packets in forward \(\tau\)-order and phase one packets in reverse. At a visit list the pairs \(u_j,v_j\) for \(j\in I_a\) in increasing order.
* For \(U\), list phase zero packets in forward \(\pi\)-order and phase one packets in reverse. At a visit list the pairs \(v_{j-1},u_j\) for \(j\in I_a\) in increasing order.

In \(T\), \(q\) consists of adjacent pairs. For \(p\), all but two edges of each packet also connect consecutive positions. Its other two edges connect the end of the first packet visit to the start of the second, and the end of the second to the start of the first. They are nested within the packet and the edges of different packets are nested since their order of visits reverses. Thus \(p\) is noncrossing in \(T\). In \(U\) the same argument applies with \(p,q\) exchanged. Moreover \(Tq\) and \(pU\) fix every \(v_j\). Each is one full cycle of the \(u_j\)'s, in exactly its stated order.

Set \(L=L_0L_1\) and \(M=M_0M_1\) on the \(u_j\)'s and fix the \(v_j\)'s. Each entire phase is an interval, so the two choices combine to give the required noncrossing inverse permutations on the two full port clocks. Use the native three-role matchings
\[
                     1,\quad k,\quad (T,q,L),\quad(p,U,M),
                  \qquad k:0\to1\to2\to0 .
\]
The [two-page packet calculation](two-independent-packet-orders-with-many-common-ports-in-the-pure-mother.md#the-three-address-roles) applies: the two \(k\)-marginals are connected planar, and the two complete address roles equate the generator names along \(p\) and \(q\). Their joint orbits are precisely the packets. The remaining return splits by phases because both \(L,M\) preserve phase. This gives the presentation above, including the root generator. The same doubling and choice of starting layer and \(T\)-origin cost at most \(2n\) readings; the known widths let one read packet names in the first sweep. The chosen \(T\)-origin and the widths identify the actual phase-zero ports. Starting the \(pU\)-cycle at the known first port of packet one therefore reads \(\pi\) without an additional choice. [Pure-action inverse and the centralizer factor](two-independent-packet-orders-with-many-common-ports-in-the-pure-mother.md#the-two-components-of-the-pure-coset-action)

## Connected meanders give distinct successful relative orders

Take \(w_{ia}=1\) and even \(m=2b\). On the first clock choose any ordered pair of noncrossing perfect matchings \(D_0,D_1\) whose union is one alternating polygon. Let \(\pi\) follow the polygon from packet one, starting with its \(D_0\)-step. In phase \(a\) set \(L_a=M_a=D_a\), identifying the ports with their packets. The two matchings remain noncrossing on the reversed first-clock order, and they are adjacent-pair matchings on \(\pi\) and its reverse. Every return word identifies the names of its two \(D_a\)-neighbours. Connectedness therefore kills all packet generators after the base name is set to one.

Conversely the rooted \(\pi\)-list reconstructs the two matchings by alternating its edges, starting with \(D_0\). Hence \(H\ge M_b\), where \(M_b\) counts connected meanders on the \(2b\) named sites of the original line order. In this case \(n=4m\). The two-sweep test retains this entire stock as distinct relative orders; its value for noninvolutive choices is given by the two word families above. [Connected meander enumeration](connected-meander-rates-in-two-full-cycle-wreath-slices.md)

[Unequal-width clock, native group-rank, and meander inverse checks](verify_two_packet_sweeps.py)

## Exact factorial target for a second positive family

Let \(s\) be the full successor on \(2d\) interleaved leaf names \(e_i,o_i\), \(i\in\mathbb Z/d\), with \(d\ge3\) odd. Let \(f\) fix zero and pair its \(d-1\) other indices. Form a perfect matching \(J\) by pairing \(e_i\) with \(o_{f(i)}\), and let \(J'=s^{-1}Js\). Their union is one alternating polygon. Indeed \(JJ'\) sends \(e_i\) to \(e_{f(f(i)-1)}\), a full cycle of even leaves. Each alternating component would contribute a separate even orbit. This is the [translated-matching stock](translated-matchings-and-two-parity-preserving-doublet-lanes.md).

Now replace the compulsory pair \(e_0,o_0\) of \(J\) by two fixed sites, to get \(D\), and take \(E=s^{-1}Ds\). The two edge-coloured matchings of \(D,E\) are the previous polygon with one edge of each colour removed. Every resulting component is a path with a fixed endpoint; an isolated vertex is allowed. On leaf letters \(y_x\), the positive returns \(W(D;y),W(E;y)\) kill every generator: each fixed endpoint is a singleton relation, and each transposition identifies one letter with the inverse of the other. A separate star-root packet can therefore supply the base letter. There are exactly \((d-2)!!\) different \(D\).

One sweep alone supplies arbitrary honest positive cycle words in an unequal star. Use one root packet with as many active ports as there are leaves, and one port per leaf. Pair root ports to the leaves in reverse order by the matching \(L\) of the first clock, and by the matching \(M\) of the second. Each is noncrossing. With the root name set to one, the mixed alternating polygons give one positive word and its redundant inverse per cycle of the relative leaf permutation (up to simultaneously reversing cyclic readings). The sequence of leaf names in the two clocks records that permutation. To apply the factorial target it suffices to obtain the translated words, or their normal consequences, on those same leaf generators at \(o(d\log d)\) total ports while retaining the \(D\)-list. The two-sweep theorem supplies an independently programmable second bank; it does not assert that the translated words are implemented there.
