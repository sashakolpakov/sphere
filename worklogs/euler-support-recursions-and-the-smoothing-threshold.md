# Euler support recursions and the smoothing threshold

Let

    a_n = (2n-1)!! q_n

count perfect matchings of the rooted, oriented 2n-station circle whose quartic quotient admits an S³ face gluing. The stations are fixed positions, not additional labels on tetrahedra. The [exact Euler ensemble](euler-tour-sphere-probability-and-automorphism-weights.md) gives exponential comparison with the uncoloured sphere count S_n:

    a_n <= 4n 3^n S_n,       S_n <= 3 · 9^n a_n.

Indeed, each supported matching contributes at least one successful ensemble record. Conversely the successful-record count is at least 2^n S_n/6 and at most 2^(n-1)9^n a_n. In particular, by Stirling,

    n q_n^(1/n) = (e/2 + o(1)) a_n^(1/n).

Unbounded exponential rate for a_n is exactly the desired superexponential sphere conclusion. The following elementary recursion is valid, but does not by itself force that conclusion.

## A safe two-chord insertion

In any prescribed gap of a supported Euler word insert four consecutive visits

    a, b, a, b,

with the two a visits matched and the two b visits matched. The new dual graph replaces one old dual edge by two new vertices joined by three parallel edges, with one exterior edge at each end.

This operation has an actual sphere-preserving face table. Take two tetrahedra and pair the three faces incident to a selected apex, with their vertex labels agreeing. Their union is the triangular pillow: a ball with boundary the two remaining triangles, whose boundaries agree edge by edge. Cut the old face pairing and insert this pillow, matching the two outside triangles by the old face map. This is a local pillow insertion, or a proper three-dipole insertion. It preserves the underlying manifold also when the old face has repeated global vertices: the construction uses its two parameter-face occurrences, keeps their boundary identifications, and introduces only the pillow's private interior apex. Its boundary replacement is the identity relative to the old face perimeter. The dual trail through the pillow traverses the three internal edges in succession and reads a,b,a,b.

At a fixed root gap the inverse deletes exactly these first four positions. Repeating k times therefore proves

    a_(n+2k) >= a_n,

    q_(n+2k) >= q_n (2n-1)!! / (2n+4k-1)!!.

Allowing recursively chosen insertion gaps gives only exponentially many padding patterns per added size. Each insertion has finitely many local gap types; its nested descendants have an ordered forest description of bounded arity. The order of independent insertions is not extra output information. This assertion concerns this pillow grammar, not arbitrary sphere operations.

## Why a single adjacent chord is not a universal insertion

Inserting a consecutive matched pair would replace an old edge by one loop vertex. It is tempting to use the one-tetrahedron arch move, but that move is certified only when its designated primal endpoints are distinct. The bare Euler matching does not retain this condition. See the [actual arch face table](../sphere-reduction.md).

The completed census gives an exact counterexample to a dual-only one-chord rule, without a new gluing search. At n=6, canonical pairing 75 has no sphere completion. Its multigraph has edges

    (0,0), (0,1), (0,2),
    (1,3), (1,4), (1,5),
    (2,3), (2,4), (2,5),
    (3,3), (4,4), (5,5).

Thus it is K_(2,4) with a loop added at each of its four degree-two side vertices. Delete any loop vertex and join its two external edges. The result is a connected quartic graph on five vertices, and every five-vertex pairing in the completed census has a sphere completion. In any one-circuit transition system at the deleted vertex, its two visits were consecutive: pairing the two loop half-edges together would instead isolate the loop as a separate circuit. Hence an unsupported six-chord matching is obtained from a supported five-chord matching by inserting one adjacent chord.

The [checkpoint reweighting](exact-euler-sphere-probabilities-through-seven.md) gives this pairing matching mass 3 and records its physical face mates and zero sphere count in the linked JSON. This rules out a universal adjacent-chord insertion theorem; it does not rule out arch insertions with the additional geometric hypothesis.

## The exact inverse for reverse smoothing

The [reverse-smoothing construction](every-matching-is-a-pattern-of-a-sphere-euler-tour.md) realizes every n-chord matching as the deletion pattern of a supported matching with at most

    C [n + h log(h+1)]

chords, where h is the minimum orientable genus of its quartic quotient. Its relative-ball routing and Euler completion are important: a minor model by itself does not prescribe the Euler visit order. All four edges at every marked tetrahedron are used by the prescribed trail, so residual Euler circuits attach only at unmarked tetrahedra and cannot change that order.

There is a sharper inverse when counting supported matchings directly rather than sphere triangulations. Let F_n be any set of n-chord matchings, and suppose each is the deletion pattern of some supported matching with n <= M <= f(n). Then

    |F_n| <= sum_(M=n)^f(n) binom(M,n) a_M.             (1)

For each output, choose its n retained chords. Delete all other chord endpoints and number the remaining stations in their inherited rooted order. This determines at most one input. The full tour can be rooted at the first retained input visit, so no rotation factor is required for coverage. There is no additional Euler-traversal factor in (1): a_M already counts the rooted Euler matching itself. The factors 4M 3^M are needed only when starting with an unmarked sphere face table.

For all matchings, put f(n)=nL(n), rounded up, with L(n)>=1. If

    R_n = max_(n<=M<=f(n)) log(a_M)/M,

then (1) and binom(f(n),n) <= (e f(n)/n)^n give

    R_n >= [log((2n-1)!!) - log(f(n)+1)
             - n log(e f(n)/n)] / f(n)

        = [log n - log L(n) - O(1)] / L(n)
          - O(log(f(n)+1)/f(n)).                      (2)

Thus a universal overhead L(n)=o(log n) would force R_n to diverge and prove the requested superexponential lower bound. The existing universal L(n)=O(log n) supplies only a fixed positive rate by this inequality. More generally one may replace log((2n-1)!!) in (2) by log|F_n|; the source entropy and the actual host size, not just the existence of arbitrary patterns, determine whether there is a gain.

The construction also proves that exact sphere support is not hereditary under deleting chords: the unsupported six-chord example occurs inside a larger supported matching. In particular, there is no nonempty family of forbidden chord-deletion patterns characterizing exact support. This is separate from the failed adjacent-chord insertion rule above, which concerns upward closure under a very specific insertion.

## What would constitute amplification

The existing expander/tangle encodings and finite patch recursions preserve information at a linear or logarithmically enlarged cost. A faithful encoding with only exp(O(n)) extra data and size kappa n does not, merely from its existence, turn a bounded entropy rate into an unbounded one.

For example, a hypothetical injective recursion

    a_(kappa n) >= exp(c n) a_n^r

would transform the guaranteed normalized logarithm rho into

    rho -> (r/kappa) rho + c/kappa.

For kappa>r this lower-bound iteration has a finite limiting rate; it is not a divergence proof. The critical case kappa=r with a uniform positive additive increment and a faithful inverse would be genuinely different, and is not supplied by the existing constructions. A finite bounded-arity patch grammar with positive size per node has at most exponential many descriptions. The [explicit native block recursion](recursive-plane-map-block-enrichment-of-native-spheres.md) is a concrete example with a proved positive generating-function radius, despite improving the exponential constant.

The new useful target is therefore quantitative: realize an entropy-rich family at subentropy smoothing cost, or prove a critical size-preserving amplification with an exact inverse. Formula (1) prices the inverse of the first target without introducing an unnecessary factorial or Euler-tour loss.

## Audit scope

This note uses the already completed census only for the explicit failure of adjacent-chord insertion. The positive pillow operation, the deletion-pattern inverse, and inequality (2) are all-size statements. The reverse-smoothing local geometry was independently checked against the actual finite relative-ball templates and the residual Euler circuit argument. No asymptotic conclusion is extrapolated from q_n being close to one through n=7.
