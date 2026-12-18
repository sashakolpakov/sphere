# Offset packet returns in the two-generator mother

Let \(p\) be a fixed-point-free involution of \(k\) packet addresses, \(S=(1\,\ldots\,k)\), and \(b\ge2\) an even packet width. Choose a permutation \(K\) whose pairs \(E_j,B_{Kj}\) are noncrossing in the order \(B_1,E_1,\ldots,B_k,E_k\). There is a recoverable \(24bk\)-sheet action of \(F(P,Q)\). Its complete \(P,Q,[P,Q]\) return quotient has the following presentation with one letter \(Y_j\) per packet and \(Y_{pj}=Y_j^{-1}\).

1. For each cycle of \(pK\), impose the product of \(Y_{Kj}\) along that cycle.
2. On two copies \(L_j,B_j\) of the packet set, initially send \(L_j\mapsto L_{Sj}\) and \(B_j\mapsto B_{KS^{-1}j}\). Interchange the targets of \(L_k,B_1\) to obtain \(F\). Let \(G\) exchange \(B_{pj},L_{pSj}\) for \(1\le j<k\), fixing the remaining sites. Put \(W(L_j)=W(B_j)=Y_j\). For each cycle of \(GF^{-1}\) impose
   \[
    \prod_{i\text{ along the cycle}} W(F^{-1}i)W(GF^{-1}i)^{-1}.
   \]

At \(k=2h\) the halfturn \(p(j)=S^h j\) always gives a trivial group for the choice \(K=(h\,h+1\,\ldots\,2h)\). This includes chords of unbounded crossing genus in their recovered numerical ordering. More generally, let \(a_k\) count the fixed-point-free \(p\) admitting at least one successful \(K\). At fixed \(b\) the unmarked sphere count at \(N=576bk\) is at least \(a_k/(24\cdot576)\). Thus the entropy needed here is entirely in the successful packet permutations.

## The four transitions

Use the [cyclic three-bank register](three-cyclic-prefix-registers-and-the-exact-common-transposition-test.md). Write \(m=bk\). The register addresses are \(\ell_i,r_i\), \(1\le i\le m\). The involution \(J\) moves the \(o\)-th index of packet \(j\) to the \((b+1-o)\)-th index of packet \(pj\). Set

* \(T_1(\ell_i)=r_i\), and let \(N\) act by \(J\) in each lane.
* \(H\) exchanges \(r_i,\ell_{i+1}\) for \(i<m\), fixing \(\ell_1,r_m\).
* \(T_2\) pairs consecutive \(\ell\)-sites at offsets \((1,2),(3,4),\ldots,(b-1,b)\). At the \(r\)-sites it pairs offsets \((2,3),(4,5),\ldots,(b-2,b-1)\) and pairs the last \(r\)-site of packet \(j\) to the first \(r\)-site of packet \(Kj\).

Use the successive increments
\[
 (T_1,H,T_2,T_2HT_1),\qquad (N,H,N,NHN)
\]
in the two registers. Products of permutations act rightmost first. The cumulative registers update on the right and return to the identity. The first marginal is transitive since \(H,T_1\) form a path. The second is transitive as well. Temporarily add the end edge \(r_m\leftrightarrow\ell_1\) to \(H\). Four alternating steps of this completed involution and \(N\) on the \(r\)-lane read \(J s^{-1}Js\) for the numerical \(m\)-clock \(s\). They advance the packet offset by two modulo \(b\). On passing from offset \(b-1\) to offset 1 the packet moves by \(pS^{-1}p\). On passing from \(b\) to 2 it moves by \(S\). Thus there is one orbit for each parity of offset. The \(N\)-step by itself interchanges the parities. Both lanes lie on the same alternating circuit, and removing its end edge leaves a path.

The cycle \(HT_1\) reads all \(\ell\)-sites in increasing order, then all \(r\)-sites in decreasing order. The matching \(T_2\) is noncrossing on this cycle. Each successive pair splits a cycle of the current product, since the remaining pairs lie on one side or the other. Consequently \(T_2HT_1\) has \(m+1\) cycles and transposition length \(m-1\). The length of \(NHN\) is also \(m-1\) by conjugation. Each marginal has total length \(4m-2\), as required for the three-bank presentation on \(2m\) addresses.

## Eliminating the interior letters

For a transition \((\tau,\nu)\), the register gives the cyclic products of \(Z_{\tau^{-1}i}Z_{\nu\tau^{-1}i}^{-1}\) along \(\nu\tau^{-1}\). Pin \(Z_{\ell_1}=z_0=1\) as the base edge. The common \(H\) identifies \(Z_{r_i}=z_i=Z_{\ell_{i+1}}\), with \(Z_{r_m}=z_m\). If two involutions commute on a four-cycle, their comparison gives precisely
\[
 Z_i^{-1}Z_{\tau i}=Z_{\nu i}^{-1}Z_{\nu\tau i}.
\]
Writing \(D_i=z_i^{-1}z_{i-1}\), the \((T_1,N)\) squares therefore impose \(D_i=D_{Ji}\). In \((T_2,N)\), an \(\ell\)-square at consecutive offsets \(i,i+1\) with odd \(i\) gives \(D_i^{-1}=D_{Ji-1}=D_{i+1}\). At even \(i\) strictly inside the packet the \(r\)-square gives \(D_{i+1}^{-1}=D_{Ji}=D_i\). The fixed-point-free condition on \(p\) ensures these are genuine four-cycles. The packet width is even, so all packet endpoints have \(z_i=1\). Every other \(z_i\) alternates between 1 and a single letter \(Y_j\) in packet \(j\), with \(Y_{pj}=Y_j^{-1}\). In register addresses, \(Z\) reads \(Y_j\) at even \(\ell\)-offsets and odd \(r\)-offsets and reads 1 elsewhere. This substitution is reversible by choosing one representative of each packet pair.

In the remaining \((T_2,N)\) comparison the last \(r\)-site \(E_j\) steps by \(T_2\) to \(B_{Kj}\), the first \(r\)-site, and then by \(N\) to \(E_{pKj}\). Its factor reads \(Y_{Kj}\). Starting at the opposite parity around the same alternating polygon gives the inverse cyclic word. This gives precisely the first family of relators.

## Shortening the wrap

Set \(F_0=T_2HT_1\), \(G_0=NHN\). A \(G_0\)-pair with one \(F_0\)-fixed endpoint can be deleted by fixing its two endpoints in \(G_0\). The mixed walk enters the fixed endpoint and immediately returns, reading \(Z_vZ_u^{-1}Z_uZ_v^{-1}\). If both endpoints are \(F_0\)-fixed this removes a whole trivial word. At each \(G_0\)-fixed endpoint the corresponding factor is 1, so remaining walks may use first return of \(F_0\) on the surviving pairs and any retained fixed sites.

Every odd \(\ell\)-site is \(F_0\)-fixed. So is every odd \(r\)-site except the first site of a packet. A \(G_0\)-pair is \(r_{Ji}\leftrightarrow\ell_{J(i+1)}\) for \(i<m\). If \(i\) is odd, its \(\ell\)-endpoint is fixed. If \(i\) is even and not a packet end, its \(r\)-endpoint is fixed. The surviving pairs are precisely \(B_{pj}\leftrightarrow L_{pSj}\), with \(L_j\) the last \(\ell\)-site of packet \(j\). Keep all \(L_j,B_j\), including the two fixed sites of \(G\). On the even \(\ell\)-sites \(F_0\) advances two numerical positions except at \(L_k\), where it enters \(B_{Kk}\). On each \(B_j\) it moves to \(B_{KS^{-1}j}\) except at \(B_1\), where it enters the even \(\ell\)-sites of packet 1. First return is exactly \(F\) in the statement. Every retained endpoint has label \(Y_j\).

## An unbounded-genus matching with trivial quotient

For the halfturn, use variables \(Y_1,\ldots,Y_h\) and \(Y_{j+h}=Y_j^{-1}\), with \(h\ge2\). The permutation \(pK\) fixes \(2h\) and has one other cycle. The singleton gives \(Y_h=1\). The other word freely reduces to a conjugate of \(Y_h^{-1}\).

The wrap has a single through-cycle containing \(L_1,\ldots,L_{2h},B_h,\ldots,B_1\) in that order. All other \(B\)-sites are \(F\)-fixed. After deleting those backtracks exactly the chords \(B_i\leftrightarrow L_{i+1}\), \(1\le i<h\), remain on the through-cycle. Reading the two end turns gives \(Y_1Y_2^{-1}\) and \(Y_hY_{h-1}^{-1}\). The intermediate turns read
\[
 (Y_iY_{i-1}^{-1})(Y_iY_{i+1}^{-1}),\qquad 1<i<h.
\]
These identify all letters successively, and the singleton kills their common value. At \(h=1\) the singleton already kills the only letter. For the original single-clock matching, \(pS\) has \(\gcd(2h,h+1)\) cycles. Its genus \((h+1-c(pS))/2=\lfloor h/2\rfloor\) is unbounded.

## Reading the registration

The dense coset action is connected by marginal transitivity and the three-bank triangles. Phase increases by one under \(P\) and is constant under \(Q\). Bank increases by one modulo three under \(Q\) and is constant under \(P\). Both functions are fixed by their values at one coset, giving at most twelve phase/bank readings. At phase zero, \(Q\) identifies the three address sets. The four \(P\) steps then read the four rows in those coordinates, hence their increments. The path of \(H,T_1\) admits at most two choices of starting endpoint. Its sequential numbering reads \(J\) from \(N\) and hence \(p\) at the given width. The [fixed transfer](origami-sphere-lifts-on-one-four-cube-base.md) costs 24 tetrahedra per dense sheet with at most 576 inverse readings. This proves the inventory stated above. The [verifier](verify_offset_prefix_registers.py) compares the actual signed transition words after interior substitution and the dense and shortened native binary ranks. It also checks the explicit halfturn words.

## Two compulsory plane maps on the packet addresses

Passing requires componentwise planarity in two explicit packet maps. Write \(U=SpS\), \(m_0=U^{-1}pU\), and \(c=U^{-1}1\). If \(c=k\) put \(m_1=m_0\). Otherwise switch the pairs \((k,m_0 k),(c,m_0 c)\) to \((k,c),(m_0 k,m_0 c)\), defining \(m_1\). The necessary maps, specified by (vertex rotation, edge involution), are
\[
               (pK^{-1},p),\qquad (pK,m_1).
\]
In particular, for every orbit of \(\langle K,p\rangle\) the graph with vertex cycles of \(K\), paired edges \(p\), and their given rotations must be planar. Its three cycle counts are the same as for the first map.

The [conjugate-cycle planarity criterion](reading-conjugate-cycle-matchings-in-the-pure-mother.md) applies to the rotations of the \(P\)-columns and the transported columns under \(Q\). Each component is planar. Between the middle and right banks this is the bipartite map with the two banks as vertex sets. Its edges are the matching occurrences, ordered by time on the middle bank and reverse time on the right bank. Its four successive matchings are \(1,A,A,B\), where \(A=NT_1\) and \(B=NHN T_2 H T_1\). Delete the consecutive duplicate by collapsing its digons. For a three-matching map with \(1,A,B\) the faces are the cycles of \(A,B,A^{-1}B\), so with \(A\) a fixed-point-free involution the rotation map with vertices \(A^{-1}B\) and edge pairs \(A\) has the same orbits and Euler characteristics. Conjugating by \(HT_1\) gives rotation \(NT_2\) and edge pairs \(HNT_1H\).

The exact filled quotient already proved is independent of even width, so it suffices to use width two. Write \(u_j,v_j\) for the two \(\ell\)-sites in packet \(j\); the two \(r\)-sites are \(B_j,E_j\). The rotation at the \(B\)-ports is \(pK^{-1}\), at the \(E\)-ports it is \(pK\), and both inner sets \(u,v\) have transpositions indexed by \(p\). First use the temporary circular version of \(H\). Subdivided edges of the two outer maps then read
\[
 B_j\;--\;v_{pj}\;--\;v_j\;--\;B_{pj},\qquad
 E_j\;--\;u_{Uj}\;--\;u_{pUj}\;--\;E_{m_0j}.
\]
The middle step in either path takes the other dart of a bivalent vertex. Removing the temporary end pair conjugates the edge pairing by \((u_1,E_k)\). This leaves every \(B\)-arm untouched. If \(Uk=1\) it also leaves the \(E\)-arms unchanged. In the other case the two edges \((E_k,u_{Uk}),(u_1,E_c)\) become \((E_k,E_c),(u_1,u_{Uk})\). The old effective pairs are different because \(c=m_0 k\) would give \(Uk=p1\), whereas \(Uk=Sp1\). Suppressing bivalent vertices now gives exactly the stated two maps.

## Reading all surviving wrap words on the second map

Keep the bivalent \(u_j\)-vertices on the second map. On these darts and the \(E_j\) use the edge pairing \(A'=HNT_1H\) and rotation \(V=NT_2\) above. Put \(D=HT_1\). On each cycle of \(V^{-1}A'\) take the product of
\[
                 \omega_z=Z_{D^{-1}z}Z_{G_0 D^{-1}z}^{-1}.
\]
This gives precisely the wrap relators up to conjugation and identity words. Indeed the native product at \(G_0F_0^{-1}\) has factors \(Z_{G_0j}Z_j^{-1}\) after a cyclic shift. Conjugate its circuit permutation first by \(G_0\), then by \(D\). The result is \(V^{-1}A'\) and its factors are \(\omega_z\). On the first map \(D^{-1}B_j\) is the last \(r\)-site of packet \(j\), and \(G_0\) takes it to an odd \(\ell\)-site. Both have label 1. At \(v_j\) the two addresses are an odd \(\ell\)-site and an even \(r\)-site, again both labelled 1. All first-map words therefore disappear.

On the retained darts \(A'\) is \((E_j,u_{Uj})\) conjugated by \((E_k,u_1)\). The rotation sends \(E_j\) to \(E_{pKj}\) and \(u_j\) to \(u_{pj}\). Away from paths traversing the deleted \(H\)-pair, the weights simplify to \(\omega_{E_j}=Y_{Sj}Y_{Uj}\) and \(\omega_{u_j}=Y_{S^{-1}j}Y_{U^{-1}j}\). The formula with \(D,G_0\) covers the end cases.

Suppose \(pKp=K^{-1}\). Both packet maps have vertex rotations of order at most two, so their components are planar. The first family \(W(pK)\) identifies all \(Y_j\) on each \(K\)-cycle. On a two-cycle of \(pK\) its word is \(Y_{Kj}Y_{pj}=Y_{Kj}Y_j^{-1}\); at a fixed point it kills the letter. A \(K\)-cycle fixed as a set by \(p\) has even size and \(p\) acts on it as a fixed-point-free reflection. The reflection \(pK\) then has two fixed sites on that cycle, killing its common letter. Thus the free rank before the wrap equals the number \(a\) of pairs of distinct \(K\)-cycles exchanged by \(p\). In the tree with black vertices the cycles of \(K\), white vertices the cycles of \(KS^{-1}\), and edges the packet addresses, write \(X_{[j]}=Y_j\) at black vertices. A wrap chord from \(B_{pj}\) to \(L_{pSj}\) now carries \(X_{[j]}^{-1}X_{[Sj]}\). This joins consecutive black neighbours at the white vertex containing \(Kj,Sj\).

Only **one** wrap word per alternating circuit of \(m_1,pK\) is required. An alternating path supplies none. To prove this at the level of normal generation, contract the time-one middle/right matching in its own marginal graph. Filling the time-zero/time-one comparisons identifies opposite arrows of the first involution. The time-two/time-three comparisons do the same for the second involution and kill its fixed loops. The two equal middle matchings have already been identified by the time-one/time-two digons. In this groupoid the last comparisons walk around each alternating circuit in opposite directions, or travel out and back along an alternating path. The two circuit words are inverse up to their base paths. These identities persist after attaching the other marginal relations. The first-map words have already vanished individually and suppression of the bivalent vertices on the second map preserves its alternating components. Consequently passing requires at least \(a\) alternating circuit components of \(\langle m_1,pK\rangle\). The weights above test their joint normal closure.
