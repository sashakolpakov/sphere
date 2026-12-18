# The entropy deficit of a family with reusable coset sites

Let \(H_m\) count successful transitive mother-group actions on \(m\) sheets up to simultaneous conjugacy, including any prescribed root and local states. Assume linear sphere size and at most \(e^{O(m)}\) readings of an unmarked output. Suppose \(q_m\) sites per action have names available for another attachment.

For each sufficiently large \(m\) with \(H_m>0\) and each \(s\le q_m\), suppose that for arbitrarily large \(k\) one can assemble \(k\) independently chosen members with \(s\) of their \(q_m\) sites selected on each. Require that the resulting actions belong to the **same counted family**. The size may be any integer up to \(k(m+cs+d)+o(k)\), and multiplicity at most \(\exp(k(es+f)+o(k))\) on the \((H_m\binom{q_m}{s})^k\) descriptions, for fixed nonnegative constants \(c,d,e,f\).

If \(R=\limsup_m m^{-1}\log H_m\) is finite, then
\[
 Rm-\log H_m\ \ge\
 q_m\log(1+\exp(-cR-e))-\log(q_m+1)-dR-f .
\]
For each \(s\), count the outputs of all permitted sizes and use the definition of limsup to bound their total from above by \(\exp((R+\delta)(k(m+cs+d)+o(k))+o(k))\). Divide logarithms by \(k\), then take \(k\to\infty\) and \(\delta\downarrow0\). The maximum over \(s\) is at least the logarithm of the binomial sum \((1+\exp(-cR-e))^{q_m}\) minus \(\log(q_m+1)\). If only odd \(s\) are permitted, their sum divided by the full sum tends to \(1/2\) for \(q_m\to\infty\), costing only an additive constant.

Consequently a uniformly positive \(q_m/m\) on a sequence attaining the limsup contradicts every finite \(R\). Even \(q_m=o(m)\) suffices if \(q_m\to\infty\) and \(Rm-\log H_m=o(q_m)\) on that sequence. A logarithmic deficit, for example, tolerates a vanishing site density if \(q_m/\log m\to\infty\). This permits a proof by iterative gains in the exponential base without prescribing an iterated-log tail in advance.

The existing odd multiple-attachment construction really achieves at least \(\binom{\lfloor(L-1)/2\rfloor}{s}\) choices per donor for odd \(s\), at a cost of \(2s\) centre sheets per donor plus two sheets in total. It starts with one specified elementary donor per \(L\); its outputs have different \(C\)- and \(A^{-1}C\)-cycles. Reusability for \(H_L\) independent donors is precisely the additional hypothesis here. Alternatively the size can be measured in active hexagons if the assembly and its site choices survive the compression with the stipulated multiplicity. [Native attachment and inverse](odd-multiple-attachments-in-one-full-schreier-transversal.md) · [Active sheet cost](discarding-idle-sheets-in-the-two-word-coset-test.md)
