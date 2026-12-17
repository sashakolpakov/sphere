# The exact two-marginal sum for every involution type

On \(q=2m+f\) sheets fix an involution \(x\) with \(m\) transpositions and \(f\) fixed points. Let \(a,b\) run over arbitrary permutations. Count simultaneous isomorphism classes of triples with weight the reciprocal of the automorphism-group order. Require the maps on the orbits of \((a,x)\) and \((b,x)\) to be planar. Write \(z_{m,f}=2^m m! f!\) for the order of the centralizer of \(x\).

When both marginal maps are individually connected, the exact sum for \(m\ge1\) is
\[
        z_{m,f}\binom{2m+f-1}{f}^{\!2}
             \left(\frac{T_m}{2m}\right)^2,\qquad
        T_m=\frac{2\cdot3^m(2m)!}{m!(m+2)!}.
\]
Every triple counted here is transitive. At \(f=0\) the sum is asymptotic to \(2^m m!\,144^m/(\pi m^7)\). Even restricted to two connected planar marginals the factorial survives exact simultaneous relabelling. This sum ranges over all retained pairs \((a,b)\). The [universal sphere slice](the-inverse-conjugate-slice-contains-every-sphere.md) fixes their simultaneous type and imposes further returns.

Indeed for one named \(x\), the two choices are independent. If \(P\) choices of \(a\) pass the specified marginal test, the exact mass is \(P^2/z_{m,f}\) by orbit-stabilizer. For \(f=0\) a connected marginal is an orientable plane map with \(m\) edges: \(x\) reverses its darts and \(a\) rotates them at vertices. Inverting the rotation for the opposite convention changes no count. The number rooted at a dart is Tutte's \(T_m\). A rooted connected map has trivial automorphism group. Dividing by \(2m\) gives the connected unrooted mass, and multiplying by \(z_{m,0}\) gives the named count for the fixed matching. [Tutte's formula, as presented by Bouttier](https://www.normalesup.org/~bouttier/ipht_pisp_files/2017-07-11-Tutte100.pdf#page=52)

A fixed point of \(x\) is a labelled leg in this marginal map. Delete all \(f\) legs from the cycles of \(a\). For a connected marginal with \(m\ge1\), each leg must have been inserted in an ordered string after one of the \(2m\) original darts. Such insertions preserve both genus and connectivity: in the ordinary map convention a leg is completed by a pendant edge. Their count is \(f!\binom{2m+f-1}{f}\). This proves the formula. If \(m=0,f\ge1\), connectivity requires \(a\) to be a full cycle, giving connected two-marginal mass \(((f-1)!)^2/f!\).

Set \(W_0=1\) and
\[
           W_m=[z^m]\exp\left(\sum_{j\ge1}\frac{T_j}{2j}z^j\right).
\]
Allow disconnected planar marginals. The unrestricted mass at the same involution type is exactly
\[
                         z_{m,f}\binom{2m+f}{f}^{\!2}W_m^2 .
\]
The exponential counts multisets of connected maps weighted by reciprocal automorphism order, hence \(z_{m,0}W_m\) named vertex rotations for a fixed matching. If \(t\) legs attach to old darts, the other \(f-t\) legs carry an arbitrary permutation of their own (all such marginal components are planar). Summing the insertion counts gives \(f!\sum_{t=0}^f\binom{2m+t-1}{t}=f!\binom{2m+f}{f}\) for \(m\ge1\). The same final formula holds directly at \(m=0\). If only the joint triple is required to be transitive, its exact mass is the coefficient of \(z^m u^f\) in the formal logarithm of the bivariate series of these unrestricted masses, by joint-orbit decomposition.

The [verifier](verify_involution_marginal_mass.py) enumerates raw permutations and evaluates their Euler characteristics for every involution type through eight sheets. Through four sheets it also enumerates pairs of passing marginals and verifies the joint-transitivity logarithm independently.
