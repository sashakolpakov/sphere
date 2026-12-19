# Partial deletions in the three-position clock

Use the cubic mother \(\Lambda=S_3*_{C_2}S_3\) and compose permutations rightmost first. The [one-matching reduction](one-perfect-matching-on-the-full-cubic-clock.md) gives a signed row at each matched pair and a cycle equality for the coefficient permutations. Here the first bank has a full named rotation \(P\). The transport on the union of both banks can have several cycles.

**Counting theorem.** On \(n\) indices choose a full cycle \(t\), in its numerical order, an arbitrary permutation \(\sigma\), and any subset \(J\). The three-position construction below has at most \(4^{3n}8^n\) distinct numbered matching tables with trivial native group and coefficient cycle equality. The bound counts the resulting tables. Different values of \(\sigma\) at deleted pairs can give the same table.

## The two banks

Use positions \(A_i,B_i,C_i\) in each bank and let \(M\) match equal positions between the banks. On the first bank use the full rotation
\[
      P:A_i\longmapsto B_i\longmapsto C_i\longmapsto A_{ti}.
\]
Put \(p=\sigma t\), \(k=\sigma^2t\), and set
\[
 \rho_0(A_i)=B_{\sigma i},\qquad
 \rho_0(B_i)=A_{\sigma^{-1}i},\qquad
 \rho_0(C_i)=C_{ki}.
\]
On the second bank take \(\rho=\rho_0\eta\), where
\[
                \eta=\prod_{j\in J}(A_j\,B_{\sigma j}).
\]
This fixes both ends of each deleted pair. Write \(F=(P,\rho)\) and \(L=FM\). In the cubic square the transports are \(L,\ Y=LML^{-1},\ Z=ML\). They satisfy \(L^2=YLZ\) because \(M^2=1\). The action is connected because \(P\) connects the first bank and \(M\) reaches the second. Triviality of the native group also forces \(\langle Y,Z\rangle\) to be transitive. Indeed \(x_i=u_i^{-1}u_{Li}\), with independent symbols \(u\) for its orbits, solves the square rows. Thus triviality forces \(L\), then \(M=ZL^{-1}\), to preserve the orbits. This is the [pure square transfer](universality-of-the-pure-twisted-square-in-the-flag-mother.md).

On the two banks give matched positions inverse letters. Since \(L\) sends \(+i\) to \(-\rho i\) and \(-i\) to \(+Pi\), the signed row \(s_i s_{Li}=s_{LMi}\) at a positive position is exactly
\[
                         x_i=x_{Pi}x_{\rho i}.                         \tag{1}
\]
Define
\[
                       Q=\rho^{-1}P\rho P^{-1}\rho .
\]
The coefficient cycle equality is equivalent to \(Q\le P^{-1}\), where \(u\le v\) means \(|u|+|u^{-1}v|=|v|\) in transposition length. To verify this directly, \(Z\) is conjugate to \(F\), so \(c(Z)=1+c(\rho)\). Conjugate \(W=YZ\) by \(L\), and then conjugate the product back one step, to obtain
\[
       c(W)=c\big((LFL^{-1})M\big)=c\big(F(L^{-1}ML)\big).
\]
The new matching acts by \(\kappa=P^{-1}\rho\) from the first bank to the second and by \(\kappa^{-1}\) on the reverse trip. Thus the square of the last product on the first bank is \(P\kappa^{-1}\rho\kappa=PQ\). Every product cycle meets that bank, giving \(c(W)=c(PQ)\). Since \(c(Q)=c(\rho)\) and \(M\) has \(3n\) pairs, \(c(Z)+c(W)=3n+2\) gives \(c(Q)+c(PQ)=3n+1\), as claimed.

## Exact group and exact coefficient permutation

Write \(a_i,b_i,c_i\) for the letters in (1), \(I=\sigma J\) for the indices of deleted \(B\) positions, and \(S=t^{-1}J\). The \(A\) rows pin \(b_i=1\) on \(J\) and give \(a_i=b_i b_{\sigma i}\) elsewhere. On \(I\) the \(B\) rows pin \(c_i=1\). Off \(I\) they give
\[
       c_i=b_i a_{\sigma^{-1}i}^{-1}
           =b_i(b_{\sigma^{-1}i}b_i)^{-1}
           =b_{\sigma^{-1}i}^{-1}.
\]
The last expression holds on \(I\) too, since \(\sigma^{-1}i\in J\) there. The \(C\) rows now give
\[
       a_{ti}=c_i c_{ki}^{-1}
              =b_{\sigma^{-1}i}^{-1} b_{\sigma ti}.
\]
If \(ti\in J\), this removes the free letter \(a_{ti}\). Otherwise, equate it to \(b_{ti}b_{\sigma ti}\) and cancel the rightmost factor. With \(g_i=b_{ti}\) the full presentation becomes
\[
      g_i=1\ (i\in S),\qquad
      g_i=g_{p^{-1}i}^{-1}\ (i\notin S).                              \tag{2}
\]
A hit kills its entire \(p\)-cycle. Each unhit even cycle contributes a free generator and each unhit odd cycle a cyclic factor of order two, in free product. Thus triviality is equivalent to every \(p\)-cycle meeting \(S\).

For the coefficient calculation put \(D=\sigma t\sigma=p^2t^{-1}\) and \(J_0=\sigma^{-1}J\). Begin with \(D\) on the \(B\) sites and the disjoint adjacent pairs
\((C_{t^{-1}v},A_v)\) for \(v\notin J_0\), fixing all unused sites. Conjugate this permutation by \(\eta\). The result is exactly \(Q\).
Indeed before deletion \(Q_0=\rho_0^{-1}P\rho_0P^{-1}\rho_0\) acts as \(D\) on \(B\) and pairs \(C_{t^{-1}v}\) with \(A_v\) for every \(v\), by direct substitution. For \(c=\rho_0^{-1}P\) the new product is \(\eta Q_0(c\eta c^{-1})\eta\). Each factor at \(j\in J\) in \(c\eta c^{-1}\) is precisely the old adjacent pair at \(v=\sigma^{-1}j\), since \(c(A_j)=A_{\sigma^{-1}j}\) and \(c(B_{\sigma j})=C_{t^{-1}\sigma^{-1}j}\). These factors remove exactly the indicated pairs.

## Recovering the surviving arrows

Record \(Q,J,I,J_0\) and index the \(n\) terminals by
\[
 h(i)=
 \begin{cases}
 A_{\sigma^{-1}i},&i\in I,\\
 B_i,&i\notin I.
 \end{cases}
\]
The marks give the terminal set \(\{A_j:j\in J\}\cup\{B_i:i\notin I\}\). The terminal names \(h(i)\) on \(I\) may initially be unknown. The formula for \(Q\) shows that its restriction \(E\) to this set is \(h D h^{-1}\). For \(v\in J\setminus J_0\) the adjacent pair survives, and moving its \(A_v\) endpoint gives
\[
                              Q(C_{t^{-1}v})=B_{\sigma v}.             \tag{3}
\]
This reads the value of \(\sigma v\) whenever \(v\in J\) and \(\sigma v\notin J\).

Define \(a(j)=h(\sigma j)\), so \(a(j)=A_j\) on \(J\) and \(a(j)=B_{\sigma j}\) elsewhere. For \(f=p^{-1}r\) the predecessor satisfies
\[
                         E^{-1}a(tr)=h(tf).                            \tag{4}
\]
Indeed \(D(tf)=\sigma t\sigma(tf)=\sigma tr\). Start at each \(r\in S\), where \(a(tr)=A_{tr}\) is known. On a later step with \(r\notin S\), the outgoing edge \(r\to pr\) has just been read, so \(a(tr)=B_{pr}\) is also known.

* If (4) returns \(B_u\), then \(f=t^{-1}u\). Stop when \(f\in S\). For \(f\notin S\), record \(pf=r\) and continue at \(f\).
* If it returns \(A_v\), then \(v\in J\) and \(tf=\sigma v\). For \(v\in J_0\) this gives \(f\in S\), so stop. For \(v\notin J_0\), equation (3) reads \(tf\). Record \(pf=r\) and continue at \(f\).

Each stretch of unselected sources in a \(p\)-cycle ends at a selected source by (2). Thus these backward reads recover every arrow of \(p\) with source outside \(S\). In particular they recover \(\sigma\) on the complement of \(J\). This determines the entire restriction of \(\rho\) to \(A,B\), because its only nontrivial pairs are the surviving \((A_j,B_{\sigma j})\).

Finally
\[
                         (P^{-1}\rho)Q=\rho(P^{-1}\rho).
\]
To read \(k j\), use the now known site \(i=\rho^{-1}(A_{tj})\). Then \(P^{-1}\rho i=C_j\), so \(\rho(Qi)=A_{t k j}\). The position \(Qi\) necessarily lies on \(A,B\), where the entire action of \(\rho\) has been read. This recovers \(k j\) and hence the last bank of \(\rho\).

There are at most \(4^{3n}\) choices for \(Q\), the noncrossing permutations below the prescribed full \(P^{-1}\). The three marked subsets cost at most \(8^n\). The reconstruction gives the stated bound. It works for arbitrary partial deletions, including the empty and full sets whenever (2) passes.

For comparison, [interval square roots](interval-square-roots-and-the-native-residual-per-matched-pair.md) already exhibit factorially many roots with one free generator per paired interval. Here one can remove that factor at its selected source by (2). For example \(p\) can interleave each equal-length red interval with any distinct blue partner, and a single selected source at a fixed internal phase of each red interval meets every cycle. For intervals of length at least four, an undeleted \(A\) row at a different internal phase still identifies the registered blue partner. The predecessor equation (4) accounts for the loss once the independent coefficient condition is imposed.

The permutation replay compares the two constructions of \(Q\), checks the raw cycle counts and group labels, and reconstructs the table from the three marked sets. [Independent verifier](verify_partial_three_position_clock.py)
