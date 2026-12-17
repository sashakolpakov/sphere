# Typical monodromy of a noncrossing sphere connector

Let \(\delta=(0,\ldots,q-1)\). Among the \(\operatorname{Cat}_q\) noncrossing permutations \(y\) in this order, the proportion with \(\langle\delta,y\rangle\not\supseteq A_q\) is \(O(e^{-c q})\) for an absolute \(c>0\). The same estimate holds within the reflection-invariant partitions when \(q=2m+1\) and the reflection is \(a(i)=-i\). Both estimates are for named permutations. They apply when the planar quotient of the natural group action has a single sheet.

## Excluding imprimitive groups

Any block system preserved by the full shift is a congruence system modulo a divisor \(d\mid q\). Indeed the block of zero is a subgroup of the cyclic translation group, since translation by any of its members sends it to an intersecting block. Fix \(1<d<q\). Suppose \(y\) has the block \(\{i,i+1\}\) and singleton \(\{i+d\}\) in its noncrossing partition, with all indices cyclic. Then \(y\) sends two elements in the same congruence class to different classes. Choose disjoint triples \(\{i,i+1,i+d\}\) greedily. A chosen triple rules out at most nine starts, so one can choose \(s\ge q/9\).

At any \(j\) of these disjoint tests, prescribing the adjacent block and the singleton leaves precisely \(\operatorname{Cat}_{q-3j}\) possibilities. Delete the three sites in each test. Reinsertion of adjacent two-site blocks and singletons extends every noncrossing partition. Inclusion-exclusion gives the number avoiding all the chosen tests:
\[
 \sum_{j=0}^s(-1)^j\binom{s}{j}M_{n-3j},
 \qquad n=q,\quad M_n=\operatorname{Cat}_n .
\]

For the reflected inventory take a triple together with its negative. Discard starts for which the triple meets its own negative. Each discarded start solves \(2i=-u-v\) for \(u,v\in\{0,1,d\}\), giving at most nine in odd degree. Each choice of six sites rules out at most 36 starts. Thus \(s\ge(q-9)/36\). Deleting any \(j\) prescribed mirrored tests retains the site 0 and leaves an odd polygon with the same reflection type. The same inclusion-exclusion formula now has \(n=m\) and \(M_n=\binom{2n+1}{n}\). [Reflected sphere inventory](counting-the-whole-involution-slice-over-two-reflections.md)

Both sequences \(M_n\) are moments of probability measures on \([0,4]\). For Catalan numbers use the density \(\sqrt{(4-u)/u}/(2\pi)\). For the second use \(u/(2\pi\sqrt{u(4-u)})\), since \(M_n=\tfrac12\binom{2n+2}{n+1}\). Both identities follow by the beta integral. The avoidance sum is the integral of \(u^{n-3s}(u^3-1)^s\). Its absolute value on \([0,2]\) is bounded by \(2^n\). On \([2,4]\) the bound is \(4^n(63/64)^s\). Since \(M_n=4^n/n^{O(1)}\), even summing over all proper divisors costs only an exponentially small fraction. This step is elementary and independent of the classification of finite groups.

## Bounding the remaining primitive groups

Jones's full-cycle classification puts a primitive group containing \(\delta\) and missing \(A_q\) inside a natural \(\mathrm{AGL}_1(q)\) in prime degree, a projective semilinear group \(\mathrm{P}\Gamma\mathrm L_r(Q)\) in degree \(q=(Q^r-1)/(Q-1)\), or a bounded sporadic list. Here the classification uses the classification of finite simple groups. [Jones, Theorem 1.2(1)](https://arxiv.org/pdf/1209.5169)

There are polynomially many ambient permutation-group models up to conjugacy. Each has order at most \(\exp(O((\log q)^2))\): for projective groups, \(Q^{r-1}\le q\) and the semilinear group has order at most \(Q^{r^2}\log_2 Q\). Each ambient model \(H\) has at most \(q\) conjugates containing the named \(\delta\). Double counting incidences with full cycles gives exactly \(q\cdot\#\{\text{full cycles in }H\}/|N_{S_q}(H)|\). Consequently even among *all* permutations on the sites only \(\exp(O((\log q)^2))\) possible partners lie in these exceptional overgroups. Combining this bound with the imprimitive estimate proves the claim for both inventories.

## Consequences for the exact sphere sum

Fix a retained full cycle \(\delta\) and any retained noncrossing page \(v\) in the table \((1,\delta,v,y)\). Every noncrossing \(y\) gives a sphere, and these exhaust its named sphere completions. Uniformly in \(v\), a fraction \(1-O(e^{-cq})\) have \(\langle\delta,v,y\rangle=S_q\) if either retained permutation is odd. If both are even, the fraction is \(1/2+O(e^{-cq})\). Indeed adjoining \(v\) preserves containment of the alternating group. The signed Catalan count is zero for even \(q\), and \((-1)^{(q-1)/2}\operatorname{Cat}_{(q-1)/2}\) for odd \(q\). To see it, give a block of size \(j\) the weight \((-1)^{j-1}\). The root-block generating series satisfies \(T=1+zT/(1+zT)\). Solving this quadratic gives the stated coefficients. Thus with both pages freely and independently chosen, the full symmetric proportions are \(1-O(e^{-cq})\) in even degree and \(3/4+O(e^{-cq})\) in odd degree. These proportions concern named pages in the conjugator sum. [Two-page sphere criterion](two-planar-permutation-maps-and-the-remaining-sphere-relators.md)

For the odd-degree retained reflection pair \(a(i)=-i,\ b(i)=1-i\), allow **all involutive connectors**. The joint centralizer is trivial. Here the named proportions equal the proportions of simultaneous classes. With \(y=ax,\ \delta=ab\), the completed group contains \(\langle\delta,y\rangle\). For odd \(m\) the full symmetric fraction is \(1-O(e^{-cm})\) since \(a\) is odd. For even \(m\) it is
\[
 \frac{m}{2m+1}+O(e^{-cm}).
\]
In fact the parity of \(x\) is odd exactly at odd \(t\) when \(x\) has \(2t+1\) fixed points. The signed sum of the preceding \(B_{m,t}\) equals \(\operatorname{Cat}_m\), since \(\sum_{t\ge0}(-1)^t z^t C(z)^{2t+2}=C(z)\). Finally \(\operatorname{Cat}_m/\binom{2m+1}{m}=1/(2m+1)\).

The [finite checker](verify_noncrossing_block_system_tests.py) verifies the local obstruction, the full inclusion-exclusion identity and the sign formulas on ordinary and reflected partitions through 11 sites. For example, modulo three on nine sites, 110 of 4,862 ordinary pages and 18 of 126 reflected pages preserve the block system. The universal retained pair has many three-cycles in its relative permutation, outside the full-cycle hypothesis.
