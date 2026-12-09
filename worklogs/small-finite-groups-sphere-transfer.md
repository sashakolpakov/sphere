# Finite groups of sublogarithmic order suffice for a sphere counterexample

This is a counting implication, not a construction of the required family.

Suppose that for arbitrarily large integers n there are at least

\[
 \exp(cn\log n-Cn)
\]

distinct uncoloured triangulations of closed connected orientable three-manifolds, each with at most An tetrahedra and finite fundamental group of order at most D(n). Here A,c>0 and C are fixed. Generalized face-pairing triangulations are allowed. If the construction initially counts marked native permutation data, an exponential bound on the number of marks over each triangulation suffices to obtain this hypothesis.

If D(n)=o(log n), these families imply that the number of uncoloured sphere triangulations is not bounded by B^N for any fixed B.

## Proof and the cost of forgetting the covering

Lift each triangulation to its universal cover. Geometrization identifies this simply connected closed orientable three-manifold with S^3. If the original triangulation has T tetrahedra and group order d, the lift has exactly dT tetrahedra. In particular it has at most

\[
 L(n)=\lfloor AnD(n)\rfloor
\]

tetrahedra. No subdivision depending on d is needed.

A connected uncoloured face-pairing triangulation with m tetrahedra has at most 24m combinatorial automorphisms. An automorphism is determined by the image of one abstract tetrahedron and the permutation of its four vertices, and then propagates across every face. The deck group of the lifted triangulation is a subgroup of this automorphism group; its quotient recovers the original triangulation. For any fixed lifted sphere triangulation there are consequently at most

\[
 \sum_{j=1}^{\lfloor D(n)\rfloor}(24L(n))^j
 \le \lfloor D(n)\rfloor(24L(n))^{\lfloor D(n)\rfloor}
\]

possible base triangulations in the family. This deliberately generous count also includes subgroups which do not act freely. It is valid when different bases have different numbers of tetrahedra or different finite fundamental groups.

Writing S_{\le L} for the cumulative number of uncoloured sphere triangulations, we obtain

\[
 \log S_{\le L(n)}\ \ge\ cn\log n-Cn
 -D(n)\log(24L(n))-\log D(n).
\]

Since D(n)=o(log n), the right side divided by L(n) tends to infinity. Pigeonholing the at most L(n) possible sizes gives some m(n)\le L(n) for which the same lower bound holds for log S_{m(n)}, with the additional loss log L(n). Thus log S_{m(n)}/m(n) tends to infinity along a subsequence. These sizes necessarily tend to infinity. This contradicts every proposed uniform exponential bound, which is the desired form of a counterexample. It does not assert an asymptotic estimate at every size.

## How thin an excess is permitted

Ignoring fixed constants, the guaranteed logarithmic growth per tetrahedron is at least

\[
 \frac{\log n}{D(n)}.
\]

For example, even a family with D(n) of order log n/log log n would give sphere growth of order exp(Omega(N log log N)) along the resulting sequence of sizes. More generally, for any slowly diverging f(n)\le log n, an order bound D(n)\le log n/f(n) yields a logarithmic growth rate per tetrahedron at least a fixed positive multiple of f(n). The arithmetic possibility of such orders is not an existence claim for the required manifolds.

Thus the native permutation construction need not achieve Q=1 or even a uniformly bounded group. It is enough to retain factorially many distinct outputs with finite Q of sublogarithmic order. Mere finite homology, finite quotients of an infinite Q, or a small image of Q do not satisfy this hypothesis. The full fundamental group must itself be finite.

Proof and varying-size count independently reviewed by root and group, 6 December 2026.
