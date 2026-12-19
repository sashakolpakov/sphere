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

[Direct permutation and binary incidence checks](verify_even_path_station_words.py)
