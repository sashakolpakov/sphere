# A factorial threshold on the boundary permutation of a free Schreier basis

Let \(J\) be the graph of \(b=re\)-cycles with edge reversal \(j=rt\) in the three-involution mother. Suppose its action has filled stabilizer \(F_r\). For a connected subgraph \(D\subseteq J\) let \(b_D\) skip the darts outside \(D\) in each cyclic order. Require \(D\) to have cycle rank \(r\) and the labels of its based closed walks to generate \(F_r\) as a subgroup. Put
\[
                      B(D)=c(jb_D).
\]
This statistic gives an alternative lower-bound test. For \(M\) recoverable actions of degree at most \(n\) at fixed rank \(r\), if each has such a \(D\) with \(B(D)\ge b_*\), then for constants at fixed marking palette
\[
 \limsup_N \frac{\log S_N}{N}\ \ge \frac{\log M-\log((r+1-b_*)!)}{C n}-C'.
\]

Indeed the dual polygons of the plane table \((r,e)\) are paired by \(t\). The cyclic corner lists at their vertices follow \(re\) and pairing their sides reverses corners by \(rt\). Consequently capping the \(jb\)-cycles in each component of \(J\) gives the corresponding vertex link, and crossing its side at a dart reads the assigned signed letter. The native polygon labels recover the permutation table with an exponential marking cost after linear flag subdivision. The based label map on \(D\) is an isomorphism of free groups since it is onto and the two ranks are equal. This meets the single-basis hypothesis of the [shared-cap counting lemma](sharing-one-cap-across-surjective-boundary-patches.md): the link carrying the basis has genus at least \(r\) by isotropy of the pullback of \(H^1(F_r)\), and the total boundary genus is at most \(b_1=r\). All remaining links are spherical. The neighbourhood of \(D\) has genus \(u=(r+1-B(D))/2\) by the rotation-system Euler count. The lemma bounds the unlabelled chart inventory by \(\exp(O(n))(2u)!\) and gives the inequality.

For all \(k!\) registrations of the degree-\(182k\), free-rank-\(k\) action it suffices to find bases with \(B(D)=\omega(k/\log k)\) uniformly. On the perfect-matchings subfamily at the same free rank it suffices to achieve \(B(D)\ge k/2+\omega(k/\log k)\). Neither inventory estimate follows just from the basis constructed so far. The [explicit basis](two-permutation-cycle-families-in-one-mother-action.md) has \(B(D)=c(\pi)+c(\pi s)\), and marking its numerical path and charged arrows recovers \(\pi\) at exponential cost.
