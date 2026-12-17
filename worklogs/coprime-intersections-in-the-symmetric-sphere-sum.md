# Two incomparable block systems in the symmetric sphere sum

Let \(n=de\), \(\gcd(d,e)=1\), and fix a full cycle \(\delta\). One can count noncrossing pages \(y\) that preserve both residue systems using only partitions of \(d\) and \(e\).

For two unordered lists of lengths \(B,W\) each summing to \(k\), write \(u=\#B,\ v=\#W\), and \(m_i(B)\) for multiplicities. If \(u+v=k+1\), set
\[
 T_k(B,W)=\frac{k(u-1)!(v-1)!}{\prod_i m_i(B)!\prod_i m_i(W)!},
\]
and set it zero otherwise. This counts named noncrossing \(z\) on \(\delta_k\) with cycle lists \(B,W\) for \(z,z^{-1}\delta_k\). The associated bipartite plane tree has those degree lists. For individually named vertices with prescribed degrees the bipartite Prüfer count is \((u-1)!(v-1)!/\prod_{\ell\in B\sqcup W}(\ell-1)!\). Choosing cyclic orders cancels the degree factorials and choosing a root edge contributes \(k\). Divide by permutations of equal-degree vertices on each shore. A colour-preserving automorphism fixing the root edge is trivial. Numbering from the root by the full product gives the named page.

Put \(g(B,B')=\sum_{\ell\in B,\ell'\in B'}\gcd(\ell,\ell')\), with multiplicities. For cycle number \(t\) the common count is
\[
 I_{d,e}(t)=\sum_{\substack{g(B,B')=t\\g(W,W')=de+1-t}} T_d(B,W)T_e(B',W').
\]
The Chinese remainder coordinates identify every page preserving both systems with a unique product \(z\times z'\), and \(\delta\) projects to named full cycles. A noncrossing parent projects to noncrossing pages: the two parent cycle counts are at most the fibre degree times the respective quotient counts. Their sum is \(n+1\). Hence the sum downstairs exceeds the quotient degree and attains its maximum, that degree plus one. Conversely the product and complement have the displayed gcd sums as cycle counts. Thus the condition suffices. The ordinary partition bound gives \(\exp(O(\sqrt d+\sqrt e))\) summands.

For distinct odd primes \(d,e\) with \(de>31\), this counts the natural symmetric sphere completions over the two reflections \(a(i)=-i,\ b(i)=1-i\) with arbitrary third permutation. Write \(F_{n,d}(t)=\sum_u N_d(u)R_{d,e}(u,t)\) using the [individual-modulus formula](exact-symmetric-sphere-counts-on-prime-power-block-systems.md). The primitive inventory is
\[
 P_n(t)=N_n(t)-F_{n,d}(t)-F_{n,e}(t)+I_{d,e}(t).
\]
These are the only proper moduli, and the retained reflection preserves both. Every primitive noncrossing page in this degree has alternating or symmetric monodromy. Summing \(P_n(t)\) for all \(t\) if \((n-1)/2\) is odd, or for \(n-t\) odd otherwise, gives the exact symmetric count. [Müller's classification](https://ypfmde.github.io/Papers/mon.pdf)

The [verifier](verify_coprime_noncrossing_sphere_systems.py) checks the intersection formula against all pages for \((d,e)=(2,3),(2,5),(3,4)\). The common totals are 8, 42 and 22. The symmetric count on 35 sheets is 3,116,285,494,867,985,335.
