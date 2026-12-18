# All extensions at common fixed sites of the two clock pages

In the [four-comparison mother](a-full-clock-for-the-unrestricted-nine-comparison-count.md), fix a nonempty set of old sheets, the full clock and the two pages on them. Insert any prescribed set of new sheets anywhere in the clock, leaving both pages fixed on all the new sheets. For any prescribed first return of the moving permutation on the old sheets, the list of successful extensions has an exact description by noncrossing partitions. The description works with arbitrarily many separate insertion intervals.

Use functions composed rightmost first. For a permutation \(R\) let \(\mathcal W(R)\) impose the positive word in sheet letters in traversal order on every cycle, including the fixed points. The four families have permutations \(p,ps,pu^{-1},pv^{-1}\). Starting with products in the right-action convention instead gives the same abstract group: simultaneous relabelling of their four return permutations by \(p\) conjugates \(p,sp,u^{-1}p,v^{-1}p\) to the displayed list.

Let \(I\) be the old sheets, \(s_0,p_0\) the old clock and prescribed old moving permutation, and \(s\) the enlarged clock restricting by first return to \(s_0\). A hat denotes extension by fixed points. Put
\[
                         D=\widehat p_0 s .
\]
If the old four families have nontrivial quotient, no extension succeeds. If the old quotient is trivial, the successful moving permutations are exactly
\[
                      p=Q\widehat p_0
\]
where \(Q^{-1}\) is an oriented noncrossing partition separately on each cycle of \(D\), and no block contains two old sheets. Each such choice occurs once. Thus the exact count factors over the cycles of \(D\), and is at most \(\prod_C\operatorname{Cat}_{|C|}\le\operatorname{Cat}_{|I|+t}\) for \(t\) new sheets. The old group is preserved on the entire displayed list even when it is nontrivial.

## Insert a single new sheet

Write \(x\) for the new sheet. Temporarily write \(s,p\) for the old permutations extended to fix \(x\). Insert \(x\) just before \(a\) on the clock, making \(s'=(x\ a)s\). If the moving permutation fixes \(x\), its singleton kills the new letter. Deleting that letter from all words restores the old four families. Otherwise the new moving permutation is \(p'=(x\ b)p\) for a unique old sheet \(b\). In each of the three families other than the clock the letter \(X_x\) is inserted just before \(X_b\). Use generators \(T=X_x\), \(Y_b=X_xX_b\), and \(Y_i=X_i\) at the other old sheets. These three families now have their original words.

Write \(c=p(a)\). If \(b=c\), the new clock comparison is \(p's'=ps\), including a singleton at \(x\). This sets \(T=1\) and restores the old group. Otherwise
\[
                      p's'=(b\ c)(x\ b)ps .
\]
The factor \((x\ b)\) first inserts \(x\) before \(b\). The factor \((b\ c)\) then switches the two arrivals at \(b,c\).

If they belong to the same old cycle, write its old word from \(b\) as \(Y_b A C\), where \(C\) starts at \(c\). Splitting at the two arrivals gives \(T^{-1}Y_b A\) and \(C T\). Eliminating \(T\) leaves precisely the old relator, up to cyclic shift.

If they belong to different old cycles, write their words from the cut positions as \(Y_b A\) and \(C\) respectively. Joining the cut cycles gives a single word cyclically equivalent to \(T C T^{-1}Y_b A\). Every other relation uses only the old generators. Sending every old generator to one and sending \(T\) to a generator of \(\mathbb Z\) therefore gives a surjection. This proves both assertions about a single insertion without abelianizing the old group.

## Recover the whole list from a single permutation

Let \(c(P)\) count cycles and let \(|P|\) denote transposition length on its current sheets. For a full clock \(s\) on \(h\) sheets track
\[
                   g(p,s)=\frac{h+1-c(p)-c(ps)}{2}.
\]
In the fixed-point insertion \(c(p)\) grows by one and \(c(ps)\) stays constant. In the same-cycle insertion the opposite happens. In the different-cycle insertion \(c(p)\) stays constant and \(c(ps)\) falls by one. Thus \(g\) is unchanged in either group-preserving case and grows by one in the surjective case. After any different-cycle insertion, later insertions either preserve the current nontrivial quotient or produce another quotient mapping onto \(\mathbb Z\). Apply this one-sheet argument in any fixed insertion order, using first returns of the final \(p,s\) on each intermediate set. The final quotient succeeds exactly when the old one succeeds and \(g(p,s)=g(p_0,s_0)\).

Given \(p\) with old first return \(p_0\), form \(Q=p\widehat p_0^{-1}\). For each old sheet \(i\), the cycle of \(Q\) at \(i\) lists the new sheets encountered strictly between \(p_0^{-1}(i)\) and \(i\) in the final \(p\)-order. All other cycles contain only new sheets. This proves both the block condition and its converse, and gives \(|p|=|p_0|+|Q|\). Every new sheet belongs to an insertion interval of the clock. Consequently \(D\) is \(p_0s_0\) with all \(t\) new sheets inserted along its arrows, giving \(|D|=|p_0s_0|+t\). Since \(ps=QD\), equality of the two \(g\)'s is now precisely
\[
                       |Q|+|QD|=|D|.
\]
This is the absolute-order interval condition \(Q^{-1}\preceq D\). A shortest transposition factorization of \(D\) merges cycles at every step. Its restrictions therefore stay inside the final cycles of \(D\), where the interval consists of the oriented noncrossing partitions. The choices on different cycles are independent.

## Exact count at one clock seam

Suppose the new sheets form one consecutive interval inserted immediately before the same old \(a\). Write \(\ell\) for the length of the old \(p_0s_0\)-cycle through \(p_0(a)\). For a successful parent the exact number of successful extensions is
\[
                         {2t+\ell\choose t}-{2t+\ell\choose t-1}.
\]
Indeed at any stage of accessible cycle length \(j\), fixing the new sheet increases the accessible length to \(j+1\). Taking \(b=c\) makes the new distinguished sheet \(p'(a)=x\) a singleton. For the other \(j-1\) choices, cutting at \(b,c\) leaves the contiguous segment beginning at \(c\) and ending just before \(b\), followed by \(x\), in the accessible cycle. These lengths are \(2,\ldots,j\) once each. The extension count consequently satisfies \(A_0(j)=1\) and \(A_{t+1}(j)=\sum_{i=1}^{j+1}A_t(i)\). Summing the two binomial coefficients in the formula by the hockey-stick identity gives this recurrence with the stated initial value.
