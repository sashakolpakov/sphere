# Packet returns for paired three-cycles with variable phases

Use the [two-word clock equations](the-flow-quotient-of-permutation-square-root-registrations.md) with ordinary function composition. Set \(k=6j+1,\ n=41k\), and write a dart as \(41i+s\). Number the darts in \(b^3\) order, so \(b\) adds \(h=82j+14\). Let \(T:i\mapsto i-j\) on packets. On each packet set \(E=(40_{i-1},2_i)(4_i,7_i)(20_i,21_i)(27_i,28_i)\), writing \(s_i\) for \(41i+s\). This notation means the product over the packets. The cycles of \(b^3E\) are two triples \(A_{i,s}=s_i\), \(B_{i,s}=(5+s)_i\) with \(s\in\mathbb Z/3\), the two fixed darts \(21_i,28_i\), and the full increasing cycle of the remaining \(33k\) darts.

Fix any packet permutation \(P\), and choose \(\phi_i\in\mathbb Z/3\) at each packet. A square root \(r\) acts by
\[
 r(A_{i,s})=B_{P i,s+\phi_i},\qquad
 r(B_{Pi,s})=A_{i,s+1-\phi_i}.
\]
It interchanges the two fixed darts within each packet and advances the remaining cycle by \((33k+1)/2\) positions. Then \(C=b^{-1}r\) and \(a=b^{-1}r^{-1}b^3\). The two cycle requirements are that \(a\) be full and \(c(C)=4k+1\).

## First returns to the six triple slots

The \(C\)-return preserves the two shores. On shore \(A\) it is
\[
 L(i,s)=(TPi,s+\phi_i).
\]
On shore \(B\) it is \(SK\), where \(K(i,s)=(v,\phi_v-1-s)\) for \(v=P^{-1}i\), and \(S(i,s)=(T^{-2}i,s)\) for \(s=2\) and \((i,s)\) otherwise. Two closed residue circuits avoid these shores, corresponding to the lists
\[
 (3,10,15,20,25,35),\qquad
 (4,11,16,21,14,19,24,31,40,9,13,18,23,30,39,8,12,17,22,26,36).
\]
Both have zero packet shift. In particular the second cycle requirement is exactly \(c(L)+c(SK)=2k+1\).

For the full-clock requirement use the conjugate \(b^2 r^{-1}\) of \(a\). Starting at \(A_{i,s}\), set \(v=Pi\) and \(w=s+\phi_i-1\). Starting at \(B_{i,s}\), set \(v=P^{-1}i\) and \(w=s-\phi_v\). The next triple slot is given by the table.

| Start | \(w=0\) | \(w=1\) | \(w=2\) |
|---|---|---|---|
| \(A_{i,s}\) | \(A_{Tv,1}\) | \(A_{Tv,2}\) | \(B_{v,0}\) |
| \(B_{i,s}\) | \(A_{T^{-1}v,0}\) | \(B_{v,1}\) | \(B_{v,2}\) |

There is no separate closed circuit for this conjugate. The first requirement is therefore that the six-slot table be one cycle.

Here is one way to verify the tables algebraically. In the increasing list \(v_0,\ldots,v_{32}\) of remaining residues, \(r\) at \((v_t)_i\) moves to \((v_{t+17\bmod33})_{i+3j+\lfloor(t+17)/33\rfloor}\). The step \(b\) adds 14 to the residue and \(2j+\lfloor(s+14)/41\rfloor\) to the packet. With \(\phi=2\), the successive residue paths for \(C\) begun at 0, 1, 2, 5, 6, 7, omitting the next triple slot, are \((0,34),(1,32),(2,33),(5,29,38),(6,27,37),(7,28)\); add the two circuits above. For \(b^2r^{-1}\) the six lists are
\[
\begin{split}
 &(0,34),\ (1,35,3,10,14,19,24,31,40,9,13,18,23,27,37),\ (2,33),\\
 &(5,29,38),\ (6,30,39),\ (7,28,8,12,17,22,26,36,4,11,16,21,15,20,25,32).
\end{split}
\]
These lists cover all residues. Changing a phase changes which listed path follows its initial crossing. Thus the same computation gives the two tables for every choice of the phases.

## An involution on the packets

Suppose \(P\) is an involution with \(m\) pairs. Let \(I\) consist of the pairs whose two phases agree at 0 or at 1, and let \(J=P\setminus I\) denote the involution interchanging the other pairs. Write \(d\) for the number of pairs with unequal phases, which are included in \(J\). Let \(H\) count the cycles of \(TP\) on which the sum of the phases is nonzero modulo 3.

On a pair with two equal phases 2, \(K\) has two two-cycles disjoint from slot 2, and its return to slot 2 exchanges the two packets. A pair in \(I\) gives one remote two-cycle and returns separately to each packet. For unequal phases \(K^2\) rotates each triple by a nonzero element; \(K\) thus has one six-cycle, with a return interchanging the packets and no remote cycle. At every \(P\)-fixed packet there is one remote cycle, and the return fixes that packet. Consequently
\[
 c(SK)=k-m+|J|-2d+c(T^{-2}J),\qquad c(L)=3c(TP)-2H .
\]

Form the graph whose vertices are the cycles of \(TP\) and whose edges are the pairs in \(I\), with the two ends incident at the cycles containing their packet indices. A necessary condition for triviality of the native group is that this graph be a forest. Indeed, give \(A\)-to-\(B\) steps at the two packets of each such edge opposite additive weights and give their reverse-side steps opposite weights as in the [flow quotient](the-flow-quotient-of-permutation-square-root-registrations.md). Use zero outside \(I\). Every remote \(B\)-return from an \(I\) pair uses its two opposite weights. Each moving slot-2 excursion through that pair also uses the two weights consecutively, so all \(B\)-rows vanish. On \(A\) the sum for a cycle of \(TP\) is its signed incidence row, taken once or three times. A nonzero integral circulation on the graph gives a nonzero homomorphism of the filled group to the integers. In particular, once \(J\) is fixed, at most \(3^k\) choices for \(I\) pass this test. Undoing the forest edges in \(TP\) joins their two current cycles at every step, so in reverse the pairs of \(I\) form a noncrossing partial matching inside each cycle of \(TJ\).

If also \((TP)^3=1\), the permutation \(q=T^{-2}P\) is a full cycle: writing \(Y=TP\), one has \(q=(P Y)T(P Y)^{-1}\). For the uniform phase 2, \(H_0\) equals the number of fixed points of \(TP\) and \(c(L)=k\). The two counting identities above show that any phase choice passing the cycle gate must satisfy
\[
             c(q I)=1+|I|+2(d+H-H_0),\qquad d+H\le H_0.
\]
The inequality uses the fact that \(|I|\) transpositions increase the cycle count by at most \(|I|\). It constrains in particular how many packet pairs may have genuinely unequal phases.

A [direct checker](verify_three_cycle_phase_returns.py) compares both compressed tables with the full dart arrays.
