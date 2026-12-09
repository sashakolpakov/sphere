# Registering nonuniform peripheral windings

Let \(H\le K\le\Gamma=A_4*_{C_3}S_3\) arise from an oriented native \(N\)-tetrahedron sphere. Put \(m=[\Gamma:K]\) and \(a=[K:H]=12N/m\). For each \(p\)-cycle of \(K\backslash\Gamma\) choose \(Kg_j\) by a fixed traversal. If its width is \(w_j\), put \(c_j=g_jp^{w_j}g_j^{-1}\). Write \(\ell_{ji}\) for the cycle lengths of \(c_j\) on \(H\backslash K\), i.e. the true lift windings. For each \(j\) they sum to \(a\). All logarithms are binary.

## The regular quotient

With \(d_j=\gcd_i\ell_{ji}\) we have
\[
 L=\langle\!\langle c_j^{d_j}\text{ for all }j\rangle\!\rangle_K
   =\langle\!\langle H\rangle\!\rangle_K .
\]
Indeed \(H\) is normally generated in itself by its full peripheral words. Taking their normal closure in \(K\) removes every sheet conjugator. Inside the cyclic subgroup, the powers \(c_j^{\ell_{ji}}\) together generate \(\langle c_j^{d_j}\rangle\). This proves both inclusions. [Native sphere filling](sphere-count-with-many-automorphisms.md)

Put \(b=[K:L]\), \(s=[L:H]\), so \(a=bs\). This is the largest regular intermediate cover of the \(K\)-table through which the \(H\)-table factors. The finite group \(K/L\) and its coset table are computable from \(K\) and the \(d_j\), for example by finite coset enumeration, which terminates on genuine data. Uniform winding above every individual \(K\)-cycle is equivalent to \(s=1\), by the cited normality criterion.

## Residual types

Choose a deterministic transversal \(v\) of \(L\backslash K\) and put \(r_\alpha=v c_j^{d_j}v^{-1}\in L\), with \(\alpha=(j,v)\). These elements normally generate \(L\) in \(L\). Let \(\lambda_\alpha\) be the cycle type of \(r_\alpha\) on \(H\backslash L\). The total moved-sheet count of these permutations is
\[
              D=\sum_j\sum_{i:\ell_{ji}>d_j}\ell_{ji}\le ma=12N .
\]
Right multiplication by \(v\) identifies the permutation of \(r_\alpha\) on the root block with the action of \(c_j^{d_j}\) on \(H\backslash Lv\). The \(b\) blocks partition \(H\backslash K\). A length-\(\ell\) cycle of \(c_j\) contributes either zero or \(\ell\) moved sheets, according as \(\ell=d_j\) or \(\ell>d_j\).

There are at most \(mb\) profile slots. Specify the nonidentity positions as a subset; in each one send the nontrivial cycle lengths in sorted unary form and infer the number of fixed points from \(s\). There are at most \(D/2\) nonidentity positions. The cost including headers is
\[
 O\big(\log(2+N)+D[1+\log(1+mb/D)]\big)
\]
with zero \(D\)-term if \(D=0\). It is always \(O(N)\) since \(mb=12N/s\) and \(D\le12N\).

The decoder computes a finite presentation
\[
 P=L/\langle\!\langle r_\alpha^{o_\alpha}:\text{all }\alpha\rangle\!\rangle_L,
       \qquad o_\alpha=\operatorname{lcm}(\lambda_\alpha).
\]
Use a finite-index presentation for \(L\) in \(K\). Its word lengths do not enter the transmission, since the listed data determine its construction. The true \(s\)-sheet action factors through \(P\). The identity slots have been killed in \(L\), and the surviving \(r_\alpha\) normally generate \(P\).

## Ordinary generators at known conjugacy prices

Compute \(P^{[s]}=P/\bigcap_{\psi:P\to S_s}\ker\psi\) by testing all assignments of permutations to the generators of the finite presentation and computing the finite diagonal image over all homomorphisms. The true action factors through it. Its surviving \(r_\alpha\) normally generate it. If \(C_\alpha\) is the conjugacy class of type \(\lambda_\alpha\) in \(S_s\), define
\[
 \mu=\min\sum_{t=1}^u\log|C_{\alpha_t}|.
\]
The minimum is over tuples that **generate \(P^{[s]}\) as a subgroup**, whose \(t\)-th entry is a conjugate of \(r_{\alpha_t}\) in that group. Slot repetitions are allowed and may be necessary. Existence follows since the full set of all conjugates generates this finite group. Select deterministically a tuple of minimum integer product \(\prod|C_{\alpha_t}|\) on its finite subgroup lattice. One need only use steps that strictly enlarge the subgroup, even for a class of size one. The long words expressing the selected conjugates need not be sent.

On this tuple the true images lie in the prescribed classes. Its simultaneous \(S_s\)-conjugacy orbit has at least \((s-1)!\) labelled tuples: the centralizer of a transitive action has size at most \(s\) by evaluation at one sheet. The number of transitive orbits among the allowed tuples is therefore at most \(\prod|C_{\alpha_t}|/(s-1)!\). Enumerate these finite orbits and send the ordinal of the true orbit. Values on the generating tuple determine its representation uniquely. Check the extension by finite enumeration if necessary. Pulling back one point stabilizer recovers \(H\) up to \(L\)-conjugacy, sufficient for the unbased native triangulation.

Consequently the total bit cost is at most
\[
 \log s_m +m\log\tau(a)+O\big(\log(2+N)+D[1+\log(1+mb/D)]\big)
                   +\mu-\log((s-1)!).
\]
Here \(s_m\) counts all index-\(m\) subgroups of \(\Gamma\), the at most \(m\) gcd entries are divisors of \(a\), and size and parameter headers are included. At \(s=1\) the residual fields are empty, recovering the [normalizer count](sphere-count-with-many-automorphisms.md). If one conjugate per selected nonidentity slot suffices for ordinary generation, then \(\mu\le D\log s\): a prescribed cycle type on support \(u\) has at most \((s)_u\) realizations. This one-per-slot property holds, for instance, when the computed \(P^{[s]}\) is nilpotent. Each instance gives a finite test for the registration charge. The normal-generation theorem alone supplies no bound on the required repeats.

For the [primitive alternating chamber fibres](barycentric-monodromy-obstruction-to-small-quotients.md), apply the same gcd argument to all bicolour peripheral cycles in the four-involution convention. If a natural \(u\)-point fibre with monodromy \(A_u\) or \(S_u\), \(u\ge5\), maps to one state of a quotient, its fibre-preserving word group \(J\) lies in \(K\) after rooting there. The stabilizer \(J\cap H\) contains the action kernel. The normal closure of a point stabilizer is the entire natural permutation group in both cases. Therefore \(J=\langle\!\langle J\cap H\rangle\!\rangle_J\le L\), and the \(u\) points already map to one state in the \(L\)-table. Thus \(s\ge u\); primitivity guarantees the hypothesis for quotients of size less than \(u\) on those spheres. This forces residual sheet count, not necessarily a high registration price. A uniformly linear total of base and residual registration for some intermediate table on every sphere remains open.

Root independently audited the gcd normal-closure equality, the transversal/block formula for D, the linear profile budget, the finite universal permutation quotient, the canonical ordinary-generating tuple and the transitive conjugacy-orbit discount. The conjugating words are computed from already transmitted data; their lengths are not hidden additional input. Root also checked the primitive-fibre residual-index obstruction. The proof does not replace ordinary generation by normal generation: repeated conjugates can make the final charge large even when the actual action is rigid.
