# Vertex and face words for an even paired path

Use the even version of the [two-block interval test](interval-differences-for-a-conjugated-matching.md). On the sites in the full order \(a_1,\ldots,a_k,b_k,\ldots,b_1\) let \(Q\) pair \(a_i,b_i\), and let \(K\) pair \(b_i,a_{i+1}\) for \(i<k\), fixing the two ends. Let \(Q'\) be a noncrossing perfect matching in this order. A registration is a permutation \(R\) such that \(R Q' R^{-1}=Q\). Impose transitivity of \(K,R\) and the plane-pair equality \(v+f=k+1\), where \(v=c(R), f=c(KR)\). A station is a \(K\)-orbit, with one letter \(d_{[i]}\) per station and one station pinned. The interval equations are
\[
 d_{[i]}^{-1}d_{[Qi]}=d_{[R^{-1}i]}^{-1}d_{[R^{-1}Qi]}.
\]
The following results decide the test for the group \(C_2\) on two classes of charts and bound all registrations when either \(v\) or \(f\) is small. The arguments use no upper bound on interval lengths.

## Integrating on the directed station graph

Give the arrow \([i]\to[R^{-1}i]\) the value \(j_i=d_{[R^{-1}i]}d_{[i]}^{-1}\). The equations identify \(j_i=j_{Qi}\). To recover the station potentials from one pinned station one needs exactly the circuit words of the directed station graph, read in reverse chronological order under left multiplication and inverted on backwards arrows. Its \(2k\) arrows and \(k+1\) vertices form the following rotation system. Write \(O_i\) for the outgoing germ of arrow \(i\), and \(I_i\) for the incoming germ of arrow \(Ri\) at \([i]\). At a paired station use cyclic order \((I_i,O_i,I_{Ki},O_{Ki})\); at a singleton use \((I_i,O_i)\). The two sets of face circuits are given by the cycles of \(R^{-1}\) and \(KR^{-1}\), up to reversing circuit traversal. Their number \(v+f=k+1\) is exactly the value for a connected plane rotation. Their boundary words therefore generate all circuit relations: collapse a spanning tree, and successively eliminate the primal arrow dual to each leaf of a dual spanning tree. The last face word is redundant.

Write \(o(P,H)\) for the number of joint orbits. Over \(\mathbb F_2\) the first set of words is the vertex-edge incidence matrix of the graph with \(R^{-1}\)-cycles as vertices and \(Q\)-pairs as edges. The second set is the corresponding matrix with \(KR^{-1}\)-cycles as vertices. Subtracting their rank bounds from \(k\) gives
\[
 b_1(\mathbb F_2)\ \ge\ o(Q,R)+o(Q,KR^{-1})-1.
\]
In particular a \(C_2\) group forces both pairs to be transitive.

If \(f=1\), the lone face word of the second set is redundant. Now \(v=k\). A \(C_2\) pass requires the connected incidence graph of the first set to be unicyclic. Conversely, when connected it has exactly this one circuit. Its tree leaves give singleton words, eliminating their edge letters successively. On the unique core circuit the degree-two equations alternately invert its edge letter. A loop counts as a circuit of length one. The group is \(C_2\) precisely for an odd circuit, and is infinite cyclic for an even circuit.

## A bound at a small number of vertices or faces

Let \(t=o(Q,Q')\). Each component is an alternating circuit, including the coincident-edge digons. Factor \(R\) minimally into \(k+f-1\) transpositions, and conjugate \(Q'\) to \(Q\) in that order. The number of alternating circuits with the fixed \(Q\) must grow by \(k-t\). Each transposition changes that number by at most one. The initial graph with all the transposition edges added is connected: within every cycle of \(R\) the transposition forest connects its support, and \(Q,R\) is transitive. At least \(t-1\) transpositions join two previously distinct components of this growing graph. At each such step they merge two current alternating circuits. Hence \(k+f-1\ge k-t+2(t-1)\) and \(t\le f+1\).

Put \(D=QQ'=(QR^{-1}Q)R\). The displayed factorization has excess \(2(f+t-1)\) over \(|D|=2k-2t\), where length is measured in transpositions. To bound the number of such factorizations, draw the bipartite rotation of the two factors, with an edge per site. In each component retain a spanning tree. For \(n=2k\) edges, \(o\) components and excess \(e\), the number of discarded edges is \(e-c(D)+o\le e\). Encode the rooted ordered forest and the positions of discarded ends in its corner lists in \(C^n\) ways, then pair ends in at most \((2n+1)^{O(e)}\) ways. Isolated vertices with discarded ends receive a marked starting corner. The abstract product cycles are renamed by specifying one site of each among the \(c(D)=2t\) fixed numerical cycles. This takes at most \(n^{2t}\) choices and determines all names along those cycles. The two factors, including \(R\), are now recovered.

This gives \(C^k(k+1)^{O(f)}\) possibilities at fixed \(Q'\). To reverse vertices and faces, use \(KR\), conjugating \(Q'\) to \(KQK\). Its joint action with \(KQK\) is transitive: conjugating by \(K\) gives \(Q,RK\), and \((RK)^{-1}=KR^{-1}\). Its length is \(k+v-1\). The same argument bounds the count by \(C^k(k+1)^{O(v)}\). Summing the fixed-pair bounds over the Catalan choices of \(Q'\) leaves an exponential count whenever \(\min(v,f)=O(k/\log(2k))\).

## Exact group for involutive registrations and their station flips

Let \(R=USV\), where \(U,V\) are products of arbitrary subsets of the \(K\)-pairs and \(S^2=1\). This includes examples with linearly many vertices and faces. The station graph stays connected because the unsigned station endpoints of all arrows are unchanged. Write \(A=UQU\), \(A'=VQ'V\). Then \(SAS=A'\). At site \(Ui\) the increment equals \(d_{[Si]}d_{[i]}^{-1}\), so the equations equate these new increments on the \(A\)-pairs. Transitivity of \(S,K\) forces their union to be a path with the two \(K\)-singleton ends, and \(S\) has no fixed point. Integrating along this path puts no further constraint on the increments besides inversion on an \(S\)-pair. Thus the exact group is a free product over alternating \(A,S\) circuits. A circuit of length \(2r\) gives \(\mathbb Z\) for even \(r\), and \(C_2\) for odd \(r\).

For a \(C_2\) pass there must be one circuit with \(k\) odd. Now \(AA'=(AS)^2\) has two \(k\)-cycles, so \(A,A'\) also have a single alternating circuit. For \(k>1\) its unique fixed-point-free involution exchanging the two matching colours is the antipodal map. Indeed a rotation exchanging colours has odd displacement and can be involutive only at the antipode. A reflection with axis through opposite vertices fixes sites, and a reflection through opposite edges fixes those edges' colours. For \(k=1\) the same antipodal prescription exchanges the two sites. Thus for given \(U,V,Q'\) only one \(S\) is possible. One can construct it from the circuit and then test \(K,S\) connectivity and the original plane-pair equality. This gives at most \(4^{k-1}\mathrm{Cat}_k\) passing registrations throughout this class, even before quotienting by relabellings.

For example, when \(k=3\) take \(Q'=(a_1,b_3)(a_2,a_3)(b_1,b_2)\) and \(U=V=1\). The alternating \(Q,Q'\) circuit reads \(a_1,b_1,b_2,a_2,a_3,b_3\). Its antipodal matching and \(K\) give the path \(a_1,a_2,b_1,a_3,b_2,b_3\), and the station group is \(C_2\).

## A fixed pair with exponentially many passing registrations

Take \(k\equiv3\pmod4\), put \(T=QK\) and set
\[
        S=Q T^{(k+1)/2},\qquad Q'=Q T^{k+1}.
\]
The product \(T\) follows the two-ended path and is the numerical \(2k\)-cycle up to reversal. Since \(Q\) inverts \(T\), both displayed permutations are perfect matchings: their powers of \(T\) are even, so they are conjugate to \(Q\) by rotations. In particular \(Q'\) is noncrossing and \(SQS=Q'\). The matching pair \(K,S\) is a path, since \(KS=T^{(k-1)/2}\) is a full cycle. The \(Q,S\) circuit is connected, since \(QS=T^{(k+1)/2}\) has precisely two \(k\)-cycles. These gcd claims follow on writing \(k=4b+3\).

Now \(KQ'=T^k\) is a fixed-point-free involution. The two \(K\)-ends are paired together by \(Q'\); the remaining \(K,Q'\) components are \((k-1)/2\) disjoint squares. Choose any \(l\) squares and let \(V\) flip both \(K\)-pairs on each. It commutes with \(Q'\). The permutations \(R=SV\) are therefore distinct registrations at the very same \(Q,Q',K\), all with exact group \(C_2\). The \(k-1\) transpositions of \(K\) join the \(k\) collapsed \(S\)-pairs along a path. Those chosen for \(V\) and their complement each form a forest on these pairs. Thus
\[
            c(R)=k-2l,\qquad c(KR)=1+2l .
\]
Transitivity follows from the unchanged directed station endpoints. This proves the plane-pair test for all choices and gives exactly \(\binom{(k-1)/2}{l}\) distinct named registrations of this form at the displayed vertex and face counts. At central \(l\) both counts grow linearly, and the family has unbounded interval lengths as \(k\) increases. The construction uses one bit per square across all values of \(l\).

## Permuting the squares and recovering the path

The same fixed pair allows every permutation of its squares as a candidate. In fact let \(V\) commute with both \(K,Q'\), fixing the two endpoint stations individually, and again take \(R=SV\). The normalizer of the two reflections acts on the \(m=(k-1)/2\) squares by the entire symmetric group. The group test still has binary first Betti number **exactly one for every such permutation**, including the nonplanar choices.

To see the full word system, choose coordinates \(i\in\mathbb Z/(2k)\) with
\[
 K(i)=-i,\quad S(i)=-1-i,\quad Q(i)=k-2-i,\quad Q'(i)=k-i.
\]
Indeed start with \(T(i)=i+1, K(i)=-i\) and multiply the coordinate by the inverse of \((k-1)/2\) modulo \(2k\), which is \(k-2\). Name the stations \([i]=\min(i,2k-i)\) for \(0\le i<2k\). The permutation \(p\) on stations induced by \(V\) respects \(j\leftrightarrow k-j\). Put \(A_j=d_j, B_j=d_{k-j}\) and \(b_j=A_j^{-1}B_j\) for \(0\le j\le m\). Define
\[
 w_j=d_{p^{-1}j}^{-1}d_{k-p^{-1}j}.
\]
The \(w_1,\ldots,w_m\) are the \(b_1,\ldots,b_m\) in an arbitrary signed permutation order, and \(w_0=b_0\). The exact remaining group is
\[
 b_0=b_1,\qquad
 b_{j-1}=w_j b_{j+1}^{-1}w_j\quad(1\le j\le m),
           \qquad b_{m+1}=b_m^{-1}.
\]
In fact at \(i=j-1,-j-1\) the two native equalities respectively read
\[
 A_{j-1}^{-1} B_{j+1}=w_j=A_{j+1}^{-1}B_{j-1}.
\]
For \(1\le j<m\) the first equality gives \(A_{j+1}=A_{j-1} w_j b_{j+1}^{-1}\). The second gives the displayed relation on the \(b\)'s. At \(j=m\) take \(A_{m+1}=B_m,B_{m+1}=A_m\); its first equality becomes \(A_m=A_{m-1}w_m\) and eliminates the otherwise free \(A_1\), since \(A_0=1\) and the even and odd recursions carry distinct initial letters on the left. At the end \(j=0\) the single remaining equation is \(b_1=b_0\). Every native row is accounted for, the other half of the indices reversing these same equalities. Modulo two this equates every second letter and joins the two parities at the end, independently of all signed choices.

There is nevertheless an exponential bound on the number of plane registrations **for any fixed \(K,S\) path** with \(R=SV\) and any \(V\) commuting with \(K\). No condition on the word group or on \(Q'\) is needed. Use the connected plane directed station graph from the first section, with all arrows reversed, so its arrows go from \([i]\) to \([Ri]\). In the fixed \(S\)-path station numbering \(0,\ldots,k\), the two out-neighbours of a paired station \(x\) are exactly \(p(x)-1,p(x)+1\). The two singletons map to the stations at the ends under \(p\). From the anonymous graph join the two out-neighbours at each paired station. The result is precisely the disjoint union of the even and odd paths in the fixed \(S\)-order, including any singleton path. Choosing a parity and direction for each gives at most eight ways to recover every station name.

The anonymous connected rotation costs \(O(k)\) bits: retain a rooted plane spanning tree, list the remaining edge ends at its corners, and record the noncrossing pairing of their ends in the complementary disc. The edge directions cost one more bit per edge. Once its stations are named, at each two-site station one bit assigns its outgoing arrows to the two sites and one bit does the same for its incoming arrows. This recovers all of \(R\) in its original names. The preceding sphere-cover candidate family therefore has exponential order even if its arbitrary signed permutation of squares and all local flips are allowed.

[Direct permutation and binary incidence checks](verify_even_path_station_words.py)
