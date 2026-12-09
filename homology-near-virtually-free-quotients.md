# Homology-restricted counts near a virtually free quotient

Let \(\Gamma\) be finitely presented and let fixed words \(w_i\) give a virtually free quotient \(V=\Gamma/\langle\!\langle w_i\rangle\!\rangle\). For an actual index-\(n\) subgroup \(H\), let \(k(H)\) sum their supports in its coset action. For every field \(F\),
\[
 \#\{H:[\Gamma:H]=n,\ b_1(H;F)\le b,\ k(H)\le k\}
                    \le e^{Cn}(n+1)^{b+Ck}.                 \tag{1}
\]
The constant depends on the fixed presentation and words, but not on \(F,n,b,k\). All subgroups are counted. No assumption on the quotient kernel's homology is required.

## Proof

Fix \(\Gamma=\langle S\mid R\rangle\). An exact labelled action \(\rho:\Gamma\to S_n\) violates the added relations on at most \(k\) entries. Linear permutation stability of virtually free groups gives an exact, possibly disconnected action \(\alpha:V\to S_n\) on the same sheets, changing at most \(C_0k\) generator entries. Lazarovich–Levit's Remark 7.1 gives the linear rate for their graph-of-finite-groups presentation. Finite vertex groups have linear repair too; fixed changes of finite presentation preserve the rate through fixed word substitutions and fixed products of conjugates of relators. [Theorem A, §3 and Remark 7.1](https://ems.press/content/serial-article-files/30267?nt=1#page=16)

Compute \(H^1(\Gamma;F^n)\) from the generator and Fox matrices \(D^0,D^1\) of the fixed presentation. A permutation-matrix difference has rank at most the number of changed entries. Telescoping the fixed words bounds the sum of the two rank changes by \(C_1k\), over every field. Degree-one cohomology requires no asphericity. Shapiro for the original transitive action gives
\[
 h^1(\Gamma;F^n_\alpha)\le h^1(\Gamma;F^n_\rho)+C_1k
                                      \le b+C_1k.
\]
Inflation \(H^1(V;F^n_\alpha)\to H^1(\Gamma;F^n_\alpha)\) is injective because the kernel acts trivially on this module. Shapiro on each repaired orbit therefore bounds the sum of the orbit stabilizers' \(F\)-Betti numbers by \(b+C_1k\). Equality of these cohomology groups is unnecessary.

A fixed virtually free group has at most \(C_V^a(a+1)^h\) actual index-\(a\) subgroups with rational Betti number at most \(h\), by its Bass–Serre graph count. This also bounds an \(F\)-Betti cutoff, since rational Betti number is no larger. Order the repaired orbit sizes and Betti contributions. There are exponentially many size compositions; Schreier bounds total Betti number by \(O_V(n)\), so its allocations also cost only exponentially many choices. Labelled repaired actions thus number at most
\[
                       n!e^{C_2n}(n+1)^{b+C_1k}.
\]
Restoring the changed entries costs at most \(2^{|S|n}(n+1)^{C_0k}\). Restrict to exact transitive actions and divide by \((n-1)!\), their number per actual subgroup with its base coset labelled one. This proves (1). [Virtually free benchmark](finitely-presented-homology-growth.md) · [Orbit assembly and matrix details](borromean-small-meridian-count.md)

Summing the \(O_\Gamma(n)\) Betti strata gives, for every real \(q\ge n+1\),
\[
 \sum_{\substack{[\Gamma:H]=n\\k(H)\le k}}q^{-b_1(H;F)}
                              \le e^{Cn}(n+1)^{Ck}.        \tag{2}
\]

## Borromean commutators

In the order-four Borromean group \(U\), imposing \([x,y]=[x,z]=1\) makes both link relators trivial and gives exactly \(C_4\times(C_4*C_4)\). This is virtually free: take a finite-index free subgroup of the second factor and the trivial subgroup of the finite first factor. Thus actual degree-\(n\) covers with \(b_1(Y_H;\mathbb Q)\le b\) and
\[
 k_x(H)=|\operatorname{supp}\rho_H([x,y])|
                  +|\operatorname{supp}\rho_H([x,z])|\le k
\]
number at most \(e^{Cn}(n+1)^{b+Ck}\). The conclusion is symmetric in the components and imposes no small-support condition on the meridians themselves. Orbifold-to-underlying-space passage preserves rational homology by killing finite isotropy. The same count and reciprocal upper bounds hold for underlying homology over every field, since \(b_1(Y;F)\ge b_1(Y;\mathbb Q)\). This does not identify orbifold and underlying mod-two homology. The single word \(z\) recovers the earlier small-meridian theorem.

This combines the low-Betti virtually free count with linear stability and the cohomology inequality. It does not bound commutator support for every sphere action. The unrestricted sphere count remains open. [Direct small-meridian proof and presentation](borromean-small-meridian-count.md) · [Müller–Schlage-Puchta's subgroup-type enumeration setting](https://doi.org/10.1016/j.aim.2009.12.011)
