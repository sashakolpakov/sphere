# Unequal reversing intervals remove the fixed-site torsion

Let \(s,c\) permute \(d\) stations. Give station \(j\) an odd length \(L_j\ge1\), constant around each \(s\)-cycle. On \(M=\sum L_j\) packets define
\[
 a(j,t)=(s j,L_j-1-t),\qquad b(j,t)=(j,t+1)
\]
with \(b(j,L_j-1)=(cj,0)\). Take the two-register quaternion transports \((a,b,ba)\), composing from right to left. Put \(Pj=s^{L_j}j\). On the bottom sites \((j,0)\) the two induced returns are
\[
                w=s c^{-1}s^{-1}c^{-1},\qquad v=cP^{-1}c^{-1}P^{-1}.
\]
The full clock and planar page conditions are precisely that \(vw\) is full and \(\delta(w)+\delta(v)=d-1\).

Indeed \(U=ab^{-1}a^{-1}b^{-1}\) fixes every interior site and acts by \(w\) at the bottom. For \(V=ba^{-1}b^{-1}a^{-1}\), follow alternating half steps \(b^{-1}a^{-1},ba^{-1}\). Starting at the bottom of \(j\), the first \(L_j\) half steps accumulate \(s^{-L_j}\) and cross a backwards seam to the top of \(j'=c^{-1}P^{-1}j\). The next \(L_{j'}\) accumulate \(s^{-L_{j'}}\) and cross a forward seam to the next bottom. At the intermediate complete steps the visited levels are first positive even, then positive odd, so this is the first bottom return. This also allows length one. Summing the return times \((L_j+L_{j'})/2\) over the starting bottoms gives \(M\), exhausting the sites. Hence \(c(U)=M-d+c(w), c(V)=c(v)\), and \(VU\) induces \(vw\) with no additional cycles. Here \(c(p)\) denotes the number of cycles of a permutation.

## The retained choices

Use the stations of the [three-cycle construction](arbitrary-three-cycle-choices-with-planar-two-registers.md). Namely \(d=3k\), \(k\) odd, \(c\) is the numerical successor, and \(s\) acts by a permutation \(\pi\) of \(h\) disjoint three-cycles on each of the first two residue banks and by the identity on the third. The previous calculation gives \(w\) full. Choose \(L_j\) equal to the length of the \(s\)-cycle through \(j\). Then \(P=1\), \(v=1\), and \(M=3k+12h\). The full cycle \(b^2\) determines \(b\), since this cycle has odd length and its centralizer is cyclic. The fixed sites of \(a^2\) are precisely the one-site intervals. These exist on the third bank. Between them read consecutive three-site intervals in the direction of \(b\). The action of \(a^2\) on intervals gives \(s^2\), whose square gives \(s\). Choosing a station origin recovers \(\pi\). Thus at least \(k!/(M\,3^h h!(k-3h)!)\) nonisomorphic square pairs survive. At \(h=\lfloor k\log^* k/\log k\rfloor\) this gives \(\Omega(k\log^*k)\) in the logarithm. The square-cycle genus remains \(6h\).

## Exact fibre and abelianization

The following applies whenever \(d\) is odd, \(c,w\) are both full, all \(s\)-cycles are odd and \(L_j\) equals their length. In the native presentation gauge the interior \(b\)-edges of every interval. Denote its remaining seam by \(C_j:j\to cj\). Every fixed \(U\)-return at positive level identifies two consecutive \(a\)-arrows with the same source station: from level \(t\ge1\) their levels at \(s^{-1}j\) are \(L_j-t\) and \(L_j-t-1\). This leaves just \(S_j:j\to sj\) per station. Let \(H_j\) be the path going once around the directed \(S\)-cycle from \(j\). In composition order the \(V\)-return at \(cj\) is \(C_j H_j^{-1}C_j^{-1}H_{cj}^{-1}\). Thus \(S\)-transport preserves the cycle loops and \(C\)-transport inverts them. After basing, they generate a single normal cyclic subgroup \(\langle H\rangle\) of the native group \(G\). These and the unique \(w\)-return are all the relations, by the [registered-tree presentation](the-four-neighbour-group-of-the-two-face-quaternion-pencil.md#the-free-factor-and-the-second-set-of-rows).

Divide by \(H\). Every \(S\)-cycle is now filled by its once-around relation and contracts to a vertex. The resulting graph has \(c(s)\) vertices and \(d\) directed \(C\)-edges. It is connected since \(c\) is full. The quotient \(\bar G\) has this graph and a single relator. The relator traverses every \(C\)-edge exactly twice backwards: \(w\) is full and both occurrences of \(c^{-1}\) run over all stations. Choose a spanning tree and write \(x_1,\ldots,x_r\) for the directed edges outside it, where \(r=d-c(s)+1\). After gauging the tree the relator contains each \(x_i^{-1}\) exactly twice. Thus \(\bar G_{\rm ab}=\mathbb Z^{r-1}\oplus C_2\).

The loop \(c^d\) inverts \(H\), since \(d\) is odd. The image of \(H\) in the abelianization therefore has order at most two. The ambient quaternion character \(a\mapsto i,b\mapsto j\) kills both original visible words. At a bottom site the path for an \(S\)-edge is read by \(b^{-(L_j-1)}a\), so its quaternion value is \(\pm i\). The fibre loop has odd length in these edges and maps to \(\pm i\), also after basing. A \(C_j\)-edge is read by \(b^{L_j}\) with value \(\pm j\). The loop \(c^d\) maps outside \(\langle i\rangle\). Thus \(G\) surjects onto \(Q_8\). The induced extension of \(\bar G_{\rm ab}\) by the order-two fibre image splits, since a binary character from \(Q_8\) nonzero on the fibre supplies a retraction. In particular
\[
            G_{\rm ab}=\mathbb Z^{4h}\oplus C_2\oplus C_2
\]
in the three-cycle family. For \(h=0\) the original native group is finite. In the Klein group \(csc^{-1}=s^{-1}\) the full return imposes \((s^2c^{-2})^d=1\) on the stabilizer generated by \(s,c^d\). This is the binary dihedral group of order \(8d\).

## An optimal repair in the actual sheet stabilizer

In the three-cycle family choose an origin that is an \(s\)-fixed station and number the packets along \(b\), starting at zero on its length-one interval. For station \(j\) let \(m_j\) be its first packet number and \(n_j=m_{s j}+L_j-1\) its image under \(a\). In the stabilizer of the origin in the mother \(F(a,b)\), the Schreier generators from the numerical \(b\)-tree include
\[
                 H=a,\qquad Z=b^M,\qquad X_j=b^{-n_j}a b^{m_j}.
\]
Here \(H\) is the fibre at the fixed origin. Take every station but one from each nontrivial \(s\)-cycle. At each selected station impose
\[
                  X_j=H Z^{q_j},\qquad
                  M q_j\equiv n_j+m_j\pmod4,\quad |q_j|\le2.
\]
There are exactly \(d-c(s)=4h\) new relators. Each has length at most four in the same Schreier generators. The quaternion character preserves every equation, since \(j^{-n}i j^m=i j^{n+m}\) for the quaternion units.

Divide the repaired group by its normal cyclic fibre. With the numerical \(c\)-tree chosen instead of the previous tree, its generators before the one \(w\)-return are \(Z\) and one \(X_j\) per station, subject to the product of the \(X_j\)'s around each \(s\)-cycle being one. The fixed stations contribute no generators; one \(X_j\) per other cycle is eliminated. The \(w\)-return uses each station \(S\)-edge once positively and once negatively and the numerical wrap twice backwards. Its exponent sum in every \(X_j\) is zero, including after elimination; its exponent in \(Z\) is \(-2\). Setting the remaining \(X_j=Z^{q_j}\) therefore leaves exactly \(C_2\).

In the repaired group itself \(Z\) inverts \(H\). Since the quotient by \(H\) is \(C_2\), write \(Z^2=H^t\). Conjugating by \(Z\) gives \(H^{2t}=1\). The preserved map to \(Q_8\) takes \(Z^2\) to \(-1\), so \(t\ne0\). The fibre and the whole group are finite. One extra relation \(H^4=1\) makes the quotient exactly \(Q_8\): its order is at most eight and it still maps onto all eight. The \(4h\) relations for finiteness are minimal, since the original rational rank is \(4h\).

In the free mother these relators are the based conjugacy comparisons \(b^{-n_j}a b^{m_j-q_j M}a^{-1}\). The repair is exact in the sheet stabilizer. The sphere lower bound still requires realizing its relations by first returns of a valid triangulation table while retaining the input at sublogarithmic cost per independent comparison. [Check from the coset permutations](verify_unequal_interval_quaternion_repair.py)

## Exact repaired group

In fact the repaired quotient is the binary dihedral group \(Q_{8c(s)}\). Here is the computation, with the root and tree conventions above. First leave out the long \(w\)-return. After the \(4h\) identifications the remaining group is the Klein group
\[
                  B=\langle H,Z\mid ZHZ^{-1}=H^{-1}\rangle .
\]
To verify both directions, introduce the fibre loops at each station as generators defined by the \(S\)-cycle paths. The \(C\)-relations on the numerical tree set their based values to \(H^{(-1)^j}\) at station \(j\), and the wrap gives the displayed Klein relation. All but one \(S\)-arrow per cycle have assigned values \(HZ^{q_j}\). Change the station gauges by \(Z^j\): an arrow from \(j\) to \(l\) with assigned value \(E\) becomes \(Z^l E Z^{-j}\). All assigned \(S\)-arrows now have even \(Z\)-exponent, by the parity in the congruence for \(q_j\), and commute in \(\langle H,Z^2\rangle\). Every local fibre loop now has value \(H\). On each cycle there is a unique remaining \(S\)-value that makes their product \(H\); it too has even \(Z\)-exponent. Consequently every rotation of this cycle gives the same required loop. All \(C\)-edges are pure odd powers of \(Z\), with total exponent one around the numerical circle. These assignments satisfy all relations in \(B\), while elimination of the remaining \(S\)-values leaves only \(H,Z\). This proves the claim before the long return.

Write \(y_j\) for the \(H\)-exponent of the regauged \(S_j\). Then \(\sum_{j\in O}y_j=1\) on every \(s\)-cycle \(O\). In each \(w=s c^{-1}s^{-1}c^{-1}\) step the two \(S\)-values contribute their \(H\)-exponents with the same positive sign, because the intervening \(C\)-value inverts \(H\). The step has even \(Z\)-exponent. The full return over all stations thus reads exactly \(H^{2c(s)}Z^{-2}\). This gives the dicyclic presentation \(Z^2=H^{2c(s)}, ZHZ^{-1}=H^{-1}\), of order \(8c(s)\): \(H^{4c(s)}=1\), and the standard binary dihedral pair of this order realizes both generators.

## Disjoint generator equalities on a thinner superexponential stock

Restrict the support of \(\pi\) to positive multiples of four among \(0,\ldots,k-1\), keeping macro-station zero fixed and starting the numerical tree at its first residue. All moved station indices \(3j+r\) retain their parity under \(s\); the physical start of each interval has the same parity as its station index. Hence \(n_j+m_j\) is even throughout. The required quaternion value of \(X_j\) is now either \(i\) or \(-i\). Instead of a power of \(Z\), use one existing generator from a fixed station \(f\). Its actual value in \(G\) is \(X_f=H^{(-1)^f}\), by the true \(V\)-returns and the numerical tree. Choose the parity of \(f\) to give the required quaternion value and impose just \(X_j=X_f\). The preceding Klein computation is unchanged: these assignments have even regauged exponent, and the last arrow of each cycle again makes its product \(H\). The quotient is still exactly \(Q_{8c(s)}\).

The \(4h\) equality pairs may be made disjoint. At most two selected sources lie in any moving macro block. The two preceding macro blocks consist of six fixed stations, three of each parity. Use two distinct donors from this window and use the disjoint windows at different moving macro indices. Measured on the original numerical packet circle, every chosen donor is within nine steps of the start of its source. Up to cyclic conjugation the additional base word then has the form \(a b^{u}a^{-1}b^{-v}\), with \(u=m_j-m_f\), \(v=n_j-m_f\) and \(|u|\le9\). The other exponent depends on the chosen three-cycle. If \(n=\lfloor(k-1)/4\rfloor\), the input stock has size \(n!/(3^h h!(n-3h)!)\) before the at-most-\(M\) relabelling loss. This still gives \(\Omega(k\log^*k)\) in the logarithm for the stated sparse choice of \(h\). What remains is to realize these disjoint comparisons by first returns in a sphere-counting construction.

## A shared list of actual mother-group returns

At each packet degree \(M\), give the same word list to every input in the disjoint-pair family:
\[
 U,\ V,\ a^4,\quad
 a b^u a^{-1}b^{-v}
 \quad (1\le u\le9,\ |v|<M,\ u+v\equiv0\pmod4).
\]
Impose all first returns of these words at their respective coset cycles in \(F(a,b)\). The resulting stabilizer quotient is exactly \(Q_8\) for the whole stock.

Put \(u=m_j-m_f\) and \(v=n_j-m_f\). The comparison word fixes site \(n_j\): starting there, \(b^{-v}\) reaches the fixed donor \(m_f\), then \(a^{-1}\) fixes it, \(b^u\) reaches \(m_j\) and \(a\) reaches \(n_j\). Basing by the numerical tree gives
\[
 b^{-n_j}(a b^u a^{-1}b^{-v})b^{n_j}
       =b^{-n_j}a b^{m_j-m_f}a^{-1}b^{m_f}=X_j X_f^{-1}.
\]
The congruence is precisely the donor parity. Also \(a^4\) fixes the origin, where its return is \(H^4\). Thus the full return quotient is a quotient of the already proved order-eight group. Every word in the list maps to one under the ambient quaternion character; consequently so do all its based powers, and the quotient still surjects onto \(Q_8\).

This proves the required finite quotient with genuine returns of an explicit list of \(O(M)\) peripheral words. The established sphere transfer uses its own prescribed peripheral data and a size bound. Encoding this enlarged list, or just its needed returns, in such a triangulation at the required cost remains a separate condition.

## Trivial return quotient on eight times as many cosets

Write \(F=F(a,b)\), let \(S\) be the original sheet stabilizer and let \(K=S\cap\ker\chi\), with \(\chi:F\to Q_8\) the quaternion character. Use the diagonal action on packets times the regular eight-element quaternion set. It is transitive because \(\chi(S)=Q_8\), and the root stabilizer is \(K\). The first returns of the enlarged list normally generate **all** of \(K\).

Indeed each listed word has quaternion value one, so its cycle lengths upstairs agree with those downstairs. Fix a based return downstairs. It belongs to \(K\), and the eight lifts of its cycle supply its conjugates by representatives of \(S/K\), up to \(K\)-conjugation. The downstairs returns normally generate \(K\) inside \(S\) by the order-eight calculation. Taking those eight conjugates therefore normally generates \(K\) inside \(K\) itself.

Forgetting the quaternion coordinate costs at most \((8M)^2\) in the count. Right regular quaternion translations commute with the lifted action and their orbits give the original packet action. In a transitive action a commuting bijection is determined by the image of one point. The centralizer thus has order at most \(8M\), so it has at most \((8M)^2\) ordered pairs that could generate the forgotten quaternion subgroup. Each such subgroup specifies one quotient action up to isomorphism. The lifted family still has \(\Omega(k\log^*k)\) in its logarithm.

These are cosets of a free mother with an enlarged list. In the oriented flag mother \(\Gamma=A_4*_{C_3}S_3\), normal generation must come from the first returns of the prescribed word \(b^{-1}t\), with free finite-factor actions. [Flag-subgroup criterion](mother-group-permutation-coordinates.md#the-exact-sphere-subset) A conversion that preserves this count and costs \(o(k\log^*k)\) flags would suffice for the sparse family.

The dense specialization gives a stronger count for this enlarged list. Take \(k=12h+1\) and move all \(3h\) positive multiples of four. Then \(M=48h+3\), the support and the register sizes are fixed in advance, and there are \((3h)!/(3^h h!)\) choices of the cyclic orders. The station-origin loss and the lift-forgetting loss together are polynomial in \(M\). For \(D=8M=384h+24\) this gives at least
\[
                  \exp\bigl((D/192)\log D-O(D)\bigr)
\]
nonisomorphic transitive imprimitive \(F\)-sets of degree \(D\), with the entire point stabilizer normally generated by the listed returns. For this specialization a conversion into flag actions using \(o(h\log h)\) flags and losing \(o(h\log h)\) in the log count would suffice.

## Fixed finite lists with unbounded exponential bases

In fact one donor offset works throughout. At the two moved stations of macro index \(4l\), the packet starts are \(m_0,m_0+3\). Both \(m_0-5\) and \(m_0-2\) are fixed sites in the preceding six-packet window. Use the donor \(m_f=m_j-5\) in both cases. All move starts in the same residue bank agree modulo four: each earlier moving macro index adds four packets. Thus \(n_j-m_j\equiv2\pmod4\), and the quaternion congruence holds. All these donors are distinct.

Choose any positive integer \(s\). Set \(h=sr, k=12h+1\), and partition the \(3h\) consecutive moving indices \(l=1,\ldots,3h\) into \(r\) blocks of \(3s\). Allow every partition of each block into directed three-cycles. At index \(4l\) the two starts are exactly \(16l-4\) and \(16l-1\). Thus if an arrow goes from \(l\) to \(l'\) in the same block, its required comparison word is
\[
                 a b^5 a^{-1} b^{-(16t+7)},\qquad t=l'-l .
\]
For this entire sequence of degrees the same finite list suffices: use these words for \(0<|t|<3s\), together with \(U,V,a^4\). Its length and the lengths of its words depend only on \(s\). Each word lies in \(\ker\chi\) because \(5+(16t+7)\equiv0\pmod4\). Every required donor relation occurs, so the eightfold lift again has trivial return quotient.

At \(D=384sr+24\) the number \(A_s(D)\) of isomorphism classes so obtained satisfies
\[
 A_s(D)\ \ge\ \frac{1}{M D^2}
            \left(\frac{(3s)!}{3^s s!}\right)^r, \qquad M=D/8 .
\]
Consequently, with the list fixed **before** sending the degree to infinity,
\[
 \liminf_{r\to\infty}\frac{\log A_s(384sr+24)}{384sr+24}
 \ \ge\ \frac{\log((3s)!/(3^s s!))}{384s}
 \ =\ \frac{\log s}{192}+O(1).
\]
The bases for these finite lists are therefore provably unbounded. An additive conversion cost depending arbitrarily on \(s\) could be absorbed by increasing \(r\). If the conversion has multiplicative degree cost \(c(s)\), the displayed estimate suffices when \(c(s)=o(\log s)\) and the loss in log count is \(o(D\log s)\). A single fixed word in the flag mother still has to implement the required returns at that cost.

## Registering one fixed rank-two subgroup

For every packet permutation \(a\) and every full odd clock \(b\) of degree \(M\), put \(R=\langle b^4,a b a^{-1} b\rangle\), \(V=b a^{-1} b^{-1} a^{-1}\), and \(S=\operatorname{Stab}_{F(a,b)}(0)\). Impose all of \(S\cap R\) by normal closure in \(S\), together with one based first return per \(V\)-cycle. The quotient is exactly \(Q_8\times C_g\), where \(g\) is the gcd of the \(V\)-cycle lengths.

First impose only \(S\cap R\). The clock \(b^4\) is full, so use access paths \(l_i=b^{4t_i}\) to all sites. Put \(Z=b^M\), which satisfies \(Z^4=1\), and \(z=Z^e\) with \(eM\equiv1\pmod4\). Each based \(b\)-arrow has value \(z\), since \(4t_i+1-4t_{i+1}\) is a multiple of \(M\) congruent to one modulo four. Write \(Y_i=l_{ai}^{-1}a l_i\). The based arrows of \(a b a^{-1} b\) are trivial since their access paths lie in \(R\). Starting at the \(b\)-predecessor of \(ai\) gives \(Y_{i+1}=z^{-1}Y_i z^{-1}\). Going around the clock shows that \(Y_i\) inverts \(z^M\), hence inverts \(z\). Thus all \(Y_i\) equal one element \(Y\). The exact presentation is \(\langle z,Y\mid z^4=1,\,YzY^{-1}=z^{-1}\rangle\): the based arrows generate, and the ambient map \(b\mapsto z,a\mapsto Y\) kills \(R\) and evaluates those arrows to the indicated generators.

Here \(V=z^2Y^{-2}\) is central, so its first returns impose just \((z^2Y^{-2})^g=1\). The order is \(8g\): the prequotient has normal forms \(z^iY^j\), \(0\le i<4\), and powers of the central relator shift \(j\) by multiples of \(2g\). Since \(g\mid M\) is odd, \(z,Y^g\) generate \(Q_8\) and \(Y^4\) generates a central group of order \(g\). Any \(a\) fixing two consecutive sites gives \(g=1\). There are at least \((M-2)!/M\) inequivalent such actions, by fixing two specified sites and quotienting by the centralizer of the named clock.

The subgroup condition includes mixed loops. Inside \(S\cap R\), filling only the individual cycle words of the two displayed generators leaves free rank \(M-c\), where \(c\) is the number of cycles of \(a b a^{-1} b\). Indeed the two noncommuting generators freely generate their rank-two subgroup. In its packet Schreier graph the full clock circle contracts after killing the wrap. Each second-generator edge contributes a free letter, and one product relation per disjoint cycle eliminates exactly one. An application in the flag mother still has to realize the required mixed loops through its prescribed word.
